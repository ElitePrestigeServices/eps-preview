#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé Gare de Lyon » (06/12/2026, demande d'Anthony : « traduit dans toutes les langues »).
Gabarit : la page Cannes existante de chaque langue (en-tête, pied de page, bandeau déjà traduits).
Mêmes faits que la version FR (sources : seat61.com, everyrail.com). Aucun prix. Chauffeurs partenaires mentionnés.
Relie aussi les 6 versions entre elles (hreflang, sélecteur de langue, liens FR/EN du corps de page).
Usage : python3 scripts/translate_gare_de_lyon.py"""
import html, os, re, runpy
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = 'https://www.elite-prestige-services.fr'
esc = lambda s: html.escape(s, quote=True)

GROUP = {
    'fr': '/chauffeur-gare-de-lyon-paris/',
    'en': '/en/paris-gare-de-lyon-private-chauffeur/',
    'it': '/it/autista-privato-gare-de-lyon-parigi/',
    'es': '/es/chofer-privado-gare-de-lyon-paris/',
    'ru': '/ru/chastnyj-shofer-gare-de-lyon-parizh/',
    'zh-Hans': '/zh/paris-gare-de-lyon-private-driver/',
}
HL_ORDER = [('fr', 'FR'), ('en', 'EN'), ('it', 'IT'), ('es', 'ES'), ('ru', 'RU'), ('zh-Hans', '中文')]

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/',
 brand=('Autista privato · Costa Azzurra e Parigi', 'Autista privato · Parigi e Costa Azzurra'),
 foot=('Servizio di autista privato con base a Cannes. Transfer da aeroporti, hotel, porti ed eventi in tutta la Costa Azzurra.',
       'Autista privato di alta gamma a Parigi e in Costa Azzurra. Transfer da aeroporti e stazioni, hotel, eventi e servizio a disposizione.'),
 wa='Buongiorno, vorrei un preventivo per un transfer con autista: Parigi Gare de Lyon',
 title='Autista privato Gare de Lyon Parigi: accoglienza al treno | EPS',
 desc='Autista privato alla Gare de Lyon di Parigi: accoglienza con il vostro nome all’arrivo del TGV da Nizza o Cannes, bagagli, hotel o aeroporto.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Autista privato · Parigi Gare de Lyon',
 h1='Autista privato alla Gare de Lyon di Parigi',
 intro=('La Gare de Lyon è la porta d’ingresso di Parigi per chi arriva dal sud-est: TGV da Nizza, Cannes, Marsiglia e Lione, treni per '
        'la Svizzera e l’Italia. È anche una delle stazioni più frequentate di Francia, con due grandi atri e un piazzale spesso affollato. '
        'Con un autista privato scendete dal treno, qualcuno vi aspetta con il vostro nome, prende le valigie e vi accompagna direttamente '
        'in hotel, in aeroporto o al vostro appuntamento.'),
 cta='Prenota il mio autista alla Gare de Lyon',
 sections=[
  ('Hall 1, Hall 2: dove vi aspetta l’autista?', '<p>La stazione ha due atri principali: l’<strong>Hall 1</strong>, la grande tettoia '
   'storica (binari da A a N), e l’<strong>Hall 2</strong> (binari da 5 a 23), collegato al primo dal passaggio delle biglietterie. Un livello '
   'inferiore, l’Hall 3, passa sotto i binari e ospita il deposito bagagli. Con il numero del vostro treno l’autista sa su quale binario '
   'arrivate: vi aspetta in testa al binario o in un punto d’incontro concordato in anticipo, poi vi accompagna fino al veicolo.</p>'),
  ('Arrivare dalla Costa Azzurra in TGV', '<p>I TGV INOUI e OUIGO partono da Nice Ville, fermano a Cannes e arrivano a Paris Gare de Lyon; '
   'da Cannes i treni diretti impiegano circa 5 h 10 – 5 h 25. Dopo un viaggio così lungo, con i bagagli delle vacanze o di una fiera, '
   'evitare la coda dei taxi sul piazzale fa risparmiare tempo prezioso. E se siamo stati noi ad accompagnarvi alla stazione di Cannes '
   'o di Nizza, avete lo stesso interlocutore dall’inizio alla fine: vedi <a href="/it/autista-privato-cannes/">autista privato a Cannes</a>.</p>'),
  ('Dove andare dalla Gare de Lyon?', '<p>Hotel nel centro di Parigi, abitazione privata, uffici della Défense o volo in coincidenza: '
   'l’autista vi accompagna all’aeroporto di Orly, a Roissy-Charles-de-Gaulle (vedi <a href="/en/paris-cdg-airport-private-transfer/">CDG – Parigi</a>, '
   'in inglese) o a Disneyland Paris con la famiglia. La durata dipende molto dall’ora: il quartiere della stazione, i lungosenna e il '
   'périphérique sono congestionati nelle ore di punta, e ne teniamo conto per fissare l’orario di partenza.</p>'),
  ('Prendere il treno senza stress', '<p>Per una partenza l’autista vi lascia davanti alla stazione e vi aiuta con i bagagli fino all’atrio. '
   'I numeri dei binari compaiono di solito una ventina di minuti prima della partenza: arrivate con un po’ di anticipo, soprattutto con '
   'bambini o molte valigie. Se viaggiate in prima classe con un biglietto che dà accesso, il Salon Grand Voyageur si trova nel passaggio '
   'tra l’Hall 1 e l’Hall 2.</p>'),
  ('Chi guida a Parigi?', '<p>A Parigi i vostri trasferimenti sono effettuati da autisti partner selezionati da Elite Prestige Services: '
   'autisti NCC professionisti, documenti verificati, veicoli di alta gamma recenti. Avete un solo interlocutore, noi, dalla prenotazione '
   'alla fattura.</p>'),
  ('Veicoli', '<p><strong>Business Class</strong>: Mercedes Classe E / EQE o equivalente, 3 passeggeri e 3 bagagli. <strong>Business Van</strong>: '
   'Mercedes Classe V o equivalente, fino a 7 passeggeri e 7 bagagli, ideale per una famiglia. <strong>First Class</strong>: Mercedes Classe S / '
   'EQS o equivalente, 3 passeggeri. Seggiolini per bambini su richiesta.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('L’autista aspetta se il TGV arriva in ritardo?', 'Sì: segue l’arrivo reale del treno grazie al numero che indicate alla prenotazione, senza che dobbiate avvisarlo.'),
  ('In quale atrio arrivano i treni da Nizza e Cannes?', 'Dipende dal treno e dal giorno. L’autista controlla il binario prima del vostro arrivo e vi indica il punto d’incontro esatto.'),
  ('Si può prenotare un autista dalla Gare de Lyon a Orly o a Roissy?', 'Sì, è un tragitto frequente; indicateci l’orario del volo e calcoliamo quando partire dalla stazione.'),
  ('Potete organizzare anche il tragitto verso la stazione in Costa Azzurra?', 'Sì: possiamo accompagnarvi alla stazione di Cannes o di Nizza e organizzare l’accoglienza a Parigi, con un solo interlocutore.'),
 ],
 related=[('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/autista-privato-nizza/', 'Autista privato Nizza'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/',
 brand=('Chófer privado · Costa Azul y París', 'Chófer privado · París y Costa Azul'),
 foot=('Chófer privado con base en Cannes. Traslados de aeropuertos, hoteles, puertos y eventos en toda la Costa Azul.',
       'Chófer privado de alta gama en París y en la Costa Azul. Traslados de aeropuertos y estaciones, hoteles, eventos y servicio por horas.'),
 wa='Hola, quisiera un presupuesto para un traslado con chófer: París Gare de Lyon',
 title='Chófer privado Gare de Lyon París: recogida en el tren | EPS',
 desc='Chófer privado en la Gare de Lyon de París: recogida con su nombre a la llegada del TGV de Niza o Cannes, ayuda con el equipaje, hacia hotel o aeropuerto.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Chófer privado · París Gare de Lyon',
 h1='Chófer privado en la Gare de Lyon de París',
 intro=('La Gare de Lyon es la puerta de entrada a París para quien llega del sureste: TGV desde Niza, Cannes, Marsella y Lyon, y trenes '
        'hacia Suiza e Italia. Es también una de las estaciones con más tráfico de Francia, con dos grandes vestíbulos y una explanada a '
        'menudo abarrotada. Con un chófer privado, baja del tren, alguien le espera con su nombre, se ocupa de las maletas y le lleva '
        'directamente a su hotel, al aeropuerto o a su cita.'),
 cta='Reservar mi chófer en la Gare de Lyon',
 sections=[
  ('Hall 1, Hall 2: ¿dónde le espera el chófer?', '<p>La estación tiene dos vestíbulos principales: el <strong>Hall 1</strong>, la gran '
   'nave histórica (vías A a N), y el <strong>Hall 2</strong> (vías 5 a 23), unido al primero por el pasillo de las taquillas. Un nivel '
   'inferior, el Hall 3, pasa bajo las vías y alberga la consigna. Con su número de tren, el chófer sabe en qué vía llega: le espera '
   'en la cabecera del andén o en un punto de encuentro acordado de antemano y luego le acompaña hasta el vehículo.</p>'),
  ('Llegar desde la Costa Azul en TGV', '<p>Los TGV INOUI y OUIGO salen de Nice Ville, paran en Cannes y llegan a Paris Gare de Lyon; desde '
   'Cannes, los trenes directos tardan unas 5 h 10 a 5 h 25. Tras un viaje tan largo, con equipaje de vacaciones o de feria, evitar la cola '
   'de taxis de la explanada ahorra un tiempo precioso. Y si le llevamos nosotros a la estación de Cannes o de Niza, mantiene el mismo '
   'interlocutor de principio a fin: vea <a href="/es/chofer-privado-cannes/">chófer privado en Cannes</a>.</p>'),
  ('¿Adónde ir desde la Gare de Lyon?', '<p>Hotel en el centro de París, domicilio particular, oficinas de La Défense o vuelo de conexión: '
   'el chófer le lleva al aeropuerto de Orly, a Roissy-Charles-de-Gaulle (vea <a href="/en/paris-cdg-airport-private-transfer/">CDG – París</a>, '
   'en inglés) o a Disneyland Paris en familia. La duración depende mucho de la hora: el barrio de la estación, los muelles del Sena y el '
   'bulevar periférico se saturan en hora punta, y lo tenemos en cuenta para fijar la hora de recogida de una salida.</p>'),
  ('Tomar el tren sin estrés', '<p>Para una salida, el chófer le deja delante de la estación y le ayuda con el equipaje hasta el vestíbulo. '
   'Los números de vía suelen aparecer unos veinte minutos antes de la salida: llegue con tiempo, sobre todo con niños o mucho equipaje. '
   'Si viaja en primera clase con un billete que da acceso, el Salon Grand Voyageur está en el pasillo entre el Hall 1 y el Hall 2.</p>'),
  ('¿Quién conduce en París?', '<p>En París, sus trayectos los realizan chóferes colaboradores seleccionados por Elite Prestige Services: '
   'chóferes VTC profesionales, documentos verificados, vehículos de alta gama recientes. Mantiene un único interlocutor, nosotros, desde la '
   'reserva hasta la factura.</p>'),
  ('Vehículos', '<p><strong>Business Class</strong>: Mercedes Clase E / EQE o equivalente, 3 pasajeros y 3 maletas. <strong>Business Van</strong>: '
   'Mercedes Clase V o equivalente, hasta 7 pasajeros y 7 maletas, ideal para una familia. <strong>First Class</strong>: Mercedes Clase S / EQS '
   'o equivalente, 3 pasajeros. Sillas infantiles bajo petición.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿El chófer espera si el TGV llega con retraso?', 'Sí: sigue la llegada real de su tren con el número que indica al reservar, sin que tenga que avisarle.'),
  ('¿A qué vestíbulo llegan los trenes de Niza y Cannes?', 'Depende del tren y del día. El chófer comprueba la vía antes de su llegada y le indica el punto de encuentro exacto.'),
  ('¿Puedo reservar un chófer de la Gare de Lyon a Orly o a Roissy?', 'Sí, es un trayecto habitual; indíquenos la hora de su vuelo y calculamos cuándo salir de la estación.'),
  ('¿Pueden organizar también el trayecto a la estación en la Costa Azul?', 'Sí: podemos llevarle a la estación de Cannes o de Niza y organizar su recogida en París, con un solo interlocutor.'),
 ],
 related=[('/es/chofer-privado-cannes/', 'Chófer privado Cannes'), ('/es/chofer-privado-niza/', 'Chófer privado Niza'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/',
 brand=('Частный шофёр · Лазурный Берег и Париж', 'Частный шофёр · Париж и Лазурный Берег'),
 foot=('Частный шофёр из Канн. Трансферы из аэропорта, отелей, портов и на мероприятия по всему Лазурному Берегу.',
       'Частный шофёр премиум-класса в Париже и на Лазурном Берегу. Трансферы из аэропортов и вокзалов, отели, мероприятия, аренда с водителем.'),
 wa='Здравствуйте! Хотел(а) бы получить предложение на трансфер с шофёром: Париж, Лионский вокзал',
 title='Частный шофёр на Лионском вокзале в Париже | EPS',
 desc='Частный шофёр на Лионском вокзале (Gare de Lyon) в Париже: встреча с табличкой у поезда TGV из Ниццы или Канн, помощь с багажом, отель или аэропорт.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Частный шофёр · Париж, Лионский вокзал',
 h1='Частный шофёр на Лионском вокзале в Париже',
 intro=('Лионский вокзал (Gare de Lyon) — главные ворота Парижа для тех, кто едет с юго-востока: поезда TGV из Ниццы, Канн, Марселя и '
        'Лиона, а также поезда в Швейцарию и Италию. Это один из самых загруженных вокзалов Франции: два больших зала и привокзальная '
        'площадь, где почти всегда многолюдно. С частным шофёром вы выходите из поезда, вас встречают с табличкой, берут чемоданы и везут '
        'прямо в отель, в аэропорт или на встречу.'),
 cta='Заказать шофёра на Лионском вокзале',
 sections=[
  ('Зал 1 или зал 2: где вас встретит шофёр?', '<p>На вокзале два основных зала: <strong>Hall 1</strong> — большой исторический дебаркадер '
   '(пути от A до N) и <strong>Hall 2</strong> (пути с 5 по 23), соединённый с первым проходом у билетных касс. Нижний уровень, Hall 3, '
   'проходит под путями; там находятся камеры хранения. По номеру поезда шофёр знает, на какой путь вы прибываете: он ждёт вас в начале '
   'платформы или в заранее согласованном месте и провожает до автомобиля.</p>'),
  ('Из Лазурного Берега на TGV', '<p>Поезда TGV INOUI и OUIGO отправляются с вокзала Nice Ville, останавливаются в Каннах и прибывают на '
   'Paris Gare de Lyon; прямой поезд из Канн идёт примерно 5 ч 10 мин — 5 ч 25 мин. После такой дороги, с отпускным багажом или '
   'материалами выставки, не стоять в очереди на такси — большая экономия времени. А если на вокзал в Каннах или Ницце вас отвезли мы, '
   'у вас один и тот же контакт от начала до конца: см. <a href="/ru/chastnyj-shofer-kanny/">частный шофёр в Каннах</a>.</p>'),
  ('Куда поехать с Лионского вокзала?', '<p>Отель в центре Парижа, частный адрес, офисы в квартале Дефанс или стыковочный рейс: шофёр '
   'отвезёт вас в аэропорт Орли, в Руасси — Шарль-де-Голль (см. <a href="/en/paris-cdg-airport-private-transfer/">CDG — Париж</a>, '
   'по-английски) или всей семьёй в Диснейленд Париж. Время в пути сильно зависит от часа: район вокзала, набережные Сены и кольцевая '
   'дорога в часы пик перегружены, и мы учитываем это, назначая время подачи машины.</p>'),
  ('Спокойно успеть на поезд', '<p>При отъезде шофёр высаживает вас у входа и помогает донести багаж до зала. Номер пути обычно '
   'появляется на табло примерно за двадцать минут до отправления: приезжайте заранее, особенно с детьми или большим багажом. Если вы '
   'едете первым классом по билету с доступом в зал ожидания, Salon Grand Voyageur находится в проходе между залами 1 и 2.</p>'),
  ('Кто возит в Париже?', '<p>В Париже поездки выполняют партнёрские шофёры, отобранные Elite Prestige Services: профессиональные '
   'водители VTC с проверенными документами и новыми автомобилями премиум-класса. Ваш единственный контакт — мы, от заказа до счёта.</p>'),
  ('Автомобили', '<p><strong>Business Class</strong>: Mercedes E-Класса / EQE или аналог, 3 пассажира и 3 места багажа. '
   '<strong>Business Van</strong>: Mercedes V-Класса или аналог, до 7 пассажиров и 7 мест багажа, удобно для семьи. <strong>First Class</strong>: '
   'Mercedes S-Класса / EQS или аналог, 3 пассажира. Детские кресла по запросу.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Подождёт ли шофёр, если TGV опоздает?', 'Да: он следит за фактическим прибытием поезда по номеру, который вы указали при заказе; предупреждать его не нужно.'),
  ('В какой зал прибывают поезда из Ниццы и Канн?', 'Это зависит от поезда и дня. Шофёр проверяет путь до вашего прибытия и сообщает точное место встречи.'),
  ('Можно ли заказать шофёра с Лионского вокзала в Орли или Руасси?', 'Да, это частый маршрут; сообщите время вылета, и мы рассчитаем, когда выезжать с вокзала.'),
  ('Можете ли вы организовать и поездку на вокзал на Лазурном Берегу?', 'Да: мы отвезём вас на вокзал в Каннах или Ницце и организуем встречу в Париже, с одним контактом.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/',
 brand=('专车司机 · 蔚蓝海岸和巴黎', '专车司机 · 巴黎和蔚蓝海岸'),
 foot=('总部位于戛纳的专车司机服务。提供蔚蓝海岸全境的机场、酒店、港口及活动接送。',
       '巴黎及蔚蓝海岸高端专车司机服务。提供机场和火车站接送、酒店、活动及包车服务。'),
 wa='您好，我想预订专车接送服务：巴黎里昂火车站',
 title='巴黎里昂火车站专车司机：站台接站 | EPS',
 desc='巴黎里昂火车站（Gare de Lyon）专车司机：尼斯或戛纳TGV到站时举牌接站，协助搬运行李，直达酒店或机场。',
 crumbs=('首页', '首页'),
 eyebrow='专车司机 · 巴黎里昂火车站',
 h1='巴黎里昂火车站专车司机',
 intro=('里昂火车站（Gare de Lyon）是从法国东南部前往巴黎的门户：来自尼斯、戛纳、马赛和里昂的TGV高铁，以及开往瑞士和意大利的列车都在此到发。'
        '这里也是法国最繁忙的火车站之一，有两个大厅，站前广场常常人潮拥挤。预订专车司机后，您一下火车就有人举着写有您名字的牌子等候，'
        '帮您提行李，直接送您前往酒店、机场或会面地点。'),
 cta='预订里昂火车站专车',
 sections=[
  ('1号厅还是2号厅：司机在哪里等您？', '<p>车站有两个主要大厅：<strong>1号厅（Hall 1）</strong>是历史悠久的大站棚（A至N站台），'
   '<strong>2号厅（Hall 2）</strong>（5至23站台）经售票处通道与1号厅相连。下层的3号厅位于铁轨下方，设有行李寄存柜。'
   '司机根据您的车次知道列车停靠哪个站台，会在站台口或事先约定的地点等候，然后陪您走到车旁。</p>'),
  ('乘TGV从蔚蓝海岸抵达', '<p>TGV INOUI和OUIGO列车从尼斯城站（Nice Ville）始发，停靠戛纳，终点为巴黎里昂火车站；'
   '从戛纳出发的直达车约需5小时10分至5小时25分。长途旅行后带着度假或展会行李，不必在站前排队等出租车，可以节省大量时间。'
   '如果是我们送您去戛纳或尼斯火车站，全程都由同一个联系人负责：参见<a href="/zh/cannes-private-driver/">戛纳专车司机</a>。</p>'),
  ('从里昂火车站去哪里？', '<p>巴黎市中心的酒店、私人住址、拉德芳斯的办公室或转乘航班：司机可送您前往奥利机场、'
   '戴高乐机场（参见英文页面<a href="/en/paris-cdg-airport-private-transfer/">CDG – 巴黎</a>），或全家前往巴黎迪士尼乐园。'
   '行车时间很大程度取决于时段：车站周边、塞纳河沿岸道路和环城大道在高峰时段十分拥堵，我们会据此安排出发接载时间。</p>'),
  ('从容赶上火车', '<p>出发时，司机会把您送到车站门口，并帮您把行李送进大厅。站台号通常在发车前约二十分钟显示：'
   '请提前到达，尤其是带小孩或行李较多时。如持有符合条件的一等座车票，Grand Voyageur贵宾休息室位于1号厅和2号厅之间的通道内。</p>'),
  ('在巴黎由谁驾驶？', '<p>在巴黎，您的行程由Elite Prestige Services精选的合作司机完成：持证专业VTC司机，证件经过核验，'
   '车辆为较新的高端车型。从预订到开具发票，您始终只需联系我们。</p>'),
  ('车型', '<p><strong>Business Class</strong>：奔驰E级 / EQE或同级车型，3位乘客、3件行李。<strong>Business Van</strong>：'
   '奔驰V级或同级车型，最多7位乘客、7件行李，适合家庭出行。<strong>First Class</strong>：奔驰S级 / EQS或同级车型，3位乘客。'
   '可应要求提供儿童座椅。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('如果TGV晚点，司机会等吗？', '会。司机根据您预订时提供的车次跟踪列车实际到站时间，您无需另行通知。'),
  ('来自尼斯和戛纳的列车停靠哪个大厅？', '这取决于具体车次和日期。司机会在您到站前确认站台，并告知准确的会面地点。'),
  ('可以预订从里昂火车站到奥利或戴高乐机场的专车吗？', '可以，这是常见路线；请告诉我们航班时间，我们会计算从车站出发的时间。'),
  ('你们也能安排在蔚蓝海岸去火车站的行程吗？', '可以：我们可以送您去戛纳或尼斯火车站，并安排在巴黎的接站，全程只需一个联系人。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳专车司机'), ('/zh/monaco-private-driver/', '摩纳哥专车司机'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)')],
),
}


def hreflang_links():
    out = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{ORIGIN}{GROUP[hl]}">' for hl, _ in HL_ORDER)
    return out + f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{GROUP["fr"]}">'


def set_hreflang(s):
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">', '', s)
    return s.replace('<link rel="canonical"', hreflang_links() + '<link rel="canonical"', 1)


def toggle(cur):
    return ''.join(f'<a href="{GROUP[hl]}" lang="{hl}"{" aria-current=\"page\"" if hl == cur else ""} hreflang="{hl}">{lab}</a>'
                   for hl, lab in HL_ORDER)


def set_toggles(s, cur):
    return re.sub(r'(<nav class="lang-toggle[^"]*"[^>]*>).*?(</nav>)', lambda m: m.group(1) + toggle(cur) + m.group(2), s, flags=re.S)


def body_lang_nav():
    return '<nav class="lang">' + ''.join(f'<a href="{GROUP[hl]}">{lab}</a>' for hl, lab in HL_ORDER) + '</nav>'


def build(hl, d):
    s = open(os.path.join(ROOT, d['tpl'], 'index.html'), encoding='utf-8').read()
    url = ORIGIN + GROUP[hl]
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(d["title"])}</title>', s, count=1, flags=re.S)
    for prop, val in (('name="description"', d['desc']), ('property="og:title"', d['title']), ('property="og:description"', d['desc']),
                      ('property="og:url"', url)):
        s = re.sub(r'<meta ' + prop + r' content="[^"]*">', f'<meta {prop} content="{esc(val)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<script type="application/ld\+json" data-eps="(?:ariane|faq)">.*?</script>', '', s, flags=re.S)
    s = set_hreflang(s)
    s = set_toggles(s, hl)
    secs = ''.join(f'<section><h2>{esc(h)}</h2>{b}</section>' for h, b in d['sections'])
    faq = f'<section><h2>{esc(d["faq_title"])}</h2>' + ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in d['faq']) + '</section>'
    rel = '<div class="related">' + ''.join(f'<a href="{h}">{esc(l)}</a>' for h, l in d['related']) + '</div>'
    crumbs = (f'<nav class="crumbs" aria-label="{esc(d["crumbs"][0])}"><a href="{d["home"]}">{esc(d["crumbs"][1])}</a>'
              f'<span aria-hidden="true"> › </span><span aria-current="page">{esc(d["h1"])}</span></nav>')
    main = (f'{body_lang_nav()}{crumbs}<p class="eyebrow">{esc(d["eyebrow"])}</p><h1>{esc(d["h1"])}</h1><p class="intro">{esc(d["intro"])}</p>'
            f'<a class="cta" href="{d["book"]}">{esc(d["cta"])}</a>{secs}{faq}{rel}')
    i = s.index('<div class="wrap page-body">') + len('<div class="wrap page-body">')
    k = s.index('</div><section class="page-cta')
    s = s[:i] + main + s[k:]
    # guide « Que visiter à Cannes » du gabarit : retiré (hors sujet ici)
    s = re.sub(r'<section class="eps-guide-box">.*?</section>', '', s, flags=re.S)
    wa = 'https://wa.me/33745495321?text=' + quote(d['wa'], safe='')
    s = re.sub(r'https://wa\.me/33745495321(?:\?text=[^"]*)?', wa, s)
    # Paris dans l'en-tête et le pied de page (comme les pages Paris FR/EN)
    s = s.replace(f'<small>{esc(d["brand"][0])}</small>', f'<small>{esc(d["brand"][1])}</small>')
    s = s.replace(f'<p>{esc(d["foot"][0])}</p>', f'<p>{esc(d["foot"][1])}</p>')
    path = os.path.join(ROOT, GROUP[hl].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    return path


def relink_fr_en():
    for hl in ('fr', 'en'):
        path = os.path.join(ROOT, GROUP[hl].strip('/'), 'index.html')
        s = open(path, encoding='utf-8').read()
        s = set_hreflang(s)
        s = set_toggles(s, hl)
        s = re.sub(r'<nav class="lang">.*?</nav>', body_lang_nav(), s, count=1, flags=re.S)
        open(path, 'w', encoding='utf-8').write(s)
        print('relié', path)


if __name__ == '__main__':
    for hl, d in T.items():
        print('écrit', build(hl, d))
    relink_fr_en()
