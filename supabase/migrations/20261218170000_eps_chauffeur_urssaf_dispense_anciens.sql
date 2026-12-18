-- 18/12/2026 (Anthony) : attestation Urssaf obligatoire seulement pour les chauffeurs inscrits à partir du 18/12/2026 ; les chauffeurs déjà inscrits (Ishak Daas…) en sont dispensés.
CREATE OR REPLACE FUNCTION public.eps_chauffeur_documents_current(p_user uuid)
 RETURNS boolean LANGUAGE sql STABLE SECURITY DEFINER SET search_path TO ''
AS $function$
with latest as (
  select distinct on (document_type) document_type, status, expires_on
  from public.eps_chauffeur_documents where chauffeur_id = p_user
  order by document_type, created_at desc, id desc
), ok as (
  select document_type from latest where status = 'approved' and (expires_on is null or expires_on >= current_date)
)
select exists(select 1 from ok where document_type = 'carte_vtc')
   and exists(select 1 from ok where document_type = 'photo_vehicule_1')
   and exists(select 1 from ok where document_type = 'carte_grise')
   and exists(select 1 from ok where document_type in ('assurance_auto','rc_pro'))
   and (exists(select 1 from ok where document_type = 'urssaf_vigilance')
        or exists(select 1 from public.eps_chauffeur_profiles cp where cp.user_id = p_user and (cp.created_at at time zone 'Europe/Paris')::date < date '2026-12-18'))
$function$;
