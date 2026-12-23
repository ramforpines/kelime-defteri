// Web Push gönderimi (Supabase Edge Function: send-push). verify_jwt KAPALI: yetkilendirmeyi kendisi yapar.
//  mode "daily"    : yalnızca cron (x-cron-secret) çağırır; push_due2() ile saati gelenlere: akşam herkese, öğle yalnızca o gün çalışmamışlara (en çok 2/gün)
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

// ==BEGIN PICK==
type Msg = { title: string; body: string };
type M = [string, string];
const TOPICS = ["test", "gram", "exam", "duel", "word", "review", "rank"] as const;
type Topic = typeof TOPICS[number] | "pl";

// Seri / geri dön mesajları (gün sayısına göre dönüşümlü)
const STREAK = (st: number): M[] => [
  [`🔥 ${st} günlük serin bitmek üzere!`, "Bugünkü hedefi tamamla, seriyi koru."],
  [`🔥 ${st} gün üst üste, bugün bozma`, "Birkaç dakika yeter. Hadi bugünkü hedefe."],
  [`⏳ Serin için son saatler: ${st} gün`, "Hedefe az kaldı mı, hiç başlamadın mı? Fark etmez, şimdi başla."],
  [`🔥 ${st} günlük seri sana güveniyor`, "Bugün de çalış, zinciri kırma."],
];
const BACK: M[] = [
  ["👋 Seni özledik!", "Kelime Defteri'nde kaldığın yerden devam edelim. 5 dakika yeter."],
  ["👋 Uzun zaman oldu", "Birkaç kelimeyle geri dön, ilerlemen seni bekliyor."],
  ["🌱 Kaldığın yer hâlâ duruyor", "Bugün tek bir kısa test bile yeniden ısınmaya yeter."],
  ["💬 İngilizcen paslanmadan dön", "Birkaç soru çöz, hemen hatırlayacaksın."],
];

