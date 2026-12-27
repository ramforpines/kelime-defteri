-- İstatistik düzeltmeleri (4.221.2 ile birlikte bir kez çalıştırılır; yalnız okuma fonksiyonları, veri değiştirmez)
-- 1) admin_solved_series: cihaz birleştirme hatasıyla şişmiş eski günler, gün sonunda kaydedilen geçmişle (score_history) düzeltilir
create or replace function public.admin_solved_series(n integer default 30) returns jsonb
language plpgsql stable security definer set search_path to 'public' as $f$
declare tz text := 'Europe/Istanbul'; r jsonb;
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  n := greatest(7, least(coalesce(n, 30), 90));
  select coalesce(jsonb_agg(jsonb_build_object('d', to_char(g.d, 'YYYY-MM-DD'), 'a', coalesce(t.a, 0), 'c', coalesce(t.c, 0), 'u', coalesce(t.u, 0)) order by g.d), '[]'::jsonb) into r
  from generate_series(((now() at time zone tz)::date - (n - 1)), (now() at time zone tz)::date, interval '1 day') as g(d)
  left join (
    select q.dk, sum(q.a) a, sum(q.c) c, count(*) filter (where q.a > 0) u from (
      select e.key as dk,
             case when h.ans > 0 and not (e.value ? 'ev') and x.a >= 1.9 * h.ans then h.ans else x.a end as a,
             case when h.ans > 0 and not (e.value ? 'ev') and x.a >= 1.9 * h.ans then h.cor else x.c end as c
      from public.user_state u
      cross join lateral jsonb_each(case when jsonb_typeof(u.state->'days') = 'object' then u.state->'days' else '{}'::jsonb end) e
      cross join lateral (select coalesce(nullif(e.value->>'a', '')::numeric, 0) a, coalesce(nullif(e.value->>'c', '')::numeric, 0) c) x
      left join public.score_history h on h.user_id = u.user_id and h.kind = 'day' and h.pk = e.key
    ) q group by q.dk
  ) t on t.dk = to_char(g.d, 'YYYY-MM-DD');
  return r;
end $f$;
-- 2) app_stats_calc: en uzun seri yalnız hâlâ süren serilerden; iptal edilen (void) düellolar sayılmaz
do $d$
declare s text := pg_get_functiondef('public.app_stats_calc()'::regprocedure); o text := s;
begin
  s := replace(s, 'coalesce(max(st), 0) from public.scores)', 'coalesce(max(st), 0) from public.scores where sd >= to_char((now() at time zone tz)::date - 1, ''YYYY-MM-DD''))');
  s := replace(s, 'from public.duels where created_at >= d0)', 'from public.duels where status <> ''void'' and created_at >= d0)');
  s := replace(s, '(select count(*) from public.duels),', '(select count(*) from public.duels where status <> ''void''),');
  if s = o then raise notice 'app_stats_calc zaten güncel'; else execute s; end if;
end $d$;
