-- UFC 335 special bonus (owner request, this event only): four prelim fights pay half coins.
-- Mirrors HALFF in index.html. Bet stakes lost on these fights are not changed.
create or replace function public.half_fight(fid text) returns numeric language sql immutable as $$
  select case when fid in ('e600061401-ethyn-ewing-vs-kyler-phillips',
                           'e600061401-chase-hooper-vs-chris-padilla',
                           'e600061401-junior-tafa-vs-quentin-pasley',
                           'e600061401-john-yannis-vs-malcolm-wellmaker') then 0.5 else 1.0 end
$$;

create or replace function public.earned_coins(p_uid uuid) returns integer
 language plpgsql stable security definer set search_path to 'public'
as $function$
declare e int := 0; g int := 0; has_leg boolean;
begin
  select exists(select 1 from public.site_data where key = 'legacy_main') into has_leg;
  with hist as (
    select h.key as fid, h.value as r
    from public.site_data s, jsonb_each(coalesce(s.value->'history', '{}'::jsonb)) h
    where s.key = 'events'
  ), leg as (
    select jsonb_array_elements_text(value) as fid from public.site_data where key = 'legacy_main'
  ), res as (
    select f.key as fid, f.value as r from public.results x, jsonb_each(x.fights) f
  ), allr as (
    select coalesce(rs.fid, h.fid) as fid, coalesce(rs.r, h.r) as r,
           case when coalesce(h.r->>'main', '0') in ('1','true')
                 and (not has_leg or coalesce(rs.fid, h.fid) in (select fid from leg)) then 1 else 0 end as main
    from res rs full join hist h on h.fid = rs.fid
  )
  select coalesce(sum(
    case
      when pf.value->>'w' = ar.r->>'w' then
        round((100 + case when coalesce(ar.r->>'m','') <> '' and replace(pf.value->>'m','TKO/KO','KO/TKO') = ar.r->>'m'
                     then 50 + case when ar.r->>'m' = 'DEC' or coalesce(ar.r->>'r','') = '' or (pf.value->>'r') = (ar.r->>'r') then 50 else 0 end
                     else 0 end) * (1 + ar.main) * (case when b.stake is not null then 2 else 1 end)
              * (case when exists(select 1 from public.coin_boosts cb where cb.user_id = p.user_id and pf.key = any(cb.fights)) then 1.2 else 1.0 end)
              * public.half_fight(pf.key))
      else - coalesce(b.stake, 0)
    end
  ), 0)::int into e
  from public.picks p
  cross join lateral jsonb_each(p.fights) pf
  join allr ar on ar.fid = pf.key
  left join public.bets b on b.user_id = p.user_id and b.fight_id = pf.key
  where p.user_id = p_uid
    and coalesce(ar.r->>'w','') <> ''
    and coalesce(ar.r->>'nc','') not in ('1','true');
  begin
    select case when bonus then 100 else 0 end into g from public.goat_lists where user_id = p_uid;
  exception when others then g := 0;
  end;
  return coalesce(e,0) + coalesce(g,0)
         + coalesce((select sum(amount) from public.case_opens where user_id = p_uid and prize = 'coins'), 0)::int
         + coalesce((select sum(reward) from public.trivia_games where winner = p_uid and rewarded), 0)::int
         + coalesce((select 5 * count(*) from public.who_games where winner = p_uid and status = 'done'), 0)::int
         + coalesce((select 5 * count(*) from public.bt_games where winner = p_uid and status = 'done'), 0)::int
         + coalesce((select 5 * count(*) from public.fm_games where winner = p_uid and status = 'done'), 0)::int;
end $function$;

create or replace function public.board()
 returns table(user_id uuid, name text, show_picks boolean, n integer, coins integer, fights jsonb)
 language sql stable security definer set search_path to 'public'
as $function$
  with hist as (
    select h.key as fid, h.value as r
    from public.site_data s, jsonb_each(coalesce(s.value->'history', '{}'::jsonb)) h
    where s.key = 'events'
  ), res as (
    select f.key as fid, f.value as r
    from public.results e, jsonb_each(e.fights) f
  ), allr as (
    select coalesce(rs.fid, h.fid) as fid,
           coalesce(rs.r, h.r) as r,
           case when coalesce(h.r->>'main', '0') in ('1', 'true') then 1 else 0 end as main
    from res rs full join hist h on h.fid = rs.fid
  )
  select p.user_id, p.name, p.show_picks,
    (select count(*) from jsonb_object_keys(p.fights) k where k ~ '^e[0-9]+-')::int,
    coalesce((
      select sum(round(
        case when coalesce(ar.r->>'m', '') <> ''
              and replace(pf.value->>'m', 'TKO/KO', 'KO/TKO') = ar.r->>'m'
             then 200 else 100 end * (1 + ar.main) * public.half_fight(pf.key)))
      from jsonb_each(p.fights) pf
      join allr ar on ar.fid = pf.key
      where pf.value->>'w' = ar.r->>'w'
    ), 0)::int,
    case when p.show_picks or p.user_id = auth.uid() then p.fights else null end
  from public.picks p
$function$;
