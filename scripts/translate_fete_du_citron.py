#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Versions IT / ES / RU / ZH de la page « Chauffeur pour la Fête du Citron à Menton » (nuit du 17/12/2026, priorité 3).
Mêmes faits que la version FR (sources dans scripts/pages_2026_12_17.py). Aucun prix.
Usage : python3 scripts/translate_pages.py scripts/translate_fete_du_citron.py"""
import os, runpy

_eq = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'translate_equipages.py'))['T']
COMMON = ('tpl', 'hl', 'book', 'home', 'brand', 'foot', 'crumbs', 'faq_title')


def base(hl):
    return {k: _eq[hl][k] for k in COMMON}


GROUP = {
    'fr': '/chauffeur-fete-du-citron-menton/',
    'en': '/en/menton-lemon-festival-private-chauffeur/',
    'it': '/it/autista-privato-festa-del-limone-mentone/',
    'es': '/es/chofer-privado-fiesta-del-limon-menton/',
    'ru': '/ru/chastnyj-shofer-festival-limonov-menton/',
    'zh-Hans': '/zh/menton-lemon-festival-private-driver/',
}

T = {}

# ---------------------------------------------------------------- IT
d = base('it'); d.update(
 wa='Buongiorno, vorrei un preventivo per un autista per la Festa del Limone a Mentone',
 title='Autista privato Festa del Limone, Mentone 2027 | EPS',
 desc='Autista privato per la Festa del Limone a Mentone, 13-28 febbraio 2027: sfilate, strade chiuse, punto di arrivo, andata e ritorno da Nizza o Cannes.',
 eyebrow='Autista privato · Festa del Limone · Mentone',
 h1='Autista privato per la Festa del Limone a Mentone',
 intro=('Dal 13 al 28 febbraio 2027 Mentone celebra i suoi agrumi con la Fête du Citron, quest’anno sul tema «Douce France». Nei giorni di '
        'sfilata una parte del centro è chiusa alle auto e i parcheggi si riempiono già al mattino. Con un autista arrivate in orario, scendete '
        'fuori dalla zona chiusa e sapete dove vi aspetta l’auto all’uscita.'),
 cta='Prenota un autista per Mentone',
 sections=[
  ('Il programma 2027', '<p>Quattro appuntamenti scandiscono la 93ª edizione:</p><ul>'
   '<li><strong>Corsi dei frutti d’oro</strong> (Corsos des fruits d’or): domenica 14, 21 e 28 febbraio, dalle 14.30 alle 16, sulla '
   'Promenade du Soleil.</li>'
   '<li><strong>Sfilate notturne</strong>: giovedì 18 e 25 febbraio, dalle 21 alle 22.15, seguite dai fuochi d’artificio alle 22.30.</li>'
   '<li><strong>Esposizione di sculture di agrumi</strong>: tutti i giorni dalle 9 alle 18 nei Jardins Biovès.</li>'
   '<li><strong>Giardini di luce</strong>: gli stessi giardini illuminati, la sera di martedì 16 e 23 e di venerdì 19 e 26 febbraio.</li>'
   '</ul><p>I biglietti sono datati e si acquistano dall’organizzatore. A metà dicembre 2026 il sito ufficiale segnalava già le tribune '
   'esaurite per tutte e tre le domeniche; restavano posti in piedi. Prendete prima i biglietti, poi prenotate l’autista, e ricontrollate '
   'gli orari su fete-du-citron.com prima di partire.</p>'),
  ('Strade chiuse: dove può lasciarvi l’autista', '<p>Durante le sfilate il traffico è interrotto, tra l’altro, in avenue Carnot, avenue '
   'Félix-Faure, place Saint-Roch, rue Adhémar-de-Lantagnac, rue Pasteur e sulla Promenade du Soleil: nessuna auto può quindi portarvi '
   'davanti alla tribuna. La zona della stazione ferroviaria e dell’autostazione è un buon riferimento: la prima è a circa 200 metri dai '
   'Jardins Biovès, la seconda a 5 minuti a piedi dalla festa. Concordiamo con voi un punto di arrivo e uno di ritrovo, che l’autista '
   'conferma il giorno stesso in base alle strade aperte.</p>'),
  ('A che ora partire?', '<p>L’organizzatore consiglia di arrivare a Mentone <strong>prima delle 11 la domenica</strong> e <strong>prima '
   'delle 18 il giovedì</strong>, quando aprono gli ingressi. Trascorsi 15 minuti dall’inizio della sfilata non si entra più. Senza '
   'traffico calcolate circa 15-25 minuti da Monaco, 35-50 minuti da Nizza e poco più di un’ora da Cannes; nei giorni di sfilata '
   'aggiungete un buon margine. Partendo da Cannes verso le 9 di domenica, resta il tempo per il centro storico e il pranzo.</p>'),
  ('Dall’aeroporto di Nizza, con le valigie', '<p>L’aeroporto di Nizza è a 42 km da Mentone. L’autista segue il volo, vi accoglie al '
   'terminal e percorre l’A8 fino all’uscita 59, a una decina di minuti dal centro. Se pensate di andare subito alla sfilata, attenzione: '
   'le valigie grandi non sono ammesse nell’area dell’evento. Meglio passare prima dall’hotel, oppure prenotare l’autista a disposizione, '
   'così i bagagli restano in auto con lui. Vedete anche la pagina <a href="/it/autista-privato-aeroporto-nizza/">autista all’aeroporto di '
   'Nizza</a>.</p>'),
  ('Il giovedì sera, senza pensare all’ultimo treno', '<p>I fuochi iniziano alle 22.30 e poi tutti ripartono insieme. È la sera in cui '
   'un’auto prenotata fa davvero la differenza, soprattutto se alloggiate a Cannes, Antibes o Saint-Jean-Cap-Ferrat. Scrivete su WhatsApp '
   'quando lasciate il lungomare e raggiungete l’autista nel punto concordato, a pochi minuti a piedi. Portate una giacca: a febbraio, dopo '
   'il tramonto, sul mare fa fresco.</p>'),
  ('Mentone e il Carnevale di Nizza nello stesso weekend', '<p>Il Carnevale di Nizza si svolge dal 9 al 28 febbraio 2027 e due weekend si '
   'prestano bene. <strong>Sabato 20 febbraio</strong>: Battaglia dei Fiori a Nizza alle 14.30 e sfilata illuminata alle 20.30, poi '
   'Mentone domenica 21. <strong>Sabato 27 febbraio</strong>: ultima Battaglia dei Fiori e serata di chiusura a Nizza, poi l’ultima sfilata '
   'di Mentone domenica 28. A Nizza i posti in piedi quest’anno sono gratuiti, ma vanno prenotati. Per gli spostamenti in città c’è la '
   'pagina <a href="/it/autista-privato-nizza/">autista privato a Nizza</a>.</p>'),
  ('Arrivare dall’Italia o allungare la giornata', '<p>Mentone è a pochi chilometri dal confine: un tragitto da Ventimiglia o da Sanremo '
   'si può organizzare su preventivo. Le sculture dei Jardins Biovès si visitano anche nei giorni feriali, quando la città è più tranquilla: '
   'giardini al mattino, pranzo nel centro storico, poi rientro passando da <a href="/it/autista-privato-monaco/">Monaco</a> o dal borgo di '
   'Èze. L’autista resta a vostra disposizione e la giornata segue il vostro ritmo.</p>'),
  ('Treno o autista?', '<p>Siamo sinceri: per due persone che alloggiano vicino a una stazione, il treno è una buona scelta. Passa circa '
   'ogni 15 minuti tra Cannes e Mentone e vi lascia vicino ai giardini. L’autista conviene a famiglie e gruppi, con bambini o con chi '
   'cammina poco, quando l’hotel o la villa è lontano dalla ferrovia, oppure la sera, per rientrare direttamente.</p>'),
  ('Veicolo', '<p>Il veicolo di Elite Prestige Services è un <strong>Mercedes Classe V</strong>: fino a 7 passeggeri, comodo per venire in '
   'famiglia o tra amici con una sola auto. Per una coppia si può proporre, secondo disponibilità, una berlina <strong>Business '
   'Class</strong> (Mercedes Classe E / EQE o equivalente) o <strong>First Class</strong> (Classe S / EQS o equivalente). Seggiolini su '
   'richiesta.</p>'),
 ],
 faq=[
  ('L’autista può lasciarci all’ingresso della sfilata?', 'No, le strade intorno al percorso sono chiuse alle auto. Vi lascia nel punto aperto più comodo, proseguite a piedi e lo ritrovate lì o in un altro punto concordato.'),
  ('Cosa succede se la sfilata viene annullata per pioggia?', 'Il Comune di Mentone può annullare o interrompere una sfilata per il maltempo, a volte poco prima dell’inizio. Scriveteci su WhatsApp: vediamo insieme se anticipare il rientro o cambiare programma.'),
  ('Le valigie possono restare in auto durante la sfilata?', 'Sì, se prenotate l’autista a disposizione, perché resta con il veicolo. Con due transfer separati è meglio lasciarle in hotel: le valigie grandi non sono ammesse nell’area.'),
  ('Accompagnate persone con mobilità ridotta?', 'Sì, avvisandoci in anticipo. Cerchiamo il punto di arrivo più vicino al vostro ingresso. Per una sedia a rotelle, indicate se è pieghevole; l’organizzatore pubblica anche una pagina sugli accessi riservati.'),
  ('Quando conviene prenotare l’autista?', 'Appena avete i biglietti, soprattutto per le tre domeniche e i due giovedì: nello stesso periodo ci sono le vacanze invernali francesi e il Carnevale di Nizza.'),
  ('Vendete i biglietti della Festa del Limone?', 'No. Elite Prestige Services si occupa solo del trasporto e non è legata all’organizzatore. I biglietti si acquistano sul sito ufficiale della festa.'),
 ],
 related=[('/it/autista-privato-monaco/', 'Autista privato Monaco'), ('/it/autista-privato-nizza/', 'Autista privato Nizza'),
          ('/it/autista-privato-cannes/', 'Autista privato Cannes'), ('/it/calendario-eventi-costa-azzurra/', 'Calendario eventi Costa Azzurra')])
T['it'] = d

# ---------------------------------------------------------------- ES
d = base('es'); d.update(
 wa='Hola, quisiera un presupuesto para un chófer para la Fiesta del Limón en Menton',
 title='Chófer privado Fiesta del Limón, Menton 2027 | EPS',
 desc='Chófer privado para la Fiesta del Limón de Menton, del 13 al 28 de febrero de 2027: desfiles, calles cortadas, punto de llegada, ida y vuelta desde Niza.',
 eyebrow='Chófer privado · Fiesta del Limón · Menton',
 h1='Chófer privado para la Fiesta del Limón de Menton',
 intro=('Del 13 al 28 de febrero de 2027, Menton celebra sus cítricos con la Fête du Citron, este año con el tema «Douce France». Los días de '
        'desfile, parte del centro se cierra al tráfico y los aparcamientos se llenan desde la mañana. Con chófer llega a tiempo, se baja fuera '
        'de la zona cortada y sabe dónde le espera el coche al terminar.'),
 cta='Reservar un chófer para Menton',
 sections=[
  ('Programa de 2027', '<p>La 93.ª edición gira en torno a cuatro citas:</p><ul>'
   '<li><strong>Desfiles de los frutos de oro</strong> (Corsos des fruits d’or): domingos 14, 21 y 28 de febrero, de 14:30 a 16:00, en la '
   'Promenade du Soleil.</li>'
   '<li><strong>Desfiles nocturnos</strong>: jueves 18 y 25 de febrero, de 21:00 a 22:15, con fuegos artificiales a las 22:30.</li>'
   '<li><strong>Exposición de esculturas de cítricos</strong>: todos los días de 9:00 a 18:00 en los jardines Biovès.</li>'
   '<li><strong>Jardines de Luz</strong>: los mismos jardines iluminados, las noches de los martes 16 y 23 y los viernes 19 y 26 de '
   'febrero.</li></ul><p>Las entradas llevan fecha y las vende el organizador. A mediados de diciembre de 2026, la web oficial ya daba por '
   'agotadas las gradas de los tres domingos, aunque quedaban plazas de pie. Consiga primero las entradas, después reserve el chófer y '
   'compruebe los horarios en fete-du-citron.com antes de salir.</p>'),
  ('Calles cortadas: dónde puede dejarle el chófer', '<p>Durante los desfiles se corta el tráfico, entre otras, en la avenue Carnot, la '
   'avenue Félix-Faure, la place Saint-Roch, la rue Adhémar-de-Lantagnac, la rue Pasteur y la Promenade du Soleil, así que ningún coche '
   'puede llevarle hasta su grada. La zona de las estaciones es una buena referencia: la de tren está a unos 200 metros de los jardines '
   'Biovès y la de autobuses, a 5 minutos a pie de la fiesta. Acordamos con usted un punto de llegada y otro de recogida, y el chófer los '
   'confirma ese mismo día según las calles abiertas.</p>'),
  ('¿A qué hora salir?', '<p>El organizador aconseja llegar a Menton <strong>antes de las 11:00 los domingos</strong> y <strong>antes de las '
   '18:00 los jueves</strong>, cuando abren las puertas. Pasados 15 minutos del inicio del desfile ya no se puede entrar. Sin tráfico, '
   'calcule entre 15 y 25 minutos desde Mónaco, entre 35 y 50 desde Niza y algo más de una hora desde Cannes; los días de desfile, añada un '
   'margen amplio. Si sale de Cannes hacia las 9:00 un domingo, tendrá tiempo de pasear por el casco antiguo y comer antes.</p>'),
  ('Desde el aeropuerto de Niza, con maletas', '<p>El aeropuerto de Niza está a 42 km de Menton. El chófer sigue su vuelo, le recibe en la '
   'terminal y toma la A8 hasta la salida 59, a unos diez minutos del centro. Si piensa ir directamente al desfile, tenga en cuenta que '
   'no se admiten maletas grandes en el recinto. Lo más sencillo es pasar antes por el hotel o reservar el chófer por horas, para que el '
   'equipaje se quede en el vehículo con él. Más detalles en <a href="/es/chofer-privado-aeropuerto-niza/">chófer en el aeropuerto de '
   'Niza</a>.</p>'),
  ('El jueves por la noche, sin mirar el reloj', '<p>Los fuegos empiezan a las 22:30 y después todo el mundo se marcha a la vez. Es la noche '
   'en la que más se agradece un coche reservado, sobre todo si se aloja en Cannes, Antibes o Saint-Jean-Cap-Ferrat. Envíe un WhatsApp al '
   'salir del paseo marítimo y reúnase con el chófer en el punto acordado, a pocos minutos a pie. Lleve una chaqueta: en febrero refresca '
   'junto al mar al caer la noche.</p>'),
  ('Menton y el Carnaval de Niza en un mismo fin de semana', '<p>El Carnaval de Niza se celebra del 9 al 28 de febrero de 2027 y hay dos '
   'fines de semana ideales para combinarlos. <strong>Sábado 20 de febrero</strong>: Batalla de Flores en Niza a las 14:30 y desfile '
   'iluminado a las 20:30; el domingo 21, desfile en Menton. <strong>Sábado 27 de febrero</strong>: última Batalla de Flores y noche de '
   'clausura en Niza; el domingo 28, último desfile en Menton. En Niza, las zonas de pie son gratuitas este año, pero hay que reservar. '
   'Vea también <a href="/es/chofer-privado-niza/">chófer privado en Niza</a>.</p>'),
  ('Un día más completo: Mónaco, Èze o Italia', '<p>Las esculturas de los jardines Biovès también se visitan entre semana, con la ciudad más '
   'tranquila. Puede verlas por la mañana, comer en el casco antiguo y volver por <a href="/es/chofer-privado-monaco/">Mónaco</a> o por el '
   'pueblo de Èze. La frontera italiana queda a pocos kilómetros: un desvío a Ventimiglia o San Remo es posible con presupuesto previo. El '
   'chófer permanece a su disposición y usted marca el ritmo.</p>'),
  ('¿Tren o chófer?', '<p>Seamos sinceros: para dos personas alojadas cerca de una estación, el tren es buena opción. Pasa cada 15 minutos '
   'aproximadamente entre Cannes y Menton y le deja junto a los jardines. El chófer compensa para familias y grupos, con niños o con alguien '
   'que camina poco, cuando el hotel o la villa queda lejos de la vía, o de noche, para volver directamente.</p>'),
  ('Vehículo', '<p>El vehículo de Elite Prestige Services es un <strong>Mercedes Clase V</strong>: hasta 7 pasajeros, práctico para venir en '
   'familia o con amigos en un solo coche. Para una pareja puede proponerse, según disponibilidad, una berlina <strong>Business '
   'Class</strong> (Mercedes Clase E / EQE o equivalente) o <strong>First Class</strong> (Clase S / EQS o equivalente). Sillas infantiles '
   'bajo petición.</p>'),
 ],
 faq=[
  ('¿Puede el chófer dejarnos en la entrada del desfile?', 'No, las calles que rodean el recorrido están cerradas a los coches. Le deja en el punto abierto más cómodo, termina a pie y se reencuentran allí o en otro lugar acordado.'),
  ('¿Qué pasa si se cancela el desfile por lluvia?', 'El Ayuntamiento de Menton puede cancelar o interrumpir un desfile por el tiempo, a veces poco antes de empezar. Escríbanos por WhatsApp y vemos si conviene adelantar el regreso o cambiar el plan.'),
  ('¿Pueden quedarse las maletas en el coche durante el desfile?', 'Sí, si reserva el chófer por horas, porque permanece con el vehículo. Con dos traslados sueltos es mejor dejarlas en el hotel: en el recinto no se admiten maletas grandes.'),
  ('¿Atienden a personas con movilidad reducida?', 'Sí, avisándonos con antelación. Buscamos el punto de llegada más cercano a su entrada. Si hay silla de ruedas, indíquenos si se pliega; el organizador publica también una página sobre accesos y plazas reservadas.'),
  ('¿Con cuánta antelación hay que reservar el chófer?', 'En cuanto tenga las entradas, sobre todo para los tres domingos y los dos jueves: coinciden con las vacaciones de invierno francesas y con el Carnaval de Niza.'),
  ('¿Venden entradas para la Fiesta del Limón?', 'No. Elite Prestige Services se ocupa solo del transporte y no está vinculada al organizador. Las entradas se compran en la web oficial de la fiesta.'),
 ],
 related=[('/es/chofer-privado-monaco/', 'Chófer privado Mónaco'), ('/es/chofer-privado-niza/', 'Chófer privado Niza'),
          ('/es/chofer-privado-cannes/', 'Chófer privado Cannes'), ('/es/agenda-eventos-costa-azul/', 'Agenda de eventos Costa Azul')])
T['es'] = d

# ---------------------------------------------------------------- RU
d = base('ru'); d.update(
 wa='Здравствуйте! Хочу узнать стоимость поездки с шофёром на Фестиваль лимонов в Ментоне',
 title='Шофёр на Фестиваль лимонов в Ментоне 2027 | EPS',
 desc='Частный шофёр на Фестиваль лимонов в Ментоне, 13–28 февраля 2027: парады, перекрытые улицы, место высадки, поездка туда и обратно из Ниццы и Канн.',
 eyebrow='Частный шофёр · Фестиваль лимонов · Ментон',
 h1='Частный шофёр на Фестиваль лимонов в Ментоне',
 intro=('С 13 по 28 февраля 2027 года в Ментоне проходит Фестиваль лимонов (Fête du Citron), его тема в этом году — «Douce France», «Милая '
        'Франция». В дни парадов часть центра закрыта для машин, а парковки заполняются с утра. С шофёром вы приезжаете вовремя, выходите за '
        'пределами перекрытой зоны и точно знаете, где вас ждёт автомобиль.'),
 cta='Заказать шофёра в Ментон',
 sections=[
  ('Программа 2027 года', '<p>В программе 93-го фестиваля четыре главных события:</p><ul>'
   '<li><strong>Парады золотых плодов</strong> (Corsos des fruits d’or): по воскресеньям 14, 21 и 28 февраля, с 14:30 до 16:00, на '
   'набережной Promenade du Soleil.</li>'
   '<li><strong>Ночные парады</strong>: по четвергам 18 и 25 февраля, с 21:00 до 22:15, затем фейерверк в 22:30.</li>'
   '<li><strong>Выставка фигур из цитрусовых</strong>: ежедневно с 9:00 до 18:00 в садах Биовес (Jardins Biovès).</li>'
   '<li><strong>Сады света</strong>: те же сады с вечерней подсветкой, по вторникам 16 и 23 и по пятницам 19 и 26 февраля.</li></ul>'
   '<p>Билеты продаёт организатор, на каждом указана дата. В середине декабря 2026 года на официальном сайте места на трибунах на все три '
   'воскресенья уже значились распроданными, оставались стоячие. Сначала купите билеты, затем закажите шофёра и перед поездкой сверьте '
   'время на fete-du-citron.com.</p>'),
  ('Перекрытые улицы: где можно выйти', '<p>Во время парадов движение закрыто, в частности, на avenue Carnot, avenue Félix-Faure, place '
   'Saint-Roch, rue Adhémar-de-Lantagnac, rue Pasteur и на набережной Promenade du Soleil. Подъехать к самой трибуне нельзя ни на какой '
   'машине. Удобный ориентир — район вокзалов: от железнодорожного до садов Биовес около 200 метров, от автовокзала до праздника 5 минут '
   'пешком. Мы заранее согласуем с вами место высадки и место встречи, а шофёр подтверждает их в тот же день с учётом открытых улиц.</p>'),
  ('Во сколько выезжать?', '<p>Организаторы советуют быть в Ментоне <strong>до 11:00 в воскресенье</strong> и <strong>до 18:00 в '
   'четверг</strong>: в это время открываются входы. Через 15 минут после начала парада вход закрывают. Без пробок дорога занимает около '
   '15–25 минут из Монако, 35–50 минут из Ниццы и чуть больше часа из Канн; в дни парадов нужен солидный запас. Если в воскресенье выехать '
   'из Канн около 9:00, останется время на прогулку по старому городу и обед.</p>'),
  ('Из аэропорта Ниццы с багажом', '<p>От аэропорта Ниццы до Ментона 42 км. Шофёр следит за рейсом, встречает вас в терминале и едет по '
   'трассе A8 до съезда 59, оттуда до центра около десяти минут. Если вы хотите сразу попасть на парад, учтите: с большими чемоданами на '
   'территорию не пускают. Проще сначала заехать в отель или заказать автомобиль с шофёром по часам, тогда вещи останутся в машине под его '
   'присмотром. Подробнее о встрече: <a href="/ru/chastnyj-shofer-aeroport-nicca/">шофёр в аэропорту Ниццы</a>.</p>'),
  ('Вечер четверга без спешки на поезд', '<p>Фейерверк начинается в 22:30, после него все разъезжаются одновременно. Именно в этот вечер '
   'заранее заказанная машина особенно удобна, если вы живёте в Каннах, Антибе или Сен-Жан-Кап-Ферра. Напишите в WhatsApp, когда уходите с '
   'набережной, и через несколько минут пешком вы у машины. Возьмите куртку: в феврале у моря после заката прохладно.</p>'),
  ('Ментон и Карнавал в Ницце за одни выходные', '<p>Карнавал в Ницце проходит с 9 по 28 февраля 2027 года, и его легко совместить с '
   'Ментоном. <strong>Суббота, 20 февраля</strong>: Битва цветов в Ницце в 14:30 и парад с подсветкой в 20:30, а в воскресенье 21-го — парад '
   'в Ментоне. <strong>Суббота, 27 февраля</strong>: последняя Битва цветов и вечер закрытия в Ницце, а в воскресенье 28-го — последний '
   'парад в Ментоне. Стоячие места в Ницце в этом году бесплатны, но их нужно бронировать заранее.</p>'),
  ('Целый день: Монако, Эз или Италия', '<p>Фигуры из цитрусовых можно посмотреть и в будни, когда в городе спокойнее: утром сады, затем '
   'обед в старом городе и возвращение через <a href="/ru/chastnyj-shofer-monako/">Монако</a> или деревню Эз. До итальянской границы '
   'несколько километров, поездку в Вентимилью или Сан-Ремо рассчитаем по запросу. Шофёр остаётся с вами, темп дня выбираете вы.</p>'),
  ('Поезд или шофёр?', '<p>Скажем честно: если вас двое и вы живёте рядом со станцией, поезд — хороший вариант. Между Каннами и Ментоном он '
   'ходит примерно каждые 15 минут и останавливается рядом с садами. Шофёр удобнее для семьи или компании, с детьми или с теми, кому трудно '
   'много ходить, если отель или вилла далеко от железной дороги, а также вечером, чтобы сразу вернуться домой.</p>'),
  ('Автомобиль', '<p>Автомобиль Elite Prestige Services — <strong>Mercedes V-Class</strong>: до 7 пассажиров, вся семья или компания едет в '
   'одной машине. Для пары, при наличии, можно предложить седан <strong>Business Class</strong> (Mercedes E-Class / EQE или аналог) или '
   '<strong>First Class</strong> (S-Class / EQS или аналог). Детские кресла по запросу.</p>'),
 ],
 faq=[
  ('Может ли шофёр высадить нас у входа на парад?', 'Нет, улицы вокруг маршрута закрыты для машин. Он высадит вас в самом удобном открытом месте, дальше пешком, а после парада встретит там же или в другой согласованной точке.'),
  ('Что будет, если парад отменят из-за дождя?', 'Мэрия Ментона может отменить или прервать парад из-за погоды, иногда незадолго до начала. Напишите нам в WhatsApp: решим вместе, вернуться раньше или изменить программу.'),
  ('Можно ли оставить чемоданы в машине на время парада?', 'Да, если вы заказали шофёра по часам: он остаётся с автомобилем. При двух отдельных трансферах лучше оставить вещи в отеле, с большими чемоданами на территорию не пускают.'),
  ('Возите ли вы гостей с ограниченной подвижностью?', 'Да, если предупредить заранее. Мы подберём место высадки как можно ближе к вашему входу. Если есть инвалидная коляска, уточните, складывается ли она; у организатора есть отдельная страница о доступных входах и местах.'),
  ('Когда заказывать шофёра?', 'Сразу после покупки билетов, особенно на три воскресенья и два четверга: на это время приходятся зимние каникулы во Франции и Карнавал в Ницце.'),
  ('Продаёте ли вы билеты на фестиваль?', 'Нет. Elite Prestige Services занимается только поездками и не связана с организатором. Билеты продаются на официальном сайте фестиваля.'),
 ],
 related=[('/ru/chastnyj-shofer-monako/', 'Частный шофёр в Монако'), ('/ru/transfer-aeroport-nicca-monako/', 'Аэропорт Ниццы — Монако'),
          ('/ru/chastnyj-shofer-kanny/', 'Частный шофёр в Каннах'), ('/en/french-riviera-events-calendar/', 'Календарь событий Ривьеры (EN)')])
T['ru'] = d

# ---------------------------------------------------------------- ZH
d = base('zh-Hans' if 'zh-Hans' in _eq else 'zh'); d.update(
 wa='您好，我想咨询芒通柠檬节的专车报价',
 title='芒通柠檬节专车司机：巡游日期与下车地点 | EPS',
 desc='2027年2月13日至28日芒通柠檬节专车司机：花车巡游日期、封路路段、下车地点、出发时间建议，可从尼斯、戛纳或摩纳哥往返。',
 eyebrow='专车司机 · 柠檬节 · 芒通',
 h1='芒通柠檬节专车司机',
 intro=('2027年2月13日至28日，芒通举办第93届柠檬节（Fête du Citron），今年的主题是“Douce France”（甜美法兰西）。巡游当天，市中心部分道路禁止车辆通行，'
        '停车场一早就会停满。有专车司机，您可以准时到达，在封闭区域外下车，散场后也清楚车在哪里等您。'),
 cta='预订前往芒通的专车',
 sections=[
  ('2027年活动日程', '<p>本届柠檬节有四大看点：</p><ul>'
   '<li><strong>金果花车巡游</strong>（Corsos des fruits d’or）：2月14日、21日、28日（周日）14:30至16:00，地点为海滨的太阳大道（Promenade du Soleil）。</li>'
   '<li><strong>夜间巡游</strong>：2月18日、25日（周四）21:00至22:15，22:30燃放烟花。</li>'
   '<li><strong>柑橘雕塑展</strong>：每天9:00至18:00，比奥韦花园（Jardins Biovès）。</li>'
   '<li><strong>灯光花园</strong>：同一花园的夜间灯光展，2月16日、23日（周二）和19日、26日（周五）晚上。</li></ul>'
   '<p>门票由主办方出售，并注明日期。2026年12月中旬，官网显示三个周日的看台座位均已售罄，仍有站席。建议先买票，再订车，出发前在 fete-du-citron.com 核对时间。</p>'),
  ('封路路段与下车地点', '<p>巡游期间，avenue Carnot、avenue Félix-Faure、place Saint-Roch、rue Adhémar-de-Lantagnac、rue Pasteur 以及太阳大道等路段禁止通行，'
   '任何车辆都无法开到看台前。火车站和汽车站一带是方便的参照点：火车站距比奥韦花园约200米，汽车站步行5分钟可到活动现场。我们会事先与您商定下车点和接车点，'
   '当天由司机根据开放的道路再次确认。</p>'),
  ('几点出发合适？', '<p>主办方建议<strong>周日11:00前</strong>、<strong>周四18:00前</strong>到达芒通，这也是入口开放的时间。巡游开始15分钟后不再放行入场。'
   '不堵车时，从摩纳哥出发约15至25分钟，从尼斯约35至50分钟，从戛纳一个小时出头；巡游当天请多留时间。周日早上9点左右从戛纳出发，'
   '还来得及逛逛老城、吃顿午饭再看巡游。</p>'),
  ('从尼斯机场出发，带着行李', '<p>尼斯机场距芒通42公里。司机会跟踪您的航班，在航站楼接您，沿A8高速行驶至59号出口，从那里到市中心约十分钟。'
   '如果打算下飞机直接去看巡游，请注意：活动区域内不允许携带大件行李箱。最省事的办法是先去酒店，或者按小时包车，让行李留在车上由司机看管。'
   '机场接机详情请见<a href="/zh/nice-airport-private-driver/">尼斯机场专车司机</a>。</p>'),
  ('周四夜场，不用赶末班火车', '<p>烟花22:30开始，结束后所有人同时离场。这一晚提前订好车最能派上用场，尤其是住在戛纳、昂蒂布或圣让-卡普费拉的客人。'
   '离开海滨时发一条WhatsApp，步行几分钟就能到约定地点上车。请带件外套：二月的海边，日落后比较凉。</p>'),
  ('一个周末玩遍芒通柠檬节和尼斯狂欢节', '<p>尼斯狂欢节的时间是2027年2月9日至28日，有两个周末很适合一起安排。<strong>2月20日（周六）</strong>：尼斯14:30鲜花大战，'
   '20:30灯光花车巡游，次日21日去芒通看巡游。<strong>2月27日（周六）</strong>：尼斯最后一场鲜花大战和闭幕之夜，次日28日是芒通最后一场巡游。'
   '今年尼斯的站席免费，但需要提前预约。</p>'),
  ('玩上一整天：摩纳哥、埃兹或意大利', '<p>柑橘雕塑展平日也开放，城里更清静。可以上午参观花园，中午在老城用餐，回程顺路去<a href="/zh/monaco-private-driver/">摩纳哥</a>'
   '或山城埃兹（Èze）。意大利边境就在几公里外，前往文蒂米利亚或圣雷莫的行程可另行报价。司机全程随行，节奏由您决定。</p>'),
  ('坐火车还是订专车？', '<p>说实话，如果只有两个人，又住在火车站附近，坐火车就很好：戛纳与芒通之间大约每15分钟一班，下车就在花园附近。'
   '专车更适合家庭和多人同行、带孩子或有人不便久走的情况，也适合酒店或别墅离铁路较远的客人，以及晚上想直接回住处的客人。</p>'),
  ('车辆', '<p>Elite Prestige Services 的车辆是<strong>奔驰V级</strong>：最多7位乘客，一家人或几位朋友坐一辆车即可。两人出行时，可视情况安排'
   '<strong>Business Class</strong>轿车（奔驰E级 / EQE或同级）或<strong>First Class</strong>（S级 / EQS或同级）。可按需提供儿童座椅。</p>'),
 ],
 faq=[
  ('司机能把我们送到巡游入口吗？', '不能，巡游路线周边的街道禁止车辆通行。司机会在最方便的开放地点让您下车，您再步行过去，散场后在原地或约定的其他地点会合。'),
  ('如果巡游因下雨取消怎么办？', '芒通市政府可能因天气取消或中断巡游，有时临近开始才通知。请通过WhatsApp联系我们，一起商量提前返回还是调整行程。'),
  ('看巡游时行李可以放在车上吗？', '按小时包车就可以，司机会一直守着车。如果只订往返两段接送，建议把行李放在酒店，因为大件行李箱不能带入活动区域。'),
  ('行动不便的客人可以乘坐吗？', '可以，请提前告知，我们会找离您入口最近的下车点。如使用轮椅，请说明能否折叠；主办方网站也有无障碍入口和座位的说明。'),
  ('应该提前多久订车？', '拿到门票后就可以预订，尤其是三个周日和两个周四。同一时期正值法国寒假和尼斯狂欢节，用车需求很大。'),
  ('你们出售柠檬节门票吗？', '不出售。Elite Prestige Services 只提供用车服务，与主办方没有关联。门票请在柠檬节官网购买。'),
 ],
 related=[('/zh/monaco-private-driver/', '摩纳哥专车司机'), ('/zh/nice-airport-monaco-transfer/', '尼斯机场—摩纳哥接送'),
          ('/zh/cannes-private-driver/', '戛纳专车司机'), ('/en/french-riviera-events-calendar/', '蔚蓝海岸活动日历 (EN)')])
T['zh-Hans'] = d
