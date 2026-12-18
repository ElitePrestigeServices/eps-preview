-- 18/12/2026 : attestation de vigilance Urssaf des chauffeurs partenaires (valable 6 mois, date d'expiration obligatoire)
alter table public.eps_chauffeur_documents drop constraint eps_chauffeur_documents_document_type_check;
alter table public.eps_chauffeur_documents add constraint eps_chauffeur_documents_document_type_check check (document_type = any (array['carte_vtc','carte_vtc_verso','permis_recto','permis_verso','rc_pro','assurance_auto','carte_grise','registre_vtc','identite_siret','identite_recto','identite_verso','photo_vehicule_1','photo_vehicule_2','urssaf_vigilance']));
alter table public.eps_chauffeur_documents drop constraint eps_required_document_expiry;
alter table public.eps_chauffeur_documents add constraint eps_required_document_expiry check ((document_type <> all (array['carte_vtc','rc_pro','assurance_auto','registre_vtc','urssaf_vigilance'])) or (expires_on is not null));
