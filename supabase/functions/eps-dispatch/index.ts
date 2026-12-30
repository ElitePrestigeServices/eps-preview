// Dispatch EPS v1 (04/12/2026)
// POST {action:'notify', reservation_id}  — admin connecté : envoie l'offre par e-mail aux partenaires choisis
// POST {action:'accept', token}           — public : le premier partenaire qui clique obtient la course
// Courses partagées dans un groupe WhatsApp (06/12/2026) :
// group_create (admin) · group_view / group_apply (public, lien du groupe) · group_confirm / group_reject (admin)
// invoice_view / invoice_upload (public, lien personnel du chauffeur) · group_paid (admin)
// 15/12/2026 : messages d'erreur vus par les chauffeurs passés au vouvoiement
// 16/12/2026 : driver_refuse (admin) : refuse un chauffeur (motif véhicule non conforme) et lui envoie le mail de refus
import { PDFDocument, StandardFonts, rgb } from 'npm:pdf-lib@1.17.1';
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

async function mail(to: string[], subject: string, text: string, html: string, key: string, attachments?: { filename: string; content: string }[]) {
  const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: 'Bearer ' + resend, 'Content-Type': 'application/json', 'Idempotency-Key': key },
    body: JSON.stringify({ from: FROM, to, reply_to: 'contact@elite-prestige-services.fr', subject, text, html, ...(attachments?.length ? { attachments } : {}) }) });
  if (!r.ok) { const e = await r.text(); console.error('eps-dispatch mail', r.status, e.slice(0, 300)); return 'Resend HTTP ' + r.status; }
  return '';
}
function shell(title: string, rows: [string, string][], body: string, cta?: [string, string]) {
  const tr = rows.map(([k, v]) => `<tr><td style="padding:12px 16px;border-bottom:1px solid #3f443f"><span style="font-size:11px;color:#c9aa72;text-transform:uppercase">${esc(k)}</span><div style="font-size:16px;margin-top:4px">${esc(v)}</div></td></tr>`).join('');
  const btn = cta ? `<table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" style="margin-top:22px"><tr><td bgcolor="#e5c389" style="border-radius:9px"><a href="${cta[1]}" style="display:inline-block;padding:15px 28px;color:#161914;text-decoration:none;font-weight:700;font-size:16px">${esc(cta[0])}</a></td></tr></table>` : '';
  return `<!doctype html><html><body style="margin:0;background:#0d120f;font-family:Arial,Helvetica,sans-serif;color:#f4efe5"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0"><tr><td align="center" style="padding:24px 12px"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="max-width:600px;background:#172019;border:1px solid #9b8256;border-radius:18px"><tr><td style="padding:28px"><div style="font-family:Georgia,serif;font-size:13px;color:#e5c389;letter-spacing:3px;text-transform:uppercase">Elite Prestige Services</div><div style="font-family:Georgia,serif;font-size:26px;color:#f0d18f;margin:10px 0 16px">${esc(title)}</div>${tr ? `<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background:#101611;border:1px solid #66573b;border-radius:12px">${tr}</table>` : ''}<p style="font-size:14px;line-height:1.7;color:#d9d5cc">${body}</p>${btn}</td></tr></table></td></tr></table></body></html>`;
}
const ride = (r: any): [string, string][] => [
  ['Trajet', r.departure + ' → ' + r.destination], ['Date', day(r.date) + ' à ' + String(r.time || '').slice(0, 5)], ['Véhicule', r.vehicle],
  ['Passagers / bagages', (r.passengers || '?') + ' / ' + (r.luggage || '?')], ...(r.flight_number ? [['Vol', r.flight_number] as [string, string]] : []), ['Référence', r.reference]];

