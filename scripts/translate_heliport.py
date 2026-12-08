#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur à l’héliport de Monaco, Nice et Cannes » (nuit du 08/12/2026, priorité 0 d).
Mêmes faits que la version FR (scripts/pages_2026_12_08.py) : héliport de Fontvieille, vol Nice – Monaco ≈ 7 min, une cinquantaine
d'allers-retours par jour, deux compagnies (visitmonaco.com) ; comptoirs hélicoptère aux terminaux 1 et 2 de Nice (nice.aeroport.fr) ;
Cannes-Mandelieu sortie 41 de l'A8, FBO 6 h 30 – 20/21/22 h selon la saison (cannes.aeroport.fr). Aucun prix, aucun nom de compagnie.
Usage : python3 scripts/translate_pages.py scripts/translate_heliport.py"""

GROUP = {
    'fr': '/chauffeur-heliport-monaco-nice-cannes/',
    'en': '/en/heliport-transfer-chauffeur-monaco-nice-cannes/',
    'it': '/it/autista-privato-eliporto-monaco/',
    'es': '/es/chofer-privado-helipuerto-monaco/',
    'ru': '/ru/chastnyj-shofer-vertoport-monako/',
    'zh-Hans': '/zh/monaco-heliport-private-driver/',
}

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un autista per un volo in elicottero (eliporto)',
 title='Autista privato all’eliporto di Monaco, Nizza e Cannes | EPS',
 desc='Autista privato fino all’elicottero: eliporto di Monaco, aeroporto di Nizza, Cannes-Mandelieu. Vi accompagna al terminal e vi aspetta all’arrivo.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Elicottero · Eliporto di Monaco · Nizza · Cannes-Mandelieu',
 h1='Il vostro autista fino all’elicottero: Monaco, Nizza e Cannes-Mandelieu',
 intro=('In Costa Azzurra un volo in elicottero dura pochi minuti; quello che richiede tempo è arrivare all’eliporto e ripartirne. '
        'Elite Prestige Services, servizio di autista privato di alta gamma con base a Cannes, vi accompagna al terminal della compagnia, '
        'vi aspetta all’atterraggio e vi porta in hotel, in villa, al porto o al vostro appuntamento. Non avete ancora un volo? Possiamo '
        'anche mettervi in contatto con compagnie di elicotteri.'),
 cta='Prenotare l’autista per l’eliporto',
 sections=[
  ('L’eliporto di Monaco, a Fontvieille', '<p>L’eliporto di Monaco si trova nel quartiere di Fontvieille, a poche decine di metri dal '
   'roseto Principessa Grace e dallo Stadio Louis II. È collegato all’aeroporto di Nizza Costa Azzurra da voli di circa 7 minuti: una '
   'cinquantina di andata e ritorno al giorno, operati da due compagnie. All’arrivo l’autista vi aspetta davanti al terminal '
   'dell’eliporto: Monte-Carlo, il Port Hercule e i grandi alberghi sono a pochi minuti. Per la partenza indicateci l’orario di '
   'presentazione fissato dalla compagnia, non solo l’orario del volo. Vedi anche <a href="/it/autista-privato-monaco/">autista '
   'privato a Monaco</a>.</p>'),
  ('Aeroporto di Nizza Costa Azzurra', '<p>A Nizza le compagnie di elicotteri hanno banchi e lounge nei Terminal 1 e 2. Se arrivate con '
   'un volo di linea e proseguite in elicottero, il passaggio avviene all’interno dell’aeroporto. Se invece atterrate a Nizza in '
   'elicottero per raggiungere Cannes, Antibes o una villa, l’autista vi aspetta nel punto concordato con la compagnia. Per la strada '
   'verso il Principato vedi <a href="/it/nice-airport-monaco-private-transfer/">transfer aeroporto di Nizza – Monaco</a>.</p>'),
  ('Aeroporto di Cannes-Mandelieu', '<p>L’aeroporto d’affari di Cannes-Mandelieu, all’uscita 41 dell’autostrada A8, accoglie jet ed '
   'elicotteri. Il terminal apre alle 6:30 e chiude alle 20, alle 21 o alle 22 a seconda della stagione: un volo serale d’inverno può '
   'quindi essere dirottato su Nizza, e l’autista segue il cambiamento. La Croisette è a circa 10-20 minuti di strada. Il punto '
   'd’incontro viene confermato in anticipo secondo gli accessi consentiti ai veicoli.</p>'),
  ('Meteo, bagagli e piano B', '<p>L’elicottero non vola con qualsiasi tempo: vento forte, temporali o nuvole basse possono annullare '
   'un volo all’ultimo momento. Con un autista prenotato il piano B è già pronto: circa 30 minuti di strada tra l’aeroporto di Nizza e '
   'Monaco senza traffico. Lo spazio per i bagagli a bordo è limitato: valigie grandi, sacche da golf o bauli possono viaggiare in auto '
   'con l’autista e aspettarvi in hotel.</p>'),
  ('Nei giorni del Gran Premio, dello Yacht Show o del Festival', '<p>Durante il <a href="/it/monaco-grand-prix-private-chauffeur/">Gran '
   'Premio di Monaco</a>, il <a href="/it/monaco-yacht-show-private-chauffeur/">Monaco Yacht Show</a> o il Festival di Cannes, '
   'l’elicottero è il modo più rapido per raggiungere il Principato o la Croisette, e i voli si prenotano presto. Le strade intorno '
   'all’eliporto e al circuito sono molto congestionate: prevedete un margine alla partenza e concordiamo insieme un punto di ripresa '
   'realistico all’arrivo.</p>'),
  ('Contatti con compagnie di elicotteri', '<p>Elite Prestige Services non opera elicotteri. Per un volo di linea Nizza – Monaco, un volo '
   'privato verso Saint-Tropez o un collegamento da un jet, possiamo mettervi in contatto con compagnie di elicotteri e organizzare le '
   'auto a ogni tappa. Vedi la nostra pagina <a href="/it/jet-privato-elicottero-costa-azzurra/">jet privato ed elicottero su '
   'preventivo</a>.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Dove si trova l’eliporto di Monaco?', 'Nel quartiere di Fontvieille, vicino al roseto Principessa Grace e allo Stadio Louis II. L’autista vi aspetta davanti al terminal.'),
  ('Quanto dura il volo Nizza – Monaco?', 'Circa 7 minuti. In auto contate circa 30 minuti senza traffico tra l’aeroporto di Nizza e Monaco.'),
  ('A che ora bisogna arrivare all’eliporto?', 'All’orario di presentazione indicato dalla compagnia. Comunicatecelo: calcoliamo la partenza in base al traffico.'),
  ('Cosa succede se il volo viene annullato per il maltempo?', 'L’autista può fare il tragitto su strada. Avvisateci appena la compagnia vi comunica l’annullamento.'),
  ('Le valigie grandi entrano nell’elicottero?', 'Lo spazio è limitato. I bagagli voluminosi possono viaggiare in auto con l’autista e aspettarvi a destinazione.'),
  ('Vendete voli in elicottero?', 'No, non operiamo aeromobili. Possiamo mettervi in contatto con compagnie di elicotteri e ci occupiamo dei trasferimenti in auto.'),
 ],
 related=[('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero'), ('/it/autista-privato-monaco/', 'Autista privato Monaco'),
          ('/it/nice-airport-monaco-private-transfer/', 'Aeroporto di Nizza – Monaco'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un chófer para un vuelo en helicóptero (helipuerto)',
 title='Chófer privado al helipuerto de Mónaco, Niza y Cannes | EPS',
 desc='Chófer privado hasta el helicóptero: helipuerto de Mónaco, aeropuerto de Niza, Cannes-Mandelieu. Le deja en la terminal y le espera a la llegada.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Helicóptero · Helipuerto de Mónaco · Niza · Cannes-Mandelieu',
 h1='Su chófer hasta el helicóptero: Mónaco, Niza y Cannes-Mandelieu',
 intro=('En la Costa Azul un vuelo en helicóptero dura apenas unos minutos; lo que lleva tiempo es llegar al helipuerto y salir de él. '
        'Elite Prestige Services, chófer privado de alta gama con base en Cannes, le lleva hasta la terminal de la compañía, le espera al '
        'aterrizar y le acompaña al hotel, a la villa, al puerto o a su cita. ¿Todavía no tiene vuelo? También podemos ponerle en '
        'contacto con compañías de helicópteros.'),
 cta='Reservar mi chófer al helipuerto',
 sections=[
  ('El helipuerto de Mónaco, en Fontvieille', '<p>El helipuerto de Mónaco está en el barrio de Fontvieille, a pocas decenas de metros '
   'de la rosaleda Princesa Grace y del Estadio Louis II. Lo une al aeropuerto de Niza Costa Azul un vuelo de unos 7 minutos, con unas '
   'cincuenta idas y vueltas al día operadas por dos compañías. A la llegada, su chófer le espera delante de la terminal del helipuerto: '
   'Montecarlo, el Port Hercule y los grandes hoteles están a pocos minutos. Para la salida, indíquenos la hora de presentación fijada '
   'por la compañía, no solo la hora del vuelo. Vea también <a href="/es/chofer-privado-monaco/">chófer privado en Mónaco</a>.</p>'),
  ('Aeropuerto de Niza Costa Azul', '<p>En Niza, las compañías de helicópteros tienen sus mostradores y salones en las Terminales 1 y 2. '
   'Si llega en un vuelo regular y sigue en helicóptero, el enlace se hace dentro del aeropuerto. Si aterriza en Niza en helicóptero para '
   'continuar hacia Cannes, Antibes o una villa, su chófer le espera en el punto acordado con la compañía. Para el trayecto por carretera '
   'hacia Cannes, vea <a href="/es/traslado-aeropuerto-niza-cannes/">traslado aeropuerto de Niza – Cannes</a>.</p>'),
  ('Aeropuerto de Cannes-Mandelieu', '<p>El aeropuerto de negocios de Cannes-Mandelieu, en la salida 41 de la autopista A8, recibe jets '
   'y helicópteros. La terminal abre a las 6:30 y cierra a las 20, 21 o 22 h según la temporada: un vuelo tardío en invierno puede '
   'desviarse a Niza, y su chófer sigue el cambio. La Croisette está a unos 10-20 minutos por carretera. El punto de encuentro se '
   'confirma con antelación según los accesos autorizados a los vehículos.</p>'),
  ('Meteorología, equipaje y plan B', '<p>El helicóptero no vuela con cualquier tiempo: viento fuerte, tormentas o nubes bajas pueden '
   'cancelar un vuelo en el último momento. Con un chófer reservado, el plan B ya está ahí: unos 30 minutos por carretera entre el '
   'aeropuerto de Niza y Mónaco sin tráfico. El espacio para equipaje a bordo es limitado: las maletas grandes, bolsas de golf o baúles '
   'pueden ir por carretera con el chófer y esperarle en el hotel.</p>'),
  ('Días de Gran Premio, Yacht Show o Festival', '<p>Durante el Gran Premio de Mónaco, el Monaco Yacht Show o el Festival de Cannes, el '
   'helicóptero es la forma más rápida de llegar al Principado o a la Croisette, y los vuelos se reservan pronto. Las calles alrededor '
   'del helipuerto y del circuito están muy congestionadas: prevea margen a la salida y acordemos juntos un punto de recogida realista a '
   'la llegada. Vea nuestra <a href="/es/agenda-eventos-costa-azul/">agenda de eventos de la Costa Azul</a>.</p>'),
  ('Contacto con compañías de helicópteros', '<p>Elite Prestige Services no opera helicópteros. Para un vuelo regular Niza – Mónaco, un '
   'vuelo privado a Saint-Tropez o una conexión desde un jet, podemos ponerle en contacto con compañías de helicópteros y organizar los '
   'coches en cada etapa. Vea nuestra página <a href="/es/jet-privado-helicoptero-costa-azul/">jet privado y helicóptero bajo '
   'presupuesto</a>.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Dónde está el helipuerto de Mónaco?', 'En el barrio de Fontvieille, cerca de la rosaleda Princesa Grace y del Estadio Louis II. El chófer le espera delante de la terminal.'),
  ('¿Cuánto dura el vuelo Niza – Mónaco?', 'Unos 7 minutos. Por carretera, cuente unos 30 minutos sin tráfico entre el aeropuerto de Niza y Mónaco.'),
  ('¿A qué hora hay que llegar al helipuerto?', 'A la hora de presentación que indique la compañía de helicópteros. Comuníquenosla y calculamos la salida según el tráfico.'),
  ('¿Qué pasa si el vuelo se cancela por el mal tiempo?', 'El chófer puede hacer el trayecto por carretera. Avísenos en cuanto la compañía le informe de la cancelación.'),
  ('¿Caben mis maletas grandes en el helicóptero?', 'El espacio es limitado. El equipaje voluminoso puede ir en coche con el chófer y esperarle en destino.'),
  ('¿Venden vuelos en helicóptero?', 'No, no operamos aeronaves. Podemos ponerle en contacto con compañías de helicópteros y nos ocupamos de los traslados en coche.'),
 ],
 related=[('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero'), ('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'),
          ('/es/traslado-aeropuerto-niza-cannes/', 'Aeropuerto de Niza – Cannes'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте! Нужен шофёр к вертолётному рейсу (вертолётная площадка)',
 title='Шофёр до вертолётной площадки Монако, Ниццы и Канн | EPS',
 desc='Частный шофёр до вертолёта: вертолётная площадка Монако, аэропорт Ниццы, Канны-Манделье. Довезём до терминала и встретим после посадки.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Вертолёт · Вертолётная площадка Монако · Ницца · Канны-Манделье',
 h1='Ваш шофёр до вертолёта и обратно: Монако, Ницца и Канны-Манделье',
 intro=('Полёт на вертолёте над Ривьерой длится считаные минуты, а время уходит на то, чтобы добраться до площадки и уехать с неё. '
        'Elite Prestige Services, частный шофёр премиум-класса из Канн, довезёт вас до терминала вертолётной компании, встретит после '
        'посадки и отвезёт в отель, на виллу, в порт или на встречу. Рейса ещё нет? Мы также можем связать вас с вертолётными компаниями.'),
 cta='Заказать шофёра к вертолёту',
 sections=[
  ('Вертолётная площадка Монако в Фонвьей', '<p>Вертолётная площадка Монако находится в районе Фонвьей, в нескольких десятках метров '
   'от розария принцессы Грейс и стадиона Луи II. С аэропортом Ницца — Лазурный Берег её связывают рейсы продолжительностью около '
   '7 минут: примерно пятьдесят рейсов туда и обратно в день, которые выполняют две компании. По прилёте шофёр ждёт вас у терминала '
   'площадки: до Монте-Карло, порта Эркюль и больших отелей — несколько минут. Для вылета сообщите нам время регистрации, назначенное '
   'компанией, а не только время рейса. См. также <a href="/ru/chastnyj-shofer-monako/">частный шофёр в Монако</a>.</p>'),
  ('Аэропорт Ницца — Лазурный Берег', '<p>В Ницце стойки и залы ожидания вертолётных компаний находятся в Терминалах 1 и 2. Если вы '
   'прилетаете обычным рейсом и пересаживаетесь на вертолёт, пересадка проходит внутри аэропорта. Если же вы прилетаете в Ниццу на '
   'вертолёте, чтобы ехать в Канны, Антиб или на виллу, шофёр ждёт вас в месте, согласованном с компанией. Дорога в Монако на машине — '
   'см. <a href="/ru/transfer-aeroport-nicca-monako/">трансфер аэропорт Ниццы — Монако</a>.</p>'),
  ('Аэропорт Канны-Манделье', '<p>Аэропорт деловой авиации Канны-Манделье у съезда 41 автомагистрали A8 принимает частные самолёты и '
   'вертолёты. Терминал открывается в 6:30 и закрывается в 20, 21 или 22 часа в зависимости от сезона, поэтому поздний зимний рейс могут '
   'перенаправить в Ниццу — шофёр подстроится под изменение. До набережной Круазет около 10–20 минут езды. Место встречи согласуется '
   'заранее с учётом правил доступа автомобилей.</p>'),
  ('Погода, багаж и запасной вариант', '<p>Вертолёт летает не в любую погоду: сильный ветер, грозы или низкая облачность могут отменить '
   'рейс в последний момент. Если шофёр уже заказан, запасной вариант готов: около 30 минут по дороге между аэропортом Ниццы и Монако без '
   'пробок. Места для багажа на борту мало: большие чемоданы, сумки для гольфа или кофры можно отправить по дороге с шофёром — они будут '
   'ждать вас в отеле.</p>'),
  ('Дни Гран-при, Яхт-шоу и Каннского фестиваля', '<p>Во время Гран-при Монако, Monaco Yacht Show или Каннского кинофестиваля вертолёт — '
   'самый быстрый способ попасть в Княжество или на Круазет, и рейсы раскупают заранее. Улицы вокруг вертолётной площадки и трассы сильно '
   'загружены: заложите запас времени на выезд, а место встречи после прилёта мы заранее согласуем с вами, чтобы оно было реальным.</p>'),
  ('Связь с вертолётными компаниями', '<p>Elite Prestige Services не эксплуатирует вертолёты. Для регулярного рейса Ницца — Монако, '
   'частного полёта в Сен-Тропе или пересадки с частного самолёта мы можем связать вас с вертолётными компаниями и организовать машины на '
   'каждом этапе. См. нашу страницу <a href="/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/">частный самолёт и вертолёт по запросу</a>.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Где находится вертолётная площадка Монако?', 'В районе Фонвьей, рядом с розарием принцессы Грейс и стадионом Луи II. Шофёр ждёт вас у терминала.'),
  ('Сколько длится полёт Ницца — Монако?', 'Около 7 минут. На машине между аэропортом Ниццы и Монако — около 30 минут без пробок.'),
  ('Во сколько нужно приехать на вертолётную площадку?', 'К времени регистрации, которое указала вертолётная компания. Сообщите его нам, и мы рассчитаем выезд с учётом движения.'),
  ('Что будет, если рейс отменят из-за погоды?', 'Шофёр может довезти вас по дороге. Предупредите нас, как только компания сообщит об отмене.'),
  ('Поместятся ли большие чемоданы в вертолёт?', 'Места мало. Крупный багаж можно отправить на машине с шофёром — он будет ждать вас на месте.'),
  ('Вы продаёте вертолётные рейсы?', 'Нет, мы не эксплуатируем воздушные суда. Мы можем связать вас с вертолётными компаниями и берём на себя все поездки на машине.'),
 ],
 related=[('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'),
          ('/ru/transfer-aeroport-nicca-monako/', 'Аэропорт Ниццы — Монако'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想为直升机航班（直升机场）预订专车司机',
 title='摩纳哥、尼斯和戛纳直升机场专车司机 | EPS',
 desc='专车司机接送直升机乘客：摩纳哥直升机场、尼斯机场、戛纳-芒德略机场。送您到航站楼，降落后在出口等候。',
 crumbs=('首页', '首页'),
 eyebrow='直升机 · 摩纳哥直升机场 · 尼斯 · 戛纳-芒德略',
 h1='专车司机接送直升机：摩纳哥、尼斯和戛纳-芒德略',
 intro=('在蔚蓝海岸，直升机飞行只需几分钟；真正花时间的是往返直升机场的路程。总部位于戛纳的高端专车服务 Elite Prestige Services '
        '送您到直升机公司的航站楼，在您降落时等候，再把您送到酒店、别墅、港口或会面地点。还没有订航班？我们也可以为您介绍直升机公司。'),
 cta='预订直升机场接送',
 sections=[
  ('摩纳哥直升机场（丰维耶区）', '<p>摩纳哥直升机场位于丰维耶区，距格蕾丝王妃玫瑰园和路易二世体育场仅几十米。它与尼斯蔚蓝海岸机场'
   '之间的航班飞行时间约7分钟，每天约有五十个往返航班，由两家公司运营。抵达时，司机在直升机场航站楼门口等候：前往蒙特卡洛、'
   '赫拉克勒斯港和各大酒店只需几分钟。出发时，请告诉我们直升机公司规定的报到时间，而不仅仅是起飞时间。另请参阅'
   '<a href="/zh/monaco-private-driver/">摩纳哥专车司机</a>。</p>'),
  ('尼斯蔚蓝海岸机场', '<p>在尼斯机场，直升机公司的柜台和休息室设在1号和2号航站楼。如果您乘坐定期航班抵达后转乘直升机，换乘在机场内'
   '完成。如果您乘直升机抵达尼斯，再前往戛纳、昂蒂布或别墅，司机会在与直升机公司约定的地点等候。走公路前往摩纳哥，请参阅'
   '<a href="/zh/nice-airport-monaco-transfer/">尼斯机场—摩纳哥接送</a>。</p>'),
  ('戛纳-芒德略机场', '<p>戛纳-芒德略公务机场位于A8高速公路41号出口，接待公务机和直升机。航站楼早上6:30开放，根据季节在晚上8点、'
   '9点或10点关闭：冬季的晚间航班可能改降尼斯，司机会随之调整。从机场到十字大道约10至20分钟车程。会合地点会根据车辆通行规定提前确认。</p>'),
  ('天气、行李与备用方案', '<p>直升机并非任何天气都能飞：大风、雷雨或低云都可能让航班在最后一刻取消。预订了专车司机，备用方案就已经'
   '准备好：不堵车时，从尼斯机场到摩纳哥约30分钟车程。直升机上的行李空间有限：大件行李箱、高尔夫球包或箱子可以由司机走公路运送，'
   '在酒店等您。</p>'),
  ('大奖赛、游艇展和电影节期间', '<p>在摩纳哥一级方程式大奖赛、摩纳哥游艇展或戛纳电影节期间，直升机是前往摩纳哥公国或十字大道最快的'
   '方式，航班需要尽早预订。直升机场和赛道周边道路非常拥堵：出发时请预留充足时间，抵达时的接载地点我们会与您提前商定，确保切实可行。</p>'),
  ('为您介绍直升机公司', '<p>Elite Prestige Services 不运营直升机。无论是尼斯—摩纳哥定期航班、飞往圣特罗佩的私人航班，还是从'
   '公务机转乘，我们都可以为您介绍直升机公司，并安排每一段的用车。请参阅<a href="/zh/french-riviera-private-jet-helicopter/">私人飞机'
   '和直升机（按需报价）</a>。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('摩纳哥直升机场在哪里？', '在丰维耶区，靠近格蕾丝王妃玫瑰园和路易二世体育场。司机在航站楼门口等候。'),
  ('尼斯—摩纳哥直升机飞行多长时间？', '约7分钟。走公路的话，不堵车时尼斯机场到摩纳哥约30分钟。'),
  ('应该几点到达直升机场？', '按直升机公司规定的报到时间。请把时间告诉我们，我们会根据路况安排出发时间。'),
  ('如果因天气取消航班怎么办？', '司机可以改走公路送您。直升机公司通知取消后，请尽快告诉我们。'),
  ('大行李箱能放进直升机吗？', '空间有限。大件行李可以由司机开车运送，在目的地等您。'),
  ('你们出售直升机航班吗？', '不，我们不运营飞行器。我们可以为您介绍直升机公司，并负责所有用车接送。'),
 ],
 related=[('/zh/french-riviera-private-jet-helicopter/', '私人飞机和直升机'), ('/zh/monaco-private-driver/', '摩纳哥专车司机'),
          ('/zh/nice-airport-monaco-transfer/', '尼斯机场—摩纳哥接送'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
),
}
