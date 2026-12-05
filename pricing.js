// Tarifs indicatifs EPS TTC : à confirmer avant paiement ou attribution.
// Toute tarification définitive doit être recalculée côté serveur.
(function () {
  'use strict';
  const fares = {
    'cannes|nice': { 'Business Class': 130, 'Business Van': 160, 'First Class': 200 },
    'cannes|cannes-mandelieu-airport': { 'Business Class': 95, 'Business Van': 115, 'First Class': 120 },
    'cannes|monaco': { 'Business Class': 230, 'Business Van': 260, 'First Class': 330 },
    // 03/11/2026 : van Monaco 260 → 230 et Saint-Tropez 360 → 320 (écart van/berline ramené vers +35 %) ; ajout aéroport de Nice ↔ Monaco.
    'monaco|nice': { 'Business Class': 150, 'Business Van': 195, 'First Class': 240 },
    'cannes|saint-tropez': { 'Business Class': 320, 'Business Van': 370, 'First Class': 460 },
    // 12/11/2026 : stations de ski des Alpes-Maritimes (≈ 90 km et 1 h 30 depuis l'aéroport de Nice, route de montagne,
    // retour à vide). Repère marché : van aéroport de Nice → Isola 2000 ≈ 240-280 USD sur les plateformes.
    // 12/11/2026 (2e passage) : +20 € environ pour la route d'hiver (chaînes, temps de trajet), validé par Anthony.
    'isola-2000|nice': { 'Business Class': 250, 'Business Van': 290, 'First Class': 360 },
    'auron|nice': { 'Business Class': 250, 'Business Van': 290, 'First Class': 360 },
    'cannes|isola-2000': { 'Business Class': 310, 'Business Van': 360, 'First Class': 450 },
    'auron|cannes': { 'Business Class': 310, 'Business Van': 360, 'First Class': 450 }
  };
  // 05/12/2026 : Paris et Île-de-France (courses confiées à des chauffeurs partenaires). Repères marché relevés le 04/12/2026 :
  // CDG → Paris ≈ 87-90 € en berline et 136-147 € en van. First Class ≈ Van + 25 % (comme sur la Côte d'Azur : la Classe S reste au-dessus du van). Pas de majoration salons (Côte d'Azur) à Paris.
  const parisFares = {
    'paris|paris-cdg': { 'Business Class': 95, 'Business Van': 145, 'First Class': 180 },
    'paris|paris-orly': { 'Business Class': 75, 'Business Van': 115, 'First Class': 145 },
    'paris-cdg|paris-orly': { 'Business Class': 125, 'Business Van': 175, 'First Class': 220 },
    'paris|paris-le-bourget': { 'Business Class': 80, 'Business Van': 120, 'First Class': 150 },
    'paris|paris-gare': { 'Business Class': 70, 'Business Van': 100, 'First Class': 125 },
    'disneyland|paris': { 'Business Class': 120, 'Business Van': 170, 'First Class': 215 },
    'paris|versailles': { 'Business Class': 90, 'Business Van': 130, 'First Class': 165 }
  };
  Object.assign(fares, parisFares);
  // Forfait « journée ski » : aller le matin + retour le soir le même jour, même véhicule (≈ 1,6 × l'aller simple).
  const skiDayFares = {
    'isola-2000|nice': { 'Business Class': 400, 'Business Van': 460, 'First Class': 580 },
    'auron|nice': { 'Business Class': 400, 'Business Van': 460, 'First Class': 580 },
    'cannes|isola-2000': { 'Business Class': 500, 'Business Van': 580, 'First Class': 720 },
    'auron|cannes': { 'Business Class': 500, 'Business Van': 580, 'First Class': 720 }
  };
  window.epsIsSkiRoute = function (departure, destination) {
    return [departure, destination].some(v => /\b(isola|auron)\b/.test(normalize(v)));
  };
  // Relevés Blacklane transmis le 26/09/2026. Références de marché, pas tarifs EPS validés.
  // Les trajets aéroport sont directionnels : les prix retour restent à confirmer.
  const airportReferences = {
    'saint-jean-cap-ferrat': { 'Business Class': 99, 'Business Van': 120, 'First Class': 152 },
    'antibes': { 'Business Class': 131, 'Business Van': 173, 'First Class': 200 },
    'cannes': { 'Business Class': 138, 'Business Van': 184, 'First Class': 213 },
    'mandelieu': { 'Business Class': 157, 'Business Van': 218, 'First Class': 251 },
    'monaco': { 'Business Class': 160, 'Business Van': 225, 'First Class': 259 },
    'theoule': { 'Business Class': 182, 'Business Van': 265, 'First Class': 316 },
    'saint-tropez': { 'Business Class': 413, 'Business Van': 425, 'First Class': 472 }
  };
  // Périodes majorées (clients directs). Source de vérité : table Supabase pricing_events,
  // chargée au démarrage via eps-pricing-config ; cette liste ne sert qu'en secours.
  // On applique la PLUS FORTE majoration (salon, saison ou dernière minute), sans cumul.
  // Les partenaires (code agence) ont le tarif de base toute l'année, sans aucune majoration.
  let events = [
    { name: 'MIPIM 2027', start: '2027-03-15', end: '2027-03-19', percent: 20 },
    { name: 'Festival de Cannes 2027', start: '2027-05-11', end: '2027-05-22', percent: 25 },
    { name: 'Grand Prix de Monaco 2027', start: '2027-06-03', end: '2027-06-07', percent: 25 },
    { name: 'Cannes Lions 2027', start: '2027-06-21', end: '2027-06-25', percent: 20 },
    { name: 'Haute saison été 2027', start: '2027-07-01', end: '2027-08-31', percent: 15, kind: 'saison' },
    { name: 'Cannes Yachting Festival 2027', start: '2027-09-07', end: '2027-09-12', percent: 15 }
  ];
  const CONFIG_URL = 'https://lrtuztxjngdvrnjuwxfr.supabase.co/functions/v1/eps-pricing-config';
  let partnerCode = '';
  try {
    const q = new URLSearchParams(location.search);
    const fromUrl = (q.get('partenaire') || q.get('partner') || '').toUpperCase().trim();
    if (/^[A-Z0-9-]{3,24}$/.test(fromUrl)) { partnerCode = fromUrl; localStorage.setItem('eps_partner', fromUrl); }
    else partnerCode = (localStorage.getItem('eps_partner') || '').toUpperCase();
  } catch (_) {}
  window.epsPartner = null;
  window.epsPricingReady = fetch(CONFIG_URL + (partnerCode ? '?partner=' + encodeURIComponent(partnerCode) : ''), { cache: 'no-store' })
    .then(r => r.ok ? r.json() : null)
    .then(cfg => {
      if (!cfg) return;
      if (Array.isArray(cfg.events)) events = cfg.events;
      if (cfg.partner && cfg.partner.code) window.epsPartner = cfg.partner;
      else if (partnerCode) { try { localStorage.removeItem('eps_partner'); } catch (_) {} }
    })
    .catch(() => {});
  const normalize = value => String(value || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  function city(value) {
    const v = normalize(value);
    if (v.includes('mandelieu') && /aeroport|airport|aerodrome/.test(v)) return 'cannes-mandelieu-airport';
    if (/\bsaint tropez\b/.test(v)) return 'saint-tropez';
    if (/\bmonaco\b|\bmonte carlo\b/.test(v)) return 'monaco';
    if (/\bcannes\b/.test(v) && !/mandelieu/.test(v)) return 'cannes';
    if (/\bnice\b/.test(v)) return 'nice';
    return null;
  }
  function isNiceAirport(value) {
    const v = normalize(value);
    return (/\bnice\b|\bnce\b/.test(v)) &&
      /\baeroport\b|\bairport\b|\bnce\b|\bcote d azur\b/.test(v);
  }
  // Outil de comparaison interne : ne pas afficher ces relevés comme un devis EPS.
  window.epsMarketReference = function (request) {
    if (request.type !== 'Transfert' || !isNiceAirport(request.departure)) return null;
    const destination = city(request.destination);
    const price = airportReferences[destination]?.[request.vehicle];
    return price ? { amount: price, provider: 'Blacklane', recordedOn: '2026-09-26',
      direction: 'Nice Aéroport → ' + destination, indicative: true } : null;
  };
  // Indicative client preview for tightly defined known zones only.
  // Browser estimates never authorize a payment or confirm a reservation.
  function knownZone(value) {
    const v = normalize(value);
    if ((/\bnice\b/.test(v) || /\bnce\b/.test(v)) &&
        /\baeroport\b|\bairport\b|\bnce\b/.test(v)) return 'nice-airport';
    if (/\bmandelieu\b/.test(v) && /\baeroport\b|\bairport\b|\baerodrome\b/.test(v)) return 'mandelieu-airport';
    // 19/11/2026 : un hôtel ou une adresse à Cannes, Monaco ou Saint-Tropez (« Hôtel Martinez, Cannes ») donne aussi le prix fixe.
    if (/\bcannes\b/.test(v) && !/\b(?:mandelieu|bocca|cannet|super cannes|aeroport|airport|aerodrome)\b/.test(v)) return 'cannes-centre';
    if (/\bmonaco\b|\bmonte carlo\b/.test(v) && !/\b(?:aeroport|airport|heliport)\b/.test(v)) return 'monaco';
    if (/\b(?:saint|st) tropez\b/.test(v)) return 'saint-tropez';
    // Une rue « de Paris » dans une autre ville (avenue de Paris, Nice) n'est pas Paris.
    const otherCity = /\b(?:nice|antibes|menton|grasse|cagnes|vence|frejus|marseille|toulon|lyon|bordeaux|lille|vincennes)\b/.test(v.replace(/\bgare de lyon\b/g, ''));
    if (otherCity && !/\b(?:cdg|roissy|charles de gaulle|orly|bourget)\b/.test(v)) return null;
    if (/\b(?:cdg|roissy|charles de gaulle)\b/.test(v)) return 'paris-cdg';
    if (/\borly\b/.test(v)) return 'paris-orly';
    if (/\bbourget\b/.test(v)) return 'paris-le-bourget';
    if (/\bdisney|\bmarne la vallee\b|\bchessy\b/.test(v)) return 'disneyland';
    if (/\bversailles\b/.test(v)) return 'versailles';
    if (/\bparis\b/.test(v) && /\bgare (?:de lyon|du nord|de l est|montparnasse|saint lazare|d austerlitz|de bercy)\b/.test(v)) return 'paris-gare';
    if (/\bparis\b/.test(v) || /\bgare (?:du nord|de l est|montparnasse|saint lazare|d austerlitz)\b/.test(v)) return 'paris';
    if (/\bisola\b/.test(v)) return 'isola-2000';
    if (/\bauron\b/.test(v)) return 'auron';
    return null;
  }
  function pickupParis(date, time) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date || '') || !/^\d{2}:\d{2}$/.test(time || '')) return NaN;
    const [year, month, day] = date.split('-').map(Number);
    const [hour, minute] = time.split(':').map(Number);
    if (hour > 23 || minute > 59) return NaN;
    const utc = Date.UTC(year, month - 1, day, hour, minute);
    const formatter = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Paris',
      year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' });
    let instant = utc;
    for (let i = 0; i < 3; i++) {
      const parts = Object.fromEntries(formatter.formatToParts(new Date(instant)).map(part => [part.type, part.value]));
      const represented = Date.UTC(+parts.year, +parts.month - 1, +parts.day, +parts.hour, +parts.minute);
      instant += utc - represented;
    }
    return instant;
  }
  window.epsEstimatePrice = function (request) {
    if (request.type !== 'Transfert') return null;
    const from = knownZone(request.departure), to = knownZone(request.destination);
    const pair = [from, to].sort().join('|');
    const routes = {
      'cannes-centre|nice-airport': 'cannes|nice',
      'cannes-centre|mandelieu-airport': 'cannes|cannes-mandelieu-airport',
      'cannes-centre|monaco': 'cannes|monaco',
      'cannes-centre|saint-tropez': 'cannes|saint-tropez',
      'monaco|nice-airport': 'monaco|nice',
      'isola-2000|nice-airport': 'isola-2000|nice',
      'auron|nice-airport': 'auron|nice',
      'cannes-centre|isola-2000': 'cannes|isola-2000',
      'auron|cannes-centre': 'auron|cannes',
      'paris|paris-cdg': 'paris|paris-cdg',
      'paris-cdg|paris-gare': 'paris|paris-cdg',
      'paris|paris-orly': 'paris|paris-orly',
      'paris-gare|paris-orly': 'paris|paris-orly',
      'paris-cdg|paris-orly': 'paris-cdg|paris-orly',
      'paris|paris-le-bourget': 'paris|paris-le-bourget',
      'paris-gare|paris-le-bourget': 'paris|paris-le-bourget',
      'paris|paris-gare': 'paris|paris-gare',
      'disneyland|paris': 'disneyland|paris',
      'disneyland|paris-gare': 'disneyland|paris',
      'paris|versailles': 'paris|versailles',
      'paris-gare|versailles': 'paris|versailles'
    };
    // Electric Class : tarif Business Class (EQE) ; l'EQS est confirmé au tarif First dans le devis.
    const table = request.skiDay && skiDayFares[routes[pair]] ? skiDayFares : fares;
    const base = table[routes[pair]]?.[request.vehicle === 'Electric Class' ? 'Business Class' : request.vehicle];
    if (!base || !request.date || !request.time) return null;
    const hours = (pickupParis(request.date, request.time) - Date.now()) / 3600000;
    if (!Number.isFinite(hours) || hours < 2) return null;
    const partner = window.epsPartner && request.partnerCode && request.partnerCode === window.epsPartner.code ? window.epsPartner : null;
    // Partenaire : tarif fixe sans majoration, moins sa remise éventuelle (22/11/2026), arrondi aux 5 € les plus proches.
    if (partner) {
      const discount = Math.max(0, Math.min(30, Number(partner.discount) || 0));
      const amount = discount ? Math.round(base * (1 - discount / 100) / 5) * 5 : base;
      return { amount, base, event: null, urgency: 0, percent: 0, partner: partner.name, discount, indicative: true };
    }
    const isParis = Object.prototype.hasOwnProperty.call(parisFares, routes[pair]);
    const event = isParis ? null : events.filter(item => request.date >= item.start && request.date <= item.end)
      .sort((a, b) => b.percent - a.percent)[0];
    const urgency = hours <= 6 ? 30 : hours <= 24 ? 20 : hours <= 48 ? 10 : 0;
    const percent = Math.max(event?.percent || 0, urgency);
    const applied = (event && (event.percent || 0) >= urgency) ? event : null;
    return { amount: Math.ceil(base * (1 + percent / 100) / 5) * 5,
      base, event: applied?.name || null, season: applied?.kind === 'saison', urgency, percent, indicative: true };
  };
  Object.defineProperty(window, 'epsPricingConfig', { get: () => ({ fares, parisFares, skiDayFares, events, airportReferences }) });
})();
