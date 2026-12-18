#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur privé à Villefranche-sur-Mer et Beaulieu-sur-Mer » (nuit du 18/12/2026, priorité 2).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_18.py). Aucun prix.
Usage : python3 scripts/translate_pages.py scripts/translate_villefranche_beaulieu.py"""
import os, runpy

_eq = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_equipages.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    return {k: _eq[hl][k] for k in COMMON}


GROUP = {
    'fr': '/chauffeur-prive-villefranche-sur-mer-beaulieu/',
    'en': '/en/villefranche-beaulieu-private-chauffeur/',
    'it': '/it/autista-privato-villefranche-beaulieu/',
    'es': '/es/chofer-privado-villefranche-beaulieu/',
    'ru': '/ru/chastnyj-shofer-vilfransh-bolyo/',
    'zh-Hans': '/zh/villefranche-beaulieu-private-driver/',
}

T = {}

# ---------------------------------------------------------------- IT
d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un autista a Villefranche-sur-Mer / Beaulieu-sur-Mer',
 title='Autista privato Villefranche-sur-Mer e Beaulieu | EPS',
 desc='Autista privato a Villefranche-sur-Mer e Beaulieu-sur-Mer: aeroporto di Nizza, ville e hotel, Villa Kérylos, serate a Monaco o a Nizza.',
 eyebrow='Autista privato · Villefranche-sur-Mer · Beaulieu-sur-Mer',
 h1='Autista privato a Villefranche-sur-Mer e Beaulieu-sur-Mer',
 intro=('Tra Nizza e Monaco, Villefranche-sur-Mer e Beaulieu-sur-Mer si susseguono lungo la Basse Corniche, ai due lati della penisola di '
        'Cap-Ferrat. Due piccole città sul mare, con vicoli stretti e parcheggi che si riempiono presto. L’autista vi accoglie all’aeroporto, '
        'vi porta a cena a Monaco o a Nizza e vi riaccompagna in hotel o in villa all’ora che preferite.'),
 cta='Prenota un autista',
 sections=[
  ('Due città vicine, due atmosfere', '<p><strong>Villefranche-sur-Mer</strong> sale a gradoni sopra una delle rade più belle del '
   'Mediterraneo: centro storico dalle case colorate, cittadella Saint-Elme del Cinquecento, porticciolo di pescatori e scali delle navi da '
   'crociera. <strong>Beaulieu-sur-Mer</strong>, a pochi minuti, è più residenziale: lungomare con le palme, porto turistico, casinò, due '
   'spiagge pubbliche (Baie des Fourmis e Petite Afrique) e grandi alberghi affacciati sull’acqua. Molti nostri clienti dormono in una, '
   'passano la sera nell’altra oppure a Monaco.</p>'),
  ('Dall’aeroporto di Nizza', '<p>L’aeroporto di Nizza è a una dozzina di chilometri da Villefranche. Fuori dalle ore di punta servono circa '
   '25-35 minuti per Villefranche e 30-40 minuti per Beaulieu: si attraversa Nizza e poi si segue la Basse Corniche lungo il mare. '
   'L’autista controlla il volo, vi aspetta nella sala arrivi con un cartello con il vostro nome e si occupa dei bagagli. Per una villa in '
   'collina mandateci l’indirizzo esatto e il codice del cancello: alcune strade sono molto strette e prepariamo l’accesso in anticipo.</p>'),
  ('Villefranche: dove scendere nel centro storico', '<p>Il centro storico si gira a piedi: la <strong>rue Obscure</strong>, una via '
   'medievale coperta da volte, la <strong>cappella Saint-Pierre</strong> decorata da Jean Cocteau sul porto, la cittadella con i suoi '
   'musei. Le auto non entrano nei vicoli e i parcheggi del centro sono piccoli. L’autista vi lascia il più vicino possibile, in alto sopra '
   'il centro storico o vicino al porto secondo il programma, e vi riprende nello stesso punto con un semplice messaggio WhatsApp. Per '
   'l’essenziale bastano tre o quattro ore, una giornata intera con la spiaggia.</p>'),
  ('Beaulieu: Villa Kérylos e il lungomare', '<p><strong>Villa Kérylos</strong>, ricostruzione di una casa dell’antica Grecia sulla '
   'punta des Fourmis, è la visita da non perdere: circa un’ora e mezza, con audioguida anche in italiano. Apre tutti i giorni alle 10 e '
   'chiude alle 17 da ottobre a marzo, alle 18 da aprile a settembre, tranne alcuni festivi (1° gennaio, 1° maggio, 25 dicembre). Esiste un '
   'biglietto cumulativo con Villa Ephrussi de Rothschild, a Saint-Jean-Cap-Ferrat, a pochi minuti d’auto: le due ville stanno bene nella '
   'stessa giornata. Merita una sosta anche il mercato di place Marinoni (frutta e verdura nei giorni feriali, mercato provenzale il '
   'sabato).</p>'),
  ('Rientrare la sera: attenzione ai treni', '<p>Fino al 10 dicembre 2027 SNCF Réseau consolida la galleria del Cap Roux, tra Villefranche '
   'ed Èze, e le pareti rocciose tra Beaulieu e Ventimiglia. Durante i lavori <strong>non circolano treni tra Nizza e Ventimiglia dalle 22 '
   'alle 6, nelle notti dalla domenica al giovedì</strong>; gli autobus sostitutivi fermano all’Octroi (Villefranche) e alla stazione di '
   'Beaulieu. Dopo una cena a Monaco, un concerto a Nizza o una serata al casinò, un’auto prenotata vi evita l’attesa. L’autista vi aspetta '
   'all’uscita e vi lascia davanti alla porta.</p>'),
  ('Il Combat naval fleuri, lunedì 15 febbraio 2027', '<p>Durante il Carnevale di Nizza, Villefranche organizza la sua battaglia di fiori '
   'sull’acqua: barche addobbate si lanciano garofani e mimose nel porto della Santé. Programma annunciato: sfilata per le strade dalle 11 '
   'all’Octroi, corteo di carnevale sulle banchine alle 13.30, battaglia navale alle 14, tempo permettendo. L’ingresso è gratuito, le '
   'banchine diventano pedonali dalle 11 e l’ufficio del turismo sconsiglia di venire in auto. L’autista vi lascia prima delle chiusure e '
   'vi ritrova in un punto concordato, lontano dalla folla.</p>'),
  ('Crociere, porti e yacht', '<p>La rada di Villefranche accoglie molte navi da crociera, che sbarcano i passeggeri con le lance: possiamo '
   'aspettarvi sulla banchina per una giornata lungo la costa. Anche i porti turistici della Darse (Villefranche) e di Beaulieu ricevono '
   'yacht: per proprietari, ospiti ed equipaggi diretti all’aeroporto, vedete le pagine <a href="/it/autista-privato-porti-yacht-costa-azzurra/">'
   'transfer verso i porti della Costa Azzurra</a> e <a href="/it/autista-privato-equipaggi-yacht/">transfer per equipaggi di yacht</a>.</p>'),
  ('Monaco, Èze e Nizza a pochi minuti', '<p>Da Beaulieu, Monaco si raggiunge di solito in 15-25 minuti lungo la Basse Corniche, e il '
   'borgo arroccato di Èze in una decina di minuti. Nizza e la sua città vecchia sono a 15-20 minuti da Villefranche. Con l’autista a '
   'disposizione avete l’auto per tutta la sera o la giornata: cena a <a href="/it/autista-privato-monaco/">Monaco</a>, shopping a '
   '<a href="/it/autista-privato-nizza/">Nizza</a>, pranzo sul porto di Saint-Jean-Cap-Ferrat. E l’Italia è vicina: Sanremo o il mercato del '
   'venerdì di Ventimiglia, su preventivo.</p>'),
  ('Veicolo', '<p>Il veicolo di Elite Prestige Services è un <strong>Mercedes Classe V</strong>: fino a 7 passeggeri con i bagagli, comodo '
   'per una famiglia o un gruppo di amici in villa. Per una coppia si può proporre, secondo disponibilità, una berlina <strong>Business '
   'Class</strong> (Mercedes Classe E / EQE o equivalente) o <strong>First Class</strong> (Classe S / EQS o equivalente). Seggiolini su '
   'richiesta.</p>'),
 ],
 faq=[
  ('Quanto ci vuole dall’aeroporto di Nizza a Beaulieu-sur-Mer?', 'Circa 30-40 minuti fuori dalle ore di punta, un po’ meno per Villefranche. Nel tardo pomeriggio o nei giorni di eventi a Nizza l’attraversamento della città può aggiungere un quarto d’ora; l’autista adatta il percorso.'),
  ('L’autista può lasciarci nel centro storico di Villefranche?', 'Non nei vicoli, che sono pedonali o troppo stretti. Vi lascia nel punto più vicino, in alto sopra il centro storico o vicino al porto, e vi riprende lì quando gli scrivete.'),
  ('Si possono visitare Villa Kérylos e Villa Ephrussi lo stesso giorno?', 'Sì, le due ville sono a pochi minuti d’auto. Conviene iniziare da Ephrussi al mattino, per i giardini, e vedere Kérylos nel pomeriggio; con l’autista a disposizione l’auto vi aspetta tra una visita e l’altra.'),
  ('I treni circolano la sera tra Nizza, Villefranche e Monaco?', 'Non sempre: fino al 10 dicembre 2027 la linea è interrotta dalle 22 alle 6 nelle notti dalla domenica al giovedì per lavori, con autobus sostitutivi. Per un rientro tardi è meglio prenotare un’auto.'),
  ('Venite a prendere i clienti alla stazione di Villefranche o di Beaulieu?', 'Sì, e anche alla stazione di Nice-Ville o di Monaco se arrivate in treno. Indicateci il numero del treno: l’autista segue eventuali ritardi.'),
 ],
 related=[('/it/autista-privato-monaco/', 'Autista privato Monaco'), ('/it/autista-privato-nizza/', 'Autista privato Nizza'),
          ('/it/autista-privato-aeroporto-nizza/', 'Autista all’aeroporto di Nizza'), ('/it/autista-privato-villa-costa-azzurra/', 'Autista per la vostra villa')])
T['it'] = d

# ---------------------------------------------------------------- ES
d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un chófer en Villefranche-sur-Mer / Beaulieu-sur-Mer',
 title='Chófer privado Villefranche-sur-Mer y Beaulieu | EPS',
 desc='Chófer privado en Villefranche-sur-Mer y Beaulieu-sur-Mer: aeropuerto de Niza, villas y hoteles, Villa Kérylos, noches en Mónaco o Niza.',
 eyebrow='Chófer privado · Villefranche-sur-Mer · Beaulieu-sur-Mer',
 h1='Chófer privado en Villefranche-sur-Mer y Beaulieu-sur-Mer',
 intro=('Entre Niza y Mónaco, Villefranche-sur-Mer y Beaulieu-sur-Mer se suceden por la Basse Corniche, a ambos lados de la península de '
        'Cap-Ferrat. Son dos pueblos pequeños junto al mar, con calles estrechas y aparcamientos que se llenan pronto. Su chófer le recoge en '
        'el aeropuerto, le lleva a cenar a Mónaco o a Niza y le devuelve a su hotel o a su villa cuando usted quiera.'),
 cta='Reservar un chófer',
 sections=[
  ('Dos pueblos vecinos, dos ambientes', '<p><strong>Villefranche-sur-Mer</strong> se escalona sobre una de las radas más bonitas del '
   'Mediterráneo: casco antiguo de casas de colores, ciudadela Saint-Elme del siglo XVI, pequeño puerto pesquero y escalas de cruceros. '
   '<strong>Beaulieu-sur-Mer</strong>, a pocos minutos, es más residencial: paseo marítimo con palmeras, puerto deportivo, casino, dos playas '
   'públicas (Baie des Fourmis y Petite Afrique) y grandes hoteles frente al mar. Muchos de nuestros clientes se alojan en uno y pasan las '
   'noches en el otro, o en Mónaco.</p>'),
  ('Desde el aeropuerto de Niza', '<p>El aeropuerto de Niza está a unos doce kilómetros de Villefranche. Fuera de las horas punta, cuente '
   'unos 25-35 minutos hasta Villefranche y 30-40 minutos hasta Beaulieu: se cruza Niza y luego se sigue la Basse Corniche junto al mar. El '
   'chófer sigue su vuelo, le espera en la sala de llegadas con un cartel con su nombre y se encarga del equipaje. Si su villa está en la '
   'colina, envíenos la dirección exacta y el código de la verja: algunos caminos son muy estrechos y preparamos el acceso con antelación.</p>'),
  ('Villefranche: dónde bajar en el casco antiguo', '<p>El casco antiguo se recorre a pie: la <strong>rue Obscure</strong>, una calle '
   'medieval cubierta de bóvedas, la <strong>capilla Saint-Pierre</strong> decorada por Jean Cocteau junto al puerto y la ciudadela con '
   'sus museos. Los coches no entran en las callejuelas y los aparcamientos del centro son pequeños. El chófer le deja lo más cerca posible, '
   'en la parte alta o junto al puerto según su plan, y le recoge en el mismo sitio con un simple mensaje de WhatsApp. Para lo esencial '
   'bastan tres o cuatro horas; un día entero si añade la playa.</p>'),
  ('Beaulieu: la Villa Kérylos y el paseo marítimo', '<p>La <strong>Villa Kérylos</strong>, recreación de una casa de la Grecia antigua '
   'en la punta des Fourmis, es la visita imprescindible: alrededor de una hora y media, con audioguía en español. Abre todos los días a las '
   '10 h y cierra a las 17 h de octubre a marzo y a las 18 h de abril a septiembre, salvo algunos festivos (1 de enero, 1 de mayo, 25 de '
   'diciembre). Hay una entrada combinada con la Villa Ephrussi de Rothschild, en Saint-Jean-Cap-Ferrat, a pocos minutos en coche: las dos '
   'caben bien en el mismo día. El mercado de la place Marinoni (frutas y verduras entre semana, mercado provenzal los sábados) también '
   'merece una parada.</p>'),
  ('Volver de noche: cuidado con los trenes', '<p>Hasta el 10 de diciembre de 2027, SNCF Réseau refuerza el túnel del Cap Roux, entre '
   'Villefranche y Èze, y las paredes rocosas entre Beaulieu y Ventimiglia. Durante las obras <strong>no circulan trenes entre Niza y '
   'Ventimiglia de 22 h a 6 h, las noches de domingo a jueves</strong>; los autobuses de sustitución paran en Octroi (Villefranche) y en la '
   'estación de Beaulieu. Después de una cena en Mónaco, un concierto en Niza o una noche en el casino, un coche reservado le ahorra la '
   'espera. El chófer le espera a la salida y le deja en la puerta.</p>'),
  ('El Combat naval fleuri, lunes 15 de febrero de 2027', '<p>Durante el Carnaval de Niza, Villefranche celebra su batalla de flores en el '
   'agua: barcos engalanados se lanzan claveles y mimosas en el puerto de la Santé. Programa anunciado: desfile por las calles desde las '
   '11 h en Octroi, desfile de carnaval en los muelles a las 13.30 h y combate naval a las 14 h, si el tiempo lo permite. La entrada es '
   'gratuita, los muelles son peatonales desde las 11 h y la oficina de turismo desaconseja venir en coche. El chófer le deja antes de los '
   'cortes y le recoge en un punto acordado, lejos de la multitud.</p>'),
  ('Cruceros, puertos y yates', '<p>La rada de Villefranche recibe muchos cruceros, cuyos pasajeros desembarcan en lanchas: podemos '
   'esperarle en el muelle para una jornada por la costa. Los puertos deportivos de la Darse (Villefranche) y de Beaulieu también acogen '
   'yates: para propietarios, invitados y tripulaciones que van al aeropuerto, vea nuestras páginas '
   '<a href="/es/chofer-privado-puertos-yates-costa-azul/">traslados a los puertos de la Costa Azul</a> y '
   '<a href="/es/chofer-privado-tripulaciones-yate/">traslados de tripulaciones de yates</a>.</p>'),
  ('Mónaco, Èze y Niza a pocos minutos', '<p>Desde Beaulieu, Mónaco suele estar a 15-25 minutos por la Basse Corniche y el pueblo encaramado '
   'de Èze a unos diez minutos. Niza y su casco antiguo quedan a 15-20 minutos de Villefranche. Con el chófer por horas tiene el coche toda '
   'la tarde o el día: cena en <a href="/es/chofer-privado-monaco/">Mónaco</a>, compras en <a href="/es/chofer-privado-niza/">Niza</a>, '
   'almuerzo en el puerto de Saint-Jean-Cap-Ferrat. Italia también está cerca: San Remo o el mercado de los viernes de Ventimiglia, con '
   'presupuesto previo.</p>'),
  ('Vehículo', '<p>El vehículo de Elite Prestige Services es un <strong>Mercedes Clase V</strong>: hasta 7 pasajeros con su equipaje, '
   'práctico para una familia o un grupo de amigos en una villa. Para una pareja se puede proponer, según disponibilidad, una berlina '
   '<strong>Business Class</strong> (Mercedes Clase E / EQE o similar) o <strong>First Class</strong> (Clase S / EQS o similar). Sillas '
   'infantiles bajo petición.</p>'),
 ],
 faq=[
  ('¿Cuánto se tarda del aeropuerto de Niza a Beaulieu-sur-Mer?', 'Unos 30-40 minutos fuera de las horas punta, algo menos hasta Villefranche. A última hora de la tarde o en días de eventos en Niza, cruzar la ciudad puede añadir un cuarto de hora; el chófer adapta la ruta.'),
  ('¿Puede el chófer dejarnos dentro del casco antiguo de Villefranche?', 'No en las callejuelas, que son peatonales o demasiado estrechas. Le deja en el punto más cercano, en la parte alta o junto al puerto, y le recoge allí cuando le escriba.'),
  ('¿Se pueden visitar la Villa Kérylos y la Villa Ephrussi el mismo día?', 'Sí, están a pocos minutos en coche. Conviene empezar por Ephrussi por la mañana, por los jardines, y seguir con Kérylos por la tarde; con el chófer por horas, el coche le espera entre las dos visitas.'),
  ('¿Circulan trenes por la noche entre Niza, Villefranche y Mónaco?', 'No siempre: hasta el 10 de diciembre de 2027 la línea se corta de 22 h a 6 h las noches de domingo a jueves por obras, con autobuses de sustitución. Para volver tarde, mejor reservar un coche.'),
  ('¿Recogen a los clientes en la estación de Villefranche o de Beaulieu?', 'Sí, y también en la estación de Nice-Ville o de Mónaco si llega en tren. Indíquenos el número del tren: el chófer sigue los posibles retrasos.'),
 ],
 related=[('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'), ('/es/chofer-privado-niza/', 'Chófer privado Niza'),
          ('/es/chofer-privado-aeropuerto-niza/', 'Chófer en el aeropuerto de Niza'), ('/es/chofer-privado-villa-costa-azul/', 'Chófer para su villa')])
T['es'] = d

# ---------------------------------------------------------------- RU
d = base('ru'); d.update(
 wa='Здравствуйте! Хочу заказать шофёра в Вильфранш-сюр-Мер / Больё-сюр-Мер',
 title='Частный шофёр в Вильфранш-сюр-Мер и Больё | EPS',
 desc='Частный шофёр в Вильфранш-сюр-Мер и Больё-сюр-Мер: аэропорт Ниццы, виллы и отели, вилла Керилос, вечера в Монако и Ницце.',
 eyebrow='Частный шофёр · Вильфранш-сюр-Мер · Больё-сюр-Мер',
 h1='Частный шофёр в Вильфранш-сюр-Мер и Больё-сюр-Мер',
 intro=('Между Ниццей и Монако, на Нижней Корнише, по обе стороны полуострова Кап-Ферра, стоят два небольших приморских городка — '
        'Вильфранш-сюр-Мер и Больё-сюр-Мер. Узкие улочки, маленькие парковки, которые быстро заполняются. Шофёр встретит вас в аэропорту, '
        'отвезёт на ужин в Монако или Ниццу и доставит обратно в отель или на виллу в удобное для вас время.'),
 cta='Заказать шофёра',
 sections=[
  ('Два соседних городка, два настроения', '<p><strong>Вильфранш-сюр-Мер</strong> ярусами поднимается над одной из самых красивых бухт '
   'Средиземноморья: старый город с разноцветными домами, цитадель Сент-Эльм XVI века, рыбацкий порт и стоянки круизных лайнеров. '
   '<strong>Больё-сюр-Мер</strong>, в нескольких минутах езды, — более спокойный и жилой: набережная с пальмами, яхтенный порт, казино, '
   'два городских пляжа (Бэ-де-Фурми и Птит-Африк) и большие отели у самой воды. Многие наши клиенты живут в одном городке, а вечера '
   'проводят в другом или в Монако.</p>'),
  ('Из аэропорта Ниццы', '<p>Аэропорт Ниццы находится примерно в двенадцати километрах от Вильфранша. Вне часа пик дорога занимает около '
   '25–35 минут до Вильфранша и 30–40 минут до Больё: через Ниццу, затем вдоль моря по Нижней Корнише. Шофёр следит за вашим рейсом, '
   'встречает в зале прилёта с табличкой с вашим именем и берёт на себя багаж. Если вилла стоит на холме, пришлите нам точный адрес и код '
   'ворот: некоторые дороги очень узкие, и мы заранее продумываем подъезд.</p>'),
  ('Вильфранш: где выйти в старом городе', '<p>Старый город лучше обходить пешком: <strong>улица Обскюр</strong> — средневековая '
   'улица под сводами, <strong>часовня Сен-Пьер</strong> на набережной, расписанная Жаном Кокто, цитадель с музеями. Машины в переулки '
   'не заезжают, а парковки в центре небольшие. Шофёр высадит вас как можно ближе — наверху, над старым городом, или у порта, в '
   'зависимости от планов — и заберёт там же по сообщению в WhatsApp. На главное хватит трёх-четырёх часов, с пляжем — целого дня.</p>'),
  ('Больё: вилла Керилос и набережная', '<p><strong>Вилла Керилос</strong> — воссозданный дом Древней Греции на мысе Фурми — главная '
   'достопримечательность Больё: около полутора часов, есть аудиогид на русском языке. Вилла открыта ежедневно с 10:00, закрывается в 17:00 '
   'с октября по март и в 18:00 с апреля по сентябрь, кроме некоторых праздников (1 января, 1 мая, 25 декабря). Есть общий билет с виллой '
   'Эфрусси-де-Ротшильд в Сен-Жан-Кап-Ферра, в нескольких минутах езды, — обе виллы удобно посетить за один день. Стоит заглянуть и на '
   'рынок на площади Мариони: овощи и фрукты по будням, прованский рынок по субботам.</p>'),
  ('Возвращение вечером: внимание, поезда', '<p>До 10 декабря 2027 года SNCF Réseau укрепляет туннель Кап-Ру между Вильфраншем и Эзом, '
   'а также скальные откосы между Больё и Вентимильей. На время работ <strong>поезда между Ниццей и Вентимильей не ходят с 22:00 до 6:00 '
   'в ночи с воскресенья на четверг</strong>; автобусы замены останавливаются у Октруа (Вильфранш) и у вокзала Больё. После ужина в Монако, '
   'концерта в Ницце или вечера в казино заказанная машина избавит вас от ожидания. Шофёр ждёт у выхода и довезёт до самой двери.</p>'),
  ('Цветочная морская битва, понедельник 15 февраля 2027', '<p>Во время Карнавала в Ницце Вильфранш устраивает свою битву цветов на '
   'воде: украшенные лодки забрасывают друг друга гвоздиками и мимозой в порту Санте. Объявленная программа: шествие по улицам с 11:00 у '
   'Октруа, карнавальный парад на набережных в 13:30, морская битва в 14:00, если позволит погода. Вход свободный, с 11:00 набережные '
   'становятся пешеходными, и туристический офис не советует приезжать на машине. Шофёр высадит вас до перекрытий и встретит в '
   'условленном месте подальше от толпы.</p>'),
  ('Круизы, порты и яхты', '<p>В бухту Вильфранша заходит много круизных лайнеров; пассажиров доставляют на берег на катерах, и мы можем '
   'встретить вас на причале для поездки по побережью. Яхтенные порты Дарс (Вильфранш) и Больё тоже принимают яхты: трансферы владельцев, '
   'гостей и экипажей в аэропорт описаны на страницах <a href="/ru/chastnyj-shofer-porty-yakhty-lazurnyj-bereg/">трансферы в порты '
   'Лазурного Берега</a> и <a href="/ru/chastnyj-shofer-ekipazhi-yakht/">трансферы экипажей яхт</a>.</p>'),
  ('Монако, Эз и Ницца — совсем рядом', '<p>Из Больё до Монако по Нижней Корнише обычно 15–25 минут, до деревни Эз на скале — около '
   'десяти минут. Ницца и её старый город — в 15–20 минутах от Вильфранша. С почасовой арендой машина с шофёром остаётся с вами на весь '
   'вечер или день: ужин в <a href="/ru/chastnyj-shofer-monako/">Монако</a>, покупки в Ницце, обед в порту Сен-Жан-Кап-Ферра. Италия тоже '
   'близко: Сан-Ремо или пятничный рынок в Вентимилье — по предварительному расчёту.</p>'),
  ('Автомобиль', '<p>Автомобиль Elite Prestige Services — <strong>Mercedes V-Class</strong>: до 7 пассажиров с багажом, удобно для семьи '
   'или компании друзей, живущих на вилле. Для пары, в зависимости от наличия, можно предложить седан <strong>Business Class</strong> '
   '(Mercedes E-Class / EQE или аналог) или <strong>First Class</strong> (S-Class / EQS или аналог). Детские кресла по запросу.</p>'),
 ],
 faq=[
  ('Сколько ехать из аэропорта Ниццы до Больё-сюр-Мер?', 'Около 30–40 минут вне часа пик, до Вильфранша чуть меньше. Вечером или в дни мероприятий в Ницце проезд через город может добавить четверть часа; шофёр подбирает маршрут.'),
  ('Может ли шофёр высадить нас в старом городе Вильфранша?', 'Не в самих переулках — они пешеходные или слишком узкие. Он высадит вас в ближайшей точке, наверху или у порта, и заберёт там же по вашему сообщению.'),
  ('Можно ли за один день посетить виллы Керилос и Эфрусси?', 'Да, между ними несколько минут езды. Лучше начать с Эфрусси утром, ради садов, а Керилос оставить на вторую половину дня; при почасовой аренде машина ждёт вас между визитами.'),
  ('Ходят ли вечером поезда между Ниццей, Вильфраншем и Монако?', 'Не всегда: до 10 декабря 2027 года линия закрыта с 22:00 до 6:00 в ночи с воскресенья на четверг из-за работ, вместо поездов ходят автобусы. Для позднего возвращения лучше заказать машину.'),
  ('Встречаете ли вы на вокзалах Вильфранша и Больё?', 'Да, а также на вокзале Nice-Ville или в Монако, если вы приезжаете поездом. Сообщите номер поезда — шофёр отследит задержку.'),
 ],
 related=[('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'), ('/ru/chastnyj-shofer-aeroport-nicca/', 'Шофёр в аэропорту Ниццы'),
          ('/ru/chastnyj-shofer-villa-lazurnyj-bereg/', 'Шофёр для отдыха на вилле'), ('/en/villefranche-beaulieu-private-chauffeur/', 'Villefranche & Beaulieu (EN)')])
T['ru'] = d

# ---------------------------------------------------------------- ZH
d = base('zh-Hans' if 'zh-Hans' in _eq else 'zh'); d.update(
 wa='您好，我想预订自由城（Villefranche-sur-Mer）/ 博利厄（Beaulieu-sur-Mer）的专车司机',
 title='自由城与博利厄专车司机 | EPS',
 desc='滨海自由城（Villefranche-sur-Mer）与滨海博利厄（Beaulieu-sur-Mer）专车司机：尼斯机场接送、别墅与酒店、克里洛斯别墅、摩纳哥或尼斯晚间用车。',
 eyebrow='专车司机 · 滨海自由城 · 滨海博利厄',
 h1='滨海自由城与滨海博利厄专车司机',
 intro=('在尼斯和摩纳哥之间的下滨海公路（Basse Corniche）上，滨海自由城（Villefranche-sur-Mer）和滨海博利厄（Beaulieu-sur-Mer）'
        '分列费拉角半岛两侧。两座小城依海而建，街道狭窄，停车场很快就满。司机在机场接您，送您去摩纳哥或尼斯用晚餐，再按您方便的时间送回酒店或别墅。'),
 cta='预订专车司机',
 sections=[
  ('两座相邻小城，两种氛围', '<p><strong>滨海自由城</strong>依山而建，俯瞰地中海最美的海湾之一：色彩缤纷的老城、16世纪的圣埃尔姆城堡、小渔港，'
   '还有停靠的邮轮。几分钟车程外的<strong>滨海博利厄</strong>更安静，以住宅为主：棕榈成行的海滨大道、游艇港、赌场、两处公共海滩'
   '（Baie des Fourmis 和 Petite Afrique）以及临水的大酒店。不少客人住在其中一座，晚上去另一座或摩纳哥。</p>'),
  ('从尼斯机场出发', '<p>尼斯机场距自由城约十二公里。避开高峰时，到自由城约25至35分钟，到博利厄约30至40分钟：先穿过尼斯市区，再沿海走下滨海公路。'
   '司机会跟踪您的航班，在到达大厅举牌等候，并帮您搬运行李。如果别墅在山上，请提前发来准确地址和大门密码：有些道路非常狭窄，我们会提前规划进出路线。</p>'),
  ('自由城：在老城哪里下车', '<p>老城适合步行游览：带拱顶的中世纪街道<strong>暗街（rue Obscure）</strong>、港边由让·科克托装饰的'
   '<strong>圣皮埃尔礼拜堂</strong>，以及设有博物馆的城堡。汽车无法驶入小巷，市中心停车场也很小。司机会把您送到最近的位置——老城上方或港口附近，'
   '视行程而定——之后发一条WhatsApp，就在原地接您。主要景点三四个小时即可，加上海滩可以玩一整天。</p>'),
  ('博利厄：克里洛斯别墅与海滨', '<p><strong>克里洛斯别墅（Villa Kérylos）</strong>是在蚂蚁角上按古希腊住宅复原的建筑，是博利厄必看的景点，'
   '参观约一个半小时，提供多语种语音导览。每天10:00开放，10月至3月17:00关闭，4月至9月18:00关闭，部分节假日闭馆（1月1日、5月1日、12月25日）。'
   '它与费拉角的以法罗斯·罗斯柴尔德别墅（Villa Ephrussi de Rothschild）有联票，两处相距几分钟车程，一天之内可以轻松看完。'
   '马里诺尼广场（place Marinoni）的集市也值得一逛：平日卖果蔬，周六是普罗旺斯集市。</p>'),
  ('晚上回程：留意火车停运', '<p>2027年12月10日之前，法国铁路网（SNCF Réseau）正在加固自由城与埃兹之间的 Cap Roux 隧道，以及博利厄至文蒂米利亚之间的岩壁。'
   '施工期间，<strong>周日至周四夜间22:00至次日6:00，尼斯—文蒂米利亚之间不通火车</strong>，替代巴士停靠自由城 Octroi 站和博利厄火车站。'
   '在摩纳哥吃完晚餐、在尼斯听完音乐会或在赌场度过一晚后，提前订好的车可以免去等车。司机在门口等您，直接送到住处门前。</p>'),
  ('海上鲜花大战：2027年2月15日（周一）', '<p>尼斯狂欢节期间，自由城会在海上举行鲜花大战：装饰一新的船只在 Santé 港互相抛掷康乃馨和含羞草。'
   '公布的安排：11:00起在 Octroi 一带街头巡游，13:30码头狂欢游行，14:00海上花战开始，视天气而定。活动免费，11:00起码头步行化，旅游局建议不要开车前往。'
   '司机会在封路前送您到达，结束后在避开人群的约定地点接您。</p>'),
  ('邮轮、港口与游艇', '<p>自由城海湾停靠的邮轮很多，乘客乘接驳艇上岸，我们可以在码头接您沿海岸游览。自由城的 Darse 港和博利厄港也停泊游艇：'
   '船东、宾客和船员往返机场的接送，请见<a href="/zh/french-riviera-yacht-ports-private-driver/">蔚蓝海岸港口接送</a>和'
   '<a href="/zh/yacht-crew-private-driver/">游艇船员接送</a>。</p>'),
  ('摩纳哥、埃兹和尼斯近在咫尺', '<p>从博利厄沿下滨海公路到摩纳哥通常需要15至25分钟，到山顶村庄埃兹约十分钟。从自由城到尼斯及其老城约15至20分钟。'
   '按小时包车时，司机整晚或全天随行：在<a href="/zh/monaco-private-driver/">摩纳哥</a>用晚餐、在尼斯购物、在费拉角港口吃午饭。'
   '意大利也不远：圣雷莫或文蒂米利亚周五集市，可另行报价。</p>'),
  ('车辆', '<p>Elite Prestige Services 的车辆是<strong>奔驰V级</strong>：最多可载7位乘客及行李，适合一家人或同住别墅的朋友。两人出行时，'
   '可视情况安排<strong>Business Class</strong>轿车（奔驰E级 / EQE或同级）或<strong>First Class</strong>（S级 / EQS或同级）。可按需提供儿童座椅。</p>'),
 ],
 faq=[
  ('从尼斯机场到滨海博利厄需要多久？', '避开高峰约30至40分钟，到自由城略短。傍晚或尼斯有活动的日子，穿城可能多花一刻钟，司机会调整路线。'),
  ('司机能把我们送进自由城老城吗？', '小巷里不行，那里是步行街或过于狭窄。司机会送您到最近的位置——老城上方或港口附近，您发消息后在原地接您。'),
  ('克里洛斯别墅和以法罗斯别墅可以同一天参观吗？', '可以，两处相距几分钟车程。建议上午先去以法罗斯欣赏花园，下午再看克里洛斯；按小时包车时，车会在两次参观之间等候。'),
  ('晚上尼斯、自由城和摩纳哥之间有火车吗？', '不一定：2027年12月10日之前，因施工周日至周四夜间22:00至6:00停运，改由巴士替代。晚归建议预订专车。'),
  ('你们可以在自由城或博利厄火车站接人吗？', '可以，也可以在尼斯火车站（Nice-Ville）或摩纳哥火车站接。请告诉我们车次，司机会关注晚点情况。'),
 ],
 related=[('/zh/monaco-private-driver/', '摩纳哥专车司机'), ('/zh/nice-airport-private-driver/', '尼斯机场专车司机'),
          ('/zh/french-riviera-villa-private-driver/', '别墅度假专车司机'), ('/en/villefranche-beaulieu-private-chauffeur/', '自由城与博利厄 (EN)')])
T['zh-Hans'] = d
