-- 18/12/2026 (Anthony) : l'attestation de vigilance Urssaf devient une pièce obligatoire (5e pièce) pour valider un chauffeur et recevoir les courses.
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
   and exists(select 1 from ok where document_type = 'urssaf_vigilance')
$function$;
-- eps_review_chauffeur : message d'erreur mis à jour (5 pièces), voir base.
