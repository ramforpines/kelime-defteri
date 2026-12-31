-- Sınavlardan lig puanı (4.229.0). Puan sunucuda hesaplanır: okuma ve dinleme cevap anahtarıyla, konuşma kayıtlı yapay zekâ sonucuyla.
-- puan = 100 üzerinden not × seviye katsayısı (A2 1, B1 1,5, B2 2, C1 2,5); 40'ın altı puan getirmez. Her sınav bir kez.
-- Anahtarlar: node tools/sinav/anahtar.js (yeni sınav eklenince yeniden çalıştırılır).
create table if not exists public.exam_keys (
  exam_id text not null, v int not null default 0, r int[] not null, l int[] not null,
  primary key (exam_id, v)
);
alter table public.exam_keys enable row level security;
revoke all on public.exam_keys from anon, authenticated;

create table if not exists public.exam_points (
  user_id uuid not null references auth.users(id) on delete cascade,
  exam_id text not null, note numeric not null, pts int not null, granted_at timestamptz not null default now(),
  primary key (user_id, exam_id)
);
alter table public.exam_points enable row level security;
revoke all on public.exam_points from anon, authenticated;

-- 35 soruluk bölümün doğru sayısı
create or replace function public.exam_count(p_key int[], p_ans jsonb) returns int
language sql immutable set search_path = public as $$
  select count(*)::int from unnest(p_key) with ordinality k(a, i)
  where jsonb_typeof(p_ans->(k.i::int - 1)) = 'number' and p_ans->>(k.i::int - 1) = k.a::text;
$$;

-- konuşma puanı (30): uygulamadaki spPartPt ile aynı hesap
create or replace function public.exam_speak(p_s jsonb) returns numeric
language sql immutable set search_path = public as $$
  select least(30, coalesce(sum(round((case when x->>'part' = '1' then 6 else 12 end) * (
      select sum(case when jsonb_typeof(x->c) = 'number' then greatest(0, least(5, (x->>c)::numeric)) else 0 end)
      from unnest(array['task','vocabulary','grammar']) c) / 15 * 2) / 2), 0))
  from jsonb_array_elements(case when jsonb_typeof(p_s->'parts') = 'array' then p_s->'parts' else '[]'::jsonb end) x;
$$;

-- bitmiş ve konuşması değerlendirilmiş sınavların puanını işler, kullanıcının tüm sınav puanlarını döndürür
create or replace function public.exam_points_claim()
returns table(exam_id text, note numeric, pts int, granted_at timestamptz)
language plpgsql security definer set search_path = public as $$
#variable_conflict use_column
declare uid uuid := auth.uid(); q record; sp jsonb; nt numeric;
begin
  if uid is null or not public.is_approved() then raise exception 'not allowed'; end if;
  for q in
    select e.exam_id, e.state, e.result, e.finished_at, k.r, k.l
    from public.exam_runs e
    join public.exam_keys k on k.exam_id = e.exam_id and k.v::text = coalesce(e.state->>'v', '0')
    where e.user_id = uid and e.status = 'done' and e.result ? 'ai'
      and not exists (select 1 from public.exam_points p where p.user_id = uid and p.exam_id = e.exam_id
                        and (p.pts > 0 or p.granted_at >= e.finished_at))   -- puansız kalan sınav yönetici sıfırlarsa yeniden sayılır
  loop
    sp := null;
    select ev.output->'s' into sp from public.pet_evals ev
     where ev.user_id = uid and ev.kind = 'x' and ev.task = q.exam_id and ev.output is not null
       and ev.created_at >= q.finished_at - interval '1 minute' order by ev.created_at limit 1;
    if sp is null then sp := q.result->'ai'->'s'; end if;   -- değerlendirme kaydı yazılamamışsa sınavdaki sonuç
    nt := round(public.exam_count(q.r, q.state->'sec'->'R'->'ans') * 2)::numeric / 2
        + round(public.exam_count(q.l, q.state->'sec'->'L'->'ans') * 2)::numeric / 2
        + coalesce(public.exam_speak(sp), 0);
    insert into public.exam_points(user_id, exam_id, note, pts) values (uid, q.exam_id, nt,
      case when nt < 40 then 0 else round(nt * case left(q.exam_id, 2) when 'a2' then 1 when 'b1' then 1.5 when 'b2' then 2 when 'c1' then 2.5 else 0 end)::int end)
    on conflict (user_id, exam_id) do update set note = excluded.note, pts = excluded.pts, granted_at = now() where exam_points.pts = 0;
  end loop;
  -- ilerlemesi sıfırlanan kullanıcıya eski sınav puanları geri yazılmaz
  return query select p.exam_id, p.note, p.pts, p.granted_at from public.exam_points p
    where p.user_id = uid and p.granted_at > coalesce((select pr.reset_at from public.profiles pr where pr.user_id = uid), '-infinity'::timestamptz);