// Konu başına 7 (asal) değişken: aynı kullanıcıya aynı metin en az 7 tekrar sonra gelir.
// auto: bugünkü hedef bitmemiş · extra: hedef bitmiş (bonus / merak / rekabet)
const POOL: Record<Exclude<Topic, "pl">, { auto: M[]; extra: M[] }> = {
  test: {
    auto: [
      ["📝 Bugünün testi hazır", "30 soruluk karışık test seni bekliyor. Başlamak için dokun."],
      ["⚡ 30 soru, 1 deneme", "Bugünün testini çöz, günü eksiksiz kapat."],
      ["🎯 Kaç doğru yapacaksın?", "Bugünün testinde kendi rekorunu dene."],
      ["🤔 Bu kelimeyi biliyor musun?", "Bugünün testinde tekrar zamanı gelen kelimeler var. Bir bak."],
      ["☕ Bir kahve süresi yeter", "Bugünün testi birkaç dakikada biter. Hadi başla."],
      ["🧩 Kelime, gramer, kalıp: hepsi bir testte", "Bugünün testi bugün için hazır."],
      ["🚀 Günün ilk adımı: Bugünün testi", "Başla, gerisi kolay gelir."],
    ],
    extra: [
      ["🌟 Bugünkü hedefin tamam, bir tur daha?", "Bugünün testini çözmediysen şimdi tam zamanı."],
      ["🏁 Hedefi bitirdin, peki rekor?", "Bir test daha çöz, yanlışlarını kapat."],
      ["🧠 Beyin ısındı, devam!", "Bugünün testinde yeni kelimeler seni bekliyor."],
      ["😎 Bugünü erken kapattın", "İstersen bir test daha, hiç yoksa bir bak."],
      ["🔁 Bir tur daha ister misin?", "Çözdüklerin pekişsin: Bugünün testine göz at."],
      ["✨ Hedef tamam, merak devam", "Bugünün testinde bilmediğin bir kelime çıkabilir."],
      ["🎲 Şansını dene", "Bugünün testi karışık sorularla hazır. Kaçını bileceksin?"],
    ],
  },
  gram: {
    auto: [
      ["❌ I am agree  →  ✅ I agree", "Gramerde sık yapılan hataları Gramer bölümünde keşfet."],
      ["📘 Bugün tek bir gramer konusu", "Konu anlatımını oku, sonra soruları çöz. A1'den C2'ye hepsi hazır."],
      ["🧐 'Informations' diye bir şey yok", "Information sayılamaz bir isimdir. Böyle kurallar Gramer'de."],
      ["⏱️ 5 dakikada bir gramer konusu", "Sık yapılan hatalar ve örneklerle kısa konu anlatımı."],
      ["🤓 Since mi, for mu?", "I've lived here ___ 2019 / ___ five years. Cevabı Gramer'de bul."],
      ["🛠️ Gramer tamir saati", "Karıştırdığın bir konuyu seç, hatalarını gör, soru çöz."],
      ["📖 Present Perfect kafa mı karıştırıyor?", "Past Simple ile farkı Gramer bölümünde örneklerle anlatılıyor."],
    ],
    extra: [
      ["🎓 Hedef tamam, şimdi bir gramer ustalığı", "Gramer'de bir konu seç, hatalarını kapat."],
      ["❌ I look forward to see  →  ✅ to seeing", "Bu tür tuzakların hepsi Gramer bölümünde."],
      ["🧠 Bunu biliyor muydun?", "'Advice' sayılamaz: a piece of advice. Gramer'de daha fazlası var."],
      ["📚 Fazladan gramer, fazladan fark", "Bugün bir konu daha çalış, cümlelerin oturur."],
      ["🔎 Fewer mı, less mi?", "Sayılabilen isimlerle fewer kullanılır. Gramer bölümünde pekiştir."],
      ["🧩 Gramer bulmacası", "Bir konu aç, örnekleri incele, soruları çöz."],
      ["😏 Ya doğru cümleyi kurduysan?", "Gramer sorularıyla kendini sına."],
    ],
  },
  exam: {
    auto: [
      ["🏆 Sınav moduna geç", "Yıl sonu sınavının formatında dinleme, okuma ve konuşma seni bekliyor."],
      ["🎧 Dinleme sınavına var mısın?", "Sınav bölümünde gerçek sınav formatında bir deneme çöz."],
      ["📝 Gerçek sınav havası", "Sınavlar bölümünde bir deneme çöz, seviyeni gör."],
      ["🔥 Bugün zor olanı seç", "Sınavlar bölümünde bir bölüm çöz, eksiklerini öğren."],
      ["🗣️ Konuşma bölümü de var", "Sınavlarda konuşman hocaların ölçütlerine göre yapay zekâyla puanlanır."],
      ["📈 Hazırlık yapmanın tam zamanı", "Sınavlar bölümünden bir seviye seç, bir bölüme başla."],
      ["🎯 Okuma sınavı kaç yapar?", "Sınavlar'da bir bölüm çöz, bölüm puanını gör."],
    ],
    extra: [
      ["🏆 Hedef tamam, sıra büyük sınavda", "Yıl sonu sınavının formatında bir bölüm çöz, puanını gör."],
      ["🎧 Dinleme kulağını dene", "Sınav bölümünde gerçek formatta dinleme soruları var."],
      ["📝 Bugün kendini sınav ortamında dene", "Sınavlar bölümünden bir seviye seç."],
      ["🧗 Zorluk seviyesini yükselt", "Sınavlar bölümünde dinleme, okuma ve konuşma bölümleri var."],
      ["🗣️ Konuşmanı yapay zekâ puanlasın", "Sınavlarda konuşma bölümü 30 puan. Kaç alacağını gör."],
      ["📊 Sınav puanın merak ediliyor", "Bir bölüm çöz, bölüm puanlarını ve seviyeni gör."],
      ["💪 Bugünkü enerjini sınava ver", "Sınavlar'da kendi seviyende bir bölüme başla."],
    ],
  },
  duel: {
    auto: [
      ["⚔️ Düelloya var mısın?", "Rakibini bul, hızlı sorularla yen. Kazanırken öğrenirsin."],
      ["🥊 Biri seni bekliyor", "Düello lobisine gir, rakip bul."],
      ["🏅 Dereceli düello seni bekliyor", "Ligini yükseltmek için dereceli düelloda yarış."],
      ["⏱️ Hızlı cevap kazanır", "Düelloda rakibinle aynı sorulara yarışırsın. Hazır mısın?"],
      ["🤺 Bugün birini yen", "Düelloya gir ve kelime bilgini göster."],
      ["🔥 Isınma turu gerekli mi?", "Düelloya gir, ilk sorulardan hızlıca gör."],
      ["🎮 Test sıkıldıysa düello var", "Aynı sorular, daha çok heyecan. Hadi düelloya."],
    ],
    extra: [
      ["⚔️ Hedefi bitirdin, şimdi meydan oku", "Düelloya gir, bilgini bir rakibe karşı dene."],
      ["🏅 Ligler seni bekliyor", "Dereceli düelloda yarış, ligini yükselt."],
      ["🥇 Bugünkü formundan faydalan", "Isındın, düelloya tam zamanı."],
      ["🤺 Rakibin hazır mı?", "Düello lobisine gir ve eşleş."],
      ["⏱️ Hızlısın, ya rakibin?", "Düelloda aynı sorulara yarışırsın. Hadi göster."],
      ["🔥 Bir düello daha?", "Kelime bilgini yarışta pekiştir."],
      ["😈 Rakipleri korkut", "Düelloya gir, bir galibiyet al."],
    ],
  },
  word: {
    auto: [
      ["📖 Günün kelimesi: serendipity", "Tesadüfen güzel bir şey bulmak. Sözlükte ve testlerde daha çok kelime var."],
      ["🔤 'Actually' aslında ne demek?", "'Şu anda' değil, 'aslında'. Sözlükte benzer tuzak kelimeleri ara."],
      ["💡 Bugünkü yeni kelimen: resilient", "Dirençli demek. Sözlükte yeni kelimeler keşfet."],
      ["🔎 Bir kelime ara, bir kelime öğren", "Sözlük'te binlerce kelime örnek cümleleriyle seni bekliyor."],
      ["🗣️ 'Meticulous' ne demek?", "Titiz. Sözlük'ten bir kelime seç, örneğini oku."],
      ["📚 Kelime hazneni büyüt", "Sözlük'ten bugün 3 kelime seç ve kaydet."],
      ["🧠 'Thrive' bilir misin?", "Gelişmek, serpilmek. Sözlük'te yeni kelimeler seni bekliyor."],
    ],
    extra: [
      ["🌟 Hedef tamam, kelime avı başlasın", "Sözlük'ten bir kelime seç, örnek cümlelerini oku."],
      ["📖 'Ubiquitous' ne demek?", "Her yerde bulunan. Sözlük'te benzerlerini keşfet."],
      ["🔤 'Library' kitapçı değil!", "Kütüphane demek. Sözlük'te başka tuzak kelimeler ara."],
      ["💡 Şimdi bir kelime kaydet", "Sözlük'te beğendiğin kelimeyi ☆ ile Kaydedilenler'e ekle."],
      ["🧠 'Ephemeral' bilir misin?", "Kısa ömürlü, geçici. Sözlük'ten kelime avına devam."],
      ["🔎 Merakın kelimelerde mi?", "Sözlük'te ara, örnekleri oku, bir tane ezberle."],
      ["🗝️ 'Eloquent' ne anlama gelir?", "Etkili ve akıcı konuşan. Sözlük'te yeni kelimeler var."],
    ],
  },
  review: {
    auto: [
      ["🔁 Tekrar zamanı gelen kelimeler var", "Unutmadan Tekrar sekmesinde pekiştir."],
      ["🧠 Unutma eğrisine meydan oku", "Tekrar bölümünde zamanı gelen kelimelerini çöz."],
      ["⏰ Bu kelimeler bugün sırada", "Tekrar sekmesi hangi kelimeleri çalışman gerektiğini gösterir."],
      ["♻️ Öğrendiklerin kalıcı olsun", "Kısa bir tekrar, uzun süreli hafıza demek."],
      ["🎯 Yanlışlarını kapatma günü", "Tekrar sekmesinde unutmuş olabileceğin kelimeler bekliyor."],
      ["🤔 Hatırlıyor musun?", "Tekrar bölümünde eski kelimelerini bir kez daha dene."],
      ["💪 Tekrar ustası ol", "Birkaç soru, günün kazancını sabitler."],
    ],
    extra: [
      ["🌟 Hedef tamam, şimdi pekiştir", "Tekrar sekmesinde zamanı gelen kelimeler olabilir."],
      ["🧠 Öğrendiklerini sabitle", "Kısa bir tekrar, uzun süreli hatırlama demek."],
      ["🔁 Bir kelime daha unutulmadan", "Tekrar bölümüne göz at."],
      ["♻️ Eski kelimelerin selam gönderdi", "Tekrar sekmesi onları yeniden sorar."],
      ["🤔 Hâlâ hatırlıyor musun?", "Tekrar bölümünde birkaç eski kelimeyi dene."],
      ["🏋️ Hafıza antrenmanı", "Tekrar sekmesinde kısa bir tur yeter."],
      ["🎯 Zayıf noktaları yakala", "Tekrar bölümünde unuttuğun kelimeler seni bekliyor."],
    ],
  },
  rank: {
    auto: [
      ["🏆 Bu hafta kaçıncısın?", "Sıralamalar'da yerini gör, bugün birkaç soru çöz."],
      ["👀 Rakiplerin çalışıyor", "Sıralamalar'a bak, bugün biraz çalışarak yeni yerini gör."],
      ["📊 Günlük, haftalık, tüm zamanlar", "Hangi listede ön plandasın? Sıralamalar'a göz at."],
      ["🥇 Liderliğe ne kadar kaldı?", "Sıralamalar'da günlük ve haftalık listelere göz at."],
      ["🔥 Birkaç soru yeri değiştirir", "Sıralamalar'a bak, sonra bir test çöz."],
      ["🏅 Ligini biliyor musun?", "Sıralamalar'da ligini ve yerini gör."],
      ["🎯 Bugün listeye girmek ister misin?", "Önce Sıralamalar'a bak, sonra bir test çöz."],
    ],
    extra: [
      ["🥇 Hedefi bitirdin, listede neredesin?", "Sıralamalar'da bugünkü yerine bak."],
      ["📊 Haftalık listede yerin ne?", "Sıralamalar'da yerini ve ligini gör."],
      ["👑 Zirvede kim var?", "Sıralamalar'a bak, belki yarın sen çıkarsın."],
      ["🏆 Bugünkü çabanın sonucu", "Sıralamalar'da kendini rakiplerle karşılaştır."],
      ["👀 Kim seni geçti, kimi geçtin?", "Sıralamalar'a göz at."],
      ["🏅 Ligler yarışıyor", "Sıralamalar'da ligindeki yerini gör."],
      ["🎯 Zirve ne kadar uzak?", "Sıralamalar'da haftalık listeye bak."],
    ],
  },
};

