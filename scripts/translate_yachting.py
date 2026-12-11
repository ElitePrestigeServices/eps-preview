#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions EN / IT / ES / RU / ZH de la page « Yachting : chauffeur privé et transferts vers les ports et marinas »
(nuit du 11/12/2026, priorité 0 g). Mêmes faits que la version FR (/yachting-transferts-ports-cote-dazur/).
Faits vérifiés : Monaco Yacht Show 2027 du 22 au 25 septembre au Port Hercule (yachtbuyer.com) ; Cannes Yachting Festival
en septembre au Vieux-Port ; Voiles de Saint-Tropez fin septembre – début octobre. Temps de trajet repris de la page FR.
Section partenaires : loueurs de yachts, hélicoptère, villas — sans nom ni prix.
Usage : python3 scripts/translate_pages.py scripts/translate_yachting.py"""

GROUP = {
    'fr': '/yachting-transferts-ports-cote-dazur/',
    'en': '/en/yacht-port-transfers-french-riviera/',
    'it': '/it/autista-privato-porti-yacht-costa-azzurra/',
    'es': '/es/chofer-privado-puertos-yates-costa-azul/',
    'ru': '/ru/chastnyj-shofer-porty-yakhty-lazurnyj-bereg/',
    'zh-Hans': '/zh/french-riviera-yacht-ports-private-driver/',
}

T = {
'en': dict(
 tpl='en/private-chauffeur-cannes', hl='en', book='/?lang=en#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hello, I would like a chauffeur to take me to a yacht on the French Riviera',
 title='Yacht and Port Transfers on the French Riviera | EPS',
 desc='Private chauffeur to the yacht: Nice Airport, station or hotel to the ports of Cannes, Antibes, Nice, Villefranche, Monaco and Saint-Tropez.',
 crumbs=('Breadcrumb', 'Home'),
 eyebrow='Yachting · Ports and marinas · French Riviera',
 h1='Yachting: private chauffeur and transfers to the ports and marinas',
 intro=('Joining a yacht, a crew change or a ferry on the French Riviera? Elite Prestige Services, a premium private chauffeur service '
        'based in Cannes, drives you from the airport, the station or your hotel to the port: Cannes, Antibes, Nice, Villefranche-sur-Mer, '
        'Monaco or Saint-Tropez. The price is fixed, per vehicle rather than per passenger, and confirmed before you book. Available 24/7 '
        'on booking.'),
 cta='Book my transfer to the port',
 sections=[
  ('The ports we serve', '<p><strong>Cannes</strong>: the Vieux-Port, at the foot of the Palais des Festivals, and Port Canto, at the other '
   'end of the Croisette; about 35 minutes from Nice Airport and 10 to 20 minutes from Cannes-Mandelieu. <strong>Antibes</strong>: Port '
   'Vauban, the large marina below the old town, about 20 to 30 minutes from Nice Airport. <strong>Nice and Villefranche-sur-Mer</strong>: '
   'the port of Nice, where ferries also leave, and the bay of Villefranche, where many yachts and cruise ships anchor. '
   '<strong>Monaco</strong>: Port Hercule, in the heart of the Principality, about 30 minutes from the airport via the A8 or the Middle '
   'Corniche. <strong>Saint-Tropez</strong>: the port and the gulf, about 1 h 30 to 2 h from Nice Airport depending on traffic, and about '
   '1 h 30 from Cannes.</p>'),
  ('A transfer timed to your boarding', '<p>When booking, give us the name of the boat, the port, the quay or pontoon if you know them, and '
   'the meeting time set by the captain or crew. The chauffeur drops you at the nearest authorised access point and helps with the luggage '
   'up to the pontoon entrance. Access to the quays depends on each port’s rules: if in doubt, ask the crew to meet you at the entrance. For a '
   'ferry from the port of Nice, tell us the terminal and the check-in deadline so that we plan a comfortable margin.</p>'),
  ('Crew changes and luggage', '<p>Crew changes often happen early in the morning or late at night, with plenty of bags. The Business Van '
   '(Mercedes V-Class Extra-Long or similar) carries up to 7 people and 7 bags for a single price per vehicle. For a larger crew, several '
   'vehicles can be coordinated at the same time, subject to availability. Captains and yacht agents can send us the passenger list and '
   'flight times by e-mail or WhatsApp. See our dedicated <a href="/en/yacht-crew-transfers-french-riviera/">yacht crew transfers</a> page.</p>'),
  ('After a scheduled or private flight', '<p>At Nice Côte d’Azur, your chauffeur follows the actual landing time using your flight number '
   'and meets you at Terminal 1 or Terminal 2. Arriving by private jet? The pick-up is arranged according to the business aviation access '
   'rules: see <a href="/en/nice-airport-private-jet-helicopter-chauffeur/">Nice Airport chauffeur for private jets</a>. Arrivals at '
   '<a href="/en/cannes-mandelieu-airport-private-chauffeur/">Cannes-Mandelieu</a>, close to the Cannes harbours, are covered too.</p>'),
  ('Boat shows and regattas', '<p>In September, the Cannes Yachting Festival at the Vieux-Port and the Monaco Yacht Show at Port Hercule '
   'bring together exhibitors, brokers and buyers; the 2027 Monaco Yacht Show is announced for 22 to 25 September. In late September and '
   'early October, Les Voiles de Saint-Tropez gather classic and modern sailing yachts. The areas around the ports are very busy at these '
   'times: book as soon as your dates are known. See our <a href="/en/monaco-yacht-show-private-chauffeur/">Monaco Yacht Show chauffeur</a> '
   'page.</p>'),
  ('Yacht charter, helicopter: we can also put you in touch with our partners', '<p>Still looking for the boat, or a fast link to the port? '
   'We can also put you in touch with our partners: yacht charter companies for a day at sea or a cruise, helicopter companies to reach '
   'Monaco or Saint-Tropez, and villa rental agencies for your stay ashore. Each partner sends its own quote and invoices its service '
   'directly; we take care of the journeys by car between the airport, the hotel, the villa and the port. See '
   '<a href="/en/villa-rental-private-chauffeur-french-riviera/">chauffeur for your villa rental</a>.</p>'),
  ('Available vehicles', '<p><strong>Business Class</strong> (Mercedes E-Class / EQE or similar, 3 passengers, 3 bags) for guests '
   'travelling light. <strong>Business Van</strong> (7 passengers, 7 bags) for families, groups and crews. <strong>First Class</strong> '
   '(Mercedes S-Class / EQS or similar, 3 passengers) for owners and their guests. <strong>Electric Class</strong> (fully electric EQE or '
   'EQS) on request.</p>'),
 ],
 faq_title='Frequently asked questions',
 faq=[
  ('Can the chauffeur drive onto the quay?', 'It depends on each port’s rules. Otherwise, you are dropped at the nearest authorised entrance, with help for the luggage.'),
  ('What if the boat is late?', 'Let the team know on WhatsApp as soon as you know the new time: the pick-up is adjusted.'),
  ('Can you carry a whole crew?', 'Yes, with the Business Van for up to 7 people, or several vehicles subject to availability.'),
  ('Is the price per person?', 'No, it is per vehicle. It is fixed and confirmed before you book.'),
  ('Can we keep the chauffeur for a day ashore?', 'Yes, with hourly hire on quotation, for example during a call at Villefranche-sur-Mer or Monaco.'),
  ('Can you help us find a yacht to charter?', 'We do not charter boats ourselves, but we can put you in touch with partner yacht charter companies, who quote and invoice directly.'),
 ],
 related=[('/en/yacht-crew-transfers-french-riviera/', 'Yacht crew transfers'), ('/en/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show chauffeur'),
          ('/en/private-chauffeur-cannes/', 'Private chauffeur Cannes'), ('/en/private-chauffeur-monaco/', 'Private chauffeur Monaco'),
          ('/en/nice-airport-antibes-private-transfer/', 'Nice Airport – Antibes transfer'), ('/en/private-chauffeur-saint-tropez/', 'Private chauffeur Saint-Tropez')],
),
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un autista per raggiungere uno yacht in Costa Azzurra',
 title='Transfer verso porti e yacht in Costa Azzurra | EPS',
 desc='Autista privato fino allo yacht: dall’aeroporto di Nizza, dalla stazione o dall’hotel ai porti di Cannes, Antibes, Nizza, Villefranche, Monaco.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Yachting · Porti e marina · Costa Azzurra',
 h1='Yachting: autista privato e transfer verso porti e marina',
 intro=('Raggiungete uno yacht, un cambio d’equipaggio o un traghetto in Costa Azzurra? Elite Prestige Services, servizio di autista '
        'privato di alta gamma con sede a Cannes, vi accompagna dall’aeroporto, dalla stazione o dall’hotel fino al porto: Cannes, Antibes, '
        'Nizza, Villefranche-sur-Mer, Monaco o Saint-Tropez. Il prezzo è fisso, per veicolo e non a persona, e confermato prima della '
        'prenotazione. Disponibili 24 ore su 24, 7 giorni su 7, su prenotazione.'),
 cta='Prenoto il transfer verso il porto',
 sections=[
  ('I porti che serviamo', '<p><strong>Cannes</strong>: il Vieux-Port, ai piedi del Palais des Festivals, e Port Canto, all’altra estremità '
   'della Croisette; circa 35 minuti dall’aeroporto di Nizza e 10-20 minuti da Cannes-Mandelieu. <strong>Antibes</strong>: Port Vauban, il '
   'grande porto turistico sotto la città vecchia, a circa 20-30 minuti dall’aeroporto di Nizza. <strong>Nizza e Villefranche-sur-Mer</strong>: '
   'il porto di Nizza, da cui partono anche i traghetti, e la rada di Villefranche, dove si ancorano molti yacht e navi da crociera. '
   '<strong>Monaco</strong>: Port Hercule, nel cuore del Principato, a circa 30 minuti dall’aeroporto dall’A8 o dalla Moyenne Corniche. '
   '<strong>Saint-Tropez</strong>: il porto e il golfo, a circa 1 h 30 - 2 h dall’aeroporto di Nizza secondo il traffico, e a circa 1 h 30 '
   'da Cannes.</p>'),
  ('Un transfer calibrato sull’imbarco', '<p>Al momento della prenotazione indicate il nome della barca, il porto, la banchina o il pontile '
   'se li conoscete, e l’orario fissato dal comandante o dall’equipaggio. L’autista vi lascia al punto di accesso autorizzato più vicino e vi '
   'aiuta con i bagagli fino all’ingresso del pontile. L’accesso alle banchine dipende dal regolamento di ogni porto: nel dubbio, chiedete '
   'all’equipaggio di aspettarvi all’ingresso. Per un traghetto dal porto di Nizza, indicate il terminal e l’orario limite di imbarco per '
   'prevedere un buon margine.</p>'),
  ('Cambi d’equipaggio e bagagli', '<p>I cambi d’equipaggio avvengono spesso all’alba o a tarda sera, con molte sacche. Il Business Van '
   '(Mercedes Classe V Extra-Long o equivalente) trasporta fino a 7 persone e 7 bagagli a un unico prezzo per veicolo. Per un equipaggio più '
   'numeroso si possono coordinare più veicoli alla stessa ora, secondo disponibilità. Comandanti e agenti possono inviarci la lista dei '
   'passeggeri e gli orari dei voli via e-mail o WhatsApp. Vedere la pagina <a href="/it/autista-privato-equipaggi-yacht/">transfer '
   'equipaggi di yacht</a>.</p>'),
  ('Dopo un volo di linea o privato', '<p>All’aeroporto di Nizza l’autista segue l’orario reale di atterraggio grazie al numero del volo e '
   'vi accoglie al Terminal 1 o al Terminal 2. Arrivate in jet privato? La presa in carico segue le regole di accesso dell’aviazione '
   'd’affari: vedere <a href="/it/autista-privato-aeroporto-nizza/">autista all’aeroporto di Nizza</a>. Anche gli arrivi a '
   '<a href="/it/autista-privato-aeroporto-cannes-mandelieu/">Cannes-Mandelieu</a>, vicino ai porti di Cannes, sono serviti.</p>'),
  ('Saloni nautici e regate', '<p>A settembre il Cannes Yachting Festival al Vieux-Port e il Monaco Yacht Show a Port Hercule riuniscono '
   'espositori, broker e acquirenti; il Monaco Yacht Show 2027 è annunciato dal 22 al 25 settembre. Tra fine settembre e inizio ottobre, '
   'Les Voiles de Saint-Tropez riuniscono velieri classici e moderni. In questi periodi le zone portuali sono molto affollate: prenotate non '
   'appena conoscete le date. Vedere <a href="/it/monaco-yacht-show-private-chauffeur/">autista per il Monaco Yacht Show</a>.</p>'),
  ('Noleggio yacht, elicottero: possiamo anche mettervi in contatto con i nostri partner', '<p>Cercate ancora la barca, o un collegamento '
   'rapido verso il porto? Possiamo anche mettervi in contatto con i nostri partner: società di noleggio yacht per una giornata in mare o una '
   'crociera, compagnie di elicotteri per raggiungere Monaco o Saint-Tropez, agenzie di affitto ville per il soggiorno a terra. Ogni partner '
   'invia il proprio preventivo e fattura direttamente il suo servizio; noi ci occupiamo dei tragitti in auto tra aeroporto, hotel, villa e '
   'porto. Vedere <a href="/it/autista-privato-villa-costa-azzurra/">autista per la vostra villa</a>.</p>'),
  ('Veicoli disponibili', '<p><strong>Business Class</strong> (Mercedes Classe E / EQE o equivalente, 3 passeggeri, 3 bagagli) per chi '
   'viaggia leggero. <strong>Business Van</strong> (7 passeggeri, 7 bagagli) per famiglie, gruppi ed equipaggi. <strong>First Class</strong> '
   '(Mercedes Classe S / EQS o equivalente, 3 passeggeri) per armatori e ospiti. <strong>Electric Class</strong> (EQE o EQS 100 % '
   'elettrica) su richiesta.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('L’autista può entrare sulla banchina?', 'Dipende dal regolamento di ogni porto. Altrimenti vi lascia all’ingresso autorizzato più vicino, con aiuto per i bagagli.'),
  ('E se la barca arriva in ritardo?', 'Avvisate il team su WhatsApp appena conoscete il nuovo orario: la presa in carico viene adeguata.'),
  ('Potete trasportare un intero equipaggio?', 'Sì, con il Business Van fino a 7 persone, o con più veicoli secondo disponibilità.'),
  ('Il prezzo è a persona?', 'No, è per veicolo. È fisso e confermato prima della prenotazione.'),
  ('Possiamo tenere l’autista per una giornata a terra?', 'Sì, con la disposizione oraria su preventivo, per esempio durante uno scalo a Villefranche-sur-Mer o a Monaco.'),
  ('Potete aiutarci a trovare uno yacht a noleggio?', 'Non noleggiamo barche, ma possiamo mettervi in contatto con società di noleggio partner, che fanno preventivo e fattura direttamente.'),
 ],
 related=[('/it/autista-privato-equipaggi-yacht/', 'Transfer equipaggi di yacht'), ('/it/monaco-yacht-show-private-chauffeur/', 'Autista per il Monaco Yacht Show'),
          ('/it/autista-privato-cannes/', 'Autista privato a Cannes'), ('/it/autista-privato-monaco/', 'Autista privato a Monaco'),
          ('/it/nice-airport-antibes-private-transfer/', 'Transfer aeroporto di Nizza – Antibes'), ('/it/autista-privato-aeroporto-nizza/', 'Autista all’aeroporto di Nizza')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un chófer para llegar a un yate en la Costa Azul',
 title='Traslados a puertos y yates en la Costa Azul | EPS',
 desc='Chófer privado hasta su yate: del aeropuerto de Niza, la estación o el hotel a los puertos de Cannes, Antibes, Niza, Villefranche y Mónaco.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Yachting · Puertos y marinas · Costa Azul',
 h1='Yachting: chófer privado y traslados a los puertos y marinas',
 intro=('¿Va a embarcar en un yate, a un relevo de tripulación o a un ferry en la Costa Azul? Elite Prestige Services, servicio de chófer '
        'privado de alta gama con base en Cannes, le lleva del aeropuerto, la estación o su hotel hasta el puerto: Cannes, Antibes, Niza, '
        'Villefranche-sur-Mer, Mónaco o Saint-Tropez. El precio es fijo, por vehículo y no por persona, y se confirma antes de reservar. '
        'Disponible 24 h, 7 días, con reserva.'),
 cta='Reservar mi traslado al puerto',
 sections=[
  ('Los puertos que cubrimos', '<p><strong>Cannes</strong>: el Puerto Viejo, al pie del Palais des Festivals, y Port Canto, al otro extremo '
   'de la Croisette; unos 35 minutos desde el aeropuerto de Niza y de 10 a 20 minutos desde Cannes-Mandelieu. <strong>Antibes</strong>: Port '
   'Vauban, el gran puerto deportivo bajo el casco antiguo, a unos 20-30 minutos del aeropuerto de Niza. <strong>Niza y '
   'Villefranche-sur-Mer</strong>: el puerto de Niza, de donde también salen los ferris, y la rada de Villefranche, donde fondean muchos '
   'yates y cruceros. <strong>Mónaco</strong>: el Port Hercule, en el corazón del Principado, a unos 30 minutos del aeropuerto por la A8 o la '
   'Moyenne Corniche. <strong>Saint-Tropez</strong>: el puerto y el golfo, de 1 h 30 a 2 h del aeropuerto de Niza según el tráfico, y unos '
   '1 h 30 desde Cannes.</p>'),
  ('Un traslado ajustado a la hora de embarque', '<p>Al reservar, indique el nombre del barco, el puerto, el muelle o pantalán si los conoce, '
   'y la hora fijada por el capitán o la tripulación. El chófer le deja en el punto de acceso autorizado más cercano y le ayuda con el '
   'equipaje hasta la entrada del pantalán. El acceso a los muelles depende del reglamento de cada puerto: en caso de duda, pida a la '
   'tripulación que le espere en la entrada. Para un ferry desde el puerto de Niza, indíquenos la terminal y la hora límite de facturación '
   'para prever un margen cómodo.</p>'),
  ('Relevos de tripulación y equipaje', '<p>Los relevos suelen hacerse de madrugada o tarde por la noche, con muchas bolsas. La Business Van '
   '(Mercedes Clase V Extra-Larga o similar) lleva hasta 7 personas y 7 maletas por un único precio por vehículo. Para una tripulación más '
   'numerosa se pueden coordinar varios vehículos a la misma hora, según disponibilidad. Capitanes y agentes pueden enviarnos la lista de '
   'pasajeros y los horarios de vuelo por e-mail o WhatsApp. Vea <a href="/es/chofer-privado-tripulaciones-yate/">traslados de '
   'tripulaciones de yates</a>.</p>'),
  ('Después de un vuelo regular o privado', '<p>En el aeropuerto de Niza, su chófer sigue la hora real de aterrizaje gracias al número de '
   'vuelo y le recibe en la Terminal 1 o 2. ¿Llega en jet privado? La recogida se organiza según las normas de acceso de la aviación de '
   'negocios: vea <a href="/es/chofer-privado-aeropuerto-niza/">chófer en el aeropuerto de Niza</a>. También cubrimos las llegadas a '
   '<a href="/es/chofer-privado-aeropuerto-cannes-mandelieu/">Cannes-Mandelieu</a>, cerca de los puertos de Cannes.</p>'),
  ('Salones náuticos y regatas', '<p>En septiembre, el Cannes Yachting Festival en el Puerto Viejo y el Monaco Yacht Show en el Port '
   'Hercule reúnen a expositores, brókers y compradores; el Monaco Yacht Show 2027 está anunciado del 22 al 25 de septiembre. A finales de '
   'septiembre y principios de octubre, Les Voiles de Saint-Tropez reúnen veleros clásicos y modernos. En esas fechas los alrededores de los '
   'puertos están muy concurridos: reserve en cuanto conozca sus fechas. Vea <a href="/en/monaco-yacht-show-private-chauffeur/">chófer '
   'para el Monaco Yacht Show</a> (en inglés).</p>'),
  ('Alquiler de yates, helicóptero: también podemos ponerle en contacto con nuestros socios', '<p>¿Aún busca el barco, o una conexión '
   'rápida con el puerto? También podemos ponerle en contacto con nuestros socios: empresas de alquiler de yates para un día en el mar o un '
   'crucero, compañías de helicóptero para llegar a Mónaco o Saint-Tropez, agencias de alquiler de villas para la estancia en tierra. Cada '
   'socio envía su propio presupuesto y factura directamente su servicio; nosotros nos ocupamos de los trayectos en coche entre el '
   'aeropuerto, el hotel, la villa y el puerto. Vea <a href="/es/chofer-privado-villa-costa-azul/">chófer para su villa</a>.</p>'),
  ('Vehículos disponibles', '<p><strong>Business Class</strong> (Mercedes Clase E / EQE o similar, 3 pasajeros, 3 maletas) para quienes '
   'viajan ligeros. <strong>Business Van</strong> (7 pasajeros, 7 maletas) para familias, grupos y tripulaciones. <strong>First Class</strong> '
   '(Mercedes Clase S / EQS o similar, 3 pasajeros) para armadores y sus invitados. <strong>Electric Class</strong> (EQE o EQS 100 % '
   'eléctrico) bajo petición.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Puede el chófer entrar en el muelle?', 'Depende del reglamento de cada puerto. Si no, le deja en la entrada autorizada más cercana y le ayuda con el equipaje.'),
  ('¿Y si el barco llega tarde?', 'Avise al equipo por WhatsApp en cuanto sepa la nueva hora: la recogida se ajusta.'),
  ('¿Pueden llevar a toda una tripulación?', 'Sí, con la Business Van hasta 7 personas, o con varios vehículos según disponibilidad.'),
  ('¿El precio es por persona?', 'No, es por vehículo. Es fijo y se confirma antes de reservar.'),
  ('¿Podemos quedarnos con el chófer para un día en tierra?', 'Sí, con el servicio por horas bajo presupuesto, por ejemplo durante una escala en Villefranche-sur-Mer o Mónaco.'),
  ('¿Pueden ayudarnos a encontrar un yate de alquiler?', 'No alquilamos barcos, pero podemos ponerle en contacto con empresas de alquiler asociadas, que presupuestan y facturan directamente.'),
 ],
 related=[('/es/chofer-privado-tripulaciones-yate/', 'Traslados de tripulaciones de yates'), ('/es/chofer-privado-cannes/', 'Chófer privado en Cannes'),
          ('/es/chofer-privado-monaco/', 'Chófer privado en Mónaco'), ('/es/chofer-privado-saint-tropez/', 'Chófer privado en Saint-Tropez'),
          ('/es/chofer-privado-aeropuerto-niza/', 'Chófer en el aeropuerto de Niza'), ('/en/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show (EN)')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте, мне нужен шофёр, чтобы доехать до яхты на Лазурном Берегу',
 title='Трансферы в порты и на яхты, Лазурный Берег | EPS',
 desc='Частный шофёр до яхты: из аэропорта Ниццы, с вокзала или из отеля в порты Канн, Антиба, Ниццы, Вильфранша, Монако и Сен-Тропе.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Яхтинг · Порты и марины · Лазурный Берег',
 h1='Яхтинг: частный шофёр и трансферы в порты и марины',
 intro=('Направляетесь на яхту, на смену экипажа или на паром на Лазурном Берегу? Elite Prestige Services — сервис частных шофёров '
        'высокого класса из Канн — довезёт вас из аэропорта, с вокзала или из отеля до порта: Канны, Антиб, Ницца, Вильфранш-сюр-Мер, Монако '
        'или Сен-Тропе. Цена фиксированная, за автомобиль, а не за пассажира, и подтверждается до бронирования. Круглосуточно, по записи.'),
 cta='Заказать трансфер в порт',
 sections=[
  ('Порты, в которые мы возим', '<p><strong>Канны</strong>: Старый порт у Дворца фестивалей и Порт-Канто на другом конце Круазетт; около '
   '35 минут из аэропорта Ниццы и 10–20 минут из аэропорта Канн-Манделье. <strong>Антиб</strong>: Порт-Вобан, большая марина у старого '
   'города, примерно в 20–30 минутах от аэропорта Ниццы. <strong>Ницца и Вильфранш-сюр-Мер</strong>: порт Ниццы, откуда также отходят '
   'паромы, и рейд Вильфранша, где стоят на якоре многие яхты и круизные лайнеры. <strong>Монако</strong>: порт Эркюль в самом сердце '
   'Княжества, около 30 минут из аэропорта по A8 или Средней Корниш. <strong>Сен-Тропе</strong>: порт и залив, от 1 ч 30 мин до 2 ч из '
   'аэропорта Ниццы в зависимости от движения и около 1 ч 30 мин из Канн.</p>'),
  ('Трансфер точно ко времени посадки', '<p>При бронировании укажите название судна, порт, причал или понтон, если знаете, и время встречи, '
   'назначенное капитаном или экипажем. Шофёр высадит вас у ближайшего разрешённого входа и поможет донести багаж до понтона. Доступ на '
   'причалы зависит от правил каждого порта: если сомневаетесь, попросите экипаж встретить вас у входа. Для парома из порта Ниццы сообщите '
   'терминал и время окончания регистрации, чтобы заложить достаточный запас времени.</p>'),
  ('Смена экипажа и багаж', '<p>Смена экипажа часто проходит рано утром или поздно вечером, с большим количеством сумок. Business Van '
   '(Mercedes V-класса Extra-Long или аналог) перевозит до 7 человек и 7 мест багажа по единой цене за автомобиль. Для большего экипажа '
   'можно одновременно организовать несколько машин, в зависимости от наличия. Капитаны и агенты могут прислать нам список пассажиров и '
   'время рейсов по e-mail или в WhatsApp. См. <a href="/ru/chastnyj-shofer-ekipazhi-yakht/">трансферы экипажей яхт</a>.</p>'),
  ('После регулярного или частного рейса', '<p>В аэропорту Ниццы шофёр следит за фактическим временем посадки по номеру рейса и встречает '
   'вас в терминале 1 или 2. Прилетаете на частном самолёте? Встреча организуется по правилам доступа деловой авиации: см. '
   '<a href="/ru/chastnyj-shofer-aeroport-nicca/">шофёр в аэропорту Ниццы</a>. Прилёты в '
   '<a href="/ru/chastnyj-shofer-aeroport-kanny-mandelo/">Канн-Манделье</a>, рядом с портами Канн, мы также обслуживаем.</p>'),
  ('Яхтенные выставки и регаты', '<p>В сентябре Cannes Yachting Festival в Старом порту и Monaco Yacht Show в порту Эркюль собирают '
   'экспонентов, брокеров и покупателей; Monaco Yacht Show 2027 объявлен на 22–25 сентября. В конце сентября — начале октября регата '
   'Les Voiles de Saint-Tropez собирает классические и современные парусные яхты. В эти дни у портов очень оживлённо: бронируйте, как только '
   'узнаете даты. См. <a href="/en/monaco-yacht-show-private-chauffeur/">шофёр на Monaco Yacht Show</a> (на английском).</p>'),
  ('Аренда яхты, вертолёт: мы также можем связать вас с нашими партнёрами', '<p>Ещё ищете яхту или быстрый способ добраться до порта? Мы '
   'также можем связать вас с нашими партнёрами: компаниями по аренде яхт на день или для круиза, вертолётными компаниями для перелёта в '
   'Монако или Сен-Тропе, агентствами по аренде вилл для пребывания на берегу. Каждый партнёр сам готовит предложение и напрямую выставляет '
   'счёт за свои услуги; мы берём на себя поездки на автомобиле между аэропортом, отелем, виллой и портом. См. '
   '<a href="/ru/chastnyj-shofer-villa-lazurnyj-bereg/">шофёр для арендованной виллы</a>.</p>'),
  ('Автомобили', '<p><strong>Business Class</strong> (Mercedes E-класса / EQE или аналог, 3 пассажира, 3 места багажа) — для тех, кто '
   'путешествует налегке. <strong>Business Van</strong> (7 пассажиров, 7 мест багажа) — для семей, групп и экипажей. <strong>First '
   'Class</strong> (Mercedes S-класса / EQS или аналог, 3 пассажира) — для владельцев и их гостей. <strong>Electric Class</strong> '
   '(полностью электрические EQE или EQS) — по запросу.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Может ли шофёр заехать на причал?', 'Это зависит от правил каждого порта. Иначе он высадит вас у ближайшего разрешённого входа и поможет с багажом.'),
  ('Что, если судно задерживается?', 'Напишите команде в WhatsApp, как только узнаете новое время: подача будет перенесена.'),
  ('Можете ли вы перевезти весь экипаж?', 'Да, на Business Van до 7 человек или на нескольких машинах в зависимости от наличия.'),
  ('Цена указана за человека?', 'Нет, за автомобиль. Она фиксированная и подтверждается до бронирования.'),
  ('Можно ли оставить шофёра на целый день на берегу?', 'Да, в режиме почасовой аренды по запросу — например, во время стоянки в Вильфранш-сюр-Мер или Монако.'),
  ('Поможете найти яхту в аренду?', 'Мы сами яхты не сдаём, но можем связать вас с партнёрскими компаниями по аренде, которые напрямую готовят предложение и выставляют счёт.'),
 ],
 related=[('/ru/chastnyj-shofer-ekipazhi-yakht/', 'Трансферы экипажей яхт'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'),
          ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'), ('/ru/transfer-aeroport-nicca-kanny/', 'Трансфер из аэропорта Ниццы в Канны'),
          ('/ru/chastnyj-shofer-aeroport-nicca/', 'Шофёр в аэропорту Ниццы'), ('/ru/chastnyj-shofer-villa-lazurnyj-bereg/', 'Шофёр для арендованной виллы')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想预订专车前往蔚蓝海岸的游艇',
 title='蔚蓝海岸港口和游艇接送 | 专车司机 | EPS',
 desc='专车司机送您登船：从尼斯机场、火车站或酒店前往戛纳、昂蒂布、尼斯、滨海自由城、摩纳哥和圣特罗佩的港口。',
 crumbs=('首页', '首页'),
 eyebrow='游艇 · 港口与码头 · 蔚蓝海岸',
 h1='游艇出行：专车司机与港口、码头接送',
 intro=('要在蔚蓝海岸登上游艇、参加船员换班或搭乘渡轮？Elite Prestige Services 是一家总部位于戛纳的高端专车司机服务，'
        '从机场、火车站或酒店送您到港口：戛纳、昂蒂布、尼斯、滨海自由城、摩纳哥或圣特罗佩。价格固定，按车计算而非按人计算，'
        '预订前即确认。全天24小时、每周7天，需预订。'),
 cta='预订港口接送',
 sections=[
  ('我们服务的港口', '<p><strong>戛纳</strong>：影节宫脚下的老港，以及十字大道另一端的Port Canto；从尼斯机场约35分钟，'
   '从戛纳-曼德琉机场约10至20分钟。<strong>昂蒂布</strong>：老城下方的大型游艇港沃邦港，距尼斯机场约20至30分钟。'
   '<strong>尼斯和滨海自由城</strong>：尼斯港（渡轮也从这里出发），以及众多游艇和邮轮停泊的滨海自由城海湾。'
   '<strong>摩纳哥</strong>：公国中心的赫丘利港，从机场经A8高速或中段滨海公路约30分钟。<strong>圣特罗佩</strong>：港口和海湾，'
   '从尼斯机场视路况约1小时30分钟至2小时，从戛纳约1小时30分钟。</p>'),
  ('按登船时间安排接送', '<p>预订时请告知船名、港口、码头或浮桥（如已知），以及船长或船员约定的时间。司机会在最近的允许入口送您下车，'
   '并帮您把行李送到浮桥入口。能否进入码头取决于各港口的规定：如有疑问，请船员在入口处接您。如从尼斯港搭乘渡轮，'
   '请告知码头和截止登船时间，以便预留充足时间。</p>'),
  ('船员换班与行李', '<p>船员换班常在清晨或深夜进行，行李较多。Business Van（奔驰V级加长版或同级）最多可载7人和7件行李，'
   '按车统一计价。船员更多时，可视车辆情况同时安排多辆车。船长和游艇代理可通过电子邮件或WhatsApp发送乘客名单和航班时间。'
   '参见 <a href="/zh/yacht-crew-private-driver/">游艇船员接送</a>。</p>'),
  ('定期航班或私人飞机落地后', '<p>在尼斯机场，司机根据航班号跟踪实际落地时间，在1号或2号航站楼接您。乘私人飞机抵达？'
   '接机按公务航空的进入规定安排：参见 <a href="/zh/nice-airport-private-driver/">尼斯机场专车司机</a>。'
   '靠近戛纳港口的 <a href="/zh/cannes-mandelieu-airport-private-driver/">戛纳-曼德琉机场</a> 的到达航班我们同样服务。</p>'),
  ('游艇展和帆船赛', '<p>每年九月，老港的戛纳游艇节和赫丘利港的摩纳哥游艇展汇聚参展商、经纪人和买家；2027年摩纳哥游艇展'
   '定于9月22日至25日举行。九月底至十月初，圣特罗佩帆船赛（Les Voiles de Saint-Tropez）汇集经典和现代帆船。'
   '这些期间港口周边非常繁忙：确定日期后请尽早预订。参见 <a href="/en/monaco-yacht-show-private-chauffeur/">摩纳哥游艇展专车</a>（英文）。</p>'),
  ('游艇租赁、直升机：我们也可以为您联系合作伙伴', '<p>还在找游艇，或需要快速前往港口？我们也可以为您联系合作伙伴：'
   '游艇租赁公司（一日出海或巡航）、直升机公司（前往摩纳哥或圣特罗佩）、别墅租赁中介（岸上住宿）。每家合作伙伴单独报价，'
   '并直接为其服务开具发票；我们负责机场、酒店、别墅和港口之间的用车行程。参见 '
   '<a href="/zh/french-riviera-villa-private-driver/">别墅度假专车司机</a>。</p>'),
  ('可选车型', '<p><strong>Business Class</strong>（奔驰E级 / EQE或同级，3名乘客，3件行李），适合轻装出行的客人。'
   '<strong>Business Van</strong>（7名乘客，7件行李），适合家庭、团体和船员。<strong>First Class</strong>（奔驰S级 / EQS或同级，'
   '3名乘客），适合船东及其宾客。<strong>Electric Class</strong>（纯电动EQE或EQS）可按需提供。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('司机可以开到码头上吗？', '这取决于各港口的规定。否则司机会在最近的允许入口送您下车，并协助搬运行李。'),
  ('如果船晚到怎么办？', '一旦知道新的时间，请通过WhatsApp通知我们：接送时间会相应调整。'),
  ('可以接送整个船员团队吗？', '可以，Business Van最多7人，或视情况安排多辆车。'),
  ('价格是按人计算吗？', '不是，按车计算。价格固定，预订前即确认。'),
  ('可以在岸上包车一整天吗？', '可以，选择按报价的包车服务，例如在滨海自由城或摩纳哥停靠期间。'),
  ('能帮我们找到可租的游艇吗？', '我们不出租船只，但可以为您联系合作的游艇租赁公司，由其直接报价并开具发票。'),
 ],
 related=[('/zh/yacht-crew-private-driver/', '游艇船员接送'), ('/zh/cannes-private-driver/', '戛纳专车司机'),
          ('/zh/monaco-private-driver/', '摩纳哥及蒙特卡洛专车司机'), ('/zh/nice-airport-cannes-transfer/', '尼斯机场至戛纳专车接送'),
          ('/zh/nice-airport-private-driver/', '尼斯机场专车司机'), ('/zh/french-riviera-villa-private-driver/', '别墅度假专车司机')],
),
}
