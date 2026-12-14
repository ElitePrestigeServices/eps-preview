#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé château de Versailles » (nuit du 14/12/2026, priorité 1 Paris).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_14.py : versailles-tourisme.com, interieur.gouv.fr,
chateauversailles.fr). Aucun prix. Chauffeurs partenaires mentionnés.
Usage : python3 scripts/translate_pages.py scripts/translate_versailles.py"""
import os, runpy

_gdl = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_gare_de_lyon.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    d = {k: _gdl[hl][k] for k in COMMON}
    d['_who_veh'] = _gdl[hl]['sections'][-2:]
    return d


GROUP = {
    'fr': '/chauffeur-prive-versailles/',
    'en': '/en/versailles-palace-private-chauffeur/',
    'it': '/it/autista-privato-versailles/',
    'es': '/es/chofer-privado-versailles/',
    'ru': '/ru/chastnyj-shofer-versal/',
    'zh-Hans': '/zh/versailles-private-driver/',
}

T = {}

# ---------------------------------------------------------------- IT
d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un transfer con autista: Reggia di Versailles',
 title='Autista privato Reggia di Versailles da Parigi | EPS',
 desc='Autista privato per la Reggia di Versailles da Parigi, Orly, CDG o una stazione: discesa in place d’Armes, attesa e rientro all’ora scelta.',
 eyebrow='Autista privato · Reggia di Versailles',
 h1='Autista privato per la Reggia di Versailles',
 intro=('La Reggia di Versailles si trova a una ventina di chilometri a sud-ovest di Parigi. In treno bisogna raggiungere una delle '
        'stazioni di Versailles e proseguire a piedi; in auto privata l’autista vi prende in hotel, in aeroporto o in stazione e vi lascia '
        'davanti ai cancelli della Reggia, in place d’Armes. Torna a prendervi all’ora concordata, dopo il castello, i giardini o la tenuta '
        'del Trianon, per riportarvi a Parigi o accompagnarvi alla tappa successiva.'),
 cta='Prenota il mio autista per Versailles',
 sections=[
  ('Quanto dura il viaggio da Parigi?', '<p>Fuori dalle ore di punta servono in genere 25-35 minuti tra il centro di Parigi e Versailles, '
   '20-25 minuti dalla Défense. Nei giorni feriali, la mattina, le strade a ovest di Parigi sono trafficate: fissiamo l’orario di partenza '
   'perché arriviate alla Reggia all’apertura, prima dei gruppi organizzati, e non in coda.</p>'),
  ('Tunnel di Saint-Cloud (A13) chiuso verso Versailles fino a fine agosto 2027', '<p>Dal 16 novembre 2026 a fine agosto 2027 il tunnel di '
   'Saint-Cloud sull’A13 è chiuso in direzione Parigi-provincia, cioè proprio nel senso Parigi → Versailles. Le deviazioni ufficiali passano '
   'per la RD910 e poi la RN118, oppure per la RN13 e poi l’A14, e queste strade si saturano più in fretta di prima. L’autista sceglie il '
   'percorso in base al traffico del momento e tiene un margine all’andata; il senso Versailles → Parigi resta aperto per gran parte dei '
   'lavori.</p>'),
  ('Da Orly, Charles de Gaulle o una stazione di Parigi', '<p>Atterrate e volete visitare Versailles prima di andare in hotel? Su strada '
   'servono circa 35-50 minuti da Orly e da 1 h a 1 h 30 da Charles de Gaulle. L’autista segue il volo, vi aspetta nella sala arrivi con un '
   'cartello con il vostro nome e tiene i bagagli in auto durante la visita. Lo stesso vale se arrivate in TGV alla '
   '<a href="/it/autista-privato-gare-de-lyon-parigi/">Gare de Lyon</a> o in Eurostar alla '
   '<a href="/it/autista-privato-gare-du-nord-parigi/">Gare du Nord</a>.</p>'),
  ('Orari della Reggia: da verificare prima di partire', '<p>La Reggia e la tenuta del Trianon sono chiuse il lunedì, oltre che il 25 '
   'dicembre, il 1° gennaio e il 1° maggio. Il castello apre alle 9 e chiude alle 17.30 in bassa stagione, alle 18.30 in alta stagione; il '
   'Trianon apre solo a mezzogiorno. I giardini sono aperti tutti i giorni. Prenotate in anticipo la fascia d’ingresso: regoliamo l’orario '
   'del transfer su quella.</p>'),
  ('Discesa in place d’Armes e rientro quando volete', '<p>L’autista vi lascia in place d’Armes, di fronte ai cancelli della Reggia, dove '
   'si trovano anche i parcheggi per auto e pullman. Durante la visita resta a disposizione: basta un messaggio WhatsApp per anticipare o '
   'posticipare il rientro. I visitatori con disabilità possono, presentando un documento, scendere gratuitamente nella cour d’Honneur, '
   'vicino all’ingresso B: segnalatelo alla prenotazione perché l’autista si presenti lì.</p>'),
  ('Giardini, Trianon e Grandes Eaux', '<p>La tenuta è immensa: tra il castello, il Grand Canal, i Trianon e il Hameau de la Reine, una '
   'visita completa occupa facilmente tutta la giornata. Da fine marzo a fine ottobre le Grandes Eaux musicales animano le fontane nel fine '
   'settimana, e i Jardins musicaux dal martedì al venerdì; da metà giugno a metà settembre le Grandes Eaux nocturnes si svolgono il sabato '
   'sera. Quella sera l’autista vi aspetta all’uscita, a fine spettacolo, per il rientro a Parigi.</p>'),
  ('Una giornata intera con autista', '<p>Per abbinare Versailles al mattino e Parigi al pomeriggio, o Versailles e '
   '<a href="/it/autista-privato-disneyland-paris/">Disneyland Paris</a> durante un soggiorno in famiglia, un servizio a ore è spesso più '
   'semplice di transfer separati: lo stesso autista e la stessa auto restano con voi tutto il giorno. La Mercedes Classe V accoglie fino a '
   '7 passeggeri e i seggiolini per bambini sono forniti su richiesta.</p>'),
  ('Partire dalla Costa Azzurra', '<p>Lasciate Cannes, Nizza o Monaco per qualche giorno a Parigi? Organizziamo il transfer fino '
   'all’aeroporto di Nizza, poi l’accoglienza a Orly o a Charles de Gaulle e la strada verso Versailles o il vostro hotel. In TGV, i treni '
   'dalla Costa Azzurra arrivano alla Gare de Lyon, dove l’autista vi aspetta e si occupa dei bagagli.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Quanto tempo serve in auto da Parigi alla Reggia di Versailles?', 'Di solito 25-35 minuti dal centro di Parigi fuori dalle ore di punta; prevedete di più all’andata finché il tunnel di Saint-Cloud resta chiuso verso Versailles (fino a fine agosto 2027).'),
  ('La Reggia di Versailles è aperta il lunedì?', 'No: il castello e la tenuta del Trianon sono chiusi il lunedì. I giardini invece sono aperti tutti i giorni.'),
  ('Dove ci lascia l’autista a Versailles?', 'In place d’Armes, di fronte ai cancelli della Reggia. Con un documento, una persona con disabilità può scendere nella cour d’Honneur, vicino all’ingresso B.'),
  ('L’autista può aspettare durante la visita?', 'Sì, con un servizio a ore: resta sul posto o nelle vicinanze e lo avvisate su WhatsApp quando uscite.'),
  ('Si può andare direttamente dall’aeroporto di Orly a Versailles?', 'Sì, servono circa 35-50 minuti di strada. I bagagli restano in auto durante la visita.'),
  ('Chi guida durante una visita a Versailles?', 'Un autista partner professionista selezionato da Elite Prestige Services; prenotazione, assistenza e fattura restano a noi.'),
 ],
 related=[('/it/autista-privato-disneyland-paris/', 'Autista per Disneyland Paris'), ('/it/autista-privato-gare-de-lyon-parigi/', 'Autista Gare de Lyon, Parigi'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
); T['it'] = d

# ---------------------------------------------------------------- ES
d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un traslado con chófer: Palacio de Versalles',
 title='Chófer privado Palacio de Versalles desde París | EPS',
 desc='Chófer privado al Palacio de Versalles desde París, Orly, CDG o una estación: le deja en la place d’Armes, espera y vuelta a la hora elegida.',
 eyebrow='Chófer privado · Palacio de Versalles',
 h1='Chófer privado para el Palacio de Versalles',
 intro=('El Palacio de Versalles está a unos veinte kilómetros al suroeste de París. En tren hay que llegar a una de las estaciones de '
        'Versalles y terminar a pie; en coche privado, el chófer le recoge en su hotel, en el aeropuerto o en la estación y le deja ante las '
        'verjas del palacio, en la place d’Armes. Vuelve a buscarle a la hora acordada, después del palacio, los jardines o el dominio de '
        'Trianon, para llevarle de vuelta a París o a su siguiente destino.'),
 cta='Reservar mi chófer para Versalles',
 sections=[
  ('¿Cuánto se tarda desde París?', '<p>Fuera de las horas punta se tarda normalmente entre 25 y 35 minutos entre el centro de París y '
   'Versalles, y entre 20 y 25 minutos desde La Défense. Los días laborables por la mañana, las salidas al oeste de París están cargadas: '
   'fijamos la hora de salida para que llegue al palacio a la apertura, antes que los grupos, y no en pleno atasco.</p>'),
  ('Túnel de Saint-Cloud (A13) cerrado hacia Versalles hasta finales de agosto de 2027', '<p>Desde el 16 de noviembre de 2026 y hasta '
   'finales de agosto de 2027, el túnel de Saint-Cloud está cerrado en la A13 en sentido París-provincias, es decir, en el sentido París → '
   'Versalles. Los desvíos oficiales pasan por la RD910 y luego la RN118, o por la RN13 y luego la A14, y estas vías se saturan antes que '
   'de costumbre. El chófer elige el itinerario según el tráfico del momento y deja margen a la ida; el sentido Versalles → París sigue '
   'abierto durante la mayor parte de las obras.</p>'),
  ('Desde Orly, Charles de Gaulle o una estación de París', '<p>¿Aterriza y quiere visitar Versalles antes de ir al hotel? Por carretera '
   'se tarda unos 35 a 50 minutos desde Orly y de 1 h a 1 h 30 desde Charles de Gaulle. El chófer sigue su vuelo, le espera en la sala de '
   'llegadas con un cartel con su nombre y guarda el equipaje en el coche durante la visita. Lo mismo si llega en TGV a la '
   '<a href="/es/chofer-privado-gare-de-lyon-paris/">Gare de Lyon</a> o en Eurostar a la '
   '<a href="/es/chofer-privado-gare-du-nord-paris/">Gare du Nord</a>.</p>'),
  ('Horarios del palacio: compruébelos antes de salir', '<p>El palacio y el dominio de Trianon cierran los lunes, además del 25 de '
   'diciembre, el 1 de enero y el 1 de mayo. El palacio abre a las 9:00 y cierra a las 17:30 en temporada baja y a las 18:30 en temporada '
   'alta; Trianon no abre hasta las 12:00. Los jardines abren todos los días. Reserve con antelación su franja de entrada: ajustamos la '
   'hora de recogida a ella.</p>'),
  ('Le deja en la place d’Armes y vuelve cuando usted quiera', '<p>El chófer le deja en la place d’Armes, frente a las verjas del palacio, '
   'donde están también los aparcamientos de coches y autocares. Durante la visita sigue disponible: basta un mensaje de WhatsApp para '
   'adelantar o retrasar la vuelta. Los visitantes con discapacidad pueden, con un justificante, bajar gratis en el patio de Honor (cour '
   'd’Honneur), junto a la entrada B: indíquelo al reservar para que el chófer vaya allí.</p>'),
  ('Jardines, Trianon y Grandes Eaux', '<p>El dominio es inmenso: entre el palacio, el Gran Canal, los Trianon y la Aldea de la Reina, una '
   'visita completa ocupa fácilmente todo el día. De finales de marzo a finales de octubre, las Grandes Eaux musicales animan las fuentes '
   'los fines de semana, y los Jardins musicaux de martes a viernes; de mediados de junio a mediados de septiembre, las Grandes Eaux '
   'nocturnes se celebran el sábado por la noche. Esa noche el chófer le espera a la salida, al final del espectáculo, para volver a '
   'París.</p>'),
  ('Un día entero con chófer', '<p>Para combinar Versalles por la mañana y París por la tarde, o Versalles y '
   '<a href="/es/chofer-privado-disneyland-paris/">Disneyland Paris</a> en un viaje en familia, un servicio por horas suele ser más sencillo '
   'que varios traslados: el mismo chófer y el mismo coche le acompañan todo el día. La Mercedes Clase V lleva hasta 7 pasajeros y las '
   'sillas infantiles se facilitan a petición.</p>'),
  ('Venir desde la Costa Azul', '<p>¿Sale de Cannes, Niza o Mónaco para pasar unos días en París? Organizamos el traslado al aeropuerto de '
   'Niza, la recepción en Orly o Charles de Gaulle y la ruta hasta Versalles o su hotel. En TGV, los trenes de la Costa Azul llegan a la '
   'Gare de Lyon, donde el chófer le espera y se ocupa del equipaje.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('¿Cuánto se tarda en coche de París al Palacio de Versalles?', 'Normalmente entre 25 y 35 minutos desde el centro de París fuera de las horas punta; cuente con más tiempo a la ida mientras el túnel de Saint-Cloud siga cerrado hacia Versalles (hasta finales de agosto de 2027).'),
  ('¿Abre el Palacio de Versalles los lunes?', 'No: el palacio y el dominio de Trianon cierran los lunes. Los jardines, en cambio, abren todos los días.'),
  ('¿Dónde nos deja el chófer en Versalles?', 'En la place d’Armes, frente a las verjas del palacio. Con justificante, una persona con discapacidad puede bajar en el patio de Honor, junto a la entrada B.'),
  ('¿Puede esperar el chófer durante la visita?', 'Sí, con un servicio por horas: se queda en el lugar o cerca y usted le avisa por WhatsApp al salir.'),
  ('¿Se puede ir directamente del aeropuerto de Orly a Versalles?', 'Sí, son unos 35 a 50 minutos por carretera. El equipaje se queda en el coche durante la visita.'),
  ('¿Quién conduce en una visita a Versalles?', 'Un chófer colaborador profesional seleccionado por Elite Prestige Services; la reserva, el seguimiento y la factura siguen a nuestro cargo.'),
 ],
 related=[('/es/chofer-privado-disneyland-paris/', 'Chófer a Disneyland Paris'), ('/es/chofer-privado-gare-de-lyon-paris/', 'Chófer Gare de Lyon, París'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
); T['es'] = d

# ---------------------------------------------------------------- RU
d = base('ru'); d.update(
 wa='Здравствуйте, хочу узнать стоимость трансфера с шофёром: Версальский дворец',
 title='Частный шофёр в Версальский дворец из Парижа | EPS',
 desc='Частный шофёр в Версаль из Парижа, Орли, Шарль-де-Голля или с вокзала: высадка на площади Арм, ожидание и возвращение в удобное время.',
 eyebrow='Частный шофёр · Версальский дворец',
 h1='Частный шофёр в Версальский дворец',
 intro=('Версальский дворец находится примерно в двадцати километрах к юго-западу от Парижа. На поезде нужно доехать до одного из '
        'вокзалов Версаля и дальше идти пешком; на частном автомобиле шофёр забирает вас из отеля, аэропорта или с вокзала и высаживает у '
        'ворот дворца, на площади Арм (place d’Armes). В условленное время он возвращается за вами — после дворца, садов или Трианона — и '
        'отвозит обратно в Париж или к следующему пункту программы.'),
 cta='Заказать шофёра в Версаль',
 sections=[
  ('Сколько ехать из Парижа?', '<p>Вне часов пик дорога от центра Парижа до Версаля обычно занимает 25–35 минут, от Дефанса — 20–25 '
   'минут. По утрам в будни выезды на запад Парижа загружены, поэтому мы назначаем время выезда так, чтобы вы были у дворца к открытию, '
   'раньше экскурсионных групп, а не в пробке.</p>'),
  ('Туннель Сен-Клу (A13) закрыт в сторону Версаля до конца августа 2027 года', '<p>С 16 ноября 2026 года до конца августа 2027 года '
   'туннель Сен-Клу на трассе A13 закрыт в направлении из Парижа в регионы, то есть именно в направлении Париж → Версаль. Официальные '
   'объезды идут по RD910, затем по RN118, или по RN13, затем по A14, и эти дороги заполняются быстрее, чем раньше. Шофёр выбирает '
   'маршрут по текущей ситуации на дорогах и закладывает запас времени на дорогу туда; направление Версаль → Париж остаётся открытым '
   'большую часть работ.</p>'),
  ('Из Орли, Шарль-де-Голля или с парижского вокзала', '<p>Прилетаете и хотите посетить Версаль до заселения в отель? По дороге из '
   'Орли около 35–50 минут, из Шарль-де-Голля — от 1 часа до 1 ч 30 мин. Шофёр отслеживает ваш рейс, встречает в зале прилёта с табличкой '
   'с вашим именем, а багаж во время экскурсии остаётся в машине. Так же — при приезде на TGV на '
   '<a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">Лионский вокзал</a> или на «Евростаре» на '
   '<a href="/ru/chastnyj-shofer-gare-du-nord-parizh/">Северный вокзал</a>.</p>'),
  ('Часы работы дворца: проверьте перед поездкой', '<p>Дворец и Трианон закрыты по понедельникам, а также 25 декабря, 1 января и 1 мая. '
   'Дворец открывается в 9:00 и закрывается в 17:30 в низкий сезон и в 18:30 в высокий; Трианон открывается только в 12:00. Сады открыты '
   'ежедневно. Забронируйте время входа заранее — мы подстроим под него время подачи автомобиля.</p>'),
  ('Высадка на площади Арм и возвращение, когда вам удобно', '<p>Шофёр высаживает вас на площади Арм, напротив ворот дворца, где '
   'находятся и стоянки для автомобилей и автобусов. Во время экскурсии он остаётся на связи: достаточно сообщения в WhatsApp, чтобы '
   'перенести время возвращения раньше или позже. Посетителей с инвалидностью при наличии подтверждающего документа можно бесплатно '
   'высадить в Парадном дворе (cour d’Honneur), у входа B: сообщите об этом при бронировании, чтобы шофёр подъехал туда.</p>'),
  ('Сады, Трианон и фонтаны', '<p>Территория огромна: дворец, Большой канал, Трианоны и Деревушка королевы — полный осмотр легко '
   'занимает весь день. С конца марта до конца октября по выходным проходит музыкальное шоу фонтанов (Grandes Eaux musicales), со '
   'вторника по пятницу — «Музыкальные сады»; с середины июня до середины сентября по субботам вечером устраивают ночное шоу фонтанов. '
   'В такой вечер шофёр ждёт вас у выхода после окончания шоу, чтобы отвезти обратно в Париж.</p>'),
  ('Целый день с шофёром', '<p>Чтобы совместить Версаль утром и Париж днём или Версаль и '
   '<a href="/ru/chastnyj-shofer-disnejlend-parizh/">Диснейленд Париж</a> во время семейной поездки, почасовая аренда часто удобнее '
   'отдельных трансферов: весь день с вами один и тот же шофёр и автомобиль. Mercedes V-Class вмещает до 7 пассажиров, детские кресла '
   'предоставляются по запросу.</p>'),
  ('Из Лазурного Берега', '<p>Едете из Канн, Ниццы или Монако на несколько дней в Париж? Мы организуем трансфер в аэропорт Ниццы, '
   'встречу в Орли или Шарль-де-Голле и дорогу до Версаля или вашего отеля. Поезда TGV с Лазурного Берега прибывают на Лионский вокзал, '
   'где шофёр встретит вас и позаботится о багаже.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Сколько ехать на машине из Парижа до Версальского дворца?', 'Обычно 25–35 минут от центра Парижа вне часов пик; на дорогу туда закладывайте больше, пока туннель Сен-Клу закрыт в сторону Версаля (до конца августа 2027 года).'),
  ('Открыт ли Версальский дворец по понедельникам?', 'Нет: дворец и Трианон по понедельникам закрыты. Сады при этом открыты каждый день.'),
  ('Где шофёр высадит нас в Версале?', 'На площади Арм, напротив ворот дворца. При наличии документа человека с инвалидностью можно высадить в Парадном дворе, у входа B.'),
  ('Может ли шофёр подождать во время экскурсии?', 'Да, при почасовой аренде: он остаётся на месте или поблизости, а вы пишете ему в WhatsApp, когда выходите.'),
  ('Можно ли поехать из аэропорта Орли прямо в Версаль?', 'Да, дорога занимает около 35–50 минут. Багаж во время экскурсии остаётся в машине.'),
  ('Кто за рулём во время поездки в Версаль?', 'Профессиональный шофёр-партнёр, отобранный Elite Prestige Services; бронирование, сопровождение и счёт остаются за нами.'),
 ],
 related=[('/ru/chastnyj-shofer-disnejlend-parizh/', 'Шофёр в Диснейленд Париж'), ('/ru/chastnyj-shofer-gare-de-lyon-parizh/', 'Шофёр на Лионском вокзале'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
); T['ru'] = d

# ---------------------------------------------------------------- ZH
d = base('zh-Hans'); d.update(
 wa='您好，我想咨询专车接送报价：凡尔赛宫',
 title='凡尔赛宫专车司机：从巴黎出发 | EPS',
 desc='从巴黎、奥利、戴高乐机场或火车站前往凡尔赛宫的专车司机：在阅兵广场下车，可等候，并按您选定的时间返程。',
 eyebrow='专车司机 · 凡尔赛宫',
 h1='凡尔赛宫专车司机',
 intro=('凡尔赛宫位于巴黎西南约二十公里处。乘火车需先到凡尔赛的某个车站，再步行前往；乘坐专车，司机会在酒店、机场或火车站接您，'
        '直接把您送到王宫大门前的阅兵广场（place d’Armes）。参观完王宫、花园或特里亚农宫后，司机按约定时间来接您，送您回巴黎或前往下一站。'),
 cta='预订凡尔赛专车',
 sections=[
  ('从巴黎出发要多久？', '<p>非高峰时段，从巴黎市中心到凡尔赛一般需要25至35分钟，从拉德芳斯出发需要20至25分钟。工作日早上巴黎西部出城道路拥堵，'
   '我们会据此安排出发时间，让您在开门时、赶在旅行团之前到达王宫，而不是堵在路上。</p>'),
  ('A13圣克卢隧道往凡尔赛方向封闭至2027年8月底', '<p>自2026年11月16日起至2027年8月底，A13高速公路上的圣克卢（Saint-Cloud）隧道'
   '在巴黎往外省方向封闭，也就是巴黎 → 凡尔赛方向。官方绕行路线为RD910转RN118，或RN13转A14，这些道路比以往更容易拥堵。'
   '司机会根据实时路况选择路线，并为去程预留时间；凡尔赛 → 巴黎方向在大部分施工期间仍然开放。</p>'),
  ('从奥利机场、戴高乐机场或巴黎火车站出发', '<p>刚下飞机，想先参观凡尔赛再去酒店？从奥利机场出发约需35至50分钟，从戴高乐机场约需1小时至1小时30分钟。'
   '司机会跟踪您的航班，在到达大厅举着写有您名字的牌子等候，参观期间行李留在车上。乘TGV抵达'
   '<a href="/zh/paris-gare-de-lyon-private-driver/">巴黎里昂火车站</a>或乘欧洲之星抵达'
   '<a href="/zh/paris-gare-du-nord-private-driver/">巴黎北站</a>也是一样。</p>'),
  ('王宫开放时间：出发前请确认', '<p>王宫和特里亚农宫每周一闭馆，12月25日、1月1日和5月1日也不开放。王宫9:00开门，淡季17:30关门，旺季18:30关门；'
   '特里亚农宫中午12:00才开放。花园每天开放。请提前预订入场时段，我们会据此安排接送时间。</p>'),
  ('在阅兵广场下车，返程时间由您决定', '<p>司机在王宫大门对面的阅兵广场让您下车，汽车和大巴停车场也在这里。参观期间司机随时待命：'
   '发一条WhatsApp消息即可提前或推迟返程。残障人士凭证明可免费在荣誉庭院（cour d’Honneur）B入口附近下车：预订时请告知，司机会直接开到那里。</p>'),
  ('花园、特里亚农宫与音乐喷泉', '<p>凡尔赛园区面积广阔：王宫、大运河、特里亚农宫和王后农庄，完整参观很容易就要一整天。每年3月底至10月底，'
   '周末有音乐喷泉表演（Grandes Eaux musicales），周二至周五为音乐花园（Jardins musicaux）；6月中旬至9月中旬，每周六晚上举行夜间喷泉表演。'
   '当晚，司机会在表演结束后在出口等候，送您回巴黎。</p>'),
  ('全天包车', '<p>想上午游凡尔赛、下午逛巴黎，或在家庭旅行中把凡尔赛和<a href="/zh/disneyland-paris-private-driver/">巴黎迪士尼乐园</a>安排在一起？'
   '按小时包车往往比分段接送更方便：同一位司机和同一辆车全天陪伴您。奔驰V级最多可乘坐7人，儿童座椅可按需提供。</p>'),
  ('从蔚蓝海岸出发', '<p>从戛纳、尼斯或摩纳哥出发去巴黎玩几天？我们可以安排送您到尼斯机场，在奥利或戴高乐机场接机，再送往凡尔赛或您的酒店。'
   '乘TGV的话，从蔚蓝海岸出发的列车抵达巴黎里昂火车站，司机会在那里接您并负责行李。</p>'),
 ] + d['_who_veh'],
 faq=[
  ('从巴黎开车到凡尔赛宫要多久？', '非高峰时段从巴黎市中心出发通常需要25至35分钟；在圣克卢隧道往凡尔赛方向封闭期间（至2027年8月底），去程请多预留时间。'),
  ('凡尔赛宫周一开放吗？', '不开放：王宫和特里亚农宫每周一闭馆，但花园每天开放。'),
  ('司机会在凡尔赛哪里让我们下车？', '在王宫大门对面的阅兵广场。残障人士凭证明可在荣誉庭院B入口附近下车。'),
  ('参观期间司机可以等候吗？', '可以，选择按小时包车即可：司机在现场或附近等候，您出来时通过WhatsApp通知他。'),
  ('可以从奥利机场直接去凡尔赛吗？', '可以，车程约35至50分钟。参观期间行李留在车上。'),
  ('凡尔赛之行由谁驾驶？', '由Elite Prestige Services精选的专业合作司机驾驶；预订、跟进和发票均由我们负责。'),
 ],
 related=[('/zh/disneyland-paris-private-driver/', '巴黎迪士尼乐园专车'), ('/zh/paris-gare-de-lyon-private-driver/', '巴黎里昂火车站专车'),
          ('/en/private-chauffeur-paris/', 'Private chauffeur Paris (EN)'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
); T['zh-Hans'] = d

for _d in T.values():
    _d.pop('_who_veh', None)