// Seviye tespiti: hiç yapmamış → davet; son sınav ≥21 gün önceyse → yeniden ölç. İki kipte de ortak (hedef baskısı yok).
const PL: { never: M[]; due: M[] } = {
  never: [
    ["🧭 İngilizce seviyen ne?", "Seviye tespiti ile A1'den C2'ye nerede olduğunu öğren."],
    ["🔍 Gerçek seviyeni keşfet", "Sınav bölümündeki Seviye tespiti: kelime, gramer, okuma, dinleme, yazma."],
    ["🎯 Nereden başlamalı?", "Seviye tespitini çöz, sana uygun yolu gör."],
    ["📏 Seviyeni ölçelim mi?", "12 bölümlü Seviye tespitiyle güçlü ve zayıf yönlerini gör."],
    ["🧪 İngilizce röntgeni", "Seviye tespiti, eksiklerini ve gelişim alanlarını gösterir."],
    ["🤔 B1 misin, B2 mi?", "Seviye tespitiyle öğren. Yazını yapay zekâ değerlendirir."],
    ["🚀 İlk adım: seviyeni bil", "Sınav bölümünde Seviye tespitini başlat."],
  ],
  due: [
    ["📈 21 gün doldu, gelişimini ölç", "Seviye tespitini yeniden çöz, ne kadar ilerlediğini gör."],
    ["🧭 Seviyen değişti mi?", "Seviye tespiti yeniden açıldı. Bir önceki sonucunla kıyasla."],
    ["🔍 Kendinle yarış", "Seviye tespitini tekrar çöz, gelişimini grafikte gör."],
    ["⏳ Ölçüm zamanı", "Son seviye tespitinin üzerinden 21 gün geçti. Yeniden dene."],
    ["📊 Gelişim grafiğin seni bekliyor", "Seviye tespitini tamamla, ilerlemeni gör."],
    ["💪 Son üç haftada ne kadar öğrendin?", "Seviye tespiti ile cevabı gör."],
    ["🎯 Yeni sonuç, yeni hedef", "Seviye tespitini yenile, sıradaki seviyeyi planla."],
  ],
};

