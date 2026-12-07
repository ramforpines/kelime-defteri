// Web Push gönderimi (Supabase Edge Function: send-push). verify_jwt KAPALI: yetkilendirmeyi kendisi yapar.
//  mode "daily"    : yalnızca cron (x-cron-secret) çağırır; push_due() ile saati gelen kullanıcılara günlük hatırlatma
//  mode "announce" : yönetici (oturum belirteci) → duyuru bildirimini duyuru izni olan herkese
//  mode "test"     : yönetici → bildirimi yalnızca kendi cihazlarına
//  mode "init"     : cron parolası ya da yönetici → VAPID anahtarlarını yoksa üretir
// VAPID anahtarları ve cron parolası public.push_cfg tablosundadır (yalnızca service_role okur). Gizli anahtar kodda yoktur.
import webpush from "npm:web-push@3.6.7";

const SB_URL = Deno.env.get("SUPABASE_URL") ?? "https://cqlcrwolgxrrrcyyluin.supabase.co";
const SRV = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const SB_PUB = "sb_publishable_UXoJCOF_Su6EjPdrIcpYVA_dYntzppl"; // uygulamadaki herkese açık anahtar
const SUBJECT = "https://ramforpines.github.io/kelime-defteri/";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-cron-secret",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const out = (o: unknown, status = 200) =>
  new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });
const clip = (s: unknown, n: number) => String(s ?? "").trim().slice(0, n);

const srv = (path: string, init: RequestInit = {}) =>
  fetch(`${SB_URL}/rest/v1/${path}`, {
    ...init,
    headers: { apikey: SRV, Authorization: `Bearer ${SRV}`, "Content-Type": "application/json", ...(init.headers ?? {}) },
  });

async function getCfg(): Promise<Record<string, string>> {
  const r = await srv("push_cfg?select=key,val");
  if (!r.ok) throw new Error("cfg " + r.status);
  const rows: { key: string; val: string }[] = await r.json();
  const c: Record<string, string> = {};
  for (const x of rows) c[x.key] = x.val;
  if (!c.vapid_public || !c.vapid_private) {
    const k = webpush.generateVAPIDKeys();
    await srv("push_cfg", {
      method: "POST",
      headers: { Prefer: "resolution=ignore-duplicates,return=minimal" },
      body: JSON.stringify([{ key: "vapid_public", val: k.publicKey }, { key: "vapid_private", val: k.privateKey }]),
    });
    return await getCfg(); // yarış durumunda kazanan anahtarları oku
  }
  return c;
}

// Oturum belirtecinden yönetici mi ve kullanıcı kimliği
async function whoAdmin(auth: string): Promise<{ admin: boolean; uid: string }> {
  if (!auth) return { admin: false, uid: "" };
  const h = { apikey: SB_PUB, Authorization: auth, "Content-Type": "application/json" };
  const [u, a] = await Promise.all([
    fetch(`${SB_URL}/auth/v1/user`, { headers: h }),
    fetch(`${SB_URL}/rest/v1/rpc/is_admin`, { method: "POST", headers: h, body: "{}" }),
  ]);
  if (!u.ok || !a.ok) return { admin: false, uid: "" };
  const uj = await u.json();
  return { admin: (await a.json()) === true, uid: String(uj?.id ?? "") };
}

type Sub = { endpoint: string; p256dh: string; auth: string };
async function sendAll(subs: Sub[], payload: unknown) {
  const body = JSON.stringify(payload);
  let ok = 0, gone = 0, fail = 0;
  const dead: string[] = [];
  for (let i = 0; i < subs.length; i += 25) {
    const res = await Promise.allSettled(
      subs.slice(i, i + 25).map((s) =>
        webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, body, { TTL: 6 * 3600, urgency: "normal" })
      ),
    );
    res.forEach((r, j) => {
      if (r.status === "fulfilled") ok++;
      else {
        const sc = (r.reason as { statusCode?: number })?.statusCode;
        if (sc === 404 || sc === 410) { gone++; dead.push(subs[i + j].endpoint); } else fail++;
      }
    });
  }
  if (dead.length) {
    await srv(`push_subs?endpoint=in.(${dead.map((e) => `"${e.replace(/"/g, "")}"`).join(",")})`, { method: "DELETE" });
  }
  return { sent: ok, removed: gone, failed: fail };
}

