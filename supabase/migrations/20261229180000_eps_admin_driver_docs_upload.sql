-- 29/12/2026 : l'admin peut déposer une pièce reçue par mail dans le dossier d'un chauffeur
drop policy if exists eps_admin_driver_docs_upload on storage.objects;
create policy eps_admin_driver_docs_upload on storage.objects for insert with check (bucket_id = 'eps-chauffeur-documents' and (select public.eps_is_admin()));
