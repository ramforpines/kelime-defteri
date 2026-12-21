-- PET yapay zekâ değerlendirmesi günlük sınırı: kullanıcı 1, yönetici 3 (Türkiye saatine göre gün).
-- 27.12.2026 (dahil) sonuna kadar kullanıcılar da 3; sonrasında kendiliğinden 1'e döner.
create or replace function public.pet_eval_left() returns int
language plpgsql security definer stable set search_path = public as $$
declare uid uuid := auth.uid(); lim int; used int;
begin
  if uid is null then return 0; end if;
  lim := case when exists(select 1 from public.admins where user_id = uid)
                or (now() at time zone 'Europe/Istanbul')::date <= date '2026-12-27' then 3 else 1 end;
  select count(*) into used from public.pet_evals
   where user_id = uid and coalesce(task, '') not like 'pl-%'
     and created_at >= (date_trunc('day', now() at time zone 'Europe/Istanbul') at time zone 'Europe/Istanbul');
  return greatest(lim - used, 0);
end $$;
