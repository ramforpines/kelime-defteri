-- Dosya: supabase-push3.sql
-- Günlük bildirim, iki zaman dilimi (push_due2 yerine geçer; eski fonksiyonlar silinmez):
--  öğle  : kişiye özel 12–15 arası bir saat; YALNIZCA o gün henüz hiç çalışmamış aktif kullanıcıya (kind 'noon')
--  akşam : kişiye özel 18–21 arası bir saat; HER kullanıcıya (back / streak / auto / extra), eskisi gibi push_log'a yazılır
-- Böylece kimse günde 2'den fazla bildirim almaz; o gün çalışmış olan yalnızca akşam bildirimini alır.
create table if not exists public.push_slot (
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null, slot text not null, kind text,
  primary key (user_id, day, slot));
alter table public.push_slot enable row level security;

create or replace function public.push_due2()
returns table(endpoint text, p256dh text, auth text, user_id uuid, kind text, st int,
              dc int, pl_due boolean, pl_never boolean, exam_done int, wp numeric, ap numeric)
language plpgsql security definer set search_path = public as $$
declare t date := (now() at time zone 'Europe/Istanbul')::date; h int := extract(hour from now() at time zone 'Europe/Istanbul')::int;
        ts text := to_char((now() at time zone 'Europe/Istanbul')::date,'YYYY-MM-DD'); ys text := to_char((now() at time zone 'Europe/Istanbul')::date - 1,'YYYY-MM-DD');
begin
  return query
  with b as (
    select s.user_id uid, s.endpoint ep, s.p256dh pk, s.auth ak, sc.st sst, sc.sd ssd, sc.dk sdk, sc.updated_at sup,
      (case when sc.dk = ts then coalesce(sc.dc,0) else 0 end)::int cdc, sc.wp swp, sc.ap sap,
      12 + abs(hashtext(s.user_id::text)) % 4 ha, 18 + abs(hashtext(s.user_id::text || 'b')) % 4 hb
    from public.push_subs s join public.scores sc on sc.user_id = s.user_id
    where s.daily
  ), c as (
    -- akşam: herkes
    select b.*, 'eve'::text slot,
      case when b.sup <= now() - interval '14 days' then 'back'
           when coalesce(b.sst,0) >= 2 and b.ssd = ys and b.cdc < 20 then 'streak'
           when b.cdc >= 20 then 'extra' else 'auto' end k
    from b
    where b.hb = h
      and not exists (select 1 from public.push_log l where l.user_id = b.uid and l.day = t)
      and (b.sup > now() - interval '14 days'
           or not exists (select 1 from public.push_log l2 where l2.user_id = b.uid and l2.kind = 'back'
                          and l2.day >= (b.sup at time zone 'Europe/Istanbul')::date))
    union all
    -- öğle: yalnızca bugün hiç çalışmamış aktif kullanıcı
    select b.*, 'noon'::text, 'noon'::text
    from b
    where b.ha = h and b.cdc = 0 and coalesce(b.sdk,'') <> ts and b.sup > now() - interval '14 days'
      and not exists (select 1 from public.push_slot p where p.user_id = b.uid and p.day = t and p.slot = 'noon')
  ), i1 as (
    insert into public.push_log(user_id,day,kind) select distinct on (uid) uid, t, k from c where c.slot = 'eve'
    on conflict do nothing returning push_log.user_id uid
  ), i2 as (
    insert into public.push_slot(user_id,day,slot,kind) select distinct on (uid) uid, t, 'noon', k from c where c.slot = 'noon'
    on conflict do nothing returning push_slot.user_id uid
  )
  select c.ep, c.pk, c.ak, c.uid, c.k, coalesce(c.sst,0), c.cdc,
         (pl.last is null or pl.last <= now() - interval '21 days'), (pl.last is null),
         (select count(*) from public.exam_runs e where e.user_id = c.uid and e.status = 'done')::int, c.swp, c.sap
  from c
  left join lateral (select max(coalesce(r.created_at, r.updated_at)) last from public.pl_runs r where r.user_id = c.uid) pl on true
  where (c.slot = 'eve' and c.uid in (select i1.uid from i1)) or (c.slot = 'noon' and c.uid in (select i2.uid from i2));
end $$;
revoke all on function public.push_due2() from public, anon, authenticated;
grant execute on function public.push_due2() to service_role;
