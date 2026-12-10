#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions EN / IT / ES / RU / ZH de la page « Chauffeur privé pour mariage sur la Côte d'Azur » (nuit du 10/12/2026, priorité 0 g).
Mêmes faits que la version FR (/chauffeur-prive-mariage-cote-dazur/) : voiture des mariés, arrivées d'invités suivies à l'aéroport de Nice
(T1/T2 ; ≈ 35 min jusqu'à Cannes, 25-35 min jusqu'à Mougins, 1 h 30-2 h jusqu'à Saint-Tropez), navettes du jour J, travail avec le
wedding planner, mise en relation avec nos partenaires (wedding planners, hélicoptère, jet, yachts, villas ; chacun facture sa prestation),
retours de nuit, domaines et villas, hors saison. Aucun prix, aucun nom de partenaire.
Usage : python3 scripts/translate_pages.py scripts/translate_mariage.py"""

GROUP = {
    'fr': '/chauffeur-prive-mariage-cote-dazur/',
    'en': '/en/wedding-chauffeur-french-riviera/',
    'it': '/it/autista-privato-matrimonio-costa-azzurra/',
    'es': '/es/chofer-privado-boda-costa-azul/',
    'ru': '/ru/chastnyj-shofer-svadba-lazurnyj-bereg/',
    'zh-Hans': '/zh/french-riviera-wedding-private-driver/',
}

T = {
'en': dict(
 tpl='en/private-chauffeur-cannes', hl='en', book='/?lang=en#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hello, I would like to organise chauffeur transfers for a wedding on the French Riviera',
 title='Wedding chauffeur on the French Riviera | EPS',
 desc='Wedding chauffeur on the French Riviera: the couple’s car, guest shuttles, airport arrivals and late-night returns, planned with your wedding planner.',
 crumbs=('Breadcrumb', 'Home'),
 eyebrow='Wedding · Private chauffeur · French Riviera',
 h1='Wedding chauffeur on the French Riviera',
 intro=('Getting married in Cannes, Mougins, Antibes, Saint-Tropez or at a country estate in the hills? Elite Prestige Services, a premium '
        'private chauffeur service based in Cannes, looks after the journeys of the couple, the families and the guests, from the first '
        'airport arrival to the last ride home at night, 24/7 on reservation. The price is fixed per vehicle, not per person, and is '
        'confirmed before you book.'),
 cta='Plan my wedding transfers',
 sections=[
  ('The couple’s car', '<p>For the drive to the town hall, the church or the venue, choose a <strong>First Class</strong> car (Mercedes '
   'S-Class / EQS or similar) or a <strong>Business Class</strong> car (Mercedes E-Class / EQE or similar). Your chauffeur arrives early, '
   'opens the doors, helps with the dress and can wait during the photo session. Send us the running order of the day: every journey is '
   'timed to your schedule, with a margin for the unexpected.</p>'),
  ('Welcoming your guests', '<p>Wedding guests often fly in from far away, on several flights over several days. Each arrival at Nice Côte '
   'd’Azur airport, Terminal 1 or Terminal 2, is tracked in real time and your guests are met with a name sign. From the airport, allow '
   'about 35 minutes to Cannes, about 25 to 35 minutes to Mougins and about 1 h 30 to 2 hours to Saint-Tropez. The Business Van (Mercedes '
   'V-Class Extra-Long or similar, 7 passengers, 7 suitcases) takes a whole family and its luggage in one trip. See also '
   '<a href="/en/nice-airport-cannes-private-transfer/">Nice airport to Cannes</a>.</p>'),
  ('On the day: shuttles and rotations', '<p>Between the ceremony, the cocktail hour and the dinner, guests are often staying in several '
   'hotels. Shuttles between hotels, ceremony and reception are planned in advance, with one or more vehicles depending on the number of '
   'guests and availability. Name a best man, a maid of honour or a relative as the contact person: our team can be reached on WhatsApp '
   'all day long.</p>'),
  ('Working with your wedding planner', '<p>If a wedding planner is organising your day, they become our point of contact for logistics: '
   'they send us the running order, the list of guests to drive, the flights and the hotel addresses, and we send back a detailed '
   'transport plan (who rides in which car, at what time, from where to where). On the day, the on-site coordinator can call the '
   'chauffeur directly to bring a shuttle forward or push it back, for instance when the photo session runs over or dinner starts late. '
   'Our chauffeurs know how a wedding works: dark suit, discretion during the ceremony, a spotless car ready early for the photos, and '
   'they can welcome international guests in English.</p>'),
  ('We can also introduce you to our partners', '<p>No wedding planner yet? We can put you in touch with wedding planners on the French '
   'Riviera we work with. For an arrival your guests will remember, we can also introduce you to helicopter and private jet companies, to '
   'yacht charter firms for a day at sea with your guests, and to villa rental agencies to house the family. Each partner sends you its '
   'own quote and invoices its own service directly; we take care of your journeys by car. See '
   '<a href="/en/villa-rental-private-chauffeur-french-riviera/">chauffeur for your villa rental</a> and '
   '<a href="/en/private-jet-helicopter-charter-french-riviera/">private jet and helicopter</a>.</p>'),
  ('Late-night returns', '<p>This is often the trickiest moment: at 2 a.m., at an estate in the hills, there are no taxis and no public '
   'transport. Include the returns in your booking. With an hourly hire, on quotation, the chauffeur stays on site and drives guests back '
   'as the night goes on; if the party goes on longer, the extra time is agreed with you.</p>'),
  ('Estates, villas and reception venues', '<p>Estates in the hills of Mougins, Grasse or the Var, and villas on Cap d’Antibes or the '
   'Saint-Tropez peninsula, are often reached by narrow lanes. Send us the exact address, the access instructions and the venue contact: '
   'the chauffeur checks the route beforehand. See also <a href="/en/private-chauffeur-saint-tropez/">private chauffeur in Saint-Tropez</a> '
   'and <a href="/en/private-chauffeur-grasse/">private chauffeur in Grasse</a>.</p>'),
  ('Off-season weddings and the day after', '<p>More and more couples choose autumn, winter or early spring: venues are easier to book, '
   'the light is still beautiful and the roads are quieter. Days are shorter, so we time the shuttles for guests to arrive before dark on '
   'the hill roads. In the rain, the couple is dropped as close to the entrance as possible, with umbrellas on board. The day-after '
   'brunch, an outing to Monaco or Èze and the airport departures can be included in the same request, so your guests have nothing to '
   'organise.</p>'),
  ('Vehicles', '<p>First Class (3 passengers) for the couple. Business Class (3 passengers, 3 suitcases) for parents or witnesses. '
   'Business Van (7 passengers, 7 suitcases) for guest shuttles. Electric Class (100% electric EQE or EQS) for a wedding that cares about '
   'its footprint. Baby seats and boosters on request. Book early for a June or September wedding, the busiest months.</p>'),
 ],
 faq_title='Frequently asked questions',
 faq=[
  ('What happens if the party runs late?', 'With an hourly hire, the chauffeur adapts to your evening; the extra time is agreed with you.'),
  ('Can you meet guests at the airport over several days?', 'Yes. Send us the list of flights: each arrival is tracked in real time and the guests are met with a name sign.'),
  ('Can you work directly with our wedding planner?', 'Yes. Send us their details: we build the transport plan with them, and their on-site coordinator can call the chauffeur on the day.'),
  ('Can you recommend a wedding planner?', 'Yes, we can introduce you to wedding planners on the French Riviera; each one sends you its own quote.'),
  ('Is the price per person?', 'No, it is per vehicle. Each car (couple, witnesses, guest shuttles) has a fixed price, confirmed before you book.'),
  ('Do your chauffeurs speak English?', 'Yes, guests from abroad can be welcomed in English, and you can send your request in French or English.'),
 ],
 related=[('/en/villa-rental-private-chauffeur-french-riviera/', 'Villa rental with chauffeur'), ('/en/corporate-events-chauffeur/', 'Events chauffeur'),
          ('/en/private-helicopter-french-riviera/', 'Private helicopter'), ('/en/private-chauffeur-cannes/', 'Private chauffeur Cannes')],
),
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei organizzare i trasferimenti con autista per un matrimonio in Costa Azzurra',
 title='Autista privato per matrimonio in Costa Azzurra | EPS',
 desc='Autista privato per il vostro matrimonio in Costa Azzurra: auto degli sposi, navette per gli ospiti, arrivi in aeroporto e rientri notturni.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Matrimonio · Autista privato · Costa Azzurra',
 h1='Autista privato per matrimonio in Costa Azzurra',
 intro=('Vi sposate a Cannes, a Mougins, ad Antibes, a Saint-Tropez o in una tenuta dell’entroterra? Elite Prestige Services, servizio di '
        'autista privato di alta gamma con base a Cannes, organizza gli spostamenti degli sposi, delle famiglie e degli ospiti, dal primo '
        'arrivo in aeroporto all’ultimo rientro della notte, 24 ore su 24 e 7 giorni su 7 su prenotazione. Il prezzo è fisso, per veicolo '
        'e non per persona, e vi viene confermato prima della prenotazione.'),
 cta='Organizzare i trasferimenti del matrimonio',
 sections=[
  ('L’auto degli sposi', '<p>Per il tragitto verso il municipio, la chiesa o la tenuta, scegliete una <strong>First Class</strong> '
   '(Mercedes Classe S / EQS o equivalente) o una <strong>Business Class</strong> (Mercedes Classe E / EQE o equivalente). L’autista arriva '
   'in anticipo, apre le portiere, aiuta a sistemare l’abito e può attendere durante il servizio fotografico. Inviateci il programma della '
   'giornata: ogni tragitto è calibrato sui vostri orari, con un margine per gli imprevisti.</p>'),
  ('L’arrivo degli ospiti', '<p>Gli ospiti arrivano spesso da lontano, con voli diversi e in giorni diversi. Ogni arrivo all’aeroporto '
   'di Nizza Costa Azzurra, al Terminal 1 o al Terminal 2, è seguito in tempo reale e l’autista accoglie i vostri cari con un cartello. '
   'Dall’aeroporto contate circa 35 minuti fino a Cannes, 25-35 minuti fino a Mougins e da 1 ora e 30 a 2 ore fino a Saint-Tropez. Il '
   'Business Van (Mercedes Classe V Extra-Long o equivalente, 7 passeggeri, 7 bagagli) porta un’intera famiglia con le valigie in un solo '
   'viaggio. Vedi anche <a href="/it/nice-airport-cannes-private-transfer/">aeroporto di Nizza – Cannes</a>.</p>'),
  ('Il giorno del matrimonio: navette e rotazioni', '<p>Tra cerimonia, aperitivo e cena, gli ospiti alloggiano spesso in più hotel. Le '
   'navette tra hotel, luogo della cerimonia e luogo del ricevimento sono pianificate in anticipo, con uno o più veicoli a seconda del '
   'numero di ospiti e delle disponibilità. Indicate un testimone o un parente come referente: il nostro team è raggiungibile su WhatsApp '
   'per tutta la giornata.</p>'),
  ('Lavorare con il vostro wedding planner', '<p>Se un wedding planner organizza il vostro matrimonio, diventa il nostro interlocutore per '
   'la logistica: ci invia il programma, l’elenco degli ospiti da trasportare, i voli e gli indirizzi degli hotel, e noi gli rimandiamo un '
   'piano di trasporto dettagliato (chi sale su quale auto, a che ora, da dove e per dove). Il giorno stesso, il coordinatore sul posto può '
   'chiamare direttamente l’autista per anticipare o ritardare una navetta, per esempio se le foto si allungano o se la cena inizia più '
   'tardi. I nostri autisti conoscono le regole di un matrimonio: abito scuro, discrezione durante la cerimonia, auto pulita e pronta in '
   'anticipo per le foto.</p>'),
  ('Possiamo anche mettervi in contatto con i nostri partner', '<p>Non avete ancora un wedding planner? Possiamo mettervi in contatto con '
   'wedding planner della Costa Azzurra con cui lavoriamo. Per un arrivo che resti nella memoria, vi presentiamo anche compagnie di '
   'elicotteri e di jet privati, società di noleggio yacht per un’uscita in mare con gli ospiti e agenzie di affitto ville per ospitare la '
   'famiglia. Ogni partner vi fa il proprio preventivo e fattura direttamente il suo servizio; noi ci occupiamo dei vostri tragitti in '
   'auto. Vedi <a href="/it/autista-privato-villa-costa-azzurra/">autista per la vostra villa in affitto</a> e '
   '<a href="/it/jet-privato-elicottero-costa-azzurra/">jet privato ed elicottero</a>.</p>'),
  ('I rientri di fine serata', '<p>È spesso il momento più delicato: alle 2 di notte, in una tenuta sulle colline, non ci sono né taxi né '
   'mezzi pubblici. Prevedete i rientri nella prenotazione. Con un servizio a disposizione, su preventivo, l’autista resta sul posto e '
   'riaccompagna gli ospiti nel corso della notte; se la festa si prolunga, il tempo in più viene confermato con voi.</p>'),
  ('Tenute, ville e luoghi di ricevimento', '<p>Le tenute sulle colline di Mougins, di Grasse o del Var e le ville di Cap d’Antibes o della '
   'penisola di Saint-Tropez si raggiungono spesso da strade strette. Inviateci l’indirizzo esatto, le indicazioni di accesso e il contatto '
   'del luogo: l’autista studia il percorso in anticipo. Vedi anche <a href="/it/autista-privato-saint-tropez/">autista privato a '
   'Saint-Tropez</a>.</p>'),
  ('Fuori stagione e il giorno dopo', '<p>Sempre più coppie scelgono l’autunno, l’inverno o l’inizio della primavera: le location sono più '
   'disponibili, la luce resta bella e le strade sono meno trafficate. Le giornate sono più corte, quindi organizziamo le navette perché gli '
   'ospiti arrivino prima del buio sulle strade dell’entroterra. In caso di pioggia, gli sposi scendono il più vicino possibile '
   'all’ingresso, con ombrelli a bordo. Il brunch del giorno dopo, una gita a Monaco o a Èze e le partenze per l’aeroporto possono essere '
   'inclusi nella stessa richiesta.</p>'),
  ('Veicoli', '<p>First Class (3 passeggeri) per gli sposi. Business Class (3 passeggeri, 3 bagagli) per genitori o testimoni. Business '
   'Van (7 passeggeri, 7 bagagli) per le navette degli ospiti. Electric Class (EQE o EQS 100% elettrica) per un matrimonio attento '
   'all’ambiente. Seggiolini e rialzi per bambini su richiesta. Prenotate presto per un matrimonio a giugno o settembre, i mesi più '
   'richiesti.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Cosa succede se la festa si prolunga?', 'Con un servizio a disposizione l’autista si adatta; il tempo in più viene confermato con voi.'),
  ('Potete accogliere gli ospiti in aeroporto per più giorni?', 'Sì, inviateci l’elenco dei voli: ogni arrivo è seguito in tempo reale.'),
  ('Potete lavorare direttamente con il nostro wedding planner?', 'Sì: inviateci i suoi contatti, prepariamo con lui il piano di trasporto e il giorno del matrimonio può chiamare direttamente l’autista.'),
  ('Potete consigliarci un wedding planner?', 'Sì, possiamo mettervi in contatto con wedding planner della Costa Azzurra; ognuno vi fa il proprio preventivo.'),
  ('Il prezzo è a persona?', 'No, è per veicolo. Ogni auto (sposi, testimoni, navette) ha un prezzo fisso, confermato prima della prenotazione.'),
  ('Chi contattare il giorno del matrimonio?', 'Indicate un testimone o un parente: il nostro team resta raggiungibile su WhatsApp tutto il giorno.'),
 ],
 related=[('/it/autista-privato-villa-costa-azzurra/', 'Villa in affitto con autista'), ('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero'),
          ('/it/autista-privato-saint-tropez/', 'Autista privato Saint-Tropez'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera organizar los traslados con chófer para una boda en la Costa Azul',
 title='Chófer privado para bodas en la Costa Azul | EPS',
 desc='Chófer privado para su boda en la Costa Azul: coche de los novios, lanzaderas de invitados, llegadas al aeropuerto y regresos de madrugada.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Boda · Chófer privado · Costa Azul',
 h1='Chófer privado para bodas en la Costa Azul',
 intro=('¿Se casan en Cannes, Mougins, Antibes, Saint-Tropez o en una finca del interior? Elite Prestige Services, servicio de chófer '
        'privado de alta gama con base en Cannes, organiza los desplazamientos de los novios, las familias y los invitados, desde la '
        'primera llegada al aeropuerto hasta el último regreso de la noche, las 24 horas, los 7 días, con reserva. El precio es fijo, por '
        'vehículo y no por persona, y se confirma antes de reservar.'),
 cta='Organizar los traslados de mi boda',
 sections=[
  ('El coche de los novios', '<p>Para ir al ayuntamiento, a la iglesia o a la finca, elijan un <strong>First Class</strong> (Mercedes '
   'Clase S / EQS o similar) o un <strong>Business Class</strong> (Mercedes Clase E / EQE o similar). El chófer llega con antelación, abre '
   'las puertas, ayuda a colocar el vestido y puede esperar durante la sesión de fotos. Envíennos el programa del día: cada trayecto se '
   'ajusta a sus horarios, con margen para los imprevistos.</p>'),
  ('La llegada de los invitados', '<p>Los invitados suelen venir de lejos, en varios vuelos y en días distintos. Cada llegada al aeropuerto '
   'de Niza Costa Azul, Terminal 1 o Terminal 2, se sigue en tiempo real y el chófer recibe a sus familiares con un cartel. Desde el '
   'aeropuerto, calculen unos 35 minutos hasta Cannes, de 25 a 35 minutos hasta Mougins y de 1 h 30 a 2 horas hasta Saint-Tropez. El '
   'Business Van (Mercedes Clase V Extra-Larga o similar, 7 pasajeros, 7 maletas) lleva a toda una familia con su equipaje en un solo '
   'viaje. Vea también <a href="/es/traslado-aeropuerto-niza-cannes/">traslado aeropuerto de Niza – Cannes</a>.</p>'),
  ('El gran día: lanzaderas y rotaciones', '<p>Entre la ceremonia, el cóctel y la cena, los invitados suelen alojarse en varios hoteles. '
   'Las rotaciones entre hoteles, lugar de la ceremonia y lugar del banquete se planifican de antemano, con uno o varios vehículos según el '
   'número de invitados y la disponibilidad. Designen a un testigo o a un familiar como contacto: nuestro equipo está disponible por '
   'WhatsApp durante todo el día.</p>'),
  ('Trabajar con su wedding planner', '<p>Si un wedding planner organiza su boda, se convierte en nuestro interlocutor para la logística: '
   'nos envía el programa, la lista de invitados que hay que trasladar, los vuelos y las direcciones de los hoteles, y nosotros le '
   'devolvemos un plan de transporte detallado (quién va en qué coche, a qué hora, desde dónde y hacia dónde). Ese día, el coordinador '
   'puede llamar directamente al chófer para adelantar o retrasar una rotación, por ejemplo si las fotos se alargan o la cena empieza más '
   'tarde. Nuestros chóferes conocen las normas de una boda: traje oscuro, discreción durante la ceremonia y coche impecable y listo con '
   'antelación para las fotos.</p>'),
  ('También podemos ponerles en contacto con nuestros socios', '<p>¿Todavía no tienen wedding planner? Podemos ponerles en contacto con '
   'wedding planners de la Costa Azul con los que trabajamos. Para una llegada inolvidable, también les presentamos compañías de '
   'helicópteros y de jets privados, empresas de alquiler de yates para una salida al mar con los invitados y agencias de alquiler de '
   'villas para alojar a la familia. Cada socio les hace su propio presupuesto y factura directamente su servicio; nosotros nos ocupamos de '
   'sus trayectos en coche. Vea <a href="/es/chofer-privado-villa-costa-azul/">chófer para su villa de alquiler</a> y '
   '<a href="/es/jet-privado-helicoptero-costa-azul/">jet privado y helicóptero</a>.</p>'),
  ('Los regresos de madrugada', '<p>Suele ser el momento más delicado: a las 2 de la madrugada, en una finca en las colinas, no hay ni '
   'taxis ni transporte público. Incluyan los regresos en la reserva. Con un servicio a disposición, bajo presupuesto, el chófer se queda en '
   'el lugar y lleva a los invitados a lo largo de la noche; si la fiesta se alarga, el tiempo adicional se confirma con ustedes.</p>'),
  ('Fincas, villas y lugares de celebración', '<p>A las fincas de las colinas de Mougins, Grasse o el Var y a las villas del Cap d’Antibes o '
   'de la península de Saint-Tropez se llega a menudo por caminos estrechos. Envíennos la dirección exacta, las indicaciones de acceso y el '
   'contacto del lugar: el chófer estudia el itinerario de antemano. Vea también <a href="/es/chofer-privado-saint-tropez/">chófer privado '
   'en Saint-Tropez</a>.</p>'),
  ('Fuera de temporada y el día siguiente', '<p>Cada vez más parejas eligen el otoño, el invierno o el comienzo de la primavera: los '
   'lugares están más disponibles, la luz sigue siendo bonita y las carreteras están más tranquilas. Los días son más cortos, así que '
   'organizamos las lanzaderas para que los invitados lleguen antes de que anochezca en las carreteras del interior. Si llueve, los novios '
   'bajan lo más cerca posible de la entrada, con paraguas a bordo. El brunch del día siguiente, una excursión a Mónaco o a Èze y las '
   'salidas al aeropuerto pueden incluirse en la misma solicitud.</p>'),
  ('Vehículos', '<p>First Class (3 pasajeros) para los novios. Business Class (3 pasajeros, 3 maletas) para los padres o los testigos. '
   'Business Van (7 pasajeros, 7 maletas) para las lanzaderas de invitados. Electric Class (EQE o EQS 100 % eléctrico) para una boda atenta '
   'al medio ambiente. Sillas y elevadores infantiles bajo petición. Reserven pronto para una boda en junio o septiembre, los meses más '
   'solicitados.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Qué pasa si la fiesta se alarga?', 'Con un servicio a disposición, el chófer se adapta; el tiempo adicional se confirma con ustedes.'),
  ('¿Pueden recibir a invitados en el aeropuerto durante varios días?', 'Sí, envíennos la lista de vuelos: cada llegada se sigue en tiempo real.'),
  ('¿Pueden trabajar directamente con nuestro wedding planner?', 'Sí: envíennos sus datos, preparamos con él el plan de transporte y el día de la boda puede llamar directamente al chófer.'),
  ('¿Pueden recomendarnos un wedding planner?', 'Sí, podemos ponerles en contacto con wedding planners de la Costa Azul; cada uno les hace su propio presupuesto.'),
  ('¿El precio es por persona?', 'No, es por vehículo. Cada coche (novios, testigos, lanzaderas) tiene un precio fijo, confirmado antes de reservar.'),
  ('¿A quién llamar el día de la boda?', 'Designen a un testigo o a un familiar: nuestro equipo está disponible por WhatsApp todo el día.'),
 ],
 related=[('/es/chofer-privado-villa-costa-azul/', 'Villa de alquiler con chófer'), ('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero'),
          ('/es/chofer-privado-saint-tropez/', 'Chófer privado Saint-Tropez'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте, хочу организовать трансферы с шофёром для свадьбы на Лазурном Берегу',
 title='Шофёр на свадьбу на Лазурном Берегу | EPS',
 desc='Частный шофёр на свадьбу на Лазурном Берегу: автомобиль молодожёнов, трансферы гостей, встреча в аэропорту Ниццы и ночные возвращения.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Свадьба · Частный шофёр · Лазурный Берег',
 h1='Частный шофёр на свадьбу на Лазурном Берегу',
 intro=('Свадьба в Каннах, Мужене, Антибе, Сен-Тропе или в поместье в холмах? Elite Prestige Services — сервис частных шофёров высокого '
        'класса из Канн — организует поездки молодожёнов, родных и гостей: от первой встречи в аэропорту до последнего возвращения ночью, '
        'круглосуточно и без выходных, по предварительному заказу. Цена фиксированная, за автомобиль, а не за человека, и подтверждается '
        'до бронирования.'),
 cta='Организовать трансферы на свадьбу',
 sections=[
  ('Автомобиль молодожёнов', '<p>Для поездки в мэрию, церковь или поместье выберите <strong>First Class</strong> (Mercedes S-Класс / EQS '
   'или аналог) или <strong>Business Class</strong> (Mercedes E-Класс / EQE или аналог). Шофёр приезжает заранее, открывает двери, помогает '
   'с платьем и может подождать во время фотосессии. Пришлите нам программу дня: каждая поездка рассчитывается под ваше расписание с '
   'запасом времени.</p>'),
  ('Встреча гостей', '<p>Гости часто прилетают издалека, разными рейсами и в разные дни. Каждый прилёт в аэропорт Ниццы (терминал 1 или '
   '2) отслеживается в реальном времени, шофёр встречает ваших близких с табличкой. Из аэропорта до Канн около 35 минут, до Мужена — '
   '25–35 минут, до Сен-Тропе — от 1 ч 30 мин до 2 часов. Business Van (Mercedes V-Класс Extra-Long или аналог, 7 пассажиров, 7 '
   'чемоданов) увозит всю семью с багажом за одну поездку. См. также <a href="/ru/transfer-aeroport-nicca-kanny/">трансфер аэропорт '
   'Ниццы – Канны</a>.</p>'),
  ('В день свадьбы: трансферы гостей', '<p>Между церемонией, фуршетом и ужином гости часто живут в разных отелях. Рейсы между отелями, '
   'местом церемонии и банкетом планируются заранее, одним или несколькими автомобилями — в зависимости от числа гостей и наличия машин. '
   'Назначьте контактное лицо (свидетеля или родственника): наша команда на связи в WhatsApp весь день.</p>'),
  ('Работа с вашим свадебным организатором', '<p>Если свадьбу готовит wedding planner, он становится нашим контактом по логистике: '
   'присылает программу, список гостей, рейсы и адреса отелей, а мы отправляем ему подробный план перевозок (кто в какой машине, во '
   'сколько, откуда и куда). В сам день координатор может напрямую позвонить шофёру, чтобы сдвинуть рейс — например, если фотосессия '
   'затянулась или ужин начался позже. Наши шофёры знают правила свадьбы: тёмный костюм, деликатность во время церемонии, чистая машина, '
   'готовая к фотосъёмке заранее.</p>'),
  ('Мы также можем познакомить вас с нашими партнёрами', '<p>Ещё нет свадебного организатора? Мы можем связать вас с wedding planners '
   'Лазурного Берега, с которыми работаем. Для запоминающегося прибытия мы также познакомим вас с вертолётными компаниями и компаниями '
   'частной авиации, с компаниями по аренде яхт для морской прогулки с гостями и с агентствами аренды вилл для размещения семьи. Каждый '
   'партнёр сам готовит смету и выставляет счёт за свою услугу; мы отвечаем за ваши поездки на автомобиле. См. '
   '<a href="/ru/chastnyj-shofer-villa-lazurnyj-bereg/">шофёр для арендованной виллы</a> и '
   '<a href="/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/">частный самолёт и вертолёт</a>.</p>'),
  ('Ночные возвращения', '<p>Часто это самый сложный момент: в 2 часа ночи в поместье на холмах нет ни такси, ни общественного '
   'транспорта. Включите возвращения в заказ. При почасовой аренде (по смете) шофёр остаётся на месте и развозит гостей в течение ночи; '
   'если праздник затянется, дополнительное время согласуется с вами.</p>'),
  ('Поместья, виллы и банкетные площадки', '<p>К поместьям на холмах Мужена, Граса или департамента Вар и к виллам на мысе Антиб или '
   'полуострове Сен-Тропе часто ведут узкие дороги. Пришлите точный адрес, инструкции по проезду и контакт площадки: шофёр заранее изучит '
   'маршрут.</p>'),
  ('Свадьба вне сезона и следующий день', '<p>Всё больше пар выбирают осень, зиму или начало весны: площадки свободнее, свет по-прежнему '
   'красив, а дороги спокойнее. Дни короче, поэтому мы планируем трансферы так, чтобы гости приезжали до темноты по горным дорогам. В '
   'дождь молодожёны выходят как можно ближе ко входу, зонты в машине. Бранч на следующий день, поездку в Монако или Эз и отъезды в '
   'аэропорт можно включить в тот же запрос.</p>'),
  ('Автомобили', '<p>First Class (3 пассажира) для молодожёнов. Business Class (3 пассажира, 3 чемодана) для родителей или свидетелей. '
   'Business Van (7 пассажиров, 7 чемоданов) для трансферов гостей. Electric Class (полностью электрические EQE или EQS). Детские кресла и '
   'бустеры по запросу. На июнь и сентябрь — самые востребованные месяцы — бронируйте заранее.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Что, если праздник затянется?', 'При почасовой аренде шофёр подстраивается под вечер; дополнительное время согласуется с вами.'),
  ('Можете встречать гостей в аэропорту несколько дней подряд?', 'Да, пришлите список рейсов: каждый прилёт отслеживается в реальном времени.'),
  ('Можете работать напрямую с нашим свадебным организатором?', 'Да: пришлите его контакты, мы составим с ним план перевозок, а в день свадьбы он сможет звонить шофёру напрямую.'),
  ('Можете порекомендовать свадебного организатора?', 'Да, мы можем познакомить вас со свадебными организаторами Лазурного Берега; каждый готовит свою смету.'),
  ('Цена указана за человека?', 'Нет, за автомобиль. У каждой машины (молодожёны, свидетели, трансферы гостей) фиксированная цена, подтверждённая до бронирования.'),
  ('Можно оформить заказ на русском?', 'Напишите нам в WhatsApp на русском, французском или английском — мы ответим.'),
 ],
 related=[('/ru/chastnyj-shofer-villa-lazurnyj-bereg/', 'Шофёр для виллы'), ('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'),
          ('/ru/transfer-aeroport-nicca-kanny/', 'Трансфер Ницца – Канны'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想为在蔚蓝海岸举办的婚礼预订专车司机接送',
 title='蔚蓝海岸婚礼专车司机 | EPS',
 desc='蔚蓝海岸婚礼专车司机：新人婚车、宾客接驳、尼斯机场接机及深夜返程，可与您的婚礼策划师协调。',
 crumbs=('首页', '首页'),
 eyebrow='婚礼 · 专车司机 · 蔚蓝海岸',
 h1='蔚蓝海岸婚礼专车司机',
 intro=('在戛纳、穆然、昂蒂布、圣特罗佩或山间庄园举办婚礼？Elite Prestige Services 是总部位于戛纳的高端专车司机服务，'
        '负责新人、家人和宾客的全部出行：从第一位宾客抵达机场，到深夜最后一趟返程，提前预订即可全天候服务。'
        '价格固定，按车计算而非按人计算，预订前即告知。'),
 cta='安排婚礼接送',
 sections=[
  ('新人婚车', '<p>前往市政厅、教堂或庄园，可选择 <strong>First Class</strong>（奔驰S级 / EQS 或同级车型）或 '
   '<strong>Business Class</strong>（奔驰E级 / EQE 或同级车型）。司机提前到达，为您开门、协助整理婚纱，并可在拍照时等候。'
   '请把当天流程发给我们：每段行程都按您的时间表安排，并预留余量。</p>'),
  ('宾客接机', '<p>宾客往往远道而来，乘坐不同航班、在不同日期抵达。尼斯蓝色海岸机场1号或2号航站楼的每个航班都会实时跟踪，'
   '司机举牌迎接您的亲友。从机场到戛纳约35分钟，到穆然约25至35分钟，到圣特罗佩约1小时30分至2小时。'
   'Business Van（奔驰V级加长版或同级车型，7名乘客、7件行李）可一次接送一家人和全部行李。'
   '另见 <a href="/zh/nice-airport-cannes-transfer/">尼斯机场至戛纳接送</a>。</p>'),
  ('婚礼当天：宾客接驳', '<p>在仪式、酒会和晚宴之间，宾客常常住在不同的酒店。酒店、仪式场地和宴会场地之间的接驳会提前规划，'
   '根据宾客人数和车辆情况安排一辆或多辆车。请指定一位伴郎、伴娘或亲属作为联系人：我们的团队全天可通过 WhatsApp 联系。</p>'),
  ('与您的婚礼策划师合作', '<p>如果由婚礼策划师筹备婚礼，他就是我们在交通安排上的对接人：他把流程、需接送的宾客名单、航班和酒店地址发给我们，'
   '我们回复一份详细的交通计划（谁坐哪辆车、几点、从哪里到哪里）。婚礼当天，现场协调人可以直接联系司机，'
   '在拍照超时或晚宴推迟时提前或推后接驳。我们的司机熟悉婚礼礼仪：深色正装、仪式期间保持低调、车辆整洁并提前为拍照做好准备。</p>'),
  ('我们也可以为您介绍合作伙伴', '<p>还没有婚礼策划师？我们可以为您介绍与我们合作的蔚蓝海岸婚礼策划师。'
   '若想让到场方式令人难忘，我们还可以为您介绍直升机和私人飞机公司、供宾客出海游玩的游艇租赁公司，以及供家人入住的别墅租赁机构。'
   '每家合作伙伴单独报价，并直接为其服务开具发票；我们负责您的用车。参见 '
   '<a href="/zh/french-riviera-villa-private-driver/">别墅租赁专车司机</a> 和 '
   '<a href="/zh/french-riviera-private-jet-helicopter/">私人飞机和直升机</a>。</p>'),
  ('深夜返程', '<p>这往往是最难安排的时刻：凌晨两点，山间庄园既没有出租车，也没有公共交通。请在预订时就包含返程。'
   '选择包车服务（需报价），司机留在现场，整晚陆续送宾客回去；如果派对延长，额外时间会与您确认。</p>'),
  ('庄园、别墅和宴会场地', '<p>穆然、格拉斯或瓦尔省山间的庄园，以及昂蒂布海角或圣特罗佩半岛的别墅，常常要经过狭窄的小路。'
   '请提供准确地址、进入方式和场地联系人：司机会提前熟悉路线。</p>'),
  ('淡季婚礼和第二天', '<p>越来越多的新人选择秋季、冬季或早春：场地更容易预订，光线依然美丽，道路也更通畅。'
   '冬季白天较短，我们会安排接驳，让宾客在天黑前走完山路。下雨时，新人在尽量靠近入口处下车，车上备有雨伞。'
   '第二天的早午餐、摩纳哥或埃兹一日游以及前往机场的行程，都可以在同一份需求中一并安排。</p>'),
  ('车型', '<p>First Class（3名乘客）供新人使用。Business Class（3名乘客、3件行李）供父母或证婚人使用。'
   'Business Van（7名乘客、7件行李）用于宾客接驳。Electric Class（纯电动 EQE 或 EQS）。可按需提供婴儿座椅和增高座椅。'
   '6月和9月是最热门的月份，请尽早预订。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('如果派对延长怎么办？', '选择包车服务时，司机会根据当晚情况调整；额外时间会与您确认。'),
  ('可以连续几天在机场接待宾客吗？', '可以，请发来航班清单：每个航班都会实时跟踪。'),
  ('可以直接与我们的婚礼策划师合作吗？', '可以。请提供其联系方式，我们与其共同制定交通计划，婚礼当天策划师可直接联系司机。'),
  ('可以为我们推荐婚礼策划师吗？', '可以，我们可以为您介绍蔚蓝海岸的婚礼策划师；每位策划师单独报价。'),
  ('价格是按人计算的吗？', '不是，按车计算。每辆车（新人、证婚人、宾客接驳）都有固定价格，预订前即确认。'),
  ('可以用中文沟通吗？', '您可以通过 WhatsApp 用中文、英文或法文联系我们，我们会尽快回复。'),
 ],
 related=[('/zh/french-riviera-villa-private-driver/', '别墅租赁专车司机'), ('/zh/french-riviera-private-jet-helicopter/', '私人飞机和直升机'),
          ('/zh/nice-airport-cannes-transfer/', '尼斯机场至戛纳接送'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
),
}