// Pancarte d'accueil (06/12/2026) : modèle d'Anthony (/chauffeur/pancarte-modele.pdf) + nom du client dans le cadre blanc.
// Pour une course à Paris, la ligne des villes devient « PARIS · CANNES · MONACO ».
const b64 = (u: Uint8Array) => { let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(s); };
async function pancarte(r: any): Promise<{ filename: string; content: string }[]> {
  try {
    const t = await fetch(SITE + '/chauffeur/pancarte-modele.pdf'); if (!t.ok) throw new Error('modèle ' + t.status);
    const doc = await PDFDocument.load(new Uint8Array(await t.arrayBuffer()));
    const page = doc.getPage(0); const H = page.getHeight(), W = page.getWidth();
    const helv = await doc.embedFont(StandardFonts.Helvetica);
    let txt = ''; for (const ch of String(r.customer_name || '').normalize('NFC').replace(/\s+/g, ' ').trim()) { try { helv.encodeText(ch); txt += ch; } catch { /* caractère non imprimable */ } }
    txt = txt.trim() || 'Client';
    let size = 72; while (size > 28 && helv.widthOfTextAtSize(txt, size) > 760) size -= 2;
    page.drawText(txt, { x: (W - helv.widthOfTextAtSize(txt, size)) / 2, y: H - 440 - size * 0.36, size, font: helv, color: rgb(0, 0, 0) });
    if (/paris|cdg|roissy|orly|bourget|versailles|disney|marne/i.test(String(r.departure) + ' ' + String(r.destination))) {
      const times = await doc.embedFont(StandardFonts.TimesRoman), fs = 24, sp = 3.2, gold = rgb(0xc9 / 255, 0xad / 255, 0x73 / 255), line = 'PARIS  ·  CANNES  ·  MONACO';
      page.drawRectangle({ x: 150, y: H - 668, width: 724, height: 36, color: rgb(0, 0, 0) });
      let x = (W - [...line].reduce((a, c) => a + times.widthOfTextAtSize(c, fs) + sp, -sp)) / 2;
      for (const c of line) { page.drawText(c, { x, y: H - 657, size: fs, font: times, color: gold }); x += times.widthOfTextAtSize(c, fs) + sp; }
    }
    return [{ filename: 'pancarte-' + String(r.reference || 'client').replace(/[^\w-]+/g, '') + '.pdf', content: b64(await doc.save()) }];
  } catch (e) { console.error('pancarte', String(e)); return []; }
}

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return json({ error: 'Méthode non autorisée' }, 405);
  if (!url || !service || !resend) return json({ error: 'Configuration incomplète' }, 503);
  let body: any, form: FormData | null = null;
  try {
    if ((req.headers.get('content-type') || '').includes('multipart/form-data')) { form = await req.formData(); body = Object.fromEntries([...form.entries()].filter(([, v]) => typeof v === 'string')); }
    else body = await req.json();
  } catch { return json({ error: 'Requête invalide' }, 400); }

  // Pancarte au format PDF : 'pancarte' (admin, pour une réservation) ou 'pancarte_demo' (public, nom d'exemple)
  if (body?.action === 'pancarte' || body?.action === 'pancarte_demo') {
    let r: any = { customer_name: 'Client EPS', reference: 'exemple', departure: '', destination: body?.paris ? 'Paris' : '' };
    if (body.action === 'pancarte') {
      const auth = req.headers.get('authorization') || '';
      const a = auth.startsWith('Bearer ') ? await fetch(url + '/rest/v1/rpc/eps_is_admin', { method: 'POST', headers: { apikey: service, Authorization: auth, 'Content-Type': 'application/json' }, body: '{}' }) : null;
      if (!a || !a.ok || await a.json() !== true) return json({ error: 'Accès administrateur refusé' }, 403);
      const id = String(body.reservation_id || ''); if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ error: 'Réservation invalide' }, 400);
      [r] = await (await rest('eps_reservations?select=reference,customer_name,departure,destination&id=eq.' + id)).json();
      if (!r) return json({ error: 'Réservation introuvable' }, 404);
    }
    const [f] = await pancarte(r);
    if (!f) return json({ error: 'Pancarte indisponible' }, 503);
    const bin = Uint8Array.from(atob(f.content), c => c.charCodeAt(0));
    return new Response(bin, { headers: { ...cors, 'Content-Type': 'application/pdf', 'Content-Disposition': 'inline; filename="' + f.filename + '"', 'Cache-Control': 'no-store' } });
  }

  // Pancarte plein écran sur le site (/chauffeur/pancarte/?t=…) : jeton du chauffeur (lien de facture ou lien d'acceptation)
  if (body?.action === 'pancarte_view' || body?.action === 'pancarte_pdf') {
    const token = String(body.token || ''); if (!/^[a-f0-9]{64}$/.test(token)) return json({ result: 'lien invalide' });
    const th = await sha(token); let resId = '';
    const [c] = await (await rest('eps_group_candidates?select=reservation_id,status&access_token_hash=eq.' + th)).json();
    if (c && c.status === 'confirmé') resId = c.reservation_id;
    if (!resId) {
      const [o] = await (await rest('eps_chauffeur_offers?select=reservation_id,chauffeur_email&token_hash=eq.' + th)).json();
      if (o) { const [m] = await (await rest('eps_chauffeur_missions?select=status,chauffeur_email&reservation_id=eq.' + o.reservation_id)).json();
        if (m && m.status === 'acceptée' && String(m.chauffeur_email).toLowerCase() === String(o.chauffeur_email).toLowerCase()) resId = o.reservation_id; }
    }
    if (!resId) return json({ result: 'lien invalide' });
    const [r] = await (await rest('eps_reservations?select=reference,customer_name,departure,destination,date,time,status&id=eq.' + resId)).json();
    if (!r || r.status === 'annulée') return json({ result: 'lien invalide' });
    if (r.date && Date.now() > new Date(r.date + 'T23:59:59Z').getTime() + 3 * 86400000) return json({ result: 'expiré' });
    if (body.action === 'pancarte_pdf') {
      const [f] = await pancarte(r); if (!f) return json({ error: 'Pancarte indisponible' }, 503);
      return new Response(Uint8Array.from(atob(f.content), ch => ch.charCodeAt(0)), { headers: { ...cors, 'Content-Type': 'application/pdf', 'Content-Disposition': 'inline; filename="' + f.filename + '"', 'Cache-Control': 'no-store' } });
    }
    return json({ result: 'ok', name: r.customer_name || 'Client', paris: /paris|cdg|roissy|orly|bourget|versailles|disney|marne/i.test(String(r.departure) + ' ' + String(r.destination)), date: r.date, time: String(r.time || '').slice(0, 5) });
  }

  if (body?.action === 'driver_refuse') {
    const auth = req.headers.get('authorization') || '';
    if (!auth.startsWith('Bearer ')) return json({ error: 'Connexion admin requise' }, 401);
    const a = await fetch(url + '/rest/v1/rpc/eps_is_admin', { method: 'POST', headers: { apikey: service, Authorization: auth, 'Content-Type': 'application/json' }, body: '{}' });
    if (!a.ok || await a.json() !== true) return json({ error: 'Accès administrateur refusé' }, 403);
    const id = String(body.chauffeur_id || ''); if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ error: 'Chauffeur invalide' }, 400);
    const [p] = await (await rest('eps_chauffeur_profiles?select=user_id,email,first_name,status&user_id=eq.' + id)).json();
    if (!p || !p.email) return json({ error: 'Chauffeur introuvable' }, 404);
    if (p.status === 'approved') return json({ error: 'Ce chauffeur est validé : suspends-le d’abord.' }, 409);
    const up = await rest('eps_chauffeur_profiles?user_id=eq.' + id, { method: 'PATCH', body: JSON.stringify({ status: 'excluded', reviewed_at: new Date().toISOString() }) });
    if (!up.ok) return json({ error: 'Mise à jour impossible' }, 500);
    const hi = 'Bonjour' + (p.first_name ? ' ' + p.first_name : '') + ',';
    const lines = ['Merci pour votre inscription chez Elite Prestige Services.', 'Malheureusement, votre véhicule ne correspond pas à nos standards, nous ne pouvons donc pas donner suite à votre candidature.', 'Bonne continuation,'];
    const text = [hi, '', ...lines, 'Anthony – Elite Prestige Services'].join('\n');
    const html = shell('Votre inscription chauffeur', [], esc(hi) + '<br><br>' + lines.map(esc).join('<br><br>') + '<br>Anthony – Elite Prestige Services');
    const err = await mail([p.email], 'Votre inscription chauffeur – Elite Prestige Services', text, html, 'eps-driver-refuse-' + id);
    return json(err ? { result: 'refusé', mail: 'échec', error: err } : { result: 'refusé', mail: 'envoyé' });
  }

  if (body?.action === 'notify') {
    const auth = req.headers.get('authorization') || '';
    if (!auth.startsWith('Bearer ')) return json({ error: 'Connexion admin requise' }, 401);
    const a = await fetch(url + '/rest/v1/rpc/eps_is_admin', { method: 'POST', headers: { apikey: service, Authorization: auth, 'Content-Type': 'application/json' }, body: '{}' });
    if (!a.ok || await a.json() !== true) return json({ error: 'Accès administrateur refusé' }, 403);
    const id = String(body.reservation_id || ''); if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ error: 'Réservation invalide' }, 400);
    const [r] = await (await rest('eps_reservations?select=id,reference,departure,destination,date,time,vehicle,passengers,luggage,flight_number,notes,partner_code&id=eq.' + id)).json();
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
      const rows: [string, string][] = [...ride(r), ['Rémunération', pay], ['Paiement', r.partner_code ? 'Sous un mois environ (course d’une agence partenaire)' : 'Sous 24 à 48 h après la course']]; /* 30/12/2026 (Anthony) */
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
      await mail([x.chauffeur_email], 'Course confirmée — ' + r.reference, ['La course est à vous.', ...rows.map(([k, v]) => k + ' : ' + v), '', 'Pancarte d’accueil en plein écran : ' + SITE + '/chauffeur/pancarte/?t=' + token, 'Facture à adresser à Elite Prestige Services après la course (dépôt dans votre espace chauffeur).', SITE + '/chauffeur/'].join('\n'),
        shell('La course est à vous', rows, 'Merci de prendre en charge le client à l’heure, en tenue et véhicule impeccables. La pancarte d’accueil au nom du client s’affiche en plein écran ici : <a href="' + SITE + '/chauffeur/pancarte/?t=' + token + '" style="color:#e5c389">ouvrir la pancarte</a> (aussi jointe en PDF pour l’imprimer). Après la course, déposez votre facture dans votre espace chauffeur.', ['Mon espace chauffeur →', SITE + '/chauffeur/']), 'eps-dispatch-driver-' + r.id, await pancarte(r));
      // 3. Autres partenaires : course attribuée
      const others = await (await rest('eps_chauffeur_offers?select=chauffeur_email&emailed_at=not.is.null&reservation_id=eq.' + r.id)).json();
      for (const o of others) if (String(o.chauffeur_email).toLowerCase() !== x.chauffeur_email)
        await mail([o.chauffeur_email], 'Course attribuée — ' + r.reference, 'Merci, la course du ' + day(r.date) + ' (' + r.departure + ' → ' + r.destination + ') a déjà été attribuée.\n\nElite Prestige Services',
          shell('Course déjà attribuée', ride(r).slice(0, 2), 'Merci pour votre réactivité, un autre chauffeur a accepté cette course. À très vite pour la prochaine.'), 'eps-dispatch-closed-' + r.id + '-' + o.chauffeur_email);
    }
    return json({ result, ride: summary });
  }
  // ================= Courses partagées dans un groupe (06/12/2026) =================
  const rnd = () => Array.from(crypto.getRandomValues(new Uint8Array(32)), x => x.toString(16).padStart(2, '0')).join('');
  const isAdmin = async () => {
    const auth = req.headers.get('authorization') || '';
    if (!auth.startsWith('Bearer ')) return false;
    const a = await fetch(url + '/rest/v1/rpc/eps_is_admin', { method: 'POST', headers: { apikey: service, Authorization: auth, 'Content-Type': 'application/json' }, body: '{}' });
    return a.ok && (await a.json()) === true;
  };
  const one = async (path: string) => { const r = await rest(path); if (!r.ok) return null; const [x] = await r.json(); return x || null; };
  const patch = (path: string, v: unknown) => rest(path, { method: 'PATCH', headers: { Prefer: 'return=minimal' }, body: JSON.stringify(v) });
  const RES = 'id,reference,status,departure,destination,date,time,vehicle,passengers,luggage,flight_number,notes,customer_name,customer_phone';
  const publicRide = (r: any, o: any) => ({ departure: r.departure, destination: r.destination, date: r.date, time: String(r.time || '').slice(0, 5), vehicle: r.vehicle,
    passengers: r.passengers, luggage: r.luggage, flight: r.flight_number ? 'oui' : '', reference: r.reference, pay_cents: o.amount_cents });
  const OK_MIME = ['application/pdf', 'image/jpeg', 'image/png'];
  async function store(bucket: string, path: string, f: File) {
    const r = await fetch(url + '/storage/v1/object/' + bucket + '/' + path, { method: 'POST', headers: { apikey: service, Authorization: 'Bearer ' + service, 'Content-Type': f.type, 'x-upsert': 'false' }, body: f });
    if (!r.ok) { console.error('store', bucket, r.status, (await r.text()).slice(0, 200)); return false; }
    return true;
  }
  const fileOf = (k: string) => { const f = form?.get(k); return f && typeof f !== 'string' && (f as File).size > 0 ? f as File : null; };
  const badFile = (f: File | null) => !!f && (!OK_MIME.includes(f.type) || f.size > 10 * 1024 * 1024);
  const safe = (n: string) => n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^\w.\-]+/g, '_').slice(-60);
  const extOf = (f: File) => f.type === 'application/pdf' ? 'pdf' : f.type === 'image/png' ? 'png' : 'jpg';

  if (body?.action === 'group_create') {
    if (!await isAdmin()) return json({ error: 'Accès administrateur refusé' }, 403);
    const id = String(body.reservation_id || ''); if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ error: 'Réservation invalide' }, 400);
    const cents = Math.round(Number(body.amount_cents)); if (!Number.isInteger(cents) || cents < 100) return json({ error: 'Rémunération invalide' }, 400);
    const r = await one('eps_reservations?select=' + RES + '&id=eq.' + id);
    if (!r || r.status !== 'confirmée') return json({ error: 'La réservation doit être confirmée.' }, 409);
    const m = await one('eps_chauffeur_missions?select=status,chauffeur_email&reservation_id=eq.' + id);
    if (m && (m.status !== 'proposée' || m.chauffeur_email)) return json({ error: 'Course déjà attribuée ou en validation.' }, 409);
    await patch('eps_group_offers?reservation_id=eq.' + id + '&status=eq.ouverte', { status: 'fermée' });
    const token = rnd();
    const ins = await rest('eps_group_offers', { method: 'POST', headers: { Prefer: 'return=representation' }, body: JSON.stringify({ reservation_id: id, token_hash: await sha(token), amount_cents: cents }) });
    if (!ins.ok) { console.error('group_create', ins.status, await ins.text()); return json({ error: 'Création impossible' }, 500); }
    if (!m) {
      await rest('eps_chauffeur_missions', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ reservation_id: id, status: 'proposée' }) });
      await rest('eps_chauffeur_offer_prices', { method: 'POST', headers: { Prefer: 'return=minimal,resolution=merge-duplicates' }, body: JSON.stringify({ reservation_id: id, amount_cents: cents }) });
    }
    const link = SITE + '/chauffeur/course/?t=' + token;
    const message = ['🚘 COURSE DISPO — ' + day(r.date) + ' à ' + String(r.time || '').slice(0, 5),
      '📍 ' + r.departure + ' → ' + r.destination, '🚐 ' + r.vehicle + ' · ' + (r.passengers || '?') + ' pax · ' + (r.luggage || '?') + ' bagages',
      '💶 ' + eur(cents) + ' HT pour le chauffeur', '', 'Le premier qui prend la course par le lien l’a (carte VTC + assurance demandées) :', link].join('\n');
    return json({ link, message });
  }

  if (body?.action === 'group_view' || body?.action === 'group_apply') {
    const token = String(body.token || ''); if (!/^[a-f0-9]{64}$/.test(token)) return json({ result: 'lien invalide' });
    const o = await one('eps_group_offers?select=id,reservation_id,amount_cents,status&token_hash=eq.' + await sha(token));
    if (!o) return json({ result: 'lien invalide' });
    const r = await one('eps_reservations?select=' + RES + '&id=eq.' + o.reservation_id);
    if (!r) return json({ result: 'lien invalide' });
    const rp = publicRide(r, o);
    const open = o.status === 'ouverte' && r.status === 'confirmée';
    if (body.action === 'group_view') return json({ result: open ? 'ouverte' : 'prise', ride: rp });
    if (!open) return json({ result: 'prise', ride: rp });
    // ---- candidature
    const v = (k: string, max = 120) => String(body[k] || '').trim().slice(0, max);
    const c = { first_name: v('first_name', 60), last_name: v('last_name', 60), email: v('email', 160).toLowerCase(), phone: v('phone', 30), company: v('company', 120),
      siret: v('siret', 20).replace(/\s/g, ''), revtc: v('revtc', 40), vehicle: v('vehicle', 120), plate: v('plate', 15).toUpperCase(), vat_registered: body.vat === 'true', certify: body.certify === 'true' };
    if (!c.first_name || !c.last_name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(c.email) || c.phone.replace(/\D/g, '').length < 9 || !c.vehicle)
      return json({ error: 'Merci d’indiquer votre nom, votre e-mail, votre téléphone et votre véhicule.' }, 400);
    if (!/^\d{14}$/.test(c.siret)) return json({ error: 'Le SIRET doit faire 14 chiffres.' }, 400);
    if (!c.certify) return json({ error: 'Merci de cocher la case : carte VTC et assurance à jour.' }, 400);
    const prof = await one('eps_chauffeur_profiles?select=user_id,status&status=eq.approved&email=ilike.' + encodeURIComponent(c.email));
    const fv = fileOf('doc_vtc'), fa = fileOf('doc_insurance');
    if (badFile(fv) || badFile(fa)) return json({ error: 'Documents en PDF, JPG ou PNG, 10 Mo maximum.' }, 400);
    if (!prof && (!fv || !fa)) return json({ error: 'Merci d’ajouter la photo de votre carte VTC et de votre attestation d’assurance.' }, 400);
    // premier arrivé : on verrouille l'offre avant tout envoi de fichier
    const lock = await rest('eps_group_offers?id=eq.' + o.id + '&status=eq.ouverte', { method: 'PATCH', headers: { Prefer: 'return=representation' }, body: JSON.stringify({ status: 'en_validation' }) });
    const locked = lock.ok ? await lock.json() : [];
    if (!locked.length) return json({ result: 'prise', ride: rp });
    const mUp = await rest('eps_chauffeur_missions?reservation_id=eq.' + r.id + '&status=eq.proposée&or=(chauffeur_email.is.null,chauffeur_email.eq.)', { method: 'PATCH', headers: { Prefer: 'return=representation' }, body: JSON.stringify({ status: 'en_validation', chauffeur_email: c.email, assigned_at: new Date().toISOString() }) });
    if (!mUp.ok || !(await mUp.json()).length) { await patch('eps_group_offers?id=eq.' + o.id, { status: 'fermée' }); return json({ result: 'prise', ride: rp }); }
    const cid = crypto.randomUUID();
    const paths: Record<string, string | null> = { doc_vtc_path: null, doc_insurance_path: null };
    for (const [k, f, label] of [['doc_vtc_path', fv, 'carte-vtc'], ['doc_insurance_path', fa, 'assurance']] as [string, File | null, string][]) {
      if (!f) continue;
      const path = 'groupe/' + cid + '/' + label + '.' + extOf(f);
      if (await store('eps-chauffeur-documents', path, f)) paths[k] = path;
    }
    if (!prof && (!paths.doc_vtc_path || !paths.doc_insurance_path)) {
      await patch('eps_group_offers?id=eq.' + o.id, { status: 'ouverte' });
      await patch('eps_chauffeur_missions?reservation_id=eq.' + r.id, { status: 'proposée', chauffeur_email: '', assigned_at: null });
      return json({ error: 'L’envoi des documents a échoué, merci de réessayer.' }, 500);
    }
    const ins = await rest('eps_group_candidates', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ id: cid, offer_id: o.id, reservation_id: r.id, ...c, registered_driver: !!prof, ...paths }) });
    if (!ins.ok) {
      console.error('group_apply', ins.status, await ins.text());
      await patch('eps_group_offers?id=eq.' + o.id, { status: 'ouverte' });
      await patch('eps_chauffeur_missions?reservation_id=eq.' + r.id, { status: 'proposée', chauffeur_email: '', assigned_at: null });
      return json({ error: 'Service indisponible, merci de réessayer.' }, 503);
    }
    const who = c.first_name + ' ' + c.last_name + (c.company ? ' (' + c.company + ')' : '');
    await rest('eps_admin_notifications', { method: 'POST', headers: { Prefer: 'return=minimal' }, body: JSON.stringify({ kind: 'dispatch', source_id: cid, summary: 'Course ' + r.reference + ' prise par ' + who + ' via le groupe : à valider' }) });
    await mail([ADMIN_TO], 'À valider — ' + r.reference + ' prise par ' + who,
      ['Course prise via le lien du groupe par ' + who + ' — ' + c.phone + ' — ' + c.email, 'SIRET : ' + c.siret + (c.revtc ? ' · Registre VTC : ' + c.revtc : '') + ' · ' + c.vehicle + (c.plate ? ' ' + c.plate : ''),
        ...ride(r).map(([k, v]) => k + ' : ' + v), '', 'Vérifie ses documents et confirme dans l’admin (fiche de la course) :', SITE + '/admin/'].join('\n'),
      shell('Course à valider', [['Chauffeur', who + ' · ' + c.phone], ['SIRET', c.siret + (c.revtc ? ' · REVTC ' + c.revtc : '')], ['Véhicule', c.vehicle + (c.plate ? ' · ' + c.plate : '')], ...ride(r), ['Rémunération', eur(o.amount_cents) + ' HT']],
        (prof ? 'Chauffeur déjà validé chez toi.' : 'Nouveau chauffeur : vérifie sa carte VTC et son assurance.') + ' Le bon de commande part dès que tu confirmes.', ['Ouvrir l’admin →', SITE + '/admin/']), 'eps-group-admin-' + cid);
    await mail([c.email], 'Course réservée pour vous — ' + r.reference,
      ['Bonjour ' + c.first_name + ',', '', 'Merci, la course du ' + day(r.date) + ' (' + r.departure + ' → ' + r.destination + ') vous est réservée.', 'Nous vérifions vos documents et vous envoyons le bon de commande avec les coordonnées du client très vite.', '', 'Elite Prestige Services'].join('\n'),
      shell('Course réservée', ride(r).slice(0, 3), 'Nous vérifions vos documents. Vous recevez le bon de commande avec les coordonnées du client dès la validation.'), 'eps-group-ack-' + cid);
    return json({ result: 'reçue', ride: rp });
  }

  if (body?.action === 'group_confirm' || body?.action === 'group_reject' || body?.action === 'group_paid') {
    if (!await isAdmin()) return json({ error: 'Accès administrateur refusé' }, 403);
    const cid = String(body.candidate_id || ''); if (!/^[0-9a-f-]{36}$/i.test(cid)) return json({ error: 'Candidat invalide' }, 400);
    const c = await one('eps_group_candidates?select=*&id=eq.' + cid); if (!c) return json({ error: 'Candidat introuvable' }, 404);
    const o = await one('eps_group_offers?select=id,amount_cents,status&id=eq.' + c.offer_id);
    const r = await one('eps_reservations?select=' + RES + '&id=eq.' + c.reservation_id);
    if (!o || !r) return json({ error: 'Course introuvable' }, 404);
    if (body.action === 'group_paid') {
      if (c.status !== 'confirmé') return json({ error: 'Chauffeur non confirmé' }, 409);
      await patch('eps_group_candidates?id=eq.' + cid, { paid_at: c.paid_at ? null : new Date().toISOString() });
      return json({ ok: true, paid: !c.paid_at });
    }
    if (c.status !== 'à_valider') return json({ error: 'Déjà traité' }, 409);
    if (body.action === 'group_reject') {
      await patch('eps_group_candidates?id=eq.' + cid, { status: 'refusé' });
      await patch('eps_chauffeur_missions?reservation_id=eq.' + r.id + '&chauffeur_email=eq.' + encodeURIComponent(c.email), { status: 'proposée', chauffeur_email: '', assigned_at: null });
      await patch('eps_group_offers?id=eq.' + o.id, { status: 'ouverte' });
      await mail([c.email], 'Course ' + r.reference + ' — non attribuée', 'Bonjour ' + c.first_name + ',\n\nNous ne pouvons pas vous confier cette course, merci pour votre réactivité.\n\nElite Prestige Services',
        shell('Course non attribuée', ride(r).slice(0, 2), 'Nous ne pouvons pas vous confier cette course. Merci pour votre réactivité, à bientôt.'), 'eps-group-reject-' + cid);
      return json({ ok: true, reopened: true });
    }
    // confirmation : bon de commande + lien personnel pour la facture
    const token = rnd();
    await patch('eps_group_candidates?id=eq.' + cid, { status: 'confirmé', confirmed_at: new Date().toISOString(), access_token_hash: await sha(token) });
    await patch('eps_chauffeur_missions?reservation_id=eq.' + r.id, { status: 'acceptée', chauffeur_email: c.email, accepted_at: new Date().toISOString() });
    await patch('eps_group_offers?id=eq.' + o.id, { status: 'attribuée' });
    const link = SITE + '/chauffeur/facture/?t=' + token;
    const pay = eur(o.amount_cents) + ' HT' + (c.vat_registered ? ' + TVA' : '');
    const rows: [string, string][] = [['Bon de commande', r.reference], ...ride(r).filter(([k]) => k !== 'Référence'), ['Client', (r.customer_name || '') + ' · ' + (r.customer_phone || '')],
      ...(r.notes ? [['Notes', r.notes] as [string, string]] : []), ['Rémunération', pay], ['Donneur d’ordre', 'Elite Prestige Services · contact@elite-prestige-services.fr']];
    const err = await mail([c.email], 'Bon de commande — ' + r.reference + ' — ' + day(r.date),
      ['Bonjour ' + c.first_name + ',', '', 'La course est à vous. Bon de commande :', ...rows.map(([k, v]) => k + ' : ' + v), '',
        'Accueil du client à votre nom, à l’heure, tenue et véhicule impeccables. Gardez ce bon de commande à bord (réservation préalable).',
        'Pancarte d’accueil en plein écran : ' + SITE + '/chauffeur/pancarte/?t=' + token + ' (aussi jointe en PDF pour l’imprimer).', 'Après la course, envoyez votre facture à Elite Prestige Services par ce lien :', link, '', 'Elite Prestige Services'].join('\n'),
      shell('Bon de commande', rows, 'La course est à vous. Accueil du client à votre nom, à l’heure, tenue et véhicule impeccables. Gardez ce bon de commande à bord : il prouve la réservation préalable. La pancarte d’accueil au nom du client s’affiche en plein écran ici : <a href="' + SITE + '/chauffeur/pancarte/?t=' + token + '" style="color:#e5c389">ouvrir la pancarte</a> (aussi jointe en PDF pour l’imprimer). Après la course, envoyez votre facture à Elite Prestige Services par le bouton ci-dessous.', ['Envoyer ma facture →', link]), 'eps-group-bon-' + cid, await pancarte(r));
    return json({ ok: true, mailed: !err, error: err || undefined });
  }

  if (body?.action === 'invoice_view' || body?.action === 'invoice_upload') {
    const token = String(body.token || ''); if (!/^[a-f0-9]{64}$/.test(token)) return json({ result: 'lien invalide' });
    const c = await one('eps_group_candidates?select=id,offer_id,reservation_id,first_name,last_name,company,email,status,invoice_at,paid_at&access_token_hash=eq.' + await sha(token));
    if (!c || c.status !== 'confirmé') return json({ result: 'lien invalide' });
    const o = await one('eps_group_offers?select=amount_cents&id=eq.' + c.offer_id);
    const r = await one('eps_reservations?select=' + RES + '&id=eq.' + c.reservation_id);
    if (!o || !r) return json({ result: 'lien invalide' });
    const info = { ...publicRide(r, o), invoice_at: c.invoice_at, paid_at: c.paid_at, name: c.first_name };
    if (body.action === 'invoice_view') return json({ result: 'ok', ride: info });
    const f = fileOf('invoice'); if (!f || badFile(f)) return json({ error: 'Facture en PDF, JPG ou PNG, 10 Mo maximum.' }, 400);
    const amount = Math.round(Number(String(body.amount || '').replace(',', '.')) * 100);
    if (!Number.isInteger(amount) || amount < 100) return json({ error: 'Merci d’indiquer le montant TTC de votre facture.' }, 400);
    const stamp = new Date().toISOString().slice(0, 10);
    const path = 'groupe/' + c.id + '/' + Date.now() + '-facture.' + extOf(f);
    if (!await store('eps-chauffeur-factures', path, f)) return json({ error: 'Envoi impossible, merci de réessayer.' }, 500);
    // copie dans la compta (Mes achats) : Claude la lit et saisit la ligne
    await store('eps-compta', 'docs/achats/' + stamp + '-facture-chauffeur-' + safe(r.reference) + '-' + safe(c.last_name) + '-' + String(Date.now()).slice(-6) + '.' + extOf(f), f);
    await patch('eps_group_candidates?id=eq.' + c.id, { invoice_path: path, invoice_filename: safe(f.name || 'facture'), invoice_amount_cents: amount, invoice_at: new Date().toISOString() });
    const who = c.first_name + ' ' + c.last_name + (c.company ? ' (' + c.company + ')' : '');
    await mail([ADMIN_TO], 'Facture reçue — ' + r.reference + ' — ' + who + ' — ' + eur(amount) + ' TTC',
      ['Facture de ' + who + ' pour la course ' + r.reference + ' : ' + eur(amount) + ' TTC (prévu ' + eur(o.amount_cents) + ' HT).', 'Elle est dans l’admin (fiche de la course) et dans Compta → Mes achats.', SITE + '/admin/'].join('\n'),
      shell('Facture chauffeur reçue', [['Chauffeur', who], ['Course', r.reference + ' · ' + day(r.date)], ['Montant facturé', eur(amount) + ' TTC'], ['Prévu', eur(o.amount_cents) + ' HT']], 'La facture est rangée dans Compta → Mes achats. Marque-la « Payée » dans la fiche de la course après ton virement.', ['Ouvrir l’admin →', SITE + '/admin/']), 'eps-group-invoice-' + c.id + '-' + stamp);
    return json({ result: 'reçue' });
  }

  return json({ error: 'Action inconnue' }, 400);
});
