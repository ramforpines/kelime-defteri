-- Dosya: supabase-pl2.sql
-- Kelime Defteri: seviye tespiti sıralaması + profil kartı rozeti + şüpheli sınav denetimi. SQL Editor'da bir kez çalıştır (supabase-pl.sql'den sonra).
-- Her kullanıcının EN SON tamamladığı, şüpheli olmayan ya da yöneticinin onayladığı sınavı sayılır.
-- Şüpheli: 20 dakikadan kısa, 100'den az cevap ya da bir önceki sınava göre 25 puandan fazla artış. Yönetici onaylarsa (ok=1) sayılır, gizlerse (ok=-1) hiç sayılmaz.

alter table public.pl_runs add column if not exists ok smallint;   -- null: otomatik · 1: onaylı · -1: gizli
-- kullanıcı kendi satırındaki ok sütununu değiştiremesin (yalnızca yönetici fonksiyonu yazar)
revoke insert, update on public.pl_runs from authenticated;
grant insert (user_id, rid, data, created_at, updated_at) on public.pl_runs to authenticated;
grant update (user_id, rid, data, updated_at) on public.pl_runs to authenticated;

create or replace function public.pl_runs_eval()
returns table(user_id uuid, rid text, t numeric, d text, u bigint, dur int, nrs int, pt numeric, ok smallint, sus boolean)
language sql security definer stable set search_path = public as $$
  with r as (
    select x.user_id, x.rid, (x.data->>'t')::numeric t, x.data->>'d' d,
           coalesce((x.data->>'u')::bigint, (extract(epoch from x.created_at)*1000)::bigint) u,
           coalesce((x.data->>'dur')::int, 0) dur, jsonb_array_length(coalesce(x.data->'rs', '[]'::jsonb)) nrs, x.ok
    from public.pl_runs x
    where x.data->>'t' is not null and x.data->>'part' is null   -- tamamlanmış sınav (bölüm sayısı sınavın sürümüne göre değişebilir)
  ), l as (
    select r.*, lag(r.t) over (partition by r.user_id order by r.u) pt from r
  )
  select l.user_id, l.rid, l.t, l.d, l.u, l.dur, l.nrs, l.pt, l.ok,
         (l.dur < 1200 or l.nrs < 100 or (l.pt is not null and (l.t - l.pt) * 20 / 1.2 > 25)) sus
  from l;
$$;
revoke all on function public.pl_runs_eval() from public, anon, authenticated;

-- sıralama ve profil kartı: kişi başı en son geçerli sınav (θ; puan ve seviye adı uygulamada hesaplanır)
create or replace function public.pl_board()
returns table(user_id uuid, name text, t numeric, d text)
language plpgsql security definer stable set search_path = public as $$
begin
  if auth.uid() is null or not public.is_approved() then raise exception 'not allowed'; end if;
  return query
    with e as (
      select distinct on (v.user_id) v.user_id, v.t, v.d, v.u
      from public.pl_runs_eval() v
      where coalesce(v.ok, 0) <> -1 and (not v.sus or v.ok = 1)
      order by v.user_id, v.u desc
    )
    select e.user_id, s.name, e.t, e.d
    from e join public.profiles p on p.user_id = e.user_id and p.approved
    left join public.scores s on s.user_id = e.user_id
    order by e.t desc, e.u asc;
end $$;
revoke all on function public.pl_board() from public, anon;
grant execute on function public.pl_board() to authenticated;

-- yönetici: incelenmeyi bekleyen şüpheli sınavlar
create or replace function public.admin_pl_sus()
returns table(user_id uuid, name text, rid text, t numeric, pt numeric, d text, dur int, nrs int, ok smallint)
language plpgsql security definer stable set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  return query
    select v.user_id, s.name, v.rid, v.t, v.pt, v.d, v.dur, v.nrs, v.ok
    from public.pl_runs_eval() v left join public.scores s on s.user_id = v.user_id
    where v.sus or v.ok is not null
    order by (v.ok is null) desc, v.u desc
    limit 100;
end $$;
revoke all on function public.admin_pl_sus() from public, anon;
grant execute on function public.admin_pl_sus() to authenticated;

-- yönetici: şüpheli sınavı onayla (1), gizle (-1) ya da otomatiğe döndür (null)
create or replace function public.admin_pl_mark(p_user uuid, p_rid text, p_ok smallint)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  update public.pl_runs set ok = p_ok where user_id = p_user and rid = p_rid;
end $$;
revoke all on function public.admin_pl_mark(uuid, text, smallint) from public, anon;
grant execute on function public.admin_pl_mark(uuid, text, smallint) to authenticated;

-- yönetici: bütün seviye tespiti kayıtları ve durumları (sorun ayıklama: "neden sıralamada değil?")
create or replace function public.admin_pl_all()
returns table(user_id uuid, name text, rid text, t numeric, d text, dur int, nrs int, part boolean, ok smallint, sus boolean, shown boolean)
language plpgsql security definer stable set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not allowed'; end if;
  return query
    with v as (select * from public.pl_runs_eval()),
    e as (select distinct on (v.user_id) v.user_id, v.rid from v
          where coalesce(v.ok, 0) <> -1 and (not v.sus or v.ok = 1) order by v.user_id, v.u desc)
    select x.user_id, s.name, x.rid, (x.data->>'t')::numeric, x.data->>'d',
           coalesce((x.data->>'dur')::int, 0), jsonb_array_length(coalesce(x.data->'rs', '[]'::jsonb)),
           x.data->>'part' is not null, x.ok, coalesce(v.sus, false),
           exists(select 1 from e where e.user_id = x.user_id and e.rid = x.rid)
    from public.pl_runs x
    left join v on v.user_id = x.user_id and v.rid = x.rid
    left join public.scores s on s.user_id = x.user_id
    order by x.updated_at desc nulls last
    limit 200;
end $$;
revoke all on function public.admin_pl_all() from public, anon;
grant execute on function public.admin_pl_all() to authenticated;
