// Dispatch EPS v1 (04/12/2026)
// POST {action:'notify', reservation_id}  — admin connecté : envoie l'offre par e-mail aux partenaires choisis
// POST {action:'accept', token}           — public : le premier partenaire qui clique obtient la course
const url = Deno.env.get('SUPABASE_URL') || '', service = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') || '', resend = Deno.env.get('RESEND_API_KEY') || '';
const ADMIN_TO = Deno.env.get('EPS_TO_EMAIL') || 'contact@elite-prestige-services.fr';
const FROM = 'Elite Prestige Services <contact@elite-prestige-services.fr>';
const SITE = 'https://www.elite-prestige-services.fr';
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization,content-type', 'Access-Control-Allow-Methods': 'POST,OPTIONS' };
const json = (v: unknown, status = 200) => new Response(JSON.stringify(v), { status, headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const sha = async (v: string) => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(v))), x => x.toString(16).padStart(2, '0')).join('');
const esc = (v: unknown) => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c] || c));
const H = () => ({ apikey: service, Authorization: 'Bearer ' + service, 'Content-Type': 'application/json' });
const rest = async (path: string, init: RequestInit = {}) => fetch(url + '/rest/v1/' + path, { ...init, headers: { ...H(), ...(init.headers || {}) } });
const eur = (c: number) => (c / 100).toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: 2 }) + ' €';
const day = (d: string) => { try { return new Date(d + 'T12:00:00Z').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Europe/Paris' }); } catch { return d; } };

async function mail(to: string[], subject: string, text: string, html: string, key: string) {
  const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: 'Bearer ' + resend, 'Content-Type': 'application/json', 'Idempotency-Key': key },
    body: JSON.stringify({ from: FROM, to, reply_to: 'contact@elite-prestige-services.fr', subject, text, html }) });
  if (!r.ok) { const e = await r.text(); console.error('eps-dispatch mail', r.status, e.slice(0, 300)); return 'Resend HTTP ' + r.status; }
  return '';
}
function shell(title: string, rows: [string, string][], body: string, cta?: [string, string]) {
  const tr = rows.map(([k, v]) => `<tr><td style="padding:12px 16px;border-bottom:1px solid #3f443f"><span style="font-size:11px;color:#c9aa72;text-transform:uppercase">${esc(k)}</span><div style="font-size:16px;margin-top:4px">${esc(v)}</div></td></tr>`).join('');
  const btn = cta ? `<table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" style="margin-top:22px"><tr><td bgcolor="#e5c389" style="border-radius:9px"><a href="${cta[1]}" style="display:inline-block;padding:15px 28px;color:#161914;text-decoration:none;font-weight:700;font-size:16px">${esc(cta[0])}</a></td></tr></table>` : '';
  return `<!doctype html><html><body style="margin:0;background:#0d120f;font-family:Arial,Helvetica,sans-serif;color:#f4efe5"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" style="padding:24px 12px"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="max-width:600px;background:#172019;border:1px solid #9b8256;border-radius:18px"><tr><td style="padding:28px"><div style="font-family:Georgia,serif;font-size:13px;color:#e5c389;letter-spacing:3px;text-transform:uppercase">Elite Prestige Services</div><div style="font-family:Georgia,serif;font-size:26px;color:#f0d18f;margin:10px 0 16px">${esc(title)}</div><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#101611;border:1px solid #66573b;border-radius:12px">${tr}</table><p style="font-size:14px;line-height:1.7;color:#d9d5cc">${body}</p>${btn}</td></tr></table></td></tr></table></body></html>`;
}
const ride = (r: any): [string, string][] => [
  ['Trajet', r.departure + ' → ' + r.destination], ['Date', day(r.date) + ' à ' + String(r.time || '').slice(0, 5)], ['Véhicule', r.vehicle],
  ['Passagers / bagages', (r.passengers || '?') + ' / ' + (r.luggage || '?')], ...(r.flight_number ? [['Vol', r.flight_number] as [string, string]] : []), ['Référence', r.reference]];

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return json({ error: 'Méthode non autorisée' }, 405);
  if (!url || !service || !resend) return json({ error: 'Configuration incomplète' }, 503);
  let body: any; try { body = await req.json(); } catch { return json({ error: 'Requête invalide' }, 400); }

  if (body?.action === 'notify') {
    const auth = req.headers.get('authorization') || '';
    if (!auth.startsWith('Bearer ')) return json({ error: 'Connexion admin requise' }, 401);
    const a = await fetch(url + '/rest/v1/rpc/eps_is_admin', { method: 'POST', headers: { apikey: service, Authorization: auth, 'Content-Type': 'application/json' }, body: '{}' });
    if (!a.ok || await a.json() !== true) return json({ error: 'Accès administrateur refusé' }, 403);
    const id = String(body.reservation_id || ''); if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ error: 'Réservation invalide' }, 400);
    const [r] = await (await rest('eps_reservations?select=id,reference,departure,destination,date,time,vehicle,passengers,luggage,flight_number,notes&id=eq.' + id)).json();
    const [pr] = await (await rest('eps_chauffeur_offer_prices?select=amount_cents&reservation_id=eq.' + id)).json();
    if (!r || !pr) return json({ error: 'Course non diffusée' }, 409);
    const offers = await (await rest('eps_chauffeur_offers?select=chauffeur_email,emailed_at&emailed_at=is.null&reservation_id=eq.' + id)).json();
    const profiles = await (await rest('eps_chauffeur_profiles?select=email,first_name,vat_registered&status=eq.approved')).json();
    let sent = 0, failed = 0;
    for (const o of offers) {
      const p = profiles.find((x: any) => String(x.email).toLowerCase() === String(o.chauffeur_email).toLowerCase());
      const token = Array.from(crypto.getRandomValues(new Uint8Array(32)), x => x.toString(16).padStart(2, '0')).join('');
      const th = await sha(token);
      const up = await rest('eps_chauffeur_offers?reservation_id=eq.' + id + '&chauffeur_email=eq.' + encodeURIComponent(o.chauffeur_email), { method: 'PATCH', body: JSON.stringify({ token_hash: th }) });
      if (!up.ok) { failed++; continue; }
      const link = SITE + '/chauffeur/mission/?t=' + token;
      const pay = eur(pr.amount_cents) + ' HT' + (p?.vat_registered ? ' + TVA' : '');
      const rows: [string, string][] = [...ride(r), ['Rémunération', pay]];
      const subject = 'Course EPS disponible — ' + day(r.date) + ' — ' + eur(pr.amount_cents) + ' HT';
      const text = ['Bonjour ' + (p?.first_name || '') + ',', '', 'Une course est disponible :', ...rows.map(([k, v]) => k + ' : ' + v), '', 'Le premier chauffeur qui accepte obtient la course :', link, '', 'Elite Prestige Services'].join('\n');
      const html = shell('Nouvelle course disponible', rows, 'Le premier chauffeur qui accepte obtient la course. Les coordonnées du client vous sont envoyées dès l’attribution.', ['Accepter la course →', link]);
      const err = await mail([o.chauffeur_email], subject, text, html, 'eps-dispatch-' + id + '-' + th.slice(0, 16));
      await rest('eps_chauffeur_offers?reservation_id=eq.' + id + '&chauffeur_email=eq.' + encodeURIComponent(o.chauffeur_email), { method: 'PATCH', body: JSON.stringify(err ? { email_error: err } : { emailed_at: new Date().toISOString(), email_error: null }) });
      err ? failed++ : sent++;
    }
    return json({ sent, failed });
  }

  if (body?.action === 'accept') {
    const token = String(body.token || ''); if (!/^[a-f0-9]{64}$/.test(token)) return json({ result: 'lien invalide' });
    const rr = await rest('rpc/eps_dispatch_accept_token', { method: 'POST', body: JSON.stringify({ p_token_hash: await sha(token) }) });
    if (!rr.ok) { console.error('accept', rr.status, await rr.text()); return json({ error: 'Service indisponible' }, 503); }
    const [x] = await rr.json(); const result = x?.result || 'lien invalide';
    if (!x?.reservation_id) return json({ result });
    const [r] = await (await rest('eps_reservations?select=id,reference,departure,destination,date,time,vehicle,passengers,luggage,flight_number,notes,customer_name,customer_phone&id=eq.' + x.reservation_id)).json();
    const [pr] = await (await rest('eps_chauffeur_offer_prices?select=amount_cents&reservation_id=eq.' + x.reservation_id)).json();
    const summary = r ? { departure: r.departure, destination: r.destination, date: r.date, time: String(r.time || '').slice(0, 5), vehicle: r.vehicle, reference: r.reference, pay_cents: pr?.amount_cents ?? null } : null;
    if (result === 'acceptée' && r) {
      const [p] = await (await rest('eps_chauffeur_profiles?select=first_name,last_name,phone,company,vat_registered&email=ilike.' + encodeURIComponent(x.chauffeur_email))).json();
      const who = [p?.first_name, p?.last_name].filter(Boolean).join(' ') + (p?.company ? ' (' + p.company + ')' : '');
      // 1. Admin : notification dans le pilotage + e-mail
      await rest('eps_admin_notifications', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ kind: 'dispatch', source_id: r.id, summary: 'Course ' + r.reference + ' acceptée par ' + who + ' (' + eur(pr?.amount_cents || 0) + ' HT)' }) });
      await mail([ADMIN_TO], 'Dispatch — ' + r.reference + ' acceptée par ' + who, ['Course acceptée par ' + who + ' — ' + (p?.phone || ''), ...ride(r).map(([k, v]) => k + ' : ' + v), 'Rémunération : ' + eur(pr?.amount_cents || 0) + ' HT', '', SITE + '/admin/'].join('\n'),
        shell('Course attribuée', [['Chauffeur', who + ' · ' + (p?.phone || '')], ...ride(r), ['Rémunération', eur(pr?.amount_cents || 0) + ' HT']], 'Le chauffeur a reçu les coordonnées du client.', ['Ouvrir le pilotage →', SITE + '/admin/']), 'eps-dispatch-admin-' + r.id);
      // 2. Chauffeur : confirmation avec les infos client
      const rows: [string, string][] = [...ride(r), ['Client', (r.customer_name || '') + ' · ' + (r.customer_phone || '')], ...(r.notes ? [['Notes', r.notes] as [string, string]] : []), ['Rémunération', eur(pr?.amount_cents || 0) + ' HT' + (p?.vat_registered ? ' + TVA' : '')]];
      await mail([x.chauffeur_email], 'Course confirmée — ' + r.reference, ['La course est à vous.', ...rows.map(([k, v]) => k + ' : ' + v), '', 'Facture à adresser à Elite Prestige Services après la course (dépôt dans votre espace chauffeur).', SITE + '/chauffeur/'].join('\n'),
        shell('La course est à vous', rows, 'Merci de prendre en charge le client à l’heure, en tenue et véhicule impeccables. Après la course, déposez votre facture dans votre espace chauffeur.', ['Mon espace chauffeur →', SITE + '/chauffeur/']), 'eps-dispatch-driver-' + r.id);
      // 3. Autres partenaires : course attribuée
      const others = await (await rest('eps_chauffeur_offers?select=chauffeur_email&emailed_at=not.is.null&reservation_id=eq.' + r.id)).json();
      for (const o of others) if (String(o.chauffeur_email).toLowerCase() !== x.chauffeur_email)
        await mail([o.chauffeur_email], 'Course attribuée — ' + r.reference, 'Merci, la course du ' + day(r.date) + ' (' + r.departure + ' → ' + r.destination + ') a déjà été attribuée.\n\nElite Prestige Services',
          shell('Course déjà attribuée', ride(r).slice(0, 2), 'Merci pour votre réactivité, un autre chauffeur a accepté cette course. À très vite pour la prochaine.'), 'eps-dispatch-closed-' + r.id + '-' + o.chauffeur_email);
    }
    return json({ result, ride: summary });
  }
  return json({ error: 'Action inconnue' }, 400);
});
