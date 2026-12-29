-- 29/12/2026 (Anthony) : dispense de pièces décidée par l'administrateur (ex. Ikrame Dahmani,
-- dossier reçu par mail sur contact@ le 28/12/2026, chauffeuse connue d'Anthony).
-- Table séparée, lisible par l'admin uniquement : un chauffeur ne peut pas se dispenser lui-même.
create table if not exists public.eps_chauffeur_doc_exemptions (
  chauffeur_id uuid primary key references public.eps_chauffeur_profiles(user_id) on delete cascade,
  reason text not null,
  created_at timestamptz not null default now()
);
alter table public.eps_chauffeur_doc_exemptions enable row level security;
drop policy if exists eps_admin_doc_exemptions_read on public.eps_chauffeur_doc_exemptions;
create policy eps_admin_doc_exemptions_read on public.eps_chauffeur_doc_exemptions for select using ((select public.eps_is_admin()));
revoke insert, update, delete on public.eps_chauffeur_doc_exemptions from anon, authenticated;

create or replace function public.eps_chauffeur_documents_current(p_user uuid)
 returns boolean language sql stable security definer set search_path to ''
as $function$
with latest as (
  select distinct on (document_type) document_type, status, expires_on
  from public.eps_chauffeur_documents where chauffeur_id = p_user
  order by document_type, created_at desc, id desc
), ok as (
  select document_type from latest where status = 'approved' and (expires_on is null or expires_on >= current_date)
), legacy as (
  select exists(select 1 from public.eps_chauffeur_profiles cp where cp.user_id = p_user and (cp.created_at at time zone 'Europe/Paris')::date < date '2026-12-18') as v
)
select case
  when exists(select 1 from public.eps_chauffeur_doc_exemptions e where e.chauffeur_id = p_user) then true
  when (select v from legacy) then
  -- chauffeurs inscrits avant le 18/12/2026 : ancienne règle (4 pièces)
  exists(select 1 from ok where document_type = 'carte_vtc')
  and exists(select 1 from ok where document_type = 'photo_vehicule_1')
  and exists(select 1 from ok where document_type = 'carte_grise')
  and exists(select 1 from ok where document_type in ('assurance_auto','rc_pro'))
else
  -- 18/12/2026 (Anthony) : 12 pièces obligatoires pour les nouveaux chauffeurs
  (select count(*) from ok where document_type in ('carte_vtc','carte_vtc_verso','registre_vtc','identite_siret','urssaf_vigilance','assurance_auto','rc_pro','carte_grise','photo_vehicule_1','permis_recto','permis_verso','identite_recto')) = 12
end
$function$;
