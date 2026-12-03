-- Dosya: supabase-pl3.sql
-- Kelime Defteri: yapay zekâ kullanım/hata takibi (yönetici paneli) + seviye tespiti yazmasının günlük haktan ayrılması.
-- SQL Editor'da bir kez çalıştır (supabase-sinav.sql ve supabase-pl2.sql'den sonra).

-- 1) Yapay zekâ hataları: uygulama değerlendirme başarısız olunca kaydeder (bakiye bitti, model hatası, bağlantı…)
create table if not exists public.ai_errs (
  id bigint generated always as identity primary key,
  user_id uuid references auth.users(id) on delete cascade,
  kind text, code text, detail text,
  created_at timestamptz not null default now()
);
create index if not exists ai_errs_at_idx on public.ai_errs(created_at desc);
alter table public.ai_errs enable row level security;
revoke all on public.ai_errs from anon, authenticated;

create or replace function public.ai_err_log(p_kind text, p_code text, p_detail text default null)
returns void language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid();
begin
  if uid is null then return; end if;
  if (select count(*) from public.ai_errs where user_id = uid and created_at > now() - interval '1 hour') >= 20 then return; end if;
  insert into public.ai_errs(user_id, kind, code, detail) values (uid, left(coalesce(p_kind,''),10), left(coalesce(p_code,''),20), left(coalesce(p_detail,''),240));
end $$;
revoke all on function public.ai_err_log(text, text, text) from public, anon;
grant execute on function public.ai_err_log(text, text, text) to authenticated;

-- 2) Seviye tespiti yazması (görev kimliği 'pl-…') günlük değerlendirme hakkından düşmez; onun yerine 21 günde en çok 2 (yönetici 10)
create or replace function public.pet_eval_left() returns int
language plpgsql security definer stable set search_path = public as $$
declare uid uuid := auth.uid(); lim int; used int;
begin
  if uid is null then return 0; end if;
  lim := case when exists(select 1 from public.admins where user_id = uid) then 3 else 1 end;
  select count(*) into used from public.pet_evals
   where user_id = uid and coalesce(task, '') not like 'pl-%'
     and created_at >= (date_trunc('day', now() at time zone 'Europe/Istanbul') at time zone 'Europe/Istanbul');
  return greatest(lim - used, 0);
end $$;

create or replace function public.pet_eval_take(p_kind text, p_task text default null) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); l int; nid bigint; mx int; used int;
begin
  if uid is null or not public.is_approved() then raise exception 'not allowed'; end if;
  if p_kind not in ('w','s','x') then raise exception 'bad kind'; end if;
  perform pg_advisory_xact_lock(hashtext('pet_eval:' || uid::text));
  if p_kind = 'w' and coalesce(p_task, '') like 'pl-%' then
    mx := 2;
    if exists(select 1 from public.admins where user_id = uid) then mx := 10; end if;
    select count(*) into used from public.pet_evals where user_id = uid and task like 'pl-%' and created_at > now() - interval '21 days';
    if used >= mx then raise exception 'limit'; end if;
    l := public.pet_eval_left() + 1;
  else
    l := public.pet_eval_left();
    if l <= 0 then raise exception 'limit'; end if;
  end if;
  insert into public.pet_evals(user_id, kind, task) values (uid, p_kind, left(coalesce(p_task, ''), 40)) returning id into nid;
  return jsonb_build_object('id', nid, 'left', l - 1);
end $$;

-- 3) Yönetici: yapay zekâ kullanımı (başarılı değerlendirmeler), hatalar ve kalibrasyon için tamamlanmış sınav sayısı
create or replace function public.admin_ai_stats(p_since timestamptz)
returns jsonb language plpgsql security definer stable set search_path = public as $$
declare r jsonb;
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  select jsonb_build_object(
    'ok', (select jsonb_build_object(
              'w',  count(*) filter (where kind = 'w' and coalesce(task,'') not like 'pl-%'),
              'pl', count(*) filter (where kind = 'w' and task like 'pl-%'),
              's',  count(*) filter (where kind = 's'),
              'x',  count(*) filter (where kind = 'x'))
           from public.pet_evals where output is not null and created_at >= p_since),
    'today', (select count(*) from public.pet_evals where output is not null
              and created_at >= (date_trunc('day', now() at time zone 'Europe/Istanbul') at time zone 'Europe/Istanbul')),
    'err', (select coalesce(jsonb_object_agg(code, n), '{}'::jsonb) from
              (select code, count(*) n from public.ai_errs where created_at >= p_since group by code) e),
    'last', (select coalesce(jsonb_agg(x), '[]'::jsonb) from
              (select a.kind, a.code, a.detail, a.created_at at, s.name from public.ai_errs a
               left join public.scores s on s.user_id = a.user_id order by a.created_at desc limit 8) x),
    'runs', (select count(*) from public.pl_runs where data->>'t' is not null and data->>'part' is null),
    'users', (select count(distinct user_id) from public.pl_runs where data->>'t' is not null and data->>'part' is null)
  ) into r;
  return r;
end $$;
revoke all on function public.admin_ai_stats(timestamptz) from public, anon;
grant execute on function public.admin_ai_stats(timestamptz) to authenticated;
