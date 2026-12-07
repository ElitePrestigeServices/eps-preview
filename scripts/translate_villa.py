#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé pour votre location de villa » (nuit du 07/12/2026, priorité 0 a).
Mêmes faits que la version FR (scripts/pages_2026_12_07.py). Aucun prix, aucun nom de partenaire.
Usage : python3 scripts/translate_pages.py scripts/translate_villa.py"""

GROUP = {
    'fr': '/chauffeur-prive-location-villa-cote-dazur/',
    'en': '/en/villa-rental-private-chauffeur-french-riviera/',
    'it': '/it/autista-privato-villa-costa-azzurra/',
    'es': '/es/chofer-privado-villa-costa-azul/',
    'ru': '/ru/chastnyj-shofer-villa-lazurnyj-bereg/',
    'zh-Hans': '/zh/french-riviera-villa-private-driver/',
}

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un preventivo per un autista durante il soggiorno in villa in Costa Azzurra',
 title='Autista privato per la vostra villa in Costa Azzurra | EPS',
 desc='Autista privato per la villa in affitto in Costa Azzurra: accoglienza all’aeroporto di Nizza, tragitto fino alla villa, cene e uscite durante il soggiorno.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Autista privato · Villa in affitto · Costa Azzurra',
 h1='Un autista privato per la vostra villa in affitto in Costa Azzurra',
 intro=('Avete affittato una villa a Saint-Tropez, Ramatuelle, Cap d’Antibes, Mougins o Saint-Jean-Cap-Ferrat? Il soggiorno comincia '
        'all’aeroporto: Elite Prestige Services, servizio di autista privato di alta gamma con base a Cannes, vi accoglie con il vostro nome, '
        'carica le valigie e vi lascia davanti al cancello della villa. Durante la settimana lo stesso autista vi porta a cena, in spiaggia, '
        'al mercato o al porto, e vi riaccompagna all’aeroporto il giorno della partenza.'),
 cta='Organizzare i trasferimenti della villa',
 sections=[
  ('Dall’aeroporto alla villa', '<p>L’autista segue l’orario reale del volo e vi aspetta nella sala arrivi del Terminal 1 o 2 '
   'dell’aeroporto di Nizza Costa Azzurra, oppure sotto l’aereo a Cannes-Mandelieu per un volo privato. Contate circa 25-35 minuti fino a '
   'Mougins o Saint-Jean-Cap-Ferrat, 20-30 minuti fino a Cap d’Antibes e circa 1 h 30 – 2 h fino al golfo di Saint-Tropez senza traffico. '
   'Al momento della prenotazione indicateci l’indirizzo esatto, il codice del cancello e il contatto di chi vi consegna le chiavi: molte '
   'ville si trovano in fondo a strade private senza numero, e un autista che conosce la strada vi evita di girare per le colline al buio.</p>'),
  ('Le zone di ville che serviamo', '<p><strong>Saint-Tropez e Ramatuelle</strong>: ville sulle colline e vicino alle spiagge di '
   'Pampelonne, strade strette e molto trafficate a luglio e agosto (vedi <a href="/it/autista-privato-saint-tropez/">autista privato a '
   'Saint-Tropez</a>). <strong>Cap d’Antibes</strong>: grandi proprietà sul mare tra Antibes e Juan-les-Pins (vedi '
   '<a href="/it/nice-airport-antibes-private-transfer/">transfer aeroporto di Nizza – Antibes</a>). <strong>Mougins</strong>: ville '
   'tranquille sulle alture di Cannes, a pochi minuti dai ristoranti del borgo antico. <strong>Saint-Jean-Cap-Ferrat</strong>: la penisola '
   'tra Nizza e Monaco, raggiungibile da un’unica strada costiera.</p>'),
  ('Durante il soggiorno: cene, spiagge, mercati ed escursioni', '<p>Il vero vantaggio di un autista quando si alloggia in villa è non '
   'dover guidare dopo cena né cercare parcheggio a Saint-Tropez o a Cannes in piena estate. Prenotate tragitto per tragitto oppure tenete '
   'l’autista mezza giornata o una giornata intera: spiaggia privata, ristorante, shopping, golf, visita di Èze o di Saint-Paul-de-Vence, '
   'serata a Monaco. Il van porta fino a 7 persone, comodo per una famiglia o un gruppo di amici che condivide la casa.</p>'),
  ('Arrivi scaglionati e gruppi numerosi', '<p>In una villa per le vacanze non tutti arrivano con lo stesso volo. Inviateci l’elenco degli '
   'arrivi (nomi, voli o treni, numero di bagagli): organizziamo ogni accoglienza all’aeroporto o in stazione, e l’autista avvisa la villa '
   'dell’orario di arrivo. Per un compleanno o una cena fuori con molti ospiti, più veicoli possono essere coordinati secondo disponibilità.</p>'),
  ('Cercate ancora la villa? Possiamo mettervi in contatto', '<p>Elite Prestige Services collabora con agenzie di affitto di ville della '
   'Costa Azzurra e può mettervi in contatto con loro, secondo la zona, la dimensione della casa e le vostre date. Le condizioni '
   'dell’affitto (contratto, cauzione, servizi della casa) si concordano direttamente con l’agenzia; noi ci occupiamo di tutti i vostri '
   'spostamenti. Scriveteci su WhatsApp indicando le date e il numero di persone.</p>'),
  ('Veicolo', '<p>Il veicolo di Elite Prestige Services è un <strong>Mercedes Classe V</strong>: fino a 7 passeggeri, con un vero bagagliaio '
   'per le valigie. Per una coppia o un viaggio d’affari si può proporre, secondo disponibilità, una berlina <strong>Business Class</strong> '
   '(Mercedes Classe E / EQE o equivalente) o <strong>First Class</strong> (Classe S / EQS o equivalente). Seggiolini per bambini su richiesta.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('L’autista ci aspetta all’aeroporto se il volo è in ritardo?', 'Sì. Segue l’orario reale di atterraggio grazie al numero del volo e vi aspetta nella sala arrivi.'),
  ('La villa non ha un indirizzo preciso: cosa dobbiamo inviare?', 'La posizione GPS o il link dell’annuncio, il codice del cancello e il numero di chi vi accoglie: l’autista verifica l’accesso in anticipo.'),
  ('Possiamo avere lo stesso autista per tutta la settimana?', 'Sì, secondo disponibilità: prenotate i tragitti in anticipo o un servizio a disposizione a mezza giornata o a giornata, e avete lo stesso interlocutore per tutto il soggiorno.'),
  ('Quante persone e valigie in un solo veicolo?', 'Il Mercedes Classe V porta fino a 7 passeggeri con i loro bagagli. Per un gruppo più grande o molte valigie coordiniamo più veicoli.'),
  ('Potete aiutarci a trovare una villa?', 'Possiamo mettervi in contatto con agenzie di affitto di ville della Costa Azzurra; l’affitto si conclude poi direttamente con l’agenzia.'),
 ],
 related=[('/it/autista-privato-saint-tropez/', 'Autista privato Saint-Tropez'), ('/it/nice-airport-antibes-private-transfer/', 'Aeroporto di Nizza – Antibes'),
          ('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/autista-privato-monaco/', 'Autista privato Monaco')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un presupuesto de chófer para mi estancia en una villa en la Costa Azul',
 title='Chófer privado para su villa en la Costa Azul | EPS',
 desc='Chófer privado para su villa de alquiler en la Costa Azul: recogida en el aeropuerto de Niza, trayecto hasta la villa, cenas y salidas durante la estancia.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Chófer privado · Alquiler de villa · Costa Azul',
 h1='Un chófer privado para su villa de alquiler en la Costa Azul',
 intro=('¿Ha alquilado una villa en Saint-Tropez, Ramatuelle, Cap d’Antibes, Mougins o Saint-Jean-Cap-Ferrat? La estancia empieza en el '
        'aeropuerto: Elite Prestige Services, chófer privado de alta gama con base en Cannes, le recibe con su nombre, carga las maletas y le '
        'deja ante la verja de la villa. Durante la semana, el mismo chófer le lleva a cenar, a la playa, al mercado o al puerto, y le '
        'devuelve al aeropuerto el día de la salida.'),
 cta='Organizar los trayectos de mi villa',
 sections=[
  ('Del aeropuerto a la villa', '<p>El chófer sigue la hora real de su vuelo y le espera en la sala de llegadas de la Terminal 1 o 2 del '
   'aeropuerto de Niza Costa Azul, o al pie del avión en Cannes-Mandelieu si llega en vuelo privado. Cuente unos 25 a 35 minutos hasta '
   'Mougins o Saint-Jean-Cap-Ferrat, 20 a 30 minutos hasta Cap d’Antibes y entre 1 h 30 y 2 h hasta el golfo de Saint-Tropez sin tráfico. '
   'Al reservar, indíquenos la dirección exacta, el código de la verja y el contacto de quien le entrega las llaves: muchas villas están '
   'al final de caminos privados sin número, y un chófer que conoce el acceso le evita dar vueltas por las colinas de noche.</p>'),
  ('Las zonas de villas que cubrimos', '<p><strong>Saint-Tropez y Ramatuelle</strong>: villas en las colinas y cerca de las playas de '
   'Pampelonne, carreteras estrechas y muy concurridas en julio y agosto (vea <a href="/es/chofer-privado-saint-tropez/">chófer privado en '
   'Saint-Tropez</a>). <strong>Cap d’Antibes</strong>: grandes fincas frente al mar entre Antibes y Juan-les-Pins. <strong>Mougins</strong>: '
   'villas tranquilas en las alturas de Cannes, a pocos minutos de los restaurantes del casco antiguo (vea '
   '<a href="/es/chofer-privado-cannes/">chófer privado en Cannes</a>). <strong>Saint-Jean-Cap-Ferrat</strong>: la península entre Niza '
   'y Mónaco, con un único acceso por la carretera de la costa.</p>'),
  ('Durante la estancia: cenas, playas, mercados y excursiones', '<p>La gran ventaja de tener chófer cuando se aloja en una villa es no '
   'conducir después de cenar ni buscar aparcamiento en Saint-Tropez o en Cannes en pleno verano. Reserve trayecto a trayecto o quédese con '
   'el chófer media jornada o una jornada entera: club de playa, restaurante, compras, golf, visita a Èze o a Saint-Paul-de-Vence, velada '
   'en Mónaco. La furgoneta lleva hasta 7 personas, práctica para una familia o un grupo de amigos que comparte la casa.</p>'),
  ('Llegadas escalonadas y grupos grandes', '<p>En una villa de vacaciones no todos llegan en el mismo vuelo. Envíenos la lista de llegadas '
   '(nombres, vuelos o trenes, número de maletas): organizamos cada recogida en el aeropuerto o en la estación, y el chófer avisa a la villa '
   'de la hora de llegada. Para un cumpleaños o una cena fuera con muchos invitados, se pueden coordinar varios vehículos según '
   'disponibilidad.</p>'),
  ('¿Aún busca villa? Podemos ponerle en contacto', '<p>Elite Prestige Services trabaja con agencias de alquiler de villas de la Costa '
   'Azul y puede ponerle en contacto con ellas según la zona, el tamaño de la casa y sus fechas. Las condiciones del alquiler (contrato, '
   'fianza, servicios de la casa) se acuerdan directamente con la agencia; nosotros nos encargamos de todos sus desplazamientos. Escríbanos '
   'por WhatsApp con sus fechas y el número de personas.</p>'),
  ('Vehículo', '<p>El vehículo de Elite Prestige Services es un <strong>Mercedes Clase V</strong>: hasta 7 pasajeros, con un maletero de '
   'verdad. Para una pareja o un viaje de negocios, según disponibilidad, puede proponerse una berlina <strong>Business Class</strong> '
   '(Mercedes Clase E / EQE o equivalente) o <strong>First Class</strong> (Clase S / EQS o equivalente). Sillas infantiles bajo petición.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿El chófer nos espera si el vuelo llega con retraso?', 'Sí. Sigue la hora real de aterrizaje gracias al número de vuelo y le espera en la sala de llegadas.'),
  ('La villa no tiene una dirección clara, ¿qué enviamos?', 'La ubicación GPS o el enlace del anuncio, el código de la verja y el teléfono de quien les recibe: el chófer comprueba el acceso con antelación.'),
  ('¿Podemos tener el mismo chófer toda la semana?', 'Sí, según disponibilidad: reserve sus trayectos con antelación o un servicio por media jornada o jornada completa, y mantiene el mismo interlocutor durante toda la estancia.'),
  ('¿Cuántas personas y maletas caben en un vehículo?', 'El Mercedes Clase V lleva hasta 7 pasajeros con su equipaje. Para un grupo mayor o mucho equipaje, coordinamos varios vehículos.'),
  ('¿Pueden ayudarnos a encontrar una villa?', 'Podemos ponerle en contacto con agencias de alquiler de villas de la Costa Azul; el alquiler se cierra después directamente con la agencia.'),
 ],
 related=[('/es/chofer-privado-saint-tropez/', 'Chófer privado Saint-Tropez'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes'),
          ('/es/traslado-aeropuerto-niza-cannes/', 'Aeropuerto de Niza – Cannes'), ('/es/chofer-privado-monaco/', 'Chófer privado Mónaco')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте! Нужен шофёр на время отдыха на вилле на Лазурном Берегу',
 title='Частный шофёр для арендованной виллы, Лазурный Берег | EPS',
 desc='Частный шофёр для вашей виллы на Лазурном Берегу: встреча в аэропорту Ниццы, трансфер до виллы, ужины, пляжи и поездки во время отдыха.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Частный шофёр · Аренда виллы · Лазурный Берег',
 h1='Частный шофёр для вашей виллы на Лазурном Берегу',
 intro=('Вы арендовали виллу в Сен-Тропе, Раматюэле, на мысе Антиб, в Мужене или в Сен-Жан-Кап-Ферра? Отдых начинается в аэропорту: '
        'Elite Prestige Services, частный шофёр премиум-класса из Канн, встречает вас с табличкой с вашим именем, грузит чемоданы и '
        'привозит прямо к воротам виллы. В течение недели тот же шофёр отвезёт вас на ужин, на пляж, на рынок или в порт, а в день отъезда '
        '— обратно в аэропорт.'),
 cta='Заказать трансферы для виллы',
 sections=[
  ('Из аэропорта до виллы', '<p>Шофёр отслеживает фактическое время прилёта и ждёт вас в зале прилёта Терминала 1 или 2 аэропорта '
   'Ницца — Лазурный Берег, а при частном рейсе — у трапа в аэропорту Канны-Манделье. Без пробок дорога занимает около 25–35 минут до '
   'Мужена или Сен-Жан-Кап-Ферра, 20–30 минут до мыса Антиб и примерно 1 ч 30 – 2 ч до залива Сен-Тропе. При бронировании сообщите точный '
   'адрес, код ворот и контакт человека, который передаёт ключи: многие виллы стоят в конце частных дорог без номера, и шофёр, знающий '
   'дорогу, избавит вас от поисков в холмах в темноте.</p>'),
  ('Районы вилл, которые мы обслуживаем', '<p><strong>Сен-Тропе и Раматюэль</strong>: виллы на холмах и у пляжей Пампелон, узкие дороги, '
   'очень загруженные в июле и августе. <strong>Мыс Антиб</strong>: большие поместья у моря между Антибом и Жуан-ле-Пеном. '
   '<strong>Мужен</strong>: тихие виллы на холмах над Каннами, в нескольких минутах от ресторанов старой деревни (см. '
   '<a href="/ru/chastnyj-shofer-kanny/">частный шофёр в Каннах</a>). <strong>Сен-Жан-Кап-Ферра</strong>: полуостров между Ниццей и '
   'Монако с единственным въездом по прибрежной дороге (см. <a href="/ru/chastnyj-shofer-monako/">частный шофёр в Монако</a>).</p>'),
  ('Во время отдыха: ужины, пляжи, рынки и экскурсии', '<p>Главное преимущество шофёра, когда вы живёте на вилле, — не садиться за руль '
   'после ужина и не искать парковку в Сен-Тропе или Каннах в разгар лета. Бронируйте поездки по отдельности или берите шофёра на полдня '
   'или на целый день: пляжный клуб, ресторан, шопинг, гольф, поездка в Эз или Сен-Поль-де-Ванс, вечер в Монако. Минивэн вмещает до '
   '7 человек — удобно для семьи или компании друзей, которые живут в одном доме.</p>'),
  ('Прилёты в разное время и большие компании', '<p>На виллу гости редко прилетают одним рейсом. Пришлите нам список прибытий (имена, '
   'рейсы или поезда, количество багажа): мы организуем каждую встречу в аэропорту или на вокзале, а шофёр предупредит виллу о времени '
   'приезда. Для дня рождения или ужина вне дома с большим числом гостей можно скоординировать несколько автомобилей, если они свободны.</p>'),
  ('Ещё ищете виллу? Мы можем вас познакомить', '<p>Elite Prestige Services работает с агентствами по аренде вилл на Лазурном Берегу и '
   'может связать вас с ними с учётом района, размера дома и ваших дат. Условия аренды (договор, залог, услуги в доме) согласуются напрямую '
   'с агентством, а все поездки берём на себя мы. Напишите нам в WhatsApp, указав даты и количество человек.</p>'),
  ('Автомобиль', '<p>Автомобиль Elite Prestige Services — <strong>Mercedes V-Class</strong>: до 7 пассажиров и вместительный багажник. '
   'Для пары или деловой поездки, при наличии, можно предложить седан <strong>Business Class</strong> (Mercedes E-Class / EQE или аналог) '
   'или <strong>First Class</strong> (S-Class / EQS или аналог). Детские кресла по запросу.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Шофёр подождёт, если рейс задерживается?', 'Да. Он отслеживает фактическое время посадки по номеру рейса и ждёт вас в зале прилёта.'),
  ('У виллы нет точного адреса. Что прислать?', 'Геолокацию или ссылку на объявление, код ворот и номер человека, который вас встречает: шофёр заранее проверит подъезд.'),
  ('Можно ли весь отдых ездить с одним шофёром?', 'Да, при наличии: забронируйте поездки заранее или аренду с водителем на полдня или день, и у вас будет один и тот же контакт на весь отдых.'),
  ('Сколько человек и чемоданов помещается в один автомобиль?', 'Mercedes V-Class вмещает до 7 пассажиров с багажом. Для большой компании или большого количества чемоданов мы координируем несколько автомобилей.'),
  ('Можете помочь найти виллу?', 'Мы можем связать вас с агентствами по аренде вилл на Лазурном Берегу; сама аренда оформляется напрямую с агентством.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'),
          ('/ru/transfer-aeroport-nicca-kanny/', 'Аэропорт Ниццы — Канны'), ('/en/private-chauffeur-saint-tropez/', 'Saint-Tropez (EN)')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想在蔚蓝海岸别墅度假期间预订专车司机',
 title='蔚蓝海岸租住别墅专车司机服务 | EPS',
 desc='为您在蔚蓝海岸租住的别墅提供专车司机：尼斯机场接机，送至别墅门口，度假期间用餐、海滩和出游接送。',
 crumbs=('首页', '首页'),
 eyebrow='专车司机 · 别墅租住 · 蔚蓝海岸',
 h1='为您在蔚蓝海岸租住的别墅配备专车司机',
 intro=('您在圣特罗佩、拉马蒂埃勒、昂蒂布海角、穆然或圣让-卡普费拉租了一栋别墅？假期从机场开始：总部位于戛纳的高端专车服务 '
        'Elite Prestige Services 举着写有您姓名的接机牌迎接您，帮您搬运行李，把您送到别墅门口。度假期间，同一位司机带您去用餐、'
        '去海滩、逛市场或去港口，离开当天再送您回机场。'),
 cta='安排别墅接送',
 sections=[
  ('从机场到别墅', '<p>司机实时跟踪您的航班，在尼斯蔚蓝海岸机场1号或2号航站楼到达大厅等候；若乘私人飞机抵达戛纳-芒德略机场，'
   '则在飞机旁迎接。不堵车时，到穆然或圣让-卡普费拉约25至35分钟，到昂蒂布海角约20至30分钟，到圣特罗佩海湾约1小时30分至2小时。'
   '预订时请提供准确地址、大门密码以及交钥匙人的联系方式：许多别墅位于没有门牌号的私人小路尽头，熟悉路线的司机能让您免于'
   '夜间在山间来回寻找。</p>'),
  ('我们服务的别墅区域', '<p><strong>圣特罗佩和拉马蒂埃勒</strong>：山间及庞普洛纳海滩附近的别墅，道路狭窄，七八月非常拥堵。'
   '<strong>昂蒂布海角</strong>：昂蒂布与瑞昂莱潘之间的海滨庄园。<strong>穆然</strong>：戛纳高处的幽静别墅，距老村餐厅仅几分钟'
   '（参见<a href="/zh/cannes-private-driver/">戛纳专车司机</a>）。<strong>圣让-卡普费拉</strong>：尼斯与摩纳哥之间的半岛，'
   '只有一条沿海道路可以进入（参见<a href="/zh/monaco-private-driver/">摩纳哥专车司机</a>）。</p>'),
  ('度假期间：晚餐、海滩、市场和出游', '<p>住别墅时有专车司机的最大好处是：晚餐后不用自己开车，盛夏时也不必在圣特罗佩或戛纳'
   '找停车位。您可以按单程预订，也可以包车半天或一整天：海滩俱乐部、餐厅、购物、高尔夫、游览埃兹或圣保罗-德旺斯、在摩纳哥'
   '度过一个夜晚。商务车最多可坐7人，适合一家人或同住一栋房子的朋友。</p>'),
  ('分批抵达与多人出行', '<p>度假别墅的客人往往不是乘同一航班到达。请把到达名单发给我们（姓名、航班或火车、行李件数）：'
   '我们安排每一次机场或火车站接送，司机会提前告知别墅到达时间。生日聚会或多人外出用餐时，可视车辆情况协调多辆车。</p>'),
  ('还在找别墅？我们可以为您牵线', '<p>Elite Prestige Services 与蔚蓝海岸的别墅租赁机构合作，可根据区域、房屋大小和您的日期为您'
   '介绍。租赁条件（合同、押金、房屋服务）由您与机构直接商定；我们负责您的全部出行。请通过 WhatsApp 告诉我们日期和人数。</p>'),
  ('车辆', '<p>Elite Prestige Services 的车辆是<strong>奔驰V级</strong>：最多7位乘客，行李空间充足。两人出行或商务出行时，'
   '可视情况安排<strong>Business Class</strong>轿车（奔驰E级 / EQE或同级）或<strong>First Class</strong>（S级 / EQS或同级）。'
   '可按需提供儿童座椅。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('航班延误时司机会等吗？', '会。司机根据航班号跟踪实际降落时间，在到达大厅等候您。'),
  ('别墅没有准确地址，需要提供什么？', '请发送GPS定位或房源链接、大门密码以及接待人的电话：司机会提前确认进出路线。'),
  ('整个假期可以由同一位司机服务吗？', '可以，视司机档期而定：提前预订各段行程，或按半天、全天包车，整个假期都由同一联系人为您服务。'),
  ('一辆车能坐几个人、放几件行李？', '奔驰V级最多可载7位乘客及其行李。人数更多或行李很多时，我们会协调多辆车。'),
  ('你们能帮忙找别墅吗？', '我们可以为您介绍蔚蓝海岸的别墅租赁机构；租赁事宜由您与机构直接办理。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳专车司机'), ('/zh/monaco-private-driver/', '摩纳哥专车司机'),
          ('/zh/nice-airport-cannes-transfer/', '尼斯机场—戛纳接送'), ('/en/private-chauffeur-saint-tropez/', 'Saint-Tropez (EN)')],
),
}
