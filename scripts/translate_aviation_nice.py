#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions EN / IT / ES / RU / ZH de la page « Transfert aéroport de Nice : vols commerciaux, jets privés et hélicoptères »
(nuit du 11/12/2026, priorité 0 g). Mêmes faits que la version FR (/aviation-privee-aeroport-nice/).
Faits vérifiés (btob.nice.aeroport.fr/business-aviation-and-helicopters) : terminal aviation d'affaires distinct des T1/T2,
inauguré en 2010, avec poste de douane et contrôles de sûreté propres ; trois sociétés d'assistance (FBO) ; terminal
hélicoptères en service depuis novembre 2015, 14 postes hélicoptères. Temps de trajet repris de la page FR.
Aucun prix, aucun nom de partenaire ni de société tierce.
Usage : python3 scripts/translate_pages.py scripts/translate_aviation_nice.py"""

GROUP = {
    'fr': '/aviation-privee-aeroport-nice/',
    'en': '/en/nice-airport-private-jet-helicopter-chauffeur/',
    'it': '/it/autista-privato-aeroporto-nizza/',
    'es': '/es/chofer-privado-aeropuerto-niza/',
    'ru': '/ru/chastnyj-shofer-aeroport-nicca/',
    'zh-Hans': '/zh/nice-airport-private-driver/',
}

T = {
'en': dict(
 tpl='en/private-chauffeur-cannes', hl='en', book='/?lang=en#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hello, I would like a chauffeur at Nice Côte d’Azur airport',
 title='Nice Airport Chauffeur: Private Jets, Helicopters, Flights | EPS',
 desc='Private chauffeur at Nice Côte d’Azur airport for private jets, helicopters and scheduled flights: Cannes, Monaco, Antibes, Saint-Tropez, villas, yachts.',
 crumbs=('Breadcrumb', 'Home'),
 eyebrow='Airport transfers · Nice Côte d’Azur',
 h1='Nice Airport chauffeur: scheduled flights, private jets and helicopters',
 intro=('Landing at Nice Côte d’Azur by private jet, helicopter or scheduled flight? Elite Prestige Services, a premium private chauffeur '
        'service based in Cannes, takes care of the rest of your journey by road: Cannes, Monaco, Antibes, Saint-Tropez, your villa or your '
        'yacht. The price is fixed, per vehicle rather than per passenger, and confirmed before you book; available 24/7 on advance booking.'),
 cta='Book my chauffeur at Nice Airport',
 sections=[
  ('The business aviation terminal', '<p>Nice Côte d’Azur has a terminal dedicated to business aviation, separate from Terminals 1 and 2 '
   'used by scheduled flights. Opened in 2010, it has its own customs post and its own security checks, and three ground-handling '
   'companies (FBOs) welcome crews and passengers there and coordinate the arrival of the aircraft.</p><p>Access for private-hire vehicles '
   'to this terminal follows the airport’s own rules, so the meeting point with your chauffeur is confirmed in advance, according to the '
   'permissions in force and the instructions of your FBO or operator.</p>'),
  ('How the pick-up works', '<p>For a welcome without waiting, send us when you book: the expected landing time and the aircraft '
   'registration or flight reference if you have it; the name of the FBO receiving you; the number of passengers and the amount of luggage, '
   'including golf bags, trunks or equipment; and the destination address, with any stops on the way.</p><p>If the aircraft is early or '
   'late, simply let the team know on WhatsApp, or ask your FBO to do so: the pick-up time is adjusted.</p>'),
  ('Helicopters: connections to Monaco and the Riviera', '<p>Many travellers continue from Nice to Monaco, Cannes or Saint-Tropez by '
   'helicopter. The airport has its own helicopter terminal, in service since 2015, with 14 helicopter stands. These flights are operated by '
   'specialised, certified companies: we do not operate aircraft and do not sell flights.</p><p><strong>We can also put you in touch with '
   'our partners</strong>: the helicopter and private jet companies we work with, and yacht charter companies if you are boarding a boat next. '
   'Each partner sends its own quote and invoices its service directly; we take care of your journeys by car. See '
   '<a href="/en/private-jet-helicopter-charter-french-riviera/">private jet and helicopter</a>. And if the weather grounds a flight, the road '
   'is still there: about 30 minutes to Monaco and about 35 minutes to Cannes, outside traffic.</p>'),
  ('Frequent destinations after landing', '<p><strong>Cannes</strong>: the Croisette, the Palais des Festivals, the seafront hotels or the '
   'Old Port, about 35 minutes. <strong>Monaco</strong>: Monte-Carlo, the Casino or Port Hercule via the A8 or the Middle Corniche, about '
   '30 minutes. <strong>Antibes and Cap d’Antibes</strong>: about 20 to 30 minutes. <strong>Saint-Tropez</strong>: about 1 h 30 to 2 h '
   'depending on traffic. Further afield, Marseille, Toulon or Italy on quotation. Boarding a yacht? See '
   '<a href="/en/yacht-port-transfers-french-riviera/">transfers to the ports</a>.</p>'),
  ('Arriving on a scheduled flight?', '<p>We also welcome passengers on scheduled flights at Terminals 1 and 2. Your chauffeur follows the '
   'actual arrival time using your flight number, waits for you in the arrivals hall, helps with the luggage and drives you to your hotel, '
   'villa or boat. See <a href="/en/nice-airport-cannes-private-transfer/">Nice Airport – Cannes</a>, '
   '<a href="/en/nice-airport-monaco-private-transfer/">Nice Airport – Monaco</a> and our '
   '<a href="/en/nice-airport-vip-meet-and-greet/">VIP meet and greet</a>.</p>'),
  ('Vehicles for business aviation', '<p><strong>First Class</strong> (Mercedes S-Class / EQS or similar, 3 passengers) for executives and '
   'owners. <strong>Business Class</strong> (Mercedes E-Class / EQE or similar, 3 passengers, 3 bags), the most requested by business '
   'travellers. <strong>Business Van</strong> (Mercedes V-Class Extra-Long or similar, 7 passengers, 7 bags) for a delegation or a full crew. '
   '<strong>Electric Class</strong> (fully electric EQE or EQS) on request. Several vehicles at the same time? Mention it in your request.</p>'),
  ('Hourly hire and other airports', '<p>A day of meetings between Nice, Sophia Antipolis and Monaco, or a same-day return by jet? Hourly '
   'hire, on quotation, keeps the same chauffeur and vehicle, who then takes you back to the terminal for your return flight. Nice is our main '
   'airport, but we also meet you at <a href="/en/cannes-mandelieu-airport-private-chauffeur/">Cannes-Mandelieu</a> (business aviation, '
   '10 to 20 minutes from the Croisette) and in Paris: <a href="/en/paris-cdg-airport-private-transfer/">Charles-de-Gaulle</a>, '
   '<a href="/en/paris-orly-airport-private-transfer/">Orly</a> and <a href="/en/paris-le-bourget-airport-transfer/">Le Bourget</a>.</p>'),
 ],
 faq_title='Frequently asked questions',
 faq=[
  ('Can the chauffeur wait right outside the business aviation terminal?', 'It depends on the airport’s access rules. The exact meeting point is confirmed with you before you land.'),
  ('What if my jet lands early or late?', 'Let us know on WhatsApp, or ask your FBO to do so: the pick-up time is adjusted.'),
  ('Do you sell helicopter or jet flights?', 'No. Flights are operated by certified companies that invoice them directly. We can put you in touch with our partners and we handle the road transfer.'),
  ('How long is the drive from Nice Airport to Monaco?', 'About 30 minutes via the A8 or the Middle Corniche, outside traffic; about 35 minutes to Cannes.'),
  ('Does the price depend on the number of passengers?', 'No, it is per vehicle, not per person. It is fixed and confirmed before you book.'),
  ('Do you also cover Cannes-Mandelieu airport?', 'Yes, see our Cannes-Mandelieu airport chauffeur page.'),
 ],
 related=[('/en/nice-airport-cannes-private-transfer/', 'Nice Airport – Cannes transfer'), ('/en/nice-airport-monaco-private-transfer/', 'Nice Airport – Monaco transfer'),
          ('/en/private-jet-helicopter-charter-french-riviera/', 'Private jet and helicopter'), ('/en/heliport-transfer-chauffeur-monaco-nice-cannes/', 'Heliport transfers'),
          ('/en/cannes-mandelieu-airport-private-chauffeur/', 'Cannes-Mandelieu airport chauffeur'), ('/en/yacht-port-transfers-french-riviera/', 'Yacht and port transfers')],
),
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un autista all’aeroporto di Nizza Costa Azzurra',
 title='Autista aeroporto di Nizza: jet, elicotteri e voli | EPS',
 desc='Autista privato all’aeroporto di Nizza per jet privati, elicotteri e voli di linea: Cannes, Monaco, Antibes, Saint-Tropez, ville e yacht.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Transfer aeroportuali · Nizza Costa Azzurra',
 h1='Autista all’aeroporto di Nizza: voli di linea, jet privati ed elicotteri',
 intro=('Atterrate a Nizza Costa Azzurra con un jet privato, in elicottero o con un volo di linea? Elite Prestige Services, servizio di '
        'autista privato di alta gamma con sede a Cannes, organizza il seguito del viaggio su strada: Cannes, Monaco, Antibes, Saint-Tropez, '
        'la vostra villa o il vostro yacht. Il prezzo è fisso, per veicolo e non a persona, e confermato prima della prenotazione; '
        'disponibili 24 ore su 24, 7 giorni su 7, su prenotazione.'),
 cta='Prenoto il mio autista a Nizza',
 sections=[
  ('Il terminal dell’aviazione d’affari', '<p>L’aeroporto di Nizza dispone di un terminal dedicato all’aviazione d’affari, distinto dai '
   'Terminal 1 e 2 dei voli di linea. Inaugurato nel 2010, ha una propria dogana e propri controlli di sicurezza; tre società di assistenza a '
   'terra (FBO) vi accolgono equipaggi e passeggeri e coordinano l’arrivo dell’aereo.</p><p>L’accesso delle auto con conducente a questo '
   'terminal segue regole proprie dell’aeroporto: il punto d’incontro con l’autista viene quindi confermato in anticipo, in base alle '
   'autorizzazioni in vigore e alle indicazioni del vostro FBO o operatore.</p>'),
  ('Come avviene la presa in carico', '<p>Per un’accoglienza senza attese, indicateci al momento della prenotazione: l’orario di atterraggio '
   'previsto e l’immatricolazione dell’aereo o il riferimento del volo, se li avete; il nome dell’FBO che vi accoglie; il numero di passeggeri e la '
   'quantità di bagagli, comprese sacche da golf, bauli o attrezzature; l’indirizzo di destinazione ed eventuali tappe.</p><p>Se l’aereo è '
   'in anticipo o in ritardo, basta avvisare il team su WhatsApp, o chiedere al vostro FBO di farlo: l’orario viene adeguato.</p>'),
  ('Elicotteri: coincidenze per Monaco e la Riviera', '<p>Molti viaggiatori proseguono da Nizza verso Monaco, Cannes o Saint-Tropez in '
   'elicottero. L’aeroporto ha un proprio terminal elicotteri, in servizio dal 2015, con 14 piazzole. Questi voli sono effettuati da compagnie '
   'specializzate e certificate: noi non operiamo aeromobili e non vendiamo voli.</p><p><strong>Possiamo anche mettervi in contatto con i '
   'nostri partner</strong>: compagnie di elicotteri e di jet privati con cui lavoriamo, e società di noleggio yacht se poi vi imbarcate. Ogni '
   'partner invia il proprio preventivo e fattura direttamente il suo servizio; noi ci occupiamo dei vostri spostamenti in auto. Vedere '
   '<a href="/it/jet-privato-elicottero-costa-azzurra/">jet privato ed elicottero</a>. Se il meteo impedisce il volo, resta la strada: circa '
   '30 minuti per Monaco e circa 35 minuti per Cannes, traffico escluso.</p>'),
  ('Destinazioni frequenti dopo l’atterraggio', '<p><strong>Cannes</strong>: la Croisette, il Palais des Festivals, gli hotel sul lungomare '
   'o il Vieux-Port, circa 35 minuti. <strong>Monaco</strong>: Monte-Carlo, il Casinò o Port Hercule dall’A8 o dalla Moyenne Corniche, circa '
   '30 minuti. <strong>Antibes e Cap d’Antibes</strong>: circa 20-30 minuti. <strong>Saint-Tropez</strong>: circa 1 h 30 - 2 h secondo il '
   'traffico. Più lontano, Marsiglia, Tolone o l’Italia su preventivo. Vi imbarcate su uno yacht? Vedere '
   '<a href="/it/autista-privato-porti-yacht-costa-azzurra/">transfer verso i porti</a>.</p>'),
  ('Arrivate con un volo di linea?', '<p>Accogliamo anche i passeggeri dei voli di linea ai Terminal 1 e 2. L’autista segue l’orario reale di '
   'arrivo grazie al numero del volo, vi attende nella sala arrivi, vi aiuta con i bagagli e vi accompagna in hotel, in villa o alla barca. '
   'Vedere <a href="/it/nice-airport-cannes-private-transfer/">aeroporto di Nizza – Cannes</a> e '
   '<a href="/it/nice-airport-monaco-private-transfer/">aeroporto di Nizza – Monaco</a>.</p>'),
  ('Veicoli per l’aviazione d’affari', '<p><strong>First Class</strong> (Mercedes Classe S / EQS o equivalente, 3 passeggeri) per dirigenti e '
   'proprietari. <strong>Business Class</strong> (Mercedes Classe E / EQE o equivalente, 3 passeggeri, 3 bagagli), la più richiesta da chi '
   'viaggia per lavoro. <strong>Business Van</strong> (Mercedes Classe V Extra-Long o equivalente, 7 passeggeri, 7 bagagli) per una '
   'delegazione o un equipaggio completo. <strong>Electric Class</strong> (EQE o EQS 100 % elettrica) su richiesta. Più veicoli alla stessa '
   'ora? Indicatelo nella richiesta.</p>'),
  ('Disposizione oraria e altri aeroporti', '<p>Una giornata di appuntamenti tra Nizza, Sophia Antipolis e Monaco, o un andata e ritorno in '
   'giornata in jet? La disposizione oraria, su preventivo, vi lascia lo stesso autista e lo stesso veicolo, che vi riporta poi al terminal per '
   'il volo di ritorno. Nizza è il nostro aeroporto principale, ma vi accogliamo anche a '
   '<a href="/it/autista-privato-aeroporto-cannes-mandelieu/">Cannes-Mandelieu</a> e a '
   '<a href="/it/autista-privato-aeroporto-le-bourget/">Parigi-Le Bourget</a>.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('L’autista può attendermi davanti al terminal dell’aviazione d’affari?', 'Dipende dalle regole di accesso dell’aeroporto. Il punto d’incontro esatto vi viene confermato prima dell’atterraggio.'),
  ('E se il mio jet arriva in anticipo o in ritardo?', 'Avvisateci su WhatsApp, o fatelo fare al vostro FBO: l’orario di presa in carico viene adeguato.'),
  ('Vendete voli in elicottero o in jet?', 'No. I voli sono effettuati da compagnie certificate che li fatturano direttamente. Possiamo mettervi in contatto con i nostri partner e ci occupiamo del transfer su strada.'),
  ('Quanto dura il tragitto dall’aeroporto di Nizza a Monaco?', 'Circa 30 minuti dall’A8 o dalla Moyenne Corniche, traffico escluso; circa 35 minuti per Cannes.'),
  ('Il prezzo dipende dal numero di passeggeri?', 'No, è per veicolo e non a persona. È fisso e confermato prima della prenotazione.'),
  ('Servite anche l’aeroporto di Cannes-Mandelieu?', 'Sì, vedere la nostra pagina dedicata all’autista all’aeroporto di Cannes-Mandelieu.'),
 ],
 related=[('/it/nice-airport-cannes-private-transfer/', 'Transfer aeroporto di Nizza – Cannes'), ('/it/nice-airport-monaco-private-transfer/', 'Transfer aeroporto di Nizza – Monaco'),
          ('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero'), ('/it/autista-privato-eliporto-monaco/', 'Autista per l’eliporto'),
          ('/it/autista-privato-aeroporto-cannes-mandelieu/', 'Autista all’aeroporto di Cannes-Mandelieu'), ('/it/autista-privato-porti-yacht-costa-azzurra/', 'Transfer verso porti e yacht')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un chófer en el aeropuerto de Niza Costa Azul',
 title='Chófer aeropuerto de Niza: jets, helicópteros y vuelos | EPS',
 desc='Chófer privado en el aeropuerto de Niza para jets privados, helicópteros y vuelos regulares: Cannes, Mónaco, Antibes, Saint-Tropez, villas, yates.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Traslados aeropuerto · Niza Costa Azul',
 h1='Chófer en el aeropuerto de Niza: vuelos regulares, jets privados y helicópteros',
 intro=('¿Aterriza en Niza Costa Azul en jet privado, en helicóptero o en un vuelo regular? Elite Prestige Services, servicio de chófer '
        'privado de alta gama con base en Cannes, organiza la continuación de su viaje por carretera: Cannes, Mónaco, Antibes, Saint-Tropez, '
        'su villa o su yate. El precio es fijo, por vehículo y no por persona, y se confirma antes de reservar; disponible 24 h, 7 días, '
        'con reserva previa.'),
 cta='Reservar mi chófer en Niza',
 sections=[
  ('La terminal de aviación de negocios', '<p>El aeropuerto de Niza cuenta con una terminal dedicada a la aviación de negocios, distinta '
   'de las Terminales 1 y 2 de los vuelos regulares. Inaugurada en 2010, tiene su propia aduana y sus propios controles de seguridad; tres '
   'empresas de asistencia en tierra (FBO) reciben allí a tripulaciones y pasajeros y coordinan la llegada del avión.</p><p>El acceso de los '
   'vehículos con conductor a esta terminal sigue normas propias del aeropuerto: por eso el punto de encuentro con su chófer se confirma de '
   'antemano, según las autorizaciones vigentes y las indicaciones de su FBO u operador.</p>'),
  ('Cómo se organiza la recogida', '<p>Para una llegada sin esperas, indíquenos al reservar: la hora prevista de aterrizaje y la matrícula '
   'del avión o la referencia del vuelo, si la tiene; el nombre del FBO que le recibe; el número de pasajeros y el volumen de equipaje, '
   'incluidas bolsas de golf, baúles o material; y la dirección de destino, con las paradas intermedias si las hay.</p><p>Si el avión se '
   'adelanta o se retrasa, basta con avisar al equipo por WhatsApp, o pedir a su FBO que lo haga: la hora de recogida se ajusta.</p>'),
  ('Helicópteros: conexiones con Mónaco y la Riviera', '<p>Muchos viajeros continúan desde Niza hacia Mónaco, Cannes o Saint-Tropez en '
   'helicóptero. El aeropuerto tiene su propia terminal de helicópteros, en servicio desde 2015, con 14 puestos de estacionamiento. Estos '
   'vuelos los realizan compañías especializadas y certificadas: no operamos aeronaves ni vendemos vuelos.</p><p><strong>También podemos '
   'ponerle en contacto con nuestros socios</strong>: compañías de helicóptero y de jet privado con las que trabajamos, y empresas de alquiler '
   'de yates si después embarca. Cada socio envía su propio presupuesto y factura directamente su servicio; nosotros nos ocupamos de sus '
   'trayectos en coche. Vea <a href="/es/jet-privado-helicoptero-costa-azul/">jet privado y helicóptero</a>. Y si el tiempo impide volar, '
   'queda la carretera: unos 30 minutos hasta Mónaco y unos 35 minutos hasta Cannes, sin tráfico.</p>'),
  ('Destinos frecuentes tras el aterrizaje', '<p><strong>Cannes</strong>: la Croisette, el Palais des Festivals, los hoteles del paseo '
   'marítimo o el Puerto Viejo, unos 35 minutos. <strong>Mónaco</strong>: Montecarlo, el Casino o el Port Hercule por la A8 o la Moyenne '
   'Corniche, unos 30 minutos. <strong>Antibes y Cap d’Antibes</strong>: unos 20 a 30 minutos. <strong>Saint-Tropez</strong>: de 1 h 30 a '
   '2 h según el tráfico. Más lejos, Marsella, Tolón o Italia bajo presupuesto. ¿Embarca en un yate? Vea '
   '<a href="/es/chofer-privado-puertos-yates-costa-azul/">traslados a los puertos</a>.</p>'),
  ('¿Llega en un vuelo regular?', '<p>También recibimos a los pasajeros de vuelos regulares en las Terminales 1 y 2. Su chófer sigue la hora '
   'real de llegada gracias al número de vuelo, le espera en la sala de llegadas, le ayuda con el equipaje y le lleva a su hotel, su villa o '
   'su barco. Vea <a href="/es/traslado-aeropuerto-niza-cannes/">traslado aeropuerto de Niza – Cannes</a> y '
   '<a href="/es/chofer-privado-monaco/">chófer privado en Mónaco</a>.</p>'),
  ('Vehículos para la aviación de negocios', '<p><strong>First Class</strong> (Mercedes Clase S / EQS o similar, 3 pasajeros) para '
   'directivos y propietarios. <strong>Business Class</strong> (Mercedes Clase E / EQE o similar, 3 pasajeros, 3 maletas), la más pedida en '
   'viajes de negocios. <strong>Business Van</strong> (Mercedes Clase V Extra-Larga o similar, 7 pasajeros, 7 maletas) para una delegación o '
   'una tripulación completa. <strong>Electric Class</strong> (EQE o EQS 100 % eléctrico) bajo petición. ¿Varios vehículos a la misma hora? '
   'Indíquelo en su solicitud.</p>'),
  ('Chófer por horas y otros aeropuertos', '<p>¿Un día de reuniones entre Niza, Sophia Antipolis y Mónaco, o una ida y vuelta en el día en '
   'jet? El servicio por horas, bajo presupuesto, le mantiene el mismo chófer y el mismo vehículo, que después le lleva de vuelta a la '
   'terminal para el vuelo de regreso. Niza es nuestro aeropuerto principal, pero también le recibimos en '
   '<a href="/es/chofer-privado-aeropuerto-cannes-mandelieu/">Cannes-Mandelieu</a> y en '
   '<a href="/es/chofer-privado-aeropuerto-le-bourget/">París-Le Bourget</a>.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Puede esperarme el chófer delante de la terminal de aviación de negocios?', 'Depende de las normas de acceso del aeropuerto. El punto de encuentro exacto se le confirma antes del aterrizaje.'),
  ('¿Y si mi jet llega antes o después de lo previsto?', 'Avísenos por WhatsApp, o pida a su FBO que lo haga: la hora de recogida se ajusta.'),
  ('¿Venden vuelos en helicóptero o en jet?', 'No. Los vuelos los realizan compañías certificadas que los facturan directamente. Podemos ponerle en contacto con nuestros socios y nos ocupamos del traslado por carretera.'),
  ('¿Cuánto se tarda del aeropuerto de Niza a Mónaco?', 'Unos 30 minutos por la A8 o la Moyenne Corniche, sin tráfico; unos 35 minutos hasta Cannes.'),
  ('¿El precio depende del número de pasajeros?', 'No, es por vehículo y no por persona. Es fijo y se confirma antes de reservar.'),
  ('¿También cubren el aeropuerto de Cannes-Mandelieu?', 'Sí, vea nuestra página de chófer en el aeropuerto de Cannes-Mandelieu.'),
 ],
 related=[('/es/traslado-aeropuerto-niza-cannes/', 'Traslado aeropuerto de Niza – Cannes'), ('/es/chofer-privado-monaco/', 'Chófer privado en Mónaco'),
          ('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero'), ('/es/chofer-privado-helipuerto-monaco/', 'Chófer al helipuerto'),
          ('/es/chofer-privado-aeropuerto-cannes-mandelieu/', 'Chófer en el aeropuerto de Cannes-Mandelieu'), ('/es/chofer-privado-puertos-yates-costa-azul/', 'Traslados a puertos y yates')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте, мне нужен шофёр в аэропорту Ниццы',
 title='Шофёр в аэропорту Ниццы: частные самолёты, вертолёты, рейсы | EPS',
 desc='Частный шофёр в аэропорту Ниццы для частных самолётов, вертолётов и регулярных рейсов: Канны, Монако, Антиб, Сен-Тропе, виллы, яхты.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Трансферы из аэропорта · Ницца Лазурный Берег',
 h1='Шофёр в аэропорту Ниццы: регулярные рейсы, частные самолёты и вертолёты',
 intro=('Прилетаете в аэропорт Ниццы на частном самолёте, вертолёте или регулярным рейсом? Elite Prestige Services — сервис частных '
        'шофёров высокого класса из Канн — продолжит ваше путешествие по дороге: Канны, Монако, Антиб, Сен-Тропе, ваша вилла или яхта. '
        'Цена фиксированная, за автомобиль, а не за пассажира, и подтверждается до бронирования; круглосуточно, по предварительной записи.'),
 cta='Заказать шофёра в Ницце',
 sections=[
  ('Терминал деловой авиации', '<p>В аэропорту Ниццы есть отдельный терминал деловой авиации, не связанный с терминалами 1 и 2 '
   'регулярных рейсов. Он открыт в 2010 году, у него собственный таможенный пост и собственный досмотр; три компании наземного '
   'обслуживания (FBO) встречают там экипажи и пассажиров и координируют прибытие самолёта.</p><p>Подъезд автомобилей с водителем к этому '
   'терминалу регулируется собственными правилами аэропорта, поэтому место встречи с шофёром согласуется заранее — с учётом действующих '
   'разрешений и указаний вашего FBO или оператора.</p>'),
  ('Как проходит встреча', '<p>Чтобы встреча прошла без ожидания, сообщите нам при бронировании: расчётное время посадки и бортовой номер '
   'или номер рейса, если он есть; название встречающей вас компании FBO; число пассажиров и объём багажа, включая сумки для гольфа, кофры '
   'или оборудование; адрес назначения и промежуточные остановки, если они нужны.</p><p>Если самолёт прилетает раньше или позже, достаточно '
   'написать команде в WhatsApp или попросить об этом ваш FBO: время подачи будет скорректировано.</p>'),
  ('Вертолёты: пересадка на Монако и Ривьеру', '<p>Многие путешественники летят из Ниццы в Монако, Канны или Сен-Тропе на вертолёте. '
   'В аэропорту есть собственный вертолётный терминал, работающий с 2015 года, с 14 стоянками для вертолётов. Эти полёты выполняют '
   'специализированные сертифицированные компании: мы не эксплуатируем воздушные суда и не продаём полёты.</p><p><strong>Мы также можем '
   'связать вас с нашими партнёрами</strong>: вертолётными компаниями и операторами частных самолётов, с которыми мы работаем, а также с '
   'компаниями по аренде яхт, если дальше вы отправляетесь на борт. Каждый партнёр сам готовит предложение и напрямую выставляет счёт за свои '
   'услуги; мы берём на себя ваши поездки на автомобиле. См. <a href="/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/">частный самолёт и '
   'вертолёт</a>. А если погода не позволяет лететь, остаётся дорога: около 30 минут до Монако и около 35 минут до Канн без пробок.</p>'),
  ('Куда чаще всего едут после посадки', '<p><strong>Канны</strong>: Круазетт, Дворец фестивалей, отели на набережной или Старый порт — '
   'около 35 минут. <strong>Монако</strong>: Монте-Карло, Казино или порт Эркюль по A8 или Средней Корниш — около 30 минут. <strong>Антиб и '
   'мыс Антиб</strong>: около 20–30 минут. <strong>Сен-Тропе</strong>: от 1 ч 30 мин до 2 ч в зависимости от движения. Дальше — Марсель, '
   'Тулон или Италия по запросу. Едете на яхту? См. <a href="/ru/chastnyj-shofer-porty-yakhty-lazurnyj-bereg/">трансферы в порты</a>.</p>'),
  ('Прилетаете регулярным рейсом?', '<p>Мы встречаем и пассажиров регулярных рейсов в терминалах 1 и 2. Шофёр следит за фактическим '
   'временем прилёта по номеру рейса, ждёт вас в зале прилёта, помогает с багажом и везёт в отель, на виллу или на яхту. См. '
   '<a href="/ru/transfer-aeroport-nicca-kanny/">трансфер из аэропорта Ниццы в Канны</a> и '
   '<a href="/ru/transfer-aeroport-nicca-monako/">трансфер из аэропорта Ниццы в Монако</a>.</p>'),
  ('Автомобили для деловой авиации', '<p><strong>First Class</strong> (Mercedes S-класса / EQS или аналог, 3 пассажира) — для '
   'руководителей и владельцев. <strong>Business Class</strong> (Mercedes E-класса / EQE или аналог, 3 пассажира, 3 места багажа) — самый '
   'востребованный в деловых поездках. <strong>Business Van</strong> (Mercedes V-класса Extra-Long или аналог, 7 пассажиров, 7 мест '
   'багажа) — для делегации или всего экипажа. <strong>Electric Class</strong> (полностью электрические EQE или EQS) — по запросу. Нужно '
   'несколько машин одновременно? Укажите это в заявке.</p>'),
  ('Почасовая аренда и другие аэропорты', '<p>День встреч между Ниццей, Софией-Антиполис и Монако или полёт туда и обратно в один день? '
   'Почасовая аренда по запросу оставляет за вами того же шофёра и тот же автомобиль, который затем отвезёт вас в терминал к обратному '
   'вылету. Ницца — наш основной аэропорт, но мы встречаем вас также в '
   '<a href="/ru/chastnyj-shofer-aeroport-kanny-mandelo/">Канн-Манделье</a> и в '
   '<a href="/ru/chastnyj-shofer-aeroport-le-burzhe/">Париже-Ле Бурже</a>.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Может ли шофёр ждать прямо у терминала деловой авиации?', 'Это зависит от правил доступа в аэропорту. Точное место встречи подтверждается до вашей посадки.'),
  ('Что, если мой самолёт прилетит раньше или позже?', 'Напишите нам в WhatsApp или попросите об этом ваш FBO: время подачи будет скорректировано.'),
  ('Вы продаёте полёты на вертолёте или самолёте?', 'Нет. Полёты выполняют сертифицированные компании, которые выставляют за них счёт напрямую. Мы можем связать вас с нашими партнёрами и берём на себя трансфер по дороге.'),
  ('Сколько ехать из аэропорта Ниццы в Монако?', 'Около 30 минут по A8 или Средней Корниш без пробок; до Канн — около 35 минут.'),
  ('Зависит ли цена от числа пассажиров?', 'Нет, цена указана за автомобиль, а не за человека. Она фиксированная и подтверждается до бронирования.'),
  ('Вы работаете и в аэропорту Канн-Манделье?', 'Да, см. нашу страницу о шофёре в аэропорту Канн-Манделье.'),
 ],
 related=[('/ru/transfer-aeroport-nicca-kanny/', 'Трансфер из аэропорта Ниццы в Канны'), ('/ru/transfer-aeroport-nicca-monako/', 'Трансфер из аэропорта Ниццы в Монако'),
          ('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'), ('/ru/chastnyj-shofer-vertoport-monako/', 'Шофёр до вертолётной площадки'),
          ('/ru/chastnyj-shofer-aeroport-kanny-mandelo/', 'Шофёр в аэропорту Канн-Манделье'), ('/ru/chastnyj-shofer-porty-yakhty-lazurnyj-bereg/', 'Трансферы в порты и на яхты')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想预订尼斯蔚蓝海岸机场的专车司机',
 title='尼斯机场专车司机：私人飞机、直升机与航班接机 | EPS',
 desc='尼斯蔚蓝海岸机场专车司机，接私人飞机、直升机和定期航班：前往戛纳、摩纳哥、昂蒂布、圣特罗佩、别墅或游艇。',
 crumbs=('首页', '首页'),
 eyebrow='机场接送 · 尼斯蔚蓝海岸',
 h1='尼斯机场专车司机：定期航班、私人飞机和直升机',
 intro=('乘私人飞机、直升机或定期航班抵达尼斯蔚蓝海岸机场？Elite Prestige Services 是一家总部位于戛纳的高端专车司机服务，'
        '负责您落地后的全部地面行程：戛纳、摩纳哥、昂蒂布、圣特罗佩、您的别墅或游艇。价格固定，按车计算而非按人计算，'
        '预订前即确认；全天24小时、每周7天，需提前预订。'),
 cta='预订尼斯机场专车',
 sections=[
  ('公务航空航站楼', '<p>尼斯机场设有专门的公务航空航站楼，与定期航班使用的1号和2号航站楼分开。该航站楼于2010年启用，'
   '拥有独立的海关和安检；三家地面服务公司（FBO）在此接待机组和乘客，并协调飞机抵达事宜。</p>'
   '<p>专车进入该航站楼须遵守机场的专门规定，因此与司机的会合点会根据现行许可以及您的FBO或运营方的指引提前确认。</p>'),
  ('接机流程', '<p>为免等候，请在预订时告知：预计落地时间以及飞机注册号或航班编号（如有）；接待您的FBO名称；'
   '乘客人数和行李数量，包括高尔夫球包、箱子或器材；目的地地址以及途中需要停靠的地点。</p>'
   '<p>飞机提前或延误时，只需通过WhatsApp通知我们，或请您的FBO通知：接机时间会相应调整。</p>'),
  ('直升机：前往摩纳哥和里维埃拉的衔接', '<p>许多旅客从尼斯乘直升机前往摩纳哥、戛纳或圣特罗佩。机场拥有自己的直升机航站楼，'
   '自2015年起投入使用，设有14个直升机停机位。这些航班由专业持证公司运营：我们不运营飞机，也不出售航班。</p>'
   '<p><strong>我们也可以为您联系合作伙伴</strong>：与我们合作的直升机公司和私人飞机公司，如您之后要登船，还有游艇租赁公司。'
   '每家合作伙伴单独报价，并直接为其服务开具发票；我们负责您的用车行程。参见 '
   '<a href="/zh/french-riviera-private-jet-helicopter/">私人飞机和直升机</a>。如果天气导致无法飞行，仍可走陆路：'
   '不计拥堵，到摩纳哥约30分钟，到戛纳约35分钟。</p>'),
  ('落地后的常见目的地', '<p><strong>戛纳</strong>：十字大道、影节宫、海滨酒店或老港，约35分钟。<strong>摩纳哥</strong>：'
   '蒙特卡洛、赌场或赫丘利港，经A8高速或中段滨海公路，约30分钟。<strong>昂蒂布和昂蒂布角</strong>：约20至30分钟。'
   '<strong>圣特罗佩</strong>：视路况约1小时30分钟至2小时。更远的马赛、土伦或意大利可按报价安排。要登上游艇？参见 '
   '<a href="/zh/french-riviera-yacht-ports-private-driver/">港口接送</a>。</p>'),
  ('乘定期航班抵达？', '<p>我们同样在1号和2号航站楼接待定期航班乘客。司机根据您的航班号跟踪实际到达时间，在到达大厅等候，'
   '协助搬运行李，再送您前往酒店、别墅或游艇。参见 <a href="/zh/nice-airport-cannes-transfer/">尼斯机场至戛纳</a> 和 '
   '<a href="/zh/nice-airport-monaco-transfer/">尼斯机场至摩纳哥</a>。</p>'),
  ('公务航空用车', '<p><strong>First Class</strong>（奔驰S级 / EQS或同级，3名乘客），适合高管和机主。<strong>Business Class</strong>'
   '（奔驰E级 / EQE或同级，3名乘客，3件行李），商务旅客最常选择。<strong>Business Van</strong>（奔驰V级加长版或同级，7名乘客，'
   '7件行李），适合代表团或整个机组。<strong>Electric Class</strong>（纯电动EQE或EQS）可按需提供。需要同时多辆车？请在需求中说明。</p>'),
  ('包车服务和其他机场', '<p>在尼斯、索菲亚科技园和摩纳哥之间安排一整天会议，或乘私人飞机当天往返？包车服务（按报价）'
   '让同一位司机和同一辆车全程陪同，最后送您回到航站楼搭乘返程航班。尼斯是我们的主要机场，我们也在 '
   '<a href="/zh/cannes-mandelieu-airport-private-driver/">戛纳-曼德琉机场</a> 和 '
   '<a href="/zh/paris-le-bourget-airport-private-driver/">巴黎勒布尔歇机场</a> 接机。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('司机可以在公务航空航站楼门口等我吗？', '这取决于机场的进入规定。确切的会合点会在您落地前与您确认。'),
  ('如果我的私人飞机提前或延误怎么办？', '请通过WhatsApp通知我们，或请您的FBO通知：接机时间会相应调整。'),
  ('你们出售直升机或私人飞机航班吗？', '不出售。航班由持证公司运营并直接开具发票。我们可以为您联系合作伙伴，并负责地面接送。'),
  ('从尼斯机场到摩纳哥需要多久？', '不计拥堵，经A8高速或中段滨海公路约30分钟；到戛纳约35分钟。'),
  ('价格与乘客人数有关吗？', '无关，按车计算而非按人计算。价格固定，预订前即确认。'),
  ('你们也服务戛纳-曼德琉机场吗？', '是的，请参见我们的戛纳-曼德琉机场专车司机页面。'),
 ],
 related=[('/zh/nice-airport-cannes-transfer/', '尼斯机场至戛纳专车接送'), ('/zh/nice-airport-monaco-transfer/', '尼斯机场至摩纳哥专车接送'),
          ('/zh/french-riviera-private-jet-helicopter/', '私人飞机和直升机'), ('/zh/monaco-heliport-private-driver/', '直升机场专车接送'),
          ('/zh/cannes-mandelieu-airport-private-driver/', '戛纳-曼德琉机场专车司机'), ('/zh/french-riviera-yacht-ports-private-driver/', '港口和游艇接送')],
),
}
