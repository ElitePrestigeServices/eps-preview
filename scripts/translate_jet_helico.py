#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Jet privé et hélicoptère sur devis » (nuit du 08/12/2026).
Mêmes faits que la version FR (scripts/pages_jet_helico.py, brochure du courtier partenaire) : temps de vol indicatifs,
catégories d'appareils et modèles. AUCUN prix, AUCUN nom du courtier partenaire, pas de texte copié de la brochure.
Usage : python3 scripts/translate_pages.py scripts/translate_jet_helico.py"""

GROUP = {
    'fr': '/jet-prive-helicoptere-cote-dazur/',
    'en': '/en/private-jet-helicopter-charter-french-riviera/',
    'it': '/it/jet-privato-elicottero-costa-azzurra/',
    'es': '/es/jet-privado-helicoptero-costa-azul/',
    'ru': '/ru/chastnyj-samolet-vertolet-lazurnyj-bereg/',
    'zh-Hans': '/zh/french-riviera-private-jet-helicopter/',
}

# (trajet, temps, appareil) par langue
ROUTES = {
 'it': (('Tratta', 'Tempo di volo indicativo', 'Aereo tipo'), [
  ('Parigi-Le Bourget — Nizza', 'circa 1 h 20', 'jet leggero (Citation CJ3 / CJ4)'),
  ('Parigi — Londra', 'circa 50 min', 'jet leggero (Citation M2)'),
  ('Parigi — Ginevra', 'circa 1 h', 'jet super leggero (Pilatus PC-24, Citation XLS+)'),
  ('Nizza — Ibiza', 'circa 1 h 25', 'jet super leggero (Phenom 300)'),
  ('Parigi — Marrakech', 'circa 3 h 15', 'super midsize (Challenger 350)'),
  ('Parigi — Doha', 'circa 6 h 30', 'super midsize (Challenger 350, Praetor 600)'),
  ('Parigi — New York', 'circa 7 h 45', 'jet pesante (Falcon 900, Challenger 650)'),
  ('Parigi — Singapore', 'circa 12 h 30', 'ultra lungo raggio (Global 7500, G650)')],
  'Tempi di volo indicativi, salvo meteo e traffico aereo.'),
 'es': (('Trayecto', 'Tiempo de vuelo orientativo', 'Avión tipo'), [
  ('París-Le Bourget — Niza', 'unos 1 h 20', 'jet ligero (Citation CJ3 / CJ4)'),
  ('París — Londres', 'unos 50 min', 'jet ligero (Citation M2)'),
  ('París — Ginebra', 'unos 1 h', 'jet superligero (Pilatus PC-24, Citation XLS+)'),
  ('Niza — Ibiza', 'unos 1 h 25', 'jet superligero (Phenom 300)'),
  ('París — Marrakech', 'unos 3 h 15', 'super midsize (Challenger 350)'),
  ('París — Doha', 'unos 6 h 30', 'super midsize (Challenger 350, Praetor 600)'),
  ('París — Nueva York', 'unos 7 h 45', 'jet pesado (Falcon 900, Challenger 650)'),
  ('París — Singapur', 'unos 12 h 30', 'ultra largo alcance (Global 7500, G650)')],
  'Tiempos de vuelo orientativos, según meteorología y tráfico aéreo.'),
 'ru': (('Маршрут', 'Примерное время полёта', 'Тип самолёта'), [
  ('Париж-Ле-Бурже — Ницца', 'около 1 ч 20 мин', 'лёгкий джет (Citation CJ3 / CJ4)'),
  ('Париж — Лондон', 'около 50 мин', 'лёгкий джет (Citation M2)'),
  ('Париж — Женева', 'около 1 ч', 'сверхлёгкий джет (Pilatus PC-24, Citation XLS+)'),
  ('Ницца — Ибица', 'около 1 ч 25 мин', 'сверхлёгкий джет (Phenom 300)'),
  ('Париж — Марракеш', 'около 3 ч 15 мин', 'super midsize (Challenger 350)'),
  ('Париж — Доха', 'около 6 ч 30 мин', 'super midsize (Challenger 350, Praetor 600)'),
  ('Париж — Нью-Йорк', 'около 7 ч 45 мин', 'тяжёлый джет (Falcon 900, Challenger 650)'),
  ('Париж — Сингапур', 'около 12 ч 30 мин', 'сверхдальний (Global 7500, G650)')],
  'Время полёта ориентировочное, зависит от погоды и воздушного движения.'),
 'zh-Hans': (('航线', '参考飞行时间', '典型机型'), [
  ('巴黎勒布尔歇 — 尼斯', '约1小时20分', '轻型公务机（Citation CJ3 / CJ4）'),
  ('巴黎 — 伦敦', '约50分钟', '轻型公务机（Citation M2）'),
  ('巴黎 — 日内瓦', '约1小时', '超轻型公务机（Pilatus PC-24、Citation XLS+）'),
  ('尼斯 — 伊维萨', '约1小时25分', '超轻型公务机（Phenom 300）'),
  ('巴黎 — 马拉喀什', '约3小时15分', '超中型公务机（Challenger 350）'),
  ('巴黎 — 多哈', '约6小时30分', '超中型公务机（Challenger 350、Praetor 600）'),
  ('巴黎 — 纽约', '约7小时45分', '大型公务机（Falcon 900、Challenger 650）'),
  ('巴黎 — 新加坡', '约12小时30分', '超远程公务机（Global 7500、G650）')],
  '飞行时间仅供参考，视天气和空中交通而定。'),
}


def table(hl):
    head, rows, note = ROUTES[hl]
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table><p>{note}</p>'


T = {
'it': dict(
 tpl='it/autista-privato-cannes', hl='it', book='/?lang=it#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Buongiorno, vorrei un preventivo per un volo privato (jet o elicottero)',
 title='Jet privato ed elicottero, Costa Azzurra e Parigi | EPS',
 desc='Jet privato o elicottero su preventivo da Nizza, Cannes-Mandelieu o Parigi-Le Bourget, con il vostro autista fino all’aereo.',
 crumbs=('Percorso', 'Home'),
 eyebrow='Aviazione privata · Jet ed elicottero · Su preventivo',
 h1='Jet privato ed elicottero su preventivo, con il vostro autista fino all’aereo',
 intro=('Un volo Parigi – Nizza per una riunione, un salto in elicottero verso Monaco o Saint-Tropez, un weekend a Ibiza o a Courchevel: '
        'Elite Prestige Services organizza il vostro volo privato con un broker aereo partner, e il vostro autista vi lascia ai piedi '
        'dell’aereo e vi aspetta all’arrivo. Il volo è fatturato direttamente dal nostro partner; noi ci occupiamo dei trasferimenti in auto.'),
 cta='Richiedere un preventivo di volo',
 sections=[
  ('Come funziona', '<p><strong>1. Ci scrivete</strong> su WhatsApp: partenza, destinazione, data, orario desiderato, numero di '
   'passeggeri e bagagli. <strong>2. Ricevete una selezione di aerei</strong> con il preventivo, di solito in poche ore. '
   '<strong>3. Confermate</strong>: il volo è confermato con contratto elettronico con l’operatore. <strong>4. Il vostro autista</strong> '
   'vi accompagna al terminal dell’aviazione d’affari, il più vicino possibile all’aereo; all’arrivo un autista vi aspetta ai piedi della '
   'scaletta o all’uscita del terminal. I voli si prenotano uno alla volta: nessun pacchetto di ore né abbonamento.</p>'),
  ('Operatori certificati', '<p>I voli sono effettuati da compagnie aeree titolari di un certificato di operatore aereo (COA / AOC), '
   'scelte dal nostro broker partner tra migliaia di aerei in Europa e nel mondo. Elite Prestige Services non gestisce aerei né '
   'elicotteri: vi mettiamo in contatto e ci occupiamo dei trasferimenti a terra. Il contratto di volo è stipulato con l’operatore.</p>'),
  ('Esempi di tratte e tempi di volo', table('it')),
  ('Quale aereo per quale viaggio?', '<ul>'
   '<li><strong>Elicotteri</strong> (Airbus H125 / H145, Leonardo AW109): da 1 a 7 passeggeri, brevi voli punto a punto, stazioni sciistiche, tenute private.</li>'
   '<li><strong>Turboelica</strong> (Pilatus PC-12, King Air 350): da 4 a 8 passeggeri, piste corte come La Môle – Saint-Tropez o l’altiporto di Courchevel.</li>'
   '<li><strong>Jet leggeri e midsize</strong> (Phenom 300, Citation CJ4, XLS+): fino a 8 passeggeri, voli diretti in Europa in meno di 2 h 30.</li>'
   '<li><strong>Jet a lungo raggio</strong> (Falcon 7X / 8X, Gulfstream G650, Global): da 8 a 16 passeggeri, cabina in cui si sta in piedi, voli intercontinentali senza scalo.</li>'
   '<li><strong>Aerei regionali</strong> (ATR 42 / 72, Embraer 145 / 190): da 20 a 70 passeggeri, squadre sportive, delegazioni, seminari.</li>'
   '<li><strong>Aerei di linea noleggiati</strong> (Airbus A320, Boeing 737): da 100 passeggeri, congressi e grandi eventi aziendali.</li></ul>'),
  ('L’elicottero in Costa Azzurra', '<p>Dall’aeroporto di Nizza l’elicottero raggiunge Monaco, Cannes o il golfo di Saint-Tropez in '
   'pochi minuti, invece di una strada spesso congestionata in stagione. È anche la soluzione per una stazione sciistica delle Alpi, una '
   'tenuta vinicola o un luogo senza aeroporto. Il vostro autista vi aspetta all’eliporto o al punto autorizzato per portarvi all’hotel, '
   'alla villa o al porto. Se il meteo impedisce il volo, resta la strada: circa 30 minuti da Nizza a Monaco e 35 minuti fino a Cannes '
   'senza traffico.</p>'),
  ('A terra, prima e dopo il volo', '<p>Nell’aviazione d’affari si passa da un terminal privato (FBO): accoglienza personalizzata, '
   'formalità rapide, imbarco in una quindicina di minuti. Il vostro autista vi lascia all’aeroporto di Nizza, a Cannes-Mandelieu o a '
   'Le Bourget, con i bagagli. Catering, diete particolari e Wi-Fi possono essere richiesti con il preventivo.</p>'),
  ('Piste corte e altiporti', '<p>Alcuni aeroporti richiedono aerei e piloti abilitati: l’altiporto di Courchevel, La Môle – '
   'Saint-Tropez, Sion o Samedan per Saint-Moritz. Turboelica e alcuni jet leggeri possono atterrarvi; indicateci la destinazione finale '
   'e verifichiamo la fattibilità.</p>'),
  ('Gruppi, squadre e seminari', '<p>Delegazione aziendale, squadra sportiva, ospiti di un matrimonio o di un seminario: si possono '
   'noleggiare aerei regionali o di linea da 20 a oltre 150 persone. I nostri autisti e partner si occupano poi delle navette tra '
   'aeroporto e hotel o luogo dell’evento.</p>'),
 ],
 faq_title='Domande frequenti',
 faq=[
  ('Quanto costa un volo in jet privato?', 'Dipende dall’aereo, dalla tratta, dalla data e da dove si trova l’aereo al momento della richiesta. Vi inviamo un preventivo preciso per ogni richiesta.'),
  ('Con quanto anticipo si può partire?', 'Non c’è un anticipo minimo: secondo la disponibilità degli aerei si può organizzare una partenza in giornata. Più la richiesta è anticipata, più la scelta è ampia.'),
  ('Chi effettua il volo?', 'Una compagnia aerea titolare di un certificato di operatore aereo, scelta dal nostro broker partner. Elite Prestige Services organizza la richiesta e i trasferimenti a terra.'),
  ('L’autista può arrivare fino all’aereo?', 'Nei terminal dell’aviazione d’affari l’accesso sotto l’aereo è spesso possibile secondo le regole dell’aeroporto; altrimenti l’autista vi aspetta all’uscita del terminal.'),
  ('Si può prenotare un elicottero da Nizza a Monaco?', 'Sì, su preventivo. Il vostro autista può lasciarvi all’eliporto e un altro aspettarvi all’arrivo.'),
  ('Si può viaggiare con animali o molti bagagli?', 'Sì, basta indicarlo nella richiesta: la scelta dell’aereo ne tiene conto.'),
 ],
 related=[('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/autista-privato-monaco/', 'Autista privato Monaco'),
          ('/it/autista-privato-saint-tropez/', 'Autista privato Saint-Tropez')],
),
'es': dict(
 tpl='es/chofer-privado-cannes', hl='es', book='/?lang=es#reservation', home='/', brand=('', ''), foot=('', ''),
 wa='Hola, quisiera un presupuesto para un vuelo privado (jet o helicóptero)',
 title='Jet privado y helicóptero, Costa Azul y París | EPS',
 desc='Jet privado o helicóptero bajo presupuesto desde Niza, Cannes-Mandelieu o París-Le Bourget, con su chófer hasta el avión.',
 crumbs=('Ruta de navegación', 'Inicio'),
 eyebrow='Aviación privada · Jet y helicóptero · Bajo presupuesto',
 h1='Jet privado y helicóptero bajo presupuesto, con su chófer hasta el avión',
 intro=('Un vuelo París – Niza para una reunión, un salto en helicóptero a Mónaco o Saint-Tropez, un fin de semana en Ibiza o en '
        'Courchevel: Elite Prestige Services organiza su vuelo privado con un bróker aéreo asociado, y su chófer le deja al pie del avión '
        'y le espera a la llegada. El vuelo lo factura directamente nuestro socio; nosotros nos ocupamos de sus traslados en coche.'),
 cta='Pedir un presupuesto de vuelo',
 sections=[
  ('Cómo funciona', '<p><strong>1. Nos escribe</strong> por WhatsApp: salida, destino, fecha, hora deseada, número de pasajeros y de '
   'maletas. <strong>2. Recibe una selección de aviones</strong> con su presupuesto, normalmente en pocas horas. <strong>3. Confirma</strong>: '
   'el vuelo se cierra mediante contrato electrónico con el operador. <strong>4. Su chófer</strong> le recoge y le lleva a la terminal de '
   'aviación de negocios, lo más cerca posible del avión; a la llegada, un chófer le espera al pie de la escalerilla o a la salida de la '
   'terminal. Los vuelos se reservan uno a uno: sin paquetes de horas ni cuotas.</p>'),
  ('Operadores certificados', '<p>Los vuelos los realizan compañías aéreas titulares de un certificado de operador aéreo (AOC), '
   'seleccionadas por nuestro bróker asociado entre miles de aviones en Europa y en el mundo. Elite Prestige Services no opera aviones ni '
   'helicópteros: le ponemos en contacto y nos ocupamos de los traslados por carretera. El contrato de vuelo se firma con el operador.</p>'),
  ('Ejemplos de trayectos y tiempos de vuelo', table('es')),
  ('¿Qué avión para qué viaje?', '<ul>'
   '<li><strong>Helicópteros</strong> (Airbus H125 / H145, Leonardo AW109): de 1 a 7 pasajeros, vuelos cortos punto a punto, estaciones de esquí, fincas privadas.</li>'
   '<li><strong>Turbohélices</strong> (Pilatus PC-12, King Air 350): de 4 a 8 pasajeros, pistas cortas como La Môle – Saint-Tropez o el altipuerto de Courchevel.</li>'
   '<li><strong>Jets ligeros y midsize</strong> (Phenom 300, Citation CJ4, XLS+): hasta 8 pasajeros, vuelos directos por Europa en menos de 2 h 30.</li>'
   '<li><strong>Jets de largo alcance</strong> (Falcon 7X / 8X, Gulfstream G650, Global): de 8 a 16 pasajeros, cabina en la que se puede estar de pie, vuelos intercontinentales sin escala.</li>'
   '<li><strong>Aviones regionales</strong> (ATR 42 / 72, Embraer 145 / 190): de 20 a 70 pasajeros, equipos deportivos, delegaciones, seminarios.</li>'
   '<li><strong>Aviones de línea fletados</strong> (Airbus A320, Boeing 737): desde 100 pasajeros, congresos y grandes eventos de empresa.</li></ul>'),
  ('El helicóptero en la Costa Azul', '<p>Desde el aeropuerto de Niza, el helicóptero une Mónaco, Cannes o el golfo de Saint-Tropez en '
   'pocos minutos, en lugar de una carretera a menudo saturada en temporada. También es la solución para llegar a una estación de esquí de '
   'los Alpes, a una bodega o a un lugar sin aeropuerto. Su chófer le espera en el helipuerto o en el punto autorizado para llevarle al '
   'hotel, a la villa o al puerto. Si el tiempo impide volar, queda la carretera: unos 30 minutos de Niza a Mónaco y 35 minutos hasta '
   'Cannes sin tráfico.</p>'),
  ('En tierra, antes y después del vuelo', '<p>En aviación de negocios se pasa por una terminal privada (FBO): atención personalizada, '
   'trámites rápidos, embarque en unos quince minutos. Su chófer le deja en el aeropuerto de Niza, en Cannes-Mandelieu o en Le Bourget, con '
   'el equipaje. El catering, las dietas especiales y el wifi pueden pedirse con el presupuesto.</p>'),
  ('Pistas cortas y altipuertos', '<p>Algunos aeródromos exigen aviones y pilotos habilitados: el altipuerto de Courchevel, La Môle – '
   'Saint-Tropez, Sion o Samedan para Saint-Moritz. Los turbohélices y algunos jets ligeros pueden aterrizar en ellos; indíquenos su '
   'destino final y comprobamos la viabilidad.</p>'),
  ('Grupos, equipos y seminarios', '<p>Delegación de empresa, equipo deportivo, invitados de una boda o de un seminario: se pueden fletar '
   'aviones regionales o de línea para 20 a más de 150 personas. Nuestros chóferes y socios se encargan después de los traslados entre el '
   'aeropuerto y el hotel o el lugar del evento.</p>'),
 ],
 faq_title='Preguntas frecuentes',
 faq=[
  ('¿Cuánto cuesta un vuelo en jet privado?', 'Depende del avión, del trayecto, de la fecha y de dónde se encuentre el avión en el momento de la solicitud. Le enviamos un presupuesto preciso para cada solicitud.'),
  ('¿Con cuánta antelación se puede salir?', 'No hay antelación mínima: según la disponibilidad de los aviones, se puede organizar una salida en el mismo día. Cuanto antes lo pida, más opciones tendrá.'),
  ('¿Quién realiza el vuelo?', 'Una compañía aérea titular de un certificado de operador aéreo, elegida por nuestro bróker asociado. Elite Prestige Services organiza la solicitud y los traslados por carretera.'),
  ('¿Puede el chófer llegar hasta el avión?', 'En las terminales de aviación de negocios, el acceso al pie del avión suele ser posible según las normas del aeropuerto; si no, el chófer le espera a la salida de la terminal.'),
  ('¿Se puede reservar un helicóptero de Niza a Mónaco?', 'Sí, bajo presupuesto. Su chófer puede dejarle en el helipuerto y otro esperarle a la llegada.'),
  ('¿Se puede viajar con mascotas o mucho equipaje?', 'Sí, basta con indicarlo en la solicitud: la elección del avión lo tiene en cuenta.'),
 ],
 related=[('/es/chofer-privado-cannes/', 'Chófer privado Cannes'), ('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'),
          ('/es/chofer-privado-saint-tropez/', 'Chófer privado Saint-Tropez')],
),
'ru': dict(
 tpl='ru/chastnyj-shofer-kanny', hl='ru', book='/ru/#reservation', home='/ru/', brand=('', ''), foot=('', ''),
 wa='Здравствуйте, хотел бы получить предложение на частный перелёт (самолёт или вертолёт)',
 title='Частный самолёт и вертолёт: Лазурный Берег и Париж | EPS',
 desc='Частный самолёт или вертолёт по запросу из Ниццы, Канн-Манделье или Парижа-Ле-Бурже, с водителем до самого трапа.',
 crumbs=('Навигация', 'Главная'),
 eyebrow='Частная авиация · Самолёт и вертолёт · По запросу',
 h1='Частный самолёт и вертолёт по запросу, с водителем до самого трапа',
 intro=('Перелёт Париж – Ницца на встречу, вертолёт до Монако или Сен-Тропе, выходные на Ибице или в Куршевеле: Elite Prestige Services '
        'организует ваш частный перелёт вместе с партнёрским авиаброкером, а ваш водитель довозит вас до самолёта и встречает по прилёте. '
        'Перелёт оплачивается напрямую нашему партнёру; мы берём на себя трансферы на автомобиле.'),
 cta='Запросить предложение на перелёт',
 sections=[
  ('Как это работает', '<p><strong>1. Напишите нам</strong> в WhatsApp: откуда, куда, дата, желаемое время, число пассажиров и '
   'багажа. <strong>2. Вы получаете подборку самолётов</strong> с предложениями, обычно в течение нескольких часов. <strong>3. Вы '
   'подтверждаете</strong>: перелёт оформляется электронным договором с авиакомпанией. <strong>4. Ваш водитель</strong> отвозит вас в '
   'терминал деловой авиации, как можно ближе к самолёту; по прилёте водитель ждёт у трапа или на выходе из терминала. Каждый перелёт '
   'бронируется отдельно: без пакетов часов и членских взносов.</p>'),
  ('Сертифицированные авиакомпании', '<p>Перелёты выполняют авиакомпании с сертификатом эксплуатанта (AOC), которых наш '
   'партнёрский брокер выбирает среди тысяч самолётов в Европе и мире. Elite Prestige Services не эксплуатирует самолёты и вертолёты: мы '
   'связываем вас с брокером и берём на себя наземные трансферы. Договор на перелёт заключается с авиакомпанией.</p>'),
  ('Примеры маршрутов и время полёта', table('ru')),
  ('Какой самолёт для какой поездки?', '<ul>'
   '<li><strong>Вертолёты</strong> (Airbus H125 / H145, Leonardo AW109): от 1 до 7 пассажиров, короткие перелёты, горнолыжные курорты, частные поместья.</li>'
   '<li><strong>Турбовинтовые</strong> (Pilatus PC-12, King Air 350): от 4 до 8 пассажиров, короткие полосы, например Ла-Моль – Сен-Тропе или альтипорт Куршевеля.</li>'
   '<li><strong>Лёгкие и средние джеты</strong> (Phenom 300, Citation CJ4, XLS+): до 8 пассажиров, прямые перелёты по Европе менее чем за 2 ч 30 мин.</li>'
   '<li><strong>Дальнемагистральные джеты</strong> (Falcon 7X / 8X, Gulfstream G650, Global): от 8 до 16 пассажиров, салон в полный рост, беспосадочные межконтинентальные перелёты.</li>'
   '<li><strong>Региональные самолёты</strong> (ATR 42 / 72, Embraer 145 / 190): от 20 до 70 пассажиров, спортивные команды, делегации, семинары.</li>'
   '<li><strong>Чартерные лайнеры</strong> (Airbus A320, Boeing 737): от 100 пассажиров, конгрессы и крупные корпоративные мероприятия.</li></ul>'),
  ('Вертолёт на Лазурном Берегу', '<p>Из аэропорта Ниццы вертолёт за несколько минут доставит вас в Монако, Канны или залив '
   'Сен-Тропе — вместо дороги, которая в сезон часто стоит в пробках. Это также способ добраться до горнолыжного курорта в Альпах, '
   'винодельческого поместья или места без аэропорта. Водитель встречает вас на вертолётной площадке и отвозит в отель, на виллу или в '
   'порт. Если погода нелётная, остаётся дорога: около 30 минут от Ниццы до Монако и 35 минут до Канн без пробок.</p>'),
  ('На земле — до и после полёта', '<p>В деловой авиации пассажиры проходят через частный терминал (FBO): персональная встреча, '
   'быстрые формальности, посадка примерно за пятнадцать минут. Водитель довезёт вас с багажом в аэропорт Ниццы, Канн-Манделье или '
   'Ле-Бурже. Питание на борту, особые диеты и Wi-Fi можно заказать вместе с предложением.</p>'),
  ('Короткие полосы и альтипорты', '<p>На некоторые аэродромы допускаются только определённые самолёты и пилоты с допуском: альтипорт '
   'Куршевеля, Ла-Моль – Сен-Тропе, Сьон или Самедан для Санкт-Морица. Турбовинтовые и некоторые лёгкие джеты могут там садиться; укажите '
   'конечный пункт, и мы проверим возможность.</p>'),
  ('Группы, команды и семинары', '<p>Корпоративная делегация, спортивная команда, гости свадьбы или семинара: можно зафрахтовать '
   'региональный самолёт или лайнер на 20 — более 150 человек. Наши водители и партнёры затем организуют трансферы между аэропортом и '
   'отелем или местом мероприятия.</p>'),
 ],
 faq_title='Частые вопросы',
 faq=[
  ('Сколько стоит перелёт на частном самолёте?', 'Это зависит от самолёта, маршрута, даты и того, где находится самолёт в момент запроса. На каждый запрос мы присылаем точное предложение.'),
  ('За сколько времени можно вылететь?', 'Минимального срока нет: в зависимости от наличия самолётов вылет можно организовать в тот же день. Чем раньше запрос, тем шире выбор.'),
  ('Кто выполняет перелёт?', 'Авиакомпания с сертификатом эксплуатанта, выбранная нашим партнёрским брокером. Elite Prestige Services организует запрос и наземные трансферы.'),
  ('Может ли водитель подъехать к самолёту?', 'В терминалах деловой авиации подъезд к самолёту часто возможен по правилам аэропорта; иначе водитель ждёт на выходе из терминала.'),
  ('Можно ли заказать вертолёт из Ниццы в Монако?', 'Да, по запросу. Водитель может довезти вас до вертолётной площадки, а другой — встретить по прилёте.'),
  ('Можно ли лететь с животными или большим багажом?', 'Да, просто укажите это в запросе: самолёт подберут с учётом этого.'),
 ],
 related=[('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако')],
),
'zh-Hans': dict(
 tpl='zh/cannes-private-driver', hl='zh-Hans', book='/zh/#reservation', home='/zh/', brand=('', ''), foot=('', ''),
 wa='您好，我想咨询私人飞机或直升机包机报价',
 title='私人飞机与直升机包机（按需报价）｜蔚蓝海岸与巴黎｜EPS',
 desc='从尼斯、戛纳-曼德利厄或巴黎勒布尔歇出发的私人飞机或直升机，按需报价，司机直接送您到飞机旁。',
 crumbs=('导航', '首页'),
 eyebrow='私人航空 · 公务机与直升机 · 按需报价',
 h1='私人飞机与直升机按需报价，司机送您直到飞机旁',
 intro=('无论是为一场会议从巴黎飞往尼斯，乘直升机前往摩纳哥或圣特罗佩，还是去伊维萨或高雪维尔度周末：Elite Prestige Services '
        '与合作的航空经纪公司为您安排私人航班，司机将您送到飞机旁，并在目的地等候接机。通过 WhatsApp 只需一位联系人，'
        '从您家门口一直到酒店或别墅。'),
 cta='获取航班报价',
 sections=[
  ('服务流程', '<p><strong>1. 通过 WhatsApp 联系我们</strong>：出发地、目的地、日期、期望时间、乘客人数和行李数量。'
   '<strong>2. 您将收到可选机型及报价</strong>，通常在几小时内。<strong>3. 确认后</strong>，通过电子合同与航空运营商确认航班。'
   '<strong>4. 司机</strong>接您前往公务航空候机楼，尽量靠近飞机；抵达时，司机在舷梯旁或候机楼出口等候。按次预订，无需购买小时套餐或会员。</p>'),
  ('持证运营商', '<p>航班由持有航空运营人证书（AOC）的航空公司执飞，由我们的合作经纪公司从欧洲及全球数千架飞机中挑选。'
   'Elite Prestige Services 不运营飞机或直升机：我们负责对接并提供地面接送。飞行合同由您与运营商签订。</p>'),
  ('航线示例与飞行时间', table('zh-Hans')),
  ('不同行程选择哪种机型？', '<ul>'
   '<li><strong>直升机</strong>（空客 H125 / H145、莱昂纳多 AW109）：1至7名乘客，短途点对点飞行、滑雪胜地、私人庄园。</li>'
   '<li><strong>涡桨飞机</strong>（Pilatus PC-12、King Air 350）：4至8名乘客，可起降短跑道，如拉莫尔-圣特罗佩机场或高雪维尔高山机场。</li>'
   '<li><strong>轻型及中型公务机</strong>（Phenom 300、Citation CJ4、XLS+）：最多8名乘客，欧洲境内直飞航程在2小时30分以内。</li>'
   '<li><strong>远程公务机</strong>（Falcon 7X / 8X、湾流 G650、Global）：8至16名乘客，可站立的客舱，洲际不经停飞行。</li>'
   '<li><strong>支线客机</strong>（ATR 42 / 72、Embraer 145 / 190）：20至70名乘客，适合运动队、代表团和研讨会。</li>'
   '<li><strong>包机客机</strong>（空客 A320、波音 737）：100名乘客以上，适合大型会议和企业活动。</li></ul>'),
  ('蔚蓝海岸的直升机出行', '<p>从尼斯机场乘直升机，几分钟即可抵达摩纳哥、戛纳或圣特罗佩湾，避开旺季拥堵的道路。'
   '它也适合前往阿尔卑斯山滑雪胜地、酒庄或没有机场的地点。司机会在直升机场或指定地点等候，送您前往酒店、别墅或港口。'
   '如遇天气无法飞行，可改走公路：不堵车时尼斯到摩纳哥约30分钟，到戛纳约35分钟。</p>'),
  ('飞行前后的地面服务', '<p>公务航空经由私人候机楼（FBO）出行：专人接待、手续快捷，约十五分钟即可登机。司机携行李将您送至尼斯机场、'
   '戛纳-曼德利厄机场或勒布尔歇机场。机上餐食、特殊饮食和 Wi-Fi 可在报价时一并提出。</p>'),
  ('短跑道与高山机场', '<p>部分机场需要特定机型和具备资质的飞行员：高雪维尔高山机场、拉莫尔-圣特罗佩机场、锡永，或前往圣莫里茨的萨梅丹机场。'
   '涡桨飞机和部分轻型公务机可以降落；请告知最终目的地，我们为您确认可行性。</p>'),
  ('团体、球队与研讨会', '<p>企业代表团、运动队、婚礼或研讨会宾客：可包租支线客机或干线客机，载客20人至150人以上。'
   '随后由我们的司机和合作伙伴负责机场与酒店或活动场地之间的接驳。</p>'),
 ],
 faq_title='常见问题',
 faq=[
  ('私人飞机的费用是多少？', '取决于机型、航线、日期以及询价时飞机所在的位置。每次询价我们都会发送详细报价。'),
  ('最快多久可以出发？', '没有最短提前期：视飞机供应情况，可安排当天出发。越早询价，可选机型越多。'),
  ('由谁执飞？', '由我们合作经纪公司选定、持有航空运营人证书的航空公司执飞。Elite Prestige Services 负责安排询价和地面接送。'),
  ('司机能开到飞机旁吗？', '在公务航空候机楼，视机场规定通常可以开到飞机旁；否则司机在候机楼出口等候。'),
  ('可以预订从尼斯到摩纳哥的直升机吗？', '可以，按需报价。司机可送您到直升机场，另一位司机在目的地接您。'),
  ('可以携带宠物或大量行李吗？', '可以，请在询价时说明，我们会据此选择机型。'),
 ],
 related=[('/zh/cannes-private-driver/', '戛纳私人司机'), ('/zh/monaco-private-driver/', '摩纳哥私人司机')],
),
}
