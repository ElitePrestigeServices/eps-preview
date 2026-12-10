#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions EN / IT / ES / RU / ZH de la page « Aviation privée à Cannes-Mandelieu » (nuit du 10/12/2026, priorité 0 g).
Mêmes faits que la version FR (/aviation-privee-cannes-mandelieu/), sans nom de société : la section sur un opérateur
d'hélicoptère est remplacée par la mise en relation avec nos partenaires (hélicoptère, jet), qui facturent eux-mêmes.
Faits vérifiés : FBO ouvert dès 6 h 30, contrôle aérien dès 8 h, fermeture 20 h (1er janv.–8 mars et 19 oct.–31 déc.),
21 h (9 mars–3 mai et 24 août–18 oct.), 22 h (4 mai–23 août) ; accès A8 sortie 41 (en.cannes.aeroport.fr/airport) ;
arrivées IFR des jets et turbopropulseurs pendant les grands événements de l'été soumises à un créneau (COHOR)
(ecologie.gouv.fr, fiche Cannes). Aucun prix, aucun nom de partenaire.
Usage : python3 scripts/translate_pages.py scripts/translate_cannes_mandelieu.py"""

GROUP = {
    'fr': '/aviation-privee-cannes-mandelieu/',
    'en': '/en/cannes-mandelieu-airport-private-chauffeur/',
    'it': '/it/autista-privato-aeroporto-cannes-mandelieu/',
    'es': '/es/chofer-privado-aeropuerto-cannes-mandelieu/',
    'ru': '/ru/chastnyj-shofer-aeroport-kanny-mandelo/',
    'zh-Hans': '/zh/cannes-mandelieu-airport-private-driver/',
}

T = {
'en': dict(
 tpl='en/private-chauffeur-cannes', hl='en', book='/?lang=en#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hello, I would like a chauffeur at Cannes-Mandelieu airport',
 title='Cannes-Mandelieu Airport Private Chauffeur | EPS',
 desc='Private chauffeur for your private jet or helicopter at Cannes-Mandelieu: the Croisette in about 10 to 20 minutes, ports, villas, meetings.',
 crumbs=('Breadcrumb', 'Home'),
 eyebrow='Business aviation · Cannes-Mandelieu Airport',
 h1='Private chauffeur at Cannes-Mandelieu Airport',
 intro=('Landing by private jet or helicopter at Cannes-Mandelieu? Elite Prestige Services, a premium private chauffeur service based in '
        'Cannes, meets you at the confirmed meeting point and drives you to the Croisette in about 10 to 20 minutes, or to your villa, your '
        'yacht or your meeting, 24/7 on booking. The price is fixed, per vehicle rather than per passenger, and confirmed before you book.'),
 cta='Book my chauffeur at Cannes-Mandelieu',
 sections=[
  ('A business airport on Cannes’ doorstep', '<p>Cannes-Mandelieu is dedicated to general and business aviation: private jets suited '
   'to its runway, light aircraft, helicopters and flying clubs. Its proximity to central Cannes makes it a favourite arrival point during '
   'the Film Festival, the trade shows at the Palais des Festivals or a stay on the Riviera. Not every aircraft can land there: depending '
   'on your jet, you may arrive at Nice Côte d’Azur instead, which we also serve (see <a href="/en/nice-airport-cannes-private-transfer/">'
   'Nice Airport to Cannes transfer</a>).</p>'),
  ('Opening hours to keep in mind', '<p>According to the airport, the FBO opens at 6:30 am and air traffic control at 8:00 am all year. '
   'Closing time depends on the season: 8:00 pm from 1 January to 8 March and from 19 October to 31 December, 9:00 pm from 9 March to '
   '3 May and from 24 August to 18 October, and 10:00 pm from 4 May to 23 August. During the major summer events, IFR arrivals of jets and '
   'turboprops also require a slot. Your crew or operator will know the details; we simply book your chauffeur on the confirmed time.</p>'),
  ('Drive times from Cannes-Mandelieu', '<p>Croisette and Palais des Festivals: about 10 to 20 minutes in normal traffic. Cannes harbours '
   '(Vieux-Port, Port Canto): about 10 to 20 minutes as well. Mougins, Antibes, Nice or Monaco: scheduled on booking, with a time agreed in '
   'advance. Saint-Tropez: about 1 h 30 from Cannes on the A8 westbound, with extra margin in summer. The airport is reached from the A8 '
   'motorway, exit 41.</p>'),
  ('Preparing your pick-up', '<p>For a seamless welcome, send us the expected landing time, the aircraft registration or flight reference '
   'if you have it, the handling agent receiving you, the number of passengers and the amount of luggage. The meeting point is confirmed '
   'according to vehicle access rules. If the aircraft is early or late, let the team know on WhatsApp, or ask your operator to do so: the '
   'pick-up time is adjusted.</p>'),
  ('A booked chauffeur rather than a taxi on the spot', '<p>A business airport does not offer the same ground transport as a large '
   'commercial airport: no shuttle to every address, and no guarantee of finding a taxi at the exact moment the aircraft comes to a stop. '
   'With a booked chauffeur, the car is already there, the driver knows your destination and schedule, and the price is set before '
   'departure. For a crew or passengers heading straight to a meeting, it is the simplest way to leave nothing to chance.</p>'),
  ('Helicopters and jets: we can put you in touch with our partners', '<p>Need a helicopter hop to Monaco or Saint-Tropez, or a private '
   'jet for your next trip? We can put you in touch with certified helicopter and private jet companies we work with. Each partner sends '
   'its own quote and invoices its service directly; we take care of your journeys by car. See <a href="/en/private-jet-helicopter-charter-'
   'french-riviera/">private jet and helicopter</a> and <a href="/en/heliport-transfer-chauffeur-monaco-nice-cannes/">heliport transfers</a>.</p>'),
  ('Connections: yacht, hotel or meeting', '<p>Many passengers head straight to a boat in one of Cannes’ harbours: give us the yacht’s '
   'name, the quay and the time agreed with the crew, and you are dropped at the nearest authorised entrance. Crew changes are covered too: '
   'see <a href="/en/yacht-crew-transfers-french-riviera/">yacht crew transfers</a>. For a day of meetings or a same-day return, hourly '
   'hire, on quotation, keeps the same chauffeur until your return flight. During the Festival, see our '
   '<a href="/en/cannes-film-festival-chauffeur/">Cannes Film Festival chauffeur</a> page.</p>'),
  ('Vehicles for business aviation', '<p>First Class (Mercedes S-Class / EQS or similar, 3 passengers) for executives and owners. Business '
   'Class (Mercedes E-Class / EQE or similar, 3 passengers, 3 bags). Business Van (Mercedes V-Class Extra-Long or similar, 7 passengers, '
   '7 bags) for a delegation, a family or a crew. Electric Class (fully electric EQE or EQS) on request. Several vehicles at the same time? '
   'Tell us when you enquire. Baby seats and boosters on request.</p>'),
 ],
 faq_title='Frequently asked questions',
 faq=[
  ('How long from Cannes-Mandelieu to the Croisette?', 'About 10 to 20 minutes in normal traffic.'),
  ('Can I book a chauffeur for a private jet arrival?', 'Yes. Give us the expected landing time and the handling agent: the meeting point is confirmed with you.'),
  ('What if the aircraft lands early?', 'Let the team know on WhatsApp, or ask your operator to do so: the pick-up time is adjusted.'),
  ('Can we land at Cannes-Mandelieu late in the evening?', 'The airport closes at 8, 9 or 10 pm depending on the season. For a later arrival, the flight usually lands at Nice, where we can also meet you.'),
  ('Do you sell helicopter or jet flights?', 'No. We put you in touch with certified partner companies, who quote and invoice their flights directly; we handle the road transfers.'),
  ('Is the price per person?', 'No, it is per vehicle. Whether two or six of you step off the jet, the transfer price from Cannes-Mandelieu is the same and is fixed before you book.'),
 ],
 related=[('/en/private-chauffeur-cannes/', 'Private chauffeur Cannes'), ('/en/private-jet-helicopter-charter-french-riviera/', 'Private jet and helicopter'),
          ('/en/heliport-transfer-chauffeur-monaco-nice-cannes/', 'Heliport transfers'), ('/en/yacht-crew-transfers-french-riviera/', 'Yacht crew transfers')],
),
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un autista all’aeroporto di Cannes-Mandelieu',
 title='Autista privato aeroporto Cannes-Mandelieu | EPS',
 desc='Autista privato per il vostro jet o elicottero a Cannes-Mandelieu: la Croisette in circa 10-20 minuti, porti, ville e appuntamenti.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Aviazione d’affari · Aeroporto di Cannes-Mandelieu',
 h1='Autista privato all’aeroporto di Cannes-Mandelieu',
 intro=('Atterrate in jet privato o in elicottero a Cannes-Mandelieu? Elite Prestige Services, servizio di autista privato di alta gamma con '
        'base a Cannes, vi aspetta al punto d’incontro confermato e vi accompagna sulla Croisette in circa 10-20 minuti, oppure alla vostra '
        'villa, al porto o al vostro appuntamento, 24 ore su 24 e 7 giorni su 7 su prenotazione. Il prezzo è fisso, per veicolo e non per '
        'persona, e vi viene comunicato prima della prenotazione.'),
 cta='Prenota il mio autista a Cannes-Mandelieu',
 sections=[
  ('Un aeroporto d’affari alle porte di Cannes', '<p>Cannes-Mandelieu è dedicato all’aviazione generale e d’affari: jet privati compatibili '
   'con la sua pista, aerei da turismo, elicotteri e aeroclub. La vicinanza al centro di Cannes ne fa un arrivo molto richiesto durante il '
   'Festival, i saloni del Palais des Festivals o un soggiorno in Riviera. Non tutti gli aerei possono atterrarvi: secondo il vostro jet, '
   'l’arrivo può avvenire all’aeroporto di Nizza, che serviamo ugualmente (vedi <a href="/it/nice-airport-cannes-private-transfer/">'
   'transfer aeroporto di Nizza – Cannes</a>).</p>'),
  ('Gli orari da conoscere', '<p>Secondo l’aeroporto, l’FBO apre alle 6:30 e il controllo del traffico aereo alle 8:00 tutto l’anno. '
   'La chiusura cambia con la stagione: alle 20:00 dal 1° gennaio all’8 marzo e dal 19 ottobre al 31 dicembre, alle 21:00 dal 9 marzo al '
   '3 maggio e dal 24 agosto al 18 ottobre, alle 22:00 dal 4 maggio al 23 agosto. Durante i grandi eventi estivi gli arrivi IFR di jet e '
   'turboelica richiedono inoltre uno slot. Il vostro equipaggio conosce i dettagli; noi prenotiamo l’autista sull’orario confermato.</p>'),
  ('Tempi di percorrenza da Cannes-Mandelieu', '<p>Croisette e Palais des Festivals: circa 10-20 minuti con traffico normale. Porti di '
   'Cannes (Vieux-Port, Port Canto): circa 10-20 minuti anche loro. Mougins, Antibes, Nizza o Monaco: tragitti organizzati su prenotazione, '
   'con un orario concordato in anticipo. Saint-Tropez: circa 1 h 30 da Cannes sull’A8 verso ovest, con un margine in estate. L’aeroporto '
   'si raggiunge dall’autostrada A8, uscita 41.</p>'),
  ('Preparare la presa in carico', '<p>Per un’accoglienza senza attese, indicateci l’orario di atterraggio previsto, la marca di '
   'immatricolazione o il riferimento del volo se lo avete, la società di assistenza che vi riceve, il numero di passeggeri e il volume dei '
   'bagagli. Il punto d’incontro è confermato secondo gli accessi consentiti ai veicoli. Se l’aereo è in anticipo o in ritardo, avvisate il '
   'team su WhatsApp, o fatelo avvisare dal vostro operatore: l’orario viene adeguato.</p>'),
  ('Un autista prenotato invece di un taxi sul posto', '<p>Un aeroporto d’affari non offre gli stessi trasporti di un grande scalo '
   'commerciale: nessuna navetta per ogni indirizzo e nessuna garanzia di trovare un taxi libero nel momento esatto in cui l’aereo si ferma. '
   'Con un autista prenotato l’auto è già lì, l’autista conosce destinazione e programma e il prezzo è stabilito prima della partenza.</p>'),
  ('Elicotteri e jet: possiamo mettervi in contatto con i nostri partner', '<p>Un volo in elicottero verso Monaco o Saint-Tropez, un jet '
   'privato per il prossimo viaggio? Possiamo mettervi in contatto con compagnie di elicotteri e di jet privati certificate con cui '
   'lavoriamo. Ogni partner vi fa il proprio preventivo e fattura direttamente la sua prestazione; noi ci occupiamo dei vostri tragitti in '
   'auto. Vedi <a href="/it/jet-privato-elicottero-costa-azzurra/">jet privato ed elicottero</a> e <a href="/it/autista-privato-eliporto-'
   'monaco/">autista all’eliporto di Monaco</a>.</p>'),
  ('Coincidenze: yacht, hotel o appuntamento', '<p>Molti passeggeri raggiungono direttamente una barca nei porti di Cannes: indicate il nome '
   'dello yacht, la banchina e l’orario concordato con l’equipaggio, la discesa avviene all’ingresso autorizzato più vicino. Per i cambi '
   'd’equipaggio vedi <a href="/it/autista-privato-equipaggi-yacht/">trasferimenti equipaggi di yacht</a>. Per una giornata di appuntamenti, '
   'il servizio a disposizione, su preventivo, vi lascia lo stesso autista fino al volo di ritorno. Durante il Festival, vedi '
   '<a href="/it/cannes-film-festival-chauffeur/">autista per il Festival di Cannes</a>.</p>'),
  ('Veicoli per l’aviazione d’affari', '<p>First Class (Mercedes Classe S / EQS o equivalente, 3 passeggeri) per dirigenti e proprietari. '
   'Business Class (Mercedes Classe E / EQE o equivalente, 3 passeggeri, 3 bagagli). Business Van (Mercedes Classe V Extra-Long o equivalente, '
   '7 passeggeri, 7 bagagli) per una delegazione, una famiglia o un equipaggio. Electric Class (EQE o EQS 100 % elettrica) su richiesta. '
   'Più veicoli alla stessa ora? Indicatelo nella richiesta. Seggiolini per bambini su richiesta.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Quanto tempo da Cannes-Mandelieu alla Croisette?', 'Circa 10-20 minuti con traffico normale.'),
  ('Si può prenotare un autista per l’arrivo di un jet privato?', 'Sì. Indicate l’orario di atterraggio previsto e la società di assistenza: il punto d’incontro vi viene confermato.'),
  ('E se l’aereo arriva in anticipo?', 'Avvisate il team su WhatsApp, o chiedete al vostro operatore di farlo: l’orario viene adeguato.'),
  ('Si può atterrare a Cannes-Mandelieu la sera tardi?', 'L’aeroporto chiude alle 20, 21 o 22 secondo la stagione. Per un arrivo più tardi il volo atterra in genere a Nizza, dove possiamo accogliervi.'),
  ('Vendete voli in elicottero o in jet?', 'No. Vi mettiamo in contatto con compagnie partner certificate, che fanno il preventivo e fatturano direttamente i voli; noi ci occupiamo dei trasferimenti su strada.'),
  ('Il prezzo è a persona?', 'No, è per veicolo: che scendiate dal jet in due o in sei, il prezzo del transfer resta lo stesso ed è fissato prima della prenotazione.'),
 ],
 related=[('/it/autista-privato-cannes/', 'Autista privato a Cannes'), ('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero'),
          ('/it/autista-privato-eliporto-monaco/', 'Autista all’eliporto di Monaco'), ('/it/cannes-film-festival-chauffeur/', 'Festival di Cannes')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un chófer en el aeropuerto de Cannes-Mandelieu',
 title='Chófer privado aeropuerto de Cannes-Mandelieu | EPS',
 desc='Chófer privado para su jet o helicóptero en Cannes-Mandelieu: la Croisette en unos 10 a 20 minutos, puertos, villas y reuniones.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Aviación de negocios · Aeropuerto de Cannes-Mandelieu',
 h1='Chófer privado en el aeropuerto de Cannes-Mandelieu',
 intro=('¿Aterriza en jet privado o en helicóptero en Cannes-Mandelieu? Elite Prestige Services, servicio de chófer privado de alta gama con '
        'sede en Cannes, le espera en el punto de encuentro confirmado y le lleva a la Croisette en unos 10 a 20 minutos, o a su villa, al '
        'puerto o a su cita, las 24 horas y los 7 días de la semana con reserva. El precio es fijo, por vehículo y no por persona, y se le '
        'comunica antes de reservar.'),
 cta='Reservar mi chófer en Cannes-Mandelieu',
 sections=[
  ('Un aeropuerto de negocios a las puertas de Cannes', '<p>Cannes-Mandelieu está dedicado a la aviación general y de negocios: jets privados '
   'compatibles con su pista, avionetas, helicópteros y aeroclubes. Su cercanía al centro de Cannes lo convierte en una llegada muy solicitada '
   'durante el Festival, los salones del Palais des Festivals o una estancia en la Riviera. No todos los aviones pueden aterrizar allí: según '
   'su jet, la llegada puede ser en el aeropuerto de Niza, que también cubrimos (vea <a href="/es/traslado-aeropuerto-niza-cannes/">traslado '
   'aeropuerto de Niza – Cannes</a>).</p>'),
  ('Horarios que conviene conocer', '<p>Según el aeropuerto, el FBO abre a las 6:30 y el control aéreo a las 8:00 todo el año. El cierre '
   'depende de la temporada: a las 20:00 del 1 de enero al 8 de marzo y del 19 de octubre al 31 de diciembre, a las 21:00 del 9 de marzo al '
   '3 de mayo y del 24 de agosto al 18 de octubre, y a las 22:00 del 4 de mayo al 23 de agosto. Durante los grandes eventos del verano, las '
   'llegadas IFR de jets y turbohélices necesitan además un slot. Su tripulación conoce los detalles; nosotros reservamos el chófer a la '
   'hora confirmada.</p>'),
  ('Tiempos de trayecto desde Cannes-Mandelieu', '<p>Croisette y Palais des Festivals: unos 10 a 20 minutos con tráfico normal. Puertos de '
   'Cannes (Vieux-Port, Port Canto): también unos 10 a 20 minutos. Mougins, Antibes, Niza o Mónaco: trayectos organizados con reserva y hora '
   'acordada de antemano. Saint-Tropez: alrededor de 1 h 30 desde Cannes por la A8 hacia el oeste, con margen en verano. Al aeropuerto se '
   'llega por la autopista A8, salida 41.</p>'),
  ('Preparar la recogida', '<p>Para una llegada sin esperas, indíquenos la hora prevista de aterrizaje, la matrícula del avión o la '
   'referencia del vuelo si la tiene, la empresa de asistencia que le recibe, el número de pasajeros y el volumen de equipaje. El punto de '
   'encuentro se confirma según los accesos autorizados a los vehículos. Si el avión se adelanta o se retrasa, avise al equipo por WhatsApp, '
   'o pida a su operador que lo haga: la hora de recogida se ajusta.</p>'),
  ('Un chófer reservado mejor que un taxi en el lugar', '<p>Un aeropuerto de negocios no ofrece el mismo transporte que un gran aeropuerto '
   'comercial: no hay lanzadera a cada dirección ni garantía de encontrar un taxi libre en el momento exacto en que el avión se detiene. Con '
   'un chófer reservado, el coche ya está allí, el chófer conoce su destino y su programa, y el precio se fija antes de salir.</p>'),
  ('Helicópteros y jets: podemos ponerle en contacto con nuestros socios', '<p>¿Un vuelo en helicóptero a Mónaco o Saint-Tropez, un jet '
   'privado para su próximo viaje? Podemos ponerle en contacto con compañías certificadas de helicópteros y de jets privados con las que '
   'trabajamos. Cada socio le hace su propio presupuesto y factura directamente su servicio; nosotros nos ocupamos de sus trayectos en coche. '
   'Vea <a href="/es/jet-privado-helicoptero-costa-azul/">jet privado y helicóptero</a> y <a href="/es/chofer-privado-helipuerto-monaco/">'
   'chófer en el helipuerto de Mónaco</a>.</p>'),
  ('Conexiones: yate, hotel o reunión', '<p>Muchos pasajeros van directamente a un barco en los puertos de Cannes: indíquenos el nombre del '
   'yate, el muelle y la hora acordada con la tripulación; le dejamos en la entrada autorizada más cercana. Para los relevos de tripulación, '
   'vea <a href="/es/chofer-privado-tripulaciones-yate/">traslados de tripulaciones de yates</a>. Para una jornada de reuniones o una ida y '
   'vuelta en el día, la disposición por horas, con presupuesto, le deja el mismo chófer hasta el vuelo de regreso. Durante el Festival, vea '
   'nuestra página en inglés <a href="/en/cannes-film-festival-chauffeur/">Cannes Film Festival chauffeur</a>.</p>'),
  ('Vehículos para la aviación de negocios', '<p>First Class (Mercedes Clase S / EQS o equivalente, 3 pasajeros) para directivos y '
   'propietarios. Business Class (Mercedes Clase E / EQE o equivalente, 3 pasajeros, 3 maletas). Business Van (Mercedes Clase V Extra-Larga '
   'o equivalente, 7 pasajeros, 7 maletas) para una delegación, una familia o una tripulación. Electric Class (EQE o EQS 100 % eléctrico) '
   'bajo petición. ¿Varios vehículos a la misma hora? Indíquelo en la solicitud. Sillas infantiles bajo petición.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Cuánto se tarda de Cannes-Mandelieu a la Croisette?', 'Unos 10 a 20 minutos con tráfico normal.'),
  ('¿Se puede reservar un chófer para la llegada de un jet privado?', 'Sí. Indique la hora prevista de aterrizaje y la empresa de asistencia: le confirmamos el punto de encuentro.'),
  ('¿Y si el avión llega antes de lo previsto?', 'Avise al equipo por WhatsApp, o pida a su operador que lo haga: la hora se ajusta.'),
  ('¿Se puede aterrizar en Cannes-Mandelieu por la noche?', 'El aeropuerto cierra a las 20, 21 o 22 h según la temporada. Para una llegada más tardía, el vuelo suele aterrizar en Niza, donde también podemos recibirle.'),
  ('¿Venden vuelos en helicóptero o en jet?', 'No. Le ponemos en contacto con compañías socias certificadas, que presupuestan y facturan directamente los vuelos; nosotros nos ocupamos de los traslados por carretera.'),
  ('¿El precio es por persona?', 'No, es por vehículo: tanto si bajan del jet dos como seis personas, el precio del traslado es el mismo y se fija antes de reservar.'),
 ],
 related=[('/es/chofer-privado-cannes/', 'Chófer privado en Cannes'), ('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero'),
          ('/es/chofer-privado-helipuerto-monaco/', 'Chófer en el helipuerto de Mónaco'), ('/es/traslado-aeropuerto-niza-cannes/', 'Traslado aeropuerto de Niza – Cannes')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте, мне нужен шофёр в аэропорту Канны-Манделье',
 title='Частный шофёр в аэропорту Канны-Манделье | EPS',
 desc='Частный шофёр к вашему самолёту или вертолёту в Канны-Манделье: до Круазетт за 10–20 минут, порты, виллы, деловые встречи.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Деловая авиация · Аэропорт Канны-Манделье',
 h1='Частный шофёр в аэропорту Канны-Манделье',
 intro=('Прилетаете на частном самолёте или вертолёте в Канны-Манделье? Elite Prestige Services, сервис частных шофёров высокого класса '
        'из Канн, встретит вас в согласованном месте и отвезёт на Круазетт примерно за 10–20 минут, на виллу, в порт или на встречу — '
        'круглосуточно, по предварительному заказу. Цена фиксированная, за автомобиль, а не за человека, и известна до бронирования.'),
 cta='Заказать шофёра в Канны-Манделье',
 sections=[
  ('Деловой аэропорт у самых Канн', '<p>Канны-Манделье — аэропорт авиации общего назначения и деловой авиации: частные самолёты, '
   'подходящие для его полосы, лёгкие самолёты, вертолёты и аэроклубы. Благодаря близости к центру Канн его выбирают во время '
   'Каннского кинофестиваля, выставок во Дворце фестивалей или отдыха на Ривьере. Принять может не каждый самолёт: в зависимости от '
   'типа джета посадка может быть в аэропорту Ниццы, где мы вас тоже встретим (см. <a href="/ru/transfer-aeroport-nicca-kanny/">трансфер '
   'аэропорт Ниццы – Канны</a>).</p>'),
  ('Часы работы аэропорта', '<p>По данным аэропорта, FBO открывается в 6:30, а управление воздушным движением — в 8:00 круглый год. '
   'Закрытие зависит от сезона: в 20:00 с 1 января по 8 марта и с 19 октября по 31 декабря, в 21:00 с 9 марта по 3 мая и с 24 августа по '
   '18 октября, в 22:00 с 4 мая по 23 августа. Во время крупных летних мероприятий прилёты джетов и турбовинтовых самолётов по ППП '
   'требуют слота. Детали знает ваш экипаж; мы бронируем шофёра на подтверждённое время.</p>'),
  ('Время в пути из Канны-Манделье', '<p>Круазетт и Дворец фестивалей: около 10–20 минут при обычном движении. Порты Канн (Старый порт, '
   'Порт-Канто): также около 10–20 минут. Мужен, Антиб, Ницца или Монако: по заказу, со временем, согласованным заранее. Сен-Тропе: '
   'около 1 ч 30 мин из Канн по трассе A8 на запад, летом — с запасом. К аэропорту ведёт автомагистраль A8, съезд 41.</p>'),
  ('Как подготовить встречу', '<p>Чтобы не ждать, сообщите нам ожидаемое время посадки, бортовой номер или номер рейса, если он есть, '
   'компанию наземного обслуживания, количество пассажиров и объём багажа. Место встречи подтверждается с учётом разрешённого доступа для '
   'автомобилей. Если самолёт прилетает раньше или позже, напишите команде в WhatsApp или попросите оператора: время встречи изменят.</p>'),
  ('Заказанный шофёр вместо такси на месте', '<p>В деловом аэропорту нет такого транспорта, как в крупном коммерческом: нет шаттлов по '
   'адресам и нет гарантии найти свободное такси в ту минуту, когда самолёт остановился. С заказанным шофёром машина уже на месте, водитель '
   'знает маршрут и программу, а цена согласована до поездки.</p>'),
  ('Вертолёты и самолёты: свяжем вас с нашими партнёрами', '<p>Нужен перелёт на вертолёте в Монако или Сен-Тропе, частный самолёт для '
   'следующей поездки? Мы можем связать вас с сертифицированными вертолётными компаниями и операторами частных самолётов, с которыми '
   'работаем. Каждый партнёр делает собственное предложение и сам выставляет счёт за свои услуги; мы занимаемся вашими поездками на '
   'автомобиле. См. <a href="/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/">частный самолёт и вертолёт</a> и <a href="/ru/chastnyj-shofer-'
   'vertoport-monako/">шофёр к вертопорту Монако</a>.</p>'),
  ('Пересадки: яхта, отель или встреча', '<p>Многие пассажиры едут сразу на яхту в одном из портов Канн: укажите название яхты, причал и '
   'время, согласованное с экипажем, — высадка у ближайшего разрешённого входа. Смена экипажей: см. <a href="/ru/chastnyj-shofer-ekipazhi-'
   'yakht/">трансферы экипажей яхт</a>. Для дня встреч или поездки туда и обратно в один день почасовая аренда (по запросу) сохранит за вами '
   'того же шофёра до обратного вылета.</p>'),
  ('Автомобили для деловой авиации', '<p>First Class (Mercedes S-Класс / EQS или аналог, 3 пассажира) для руководителей и владельцев. '
   'Business Class (Mercedes E-Класс / EQE или аналог, 3 пассажира, 3 места багажа). Business Van (Mercedes V-Класс Extra-Long или аналог, '
   '7 пассажиров, 7 мест багажа) для делегации, семьи или экипажа. Electric Class (полностью электрические EQE или EQS) по запросу. '
   'Нужно несколько машин одновременно? Укажите это в заявке. Детские кресла по запросу.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Сколько ехать от Канны-Манделье до Круазетт?', 'Около 10–20 минут при обычном движении.'),
  ('Можно ли заказать шофёра к прилёту частного самолёта?', 'Да. Сообщите ожидаемое время посадки и компанию наземного обслуживания — мы подтвердим место встречи.'),
  ('А если самолёт прилетит раньше?', 'Напишите команде в WhatsApp или попросите оператора: время встречи изменят.'),
  ('Можно ли приземлиться в Канны-Манделье поздно вечером?', 'Аэропорт закрывается в 20, 21 или 22 часа в зависимости от сезона. При более позднем прилёте самолёт обычно садится в Ницце, где мы тоже можем вас встретить.'),
  ('Вы продаёте перелёты на вертолёте или самолёте?', 'Нет. Мы связываем вас с сертифицированными компаниями-партнёрами, которые сами рассчитывают и выставляют счёт за перелёт; мы отвечаем за поездки по дороге.'),
  ('Цена указана за человека?', 'Нет, за автомобиль: выходят ли из самолёта двое или шестеро, стоимость трансфера одна и та же и известна до бронирования.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'),
          ('/ru/chastnyj-shofer-vertoport-monako/', 'Шофёр к вертопорту Монако'), ('/ru/transfer-aeroport-nicca-kanny/', 'Трансфер аэропорт Ниццы – Канны')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我需要在戛纳-曼德里厄机场预订专车司机',
 title='戛纳-曼德里厄机场专车司机：公务航空接送 | EPS',
 desc='戛纳-曼德里厄机场专车司机：私人飞机或直升机落地后接您，约10至20分钟到达十字大道，也可前往港口、别墅或会议地点。',
 crumbs=('首页', '首页'),
 eyebrow='公务航空 · 戛纳-曼德里厄机场',
 h1='戛纳-曼德里厄机场专车司机',
 intro=('乘私人飞机或直升机降落戛纳-曼德里厄机场？Elite Prestige Services 是总部位于戛纳的高端专车司机服务，司机在确认的会合点等候，'
        '约10至20分钟送您到十字大道，也可前往您的别墅、港口或会议地点，提前预订即可24小时服务。价格固定，按车而非按人计算，预订前即告知。'),
 cta='预订戛纳-曼德里厄机场司机',
 sections=[
  ('戛纳门口的公务机场', '<p>戛纳-曼德里厄机场专供通用航空和公务航空使用：适合其跑道的私人飞机、小型飞机、直升机和飞行俱乐部。'
   '它离戛纳市中心很近，戛纳电影节、影节宫展会期间或在里维埃拉度假时尤其受欢迎。并非所有飞机都能在此降落：根据机型，'
   '您也可能降落在尼斯蓝色海岸机场，我们同样提供服务（参见 <a href="/zh/nice-airport-cannes-transfer/">尼斯机场至戛纳接送</a>）。</p>'),
  ('需要了解的开放时间', '<p>根据机场官方信息，公务航空候机楼（FBO）全年6:30开放，空中交通管制8:00开始。关闭时间随季节变化：'
   '1月1日至3月8日及10月19日至12月31日为20:00，3月9日至5月3日及8月24日至10月18日为21:00，5月4日至8月23日为22:00。'
   '夏季大型活动期间，喷气机和涡桨飞机的仪表进近还需申请时刻。细节由您的机组掌握；我们按确认的时间安排司机。</p>'),
  ('从戛纳-曼德里厄出发的车程', '<p>十字大道和影节宫：正常路况约10至20分钟。戛纳港口（老港、Port Canto）：同样约10至20分钟。'
   '穆然、昂蒂布、尼斯或摩纳哥：提前预订，时间事先约定。圣特罗佩：从戛纳沿A8高速向西约1小时30分钟，夏季请预留余量。'
   '机场位于A8高速公路41号出口附近。</p>'),
  ('如何准备接机', '<p>为免等候，请告知预计落地时间、飞机注册号或航班编号（如有）、接待您的地面服务公司、乘客人数和行李数量。'
   '会合点根据车辆允许进入的区域确认。飞机提前或延误时，请通过WhatsApp通知我们，或请运营方通知：接机时间会相应调整。</p>'),
  ('提前预订司机，而不是现场找出租车', '<p>公务机场的地面交通不如大型商业机场：没有通往各地址的班车，也无法保证飞机停稳时正好有空出租车。'
   '提前预订司机，车辆已在现场，司机了解您的目的地和行程，价格在出发前就已确定。</p>'),
  ('直升机和私人飞机：我们可为您联系合作伙伴', '<p>需要乘直升机前往摩纳哥或圣特罗佩，或为下一次行程预订私人飞机？'
   '我们可以为您联系与我们合作的持证直升机公司和私人飞机公司。每家合作伙伴单独报价，并直接为其服务开具发票；我们负责您的用车行程。'
   '参见 <a href="/zh/french-riviera-private-jet-helicopter/">私人飞机和直升机</a> 和 <a href="/zh/monaco-heliport-private-driver/">摩纳哥直升机场专车司机</a>。</p>'),
  ('衔接游艇、酒店或会议', '<p>许多乘客落地后直接前往戛纳港口的游艇：请告知游艇名称、码头和与船员约定的时间，司机会在最近的允许入口送您下车。'
   '船员换班请参见 <a href="/zh/yacht-crew-private-driver/">游艇船员接送</a>。如需一整天会议或当天往返，可选择包车服务（按报价），'
   '同一位司机一直陪您到返程航班。</p>'),
  ('公务航空用车', '<p>First Class（奔驰S级 / EQS或同级，3名乘客），适合高管和机主。Business Class（奔驰E级 / EQE或同级，3名乘客，3件行李）。'
   'Business Van（奔驰V级加长版或同级，7名乘客，7件行李），适合代表团、家庭或机组。Electric Class（纯电动EQE或EQS）可按需提供。'
   '需要同时多辆车？请在询价时说明。可按需提供儿童座椅。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('从戛纳-曼德里厄机场到十字大道需要多久？', '正常路况约10至20分钟。'),
  ('可以为私人飞机落地预订司机吗？', '可以。请告知预计落地时间和地面服务公司，我们会与您确认会合点。'),
  ('如果飞机提前到达怎么办？', '请通过WhatsApp通知我们，或请运营方通知：接机时间会相应调整。'),
  ('晚上可以降落戛纳-曼德里厄吗？', '机场根据季节在20点、21点或22点关闭。更晚到达的航班通常降落尼斯，我们也可以在那里接您。'),
  ('你们出售直升机或私人飞机航班吗？', '不出售。我们为您联系持证合作公司，由其直接报价并开具航班发票；我们负责地面用车。'),
  ('价格是按人计算吗？', '不是，按车计算：无论两位还是六位乘客下飞机，接送价格都一样，预订前即确定。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳专车司机'), ('/zh/french-riviera-private-jet-helicopter/', '私人飞机和直升机'),
          ('/zh/monaco-heliport-private-driver/', '摩纳哥直升机场专车司机'), ('/zh/nice-airport-cannes-transfer/', '尼斯机场至戛纳接送')],
),
}
