#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Transfert aéroport Paris-Le Bourget » (nuit du 09/12/2026, priorité 0 e).
Mêmes faits que la version FR (sources : tourisme93.com — 13 km au nord-est de Paris, 7 FBO, ouvert 24 h/24,
restrictions de nuit 22 h 15 – 6 h pour les avions de plus de 5,7 t ; Salon du Bourget à la mi-juin 2027 — siae.fr / sortiraparis.com).
Aucun prix. Chauffeurs partenaires à Paris mentionnés. Liens vers des pages de la même langue, sinon EN.
Usage : python3 scripts/translate_pages.py scripts/translate_le_bourget.py"""

GROUP = {
    'fr': '/transfert-aeroport-le-bourget-paris/',
    'en': '/en/paris-le-bourget-airport-transfer/',
    'it': '/it/autista-privato-aeroporto-le-bourget/',
    'es': '/es/chofer-privado-aeropuerto-le-bourget/',
    'ru': '/ru/chastnyj-shofer-aeroport-le-burzhe/',
    'zh-Hans': '/zh/paris-le-bourget-airport-private-driver/',
}

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/',
 brand=('Autista privato · Costa Azzurra e Parigi', 'Autista privato · Parigi e Costa Azzurra'),
 foot=('Servizio di autista privato con base a Cannes. Transfer da aeroporti, hotel, porti ed eventi in tutta la Costa Azzurra.',
       'Autista privato di alta gamma a Parigi e in Costa Azzurra. Transfer da aeroporti e stazioni, hotel, eventi e servizio a disposizione.'),
 wa='Buongiorno, vorrei un autista all’aeroporto di Parigi-Le Bourget',
 title='Autista privato aeroporto Parigi-Le Bourget | EPS',
 desc='Autista privato all’aeroporto di Parigi-Le Bourget: accoglienza al terminal di aviazione d’affari (FBO), transfer verso Parigi, Roissy o Orly.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Transfer aeroporto · Parigi-Le Bourget',
 h1='Autista privato a Parigi-Le Bourget, l’aeroporto dell’aviazione d’affari',
 intro=('Le Bourget, a circa 13 km a nord-est di Parigi, è l’aeroporto dei jet privati e dei voli d’affari della capitale. '
        'Il vostro autista vi aspetta all’uscita del terminal, o il più vicino possibile all’aereo quando il terminal lo consente, '
        'si occupa dei bagagli e vi accompagna in hotel, in ufficio o a casa. Il prezzo è fisso, per veicolo, e vi viene comunicato prima della prenotazione.'),
 cta='Prenota il mio autista a Le Bourget',
 sections=[
  ('Un’accoglienza sincronizzata con il volo', '<p>Comunicateci la marca di immatricolazione dell’aereo o l’orario d’arrivo previsto: '
   'l’autista segue l’atterraggio e si adatta in caso di anticipo o di ritardo. Alla partenza vi lascia davanti al terminal di aviazione '
   'd’affari, dove le formalità richiedono pochi minuti.</p>'),
  ('Il terminal giusto', '<p>A Le Bourget non c’è un solo terminal: sette società di assistenza (FBO) accolgono i passeggeri, ognuna nel proprio '
   'edificio. Indicateci il nome dell’FBO scelto dalla compagnia o dal pilota: l’autista si presenta direttamente al posto giusto, senza girare '
   'intorno all’aeroporto. Accanto, sulla spianata, si trova il Museo dell’Aria e dello Spazio.</p>'),
  ('Quanto tempo fino al centro di Parigi?', '<p>In genere dai 25 ai 45 minuti secondo l’ora e il traffico, qualcosa in più nelle ore di punta '
   'sull’autostrada A1. Le Bourget è vicino anche a Roissy-Charles-de-Gaulle per una coincidenza con un volo di linea '
   '(vedi <a href="/en/paris-cdg-airport-private-transfer/">transfer CDG</a>, in inglese); Orly si trova invece dall’altra parte di Parigi.</p>'),
  ('Salone dell’aeronautica di Parigi', '<p>Il Salone internazionale dell’aeronautica e dello spazio torna a Le Bourget a metà giugno 2027. '
   'In quei giorni autisti e fasce orarie si esauriscono presto: prenotate con anticipo. Per una delegazione possiamo coordinare più veicoli '
   'tra l’aeroporto, gli hotel e il salone.</p>'),
  ('Chi guida a Parigi?', '<p>A Parigi i vostri trasferimenti sono effettuati da autisti partner selezionati da Elite Prestige Services: '
   'autisti NCC professionisti, documenti verificati, veicoli di alta gamma recenti.</p>'),
  ('Arrivate in jet dalla Costa Azzurra?', '<p>Un volo privato Nizza – Parigi dura circa 1 h 20. Possiamo mettervi in contatto con compagnie '
   'di jet certificate e organizzare i vostri trasferimenti in auto: vedi <a href="/it/jet-privato-elicottero-costa-azzurra/">jet privato ed elicottero</a>. '
   'Arrivate invece in treno? Vedi <a href="/it/autista-privato-gare-de-lyon-parigi/">autista alla Gare de Lyon</a>.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('L’autista può venire sotto l’aereo a Le Bourget?', 'Dipende dal terminal e dalle regole dell’aeroporto; altrimenti vi aspetta all’uscita del terminal di aviazione d’affari.'),
  ('Quanto costa un transfer Le Bourget – Parigi?', 'Il prezzo è fisso e per veicolo: vi viene comunicato prima della prenotazione.'),
  ('Fate anche Le Bourget – Orly o Le Bourget – Roissy?', 'Sì, per una coincidenza tra due aeroporti parigini, con i bagagli.'),
  ('Si possono prenotare più veicoli?', 'Sì, per un gruppo o una delegazione, in particolare durante il Salone di Le Bourget.'),
  ('Si può atterrare a Le Bourget di sera tardi?', 'L’aeroporto è aperto 24 ore su 24, ma i jet (aerei di oltre 5,7 tonnellate) hanno restrizioni notturne tra le 22:15 e le 6:00. L’autista è prenotato sull’orario reale di arrivo.'),
 ],
 related=[('/it/autista-privato-gare-de-lyon-parigi/', 'Autista Gare de Lyon'), ('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/it/autista-privato-nizza/', 'Autista privato Nizza')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/',
 brand=('Chófer privado · Costa Azul y París', 'Chófer privado · París y Costa Azul'),
 foot=('Chófer privado con base en Cannes. Traslados de aeropuertos, hoteles, puertos y eventos en toda la Costa Azul.',
       'Chófer privado de alta gama en París y en la Costa Azul. Traslados de aeropuertos y estaciones, hoteles, eventos y servicio por horas.'),
 wa='Hola, quisiera un chófer en el aeropuerto de París-Le Bourget',
 title='Chófer privado aeropuerto París-Le Bourget | EPS',
 desc='Chófer privado en el aeropuerto de París-Le Bourget: recogida en la terminal de aviación de negocios (FBO), traslado a París, Roissy u Orly.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Traslado aeropuerto · París-Le Bourget',
 h1='Chófer privado en París-Le Bourget, el aeropuerto de la aviación de negocios',
 intro=('Le Bourget, a unos 13 km al noreste de París, es el aeropuerto de los jets privados y los vuelos de negocios de la capital. '
        'Su chófer le espera a la salida de la terminal, o lo más cerca posible del avión cuando la terminal lo permite, se ocupa del '
        'equipaje y le lleva a su hotel, su oficina o su domicilio. El precio es fijo, por vehículo, y se le confirma antes de reservar.'),
 cta='Reservar mi chófer en Le Bourget',
 sections=[
  ('Una recogida sincronizada con su vuelo', '<p>Indíquenos la matrícula del avión o la hora de llegada prevista: el chófer sigue el '
   'aterrizaje y se adapta si llega antes o después. A la salida, le deja frente a la terminal de aviación de negocios, donde los trámites '
   'solo llevan unos minutos.</p>'),
  ('La terminal correcta', '<p>Le Bourget no tiene una sola terminal: siete empresas de asistencia (FBO) reciben a los pasajeros, cada una en '
   'su propio edificio. Díganos el nombre del FBO elegido por su compañía o su piloto y el chófer irá directamente al lugar correcto, sin dar '
   'vueltas por el aeropuerto. Justo al lado, en la explanada, se encuentra el Museo del Aire y del Espacio.</p>'),
  ('¿Cuánto se tarda hasta el centro de París?', '<p>Normalmente entre 25 y 45 minutos según la hora y el tráfico, algo más en hora punta '
   'por la autopista A1. Le Bourget también está cerca de Roissy-Charles-de-Gaulle para enlazar con un vuelo comercial '
   '(vea <a href="/en/paris-cdg-airport-private-transfer/">traslado CDG</a>, en inglés); Orly queda al otro lado de París.</p>'),
  ('Salón de la Aeronáutica de París', '<p>El Salón Internacional de la Aeronáutica y del Espacio vuelve a Le Bourget a mediados de junio de 2027. '
   'Esos días los chóferes y las franjas horarias se agotan pronto: reserve con antelación. Para una delegación podemos coordinar varios '
   'vehículos entre el aeropuerto, los hoteles y el salón.</p>'),
  ('¿Quién conduce en París?', '<p>En París, sus traslados los realizan chóferes asociados seleccionados por Elite Prestige Services: '
   'conductores VTC profesionales, documentos verificados y vehículos de alta gama recientes.</p>'),
  ('¿Llega en jet desde la Costa Azul?', '<p>Un vuelo privado Niza – París dura alrededor de 1 h 20. Podemos ponerle en contacto con compañías '
   'de jets certificadas y organizar sus trayectos en coche: vea <a href="/es/jet-privado-helicoptero-costa-azul/">jet privado y helicóptero</a>. '
   '¿Llega en tren? Vea <a href="/es/chofer-privado-gare-de-lyon-paris/">chófer en la Gare de Lyon</a>.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Puede el chófer esperarme al pie del avión en Le Bourget?', 'Depende de la terminal y de las normas del aeropuerto; si no, le espera a la salida de la terminal de aviación de negocios.'),
  ('¿Cuánto cuesta un traslado Le Bourget – París?', 'El precio es fijo y por vehículo: se le comunica antes de reservar.'),
  ('¿Hacen Le Bourget – Orly o Le Bourget – Roissy?', 'Sí, para enlazar entre dos aeropuertos de París, con su equipaje.'),
  ('¿Se pueden reservar varios vehículos?', 'Sí, para un grupo o una delegación, sobre todo durante el Salón de Le Bourget.'),
  ('¿Se puede aterrizar en Le Bourget por la noche?', 'El aeropuerto abre las 24 horas, pero los jets (aviones de más de 5,7 toneladas) tienen restricciones nocturnas entre las 22:15 y las 6:00. El chófer se reserva según la hora real de llegada.'),
 ],
 related=[('/es/chofer-privado-gare-de-lyon-paris/', 'Chófer Gare de Lyon'), ('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/es/chofer-privado-niza/', 'Chófer privado Niza')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/',
 brand=('Частный шофёр · Лазурный Берег и Париж', 'Частный шофёр · Париж и Лазурный Берег'),
 foot=('Частный шофёр из Канн. Трансферы из аэропорта, отелей, портов и на мероприятия по всему Лазурному Берегу.',
       'Частный шофёр премиум-класса в Париже и на Лазурном Берегу. Трансферы из аэропортов и вокзалов, отели, мероприятия, аренда с водителем.'),
 wa='Здравствуйте! Нужен шофёр в аэропорту Париж — Ле Бурже',
 title='Частный шофёр в аэропорту Париж — Ле Бурже | EPS',
 desc='Частный шофёр в аэропорту Ле Бурже: встреча у терминала деловой авиации (FBO), трансфер в Париж, Шарль-де-Голль или Орли.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Трансфер из аэропорта · Париж — Ле Бурже',
 h1='Частный шофёр в Ле Бурже — аэропорту деловой авиации Парижа',
 intro=('Ле Бурже находится примерно в 13 км к северо-востоку от Парижа: именно сюда прилетают частные самолёты и бизнес-джеты. '
        'Шофёр ждёт вас у выхода из терминала или как можно ближе к самолёту, если это позволяет терминал, берёт багаж и везёт '
        'в отель, офис или домой. Цена фиксированная, за автомобиль, и сообщается до бронирования.'),
 cta='Заказать шофёра в Ле Бурже',
 sections=[
  ('Встреча по времени вашего рейса', '<p>Сообщите бортовой номер самолёта или ожидаемое время прилёта: шофёр следит за посадкой и подстраивается, '
   'если вы прилетаете раньше или позже. При вылете он высадит вас прямо у терминала деловой авиации, где формальности занимают всего несколько минут.</p>'),
  ('Нужный терминал', '<p>В Ле Бурже не один терминал: пассажиров принимают семь компаний наземного обслуживания (FBO), у каждой своё здание. '
   'Сообщите название FBO, выбранного авиакомпанией или пилотом, и шофёр приедет сразу туда, без лишних кругов по аэропорту. '
   'Рядом, на площади аэропорта, находится Музей авиации и космонавтики.</p>'),
  ('Сколько ехать до центра Парижа?', '<p>Обычно от 25 до 45 минут в зависимости от времени и трафика, в час пик по трассе A1 немного дольше. '
   'Ле Бурже находится недалеко и от аэропорта Шарль-де-Голль, если нужна пересадка на регулярный рейс '
   '(см. <a href="/en/paris-cdg-airport-private-transfer/">трансфер CDG</a>, на английском); Орли — на другой стороне Парижа.</p>'),
  ('Парижский авиасалон', '<p>Международный авиационно-космический салон вернётся в Ле Бурже в середине июня 2027 года. В эти дни свободные '
   'шофёры и время быстро заканчиваются: бронируйте заранее. Для делегации мы можем согласовать несколько автомобилей между аэропортом, '
   'отелями и салоном.</p>'),
  ('Кто возит в Париже?', '<p>В Париже поездки выполняют партнёрские шофёры, отобранные Elite Prestige Services: профессиональные водители '
   'с лицензией VTC, проверенные документы, новые автомобили премиум-класса.</p>'),
  ('Летите на джете с Лазурного Берега?', '<p>Частный рейс Ницца — Париж длится около 1 ч 20 мин. Мы можем связать вас с сертифицированными '
   'авиакомпаниями и организовать поездки на автомобиле: см. <a href="/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/">частный самолёт и вертолёт</a>. '
   'Приезжаете поездом? См. <a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">шофёр на Лионском вокзале</a>.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Может ли шофёр подъехать к самолёту в Ле Бурже?', 'Это зависит от терминала и правил аэропорта; в остальных случаях шофёр ждёт у выхода из терминала деловой авиации.'),
  ('Сколько стоит трансфер Ле Бурже — Париж?', 'Цена фиксированная и за автомобиль: вы узнаёте её до бронирования.'),
  ('Возите ли вы из Ле Бурже в Орли или в Шарль-де-Голль?', 'Да, для пересадки между двумя аэропортами Парижа, вместе с багажом.'),
  ('Можно ли заказать несколько автомобилей?', 'Да, для группы или делегации, особенно во время авиасалона в Ле Бурже.'),
  ('Можно ли прилететь в Ле Бурже поздно вечером?', 'Аэропорт работает круглосуточно, но для джетов (самолётов тяжелее 5,7 т) действуют ночные ограничения с 22:15 до 6:00. Шофёр бронируется на фактическое время прилёта.'),
 ],
 related=[('/ru/chastnyj-shofer-gare-de-lyon-parizh/', 'Шофёр на Лионском вокзале'), ('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/',
 brand=('专车司机 · 蔚蓝海岸和巴黎', '专车司机 · 巴黎和蔚蓝海岸'),
 foot=('总部位于戛纳的专车司机服务。提供蔚蓝海岸全境的机场、酒店、港口及活动接送。',
       '巴黎及蔚蓝海岸高端专车司机服务。提供机场和火车站接送、酒店、活动及包车服务。'),
 wa='您好，我需要在巴黎勒布尔歇机场预订专车司机',
 title='巴黎勒布尔歇机场专车司机：公务航空接送 | EPS',
 desc='巴黎勒布尔歇机场（Le Bourget）专车司机：在公务航空候机楼（FBO）接机，前往巴黎市区、戴高乐机场或奥利机场。',
 crumbs=('首页', '首页'),
 eyebrow='机场接送 · 巴黎勒布尔歇',
 h1='巴黎勒布尔歇机场专车司机：公务航空候机楼接送',
 intro=('勒布尔歇机场位于巴黎东北约13公里，是巴黎私人飞机和公务航班的专用机场。司机在候机楼出口等候，'
        '候机楼允许时也可尽量靠近飞机，为您搬运行李，送您前往酒店、办公室或住所。价格固定，按车计算，预订前即告知。'),
 cta='预订勒布尔歇机场司机',
 sections=[
  ('根据航班时间接机', '<p>请提供飞机注册号或预计到达时间：司机会跟踪落地时间，航班提前或延误都会相应调整。'
   '送机时，司机直接送您到公务航空候机楼门前，手续只需几分钟。</p>'),
  ('找到正确的候机楼', '<p>勒布尔歇机场不止一座候机楼：共有七家地面服务公司（FBO）接待旅客，各有独立的楼宇。'
   '请告诉我们航空公司或机长选择的FBO名称，司机会直接前往正确地点，无需绕机场寻找。机场广场旁边就是航空航天博物馆。</p>'),
  ('到巴黎市中心需要多久？', '<p>根据时段和交通情况，一般需要25至45分钟，A1高速公路高峰时段会更久一些。'
   '勒布尔歇离戴高乐机场也很近，方便转乘国际航班（参见英文页面 <a href="/en/paris-cdg-airport-private-transfer/">CDG接送</a>）；奥利机场则在巴黎另一侧。</p>'),
  ('巴黎航空航天展', '<p>巴黎国际航空航天展将于2027年6月中旬回到勒布尔歇。展会期间司机和时段很快约满，请提前预订。'
   '对于代表团，我们可以在机场、酒店和展会之间协调多辆车。</p>'),
  ('在巴黎由谁驾驶？', '<p>在巴黎，您的行程由 Elite Prestige Services 精选的合作司机提供：持证专业司机，证件经过核验，车辆为较新的高端车型。</p>'),
  ('从蔚蓝海岸乘私人飞机前来？', '<p>尼斯至巴黎的私人航班约1小时20分钟。我们可以为您联系经过认证的航空公司，并安排您的用车：'
   '参见 <a href="/zh/french-riviera-private-jet-helicopter/">私人飞机和直升机</a>。乘火车前来？参见 <a href="/zh/paris-gare-de-lyon-private-driver/">里昂火车站专车司机</a>。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('司机可以在勒布尔歇的飞机旁接机吗？', '这取决于候机楼和机场规定；否则司机会在公务航空候机楼出口等候。'),
  ('勒布尔歇到巴黎市区的接送费用是多少？', '价格固定，按车计算，预订前即告知。'),
  ('可以从勒布尔歇前往奥利或戴高乐机场吗？', '可以，适合在巴黎两个机场之间转机，行李一并运送。'),
  ('可以预订多辆车吗？', '可以，适合团队或代表团，特别是在巴黎航空航天展期间。'),
  ('晚上可以在勒布尔歇降落吗？', '机场24小时开放，但喷气式飞机（重量超过5.7吨）在22:15至6:00之间受夜间限制。司机按实际到达时间预订。'),
 ],
 related=[('/zh/paris-gare-de-lyon-private-driver/', '里昂火车站专车司机'), ('/zh/french-riviera-private-jet-helicopter/', '私人飞机和直升机'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
),
}
