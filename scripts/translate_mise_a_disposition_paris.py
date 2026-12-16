#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Mise à disposition avec chauffeur à Paris » (nuit du 16/12/2026, priorité 1 Paris).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_16.py). Aucun prix. Chauffeurs partenaires mentionnés.
Usage : python3 scripts/translate_pages.py scripts/translate_mise_a_disposition_paris.py"""
import os, runpy

_gdl = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_gare_de_lyon.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    d = {k: _gdl[hl][k] for k in COMMON}
    d['_who_veh'] = _gdl[hl]['sections'][-2:]
    return d


GROUP = {
    'fr': '/chauffeur-mise-a-disposition-paris/',
    'en': '/en/paris-hourly-chauffeur-hire/',
    'it': '/it/autista-privato-a-disposizione-parigi/',
    'es': '/es/chofer-privado-por-horas-paris/',
    'ru': '/ru/chastnyj-shofer-pochasovaya-arenda-parizh/',
    'zh-Hans': '/zh/paris-hourly-private-driver/',
}

T = {}

# ---------------------------------------------------------------- IT
d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un autista a disposizione a Parigi',
 title='Autista a disposizione a Parigi, a ore o a giornata | EPS',
 desc='Autista privato a disposizione a Parigi, a ore o a giornata: riunioni, shopping, musei, serate, Giverny o Champagne. Preventivo prima di prenotare.',
 eyebrow='Autista privato · A disposizione a Parigi',
 h1='Autista a disposizione a Parigi, a ore o per l’intera giornata',
 intro=('Tre appuntamenti in tre quartieri diversi, una giornata di shopping, un museo e poi la cena: a Parigi, chiamare un’auto a ogni tappa '
        'fa perdere tempo. Con il servizio a disposizione, auto e autista sono riservati a voi per la durata scelta. L’autista vi aspetta '
        'mentre siete impegnati, le borse restano a bordo e il programma può cambiare strada facendo.'),
 cta='Richiedi un autista a disposizione',
 sections=[
  ('Transfer o autista a disposizione: cosa scegliere?', '<p>Il transfer va bene per un tragitto semplice, per esempio dall’aeroporto '
   'all’hotel. Il servizio a ore conviene quando le tappe sono più di una o l’orario di fine è incerto: una riunione che si allunga, una '
   'prova in atelier, un pranzo che non finisce più. Prenotate una durata, a partire da 2 ore, per mezza giornata, un giorno intero o più '
   'giorni di seguito, e ordinate una volta sola.</p>'),
  ('Appuntamenti di lavoro a Parigi e alla Défense', '<p>Tra il centro direzionale e La Défense, una giornata di riunioni si gioca '
   'spesso sui minuti. Inviateci l’elenco degli indirizzi, anche provvisorio: l’autista prepara l’ordine delle tappe, tiene conto delle '
   'ore di punta e vi ritrova all’uscita di ogni riunione. Tra un indirizzo e l’altro telefonate in tranquillità, e la fattura può essere '
   'intestata alla vostra azienda. Per un quartiere fieristico o un congresso, vedete la pagina '
   '<a href="/it/autista-privato-fiere-congressi-parigi/">fiere e congressi a Parigi</a>.</p>'),
  ('Shopping e musei, senza portare i pacchi', '<p>Avenue Montaigne, rue du Faubourg-Saint-Honoré, place Vendôme, il Marais, '
   'Saint-Germain-des-Prés: l’autista vi lascia davanti, aspetta nelle vicinanze e custodisce gli acquisti in auto. Qualche riferimento '
   'per i musei: il Louvre è chiuso il martedì e resta aperto fino alle 21 il mercoledì e il venerdì; il museo d’Orsay apre la sera il '
   'giovedì, fino alle 21.45. Durante le feste, dal 19 dicembre 2026 al 4 gennaio 2027, al Louvre la prenotazione dell’orario è '
   'obbligatoria: prendete prima il biglietto, poi fissate l’ora dell’autista.</p>'),
  ('Una serata a Parigi: cena, spettacolo, rientro in hotel', '<p>L’opera, un cabaret, una cena in famiglia o tra amici: all’uscita '
   'tutti cercano un’auto nello stesso momento. Con un autista prenotato per la serata, concordate in anticipo un punto d’incontro un po’ '
   'lontano dalla folla e gli scrivete su WhatsApp quando uscite. Nessuno deve guidare o cercare parcheggio, e prima di rientrare si può '
   'ancora passare dagli Champs-Élysées o dalla Torre Eiffel illuminata.</p>'),
  ('Circolare a Parigi: a cosa pensa l’autista', '<p>Dal 5 novembre 2024 il centro di Parigi (dal 1° al 4° arrondissement, escluse '
   'le isole e alcuni assi) è una zona a traffico limitato: non si può più attraversarlo in auto senza fermarsi. I taxi e le auto con '
   'conducente (VTC) sono tra i veicoli che possono ancora farlo. Sulla tangenziale (périphérique) una corsia è riservata, dal lunedì al '
   'venerdì dalle 7 alle 10.30 e dalle 16 alle 20, al car pooling, ai taxi e ai VTC in servizio. Il traffico non sparisce, ma un autista '
   'che conosce queste regole sceglie un percorso migliore di chi guida un’auto a noleggio.</p>'),
  ('Una giornata fuori Parigi: Giverny, Fontainebleau, la Champagne', '<p>Con l’autista a disposizione potete anche lasciare la città '
   'senza dipendere dagli orari dei treni:</p><ul>'
   '<li><strong>Giverny</strong>, la casa e i giardini di Claude Monet: circa 75 km sull’A13, da 1 h 15 a 1 h 30 senza traffico. I '
   'giardini chiudono in inverno (stagione 2026: dal 1° aprile al 1° novembre); verificate le date 2027 prima di prenotare.</li>'
   '<li><strong>Fontainebleau</strong>, il castello e la foresta: circa 65 km a sud di Parigi. Il castello è chiuso il martedì.</li>'
   '<li><strong>Reims ed Épernay</strong>, per la cattedrale e le maison di champagne: circa 1 h 30 fino a Reims sull’A4, poi mezz’ora '
   'fino a Épernay. Dopo una degustazione, non siete voi a guidare.</li>'
   '<li><strong>Versailles</strong>: vedete la pagina <a href="/it/autista-privato-versailles/">autista per la Reggia di '
   'Versailles</a>.</li></ul>'),
  ('Fin dall’arrivo in aeroporto o in stazione', '<p>Il servizio può iniziare appena scendete dall’aereo o dal treno: accoglienza a '
   'Charles de Gaulle, a Orly, alla <a href="/it/autista-privato-gare-de-lyon-parigi/">Gare de Lyon</a> o alla '
   '<a href="/it/autista-privato-gare-du-nord-parigi/">Gare du Nord</a>, bagagli nel bagagliaio e subito al primo appuntamento, senza '
   'passare dall’hotel. È comodo tra due voli o quando la camera è pronta solo nel pomeriggio.</p>'),
  ('Cosa indicare nella richiesta', '<p>Indicate data, ora e indirizzo di partenza, durata desiderata, numero di passeggeri e tappe '
   'previste. Aggiungete l’indirizzo finale e i bagagli, perché contano nella scelta del veicolo. Ricevete un preventivo prima di '
   'confermare. Se prevedete di superare la durata prenotata, avvisate l’autista appena possibile: il prolungamento dipende dalla sua '
   'disponibilità. Durante la <a href="/en/paris-events-calendar/">Fashion Week e le grandi fiere (EN)</a>, prenotate appena le date sono '
   'fissate.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('Qual è la durata minima per un autista a disposizione a Parigi?', 'A partire da 2 ore. Potete prenotare anche mezza giornata, un giorno intero o più giorni consecutivi.'),
  ('Si può cambiare il programma durante la giornata?', 'Sì, entro la durata prenotata e la zona concordata. Basta un messaggio WhatsApp all’autista per aggiungere o spostare una tappa; un’uscita fuori Parigi va indicata già nella richiesta.'),
  ('Posso lasciare le mie cose in auto durante un appuntamento?', 'Bagagli e acquisti possono restare a bordo mentre l’autista vi aspetta. Tenete con voi documenti e oggetti di valore.'),
  ('Un’auto con conducente può attraversare la ZTL del centro di Parigi?', 'Sì. Il Comune di Parigi include taxi e VTC tra i veicoli autorizzati ad attraversare la zona, mentre il transito è vietato alle auto private.'),
  ('Si può andare a Giverny o in Champagne e tornare in giornata?', 'Sì. Calcolate da 1 h 15 a 1 h 30 per Giverny e circa 1 h 30 per Reims, a tratta e senza traffico. Partite presto e prenotate le visite in anticipo.'),
  ('Quante persone possono viaggiare insieme?', 'Fino a 7 passeggeri nel Business Van e fino a 3 in berlina. Per un gruppo più numeroso possiamo prevedere più veicoli, secondo disponibilità.'),
 ],
 related=[('/it/autista-privato-versailles/', 'Autista per Versailles'), ('/it/autista-privato-fiere-congressi-parigi/', 'Fiere e congressi a Parigi'),
          ('/it/autista-privato-disneyland-paris/', 'Autista per Disneyland Paris'), ('/it/autista-privato-cannes/', 'Autista privato Cannes')],
); T['it'] = d

# ---------------------------------------------------------------- ES
d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un chófer por horas en París',
 title='Chófer por horas en París: medio día o día completo | EPS',
 desc='Chófer privado en París por horas o por días: reuniones, compras, museos, cenas, Giverny o Champaña. Presupuesto antes de reservar.',
 eyebrow='Chófer privado · Servicio por horas en París',
 h1='Chófer privado por horas en París, o para todo el día',
 intro=('Tres reuniones en tres distritos, un día de compras, un museo y después una cena: en París, pedir un coche en cada parada hace perder '
        'tiempo. Con el servicio por horas, el vehículo y el chófer son suyos durante el tiempo reservado. Le espera mientras usted está '
        'ocupado, sus bolsas se quedan a bordo y el programa puede cambiar sobre la marcha.'),
 cta='Solicitar un chófer por horas',
 sections=[
  ('¿Traslado o servicio por horas?', '<p>El traslado es lo indicado para un trayecto sencillo, por ejemplo del aeropuerto al hotel. El '
   'servicio por horas resulta más práctico cuando hay varias paradas o no se sabe a qué hora se terminará: una reunión que se alarga, una '
   'prueba de vestuario, una sobremesa. Reserva usted un tiempo, a partir de 2 horas, medio día, un día entero o varios días seguidos, y '
   'solo hace un pedido.</p>'),
  ('Reuniones de trabajo en París y La Défense', '<p>Entre el centro de negocios de París y La Défense, una jornada de reuniones suele '
   'depender de unos minutos. Envíenos la lista de direcciones, aunque sea provisional: el chófer organiza el orden de las paradas, tiene '
   'en cuenta las horas punta y le recoge a la salida de cada reunión. Usted habla por teléfono con calma entre una dirección y otra, y la '
   'factura puede emitirse a nombre de su empresa. Para un recinto ferial o un congreso, vea nuestra página de '
   '<a href="/es/chofer-privado-ferias-congresos-paris/">ferias y congresos en París</a>.</p>'),
  ('Compras y museos, sin cargar con las bolsas', '<p>Avenue Montaigne, rue du Faubourg-Saint-Honoré, place Vendôme, Le Marais, '
   'Saint-Germain-des-Prés: el chófer le deja, espera cerca y guarda sus compras en el vehículo entre una parada y otra. Algunos datos para '
   'los museos: el Louvre cierra los martes y abre hasta las 21 h los miércoles y viernes; el museo de Orsay abre los jueves hasta las '
   '21.45 h. En Navidad, del 19 de diciembre de 2026 al 4 de enero de 2027, es obligatorio reservar franja horaria en el Louvre: compre '
   'primero la entrada y después fije la hora del chófer.</p>'),
  ('Una noche en París: cena, espectáculo y vuelta al hotel', '<p>Una ópera, un cabaret, una cena en familia o entre amigos: a la salida, '
   'todo el mundo busca coche a la vez. Con un chófer reservado para la noche, se acuerda de antemano un punto de encuentro algo apartado '
   'de la multitud y usted le escribe por WhatsApp al salir. Nadie tiene que conducir ni buscar aparcamiento, y todavía se puede pasar por '
   'los Campos Elíseos o la torre Eiffel iluminada antes de volver.</p>'),
  ('Circular por París: de lo que se ocupa el chófer', '<p>Desde el 5 de noviembre de 2024, el centro de París (distritos 1 a 4, salvo las '
   'islas y algunos ejes) es una zona de tráfico limitado: ya no se puede cruzar en coche sin detenerse en ella. Los taxis y los VTC están '
   'entre los vehículos que conservan ese derecho de paso. En la circunvalación (périphérique), un carril se reserva de lunes a viernes, de '
   '7 a 10.30 h y de 16 a 20 h, a los coches compartidos, los taxis y los VTC en servicio. Los atascos no desaparecen, pero un chófer que '
   'conoce estas reglas elige mejor la ruta que un visitante al volante de un coche de alquiler.</p>'),
  ('Un día fuera de París: Giverny, Fontainebleau, Champaña', '<p>El servicio por horas también permite salir de la ciudad sin depender de '
   'los horarios del tren:</p><ul>'
   '<li><strong>Giverny</strong>, la casa y los jardines de Claude Monet: unos 75 km por la A13, entre 1 h 15 y 1 h 30 sin atascos. Los '
   'jardines cierran en invierno (temporada 2026: del 1 de abril al 1 de noviembre); compruebe las fechas de 2027 antes de reservar.</li>'
   '<li><strong>Fontainebleau</strong>, su palacio y su bosque: unos 65 km al sur de París. El palacio cierra los martes.</li>'
   '<li><strong>Reims y Épernay</strong>, por la catedral y las casas de champán: alrededor de 1 h 30 hasta Reims por la A4 y media hora '
   'más hasta Épernay. Después de una cata, no conduce usted.</li>'
   '<li><strong>Versalles</strong>: vea nuestra página <a href="/es/chofer-privado-versailles/">chófer al Palacio de '
   'Versalles</a>.</li></ul>'),
  ('Desde su llegada al aeropuerto o a la estación', '<p>El servicio puede empezar en cuanto baja del avión o del tren: recogida en Charles '
   'de Gaulle, en Orly, en la <a href="/es/chofer-privado-gare-de-lyon-paris/">Gare de Lyon</a> o en la '
   '<a href="/es/chofer-privado-gare-du-nord-paris/">Gare du Nord</a>, equipaje al maletero y directo a la primera cita sin pasar por el '
   'hotel. Es útil entre dos vuelos o cuando la habitación no está lista hasta la tarde.</p>'),
  ('Qué incluir en su solicitud', '<p>Indique la fecha, la hora y la dirección de salida, la duración deseada, el número de pasajeros y las '
   'paradas previstas. Añada la dirección final y el equipaje, porque influyen en la elección del vehículo. Recibirá un presupuesto antes de '
   'confirmar. Si va a superar el tiempo reservado, avise al chófer en cuanto lo sepa: la ampliación depende de su disponibilidad. Durante '
   'la <a href="/en/paris-events-calendar/">Fashion Week y las grandes ferias (EN)</a>, reserve en cuanto tenga las fechas.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('¿Cuál es la duración mínima de un chófer por horas en París?', 'A partir de 2 horas. También puede reservar medio día, un día entero o varios días seguidos.'),
  ('¿Se puede cambiar el programa durante el día?', 'Sí, dentro del tiempo reservado y de la zona acordada. Basta un mensaje de WhatsApp al chófer para añadir o mover una parada; una salida fuera de París debe indicarse ya en la solicitud.'),
  ('¿Puedo dejar mis cosas en el vehículo durante una reunión?', 'El equipaje y las compras pueden quedarse a bordo mientras el chófer le espera. Lleve consigo los documentos y los objetos de valor.'),
  ('¿Puede un VTC cruzar la zona de tráfico limitado del centro de París?', 'Sí. El Ayuntamiento de París incluye los taxis y los VTC entre los vehículos autorizados a cruzar la zona, mientras que el tránsito está prohibido para los coches particulares.'),
  ('¿Se puede ir a Giverny o a Champaña y volver en el día?', 'Sí. Calcule entre 1 h 15 y 1 h 30 hasta Giverny y alrededor de 1 h 30 hasta Reims, por trayecto y sin atascos. Salga temprano y reserve las visitas con antelación.'),
  ('¿Cuántas personas pueden viajar juntas?', 'Hasta 7 pasajeros en el Business Van y hasta 3 en una berlina. Para un grupo mayor podemos prever varios vehículos, según disponibilidad.'),
 ],
 related=[('/es/chofer-privado-versailles/', 'Chófer al Palacio de Versalles'), ('/es/chofer-privado-ferias-congresos-paris/', 'Ferias y congresos en París'),
          ('/es/chofer-privado-disneyland-paris/', 'Chófer a Disneyland Paris'), ('/es/chofer-privado-cannes/', 'Chófer privado Cannes')],
); T['es'] = d

# ---------------------------------------------------------------- RU
d = base('ru'); d.update(
 wa='Здравствуйте! Хочу узнать стоимость: шофёр с почасовой оплатой в Париже',
 title='Аренда авто с водителем в Париже: по часам и на день | EPS',
 desc='Частный шофёр в Париже по часам или на весь день: встречи, шопинг, музеи, вечерние выходы, Живерни, Шампань. Расчёт до бронирования.',
 eyebrow='Частный шофёр · Почасовая аренда в Париже',
 h1='Автомобиль с шофёром в Париже: по часам или на весь день',
 intro=('Три встречи в трёх округах, день шопинга, музей, а потом ужин — вызывать в Париже новую машину на каждом этапе значит терять время. '
        'При почасовой аренде автомобиль и шофёр закреплены за вами на выбранный срок. Водитель ждёт, пока вы заняты, покупки остаются в '
        'машине, а программу можно менять по ходу дня.'),
 cta='Заказать шофёра по часам',
 sections=[
  ('Трансфер или почасовая аренда: что выбрать?', '<p>Трансфер подходит для простой поездки — например, из аэропорта в отель. Почасовая '
   'аренда удобнее, когда остановок несколько или неизвестно, во сколько вы освободитесь: совещание затянулось, примерка, долгий обед. Вы '
   'бронируете время — от 2 часов, на полдня, на день или на несколько дней подряд — и оформляете заказ один раз.</p>'),
  ('Деловые встречи в Париже и Дефансе', '<p>Между деловым центром Парижа и Дефансом расписание встреч часто держится на нескольких минутах. '
   'Пришлите список адресов, пусть даже предварительный: водитель продумает порядок поездок, учтёт часы пик и встретит вас после каждой '
   'встречи. Между адресами можно спокойно поговорить по телефону, а счёт при необходимости выставляется на вашу компанию. О выставочных '
   'центрах и конгрессах читайте на странице <a href="/ru/chastnyj-shofer-vystavki-kongressy-parizh/">выставки и конгрессы в '
   'Париже</a>.</p>'),
  ('Шопинг и музеи — без пакетов в руках', '<p>Авеню Монтень, улица Фобур-Сент-Оноре, Вандомская площадь, Маре, Сен-Жермен-де-Пре: шофёр '
   'высаживает вас, ждёт поблизости и хранит покупки в машине. Несколько ориентиров по музеям: Лувр закрыт по вторникам, а по средам и '
   'пятницам работает до 21:00; музей Орсе по четвергам открыт до 21:45. В праздничные дни, с 19 декабря 2026 года по 4 января 2027 года, '
   'вход в Лувр — только по предварительной записи на определённое время: сначала купите билет, затем назначайте время шофёру.</p>'),
  ('Вечер в Париже: ужин, спектакль, возвращение в отель', '<p>Опера, кабаре, ужин с семьёй или друзьями — после окончания все ищут машину '
   'одновременно. Если шофёр заказан на вечер, вы заранее договариваетесь о месте встречи чуть в стороне от толпы и пишете ему в WhatsApp, '
   'когда выходите. Никому не нужно садиться за руль и искать парковку, а по дороге в отель ещё можно проехать по Елисейским Полям или мимо '
   'подсвеченной Эйфелевой башни.</p>'),
  ('Движение в Париже: что берёт на себя шофёр', '<p>С 5 ноября 2024 года центр Парижа (округа с 1-го по 4-й, кроме островов и некоторых '
   'магистралей) — зона ограниченного движения: проезжать её насквозь без остановки нельзя. Такси и автомобили с водителем (VTC) входят в '
   'число машин, которым это по-прежнему разрешено. На кольцевой дороге (périphérique) одна полоса по будням с 7:00 до 10:30 и с 16:00 до '
   '20:00 отведена для машин с попутчиками, такси и VTC с пассажирами. Пробки от этого не исчезают, но водитель, который знает эти правила, '
   'выберет маршрут лучше, чем турист на арендованной машине.</p>'),
  ('День за городом: Живерни, Фонтенбло, Шампань', '<p>С шофёром на день можно выехать из Парижа и не зависеть от расписания поездов:</p><ul>'
   '<li><strong>Живерни</strong>, дом и сады Клода Моне: около 75 км по трассе A13, 1 ч 15 мин — 1 ч 30 мин без пробок. Зимой сады закрыты '
   '(сезон 2026 года — с 1 апреля по 1 ноября); даты на 2027 год уточните до бронирования.</li>'
   '<li><strong>Фонтенбло</strong>, дворец и лес: около 65 км к югу от Парижа. Дворец закрыт по вторникам.</li>'
   '<li><strong>Реймс и Эперне</strong>, собор и дома шампанских вин: около 1 ч 30 мин до Реймса по трассе A4 и ещё полчаса до Эперне. После '
   'дегустации за руль садитесь не вы.</li>'
   '<li><strong>Версаль</strong>: см. страницу <a href="/ru/chastnyj-shofer-versal/">шофёр в Версальский дворец</a>.</li></ul>'),
  ('Сразу из аэропорта или с вокзала', '<p>Аренда может начаться, как только вы сошли с самолёта или поезда: встречаем в Шарль-де-Голле, Орли, '
   'на <a href="/ru/chastnyj-shofer-gare-de-lyon-parizh/">Лионском</a> или '
   '<a href="/ru/chastnyj-shofer-gare-du-nord-parizh/">Северном вокзале</a>, грузим багаж и едем сразу на первую встречу, не заезжая в отель. '
   'Это удобно между двумя рейсами или если номер будет готов только после обеда.</p>'),
  ('Что указать в запросе', '<p>Напишите дату, время и адрес подачи, нужную продолжительность, число пассажиров и планируемые остановки. '
   'Добавьте конечный адрес и количество багажа: от этого зависит выбор автомобиля. Вы получите расчёт до подтверждения заказа. Если вы не '
   'укладываетесь в забронированное время, предупредите водителя как можно раньше: продление зависит от его занятости. На '
   '<a href="/en/paris-events-calendar/">Неделю моды и крупные выставки (EN)</a> бронируйте сразу, как только определились с датами.</p>'),
 ] + d['_who_veh'],
 faq=[
  ('На какой минимальный срок можно взять машину с шофёром в Париже?', 'От 2 часов. Можно также забронировать полдня, целый день или несколько дней подряд.'),
  ('Можно ли менять программу в течение дня?', 'Да, в пределах забронированного времени и согласованной зоны. Чтобы добавить или перенести остановку, достаточно написать водителю в WhatsApp; о поездке за город нужно сообщить уже в запросе.'),
  ('Можно ли оставить вещи в машине на время встречи?', 'Багаж и покупки могут остаться в машине, пока водитель вас ждёт. Документы и ценные вещи держите при себе.'),
  ('Может ли машина с водителем проехать через зону ограниченного движения в центре Парижа?', 'Да. Мэрия Парижа относит такси и VTC к транспорту, которому разрешено пересекать зону, а для частных автомобилей сквозной проезд запрещён.'),
  ('Можно ли съездить в Живерни или Шампань и вернуться в тот же день?', 'Да. До Живерни 1 ч 15 мин — 1 ч 30 мин, до Реймса около 1 ч 30 мин в одну сторону без пробок. Выезжайте пораньше и бронируйте посещения заранее.'),
  ('Сколько человек могут ехать вместе?', 'До 7 пассажиров в Business Van и до 3 в седане. Для большей группы можем подобрать несколько автомобилей при наличии.'),
 ],
 related=[('/ru/chastnyj-shofer-versal/', 'Шофёр в Версаль'), ('/ru/chastnyj-shofer-vystavki-kongressy-parizh/', 'Выставки и конгрессы в Париже'),
          ('/ru/chastnyj-shofer-disnejlend-parizh/', 'Шофёр в Диснейленд Париж'), ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах')],
); T['ru'] = d

# ---------------------------------------------------------------- ZH
d = base('zh-Hans'); d.update(
 wa='您好，我想咨询巴黎按小时包车（含司机）的报价',
 title='巴黎包车：按小时或全天，专业司机 | EPS',
 desc='巴黎专车司机按小时或全天包车：商务会面、购物、博物馆、晚宴、吉维尼或香槟区一日游。预订前先提供报价。',
 eyebrow='专车司机 · 巴黎包车',
 h1='巴黎包车：按小时或全天，由专业司机驾驶',
 intro=('一天要在三个区见三位客户，或者逛街购物、参观博物馆后再去吃晚餐：在巴黎，每到一站都重新叫车很浪费时间。'
        '选择包车，车辆和司机在您预订的时段内只为您服务。您忙的时候司机在等候，购物袋留在车上，行程也可以随时调整。'),
 cta='咨询包车服务',
 sections=[
  ('单程接送还是包车？', '<p>单程接送适合简单的路线，例如从机场到酒店。如果要停靠多个地点，或者不确定几点结束，比如会议延长、试衣、午餐吃得久一些，'
   '包车就更方便。您只需预订一段时间：2小时起，也可以是半天、全天或连续多天，一次下单即可。</p>'),
  ('巴黎市区与拉德芳斯的商务会面', '<p>在巴黎商务区与拉德芳斯之间安排一天的会议，往往差几分钟就来不及。请把地址清单发给我们，暂定的也可以：'
   '司机会安排好先后顺序，避开高峰时段，并在每场会议结束后接您。途中您可以安静地打电话，发票也可以开具公司抬头。'
   '如果是去展览中心或参加大会，请看<a href="/zh/paris-trade-show-private-driver/">巴黎展会与会议专车</a>页面。</p>'),
  ('购物与博物馆：不必自己提着大包小包', '<p>蒙田大道、圣奥诺雷市郊路、旺多姆广场、玛黑区、圣日耳曼德佩：司机送您到达后在附近等候，您买的东西留在车里。'
   '博物馆开放时间供您参考：卢浮宫周二闭馆，周三和周五开放至21:00；奥赛博物馆周四开放至21:45。节日期间，2026年12月19日至2027年1月4日，'
   '参观卢浮宫必须预约时段：请先订好门票，再确定司机的接送时间。</p>'),
  ('巴黎之夜：晚餐、演出、返回酒店', '<p>歌剧、歌舞表演、与家人朋友聚餐：散场时所有人都在同时找车。如果当晚包了车，您可以事先约定一个稍微避开人群的上车点，'
   '出来时用WhatsApp发条消息即可。没有人需要开车，也不用找停车位，回酒店前还可以绕道看看香榭丽舍大街或亮灯的埃菲尔铁塔。</p>'),
  ('巴黎市内交通：交给司机处理', '<p>自2024年11月5日起，巴黎市中心（1至4区，不含两座岛和部分主干道）成为限行区：车辆不得不停留而直接穿行。'
   '出租车和专车（VTC）属于仍可通行的车辆。在环城大道上，周一至周五7:00至10:30和16:00至20:00，有一条车道专供合乘车辆、出租车和载客中的专车使用。'
   '堵车依然会有，但熟悉这些规定的司机，比自己租车的游客更会选择路线。</p>'),
  ('巴黎周边一日游：吉维尼、枫丹白露、香槟区', '<p>包车也能让您不受火车时刻限制，轻松出城：</p><ul>'
   '<li><strong>吉维尼</strong>，莫奈故居与花园：走A13高速约75公里，不堵车时1小时15分至1小时30分。花园冬季关闭（2026年开放期为4月1日至11月1日），'
   '预订前请确认2027年的日期。</li>'
   '<li><strong>枫丹白露</strong>，城堡与森林：位于巴黎以南约65公里。城堡周二闭馆。</li>'
   '<li><strong>兰斯和埃佩尔奈</strong>，大教堂与香槟酒庄：走A4高速到兰斯约1小时30分，再到埃佩尔奈约半小时。品酒之后，不用您自己开车。</li>'
   '<li><strong>凡尔赛</strong>：请看<a href="/zh/versailles-private-driver/">凡尔赛宫专车</a>页面。</li></ul>'),
  ('从机场或火车站就开始', '<p>包车可以从您下飞机或下火车时开始：我们在戴高乐机场、奥利机场、'
   '<a href="/zh/paris-gare-de-lyon-private-driver/">里昂火车站</a>或<a href="/zh/paris-gare-du-nord-private-driver/">巴黎北站</a>接您，'
   '行李放进后备箱，直接前往第一个约会，不必先去酒店。转机间隙，或者酒店下午才能入住时，这样安排特别实用。</p>'),
  ('咨询时请提供哪些信息', '<p>请告诉我们日期、上车时间和地址、所需时长、乘客人数以及计划停靠的地点，并注明最后的目的地和行李数量，'
   '因为这会影响车型的选择。确认之前您会先收到报价。如果会超出预订时长，请尽早告诉司机，能否延长取决于他当天的安排。'
   '<a href="/en/paris-events-calendar/">时装周和大型展会（英文）</a>期间，日期一确定就请预订。</p>'),
 ] + d['_who_veh'],
 faq=[
  ('巴黎包车最少要订多长时间？', '2小时起。也可以预订半天、全天或连续多天。'),
  ('当天可以更改行程吗？', '可以，但须在预订时长和约定区域之内。给司机发一条WhatsApp消息，就能增加或调整停靠点；如需出城，请在咨询时提前说明。'),
  ('开会时可以把东西留在车上吗？', '司机等候期间，行李和购物袋可以留在车上。证件和贵重物品请随身携带。'),
  ('专车可以穿行巴黎市中心的限行区吗？', '可以。巴黎市政府把出租车和专车（VTC）列为可以穿行该区域的车辆，而私家车不得穿行。'),
  ('去吉维尼或香槟区，当天能往返吗？', '可以。不堵车时，单程到吉维尼约1小时15分至1小时30分，到兰斯约1小时30分。建议早点出发，并提前预约参观。'),
  ('一辆车最多可以坐几个人？', 'Business Van最多7位乘客，轿车最多3位。人数更多时，我们可视车辆情况安排多辆车。'),
 ],
 related=[('/zh/versailles-private-driver/', '凡尔赛宫专车司机'), ('/zh/paris-trade-show-private-driver/', '巴黎展会与会议专车'),
          ('/zh/disneyland-paris-private-driver/', '巴黎迪士尼乐园专车'), ('/zh/cannes-private-driver/', '戛纳专车司机')],
); T['zh-Hans'] = d

for _d in T.values():
    _d.pop('_who_veh', None)
