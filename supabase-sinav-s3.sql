-- 4.230.0: her seviyenin çözülmemiş ilk sınavı açık. Seviyeler birbirini beklemez, pazartesi kuralı kalktı; seviye içinde sıra sürer.
create or replace function public.exam_can_start(p_exam text)
returns void language plpgsql stable security definer set search_path = 'public' as $$
declare uid uuid := auth.uid(); n int;
begin
  if public.is_beta() then return; end if;
  if p_exam !~ '^(a2|b1|b2|c1)-[0-9]+$' then raise exception 'bad exam'; end if;
  n := split_part(p_exam, '-', 2)::int;
  if n > 1 and not exists(select 1 from public.exam_runs where user_id = uid and exam_id = left(p_exam, 2) || '-' || (n - 1) and status = 'done') then
    raise exception 'locked';
  end if;
end $$;
