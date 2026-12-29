-- 29/12/2026 (Anthony) : bouton admin « Valider sans toutes les pièces (chauffeur connu) »
create or replace function public.eps_admin_exempt_chauffeur(p_chauffeur uuid, p_reason text)
 returns text language plpgsql security definer set search_path to ''
as $function$
begin
  if not public.eps_is_admin() then raise exception 'Accès administrateur requis'; end if;
  if not exists(select 1 from public.eps_chauffeur_profiles where user_id=p_chauffeur) then raise exception 'Chauffeur introuvable'; end if;
  if coalesce(trim(p_reason),'') = '' then raise exception 'Indique pourquoi (ex. : chauffeur connu, dossier reçu par mail)'; end if;
  insert into public.eps_chauffeur_doc_exemptions(chauffeur_id, reason) values (p_chauffeur, left(trim(p_reason), 500))
    on conflict (chauffeur_id) do update set reason = excluded.reason, created_at = now();
  update public.eps_chauffeur_profiles set status='approved', reviewed_at=now() where user_id=p_chauffeur;
  return 'approved';
end $function$;
revoke all on function public.eps_admin_exempt_chauffeur(uuid, text) from public, anon;
grant execute on function public.eps_admin_exempt_chauffeur(uuid, text) to authenticated;
