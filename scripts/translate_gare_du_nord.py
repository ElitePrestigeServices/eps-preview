#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé Gare du Nord » (nuit du 12/12/2026, priorité 1 Paris).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_12.py : seat61.com, garesetconnexions.sncf,
help.eurostar.com, sncf-voyageurs.com). Aucun prix. Chauffeurs partenaires mentionnés.
Les champs communs (gabarit, en-tête, pied de page, sections « Qui conduit à Paris ? » et « Véhicules ») sont repris
de scripts/translate_gare_de_lyon.py.
Usage : python3 scripts/translate_pages.py scripts/translate_gare_du_nord.py"""
import os, runpy

_gdl = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_gare_de_lyon.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    d = {k: _gdl[hl][k] for k in COMMON}
    d['_who_veh'] = _gdl[hl]['sections'][-2:]
    return d


GROUP = {
    'fr': '/chauffeur-gare-du-nord-paris/',
    'en': '/en/paris-gare-du-nord-private-chauffeur/',
    'it': '/it/autista-privato-gare-du-nord-parigi/',
    'es': '/es/chofer-privado-gare-du-nord-paris/',
    'ru': '/ru/chastnyj-shofer-gare-du-nord-parizh/',
    'zh-Hans': '/zh/paris-gare-du-nord-private-driver/',
}

T = {}

d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un transfer con autista: Parigi Gare du Nord',
 title='Autista privato Gare du Nord Parigi: accoglienza Eurostar | EPS',
 desc='Autista privato alla Gare du Nord di Parigi: accoglienza con il vostro nome all’arrivo dell’Eurostar da Londra, Bruxelles o Amsterdam.',
 eyebrow='Autista privato · Parigi Gare du Nord',
 h1='Autista privato alla Gare du Nord di Parigi',
 intro=('La Gare du Nord è la stazione dei viaggiatori internazionali: Eurostar da Londra, Bruxelles, Amsterdam e Colonia, TGV da Lille e '
        'dal nord della Francia, RER per Roissy. Con circa 720.000 viaggiatori al giorno è anche una delle stazioni più affollate d’Europa. '
        'Un autista privato vi aspetta alla discesa dal treno con il vostro nome, prende i bagagli e vi accompagna direttamente in hotel, '
        'in aeroporto o al vostro appuntamento, senza code ai taxi né cambi.'),
 cta='Prenota il mio autista alla Gare du Nord',
 sections=[
  ('Dove vi aspetta l’autista?', '<p>La stazione è divisa in più atri: l’<strong>Hall 1</strong>, la grande tettoia dei binari da 1 a 19; '
   'l’<strong>Hall 2</strong>, una balconata al piano superiore che ospita il terminal Eurostar per Londra; l’<strong>Hall 3</strong>, sul lato '
   'est (binari 20-21 e da 30 a 36); e l’<strong>Hall 4</strong>, al piano interrato, per la RER. Gli Eurostar da Londra arrivano di solito ai '
   'binari da 3 a 6 e i passeggeri escono direttamente nell’atrio principale. Con il numero del treno l’autista vi aspetta in testa al binario '
   'o in un punto d’incontro concordato, poi vi accompagna al veicolo.</p>'),
  ('Un piazzale pedonale: perché con l’autista è più semplice', '<p>Prima dei Giochi del 2024 gli spazi intorno alla stazione sono stati '
   'ridisegnati: il piazzale principale, in rue de Dunkerque, è ora pedonale e alberato, il traffico è ridotto a una sola corsia e il cortile '
   'dei taxi, sul lato ovest, è stato riorganizzato (presa dei taxi in rue de Maubeuge). In pratica le auto non si fermano più davanti alla '
   'facciata. L’autista conosce gli accessi, parcheggia nelle vicinanze secondo l’orario e il traffico e vi guida fino all’auto con le '
   'valigie, invece di lasciarvi cercare la vettura tra la folla.</p>'),
  ('Arrivare da Londra, Bruxelles o Amsterdam', '<p>L’Eurostar collega Londra St Pancras a Parigi in circa 2 h 17, Bruxelles in circa '
   '1 h 22 e Amsterdam in circa 3 h 20. Chi viaggia per lavoro prosegue spesso verso una riunione, una fiera o un volo: l’autista segue '
   'l’arrivo reale del treno e adatta l’orario se c’è ritardo. Per famiglie e gruppi, la Mercedes Classe V accoglie fino a 7 passeggeri '
   'con i bagagli.</p>'),
  ('Prendere l’Eurostar per Londra senza correre', '<p>Alla partenza, il check-in per Londra si fa al primo piano, nel terminal Eurostar, '
   'raggiungibile con la scala mobile di fronte al binario 17. I controlli chiudono 30 minuti prima della partenza (15 minuti in Business '
   'Premier) e bisogna calcolare anche i controlli di sicurezza e di frontiera, inclusa la registrazione nel nuovo sistema europeo di '
   'ingressi/uscite (EES) quando si applica. Fissiamo quindi l’orario di partenza in base all’ora indicata sul biglietto e al traffico, '
   'per farvi arrivare con margine.</p>'),
  ('Bagagli, deposito e sale d’attesa', '<p>Il deposito bagagli si trova al piano interrato, con le scale mobili di fronte al binario 3: '
   'è uno sportello con personale e i bagagli passano ai raggi X. Il Salon Grand Voyageur della SNCF è di fronte al binario 14 e la lounge '
   'business di Eurostar si trova nel terminal di partenza per Londra. L’autista vi aiuta a portare le valigie fino all’atrio di partenza.</p>'),
  ('Dove andare dalla Gare du Nord?', '<p>Hotel nel centro di Parigi, uffici della Défense, Disneyland Paris con la famiglia o volo in '
   'coincidenza: l’autista vi porta a Roissy-Charles-de-Gaulle (vedi <a href="/en/paris-cdg-airport-private-transfer/">CDG – Parigi</a>, in '
   'inglese), a Orly o all’aeroporto d’affari di Le Bourget (vedi <a href="/it/autista-privato-aeroporto-le-bourget/">autista all’aeroporto '
   'di Le Bourget</a>). Proseguite in TGV verso la Costa Azzurra? I treni per Nizza e Cannes partono dalla '
   '<a href="/it/autista-privato-gare-de-lyon-parigi/">Gare de Lyon</a>: l’autista vi accompagna da una stazione all’altra con i bagagli.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('L’autista può aspettarmi all’uscita dell’Eurostar da Londra?', 'Sì: vi aspetta all’arrivo del treno con un cartello con il vostro nome e segue l’orario reale grazie al numero del treno.'),
  ('Con quanto anticipo arrivare alla Gare du Nord per l’Eurostar per Londra?', 'Seguite l’orario indicato sul biglietto: i controlli chiudono 30 minuti prima della partenza (15 minuti in Business Premier). Prevediamo il margine per il traffico.'),
  ('Si può scendere davanti all’ingresso principale?', 'Il piazzale principale di rue de Dunkerque è ora pedonale. L’autista parcheggia vicino e vi accompagna a piedi fino all’atrio con i bagagli.'),
  ('Potete collegare la Gare du Nord e la Gare de Lyon?', 'Sì, è un tragitto frequente per chi arriva da Londra o Bruxelles e prosegue in TGV verso Nizza o Cannes.'),
  ('Chi effettua i servizi a Parigi?', 'Autisti partner professionisti selezionati da Elite Prestige Services; avete un solo interlocutore dalla prenotazione alla fattura.'),
 ],
 related=[('/it/autista-privato-gare-de-lyon-parigi/', 'Autista Gare de Lyon, Parigi'), ('/it/autista-privato-aeroporto-le-bourget/', 'Autista all’aeroporto di Le Bourget'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
); T['it'] = d

d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un traslado con chófer: París Gare du Nord',
 title='Chófer privado Gare du Nord París: recogida Eurostar | EPS',
 desc='Chófer privado en la Gare du Nord de París: recogida con su nombre a la llegada del Eurostar de Londres, Bruselas o Ámsterdam, equipaje y hotel.',
 eyebrow='Chófer privado · París Gare du Nord',
 h1='Chófer privado en la Gare du Nord de París',
 intro=('La Gare du Nord es la estación de los viajeros internacionales: Eurostar desde Londres, Bruselas, Ámsterdam y Colonia, TGV desde '
        'Lille y el norte de Francia, y el RER hacia Roissy. Con unos 720.000 viajeros al día, es también una de las estaciones más '
        'concurridas de Europa. Un chófer privado le espera al bajar del tren con su nombre, se ocupa del equipaje y le lleva directamente '
        'a su hotel, al aeropuerto o a su cita, sin colas de taxi ni transbordos.'),
 cta='Reservar mi chófer en la Gare du Nord',
 sections=[
  ('¿Dónde le espera el chófer?', '<p>La estación se divide en varios vestíbulos: el <strong>Hall 1</strong>, la gran nave de las vías 1 a 19; '
   'el <strong>Hall 2</strong>, una galería en la planta superior con la terminal Eurostar para Londres; el <strong>Hall 3</strong>, en el lado '
   'este (vías 20-21 y 30 a 36); y el <strong>Hall 4</strong>, en el sótano, para el RER. Los Eurostar de Londres suelen llegar a las vías 3 a 6 '
   'y los pasajeros salen directamente al vestíbulo principal. Con su número de tren, el chófer le espera al principio del andén o en un punto '
   'de encuentro acordado y le acompaña hasta el vehículo.</p>'),
  ('Una explanada peatonal: por qué es más fácil con chófer', '<p>Los alrededores de la estación se reformaron antes de los Juegos de 2024: '
   'la explanada principal, en la rue de Dunkerque, es ahora peatonal y con vegetación, el tráfico se ha reducido a un solo carril y el patio '
   'de taxis, en el lado oeste, se ha reorganizado (los taxis recogen en la rue de Maubeuge). Es decir, los coches ya no paran delante de la '
   'fachada. El chófer conoce los accesos, aparca cerca según la hora y el tráfico y le guía hasta el coche con sus maletas, en lugar de '
   'dejarle buscar el vehículo entre la multitud.</p>'),
  ('Llegar desde Londres, Bruselas o Ámsterdam', '<p>El Eurostar une Londres St Pancras con París en unas 2 h 17, Bruselas en aproximadamente '
   '1 h 22 y Ámsterdam en unas 3 h 20. Quien viaja por trabajo suele ir directamente a una reunión, una feria o un vuelo: el chófer sigue la '
   'llegada real del tren y ajusta la recogida si hay retraso. Para familias y grupos, la Mercedes Clase V lleva hasta 7 pasajeros con su '
   'equipaje.</p>'),
  ('Tomar el Eurostar a Londres sin prisas', '<p>Para salir hacia Londres, la facturación se hace en la primera planta, en la terminal '
   'Eurostar, a la que se sube por la escalera mecánica situada frente a la vía 17. Los controles cierran 30 minutos antes de la salida '
   '(15 minutos en Business Premier) y hay que contar también con los controles de seguridad y de frontera, incluido el registro en el nuevo '
   'sistema europeo de entradas y salidas (EES) cuando corresponda. Por eso fijamos la hora de recogida según la hora indicada en su billete '
   'y el tráfico, para que llegue con margen.</p>'),
  ('Equipaje, consigna y salas', '<p>La consigna está en el sótano, por las escaleras mecánicas frente a la vía 3: es un mostrador atendido '
   'por personal y el equipaje pasa por rayos X. El Salon Grand Voyageur de la SNCF está frente a la vía 14 y la sala business de Eurostar se '
   'encuentra en la terminal de salida hacia Londres. El chófer le ayuda a llevar las maletas hasta el vestíbulo de salida.</p>'),
  ('¿Adónde ir desde la Gare du Nord?', '<p>Un hotel en el centro de París, oficinas en La Défense, Disneyland Paris en familia o un vuelo de '
   'conexión: el chófer le lleva a Roissy-Charles-de-Gaulle (vea <a href="/en/paris-cdg-airport-private-transfer/">CDG – París</a>, en inglés), '
   'a Orly o al aeropuerto de negocios de Le Bourget (vea <a href="/es/chofer-privado-aeropuerto-le-bourget/">chófer en el aeropuerto de Le '
   'Bourget</a>). ¿Sigue en TGV hacia la Costa Azul? Los trenes a Niza y Cannes salen de la '
   '<a href="/es/chofer-privado-gare-de-lyon-paris/">Gare de Lyon</a>: el chófer hace el trayecto entre las dos estaciones con su equipaje.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('¿Puede esperarme el chófer a la salida del Eurostar de Londres?', 'Sí: le espera a la llegada del tren con un cartel con su nombre y sigue la hora real de llegada gracias al número de tren.'),
  ('¿Con cuánta antelación hay que llegar a la Gare du Nord para el Eurostar a Londres?', 'Siga la hora indicada en su billete: los controles cierran 30 minutos antes de la salida (15 minutos en Business Premier). Prevemos margen para el tráfico.'),
  ('¿Me pueden dejar delante de la entrada principal?', 'La explanada principal de la rue de Dunkerque es ahora peatonal. El chófer aparca cerca y le acompaña a pie hasta el vestíbulo con el equipaje.'),
  ('¿Hacen el trayecto entre la Gare du Nord y la Gare de Lyon?', 'Sí, es un trayecto habitual para quien llega de Londres o Bruselas y continúa en TGV hacia Niza o Cannes.'),
  ('¿Quién realiza los servicios en París?', 'Chóferes asociados profesionales seleccionados por Elite Prestige Services; usted tiene un único interlocutor, de la reserva a la factura.'),
 ],
 related=[('/es/chofer-privado-gare-de-lyon-paris/', 'Chófer Gare de Lyon, París'), ('/es/chofer-privado-aeropuerto-le-bourget/', 'Chófer en el aeropuerto de Le Bourget'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
); T['es'] = d

d = base('ru'); d.update(
 wa='Здравствуйте! Хотел(а) бы получить предложение на трансфер с шофёром: Париж, Северный вокзал',
 title='Частный шофёр на Северном вокзале Парижа: встреча Eurostar | EPS',
 desc='Частный шофёр на Северном вокзале (Gare du Nord) в Париже: встреча с табличкой у поезда Eurostar из Лондона, Брюсселя или Амстердама.',
 eyebrow='Частный шофёр · Париж, Северный вокзал',
 h1='Частный шофёр на Северном вокзале в Париже',
 intro=('Северный вокзал (Gare du Nord) — вокзал международных путешественников: поезда Eurostar из Лондона, Брюсселя, Амстердама и Кёльна, '
        'TGV из Лилля и с севера Франции, электрички RER в аэропорт Руасси. Около 720 000 пассажиров в день делают его одним из самых '
        'загруженных вокзалов Европы. Частный шофёр встречает вас у поезда с табличкой, берёт багаж и везёт прямо в отель, в аэропорт или '
        'на встречу — без очереди на такси и пересадок.'),
 cta='Заказать шофёра на Северном вокзале',
 sections=[
  ('Где вас встретит шофёр?', '<p>Вокзал разделён на несколько залов: <strong>Hall 1</strong> — большой дебаркадер с путями с 1 по 19; '
   '<strong>Hall 2</strong> — галерея на втором уровне, где находится терминал Eurostar на Лондон; <strong>Hall 3</strong> — восточная часть '
   '(пути 20–21 и 30–36); <strong>Hall 4</strong> — подземный уровень для RER. Поезда Eurostar из Лондона обычно прибывают на пути 3–6, и '
   'пассажиры выходят прямо в главный зал. По номеру поезда шофёр ждёт вас в начале платформы или в заранее согласованном месте и провожает '
   'до автомобиля.</p>'),
  ('Пешеходная площадь: почему с шофёром проще', '<p>Перед Олимпийскими играми 2024 года пространство вокруг вокзала перестроили: главная '
   'площадь на улице Дюнкерк (rue de Dunkerque) стала пешеходной и озеленённой, движение сокращено до одной полосы, а стоянка такси с западной '
   'стороны реорганизована (посадка в такси — на улице Мобёж, rue de Maubeuge). Проще говоря, машины больше не останавливаются у фасада. '
   'Шофёр знает подъезды, паркуется поблизости с учётом времени и движения и проводит вас к машине с чемоданами, чтобы вам не пришлось искать '
   'автомобиль в толпе.</p>'),
  ('Из Лондона, Брюсселя или Амстердама', '<p>Eurostar доезжает от лондонского вокзала Сент-Панкрас до Парижа примерно за 2 ч 17 мин, '
   'из Брюсселя — примерно за 1 ч 22 мин, из Амстердама — примерно за 3 ч 20 мин. Деловые путешественники часто едут сразу на встречу, '
   'выставку или к самолёту: шофёр следит за фактическим прибытием поезда и сдвигает время встречи при опоздании. Для семей и групп '
   'Mercedes V-Класса вмещает до 7 пассажиров с багажом.</p>'),
  ('Спокойно успеть на Eurostar в Лондон', '<p>При отъезде в Лондон регистрация проходит на втором уровне, в терминале Eurostar, куда ведёт '
   'эскалатор напротив пути 17. Контроль закрывается за 30 минут до отправления (за 15 минут для Business Premier), и нужно учитывать время '
   'на досмотр и пограничный контроль, включая регистрацию в новой европейской системе въезда-выезда (EES), если она к вам применяется. '
   'Поэтому мы назначаем время подачи машины по времени, указанному в билете, и с учётом движения, чтобы вы приехали с запасом.</p>'),
  ('Багаж, камера хранения и залы ожидания', '<p>Камера хранения находится на подземном уровне, по эскалаторам напротив пути 3: это стойка '
   'с персоналом, багаж просвечивают рентгеном. Зал Salon Grand Voyageur компании SNCF расположен напротив пути 14, а бизнес-зал Eurostar — '
   'в терминале отправления на Лондон. Шофёр поможет донести чемоданы до зала отправления.</p>'),
  ('Куда поехать с Северного вокзала?', '<p>Отель в центре Парижа, офисы в квартале Дефанс, Диснейленд Париж всей семьёй или стыковочный '
   'рейс: шофёр отвезёт вас в аэропорт Руасси — Шарль-де-Голль (см. <a href="/en/paris-cdg-airport-private-transfer/">CDG — Париж</a>, '
   'по-английски), в Орли или в деловой аэропорт Ле Бурже (см. <a href="/ru/chastnyj-shofer-aeroport-le-burzhe/">шофёр в аэропорту Ле Бурже</a>). '
   'Едете дальше на Лазурный Берег на TGV? Поезда в Ниццу и Канны отправляются с <a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">Лионского '
   'вокзала</a>: шофёр отвезёт вас с одного вокзала на другой вместе с багажом.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Может ли шофёр встретить меня у поезда Eurostar из Лондона?', 'Да: он ждёт у прибытия поезда с табличкой с вашим именем и следит за фактическим временем прибытия по номеру поезда.'),
  ('За сколько времени до Eurostar в Лондон нужно быть на Северном вокзале?', 'Ориентируйтесь на время в билете: контроль закрывается за 30 минут до отправления (за 15 минут для Business Premier). Запас на дорожное движение мы закладываем сами.'),
  ('Можно ли выйти прямо у главного входа?', 'Главная площадь на rue de Dunkerque теперь пешеходная. Шофёр паркуется рядом и провожает вас пешком до зала вместе с багажом.'),
  ('Можете ли вы отвезти с Северного вокзала на Лионский?', 'Да, это частый маршрут для тех, кто приезжает из Лондона или Брюсселя и едет дальше на TGV в Ниццу или Канны.'),
  ('Кто выполняет поездки в Париже?', 'Профессиональные партнёрские шофёры, отобранные Elite Prestige Services; ваш единственный контакт — мы, от заказа до счёта.'),
 ],
 related=[('/ru/chastnyj-shofer-gare-de-lyon-parizh/', 'Шофёр на Лионском вокзале'), ('/ru/chastnyj-shofer-aeroport-le-burzhe/', 'Шофёр в аэропорту Ле Бурже'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
); T['ru'] = d

d = base('zh-Hans'); d.update(
 wa='您好，我想预订专车接送服务：巴黎北站',
 title='巴黎北站专车司机：欧洲之星接站 | EPS',
 desc='巴黎北站（Gare du Nord）专车司机：伦敦、布鲁塞尔或阿姆斯特丹的欧洲之星到站时举牌接站，协助搬运行李，直达酒店或机场。',
 eyebrow='专车司机 · 巴黎北站',
 h1='巴黎北站专车司机',
 intro=('巴黎北站（Gare du Nord）是国际旅客的车站：来自伦敦、布鲁塞尔、阿姆斯特丹和科隆的欧洲之星（Eurostar），来自里尔和法国北部的TGV，'
        '以及开往戴高乐机场的RER快线都在此到发。每天约72万人次的客流，使它成为欧洲最繁忙的车站之一。专车司机会在您下车时举着写有您名字的牌子等候，'
        '帮您提行李，直接送您前往酒店、机场或会面地点，无需排队等出租车，也无需换乘。'),
 cta='预订巴黎北站专车',
 sections=[
  ('司机在哪里等您？', '<p>车站分为几个大厅：<strong>1号厅（Hall 1）</strong>是1至19站台所在的大站棚；<strong>2号厅（Hall 2）</strong>'
   '是楼上的回廊，设有前往伦敦的欧洲之星候车区；<strong>3号厅（Hall 3）</strong>位于东侧（20-21及30至36站台）；<strong>4号厅（Hall 4）</strong>'
   '在地下，供RER使用。来自伦敦的欧洲之星通常停靠3至6站台，旅客下车后直接进入主大厅。司机根据您的车次在站台口或事先约定的地点等候，然后陪您走到车旁。</p>'),
  ('站前广场已改为步行区：有司机更方便', '<p>2024年奥运会前，车站周边进行了改造：迪凯尔克街（rue de Dunkerque）一侧的主广场已改为绿化步行区，'
   '机动车道缩减为一条，西侧的出租车场也重新规划（出租车在莫伯日街rue de Maubeuge上客）。也就是说，车辆已不能在车站正门前停靠。'
   '司机熟悉各个出入口，会根据时段和路况在附近停车，并带您和行李走到车旁，免去您在人群中找车的麻烦。</p>'),
  ('从伦敦、布鲁塞尔或阿姆斯特丹抵达', '<p>欧洲之星从伦敦圣潘克拉斯站到巴黎约需2小时17分，从布鲁塞尔约1小时22分，从阿姆斯特丹约3小时20分。'
   '商务旅客常常下车后直接赶往会议、展会或机场：司机会跟踪列车实际到站时间，如有晚点会相应调整接站时间。家庭和团体出行可选择奔驰V级，最多可乘坐7人并携带行李。</p>'),
  ('从容搭乘前往伦敦的欧洲之星', '<p>前往伦敦的旅客在二楼的欧洲之星候车区办理检票，可乘坐17站台对面的自动扶梯上楼。检票在发车前30分钟截止'
   '（Business Premier为15分钟），还需预留安检和边检时间，包括在适用情况下办理欧盟新出入境系统（EES）登记。因此我们会根据车票上建议的到站时间和路况安排接载时间，'
   '让您从容抵达。</p>'),
  ('行李、寄存处和休息室', '<p>行李寄存处位于地下层，可乘3站台对面的自动扶梯前往：这是有人值守的柜台，行李需经过X光检查。'
   'SNCF的Grand Voyageur贵宾休息室位于14站台对面，欧洲之星商务休息室位于前往伦敦的出发候车区内。司机会帮您把行李送到出发大厅。</p>'),
  ('从巴黎北站去哪里？', '<p>巴黎市中心的酒店、拉德芳斯的办公室、全家前往巴黎迪士尼乐园，或转乘航班：司机可送您前往戴高乐机场'
   '（参见英文页面<a href="/en/paris-cdg-airport-private-transfer/">CDG – 巴黎</a>）、奥利机场或勒布尔歇公务机场'
   '（参见<a href="/zh/paris-le-bourget-airport-private-driver/">勒布尔歇机场专车</a>）。要继续乘TGV前往蔚蓝海岸？前往尼斯和戛纳的列车从'
   '<a href="/zh/paris-gare-de-lyon-private-driver/">里昂火车站</a>出发：司机可带着您的行李往返两个车站之间。</p>'),
 ] + d['_who_veh'],
 faq=[
  ('司机能在伦敦欧洲之星到站时接我吗？', '可以：司机会举着写有您名字的牌子在列车到站处等候，并根据车次跟踪实际到站时间。'),
  ('乘欧洲之星去伦敦，需要提前多久到达巴黎北站？', '请以车票上的时间为准：检票在发车前30分钟截止（Business Premier为15分钟）。路况所需的时间由我们预留。'),
  ('可以在车站正门前下车吗？', '迪凯尔克街一侧的主广场现已改为步行区。司机会在附近停车，并陪您和行李步行到大厅。'),
  ('可以从巴黎北站送我到里昂火车站吗？', '可以，这是常见路线，适合从伦敦或布鲁塞尔抵达、再乘TGV前往尼斯或戛纳的旅客。'),
  ('在巴黎由谁提供服务？', '由Elite Prestige Services精选的专业合作司机提供；从预订到开具发票，您始终只需联系我们。'),
 ],
 related=[('/zh/paris-gare-de-lyon-private-driver/', '巴黎里昂火车站专车'), ('/zh/paris-le-bourget-airport-private-driver/', '勒布尔歇机场专车'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
); T['zh-Hans'] = d

for _d in T.values():
    _d.pop('_who_veh', None)
