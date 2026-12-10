-- Bugün ekranı duyuru kartı her gün döner (00:01 İstanbul). Metinler public.ann_pool'da (0..13), sıra gün numarasına göre.
-- Metin eklemek/değiştirmek: insert/update public.ann_pool. Elle döndürmek: select public.ann_rotate();
create table if not exists public.ann_pool (i int primary key, body text not null);
alter table public.ann_pool enable row level security;
create or replace function public.ann_rotate() returns void language sql security definer set search_path = public as $$
  update public.announcement set body = (select body from public.ann_pool
      where i = ((now() at time zone 'Europe/Istanbul')::date - date '2026-01-01') % (select count(*) from public.ann_pool)),
    updated_at = now() where id = 1;
$$;
revoke all on function public.ann_rotate() from public, anon, authenticated;
select cron.schedule('ann-rotate', '1 21 * * *', 'select public.ann_rotate()');