const hash = (s: string) => { let h = 5381; for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0; return h; };
type Due = { user_id: string; kind: string; st: number; dc?: number; pl_due?: boolean; pl_never?: boolean; exam_done?: number };

// Kullanıcı ve güne göre konu + metin. dn: İstanbul gün numarası.
function pickMessage(d: Due, dn: number): { topic: string; title: string; body: string } {
  const h = hash(d.user_id), x = dn + h + (d.kind === "noon" ? 3 : 0);   // öğle bildirimi akşamkinden farklı konuda
  if (d.kind === "streak") { const v = STREAK(d.st); const m = v[dn % v.length]; return { topic: "test", title: m[0], body: m[1] }; }
  if (d.kind === "back") { const m = BACK[dn % BACK.length]; return { topic: "today", title: m[0], body: m[1] }; }
  const extra = d.kind === "extra";
  // Taban: her gün bir sonraki konu (7 gün sonra aynı konu, metin bir sonrakine geçer). Üstüne kişisel öncelikler.
  // Seviye tespiti süresi dolmuşsa 3 günde bir (adım 3: 7 metin de dönüşür). Hiç sınav çözmemişse 5 günde bir sınav
  // (yalnızca ±2 gün içinde zaten sınav yoksa, böylece üst üste aynı konu gelmez).
  let topic: Topic = TOPICS[x % TOPICS.length], v = (Math.floor(x / 7) + (h >>> 5)) % 7;
  if (d.pl_due) { if (x % 3 === 0) { topic = "pl"; v = x % 7; } }
  else if ((d.exam_done ?? 0) === 0 && x % 5 === 1 && [-2, -1, 1, 2].every((o) => TOPICS[(x + o) % 7] !== "exam")) { topic = "exam"; v = x % 7; }
  const m = topic === "pl" ? (d.pl_never ? PL.never : PL.due)[v] : POOL[topic][extra ? "extra" : "auto"][v];
  return { topic, title: m[0], body: m[1] };
}
// ==END PICK==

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
      const r = await srv("rpc/push_due2", { method: "POST", body: "{}" });
      if (!r.ok) return out({ error: "due " + r.status, detail: clip(await r.text(), 200) }, 500);
      const due: (Sub & Due)[] = await r.json();
      const dn = Math.floor((Date.now() + 3 * 3600000) / 86400000);   // İstanbul günü
      const tot = { sent: 0, removed: 0, failed: 0 };
      // Her kullanıcı için konu + metin seç; aynı içeriği alanları tek gönderimde topla
      const groups = new Map<string, { payload: Record<string, string>; subs: Sub[] }>();
      for (const d of due) {
        const m = pickMessage(d, dn);
        const url = `./?go=${m.topic}`, key = m.title + "|" + m.body + "|" + url;
        const g = groups.get(key) ?? { payload: { title: m.title, body: m.body, tag: "daily", url }, subs: [] };
        g.subs.push(d); groups.set(key, g);
      }
      for (const g of groups.values()) {
        const s = await sendAll(g.subs, g.payload);
        tot.sent += s.sent; tot.removed += s.removed; tot.failed += s.failed;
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
