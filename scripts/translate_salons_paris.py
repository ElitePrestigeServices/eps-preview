#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé salons, congrès et Fashion Week à Paris » (nuit du 15/12/2026,
priorité 1 Paris). Mêmes faits que la version FR (sources dans scripts/pages_2026_12_15.py : parisjetaime.com, agenda EPS).
Aucun prix. Chauffeurs partenaires mentionnés.
Usage : python3 scripts/translate_pages.py scripts/translate_salons_paris.py"""
import os, runpy

_gdl = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_gare_de_lyon.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    d = {k: _gdl[hl][k] for k in COMMON}
    d['_who_veh'] = _gdl[hl]['sections'][-2:]
    return d


GROUP = {
    'fr': '/chauffeur-salons-congres-paris/',
    'en': '/en/paris-trade-show-chauffeur/',
    'it': '/it/autista-privato-fiere-congressi-parigi/',
    'es': '/es/chofer-privado-ferias-congresos-paris/',
    'ru': '/ru/chastnyj-shofer-vystavki-kongressy-parizh/',
    'zh-Hans': '/zh/paris-trade-show-private-driver/',
}

T = {}

# ---------------------------------------------------------------- IT
d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un autista: fiera o congresso a Parigi',
 title='Autista privato per fiere, congressi e Fashion Week, Parigi | EPS',
 desc='Autista privato per le fiere di Parigi: Villepinte, Porte de Versailles, Palais des Congrès, Fashion Week. Discesa al padiglione giusto, attesa.',
 eyebrow='Autista privato · Fiere e congressi a Parigi',
 h1='Autista privato per fiere, congressi e Fashion Week a Parigi',
 intro=('Una fiera a Parigi significa quasi sempre una giornata piena: atterraggio a Charles de Gaulle, allestimento dello stand, '
        'appuntamenti con i clienti, cena la sera, e quartieri fieristici lontani l’uno dall’altro. Con un autista privato scendete davanti '
        'al padiglione giusto, campionari e valigie restano in auto e all’uscita l’autista vi aspetta, invece di lasciarvi in coda ai taxi. '
        'Organizziamo i vostri spostamenti verso Paris Nord Villepinte, Paris Expo Porte de Versailles, il Palais des Congrès e le sfilate '
        'della Fashion Week.'),
 cta='Prenota il mio autista per la fiera',
 sections=[
  ('Paris Nord Villepinte, accanto a Charles de Gaulle', '<p>Il quartiere fieristico di Villepinte si trova a nord-est di Parigi, a circa '
   '10 minuti d’auto dall’aeroporto Charles de Gaulle tramite l’A104 (uscita 2 «Parc des Expositions») e a una trentina di minuti dal '
   'centro di Parigi senza traffico. Qui si tiene ogni gennaio Maison&amp;Objet. I padiglioni sono grandi e serviti da parcheggi diversi: '
   'il P1 per i padiglioni 1 e 2, il P3 e il P4 sono i più vicini ai padiglioni da 5 a 8. Indicateci il numero del vostro padiglione: '
   'l’autista vi lascia il più vicino possibile, senza farvi attraversare tutta la fiera con i bagagli.</p>'),
  ('Paris Expo Porte de Versailles, nel 15° arrondissement', '<p>Paris Expo Porte de Versailles è il grande quartiere fieristico dentro '
   'Parigi, all’uscita «Porte de Versailles» della tangenziale (périphérique). Ospita tra l’altro il Salone internazionale dell’Agricoltura '
   'e VivaTech. Ci sono zone di discesa rapida per le auto con conducente e posteggi taxi davanti al Padiglione 1 e all’Hall 5, dove '
   'all’apertura e alla chiusura le code si allungano. L’autista parcheggia e vi raggiunge al punto concordato quando gli scrivete su '
   'WhatsApp che lasciate lo stand.</p>'),
  ('Palais des Congrès, Porte Maillot', '<p>Il Palais des Congrès di Parigi si trova in place de la Porte-Maillot, nel 17° '
   'arrondissement, tra l’Étoile e La Défense, con accesso diretto dalla tangenziale. Congressi medici, convention aziendali, spettacoli: '
   'spesso le sessioni finiscono tutte alla stessa ora. Un autista che vi aspetta vi evita il posteggio taxi davanti al Palais e vi porta '
   'direttamente in hotel, a cena o in stazione.</p>'),
  ('Fashion Week e Haute Couture', '<p>Durante la Paris Fashion Week le sfilate si svolgono in tutta la città, a volte quattro o cinque '
   'nello stesso giorno, e le strade intorno alle location sono congestionate. Il servizio a ore è allora la soluzione più semplice: lo '
   'stesso autista vi accompagna da uno show all’altro, aspetta nelle vicinanze e tiene le vostre cose in auto. Le date 2027 (Uomo a '
   'gennaio e giugno, Donna a marzo e fine settembre, Haute Couture a gennaio e luglio) sono nel nostro '
   '<a href="/en/paris-events-calendar/">calendario degli eventi di Parigi (EN)</a>.</p>'),
  ('Una giornata di fiera con lo stesso autista', '<p>Accoglienza in aeroporto al mattino, discesa in fiera, pranzo con un cliente a '
   'Parigi, ritorno allo stand, cena la sera: per un programma così, il servizio a ore vi lascia auto e autista tra un appuntamento e '
   'l’altro. La Mercedes Classe V accoglie fino a 7 passeggeri: un piccolo team o dei clienti invitati viaggiano insieme, con spazio per '
   'valigie, espositori o campionari.</p>'),
  ('Prenotare presto nelle settimane più intense', '<p>Alcune settimane concentrano più eventi, come metà giugno 2027 con il Salone '
   'del Bourget, VivaTech e la Fashion Week Uomo. Gli autisti disponibili finiscono in fretta: inviate la richiesta appena le date della '
   'fiera sono fissate, anche se gli orari precisi arriveranno dopo. Per gli ospiti che arrivano in jet privato ci occupiamo anche '
   'dell’accoglienza all’<a href="/it/autista-privato-aeroporto-le-bourget/">aeroporto di Parigi-Le Bourget</a>.</p>'),
  ('Dalla Costa Azzurra per una fiera a Parigi', '<p>Partite da Cannes, Nizza o Monaco per una fiera a Parigi? Organizziamo il transfer '
   'fino all’aeroporto di Nizza, poi l’accoglienza a Charles de Gaulle o a Orly e la strada verso il quartiere fieristico o il vostro '
   'hotel. In TGV, l’autista vi aspetta alla <a href="/it/autista-privato-gare-de-lyon-parigi/">Gare de Lyon</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Quanto tempo serve dall’aeroporto Charles de Gaulle a Paris Nord Villepinte?', 'Circa 10 minuti in auto tramite l’A104, uscita 2 «Parc des Expositions», senza traffico. Dal centro di Parigi servono una trentina di minuti.'),
  ('L’autista può lasciarmi davanti al mio padiglione?', 'Sì: indicate il numero del padiglione alla prenotazione. L’autista vi lascia il più vicino possibile, nelle aree previste dal quartiere fieristico.'),
  ('Si può tenere l’autista per tutta la giornata di fiera?', 'Sì, con un servizio a ore: l’autista resta a disposizione tra un appuntamento e l’altro e lo avvisate su WhatsApp quando uscite.'),
  ('Come spostarsi tra più sfilate durante la Fashion Week?', 'Il modo più semplice è tenere lo stesso autista per la giornata: vi porta da uno show all’altro e le vostre cose restano in auto.'),
  ('Quando prenotare un autista per una fiera a Parigi?', 'Appena le date sono note, soprattutto per le settimane più intense come la Fashion Week Donna di marzo o metà giugno 2027 (Salone del Bourget, VivaTech, Fashion Week Uomo).'),
  ('Chi guida per una fiera o un congresso a Parigi?', 'Un autista partner professionista scelto da Elite Prestige Services per Parigi. Avete un solo interlocutore: noi prendiamo la prenotazione, seguiamo il servizio ed emettiamo la fattura, se serve intestata alla vostra azienda.'),
 ],
 related=[('/it/autista-privato-aeroporto-le-bourget/', 'Aeroporto di Parigi-Le Bourget'), ('/it/autista-privato-versailles/', 'Autista per Versailles'),
          ('/en/paris-events-calendar/', 'Paris events calendar (EN)'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
); T['it'] = d

# ---------------------------------------------------------------- ES
d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un chófer: feria o congreso en París',
 title='Chófer privado: ferias, congresos y Fashion Week en París | EPS',
 desc='Chófer privado para las ferias de París: Villepinte, Porte de Versailles, Palais des Congrès, Fashion Week. Le deja en su pabellón y le espera.',
 eyebrow='Chófer privado · Ferias y congresos en París',
 h1='Chófer privado para ferias, congresos y la Fashion Week en París',
 intro=('Una feria en París suele ser un día intenso: aterrizaje en Charles de Gaulle, montaje del estand, reuniones con clientes, cena '
        'por la noche y recintos feriales alejados entre sí. Con un chófer privado le dejan ante el pabellón correcto, sus muestras y '
        'maletas se quedan en el vehículo y, a la salida, el chófer le espera en lugar de dejarle en la cola de los taxis. Organizamos sus '
        'trayectos a Paris Nord Villepinte, Paris Expo Porte de Versailles, el Palais des Congrès y los desfiles de la Fashion Week.'),
 cta='Reservar mi chófer para la feria',
 sections=[
  ('Paris Nord Villepinte, junto a Charles de Gaulle', '<p>El recinto ferial de Villepinte está al noreste de París, a unos 10 minutos '
   'en coche del aeropuerto Charles de Gaulle por la A104 (salida 2 «Parc des Expositions») y a una media hora del centro de París sin '
   'atascos. Allí se celebra Maison&amp;Objet cada mes de enero. Los pabellones son grandes y cada zona tiene su aparcamiento: el P1 da '
   'servicio a los pabellones 1 y 2, y el P3 y el P4 son los más cercanos a los pabellones 5 a 8. Díganos el número de su pabellón y el '
   'chófer le dejará lo más cerca posible, sin cruzar todo el recinto con el equipaje.</p>'),
  ('Paris Expo Porte de Versailles, en el distrito 15', '<p>Paris Expo Porte de Versailles es el gran recinto ferial dentro de la propia '
   'ciudad, en la salida «Porte de Versailles» del bulevar periférico. Acoge, entre otros, el Salón Internacional de la Agricultura y '
   'VivaTech. Hay zonas de parada rápida para los VTC y paradas de taxi delante del Pabellón 1 y del Hall 5, con largas colas a la '
   'apertura y al cierre. El chófer aparca y le recoge en el punto acordado cuando le escribe por WhatsApp al salir del estand.</p>'),
  ('Palais des Congrès, Porte Maillot', '<p>El Palais des Congrès de París está en la place de la Porte-Maillot, en el distrito 17, '
   'entre l’Étoile y La Défense, con acceso directo desde el periférico. Congresos médicos, convenciones de empresa, espectáculos: las '
   'sesiones suelen terminar todas a la vez. Un chófer que le espera le ahorra la parada de taxis frente al Palais y le lleva directamente '
   'a su hotel, a una cena o a la estación.</p>'),
  ('Fashion Week y Alta Costura', '<p>Durante la Paris Fashion Week los desfiles se reparten por toda la ciudad, a veces cuatro o cinco '
   'el mismo día, y las calles alrededor de los lugares de los shows se colapsan. El servicio por horas es entonces la opción más '
   'sencilla: el mismo chófer le lleva de un desfile a otro, espera cerca y guarda sus cosas en el vehículo. Las fechas de 2027 (Hombre '
   'en enero y junio, Mujer en marzo y a finales de septiembre, Alta Costura en enero y julio) están en nuestro '
   '<a href="/en/paris-events-calendar/">calendario de eventos de París (EN)</a>.</p>'),
  ('Un día de feria con el mismo chófer', '<p>Recogida en el aeropuerto por la mañana, llegada a la feria, comida con un cliente en '
   'París, vuelta al estand y cena por la noche: para un programa así, el servicio por horas le deja el vehículo y el chófer entre una '
   'cita y otra. El Mercedes Clase V admite hasta 7 pasajeros, así que un pequeño equipo o clientes invitados viajan juntos, con sitio '
   'para maletas, expositores o muestras.</p>'),
  ('Reservar pronto en las semanas más cargadas', '<p>Algunas semanas acumulan varios eventos, como mediados de junio de 2027 con el '
   'Salón de Le Bourget, VivaTech y la Fashion Week Hombre. Los chóferes disponibles se agotan muy rápido: envíe su solicitud en cuanto '
   'tenga las fechas de la feria, aunque los horarios exactos lleguen más tarde. Para los invitados que llegan en jet privado, también '
   'nos ocupamos de la recepción en el <a href="/es/chofer-privado-aeropuerto-le-bourget/">aeropuerto de París-Le Bourget</a>.</p>'),
  ('Desde la Costa Azul para una feria en París', '<p>¿Sale de Cannes, Niza o Mónaco hacia una feria en París? Organizamos el traslado '
   'hasta el aeropuerto de Niza, la recepción en Charles de Gaulle u Orly y el trayecto hasta el recinto ferial o su hotel. Si viaja en '
   'TGV, el chófer le espera en la <a href="/es/chofer-privado-gare-de-lyon-paris/">Gare de Lyon</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('¿Cuánto se tarda del aeropuerto Charles de Gaulle a Paris Nord Villepinte?', 'Unos 10 minutos en coche por la A104, salida 2 «Parc des Expositions», sin atascos. Desde el centro de París, una media hora.'),
  ('¿Puede el chófer dejarme delante de mi pabellón?', 'Sí: indique el número del pabellón al reservar. El chófer le deja lo más cerca posible, en las zonas previstas por el recinto ferial.'),
  ('¿Se puede tener el chófer todo el día de la feria?', 'Sí, con un servicio por horas: el chófer queda disponible entre sus citas y usted le avisa por WhatsApp al salir.'),
  ('¿Cómo moverse entre varios desfiles durante la Fashion Week?', 'Lo más sencillo es quedarse con el mismo chófer todo el día: le lleva de un desfile a otro y sus cosas se quedan en el vehículo.'),
  ('¿Cuándo reservar un chófer para una feria en París?', 'En cuanto conozca sus fechas, sobre todo para semanas muy cargadas como la Fashion Week Mujer de marzo o mediados de junio de 2027 (Salón de Le Bourget, VivaTech, Fashion Week Hombre).'),
  ('¿Quién conduce en una feria o un congreso en París?', 'Un chófer colaborador profesional elegido por Elite Prestige Services para París. Tiene un solo interlocutor: nosotros tomamos la reserva, seguimos el servicio y emitimos la factura, a nombre de su empresa si lo necesita.'),
 ],
 related=[('/es/chofer-privado-aeropuerto-le-bourget/', 'Aeropuerto de París-Le Bourget'), ('/es/chofer-privado-versailles/', 'Chófer a Versalles'),
          ('/en/paris-events-calendar/', 'Paris events calendar (EN)'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
); T['es'] = d

# ---------------------------------------------------------------- RU
d = base('ru'); d.update(
 wa='Здравствуйте, хочу узнать стоимость шофёра: выставка или конгресс в Париже',
 title='Частный шофёр на выставки, конгрессы и Неделю моды в Париже | EPS',
 desc='Частный шофёр на выставки в Париже: Вильпент, Порт-де-Версаль, Дворец конгрессов, Неделя моды. Высадка у нужного павильона, ожидание.',
 eyebrow='Частный шофёр · Выставки и конгрессы в Париже',
 h1='Частный шофёр на выставки, конгрессы и Неделю моды в Париже',
 intro=('Выставка в Париже — это почти всегда насыщенный день: прилёт в Шарль-де-Голль, монтаж стенда, встречи с клиентами, ужин '
        'вечером, а выставочные центры находятся далеко друг от друга. С частным шофёром вас высаживают у нужного павильона, образцы и '
        'чемоданы остаются в машине, а на выходе вас ждёт водитель, а не очередь на такси. Мы организуем поездки в Paris Nord Villepinte, '
        'Paris Expo Porte de Versailles, Дворец конгрессов и на показы Недели моды.'),
 cta='Заказать шофёра на выставку',
 sections=[
  ('Paris Nord Villepinte рядом с аэропортом Шарль-де-Голль', '<p>Выставочный центр Вильпент находится к северо-востоку от Парижа, '
   'примерно в 10 минутах езды от аэропорта Шарль-де-Голль по трассе A104 (съезд 2 «Parc des Expositions») и примерно в 30 минутах от '
   'центра Парижа без пробок. Здесь каждый январь проходит Maison&amp;Objet. Павильоны большие, и у разных павильонов свои парковки: P1 '
   'обслуживает павильоны 1 и 2, а P3 и P4 ближе всего к павильонам 5–8. Сообщите нам номер павильона — водитель высадит вас как можно '
   'ближе, чтобы не пришлось идти через всю выставку с багажом.</p>'),
  ('Paris Expo Porte de Versailles, 15-й округ', '<p>Paris Expo Porte de Versailles — крупный выставочный центр в самом Париже, у '
   'съезда «Porte de Versailles» с кольцевой дороги (périphérique). Здесь проходят, в частности, Международная сельскохозяйственная '
   'выставка и VivaTech. Для машин с водителем предусмотрены зоны быстрой высадки, а стоянки такси находятся перед Павильоном 1 и '
   'Холлом 5 — в часы открытия и закрытия очереди там длинные. Водитель паркуется и встречает вас в условленном месте, как только вы '
   'напишете ему в WhatsApp, что уходите со стенда.</p>'),
  ('Дворец конгрессов, Порт-Майо', '<p>Дворец конгрессов Парижа (Palais des Congrès) стоит на площади Порт-Майо в 17-м округе, '
   'между площадью Звезды и Дефансом, с прямым выездом на кольцевую дорогу. Медицинские конгрессы, корпоративные мероприятия, '
   'спектакли — сессии часто заканчиваются у всех одновременно. Ожидающий вас шофёр избавит от очереди на стоянке такси перед Дворцом и '
   'отвезёт прямо в отель, на ужин или на вокзал.</p>'),
  ('Неделя моды и Haute Couture', '<p>Во время Парижской недели моды показы проходят по всему городу, иногда по четыре-пять в день, '
   'и улицы вокруг площадок забиты. Тогда проще всего взять машину с почасовой оплатой: один и тот же шофёр возит вас с показа на показ, '
   'ждёт поблизости и хранит ваши вещи в машине. Даты 2027 года (мужская неделя в январе и июне, женская — в марте и в конце сентября, '
   'Haute Couture — в январе и июле) есть в нашем <a href="/en/paris-events-calendar/">календаре событий Парижа (EN)</a>.</p>'),
  ('Выставочный день с одним шофёром', '<p>Утром встреча в аэропорту, затем выставка, обед с клиентом в Париже, возвращение на '
   'стенд, ужин вечером — для такой программы почасовая аренда оставляет машину и водителя в вашем распоряжении между встречами. '
   'Mercedes V-класса вмещает до 7 пассажиров: небольшая команда или приглашённые клиенты едут вместе, и есть место для чемоданов, '
   'стендового оборудования или образцов.</p>'),
  ('Бронируйте заранее в самые загруженные недели', '<p>На некоторые недели приходится сразу несколько событий — например, середина '
   'июня 2027 года: авиасалон Ле-Бурже, VivaTech и мужская Неделя моды. Свободные водители в это время быстро заканчиваются: отправьте '
   'запрос, как только даты выставки определены, даже если точное время станет известно позже. Гостей, прилетающих частным самолётом, '
   'мы встречаем и в <a href="/ru/chastnyj-shofer-aeroport-le-burzhe/">аэропорту Париж — Ле-Бурже</a>.</p>'),
  ('С Лазурного Берега на выставку в Париж', '<p>Летите из Канн, Ниццы или Монако на выставку в Париж? Мы организуем трансфер до '
   'аэропорта Ниццы, встречу в Шарль-де-Голле или Орли и дорогу до выставочного центра или отеля. Если вы едете на TGV, шофёр встретит '
   'вас на <a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">Лионском вокзале</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Сколько ехать от аэропорта Шарль-де-Голль до Paris Nord Villepinte?', 'Около 10 минут на машине по A104, съезд 2 «Parc des Expositions», без пробок. Из центра Парижа — примерно 30 минут.'),
  ('Может ли шофёр высадить меня у моего павильона?', 'Да: укажите номер павильона при бронировании. Водитель высадит вас как можно ближе, в зонах, предусмотренных выставочным центром.'),
  ('Можно ли оставить шофёра на весь день выставки?', 'Да, при почасовой аренде: водитель остаётся в вашем распоряжении между встречами, а вы пишете ему в WhatsApp, когда выходите.'),
  ('Как перемещаться между показами во время Недели моды?', 'Проще всего оставить одного шофёра на весь день: он возит вас с показа на показ, а ваши вещи остаются в машине.'),
  ('Когда бронировать шофёра на выставку в Париже?', 'Как только известны даты, особенно на загруженные недели — женскую Неделю моды в марте или середину июня 2027 года (авиасалон Ле-Бурже, VivaTech, мужская Неделя моды).'),
  ('Кто за рулём на выставке или конгрессе в Париже?', 'Профессиональный водитель-партнёр, которого Elite Prestige Services выбрала для работы в Париже. У вас один контакт — мы: принимаем заказ, сопровождаем поездку и выставляем счёт, при необходимости на вашу компанию.'),
 ],
 related=[('/ru/chastnyj-shofer-aeroport-le-burzhe/', 'Аэропорт Париж — Ле-Бурже'), ('/ru/chastnyj-shofer-versal/', 'Шофёр в Версаль'),
          ('/en/paris-events-calendar/', 'Paris events calendar (EN)'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
); T['ru'] = d

# ---------------------------------------------------------------- ZH
d = base('zh-Hans'); d.update(
 wa='您好，我想咨询专车司机报价：巴黎展会或会议',
 title='巴黎展会、会议与时装周专车司机 | EPS',
 desc='巴黎展会专车司机：维勒班展览中心、凡尔赛门展览中心、巴黎会议宫及时装周。送到对应展馆门口，可等候，可全天包车。',
 eyebrow='专车司机 · 巴黎展会与会议',
 h1='巴黎展会、会议与时装周专车司机',
 intro=('在巴黎参展，往往是忙碌的一天：在戴高乐机场落地、搭建展位、会见客户、晚上还有晚宴，而各个展览中心之间相距甚远。'
        '有了专车司机，您会被直接送到对应展馆门口，样品和行李留在车上，出来时司机已在等候，不必排队等出租车。'
        '我们为您安排前往巴黎北维勒班展览中心（Paris Nord Villepinte）、凡尔赛门展览中心（Paris Expo Porte de Versailles）、'
        '巴黎会议宫（Palais des Congrès）以及时装周各场秀的行程。'),
 cta='预订展会专车',
 sections=[
  ('巴黎北维勒班展览中心：紧邻戴高乐机场', '<p>维勒班展览中心位于巴黎东北方向，从戴高乐机场经A104高速（2号出口“Parc des Expositions”）'
   '开车约10分钟，不堵车时距巴黎市中心约30分钟。每年1月的Maison&amp;Objet家居设计展就在这里举行。展馆面积很大，不同展馆对应不同停车场：'
   'P1通往1号和2号馆，P3和P4离5至8号馆最近。请告诉我们您的展馆编号，司机会尽量把您送到最近的位置，免得您拖着行李穿过整个展区。</p>'),
  ('凡尔赛门展览中心：巴黎15区', '<p>凡尔赛门展览中心是位于巴黎市内的大型展览中心，从环城大道（périphérique）“Porte de Versailles”出口下即到。'
   '国际农业博览会和VivaTech科技大会等都在这里举办。展馆设有专车快速下客区，1号馆和5号厅门前有出租车站，开闭馆时段排队很长。'
   '司机会先停好车，您离开展位时发WhatsApp消息，他就到约定地点接您。</p>'),
  ('巴黎会议宫：马约门', '<p>巴黎会议宫位于17区的马约门广场（place de la Porte-Maillot），介于星形广场与拉德芳斯之间，可直接驶上环城大道。'
   '医学大会、企业年会、演出：散场时往往所有人同时离开。有司机等候，您就不必在会议宫门前的出租车站排队，可直接前往酒店、晚宴或火车站。</p>'),
  ('时装周与高级定制周', '<p>巴黎时装周期间，秀场分布在全城各处，有时一天要看四五场，秀场周边道路十分拥堵。此时按小时包车最省心：'
   '同一位司机载您往返各个秀场，在附近等候，您的物品留在车上。2027年的日期（男装周在1月和6月，女装周在3月和9月底，高级定制周在1月和7月）'
   '可查看我们的<a href="/en/paris-events-calendar/">巴黎活动日历（英文）</a>。</p>'),
  ('展会日全天由同一位司机服务', '<p>早上机场接机，送到展会，中午在巴黎与客户午餐，再回展位，晚上赴晚宴：这样的日程，按小时包车可让车辆和司机'
   '在各个约会之间随时待命。奔驰V级最多可乘坐7人，小团队或受邀客户可以同车出行，还能放下行李箱、展架或样品。</p>'),
  ('繁忙周请尽早预订', '<p>有些星期会同时举办多场活动，例如2027年6月中旬，巴黎航展（勒布尔热）、VivaTech和男装周集中在同一周。'
   '那时可用司机很快就会被订满：展会日期一确定就请发送需求，具体时间可以稍后再定。乘坐私人飞机抵达的嘉宾，我们也可在'
   '<a href="/zh/paris-le-bourget-airport-private-driver/">巴黎勒布尔热机场</a>接机。</p>'),
  ('从蔚蓝海岸前往巴黎参展', '<p>从戛纳、尼斯或摩纳哥出发去巴黎参展？我们可以安排送您到尼斯机场，在戴高乐或奥利机场接机，再送往展览中心或酒店。'
   '乘TGV的话，司机会在<a href="/zh/paris-gare-de-lyon-private-driver/">巴黎里昂火车站</a>接您。</p>'),
 ] + d['_who_veh'],
 faq=[
  ('从戴高乐机场到巴黎北维勒班展览中心要多久？', '不堵车时经A104高速（2号出口“Parc des Expositions”）开车约10分钟；从巴黎市中心出发约30分钟。'),
  ('司机可以把我送到展馆门口吗？', '可以：预订时请告知展馆编号，司机会在展览中心规定的区域内尽量把您送到最近处。'),
  ('展会当天可以全天包车吗？', '可以，选择按小时包车：司机在您各个约会之间随时待命，您出来时通过WhatsApp通知他即可。'),
  ('时装周期间如何往返多个秀场？', '最简单的是全天由同一位司机服务：他载您从一场秀到下一场，您的物品一直留在车上。'),
  ('巴黎展会用车应提前多久预订？', '日期一确定就预订，尤其是繁忙的周次，比如3月的女装周或2027年6月中旬（巴黎航展、VivaTech、男装周）。'),
  ('巴黎展会或会议期间由谁驾驶？', '由Elite Prestige Services为巴黎业务挑选的专业合作司机驾驶。您只需对接我们一方：我们负责接单、全程跟进并开具发票，如有需要可开具公司抬头。'),
 ],
 related=[('/zh/paris-le-bourget-airport-private-driver/', '巴黎勒布尔热机场专车'), ('/zh/versailles-private-driver/', '凡尔赛宫专车司机'),
          ('/en/paris-events-calendar/', 'Paris events calendar (EN)'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
); T['zh-Hans'] = d

for _d in T.values():
    _d.pop('_who_veh', None)
