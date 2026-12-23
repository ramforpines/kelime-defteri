// Yazma / konuşma değerlendirmesi (Supabase Edge Function: pet-eval)
// Gerekli gizli anahtar (Edge Functions → Secrets): ANTHROPIC_API_KEY
// Model aşağıda sabit (ortam değişkeni okunmaz)
// Kota ve yetki: kullanıcının kendi oturumuyla pet_eval_take / pet_eval_save (supabase-pet-eval.sql) çağrılır.

const SB_URL = Deno.env.get("SUPABASE_URL") ?? "https://cqlcrwolgxrrrcyyluin.supabase.co";
const SB_PUB = "sb_publishable_UXoJCOF_Su6EjPdrIcpYVA_dYntzppl"; // uygulamadaki herkese açık anahtar
const AI_KEY = Deno.env.get("ANTHROPIC_API_KEY") ?? "";
const MODEL = "claude-haiku-5-5";

const CORS = {
"Access-Control-Allow-Origin": "*",
"Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
"Access-Control-Allow-Methods": "POST, OPTIONS",
};
const out = (o: unknown, status = 200) =>
new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });

async function rpc(name: string, args: unknown, auth: string) {
const r = await fetch(`${SB_URL}/rest/v1/rpc/${name}`, {
method: "POST",
headers: { apikey: SB_PUB, Authorization: auth, "Content-Type": "application/json" },
body: JSON.stringify(args),
});
const t = await r.text();
if (!r.ok) throw new Error(t || String(r.status));
return t ? JSON.parse(t) : null;
}

const clip = (s: unknown, n: number) => String(s ?? "").slice(0, n);

const EXAMS: Record<string, string> = { A2: "A2-level English", B1: "B1-level English", B2: "B2-level English", C1: "C1-level English" };
const NEXT: Record<string, string> = { A2: "B1", B1: "B2", B2: "C1", C1: "C2" };
const PREV: Record<string, string> = { A2: "A1", B1: "A2", B2: "B1", C1: "B2" };

function topicList(b: any) {
return (Array.isArray(b.topics) ? b.topics : []).slice(0, 80)
.map((t: any) => `${clip(t.id, 40)}: ${clip(t.t, 60)}`).join("\n");
}
function common(b: any, lv: string) {
return `Accuracy rules:
- Only list errors you are certain are wrong in standard English. Do NOT mark correct alternatives, British/American spelling variants, informal but acceptable style, or contractions as errors.
- "orig" must be copied exactly from the student's text. Do not invent errors to fill the list; an empty list is fine.
- Score against ${lv} level, not native level: a ${lv} candidate who communicates clearly with some errors can still get 3-4.
Feedback language: Turkish (explanations, summary, tips). Quote the student's words and corrections in English.
For each error give the grammar topic id from this list if one fits, otherwise null:
${topicList(b)}
Return ONLY a JSON object, no markdown.`;
}
function wPrompt(b: any, t: any, lv: string) {
const ex = EXAMS[lv] ?? EXAMS.B1;
return {
system: `You are an experienced ${ex} writing examiner. Assess the student's answer on these four criteria, each 0-5, interpreted for the ${lv} level:
Content: 5 = all content is relevant and the reader is fully informed; 3 = minor irrelevances or omissions, reader on the whole informed; 1 = irrelevances or misinterpretation, reader minimally informed; 0 = totally irrelevant.
Communicative Achievement: 5 = uses the conventions of the task effectively to hold the reader's attention and communicate ideas; 3 = conventions used in generally appropriate ways; 1 = communicates simple ideas in simple ways.
Organisation: 5 = well organised and coherent, using a variety of linking words and cohesive devices; 3 = connected and coherent, using basic linking words and a limited number of cohesive devices; 1 = connected using basic, high-frequency linking words.
Language: 5 = range of vocabulary and grammatical forms appropriate for ${lv}, used with a good degree of control, errors do not impede communication; 3 = vocabulary and grammar reasonably appropriate, errors noticeable but meaning clear; 1 = basic vocabulary and simple forms, errors may impede meaning at times.
Scores 4 and 2 are between the described bands. Be fair, consistent and accurate. ${common(b, lv)}`,
user: `TASK (Part ${clip(t.part, 2)}${t.genre ? " " + clip(t.genre, 20) : ""}, target ${clip(t.min, 4)}-${clip(t.max, 4)} words):
${clip(t.task, 1500)}

CONTENT POINTS THE ANSWER MUST COVER:
${clip(t.points, 600)}

STUDENT ANSWER (${clip(t.words, 6)} words):
"""${clip(t.text, 3500)}"""

JSON schema:
{"scores":{"content":0-5,"communicative":0-5,"organisation":0-5,"language":0-5},"level":"${PREV[lv] ?? "A2"}"|"${lv}"|"${NEXT[lv] ?? "C2"}","summary":"2-3 Turkish sentences","strengths":["Turkish, max 3"],"errors":[{"orig":"exact wrong phrase from the answer","fix":"corrected phrase","why":"short Turkish explanation","topic":"topic id or null"}],"improved":"the student's answer rewritten at strong ${lv} level, keeping their ideas","tips":["Turkish, max 3, concrete"]}
List at most 8 of the most important errors.`,
};
}
const sSystem = (b: any, lv: string) => `You are an experienced ${EXAMS[lv] ?? EXAMS.B1} speaking examiner. You receive automatic speech-recognition transcripts of a student's spoken answers. Transcripts may contain recognition mistakes, have no reliable punctuation and you cannot hear pronunciation: do not penalise punctuation, capitalisation or likely recognition errors, and do not score pronunciation. Score Grammar and Vocabulary, and Discourse Management (length, organisation, linking, relevance), each 0-5, interpreted for the ${lv} level. ${common(b, lv)}`;

