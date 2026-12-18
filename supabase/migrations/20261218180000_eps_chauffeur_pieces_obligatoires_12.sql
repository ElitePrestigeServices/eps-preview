-- 18/12/2026 (Anthony : « tout ce qui est obligatoire, quitte à avoir des chauffeurs en moins ») :
-- chauffeurs inscrits à partir du 18/12/2026 : 12 pièces obligatoires ; inscrits avant : ancienne règle (4 pièces).
CREATE OR REPLACE FUNCTION public.eps_chauffeur_documents_current(p_user uuid)
 RETURNS boolean LANGUAGE sql STABLE SECURITY DEFINER SET search_path TO ''
AS $function$
with latest as (
  select distinct on (document_type) document_type, status, expires_on
  from public.eps_chauffeur_documents where chauffeur_id = p_user
  order by document_type, created_at desc, id desc
), ok as (
  select document_type from latest where status = 'approved' and (expires_on is null or expires_on >= current_date)
), legacy as (
  select exists(select 1 from public.eps_chauffeur_profiles cp where cp.user_id = p_user and (cp.created_at at time zone 'Europe/Paris')::date < date '2026-12-18') as v
)
select case when (select v from legacy) then
  exists(select 1 from ok where document_type = 'carte_vtc')
  and exists(select 1 from ok where document_type = 'photo_vehicule_1')
  and exists(select 1 from ok where document_type = 'carte_grise')
  and exists(select 1 from ok where document_type in ('assurance_auto','rc_pro'))
else
  (select count(*) from ok where document_type in ('carte_vtc','carte_vtc_verso','registre_vtc','identite_siret','urssaf_vigilance','assurance_auto','rc_pro','carte_grise','photo_vehicule_1','permis_recto','permis_verso','identite_recto')) = 12
end
$function$;
-- eps_review_chauffeur : message d'erreur générique (voir base).
