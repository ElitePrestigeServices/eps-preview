#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé Disneyland Paris » (nuit du 13/12/2026, priorité 1 Paris).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_13.py : sortiraparis.com, disneylandparisexplorer.fr,
dlpguide.com, wdwnt.com). Aucun prix. Chauffeurs partenaires mentionnés.
Champs communs (gabarit, en-tête, pied de page, sections « Qui conduit à Paris ? » et « Véhicules ») repris de
scripts/translate_gare_de_lyon.py.
Usage : python3 scripts/translate_pages.py scripts/translate_disneyland.py"""
import os, runpy

_gdl = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_gare_de_lyon.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    d = {k: _gdl[hl][k] for k in COMMON}
    d['_who_veh'] = _gdl[hl]['sections'][-2:]
    return d


GROUP = {
    'fr': '/chauffeur-disneyland-paris/',
    'en': '/en/disneyland-paris-private-chauffeur/',
    'it': '/it/autista-privato-disneyland-paris/',
    'es': '/es/chofer-privado-disneyland-paris/',
    'ru': '/ru/chastnyj-shofer-disnejlend-parizh/',
    'zh-Hans': '/zh/disneyland-paris-private-driver/',
}

T = {}

d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un transfer con autista: Disneyland Paris',
 title='Autista privato Disneyland Paris: transfer per famiglie | EPS',
 desc='Autista privato per Disneyland Paris da Parigi, CDG, Orly o una stazione fino al vostro hotel Disney. Van 7 posti, seggiolini su richiesta.',
 eyebrow='Autista privato · Disneyland Paris',
 h1='Autista privato per Disneyland Paris',
 intro=('Disneyland Paris si trova a Marne-la-Vallée, circa 35 km a est di Parigi. Con bambini, valigie e spesso un passeggino, il '
        'tragitto dall’aeroporto o dall’hotel di Parigi conta quanto la giornata nei parchi. Un autista privato vi accoglie all’uscita '
        'dall’aereo, dal treno o dall’hotel e vi lascia davanti al vostro hotel Disney, senza cambi di RER né navette da aspettare, poi '
        'torna a prendervi all’ora concordata.'),
 cta='Prenota il mio autista per Disneyland',
 sections=[
  ('Quanto dura il viaggio da Parigi?', '<p>Dal centro di Parigi si prende l’autostrada A4 in direzione Metz e Nancy fino all’uscita 14 '
   '«Parcs Disney». Fuori dalle ore di punta servono in genere 35-45 minuti. Nei giorni feriali, la mattina tra le 7.30 e le 9, l’A4 '
   'rallenta all’altezza del ponte di Nogent-sur-Marne: fissiamo l’orario di partenza in modo che arriviate all’apertura dei parchi e non '
   'in coda.</p>'),
  ('Dall’aeroporto: Charles de Gaulle, Orly o Beauvais', '<p>Molte famiglie vanno direttamente dall’aereo all’hotel Disney. Su strada '
   'servono circa 40 minuti da Charles de Gaulle, 50 da Orly e 1 h 30 da Beauvais, a seconda del traffico. L’autista segue il volo, vi '
   'aspetta nella sala arrivi con un cartello con il vostro nome e carica i bagagli mentre voi pensate ai bambini. Le navette condivise '
   'impiegano da 45 a 70 minuti e fermano in più hotel; in auto privata andate direttamente al vostro (vedi anche '
   '<a href="/en/paris-cdg-airport-private-transfer/">CDG – Parigi</a> e <a href="/en/paris-orly-airport-private-transfer/">Orly – Parigi</a>, '
   'in inglese).</p>'),
  ('In viaggio con la famiglia: seggiolini, passeggino e bagagli', '<p>La Mercedes Classe V (Business Van) accoglie fino a 7 passeggeri '
   'e 7 bagagli: c’è posto per due famiglie, o per una famiglia con i nonni, le valigie e il passeggino chiuso. Seggiolini e rialzi sono '
   'forniti su richiesta: indicate età e peso dei bambini al momento della prenotazione, così l’auto sarà attrezzata prima del vostro '
   'arrivo. Per una coppia o una famiglia piccola basta una berlina Business o First Class.</p>'),
  ('Fino alla porta del vostro hotel', '<p>Gli hotel Disney (Disneyland Hotel, Disney Hotel New York – The Art of Marvel, Newport Bay Club, '
   'Sequoia Lodge, Hotel Cheyenne, Hotel Santa Fe) sono a pochi minuti a piedi o in navetta dai parchi; l’autista vi lascia davanti alla '
   'reception con i bagagli. Il Davy Crockett Ranch, immerso nel bosco e lontano dai parchi, si raggiunge in auto: è lì che l’autista è più '
   'utile. Lo stesso vale per gli hotel partner di Val d’Europe o Val de France, o per un appartamento in affitto nei dintorni.</p>'),
  ('Due parchi, tra cui Disney Adventure World da marzo 2026', '<p>Il complesso ha due parchi affiancati: il Parc Disneyland, con il '
   'castello della Bella Addormentata, e Disney Adventure World, nuovo nome dell’ex parco Walt Disney Studios dal 29 marzo 2026. Il secondo '
   'parco ospita ora World of Frozen (il regno di Arendelle e l’attrazione Frozen Ever After), la passeggiata Adventure Way e uno spettacolo '
   'serale sul lago. Tra i due parchi c’è Disney Village, con ristoranti e negozi aperti la sera.</p>'),
  ('Una giornata senza orari imposti', '<p>Alloggiate a Parigi e venite in giornata? L’autista vi lascia al mattino e torna a prendervi la '
   'sera all’ora che gli indicate su WhatsApp, anche dopo lo spettacolo di chiusura: niente RER al ritorno con i bambini addormentati. Per '
   'combinare più visite (Disneyland al mattino, Parigi o Versailles al pomeriggio), un servizio a ore è spesso più semplice di transfer '
   'separati.</p>'),
  ('Partire dalla Costa Azzurra', '<p>Partite da Nizza, Cannes o Monaco? Organizziamo tutto il viaggio: transfer fino all’aeroporto di '
   'Nizza, poi accoglienza a Charles de Gaulle o Orly e strada verso Disneyland. Se preferite il TGV, i treni da Nizza e Cannes arrivano alla '
   '<a href="/it/autista-privato-gare-de-lyon-parigi/">Gare de Lyon</a>: l’autista vi aspetta lì e vi porta a Marne-la-Vallée con i bagagli. '
   'Chi arriva da Londra con l’Eurostar viene accolto alla <a href="/it/autista-privato-gare-du-nord-parigi/">Gare du Nord</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Quanto tempo serve in auto da Parigi a Disneyland Paris?', 'Di solito 35-45 minuti dal centro di Parigi con l’A4 (uscita 14), di più nell’ora di punta del mattino nei giorni feriali.'),
  ('Fornite seggiolini per bambini per andare a Disneyland?', 'Sì, seggiolini e rialzi sono forniti su richiesta. Indicate età e peso di ogni bambino al momento della prenotazione.'),
  ('L’autista può lasciarci al Davy Crockett Ranch o in un hotel partner?', 'Sì: vi porta alla reception di qualsiasi hotel Disney o hotel partner, compreso il Davy Crockett Ranch nel bosco.'),
  ('Si può rientrare a Parigi dopo lo spettacolo serale?', 'Sì. Indicate l’orario di rientro desiderato e avvisate l’autista su WhatsApp se decidete di restare più a lungo nel parco.'),
  ('Quanto tempo prevedere tra Disneyland e l’aeroporto il giorno della partenza?', 'Circa 40 minuti di strada per Charles de Gaulle e 50 per Orly fuori dalle ore di punta; aggiungiamo un margine per traffico e check-in.'),
  ('Chi guida durante un transfer per Disneyland?', 'Un autista partner professionista selezionato da Elite Prestige Services; prenotazione, assistenza e fattura restano a noi.'),
 ],
 related=[('/it/autista-privato-gare-de-lyon-parigi/', 'Autista Gare de Lyon, Parigi'), ('/it/autista-privato-gare-du-nord-parigi/', 'Autista Gare du Nord, Parigi'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
); T['it'] = d

d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un traslado con chófer: Disneyland Paris',
 title='Chófer privado Disneyland Paris: traslados en familia | EPS',
 desc='Chófer privado a Disneyland Paris desde París, CDG, Orly o una estación hasta su hotel Disney. Van de 7 plazas, sillas infantiles a petición.',
 eyebrow='Chófer privado · Disneyland Paris',
 h1='Chófer privado para Disneyland Paris',
 intro=('Disneyland Paris está en Marne-la-Vallée, a unos 35 km al este de París. Con niños, maletas y a menudo un carrito, el trayecto '
        'desde el aeropuerto o desde su hotel en París cuenta tanto como el día en los parques. Un chófer privado le recoge al bajar del '
        'avión, del tren o en el hotel y le deja delante de su hotel Disney, sin transbordos de RER ni lanzaderas que esperar, y vuelve a '
        'buscarle a la hora acordada.'),
 cta='Reservar mi chófer para Disneyland',
 sections=[
  ('¿Cuánto se tarda desde París?', '<p>Desde el centro de París se toma la autopista A4 en dirección a Metz y Nancy hasta la salida 14, '
   '«Parcs Disney». Fuera de las horas punta se tarda normalmente entre 35 y 45 minutos. Los días laborables, por la mañana entre las 7:30 '
   'y las 9:00, la A4 se congestiona a la altura del puente de Nogent-sur-Marne: fijamos la hora de salida para que llegue a la apertura de '
   'los parques y no en pleno atasco.</p>'),
  ('Desde el aeropuerto: Charles de Gaulle, Orly o Beauvais', '<p>Muchas familias van directamente del avión al hotel Disney. Por carretera '
   'se tarda unos 40 minutos desde Charles de Gaulle, 50 minutos desde Orly y 1 h 30 desde Beauvais, según el tráfico. El chófer sigue su '
   'vuelo, le espera en la sala de llegadas con un cartel con su nombre y carga el equipaje mientras usted se ocupa de los niños. Las '
   'lanzaderas compartidas tardan entre 45 y 70 minutos y paran en varios hoteles; en coche privado va directamente al suyo (vea también '
   '<a href="/en/paris-cdg-airport-private-transfer/">CDG – París</a> y <a href="/en/paris-orly-airport-private-transfer/">Orly – París</a>, '
   'en inglés).</p>'),
  ('Viajar en familia: sillas infantiles, carrito y equipaje', '<p>La Mercedes Clase V (Business Van) lleva hasta 7 pasajeros y 7 maletas: '
   'caben dos familias, o una familia con los abuelos, el equipaje y el carrito plegado. Las sillas de bebé y los elevadores se facilitan a '
   'petición: indique la edad y el peso de los niños al reservar para que el vehículo esté equipado antes de su llegada. Para una pareja o '
   'una familia pequeña basta con una berlina Business o First Class.</p>'),
  ('Hasta la puerta de su hotel', '<p>Los hoteles Disney (Disneyland Hotel, Disney Hotel New York – The Art of Marvel, Newport Bay Club, '
   'Sequoia Lodge, Hotel Cheyenne, Hotel Santa Fe) están a pocos minutos a pie o en lanzadera de los parques; el chófer le deja delante de '
   'la recepción con su equipaje. El Davy Crockett Ranch, en pleno bosque y alejado de los parques, se alcanza en coche: ahí es donde un '
   'chófer resulta más útil. Lo mismo ocurre con los hoteles asociados de Val d’Europe o Val de France, o con un apartamento alquilado en '
   'la zona.</p>'),
  ('Dos parques, entre ellos Disney Adventure World desde marzo de 2026', '<p>El complejo tiene dos parques contiguos: el Parque '
   'Disneyland, con el castillo de la Bella Durmiente, y Disney Adventure World, nuevo nombre del antiguo parque Walt Disney Studios desde '
   'el 29 de marzo de 2026. Este segundo parque acoge ahora World of Frozen (el reino de Arendelle y la atracción Frozen Ever After), el '
   'paseo Adventure Way y un espectáculo nocturno sobre el lago. Entre ambos parques está Disney Village, con restaurantes y tiendas '
   'abiertos por la noche.</p>'),
  ('Un día sin horarios impuestos', '<p>¿Se aloja en París y viene a pasar el día? El chófer le deja por la mañana y vuelve a recogerle por '
   'la noche a la hora que le indique por WhatsApp, incluso después del espectáculo de cierre: nada de volver en RER con los niños '
   'dormidos. Para combinar varias visitas (Disneyland por la mañana, París o Versalles por la tarde), un servicio por horas suele ser más '
   'sencillo que traslados por separado.</p>'),
  ('Desde la Costa Azul', '<p>¿Sale de Niza, Cannes o Mónaco? Organizamos todo el viaje: traslado al aeropuerto de Niza, recogida en '
   'Charles de Gaulle u Orly y carretera hasta Disneyland. Si prefiere el TGV, los trenes de Niza y Cannes llegan a la '
   '<a href="/es/chofer-privado-gare-de-lyon-paris/">Gare de Lyon</a>: el chófer le espera allí y le lleva a Marne-la-Vallée con su '
   'equipaje. Quien llega de Londres en Eurostar es recibido en la <a href="/es/chofer-privado-gare-du-nord-paris/">Gare du Nord</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('¿Cuánto se tarda en coche de París a Disneyland Paris?', 'Normalmente entre 35 y 45 minutos desde el centro de París por la A4 (salida 14), más en la hora punta de la mañana entre semana.'),
  ('¿Ponen sillas infantiles para ir a Disneyland?', 'Sí, sillas de bebé y elevadores a petición. Indique la edad y el peso de cada niño al hacer la reserva.'),
  ('¿Puede el chófer dejarnos en el Davy Crockett Ranch o en un hotel asociado?', 'Sí: le lleva hasta la recepción de cualquier hotel Disney u hotel asociado, incluido el Davy Crockett Ranch, en el bosque.'),
  ('¿Se puede volver a París después del espectáculo de la noche?', 'Sí. Indique la hora de regreso que prefiera y avise al chófer por WhatsApp si decide quedarse más tiempo en el parque.'),
  ('¿Cuánto tiempo hay que prever entre Disneyland y el aeropuerto el día de la salida?', 'Unos 40 minutos hasta Charles de Gaulle y 50 hasta Orly fuera de las horas punta; añadimos margen para el tráfico y la facturación.'),
  ('¿Quién conduce en un traslado a Disneyland?', 'Un chófer asociado profesional seleccionado por Elite Prestige Services; la reserva, el seguimiento y la factura siguen a nuestro cargo.'),
 ],
 related=[('/es/chofer-privado-gare-de-lyon-paris/', 'Chófer Gare de Lyon, París'), ('/es/chofer-privado-gare-du-nord-paris/', 'Chófer Gare du Nord, París'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
); T['es'] = d

d = base('ru'); d.update(
 wa='Здравствуйте! Хотел(а) бы получить предложение на трансфер с шофёром: Диснейленд Париж',
 title='Частный шофёр в Диснейленд Париж: трансфер для семьи | EPS',
 desc='Частный шофёр в Диснейленд Париж из Парижа, аэропортов CDG и Орли или с вокзала до вашего отеля Disney. Минивэн на 7 мест, детские кресла.',
 eyebrow='Частный шофёр · Диснейленд Париж',
 h1='Частный шофёр в Диснейленд Париж',
 intro=('Диснейленд Париж находится в Марн-ла-Валле, примерно в 35 км к востоку от Парижа. С детьми, чемоданами и нередко с коляской '
        'дорога из аэропорта или из парижского отеля значит не меньше, чем сам день в парках. Частный шофёр встречает вас у самолёта, '
        'поезда или отеля и довозит до дверей вашего отеля Disney — без пересадок на RER и ожидания шаттлов, а затем забирает в '
        'условленное время.'),
 cta='Заказать шофёра в Диснейленд',
 sections=[
  ('Сколько ехать из Парижа?', '<p>Из центра Парижа дорога идёт по автомагистрали A4 в сторону Меца и Нанси до съезда 14 «Parcs Disney». '
   'Вне часов пик поездка обычно занимает 35–45 минут. По будням утром, с 7:30 до 9:00, на A4 возникают пробки у моста Ножан-сюр-Марн: '
   'мы назначаем время выезда так, чтобы вы приехали к открытию парков, а не стояли в заторе.</p>'),
  ('Из аэропорта: Шарль-де-Голль, Орли или Бове', '<p>Многие семьи едут прямо из самолёта в отель Disney. По дороге это около 40 минут из '
   'Шарль-де-Голля, 50 минут из Орли и 1 ч 30 мин из Бове, в зависимости от движения. Шофёр следит за вашим рейсом, ждёт в зале прилёта с '
   'табличкой с вашим именем и грузит багаж, пока вы заняты детьми. Общие шаттлы идут от 45 до 70 минут и заезжают в несколько отелей; на '
   'частной машине вы едете прямо в свой (см. также <a href="/en/paris-cdg-airport-private-transfer/">CDG — Париж</a> и '
   '<a href="/en/paris-orly-airport-private-transfer/">Орли — Париж</a>, по-английски).</p>'),
  ('Поездка с семьёй: детские кресла, коляска и багаж', '<p>Mercedes V-Класса (Business Van) вмещает до 7 пассажиров и 7 чемоданов: '
   'хватит места для двух семей или для семьи с бабушкой и дедушкой, багажом и сложенной коляской. Детские кресла и бустеры '
   'предоставляются по запросу: при бронировании укажите возраст и вес детей, чтобы машина была подготовлена к вашему приезду. Для пары или '
   'небольшой семьи достаточно седана Business или First Class.</p>'),
  ('До дверей вашего отеля', '<p>Отели Disney (Disneyland Hotel, Disney Hotel New York – The Art of Marvel, Newport Bay Club, Sequoia '
   'Lodge, Hotel Cheyenne, Hotel Santa Fe) находятся в нескольких минутах пешком или на шаттле от парков; шофёр высаживает вас у стойки '
   'регистрации вместе с багажом. До Davy Crockett Ranch, расположенного в лесу в стороне от парков, добираются на машине — здесь шофёр '
   'особенно полезен. То же касается отелей-партнёров в Валь-д’Эроп и Валь-де-Франс или арендованной квартиры поблизости.</p>'),
  ('Два парка, включая Disney Adventure World с марта 2026 года', '<p>На курорте два соседних парка: Парк Диснейленд с замком Спящей '
   'красавицы и Disney Adventure World — так с 29 марта 2026 года называется бывший парк Walt Disney Studios. Во втором парке теперь '
   'находятся World of Frozen (королевство Эренделл и аттракцион Frozen Ever After), прогулочная аллея Adventure Way и вечернее шоу на '
   'озере. Между парками расположен Disney Village с ресторанами и магазинами, открытыми по вечерам.</p>'),
  ('День без жёсткого расписания', '<p>Живёте в Париже и приезжаете на один день? Шофёр привозит вас утром и забирает вечером в то время, '
   'которое вы напишете ему в WhatsApp, даже после финального шоу, — не придётся возвращаться на RER со спящими детьми. Чтобы совместить '
   'несколько визитов (Диснейленд утром, Париж или Версаль днём), почасовая аренда с шофёром часто удобнее отдельных трансферов.</p>'),
  ('Если вы едете с Лазурного Берега', '<p>Отправляетесь из Ниццы, Канн или Монако? Мы организуем всю поездку: трансфер в аэропорт Ниццы, '
   'встречу в Шарль-де-Голле или Орли и дорогу до Диснейленда. Если вы предпочитаете TGV, поезда из Ниццы и Канн прибывают на '
   '<a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">Лионский вокзал</a>: шофёр встретит вас там и отвезёт в Марн-ла-Валле с багажом. '
   'Тех, кто приезжает из Лондона на Eurostar, встречают на <a href="/ru/chastnyj-shofer-gare-du-nord-parizh/">Северном вокзале</a>.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Сколько ехать на машине из Парижа в Диснейленд Париж?', 'Обычно 35–45 минут из центра Парижа по A4 (съезд 14), дольше в утренний час пик по будням.'),
  ('Предоставляете ли вы детские кресла для поездки в Диснейленд?', 'Да, детские кресла и бустеры по запросу. Укажите возраст и вес каждого ребёнка при бронировании.'),
  ('Может ли шофёр отвезти нас в Davy Crockett Ranch или в отель-партнёр?', 'Да: он довезёт вас до стойки регистрации любого отеля Disney или отеля-партнёра, включая Davy Crockett Ranch в лесу.'),
  ('Можно ли вернуться в Париж после вечернего шоу?', 'Да. Укажите желаемое время возвращения и предупредите шофёра в WhatsApp, если решите задержаться в парке.'),
  ('Сколько времени закладывать от Диснейленда до аэропорта в день отъезда?', 'Около 40 минут до Шарль-де-Голля и 50 минут до Орли вне часов пик; мы добавляем запас на пробки и регистрацию.'),
  ('Кто за рулём во время трансфера в Диснейленд?', 'Профессиональный партнёрский шофёр, отобранный Elite Prestige Services; бронирование, сопровождение и счёт остаются за нами.'),
 ],
 related=[('/ru/chastnyj-shofer-gare-de-lyon-parizh/', 'Шофёр на Лионском вокзале'), ('/ru/chastnyj-shofer-gare-du-nord-parizh/', 'Шофёр на Северном вокзале'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
); T['ru'] = d

d = base('zh-Hans'); d.update(
 wa='您好，我想预订专车接送服务：巴黎迪士尼乐园',
 title='巴黎迪士尼乐园专车司机：家庭接送 | EPS',
 desc='巴黎迪士尼乐园专车：从巴黎市区、戴高乐或奥利机场、火车站直达您的迪士尼酒店。7座商务车，可按需提供儿童座椅。',
 eyebrow='专车司机 · 巴黎迪士尼乐园',
 h1='巴黎迪士尼乐园专车司机',
 intro=('巴黎迪士尼乐园位于马恩河谷（Marne-la-Vallée），在巴黎以东约35公里。带着孩子、行李箱，往往还有婴儿车，从机场或巴黎酒店出发的这段路，'
        '和在乐园里的一天同样重要。专车司机在您下飞机、下火车或离开酒店时接您，直接把您送到迪士尼酒店门口，无需换乘RER，也不用等班车，'
        '并在约定时间再来接您。'),
 cta='预订迪士尼乐园专车',
 sections=[
  ('从巴黎出发要多久？', '<p>从巴黎市中心出发，沿A4高速公路朝梅斯（Metz）和南锡（Nancy）方向行驶，至14号出口“Parcs Disney”。非高峰时段一般需要35至45分钟。'
   '工作日早上7:30至9:00，A4在诺让-马恩河（Nogent-sur-Marne）大桥附近容易拥堵：我们会据此安排出发时间，让您赶上乐园开门，而不是堵在路上。</p>'),
  ('从机场出发：戴高乐、奥利或博韦', '<p>许多家庭下了飞机直接前往迪士尼酒店。视路况而定，从戴高乐机场约40分钟，从奥利机场约50分钟，从博韦机场约1小时30分钟。'
   '司机会跟踪您的航班，在到达大厅举着写有您名字的牌子等候，您照看孩子时由他负责装运行李。拼车班车需要45至70分钟，并会停靠多家酒店；'
   '乘坐专车则直达您的酒店（另见英文页面<a href="/en/paris-cdg-airport-private-transfer/">CDG – 巴黎</a>和'
   '<a href="/en/paris-orly-airport-private-transfer/">奥利 – 巴黎</a>）。</p>'),
  ('家庭出行：儿童座椅、婴儿车和行李', '<p>奔驰V级（Business Van）最多可乘坐7人并携带7件行李：足够容纳两个家庭，或一家人加上祖父母、行李箱和折叠婴儿车。'
   '婴儿座椅和增高座椅可按需提供：预订时请注明孩子的年龄和体重，我们会在您到达前装好。两人出行或小家庭选择Business或First Class轿车即可。</p>'),
  ('直达酒店门口', '<p>迪士尼酒店（Disneyland Hotel、Disney Hotel New York – The Art of Marvel、Newport Bay Club、Sequoia Lodge、Hotel Cheyenne、'
   'Hotel Santa Fe）距离乐园步行或乘班车只需几分钟；司机会把您和行李送到酒店前台。Davy Crockett Ranch位于远离乐园的森林中，需要开车前往，'
   '这正是专车最能派上用场的地方。入住欧洲谷（Val d’Europe）或法兰西谷（Val de France）的合作酒店，或附近的出租公寓，也是同样道理。</p>'),
  ('两座乐园，包括2026年3月起的Disney Adventure World', '<p>度假区内有两座相邻的乐园：拥有睡美人城堡的迪士尼乐园（Parc Disneyland），'
   '以及自2026年3月29日起由原华特迪士尼影城乐园（Walt Disney Studios）更名而来的Disney Adventure World。第二座乐园现在拥有'
   'World of Frozen冰雪奇缘世界（阿伦黛尔王国和Frozen Ever After游乐项目）、Adventure Way漫步大道以及湖上夜间表演。'
   '两座乐园之间是迪士尼小镇（Disney Village），餐厅和商店晚间营业。</p>'),
  ('一天的行程由您做主', '<p>住在巴黎、来玩一天？司机早上送您过来，晚上按您通过WhatsApp告知的时间来接，即使在闭园表演之后也没问题——'
   '不必带着睡着的孩子挤RER回去。若想一天安排多个地点（上午迪士尼，下午巴黎市区或凡尔赛），按小时包车往往比分段接送更方便。</p>'),
  ('从蔚蓝海岸出发', '<p>从尼斯、戛纳或摩纳哥出发？我们可以安排整段行程：送您到尼斯机场，在戴高乐或奥利机场接机，再送往迪士尼乐园。'
   '如果您更喜欢乘TGV，从尼斯和戛纳出发的列车抵达<a href="/zh/paris-gare-de-lyon-private-driver/">巴黎里昂火车站</a>：司机在那里接您，'
   '带着行李送您前往马恩河谷。乘欧洲之星从伦敦抵达的旅客，可在<a href="/zh/paris-gare-du-nord-private-driver/">巴黎北站</a>接站。</p>'),
 ] + d['_who_veh'],
 faq=[
  ('从巴黎开车到巴黎迪士尼乐园要多久？', '从巴黎市中心经A4（14号出口）通常需要35至45分钟，工作日早高峰会更久。'),
  ('去迪士尼乐园可以提供儿童座椅吗？', '可以，婴儿座椅和增高座椅可按需提供。预订时请注明每个孩子的年龄和体重。'),
  ('司机能把我们送到Davy Crockett Ranch或合作酒店吗？', '可以：司机会把您送到任何一家迪士尼酒店或合作酒店的前台，包括位于森林中的Davy Crockett Ranch。'),
  ('看完晚上的表演后可以送我们回巴黎吗？', '可以。请告知希望的返程时间；如果决定在乐园多待一会儿，用WhatsApp通知司机即可。'),
  ('离开当天，从迪士尼到机场要预留多少时间？', '非高峰时段到戴高乐机场约40分钟，到奥利机场约50分钟；我们会为路况和值机额外预留时间。'),
  ('迪士尼接送由谁驾驶？', '由Elite Prestige Services精选的专业合作司机驾驶；预订、跟进和发票均由我们负责。'),
 ],
 related=[('/zh/paris-gare-de-lyon-private-driver/', '巴黎里昂火车站专车'), ('/zh/paris-gare-du-nord-private-driver/', '巴黎北站专车'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
); T['zh-Hans'] = d

for _d in T.values():
    _d.pop('_who_veh', None)