function prompt(b: any) {
const lv = EXAMS[b.lv] ? b.lv : "B1";
if (b.kind === "w") {
return wPrompt(b, { part: b.part, genre: b.genre, task: b.task, points: b.points, text: b.text, words: b.words, min: b.min ?? 80, max: b.max ?? 130 }, lv);
}
return {
system: sSystem(b, lv),
user: `SPEAKING TASK (Part ${clip(b.part, 2)}):
${clip(b.task, 800)}

Time allowed: ${clip(b.limit, 4)} s. Student spoke for ${clip(b.dur, 4)} s.
TRANSCRIPT:
"""${clip(b.text, 2500)}"""

JSON schema:
{"scores":{"grammar_vocab":0-5,"discourse":0-5},"level":"${PREV[lv]}"|"${lv}"|"${NEXT[lv]}","summary":"2-3 Turkish sentences","strengths":["Turkish, max 3"],"errors":[{"orig":"phrase from transcript","fix":"better phrase","why":"short Turkish explanation","topic":"topic id or null"}],"improved":"a natural ${lv}-level answer built on the student's ideas","tips":["Turkish, max 3, concrete"]}
List at most 6 errors. If the transcript is empty or unrelated, say so in the summary and give 0 scores.`,
};
}
function sExamPrompt(b: any) {
const lv = EXAMS[b.lv] ? b.lv : "B1";
const items = (Array.isArray(b.s) ? b.s : []).slice(0, 20).map((x: any, i: number) =>
`#${i + 1} (Part ${clip(x.part, 2)}, ${clip(x.limit, 4)} s allowed, spoke ${clip(x.dur, 4)} s)\nQ: ${clip(x.task, 400)}\nA: """${clip(x.text, 1200)}"""`).join("\n\n");
return {
system: sSystem(b, lv),
user: `These are all the answers from one speaking test. Assess the whole performance.

${items}

JSON schema:
{"scores":{"grammar_vocab":0-5,"discourse":0-5},"level":"${PREV[lv]}"|"${lv}"|"${NEXT[lv]}","summary":"2-3 Turkish sentences","strengths":["Turkish, max 3"],"errors":[{"orig":"phrase from a transcript","fix":"better phrase","why":"short Turkish explanation","topic":"topic id or null"}],"improved":"a strong ${lv}-level model answer to the question where the student was weakest, starting with the question number","tips":["Turkish, max 3, concrete"]}
List at most 8 errors. Unanswered or empty answers lower the discourse score.`,
};
}

