-- Sınav 2 ve sonrası: aynı seviyenin bir önceki sınavı bitmeden başlanamaz (Sınav 1'lerin seviye/pazartesi kuralı aynen kalır)
create or replace function public.exam_can_start(p_exam text)
returns void language plpgsql stable security definer set search_path = 'public' as $$
declare uid uuid := auth.uid(); lv text[] := array['a2','b1','b2','c1']; i int; n int; fin timestamptz;
begin
  if public.is_beta() then return; end if;
  if p_exam !~ '^[a-z][0-9]-[0-9]+$' then raise exception 'bad exam'; end if;
  i := array_position(lv, left(p_exam, 2));
  if i is null then raise exception 'bad exam'; end if;
  n := split_part(p_exam, '-', 2)::int;
  if n > 1 then
    if not exists(select 1 from public.exam_runs where user_id = uid and exam_id = left(p_exam, 2) || '-' || (n - 1) and status = 'done') then
      raise exception 'locked';
    end if;
    return;
  end if;
  if i = 1 then return; end if;
  select finished_at into fin from public.exam_runs where user_id = uid and exam_id = lv[i-1] || '-1' and status = 'done';
  if fin is null then raise exception 'locked'; end if;
  if fin >= (date_trunc('week', now() at time zone 'Europe/Istanbul') at time zone 'Europe/Istanbul') then raise exception 'week'; end if;
end $$;
