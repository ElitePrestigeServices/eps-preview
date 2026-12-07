#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Transferts d'équipages de yachts » (nuit du 07/12/2026, priorité 0 b).
Mêmes faits que la version FR (scripts/pages_2026_12_07.py ; Port Vauban : ypicrew.com ; chantiers : monacomarine.com). Aucun prix.
Usage : python3 scripts/translate_pages.py scripts/translate_equipages.py"""

GROUP = {
    'fr': '/transfert-equipage-yacht-cote-dazur/',
    'en': '/en/yacht-crew-transfers-french-riviera/',
    'it': '/it/autista-privato-equipaggi-yacht/',
    'es': '/es/chofer-privado-tripulaciones-yate/',
    'ru': '/ru/chastnyj-shofer-ekipazhi-yakht/',
    'zh-Hans': '/zh/yacht-crew-private-driver/',
}

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un preventivo per il transfer di un equipaggio di yacht',
 title='Transfer per equipaggi di yacht in Costa Azzurra | EPS',
 desc='Transfer per equipaggi di yacht: cambi equipaggio, comandanti e tecnici tra aeroporto di Nizza, stazioni, porti e cantieri di Antibes, Cannes e Monaco.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Yachting · Transfer equipaggi · Costa Azzurra',
 h1='Transfer per equipaggi di yacht in Costa Azzurra',
 intro=('Cambio equipaggio, un comandante che sale a bordo, un tecnico atteso in cantiere, un ingegnere che riparte la sera stessa: Elite '
        'Prestige Services, autista privato con base a Cannes, si occupa dei trasferimenti degli equipaggi tra l’aeroporto di Nizza, le '
        'stazioni e i porti e cantieri della Riviera, da Cannes a Monaco. Un van da 7 posti con spazio per le sacche, un autista che conosce '
        'le banchine e una fattura intestata allo yacht o all’agente.'),
 cta='Organizzare un transfer equipaggio',
 sections=[
  ('Cambi equipaggio all’aeroporto di Nizza', '<p>I membri dell’equipaggio arrivano spesso a piccoli gruppi, su voli diversi, con grandi '
   'borsoni. Inviateci la lista (nomi, numeri di volo, numero di bagagli): l’autista segue ogni volo, aspetta nella sala arrivi del '
   'Terminal 1 o 2 con il nome dello yacht sul cartello e raggruppa gli arrivi quando possibile. Dall’aeroporto contate circa 20-30 minuti '
   'fino ad Antibes, 35 minuti fino a Cannes e 30 minuti fino a Monaco senza traffico. Le partenze funzionano allo stesso modo: presa in '
   'carico alla barca, arrivo al terminal con un margine adatto alla stagione.</p>'),
  ('Porti e cantieri serviti', '<p><strong>Antibes, Port Vauban</strong>: circa 1 500 posti barca e una banchina dedicata ai grandi yacht '
   '(fino a 140 m), con un cantiere di riparazione all’interno del porto. <strong>Golfe-Juan</strong> e <strong>Cannes</strong> (Vieux-Port, '
   'Port Pierre Canto). <strong>Villefranche-sur-Mer</strong> e <strong>Beaulieu-sur-Mer</strong>, tra Nizza e Monaco. <strong>Monaco</strong>: '
   'Port Hercule e Fontvieille. Serviamo anche i cantieri di Saint-Laurent-du-Var, a pochi minuti dall’aeroporto, e organizziamo i tragitti '
   'più lunghi verso i cantieri a ovest, fino a Saint-Tropez o La Ciotat. Indicate il nome dello yacht, l’ormeggio o la zona del cantiere e '
   'un contatto a bordo: l’accesso ai cantieri è controllato e il punto d’incontro si concorda in anticipo.</p>'),
  ('L’inverno, la stagione dei cantieri', '<p>Quando finisce la stagione delle crociere, molti yacht restano in banchina o entrano in '
   'cantiere per la manutenzione e i lavori di refit, che durano diverse settimane, a volte mesi. È il periodo dei cambi equipaggio, dei '
   'va e vieni tra barca, cantiere e aeroporto e dei tecnici che arrivano per pochi giorni. Effettuiamo questi trasferimenti tutto l’anno, '
   '24 ore su 24 su prenotazione, anche per un volo all’alba o un arrivo a tarda sera.</p>'),
  ('Comandanti, ingegneri e tecnici', '<p>Un comandante che prende il comando, un ingegnere chiamato per un guasto, un perito o un '
   'fornitore che visita più cantieri nella stessa giornata: l’autista può restare a disposizione e collegare le tappe (porto, cantiere, '
   'ufficio dell’agente, hotel). Per un equipaggio che alloggia a terra durante i lavori organizziamo anche i tragitti quotidiani tra '
   'l’alloggio e il cantiere.</p>'),
  ('Bagagli, attrezzatura e fatturazione', '<p>Il <strong>Mercedes Classe V</strong> porta fino a 7 persone con le loro sacche; per un '
   'equipaggio più numeroso o molta attrezzatura si possono coordinare più veicoli secondo disponibilità. La fattura è intestata allo yacht, '
   'alla società di gestione o all’agente, con l’elenco dei tragitti e dei passeggeri per la contabilità di bordo.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Potete prendere più membri dell’equipaggio arrivati con voli diversi?', 'Sì. Inviateci la lista dei voli: organizziamo uno o più passaggi in aeroporto e raggruppiamo gli arrivi vicini quando possibile.'),
  ('L’autista può entrare nel cantiere?', 'Dipende dalle regole di accesso del cantiere. Dateci un contatto a bordo o in cantiere: concordiamo in anticipo il punto di arrivo, all’ingresso o il più vicino possibile alla barca.'),
  ('La fattura può essere intestata allo yacht o all’agente?', 'Sì, la fattura è intestata allo yacht, alla sua società di gestione o all’agente, con il dettaglio dei tragitti.'),
  ('Fate transfer la mattina presto o la sera tardi?', 'Sì, 24 ore su 24 e 7 giorni su 7 su prenotazione, cosa frequente per i cambi equipaggio.'),
  ('Quante sacche entrano nel van?', 'Il Mercedes Classe V porta fino a 7 passeggeri con i bagagli. Se l’equipaggio viaggia con molta attrezzatura, avvisateci per prevedere un secondo veicolo.'),
 ],
 related=[('/it/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show'), ('/it/nice-airport-antibes-private-transfer/', 'Aeroporto di Nizza – Antibes'),
          ('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/autista-privato-monaco/', 'Autista privato Monaco')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un presupuesto para el traslado de una tripulación de yate',
 title='Traslados de tripulaciones de yates en la Costa Azul | EPS',
 desc='Traslados de tripulaciones de yates: relevos, capitanes y técnicos entre aeropuerto de Niza, estaciones, puertos y astilleros de Antibes, Cannes y Mónaco.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Yachting · Traslados de tripulaciones · Costa Azul',
 h1='Traslados de tripulaciones de yates en la Costa Azul',
 intro=('Relevo de tripulación, un capitán que embarca, un técnico esperado en el astillero, un ingeniero que se marcha esa misma noche: '
        'Elite Prestige Services, chófer privado con base en Cannes, traslada a las tripulaciones de yates entre el aeropuerto de Niza, las '
        'estaciones y los puertos y astilleros de la Riviera, de Cannes a Mónaco. Una furgoneta de 7 plazas con sitio para las bolsas, un '
        'chófer que conoce los muelles y una factura a nombre del yate o del agente.'),
 cta='Organizar un traslado de tripulación',
 sections=[
  ('Relevos de tripulación en el aeropuerto de Niza', '<p>Los tripulantes suelen llegar en grupos pequeños, en vuelos distintos y con '
   'bolsas grandes. Envíenos la lista (nombres, números de vuelo, número de bultos): el chófer sigue cada vuelo, espera en la sala de '
   'llegadas de la Terminal 1 o 2 con el nombre del yate en el cartel y agrupa las llegadas cuando es posible. Desde el aeropuerto, cuente '
   'unos 20 a 30 minutos hasta Antibes, 35 minutos hasta Cannes y 30 minutos hasta Mónaco sin tráfico. Las salidas funcionan igual: '
   'recogida en el barco y llegada a la terminal con un margen adaptado a la temporada.</p>'),
  ('Puertos y astilleros', '<p><strong>Antibes, Port Vauban</strong>: unos 1 500 amarres y un muelle reservado a los grandes yates (hasta '
   '140 m), con un astillero de reparación dentro del puerto. <strong>Golfe-Juan</strong> y <strong>Cannes</strong> (Vieux-Port, Port Pierre '
   'Canto). <strong>Villefranche-sur-Mer</strong> y <strong>Beaulieu-sur-Mer</strong>, entre Niza y Mónaco. <strong>Mónaco</strong>: Port '
   'Hercule y Fontvieille. También cubrimos los astilleros de Saint-Laurent-du-Var, a pocos minutos del aeropuerto, y organizamos trayectos '
   'más largos hacia los astilleros del oeste, hasta Saint-Tropez o La Ciotat. Indíquenos el nombre del yate, el amarre o la zona del '
   'astillero y un contacto a bordo: el acceso a los astilleros está controlado y el punto de encuentro se acuerda con antelación.</p>'),
  ('El invierno, temporada de astilleros', '<p>Cuando termina la temporada de chárter, muchos yates se quedan amarrados o entran en el '
   'astillero para mantenimiento y trabajos de refit que duran varias semanas, a veces meses. Es la época de los relevos de tripulación, '
   'de las idas y venidas entre barco, astillero y aeropuerto, y de los técnicos que vienen unos días. Hacemos estos traslados todo el año, '
   '24 horas al día con reserva, también para un vuelo de madrugada o una llegada tardía.</p>'),
  ('Capitanes, ingenieros y técnicos', '<p>Un capitán que toma el mando, un ingeniero llamado por una avería, un perito o un proveedor que '
   'recorre varios astilleros en un día: el chófer puede quedarse a disposición y encadenar las paradas (puerto, astillero, oficina del '
   'agente, hotel). Para una tripulación alojada en tierra durante las obras, organizamos también los trayectos diarios entre el alojamiento '
   'y el astillero.</p>'),
  ('Equipaje, material y facturación', '<p>El <strong>Mercedes Clase V</strong> lleva hasta 7 personas con sus bolsas; para una tripulación '
   'más numerosa o mucho material, se pueden coordinar varios vehículos según disponibilidad. La factura se emite a nombre del yate, de su '
   'empresa de gestión o del agente, con la lista de trayectos y pasajeros para la contabilidad de a bordo.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Pueden recoger a varios tripulantes que llegan en vuelos distintos?', 'Sí. Envíenos la lista de vuelos: organizamos uno o varios pasos por el aeropuerto y agrupamos las llegadas cercanas cuando es posible.'),
  ('¿Puede el chófer entrar en el astillero?', 'Depende de las normas de acceso del astillero. Denos un contacto a bordo o en el astillero y acordamos de antemano el punto de llegada, en la entrada o lo más cerca posible del barco.'),
  ('¿La factura puede ir a nombre del yate o del agente?', 'Sí, la factura se emite a nombre del yate, de su empresa de gestión o del agente, con el detalle de los trayectos.'),
  ('¿Hacen traslados de madrugada o a última hora?', 'Sí, 24 horas al día, 7 días a la semana con reserva, algo habitual en los relevos de tripulación.'),
  ('¿Cuántas bolsas caben en la furgoneta?', 'El Mercedes Clase V lleva hasta 7 pasajeros con su equipaje. Si la tripulación viaja con mucho material, avísenos para prever un segundo vehículo.'),
 ],
 related=[('/es/chofer-privado-cannes/', 'Chófer privado Cannes'), ('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'),
          ('/es/chofer-privado-niza/', 'Chófer privado Niza'), ('/en/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show (EN)')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте! Нужен трансфер для экипажа яхты',
 title='Трансферы экипажей яхт на Лазурном Берегу | EPS',
 desc='Трансферы экипажей яхт: смена экипажа, капитаны и техники между аэропортом Ниццы, вокзалами, портами и верфями Антиба, Канн и Монако.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Яхтинг · Трансферы экипажей · Лазурный Берег',
 h1='Трансферы экипажей яхт на Лазурном Берегу',
 intro=('Смена экипажа, капитан, который поднимается на борт, техник, которого ждут на верфи, инженер, улетающий в тот же вечер: Elite '
        'Prestige Services, частный шофёр из Канн, перевозит экипажи яхт между аэропортом Ниццы, вокзалами, портами и верфями Ривьеры — '
        'от Канн до Монако. Минивэн на 7 мест с местом для сумок, водитель, который знает причалы, и счёт на имя яхты или агента.'),
 cta='Заказать трансфер экипажа',
 sections=[
  ('Смена экипажа в аэропорту Ниццы', '<p>Члены экипажа часто прилетают небольшими группами, разными рейсами и с большими сумками. '
   'Пришлите нам список (имена, номера рейсов, количество багажа): водитель отслеживает каждый рейс, ждёт в зале прилёта Терминала 1 или 2 '
   'с табличкой с названием яхты и по возможности объединяет прибытия. Без пробок из аэропорта около 20–30 минут до Антиба, 35 минут до '
   'Канн и 30 минут до Монако. Вылеты организуются так же: забираем у яхты и привозим в терминал с запасом времени по сезону.</p>'),
  ('Порты и верфи', '<p><strong>Антиб, Port Vauban</strong>: около 1 500 мест и отдельный причал для больших яхт (до 140 м), с ремонтной '
   'верфью прямо в порту. <strong>Гольф-Жуан</strong> и <strong>Канны</strong> (Старый порт, Port Pierre Canto). <strong>Вильфранш-сюр-Мер</strong> '
   'и <strong>Больё-сюр-Мер</strong> между Ниццей и Монако. <strong>Монако</strong>: порт Эркюль и Фонвьей. Мы также обслуживаем верфи '
   'Сен-Лоран-дю-Вара в нескольких минутах от аэропорта и организуем более дальние поездки к верфям на западе — до Сен-Тропе или Ла-Сьота. '
   'Укажите название яхты, место стоянки или зону верфи и контакт на борту: доступ на верфи контролируется, место встречи согласуется '
   'заранее.</p>'),
  ('Зима — сезон верфей', '<p>Когда чартерный сезон заканчивается, многие яхты стоят у причала или уходят на верфь на обслуживание и '
   'рефит, который длится несколько недель, иногда месяцев. Это время смен экипажа, поездок между яхтой, верфью и аэропортом и техников, '
   'приезжающих на несколько дней. Мы выполняем такие трансферы круглый год, круглосуточно по предварительному заказу, в том числе к '
   'раннему рейсу или при позднем прилёте.</p>'),
  ('Капитаны, инженеры и техники', '<p>Капитан, принимающий командование, инженер, вызванный из-за поломки, сюрвейер или поставщик, '
   'объезжающий несколько верфей за день: водитель может оставаться в вашем распоряжении и связывать все точки маршрута (порт, верфь, офис '
   'агента, отель). Для экипажа, живущего на берегу во время работ, мы организуем и ежедневные поездки между жильём и верфью.</p>'),
  ('Багаж, снаряжение и счета', '<p><strong>Mercedes V-Class</strong> вмещает до 7 человек с сумками; для большого экипажа или большого '
   'объёма снаряжения можно скоординировать несколько автомобилей, если они свободны. Счёт выставляется на яхту, управляющую компанию или '
   'агента, со списком поездок и пассажиров для бухгалтерии судна.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Можете забрать нескольких членов экипажа с разных рейсов?', 'Да. Пришлите список рейсов: мы организуем одну или несколько поездок в аэропорт и по возможности объединяем близкие по времени прибытия.'),
  ('Может ли водитель заехать на территорию верфи?', 'Это зависит от правил доступа верфи. Дайте нам контакт на борту или на верфи, и мы заранее согласуем место высадки — у входа или как можно ближе к яхте.'),
  ('Можно ли выставить счёт на яхту или агента?', 'Да, счёт выставляется на яхту, её управляющую компанию или агента, с подробным списком поездок.'),
  ('Вы работаете рано утром и поздно вечером?', 'Да, круглосуточно и без выходных по предварительному заказу — для смен экипажа это обычное дело.'),
  ('Сколько сумок помещается в минивэн?', 'Mercedes V-Class вмещает до 7 пассажиров с багажом. Если у экипажа много снаряжения, предупредите нас, и мы добавим второй автомобиль.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'),
          ('/ru/transfer-aeroport-nicca-monako/', 'Аэропорт Ниццы — Монако'), ('/en/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show (EN)')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想预订游艇船员接送服务',
 title='蔚蓝海岸游艇船员接送服务 | EPS',
 desc='游艇船员接送：船员轮换、船长和技术人员往返尼斯机场、火车站以及昂蒂布、戛纳、摩纳哥的港口和船厂。',
 crumbs=('首页', '首页'),
 eyebrow='游艇 · 船员接送 · 蔚蓝海岸',
 h1='蔚蓝海岸游艇船员接送',
 intro=('船员轮换、船长登船、技术人员赶往船厂、工程师当晚就要离开：总部位于戛纳的专车服务 Elite Prestige Services 负责在尼斯机场、'
        '火车站与里维埃拉各港口和船厂之间接送游艇船员，从戛纳到摩纳哥。7座商务车可放下船员行李袋，司机熟悉各个码头，发票可开给'
        '游艇或代理。'),
 cta='预订船员接送',
 sections=[
  ('尼斯机场的船员轮换', '<p>船员常常分成几小批、乘不同航班抵达，并带着大行李袋。请把名单发给我们（姓名、航班号、行李件数）：'
   '司机跟踪每个航班，在1号或2号航站楼到达大厅举着写有游艇名称的牌子等候，并尽可能合并相近的到达。不堵车时，从机场到昂蒂布'
   '约20至30分钟，到戛纳约35分钟，到摩纳哥约30分钟。离船同样安排：在船边接人，按季节预留充足时间送到航站楼。</p>'),
  ('服务的港口和船厂', '<p><strong>昂蒂布沃邦港（Port Vauban）</strong>：约1500个泊位，设有大型游艇专用码头（最长140米），港内'
   '还有维修船厂。<strong>瑞昂湾（Golfe-Juan）</strong>和<strong>戛纳</strong>（老港、Pierre Canto港）。尼斯与摩纳哥之间的'
   '<strong>滨海自由城</strong>和<strong>滨海博利厄</strong>。<strong>摩纳哥</strong>：赫拉克勒斯港和芳特维耶港。我们也前往距机场'
   '几分钟的滨海圣洛朗船厂，并安排去往西部船厂的长途接送，最远可至圣特罗佩或拉西奥塔。请告诉我们游艇名称、泊位或船厂区域及'
   '船上联系人：船厂出入受控，会合地点需提前约定。</p>'),
  ('冬季是船厂季', '<p>包租季结束后，许多游艇停靠码头或进入船厂进行保养和翻新（refit），工期往往长达数周甚至数月。这正是船员'
   '轮换、在游艇、船厂和机场之间往返以及技术人员短期到访最多的时候。我们全年提供此类接送，提前预订即可24小时服务，清晨航班'
   '或深夜到达也不例外。</p>'),
  ('船长、工程师和技术人员', '<p>前来接任的船长、因故障被紧急召来的工程师、一天内走访多个船厂的验船师或供应商：司机可包车'
   '随行，依次前往港口、船厂、代理办公室和酒店。若船员在施工期间住在岸上，我们也可安排住处与船厂之间的每日往返。</p>'),
  ('行李、设备与发票', '<p><strong>奔驰V级</strong>最多可载7人及其行李袋；船员较多或设备较多时，可视车辆情况协调多辆车。'
   '发票可开给游艇、游艇管理公司或代理，并附每段行程和乘客清单，方便船上记账。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('能否接送乘不同航班到达的多名船员？', '可以。请发送航班清单：我们安排一次或多次机场接送，并尽可能合并时间相近的到达。'),
  ('司机能开进船厂吗？', '取决于船厂的出入规定。请提供船上或船厂的联系人，我们会提前约定下车地点，在门口或尽量靠近游艇。'),
  ('发票可以开给游艇或代理吗？', '可以，发票可开给游艇、其管理公司或代理，并列明每段行程。'),
  ('清晨或深夜也能接送吗？', '可以，提前预订即可全天24小时、每周7天服务，这在船员轮换中很常见。'),
  ('商务车能放多少行李袋？', '奔驰V级最多可载7位乘客及其行李。若船员携带大量设备，请提前告知，我们会加派第二辆车。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳专车司机'), ('/zh/monaco-private-driver/', '摩纳哥专车司机'),
          ('/zh/nice-airport-monaco-transfer/', '尼斯机场—摩纳哥接送'), ('/en/monaco-yacht-show-private-chauffeur/', 'Monaco Yacht Show (EN)')],
),
}