end $$;
revoke all on function public.exam_points_claim() from public, anon;
revoke all on function public.exam_count(int[], jsonb) from public, anon, authenticated;
revoke all on function public.exam_speak(jsonb) from public, anon, authenticated;
grant execute on function public.exam_points_claim() to authenticated;

-- Koruma tetikleyicisi: supabase-dp-neg.sql'deki sürüm + sınav puanı payı (ex)
create or replace function public.scores_guard() returns trigger
language plpgsql security definer set search_path = public as $$
declare
  isad boolean := exists(select 1 from public.admins where user_id = new.user_id);
  el numeric; nm text; n2 text; dmax numeric; ex numeric := 0;
begin
  new.updated_at := now();   -- istemci saatine güvenilmez
  new.name := btrim(regexp_replace(new.name, '[\x01-\x1f\x7f\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]', '', 'g'));
  if char_length(new.name) < 2 then new.name := (select username from public.profiles where user_id = new.user_id); end if;
  if not isad then
    n2 := public.norm_name(new.name);
    if public.reserved_name(new.name)
       or exists(select 1 from public.admins a join public.profiles p on p.user_id = a.user_id
                 left join public.scores s on s.user_id = a.user_id
                 where public.norm_name(p.username) = n2 or public.norm_name(s.name) = n2) then
      insert into public.security_log(user_id, kind, detail) values (new.user_id, 'ad_taklidi', left(new.name, 40));
      new.name := (select username from public.profiles where user_id = new.user_id);
    end if;
  end if;
  if tg_op = 'INSERT' then
    if not isad and not exists (select 1 from public.scores s0 where s0.user_id = new.user_id)
       and (new.ap > 500 or new.ans > 1500 or new.lrn > 400 or new.st > 3) then
      insert into public.security_log(user_id, kind, detail) values (new.user_id, 'ilk_kayit_sinir', format('ap=%s ans=%s lrn=%s st=%s', new.ap, new.ans, new.lrn, new.st));
      new.ap := least(new.ap, 500); new.ans := least(new.ans, 1500); new.cor := least(new.cor, new.ans);
      new.lrn := least(new.lrn, 400); new.st := least(new.st, 3);
      new.dp := least(new.dp, 500); new.wp := least(new.wp, 500); new.da := least(new.da, 1500); new.dc := least(new.dc, new.da); new.wa := least(new.wa, 1500); new.wc := least(new.wc, new.wa);
    end if;
  elsif not isad then
    el := greatest(extract(epoch from (now() - old.updated_at)), 5);
    -- sunucunun son kayıttan beri verdiği sınav puanı sıçrama sayılmaz
    select coalesce(sum(pts), 0) into ex from public.exam_points where user_id = new.user_id and granted_at > old.updated_at - interval '10 minutes';
    if new.ap - old.ap > 150 + ex + el * 3 then
      dmax := old.ap + 150 + ex + el * 3;
      insert into public.security_log(user_id, kind, detail) values (new.user_id, 'puan_sicramasi', format('ap %s -> %s (izin %s), %s sn', old.ap, new.ap, round(dmax), round(el)));
      new.ap := dmax;
    end if;
    if new.ans - old.ans > 60 + el * 3 then
      insert into public.security_log(user_id, kind, detail) values (new.user_id, 'soru_sicramasi', format('ans %s -> %s, %s sn', old.ans, new.ans, round(el)));
      new.ans := old.ans + (60 + el * 3)::int; new.cor := least(new.cor, new.ans);
    end if;
    if new.lrn - old.lrn > 40 + el then
      insert into public.security_log(user_id, kind, detail) values (new.user_id, 'ogrenme_sicramasi', format('lrn %s -> %s, %s sn', old.lrn, new.lrn, round(el)));
      new.lrn := old.lrn + (40 + el)::int;
    end if;
    if new.dp - (case when new.dk is not distinct from old.dk then greatest(old.dp, 0) else 0 end) > 150 + ex + el * 3 then
      new.dp := (case when new.dk is not distinct from old.dk then greatest(old.dp, 0) else 0 end) + 150 + ex + el * 3; end if;
    if new.wp - (case when new.wk is not distinct from old.wk then old.wp else 0 end) > 150 + ex + el * 3 then
      new.wp := (case when new.wk is not distinct from old.wk then old.wp else 0 end) + 150 + ex + el * 3; end if;
    if new.da - (case when new.dk is not distinct from old.dk then old.da else 0 end) > 60 + el * 3 then
      new.da := ((case when new.dk is not distinct from old.dk then old.da else 0 end) + 60 + el * 3)::int; new.dc := least(new.dc, new.da); end if;
    if new.wa - (case when new.wk is not distinct from old.wk then old.wa else 0 end) > 60 + el * 3 then
      new.wa := ((case when new.wk is not distinct from old.wk then old.wa else 0 end) + 60 + el * 3)::int; new.wc := least(new.wc, new.wa); end if;
    if new.st - old.st > 2 + el / 86400 then new.st := old.st + (2 + el / 86400)::int; end if;
  end if;
  return new;
end $$;
