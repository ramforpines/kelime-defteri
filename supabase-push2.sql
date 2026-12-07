-- Dosya: supabase-push2.sql
-- Günlük bildirim: yeni push_due2() (eski push_due() artık kullanılmıyor; silmek gerekmez). Bildirimi açık HER kullanıcı günde en az bir bildirim alır
-- (bugünkü hedefi bitirenler dahil). Önce supabase-push.sql çalışmış olmalı. Idempotent.
--  back   : 14+ gündür girmeyen abone → son girişinden sonra yalnızca BİR kez; döndükten sonra yine gidip gelirse bir daha
--  streak : serisi (>=2) sürüyor, dün çalışmış, bugünkü hedef (20 doğru) henüz bitmedi
--  auto   : bugünkü hedef bitmedi (konu send-push'ta kişiye ve güne göre seçilir)
--  extra  : bugünkü hedef bitti → bonus / merak / rekabet temalı bildirim
-- Ek sütunlar kişiselleştirme içindir: dc (bugünkü doğru sayısı), pl_due / pl_never (seviye tespiti), exam_done, wp / ap (puan).
create or replace function public.push_due2()
returns table(endpoint text, p256dh text, auth text, user_id uuid, kind text, st int,
              dc int, pl_due boolean, pl_never boolean, exam_done int, wp numeric, ap numeric)
language plpgsql security definer set search_path = public as $$
declare t date := (now() at time zone 'Europe/Istanbul')::date; h int := extract(hour from now() at time zone 'Europe/Istanbul')::int;
        ts text := to_char((now() at time zone 'Europe/Istanbul')::date,'YYYY-MM-DD'); ys text := to_char((now() at time zone 'Europe/Istanbul')::date - 1,'YYYY-MM-DD');
begin
  return query
  with c as (
    select s.user_id uid, s.endpoint ep, s.p256dh pk, s.auth ak, sc.st sst,
      (case when sc.dk = ts then coalesce(sc.dc,0) else 0 end)::int cdc,
      sc.wp swp, sc.ap sap,
      (select max(coalesce(r.created_at, r.updated_at)) from public.pl_runs r where r.user_id = s.user_id) pl_last,
      (select count(*) from public.exam_runs e where e.user_id = s.user_id and e.status = 'done')::int exd,
      case when sc.updated_at <= now() - interval '14 days' then 'back'
           when coalesce(sc.st,0) >= 2 and sc.sd = ys and not (sc.dk = ts and coalesce(sc.dc,0) >= 20) then 'streak'
           when sc.dk = ts and coalesce(sc.dc,0) >= 20 then 'extra'
           else 'auto' end k
    from public.push_subs s join public.scores sc on sc.user_id = s.user_id
    where s.daily and s.hour = h
      and not exists (select 1 from public.push_log l where l.user_id = s.user_id and l.day = t)
      and (sc.updated_at > now() - interval '14 days'
           or not exists (select 1 from public.push_log l2 where l2.user_id = s.user_id and l2.kind = 'back'
                          and l2.day >= (sc.updated_at at time zone 'Europe/Istanbul')::date))
  ), ins as (
    insert into public.push_log(user_id,day,kind) select distinct on (uid) uid, t, k from c
    on conflict do nothing returning push_log.user_id uid, push_log.kind k
  )
  select c.ep, c.pk, c.ak, c.uid, ins.k, coalesce(c.sst,0), c.cdc,
         (c.pl_last is null or c.pl_last <= now() - interval '21 days'), (c.pl_last is null), c.exd, c.swp, c.sap
  from c join ins on ins.uid = c.uid;
end $$;
revoke all on function public.push_due2() from public, anon, authenticated;
grant execute on function public.push_due2() to service_role;
