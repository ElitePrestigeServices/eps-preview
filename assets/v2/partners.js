/* Section « Nos partenaires » (06/12/2026) : n'affiche que les partenaires prestations
   (hélicoptère, jet, yacht) dont le contrat est signé et cochés « visible sur le site » dans l'admin.
   Section masquée tant qu'il n'y en a aucun. Jamais de prix. */
(function () {
  var sec = document.getElementById('partenaires'); if (!sec || !window.fetch) return;
  var CAT = { helicoptere: ['Hélicoptère', 'Helicopter', 'Elicottero', 'Helicóptero', 'Вертолёт', '直升机'],
    jet: ['Jet privé', 'Private jet', 'Jet privato', 'Jet privado', 'Частный самолёт', '私人飞机'],
    yacht: ['Yacht', 'Yacht', 'Yacht', 'Yate', 'Яхта', '游艇'],
    mariage: ['Mariages', 'Weddings', 'Matrimoni', 'Bodas', 'Свадьбы', '婚礼'],
    villa: ['Location de villas', 'Villa rentals', 'Affitto ville', 'Alquiler de villas', 'Аренда вилл', '别墅租赁'], autre: ['Partenaire', 'Partner', 'Partner', 'Socio', 'Партнёр', '合作伙伴'] };
  var L = ['fr', 'en', 'it', 'es', 'ru', 'zh'];
  fetch('https://lrtuztxjngdvrnjuwxfr.supabase.co/rest/v1/rpc/eps_public_partners', { method: 'POST',
    headers: { 'Content-Type': 'application/json', apikey: 'sb_publishable_GeaRT-N3IE03M19HCB4MVg_RQwbSnYu' }, body: '{}' })
    .then(function (r) { return r.ok ? r.json() : []; })
    .then(function (rows) {
      if (!rows || !rows.length) return;
      var i = Math.max(0, L.indexOf((document.documentElement.lang || 'fr').slice(0, 2)));
      var grid = sec.querySelector('.partners-grid');
      rows.forEach(function (p) {
        var a = document.createElement(p.website ? 'a' : 'div'); a.className = 'partner-card';
        if (p.website && /^https:\/\//.test(p.website)) { a.href = p.website; a.target = '_blank'; a.rel = 'noopener'; }
        var k = document.createElement('span'); k.className = 'kind'; k.textContent = (CAT[p.category] || CAT.autre)[i];
        var n = document.createElement('h3'); n.textContent = p.name;
        a.appendChild(k); a.appendChild(n);
        if (p.blurb) { var d = document.createElement('p'); d.textContent = p.blurb; a.appendChild(d); }
        if (p.city) { var c = document.createElement('p'); c.className = 'city'; c.textContent = p.city; a.appendChild(c); }
        grid.appendChild(a);
      });
      sec.hidden = false;
    }).catch(function () {});
})();