// Yıl sonu konuşma sınavı (hocaların formatı, 30 puan): Part 1 6, Part 2 12, Part 3 12. İstemci fmt:"final" gönderince kullanılır.
const F_PTS: Record<number, number> = { 1: 6, 2: 12, 3: 12 };
const F_GUIDE: Record<number, string> = {
1: "Part 1 (6 points): introduce yourself for about 2 minutes, no preparation. Expected: personal information, personality, free time, family and friends, education and future plans, in full sentences with reasons, examples or extra details. It should sound natural, not memorised.",
2: "Part 2 (12 points): two pictures, 1 minute preparation, 2 minutes speaking. Expected: describe both pictures (people, place, actions, feelings, atmosphere), compare them, say which one the student prefers and give at least two reasons.",
3: "Part 3 (12 points): give an opinion, 1 minute preparation, 2 minutes speaking. Expected: a clear opinion, two or three different ideas, each developed with a reason, explanation or example, and a short conclusion.",
};
function finalPrompt(items: any[], lv: string, b: any, guided: boolean) {
const parts = [...new Set(items.map((x) => x.part))];
return {
system: `You are a speaking examiner for the end-of-year English exam prepared by a school's own English teachers. Use only the teachers' criteria below, not the scale of any other exam. You receive automatic speech-recognition transcripts. Transcripts may contain recognition mistakes, have no reliable punctuation and you cannot hear pronunciation: do not penalise punctuation, capitalisation or likely recognition errors, and never score or comment on pronunciation.
${guided ? parts.map((n) => F_GUIDE[n]).join("\n") : "This is a short practice question: judge how well the answer fits the question and the time allowed."}
Score each part separately on three criteria, 0-5 each (half points allowed):
task (task achievement and fluency): 5 = does everything the task asks, ideas developed with reasons and examples, well linked, uses most of the time; 3 = does the main parts of the task but some ideas are short or undeveloped; 1 = very short or mostly off the task; 0 = no relevant answer.
vocabulary: 5 = varied and accurate words for the topic; 3 = enough words for the topic with repetition or some wrong choices; 1 = very limited; 0 = nothing to assess.
grammar: 5 = simple and some complex structures with good control; 3 = simple structures mostly correct, errors do not hide the meaning; 1 = frequent errors that hide the meaning; 0 = nothing to assess.
Very short answers, repetition of the same words, and opinions without reasons or examples lower the score. ${common(b, lv)}`,
user: `${items.map((x, i) => `#${i + 1} (Part ${x.part}, ${clip(x.limit, 4)} s allowed, spoke ${clip(x.dur, 4)} s)\nTASK: ${clip(x.task, 1200)}\nTRANSCRIPT: """${clip(x.text, 2500)}"""`).join("\n\n")}

JSON schema:
{"parts":[{"part":${parts.join("|")},"task":0-5,"vocabulary":0-5,"grammar":0-5,"note":"one short Turkish sentence explaining the score"}],"level":"${PREV[lv]}"|"${lv}"|"${NEXT[lv]}","summary":"2-3 Turkish sentences","strengths":["Turkish, max 3"],"errors":[{"orig":"phrase from a transcript","fix":"better phrase","why":"short Turkish explanation","topic":"topic id or null"}],"improved":"a natural ${lv}-level answer to the weakest part, built on the student's ideas","tips":["Turkish, max 3, concrete"]}
"parts" must have exactly one entry for each of these parts: ${parts.join(", ")}. List at most 8 errors. An empty transcript gets 0 on every criterion.`,
};
}
// puanları doğrular; eksik ya da bozuksa hata verir (yeniden sorulur). Boş bırakılan bölüm 0 alır.
function finalFix(res: any, items: any[]) {
const ns = [...new Set(items.map((x) => x.part))];
res.parts = ns.map((n) => {
if (!items.some((x) => x.part === n && words(x.text) >= 1)) return { part: n, task: 0, vocabulary: 0, grammar: 0, note: "Bu bölüm boş bırakıldı." };
const p = (Array.isArray(res.parts) ? res.parts : []).find((x: any) => Number(x?.part) === n);
const v = (k: string) => { const y = Number(p?.[k] ?? NaN); if (!Number.isFinite(y)) throw new Error("eksik puan " + n + " " + k); return Math.round(Math.max(0, Math.min(5, y)) * 2) / 2; };
return { part: n, task: v("task"), vocabulary: v("vocabulary"), grammar: v("grammar"), note: clip(p.note, 300) };
});
// eski sürümdeki istemciler için iki ölçütlü karşılık
const w = (f: (p: any) => number) => { let a = 0, t = 0; res.parts.forEach((p: any) => { const k = F_PTS[p.part] ?? 12; a += f(p) * k; t += k; }); return Math.round(a / t * 2) / 2; };
res.scores = { grammar_vocab: w((p) => (p.vocabulary + p.grammar) / 2), discourse: w((p) => p.task) };
return res;
}
const fItem = (x: any) => { const n = Math.round(Number(x.part)); return { part: n >= 1 && n <= 3 ? n : 3, limit: x.limit, dur: x.dur, task: x.task, text: x.text }; };

async function call(p: { system: string; user: string }, withTemp: boolean) {
const body: Record<string, unknown> = { model: MODEL, max_tokens: 4000, system: p.system, messages: [{ role: "user", content: p.user }] };
if (withTemp) body.temperature = 0;
return await fetch("https://api.anthropic.com/v1/messages", {
method: "POST",
headers: { "x-api-key": AI_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
body: JSON.stringify(body),
});
}
async function ask(p: { system: string; user: string }, ids: Set<string>, fix?: (r: any) => any) {
let withTemp = true, lastErr = "";
for (let k = 0; k < 3; k++) {
let r = await call(p, withTemp);
if (!r.ok) {
const t = (await r.text()).slice(0, 300);
if (r.status === 400 && withTemp && /temperature/i.test(t)) { withTemp = false; r = await call(p, false); if (r.ok) { /* devam */ } else throw new Error("ai " + r.status + " " + (await r.text()).slice(0, 300)); }
else if (r.status === 429 || r.status >= 500) { lastErr = "ai " + r.status + " " + t; await new Promise((z) => setTimeout(z, 1500)); continue; }
else throw new Error("ai " + r.status + " " + t);
}
try {
const j = await r.json();
const txt = (j.content ?? []).map((c: any) => c.text ?? "").join("");
const s = txt.indexOf("{"), e = txt.lastIndexOf("}");
const res = JSON.parse(txt.slice(s, e + 1));
(res.errors ?? []).forEach((x: any) => { if (x.topic && !ids.has(x.topic)) x.topic = null; });
return fix ? fix(res) : res;
} catch (e) { lastErr = "json " + String((e as Error).message).slice(0, 120); }
}
throw new Error(lastErr || "ai");
}
const words = (t: unknown) => String(t ?? "").trim().split(/\s+/).filter(Boolean).length;

Deno.serve(async (req) => {
if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
if (req.method !== "POST") return out({ error: "method" }, 405);
const auth = req.headers.get("Authorization") ?? "";
if (!auth.startsWith("Bearer ")) return out({ error: "auth" }, 401);
if (!AI_KEY) return out({ error: "setup" }, 500);
let b: any;
try { b = await req.json(); } catch { return out({ error: "bad" }, 400); }
if (b.kind !== "w" && b.kind !== "s" && b.kind !== "x") return out({ error: "bad" }, 400);
if (b.kind !== "x" && words(b.text) < 5) return out({ error: "short" }, 400);
if (b.kind === "x") {
const ws = (Array.isArray(b.w) ? b.w : []).filter((t: any) => words(t.text) >= 5).slice(0, 3);
const ss = (Array.isArray(b.s) ? b.s : []).filter((t: any) => words(t.text) >= 1);
if (!ws.length && !ss.length) return out({ error: "short" }, 400);
}

let take: any;
try { take = await rpc("pet_eval_take", { p_kind: b.kind, p_task: clip(b.id, 40) }, auth); }
catch (e) {
const m = String((e as Error).message);
return out({ error: /limit/.test(m) ? "limit" : /not allowed|JWT|jwt/.test(m) ? "auth" : "db" }, /limit/.test(m) ? 429 : 403);
}

try {
const ids = new Set<string>((Array.isArray(b.topics) ? b.topics : []).map((t: any) => t.id));
let res: any;
if (b.kind === "x") {
const lv = EXAMS[b.lv] ? b.lv : "B1";
const wl = (Array.isArray(b.w) ? b.w : []).slice(0, 4);
const ss = (Array.isArray(b.s) ? b.s : []).filter((t: any) => words(t.text) >= 1);
const fs = (Array.isArray(b.s) ? b.s : []).slice(0, 6).map(fItem);
const [w, s] = await Promise.all([
Promise.all(wl.map((t: any) => words(t.text) >= 5 ? ask(wPrompt(b, t, lv), ids) : Promise.resolve(null))),
!ss.length ? Promise.resolve(null) : b.fmt === "final" ? ask(finalPrompt(fs, lv, b, true), ids, (r) => finalFix(r, fs)) : ask(sExamPrompt(b), ids),
]);
res = { w, s };
} else if (b.kind === "s" && b.fmt === "final") {
const it = [fItem(b)];
res = await ask(finalPrompt(it, EXAMS[b.lv] ? b.lv : "B1", b, clip(b.id, 4) === "fin-"), ids, (r) => finalFix(r, it));
} else {
res = await ask(prompt(b), ids);
}
await rpc("pet_eval_save", { p_id: take.id, p_out: res }, auth).catch(() => {});
return out({ ok: true, left: take.left, res });
} catch (e) {
console.error(e);
await rpc("pet_eval_save", { p_id: take.id, p_out: null }, auth).catch(() => {}); // hak geri verilir
return out({ error: "ai", detail: String((e as Error).message ?? e).slice(0, 240) }, 502);
}
});
