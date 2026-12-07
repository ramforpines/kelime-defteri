-- Dosya: supabase-push.sql
-- Kelime Defteri: kapalıyken de gelen bildirimler (Web Push). Yönetici duyurusu + günlük otomatik hatırlatma.
-- SQL Editor'da bir kez çalıştır; sonra supabase/functions/send-push fonksiyonunu dağıt (verify_jwt kapalı, kendi yetkilendirmesi var).
create extension if not exists pg_net;
create extension if not exists pg_cron;

-- Sunucu ayarları (VAPID anahtarları ve cron parolası). İstemci hiçbir şekilde okuyamaz.
create table if not exists public.push_cfg (key text primary key, val text not null);
alter table public.push_cfg enable row level security;
revoke all on public.push_cfg from anon, authenticated;
insert into public.push_cfg(key,val) values ('cron_secret', replace(gen_random_uuid()::text||gen_random_uuid()::text,'-',''))
  on conflict (key) do nothing;

-- Abonelikler (cihaz başına bir satır)
create table if not exists public.push_subs (
  endpoint text primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  p256dh text not null,
  auth text not null,
  announce boolean not null default true,
  daily boolean not null default true,
  hour int not null default 20 check (hour between 0 and 23),
  created_at timestamptz not null default now()
);
create index if not exists push_subs_user on public.push_subs(user_id);
alter table public.push_subs enable row level security;
revoke all on public.push_subs from anon, authenticated;

-- Günde en fazla bir otomatik hatırlatma
create table if not exists public.push_log (
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null,
  kind text not null,
  primary key (user_id, day)
);
alter table public.push_log enable row level security;
revoke all on public.push_log from anon, authenticated;

create or replace function public.push_vapid_public() returns text
language sql stable security definer set search_path = public as $$
  select val from public.push_cfg where key = 'vapid_public';
$$;
grant execute on function public.push_vapid_public() to authenticated;

create or replace function public.push_subscribe(p_endpoint text, p_p256dh text, p_auth text, p_hour int, p_announce boolean, p_daily boolean)
returns void language plpgsql security definer set search_path = public as $$
begin
  if auth.uid() is null then raise exception 'not allowed'; end if;
  if char_length(coalesce(p_endpoint,'')) not between 20 and 1000 then raise exception 'bad endpoint'; end if;
  insert into public.push_subs(endpoint,user_id,p256dh,auth,hour,announce,daily)
  values (p_endpoint, auth.uid(), p_p256dh, p_auth, greatest(0,least(23,coalesce(p_hour,20))), coalesce(p_announce,true), coalesce(p_daily,true))
  on conflict (endpoint) do update set user_id=auth.uid(), p256dh=excluded.p256dh, auth=excluded.auth,
    hour=excluded.hour, announce=excluded.announce, daily=excluded.daily;
end $$;
grant execute on function public.push_subscribe(text,text,text,int,boolean,boolean) to authenticated;

create or replace function public.push_unsubscribe(p_endpoint text) returns void
language sql security definer set search_path = public as $$
  delete from public.push_subs where endpoint = p_endpoint and user_id = auth.uid();
$$;
grant execute on function public.push_unsubscribe(text) to authenticated;

create or replace function public.push_set_prefs(p_endpoint text, p_hour int, p_announce boolean, p_daily boolean) returns void
language sql security definer set search_path = public as $$
  update public.push_subs set hour = greatest(0,least(23,coalesce(p_hour,hour))), announce = coalesce(p_announce,announce), daily = coalesce(p_daily,daily)
  where endpoint = p_endpoint and user_id = auth.uid();
$$;
grant execute on function public.push_set_prefs(text,int,boolean,boolean) to authenticated;

-- Yönetici: kaç cihaz / kişi abone
create or replace function public.admin_push_stats() returns jsonb
language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  return jsonb_build_object('devices',(select count(*) from public.push_subs),'users',(select count(distinct user_id) from public.push_subs),
    'announce',(select count(*) from public.push_subs where announce),'daily',(select count(*) from public.push_subs where daily));
end $$;
grant execute on function public.admin_push_stats() to authenticated;

-- Günlük hatırlatma: şimdi (TR saati) bildirim saati gelen, bugün henüz bildirim almamış kullanıcılar ve bildirim türü.
-- Yalnızca sunucu (service_role) çağırır. Seçilen kullanıcılar aynı çağrıda "bugün gönderildi" olarak işaretlenir.
--  streak : serisi (>=2 gün) sürüyor, bugünkü hedef (asgari 20 doğru) henüz bitmedi
--  test   : bugün çalışmaya başlamış ya da (çift günlerde) hiç başlamamış → "bugünün testini çöz"
--  study  : bugün hiç çalışmamış (tek günlerde) → "hadi İngilizce çalışalım"
--  back   : 14+ gündür girmeyen abone → son girişinden sonra yalnızca BİR kez "geri dön" bildirimi; döndükten sonra yine gidip gelirse bir daha
-- Bugünkü hedefi (20 doğru) bitirenlere gönderilmez. Kişisel hedef ayarı kullanılmaz.
create or replace function public.push_due()
returns table(endpoint text, p256dh text, auth text, user_id uuid, kind text, st int)
language plpgsql security definer set search_path = public as $$
declare t date := (now() at time zone 'Europe/Istanbul')::date; h int := extract(hour from now() at time zone 'Europe/Istanbul')::int;
        ts text := to_char((now() at time zone 'Europe/Istanbul')::date,'YYYY-MM-DD'); ys text := to_char((now() at time zone 'Europe/Istanbul')::date - 1,'YYYY-MM-DD');
begin
  return query
  with c as (
    select s.user_id uid, s.endpoint ep, s.p256dh pk, s.auth ak, sc.st sst,
      case when sc.updated_at <= now() - interval '14 days' then 'back'
           when sc.dk = ts and coalesce(sc.dc,0) >= 20 then null
           when coalesce(sc.st,0) >= 2 and sc.sd >= ys then 'streak'
           when sc.dk = ts and coalesce(sc.dc,0) > 0 then 'test'
           when extract(doy from t)::int % 2 = 0 then 'test'
           else 'study' end k
    from public.push_subs s join public.scores sc on sc.user_id = s.user_id
    where s.daily and s.hour = h
      and not exists (select 1 from public.push_log l where l.user_id = s.user_id and l.day = t)
      and (sc.updated_at > now() - interval '14 days'
           or not exists (select 1 from public.push_log l2 where l2.user_id = s.user_id and l2.kind = 'back'
                          and l2.day >= (sc.updated_at at time zone 'Europe/Istanbul')::date))
  ), ins as (
    insert into public.push_log(user_id,day,kind) select distinct on (uid) uid, t, k from c where k is not null
    on conflict do nothing returning push_log.user_id uid, push_log.kind k
  )
  select c.ep, c.pk, c.ak, c.uid, ins.k, coalesce(c.sst,0) from c join ins on ins.uid = c.uid;
end $$;
revoke all on function public.push_due() from public, anon, authenticated;
grant execute on function public.push_due() to service_role;

-- Her saat başı 2. dakikada fonksiyonu çağır (saat eşleşmesini push_due yapar)
select cron.unschedule(jobid) from cron.job where jobname = 'push-daily';
select cron.schedule('push-daily', '2 * * * *', $$
  select net.http_post(
    url := 'https://cqlcrwolgxrrrcyyluin.supabase.co/functions/v1/send-push',
    headers := jsonb_build_object('Content-Type','application/json','x-cron-secret',(select val from public.push_cfg where key='cron_secret')),
    body := '{"mode":"daily"}'::jsonb, timeout_milliseconds := 55000)
$$);
