#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé et sécurité privée » (nuit du 08/12/2026, priorité 0 c).
Mêmes faits que la version FR (scripts/pages_2026_12_08.py) : EPS ne fait pas de sécurité, le chauffeur conduit ; mise en relation
avec des sociétés de protection rapprochée agréées CNAPS. Aucun prix, aucun nom de partenaire, aucune promesse de protéger.
Usage : python3 scripts/translate_pages.py scripts/translate_securite.py"""

GROUP = {
    'fr': '/chauffeur-prive-securite-privee-cote-dazur/',
    'en': '/en/private-chauffeur-close-protection-french-riviera/',
    'it': '/it/autista-privato-sicurezza-privata/',
    'es': '/es/chofer-privado-seguridad-privada/',
    'ru': '/ru/chastnyj-shofer-i-okhrana/',
    'zh-Hans': '/zh/private-driver-close-protection/',
}

T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei organizzare un tragitto discreto con autista (sicurezza privata)',
 title='Autista privato e sicurezza privata, Costa Azzurra | EPS',
 desc='Autista privato discreto in Costa Azzurra, in contatto con società di protezione ravvicinata autorizzate CNAPS se desiderate un agente.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Autista privato · Discrezione · Protezione ravvicinata',
 h1='Autista privato e sicurezza privata in Costa Azzurra',
 intro=('Un dirigente in trasferta, una personalità durante il Festival di Cannes, una famiglia che tiene alla propria tranquillità: '
        'Elite Prestige Services, servizio di autista privato di alta gamma con base a Cannes, organizza tragitti discreti e preparati in '
        'anticipo. Diciamolo subito con chiarezza: il nostro mestiere è la guida. Se desiderate un agente di protezione ravvicinata, vi '
        'mettiamo in contatto con società di sicurezza privata autorizzate dal CNAPS, e il nostro autista lavora in coordinamento con loro.'),
 cta='Organizzare un tragitto discreto',
 sections=[
  ('Due mestieri diversi: l’autista guida, l’agente protegge', '<p>In Francia la protezione fisica delle persone è un’attività di '
   'sicurezza privata regolata dal libro VI del Codice della sicurezza interna. La società deve essere autorizzata dal '
   '<strong>CNAPS</strong> (Conseil national des activités privées de sécurité), il suo dirigente abilitato, e ogni agente deve avere una '
   '<strong>tessera professionale</strong> rilasciata dal CNAPS. La legge stabilisce inoltre che questa attività è esclusiva di ogni '
   'altra: un agente di protezione non fa l’autista, e un autista non è un agente di protezione. Elite Prestige Services non svolge '
   'quindi alcuna attività di sicurezza e non vi prometterà mai di «proteggervi»: noi guidiamo, con serietà e discrezione.</p>'),
  ('Cosa fa il vostro autista', '<p>L’autista prepara ogni tragitto: percorso principale e percorso alternativo, tempi di viaggio in '
   'base all’orario e alle chiusure stradali, punti di discesa e di ripresa concordati in anticipo (ingresso di servizio di un hotel, '
   'parcheggio, banchina). Resta vicino al veicolo durante gli appuntamenti, tiene per sé il vostro programma e mostra il vostro nome '
   'solo se lo desiderate: in aeroporto basta un cartello con il nome della società o un semplice codice. Con un servizio a '
   'disposizione per la giornata avete lo stesso autista e lo stesso veicolo.</p>'),
  ('Se desiderate un agente di protezione', '<p>Possiamo mettervi in contatto con società di protezione ravvicinata autorizzate CNAPS '
   'che operano in Costa Azzurra. Il contratto, l’analisi dei rischi e il numero di agenti si decidono direttamente con la società di '
   'sicurezza. Un buon riflesso: chiedete il numero di autorizzazione CNAPS, che deve comparire sui documenti commerciali, e il numero '
   'di tessera professionale degli agenti. Una volta designato l’agente, il nostro autista si coordina con lui: posto nel veicolo, orari, '
   'punti d’incontro, ingressi discreti. A Monaco si applicano alle attività di sicurezza le regole del Principato.</p>'),
  ('Discrezione e riservatezza', '<p>Le informazioni della prenotazione (nomi, indirizzi, orari, ospiti) servono solo a organizzare i '
   'vostri tragitti e sono comunicate solo a chi ne ha bisogno, per esempio all’agente di protezione che avete scelto. Niente foto, niente '
   'pubblicazioni, nessun commento: è la regola per tutte le nostre corse. Su richiesta firmiamo un accordo di riservatezza prima del '
   'servizio.</p>'),
  ('I momenti in cui ci viene chiesto di più', '<p>Il <a href="/it/cannes-film-festival-chauffeur/">Festival di Cannes</a> e le salite '
   'dei gradini, il <a href="/it/monaco-grand-prix-private-chauffeur/">Gran Premio di Monaco</a>, i congressi e i saloni del Palais des '
   'Festivals, i soggiorni di famiglie nelle ville di Cap d’Antibes o di Saint-Jean-Cap-Ferrat, gli arrivi in jet privato a Nizza o a '
   'Cannes-Mandelieu. Durante i grandi eventi le strade intorno ai luoghi sono chiuse o filtrate: un tragitto preparato in anticipo, con '
   'un punto di discesa convalidato, fa guadagnare tempo prezioso.</p>'),
  ('Veicoli', '<p>Secondo le vostre esigenze e le disponibilità: <strong>First Class</strong> (Mercedes Classe S / EQS o equivalente, '
   '3 passeggeri), <strong>Business Class</strong> (Mercedes Classe E / EQE o equivalente) oppure <strong>Mercedes Classe V</strong> fino '
   'a 7 passeggeri, comodo quando l’agente viaggia con voi o per un piccolo gruppo. Più veicoli possono essere coordinati per uno '
   'spostamento in convoglio.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Il vostro autista è anche guardia del corpo?', 'No. In Francia la protezione ravvicinata è un’attività regolamentata ed esclusiva, riservata agli agenti con tessera professionale del CNAPS. Il nostro autista guida; l’eventuale agente è fornito da una società di sicurezza autorizzata.'),
  ('Potete trovarci un agente di protezione?', 'Possiamo mettervi in contatto con società di protezione ravvicinata autorizzate CNAPS. Contratto e condizioni si concordano direttamente con la società scelta.'),
  ('Come verificare che una società di sicurezza sia in regola?', 'Chiedete il numero di autorizzazione rilasciato dal CNAPS, che deve figurare sui documenti commerciali, e il numero di tessera professionale di ogni agente.'),
  ('L’autista può lavorare con il nostro team di sicurezza?', 'Sì. Dateci il contatto del responsabile: condividiamo orari, percorso e punti di discesa perché tutto sia coordinato.'),
  ('Si può evitare che il nostro nome compaia in aeroporto?', 'Sì. L’autista può mostrare il nome della vostra società, un codice concordato o aspettarvi senza cartello in un punto preciso.'),
  ('Firmate un accordo di riservatezza?', 'Sì, su richiesta, prima del servizio. In ogni caso le vostre informazioni servono solo a organizzare i tragitti.'),
 ],
 related=[('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/autista-privato-monaco/', 'Autista privato Monaco'),
          ('/it/cannes-film-festival-chauffeur/', 'Festival di Cannes'), ('/it/jet-privato-elicottero-costa-azzurra/', 'Jet privato ed elicottero')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera organizar un trayecto discreto con chófer (seguridad privada)',
 title='Chófer privado y seguridad privada, Costa Azul | EPS',
 desc='Chófer privado discreto en la Costa Azul, en contacto con empresas de protección personal autorizadas por el CNAPS si desea un escolta.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Chófer privado · Discreción · Protección personal',
 h1='Chófer privado y seguridad privada en la Costa Azul',
 intro=('Un directivo de viaje, una personalidad durante el Festival de Cannes, una familia que valora su tranquilidad: Elite Prestige '
        'Services, chófer privado de alta gama con base en Cannes, organiza trayectos discretos y preparados de antemano. Dejémoslo claro '
        'desde el principio: nuestro oficio es conducir. Si desea un escolta de protección personal, le ponemos en contacto con empresas de '
        'seguridad privada autorizadas por el CNAPS, y nuestro chófer trabaja en coordinación con ellas.'),
 cta='Organizar un trayecto discreto',
 sections=[
  ('Dos oficios distintos: el chófer conduce, el escolta protege', '<p>En Francia, la protección física de las personas es una '
   'actividad de seguridad privada regulada por el libro VI del Código de la seguridad interior. La empresa debe estar autorizada por el '
   '<strong>CNAPS</strong> (Conseil national des activités privées de sécurité), su director acreditado, y cada escolta debe tener una '
   '<strong>tarjeta profesional</strong> expedida por el CNAPS. La ley establece además que esta actividad es exclusiva de cualquier otra: '
   'un escolta no hace de chófer, y un chófer no es un escolta. Por eso Elite Prestige Services no ejerce ninguna actividad de seguridad '
   'y nunca le prometerá «protegerle»: conducimos, con seriedad y discreción.</p>'),
  ('Qué hace su chófer', '<p>El chófer prepara cada trayecto: ruta principal y ruta alternativa, tiempos según la hora y los cortes de '
   'calles, puntos de bajada y de recogida acordados de antemano (entrada de servicio de un hotel, aparcamiento, muelle). Permanece cerca '
   'del vehículo durante sus citas, guarda su programa para sí y solo muestra su nombre si usted lo desea: en el aeropuerto basta un '
   'cartel con el nombre de la empresa o un simple código. Con un servicio a disposición por días conserva el mismo chófer y el mismo '
   'vehículo.</p>'),
  ('Si desea un escolta', '<p>Podemos ponerle en contacto con empresas de protección personal autorizadas por el CNAPS que trabajan en '
   'la Costa Azul. El contrato, el análisis de riesgos y el número de escoltas se deciden directamente con la empresa de seguridad. Un '
   'buen reflejo: pida su número de autorización del CNAPS, que debe figurar en sus documentos comerciales, y el número de tarjeta '
   'profesional de los escoltas. Una vez designado el escolta, nuestro chófer se coordina con él: asiento en el vehículo, horarios, '
   'puntos de encuentro, entradas discretas. En Mónaco, las actividades de seguridad se rigen por las normas del Principado.</p>'),
  ('Discreción y confidencialidad', '<p>Los datos de su reserva (nombres, direcciones, horarios, invitados) solo sirven para organizar '
   'sus trayectos y solo se comunican a quien los necesita, por ejemplo al escolta que usted ha elegido. Ni fotos, ni publicaciones, ni '
   'comentarios: es la norma en todos nuestros servicios. Si lo solicita, firmamos un acuerdo de confidencialidad antes del servicio.</p>'),
  ('Cuándo nos lo piden más', '<p>El Festival de Cannes y las subidas de la alfombra roja, el Gran Premio de Mónaco, los congresos y '
   'salones del Palais des Festivals, las estancias de familias en las villas del Cap d’Antibes o de Saint-Jean-Cap-Ferrat, las '
   'llegadas en jet privado a Niza o a Cannes-Mandelieu. Durante los grandes eventos, las calles alrededor de los recintos están cortadas '
   'o controladas: un trayecto preparado con antelación, con un punto de bajada validado, ahorra un tiempo muy valioso. Vea también '
   'nuestro <a href="/es/chofer-privado-cannes/">chófer privado en Cannes</a> y en <a href="/es/chofer-privado-monaco/">Mónaco</a>.</p>'),
  ('Vehículos', '<p>Según sus necesidades y la disponibilidad: <strong>First Class</strong> (Mercedes Clase S / EQS o equivalente, '
   '3 pasajeros), <strong>Business Class</strong> (Mercedes Clase E / EQE o equivalente) o <strong>Mercedes Clase V</strong> hasta '
   '7 pasajeros, práctico cuando el escolta viaja con usted o para un grupo pequeño. Se pueden coordinar varios vehículos para un '
   'desplazamiento en convoy.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Su chófer es también guardaespaldas?', 'No. En Francia, la protección personal es una actividad regulada y exclusiva, reservada a escoltas con tarjeta profesional del CNAPS. Nuestro chófer conduce; el escolta, si lo hay, lo aporta una empresa de seguridad autorizada.'),
  ('¿Pueden encontrarnos un escolta?', 'Podemos ponerle en contacto con empresas de protección personal autorizadas por el CNAPS. El contrato y las condiciones se acuerdan directamente con la empresa elegida.'),
  ('¿Cómo comprobar que una empresa de seguridad está en regla?', 'Pida su número de autorización expedido por el CNAPS, que debe figurar en sus documentos comerciales, y el número de tarjeta profesional de cada escolta.'),
  ('¿Puede el chófer trabajar con nuestro propio equipo de seguridad?', 'Sí. Facilítenos el contacto del responsable: compartimos horarios, itinerario y puntos de bajada para que todo esté coordinado.'),
  ('¿Se puede evitar que nuestro nombre aparezca en el aeropuerto?', 'Sí. El chófer puede mostrar el nombre de su empresa, un código acordado o esperarle sin cartel en un punto concreto.'),
  ('¿Firman un acuerdo de confidencialidad?', 'Sí, si lo solicita, antes del servicio. En cualquier caso, sus datos solo sirven para organizar los trayectos.'),
 ],
 related=[('/es/chofer-privado-cannes/', 'Chófer privado Cannes'), ('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'),
          ('/es/chofer-privado-niza/', 'Chófer privado Niza'), ('/es/jet-privado-helicoptero-costa-azul/', 'Jet privado y helicóptero')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте! Хочу организовать конфиденциальную поездку с шофёром (частная охрана)',
 title='Частный шофёр и частная охрана, Лазурный Берег | EPS',
 desc='Деликатный частный шофёр на Лазурном Берегу; если нужен телохранитель — знакомим с охранными компаниями с лицензией CNAPS.',
 crumbs=('Главная', 'Главная'),
 eyebrow='Частный шофёр · Конфиденциальность · Личная охрана',
 h1='Частный шофёр и частная охрана на Лазурном Берегу',
 intro=('Руководитель в деловой поездке, известный человек во время Каннского кинофестиваля, семья, которой важен покой: Elite Prestige '
        'Services, частный шофёр премиум-класса из Канн, организует поездки деликатно и с заранее продуманным планом. Скажем сразу: наша '
        'профессия — вождение. Если вам нужен телохранитель, мы познакомим вас с частными охранными компаниями, имеющими лицензию CNAPS, '
        'и наш шофёр будет работать в связке с ними.'),
 cta='Организовать конфиденциальную поездку',
 sections=[
  ('Две разные профессии: шофёр ведёт машину, телохранитель охраняет', '<p>Во Франции личная охрана — это регулируемая деятельность '
   'частной безопасности (книга VI Кодекса внутренней безопасности). Компания должна иметь разрешение <strong>CNAPS</strong> '
   '(Национального совета по частной охранной деятельности), её руководитель — допуск, а каждый сотрудник — '
   '<strong>профессиональную карту</strong>, выданную CNAPS. Закон также требует, чтобы эта деятельность была исключительной: '
   'телохранитель не совмещает работу с вождением, а шофёр не является телохранителем. Поэтому Elite Prestige Services не занимается '
   'охраной и никогда не пообещает вас «защитить»: мы возим вас — ответственно и деликатно.</p>'),
  ('Что делает ваш шофёр', '<p>Шофёр готовит каждую поездку: основной и запасной маршрут, время в пути с учётом часа и перекрытых '
   'улиц, заранее согласованные места высадки и посадки (служебный вход отеля, парковка, причал). Во время встреч он остаётся рядом с '
   'автомобилем, никому не рассказывает о вашем расписании и показывает ваше имя только по вашему желанию: в аэропорту достаточно '
   'таблички с названием компании или условного кода. При аренде на целый день у вас тот же шофёр и тот же автомобиль.</p>'),
  ('Если вам нужен телохранитель', '<p>Мы можем познакомить вас с компаниями личной охраны с лицензией CNAPS, работающими на Лазурном '
   'Берегу. Договор, оценка рисков и число сотрудников согласуются напрямую с охранной компанией. Полезная проверка: попросите номер '
   'разрешения CNAPS, который должен быть указан в коммерческих документах компании, и номера профессиональных карт сотрудников. Когда '
   'телохранитель назначен, наш шофёр согласует с ним всё: место в машине, время, точки встречи, неприметные входы. В Монако охранная '
   'деятельность регулируется правилами Княжества.</p>'),
  ('Деликатность и конфиденциальность', '<p>Данные бронирования (имена, адреса, время, гости) используются только для организации '
   'поездок и передаются лишь тем, кому они нужны, например выбранному вами телохранителю. Никаких фото, публикаций и комментариев — '
   'это правило для всех наших поездок. По запросу мы подписываем соглашение о конфиденциальности до начала работы.</p>'),
  ('Когда об этом просят чаще всего', '<p>Каннский кинофестиваль и вечера красной дорожки, Гран-при Монако, конгрессы и выставки во '
   'Дворце фестивалей, семейный отдых на виллах мыса Антиб или Сен-Жан-Кап-Ферра, прилёты частным самолётом в Ниццу или Канны-Манделье. '
   'Во время крупных событий улицы вокруг площадок перекрыты или проходят через контроль: заранее подготовленный маршрут с согласованным '
   'местом высадки экономит драгоценное время. См. также <a href="/ru/chastnyj-shofer-kanny/">частный шофёр в Каннах</a> и '
   '<a href="/ru/chastnyj-shofer-monako/">частный шофёр в Монако</a>.</p>'),
  ('Автомобили', '<p>В зависимости от задач и наличия: <strong>First Class</strong> (Mercedes S-Class / EQS или аналог, 3 пассажира), '
   '<strong>Business Class</strong> (Mercedes E-Class / EQE или аналог) или <strong>Mercedes V-Class</strong> до 7 пассажиров — удобно, '
   'когда телохранитель едет с вами, или для небольшой группы. Для поездки кортежем можно скоординировать несколько автомобилей.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Ваш шофёр одновременно телохранитель?', 'Нет. Во Франции личная охрана — регулируемая и исключительная деятельность, доступная только сотрудникам с профессиональной картой CNAPS. Наш шофёр ведёт машину; телохранителя, если он нужен, предоставляет лицензированная охранная компания.'),
  ('Можете найти нам телохранителя?', 'Мы можем познакомить вас с компаниями личной охраны с лицензией CNAPS. Договор и условия согласуются напрямую с выбранной компанией.'),
  ('Как проверить, что охранная компания работает законно?', 'Попросите номер разрешения CNAPS, который должен быть указан в её коммерческих документах, и номер профессиональной карты каждого сотрудника.'),
  ('Может ли шофёр работать с нашей собственной службой безопасности?', 'Да. Дайте нам контакт руководителя: мы согласуем время, маршрут и места высадки, чтобы всё было слаженно.'),
  ('Можно ли не показывать наше имя в аэропорту?', 'Да. Шофёр может держать табличку с названием компании, условный код или встретить вас без таблички в оговорённом месте.'),
  ('Вы подписываете соглашение о конфиденциальности?', 'Да, по запросу, до начала работы. В любом случае ваши данные используются только для организации поездок.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'),
          ('/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/', 'Частный самолёт и вертолёт'), ('/en/cannes-film-festival-chauffeur/', 'Cannes Film Festival (EN)')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想安排一次低调私密的专车出行（私人安保）',
 title='蔚蓝海岸专车司机与私人安保 | EPS',
 desc='蔚蓝海岸低调私密的专车司机服务；如需贴身保镖，我们可为您介绍持有法国CNAPS许可的安保公司。',
 crumbs=('首页', '首页'),
 eyebrow='专车司机 · 低调私密 · 贴身安保',
 h1='蔚蓝海岸的专车司机与私人安保',
 intro=('出差的企业高管、戛纳电影节期间的知名人士、重视隐私的家庭：总部位于戛纳的高端专车服务 Elite Prestige Services 提供低调、'
        '提前规划的出行。我们先说清楚：我们的专业是驾驶。如果您需要贴身保镖，我们会为您介绍持有法国 CNAPS 许可的私人安保公司，'
        '我们的司机将与他们协同工作。'),
 cta='安排一次低调出行',
 sections=[
  ('两种不同的职业：司机负责驾驶，保镖负责安保', '<p>在法国，人身保护属于受《国内安全法典》第六卷监管的私人安保活动。公司必须获得'
   '<strong>CNAPS</strong>（法国国家私人安保活动委员会）的许可，负责人须经批准，每名安保人员都必须持有 CNAPS 颁发的'
   '<strong>职业证</strong>。法律还规定该活动具有排他性：保镖不能兼任司机，司机也不是保镖。因此，Elite Prestige Services '
   '不从事任何安保活动，也绝不会承诺“保护”您：我们只负责认真、低调地驾驶。</p>'),
  ('您的司机会做什么', '<p>司机会提前准备每一段行程：主路线和备用路线、根据时段和道路封闭情况估算的行车时间、事先约定的上下车'
   '地点（酒店员工通道、停车场、码头）。会面期间司机守在车旁，对您的行程严格保密，只有在您同意时才会显示您的姓名：在机场，'
   '一块写有公司名称的牌子或一个简单的暗号就足够了。按天包车时，全程由同一位司机和同一辆车为您服务。</p>'),
  ('如果您需要保镖', '<p>我们可以为您介绍在蔚蓝海岸开展业务、持有 CNAPS 许可的贴身安保公司。合同、风险评估和安保人员数量由您'
   '与安保公司直接商定。一个实用的核查方法：请对方提供 CNAPS 许可编号（必须印在其商业文件上）以及每名安保人员的职业证号码。'
   '安保人员确定后，我们的司机会与其协调：车内座位、时间安排、会合地点和低调的出入口。在摩纳哥，安保活动适用摩纳哥公国的规定。</p>'),
  ('低调与保密', '<p>您预订中的信息（姓名、地址、时间、宾客）仅用于安排出行，只提供给确有需要的人，例如您选定的保镖。不拍照、'
   '不发布、不评论：这是我们所有行程的规矩。如有需要，我们可在服务开始前签署保密协议。</p>'),
  ('最常被要求的场合', '<p>戛纳电影节及红毯之夜、摩纳哥大奖赛、戛纳电影节宫的会议和展会、在昂蒂布海角或圣让-卡普费拉别墅度假的'
   '家庭、乘私人飞机抵达尼斯或戛纳-芒德略机场的旅客。大型活动期间，场馆周边道路会封闭或设卡：提前规划行程并确认下车点，'
   '可以节省宝贵的时间。另见<a href="/zh/cannes-private-driver/">戛纳专车司机</a>和<a href="/zh/monaco-private-driver/">摩纳哥专车司机</a>。</p>'),
  ('车辆', '<p>根据您的需求和车辆情况：<strong>First Class</strong>（奔驰S级 / EQS或同级，3位乘客）、<strong>Business Class</strong>'
   '（奔驰E级 / EQE或同级），或最多7位乘客的<strong>奔驰V级</strong>，适合保镖随行或小团体出行。车队出行时可协调多辆车。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('你们的司机也是保镖吗？', '不是。在法国，贴身安保是受监管且具有排他性的活动，只能由持有 CNAPS 职业证的人员从事。我们的司机负责驾驶；如需保镖，由持证安保公司提供。'),
  ('你们能帮我们找保镖吗？', '我们可以为您介绍持有 CNAPS 许可的贴身安保公司。合同和条件由您与所选公司直接商定。'),
  ('如何核实安保公司是否合规？', '请对方提供 CNAPS 颁发的许可编号（必须印在其商业文件上）以及每名安保人员的职业证号码。'),
  ('司机可以与我们自己的安保团队配合吗？', '可以。请提供负责人的联系方式：我们会共享时间、路线和下车点，确保各方协调一致。'),
  ('能否不在机场显示我们的姓名？', '可以。司机可以举写有公司名称或约定暗号的牌子，也可以不举牌，在约定地点等候您。'),
  ('你们会签保密协议吗？', '会，可应要求在服务开始前签署。无论如何，您的信息仅用于安排出行。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳专车司机'), ('/zh/monaco-private-driver/', '摩纳哥专车司机'),
          ('/zh/french-riviera-private-jet-helicopter/', '私人飞机与直升机'), ('/en/cannes-film-festival-chauffeur/', 'Cannes Film Festival (EN)')],
),
}