const DAILY: Record<string, (st: number) => { title: string; body: string }[]> = {
  streak: (st) => [
    { title: `🔥 ${st} günlük serin bitmek üzere!`, body: "Bugünkü hedefi tamamla, seriyi koru." },
    { title: `🔥 ${st} günlük serini kaybetme`, body: "Birkaç dakika yeter. Hadi bugünkü hedefe." },
  ],
  test: () => [
    { title: "📝 Bugünün testi seni bekliyor", body: "Birkaç dakikada çöz, hedefe yaklaş." },
    { title: "📝 Bugünün testini çöz", body: "Kısa bir test, güne iyi bir katkı." },
  ],
  back: () => [
    { title: "👋 Seni özledik!", body: "Kelime Defteri'nde kaldığın yerden devam edelim. 5 dakika yeter." },
    { title: "👋 Uzun zaman oldu", body: "Birkaç kelimeyle geri dön, ilerlemen seni bekliyor." },
  ],
  study: () => [
    { title: "📚 Hadi İngilizce çalışalım!", body: "Bugün birkaç kelime bile fark yaratır." },
    { title: "📚 İngilizce vakti", body: "Kelime Defteri seni bekliyor. 5 dakika yeter." },
  ],
};

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return out({ error: "method" }, 405);
  try {
    const cfg = await getCfg();
    webpush.setVapidDetails(SUBJECT, cfg.vapid_public, cfg.vapid_private);
    let j: Record<string, unknown> = {};
    try { j = await req.json(); } catch { /* boş gövde */ }
    const mode = String(j.mode ?? "");
    const cron = !!cfg.cron_secret && req.headers.get("x-cron-secret") === cfg.cron_secret;

    if (mode === "init") {
      if (!cron && !(await whoAdmin(req.headers.get("authorization") ?? "")).admin) return out({ error: "yetki" }, 403);
      return out({ ok: true, public: cfg.vapid_public });
    }

    if (mode === "daily") {
      if (!cron) return out({ error: "yetki" }, 403);
      const r = await srv("rpc/push_due", { method: "POST", body: "{}" });
      if (!r.ok) return out({ error: "due " + r.status, detail: clip(await r.text(), 200) }, 500);
      const due: (Sub & { kind: string; st: number })[] = await r.json();
      const day = Math.floor(Date.now() / 86400000);
      const tot = { sent: 0, removed: 0, failed: 0 };
      for (const kind of Object.keys(DAILY)) {
        const grp = due.filter((d) => d.kind === kind);
        if (!grp.length) continue;
        // serideki sayıya göre ayrı mesaj
        const byStreak = new Map<number, Sub[]>();
        for (const d of grp) byStreak.set(d.st, [...(byStreak.get(d.st) ?? []), d]);
        for (const [st, subs] of byStreak) {
          const vs = DAILY[kind](st), v = vs[day % vs.length];
          const s = await sendAll(subs, { title: v.title, body: v.body, tag: "daily", url: "./" });
          tot.sent += s.sent; tot.removed += s.removed; tot.failed += s.failed;
        }
      }
      return out({ ok: true, due: due.length, ...tot });
    }

    if (mode === "announce" || mode === "test") {
      const who = await whoAdmin(req.headers.get("authorization") ?? "");
      if (!who.admin) return out({ error: "yetki" }, 403);
      const title = clip(j.title, 80), body = clip(j.body, 240);
      if (!title || !body) return out({ error: "Başlık ve metin gerekli." }, 400);
      const q = mode === "test"
        ? `push_subs?select=endpoint,p256dh,auth&user_id=eq.${who.uid}`
        : "push_subs?select=endpoint,p256dh,auth&announce=eq.true";
      const r = await srv(q);
      if (!r.ok) return out({ error: "subs " + r.status }, 500);
      const subs: Sub[] = await r.json();
      const s = await sendAll(subs, { title, body, tag: mode === "test" ? "test" : "announce", url: clip(j.url, 200) || "./" });
      return out({ ok: true, targets: subs.length, ...s });
    }
    return out({ error: "mode" }, 400);
  } catch (e) {
    return out({ error: clip((e as Error)?.message, 200) }, 500);
  }
});
