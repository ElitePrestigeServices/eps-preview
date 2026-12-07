# Pages de la nuit du 07/12/2026 (priorité 0 a et b, décisions d'Anthony du 06/12/2026) : FR + EN.
# a) Chauffeur privé pour votre location de villa sur la Côte d'Azur.
# b) Transferts d'équipages de yachts (relèves, capitaines, techniciens).
# Aucun prix, aucun nom de partenaire. EPS met en relation avec des agences de location de villas (sans les nommer).
# Temps de trajet repris des pages existantes du site (aéroport de Nice → Cannes ~35 min, Antibes 20-30 min, Mougins 25-35 min,
# Saint-Jean-Cap-Ferrat 25-35 min, Monaco ~30 min, Saint-Tropez 1 h 30-2 h).
# Port Vauban : environ 1 500 anneaux, quai des grands yachts (IYCA) jusqu'à 140 m, chantier de refit dans le port
# (source : ypicrew.com, « Why Port Vauban is the Riviera's go-to homeport for superyachts », consulté le 07/12/2026).
# Chantiers navals de la Riviera : Antibes, Beaulieu-sur-Mer, Saint-Laurent-du-Var, Monaco, La Ciotat (monacomarine.com, 07/12/2026).

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05.py"))
BOOK_FR, BOOK_EN = _base["BOOK_FR"], _base["BOOK_EN"]

VAN_FR = ("<p>Le véhicule d’Elite Prestige Services est un <strong>Mercedes Classe V</strong> : jusqu’à 7 passagers, avec un vrai coffre "
          "pour les valises. Pour un couple ou un trajet d’affaires, une berline <strong>Business Class</strong> (Mercedes Classe E / EQE ou "
          "équivalent) ou <strong>First Class</strong> (Classe S / EQS ou équivalent) peut être proposée selon les disponibilités. "
          "Sièges bébé et réhausseurs sur demande.</p>")
VAN_EN = ("<p>Elite Prestige Services drives a <strong>Mercedes V-Class</strong>: up to 7 passengers, with real luggage space. For a couple "
          "or a business ride, a <strong>Business Class</strong> saloon (Mercedes E-Class / EQE or similar) or <strong>First Class</strong> "
          "(S-Class / EQS or similar) can be arranged subject to availability. Baby seats and boosters on request.</p>")

PAGES = [
# ---------------------------------------------------------------- Villa FR
dict(
 slug="chauffeur-prive-location-villa-cote-dazur", lang="fr", alt="en/villa-rental-private-chauffeur-french-riviera",
 title="Chauffeur privé pour votre location de villa, Côte d’Azur | EPS",
 desc="Chauffeur privé pour votre villa sur la Côte d’Azur : accueil à l’aéroport de Nice, trajet jusqu’à la villa, courses et sorties pendant le séjour.",
 eyebrow="Chauffeur privé · Location de villa · Côte d’Azur",
 h1="Un chauffeur privé pour votre location de villa sur la Côte d’Azur",
 intro=("Vous avez loué une villa à Saint-Tropez, à Ramatuelle, au Cap d’Antibes, à Mougins ou à Saint-Jean-Cap-Ferrat ? Le séjour "
        "commence à l’aéroport : Elite Prestige Services, chauffeur privé haut de gamme basé à Cannes, vous accueille à votre nom, charge "
        "les valises et vous dépose devant le portail de la villa. Pendant la semaine, le même chauffeur vous emmène dîner, à la plage, "
        "au marché ou au port, puis vous ramène à l’aéroport le jour du départ."),
 cta="Organiser mes trajets de villa",
 sections=[
  ("De l’aéroport jusqu’à la villa", "<p>Le chauffeur suit l’heure réelle de votre vol et vous attend dans le hall du Terminal 1 ou 2 de "
   "l’aéroport Nice Côte d’Azur, ou au pied de l’avion à Cannes-Mandelieu pour un vol privé. Comptez environ 25 à 35 minutes jusqu’à "
   "Mougins ou Saint-Jean-Cap-Ferrat, 20 à 30 minutes jusqu’au Cap d’Antibes et environ 1 h 30 à 2 h jusqu’au golfe de Saint-Tropez "
   "hors trafic. Donnez-nous à la réservation l’adresse exacte, le code du portail et le contact de la personne qui vous remet les clés : "
   "beaucoup de villas sont au bout de chemins privés sans numéro, et un chauffeur qui sait où il va vous évite de tourner dans les "
   "collines à la nuit tombée.</p>"),
  ("Les secteurs de villas que nous desservons", "<p><strong>Saint-Tropez et Ramatuelle</strong> : villas dans les collines et près des "
   "plages de Pampelonne, routes étroites et très chargées en juillet-août (voir <a href=\"/chauffeur-prive-saint-tropez/\">chauffeur privé "
   "à Saint-Tropez</a>). <strong>Cap d’Antibes</strong> : grandes propriétés en bord de mer entre Antibes et Juan-les-Pins (voir "
   "<a href=\"/chauffeur-prive-antibes/\">chauffeur privé à Antibes</a>). <strong>Mougins</strong> : villas au calme sur les hauteurs de "
   "Cannes, à quelques minutes des restaurants du vieux village (voir <a href=\"/chauffeur-prive-mougins/\">chauffeur privé à Mougins</a>). "
   "<strong>Saint-Jean-Cap-Ferrat</strong> : la presqu’île entre Nice et Monaco, avec un accès unique par la route du bord de mer (voir "
   "<a href=\"/chauffeur-prive-saint-jean-cap-ferrat/\">chauffeur privé à Saint-Jean-Cap-Ferrat</a>).</p>"),
  ("Pendant le séjour : dîners, plages, marchés et excursions", "<p>Le grand avantage d’un chauffeur quand on loge en villa, c’est de ne "
   "pas avoir à conduire après le dîner ni à chercher une place de parking à Saint-Tropez ou à Cannes en plein été. Réservez trajet par "
   "trajet ou gardez le chauffeur une demi-journée ou une journée en <a href=\"/mise-a-disposition/\">mise à disposition</a> : plage "
   "privée, restaurant, courses, golf, visite d’Èze ou de Saint-Paul-de-Vence, soirée à Monaco. Le van emmène jusqu’à 7 personnes, "
   "pratique pour une famille ou un groupe d’amis qui partage la même maison.</p>"),
  ("Arrivées échelonnées et grandes tablées", "<p>Dans une villa de vacances, tout le monde n’arrive pas par le même vol. Envoyez-nous "
   "la liste des arrivées (noms, vols ou trains, nombre de bagages) : nous organisons chaque accueil à l’aéroport ou à la gare, et le "
   "chauffeur prévient la villa de l’heure d’arrivée. Pour un anniversaire ou un dîner à l’extérieur avec beaucoup d’invités, plusieurs "
   "véhicules peuvent être coordonnés selon les disponibilités.</p>"),
  ("Trouver la villa : nous pouvons vous mettre en relation", "<p>Vous cherchez encore votre location ? Elite Prestige Services travaille "
   "avec des agences de location de villas de la Côte d’Azur et peut vous mettre en relation avec elles, selon le secteur, la taille de "
   "la maison et vos dates. Les conditions de location (contrat, caution, services de la maison) sont fixées directement avec l’agence ; "
   "de notre côté, nous assurons tous vos trajets. Écrivez-nous sur WhatsApp en indiquant vos dates et le nombre de personnes.</p>"),
  ("Véhicule", VAN_FR),
  ("Réserver vos trajets", BOOK_FR),
 ],
 faq=[
  ("Le chauffeur peut-il nous attendre à l’aéroport si le vol a du retard ?", "Oui. Il suit l’heure réelle d’atterrissage grâce à votre numéro de vol et vous attend dans le hall des arrivées."),
  ("La villa n’a pas d’adresse précise, comment faire ?", "Envoyez-nous la localisation GPS ou le lien de l’annonce, le code du portail et le numéro de la personne qui vous accueille : le chauffeur repère l’accès à l’avance."),
  ("Peut-on garder le même chauffeur toute la semaine ?", "Oui, selon les disponibilités : réservez vos trajets à l’avance ou une mise à disposition à la demi-journée ou à la journée, et vous retrouvez le même interlocuteur pendant le séjour."),
  ("Combien de personnes et de valises pour un seul véhicule ?", "Le Mercedes Classe V emmène jusqu’à 7 passagers avec leurs bagages. Pour un groupe plus grand ou beaucoup de valises, nous coordonnons plusieurs véhicules."),
  ("Pouvez-vous nous aider à trouver une villa ?", "Nous pouvons vous mettre en relation avec des agences de location de villas de la Côte d’Azur ; la location se fait ensuite directement avec l’agence."),
  ("Faites-vous aussi les courses au supermarché ou les livraisons ?", "Le chauffeur vous conduit au marché, chez le traiteur ou au supermarché et vous aide à charger les courses ; il ne fait pas les achats à votre place."),
 ],
 related=[("/chauffeur-prive-saint-tropez/", "Chauffeur privé Saint-Tropez"), ("/chauffeur-prive-antibes/", "Chauffeur privé Antibes"),
          ("/chauffeur-prive-mougins/", "Chauffeur privé Mougins"), ("/chauffeur-prive-saint-jean-cap-ferrat/", "Saint-Jean-Cap-Ferrat"),
          ("/mise-a-disposition/", "Mise à disposition")],
 wa="Location de villa sur la Côte d’Azur",
),
# ---------------------------------------------------------------- Villa EN
dict(
 slug="en/villa-rental-private-chauffeur-french-riviera", lang="en", alt="chauffeur-prive-location-villa-cote-dazur",
 title="Private chauffeur for your French Riviera villa rental | EPS",
 desc="Private chauffeur for your French Riviera villa: Nice airport meet and greet, ride to the villa gate, dinners, beaches and outings during your stay.",
 eyebrow="Private chauffeur · Villa rental · French Riviera",
 h1="A private chauffeur for your French Riviera villa rental",
 intro=("Rented a villa in Saint-Tropez, Ramatuelle, Cap d’Antibes, Mougins or Saint-Jean-Cap-Ferrat? Your stay starts at the airport: "
        "Elite Prestige Services, a premium private chauffeur based in Cannes, meets you with your name, loads the luggage and drops you at "
        "the villa gate. During the week the same chauffeur takes you to dinner, the beach, the market or the harbour, and back to the "
        "airport on departure day."),
 cta="Plan my villa transfers", cta_href="/?lang=en#reservation",
 sections=[
  ("From the airport to the villa", "<p>The chauffeur tracks your actual landing time and waits in the arrivals hall of Terminal 1 or 2 "
   "at Nice Côte d’Azur airport, or planeside at Cannes-Mandelieu for a private flight. Allow about 25 to 35 minutes to Mougins or "
   "Saint-Jean-Cap-Ferrat, 20 to 30 minutes to Cap d’Antibes and about 1 h 30 to 2 h to the Gulf of Saint-Tropez outside traffic. Send us "
   "the exact address, the gate code and the contact of the person handing over the keys when you book: many villas sit at the end of "
   "unnumbered private lanes, and a chauffeur who knows the way saves you circling the hills after dark.</p>"),
  ("Villa areas we cover", "<p><strong>Saint-Tropez and Ramatuelle</strong>: villas in the hills and near Pampelonne beach, narrow roads "
   "that are very busy in July and August (see <a href=\"/en/private-chauffeur-saint-tropez/\">Saint-Tropez private chauffeur</a>). "
   "<strong>Cap d’Antibes</strong>: large seafront estates between Antibes and Juan-les-Pins (see "
   "<a href=\"/en/nice-airport-antibes-private-transfer/\">Nice airport to Antibes</a>). <strong>Mougins</strong>: quiet villas above "
   "Cannes, minutes from the old village restaurants (see <a href=\"/en/nice-airport-mougins-private-transfer/\">Nice airport to "
   "Mougins</a>). <strong>Saint-Jean-Cap-Ferrat</strong>: the peninsula between Nice and Monaco, reached by a single coast road.</p>"),
  ("During your stay: dinners, beaches, markets and day trips", "<p>The real benefit of a chauffeur when you stay in a villa is not "
   "driving after dinner and not hunting for parking in Saint-Tropez or Cannes in high summer. Book ride by ride or keep the chauffeur "
   "for a half day or a full day: beach club, restaurant, shopping, golf, a visit to Èze or Saint-Paul-de-Vence, an evening in Monaco. "
   "The van seats up to 7, handy for a family or a group of friends sharing the house.</p>"),
  ("Staggered arrivals and big groups", "<p>In a holiday villa, not everyone arrives on the same flight. Send us the list of arrivals "
   "(names, flights or trains, number of bags): we arrange each pick-up at the airport or the station, and the chauffeur tells the villa "
   "when guests will arrive. For a birthday or a dinner out with many guests, several vehicles can be coordinated subject to "
   "availability.</p>"),
  ("Still looking for a villa? We can introduce you", "<p>Elite Prestige Services works with villa rental agencies on the French Riviera "
   "and can put you in touch with them, depending on the area, the size of the house and your dates. Rental terms (contract, deposit, "
   "house services) are agreed directly with the agency; we take care of all your rides. Message us on WhatsApp with your dates and "
   "group size.</p>"),
  ("Vehicle", VAN_EN),
  ("Book your rides", BOOK_EN),
 ],
 faq=[
  ("Will the chauffeur wait if our flight is late?", "Yes. They follow your actual landing time using your flight number and wait for you in the arrivals hall."),
  ("Our villa has no clear street address. What should we send?", "Send the GPS location or the listing link, the gate code and the phone number of the person welcoming you: the chauffeur checks the access in advance."),
  ("Can we keep the same chauffeur all week?", "Yes, subject to availability: book your rides in advance or a half-day or full-day hire, and you keep the same point of contact throughout your stay."),
  ("How many people and suitcases fit in one vehicle?", "The Mercedes V-Class takes up to 7 passengers with their luggage. For a larger group or a lot of bags, we coordinate several vehicles."),
  ("Can you help us find a villa?", "We can introduce you to villa rental agencies on the French Riviera; the rental itself is then arranged directly with the agency."),
  ("Do you also do grocery runs?", "The chauffeur drives you to the market, the deli or the supermarket and helps load the shopping; they do not do the shopping for you."),
 ],
 related=[("/en/private-chauffeur-saint-tropez/", "Saint-Tropez private chauffeur"), ("/en/nice-airport-antibes-private-transfer/", "Nice airport to Antibes"),
          ("/en/nice-airport-mougins-private-transfer/", "Nice airport to Mougins"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa="Villa rental on the French Riviera",
),
# ---------------------------------------------------------------- Équipages FR
dict(
 slug="transfert-equipage-yacht-cote-dazur", lang="fr", alt="en/yacht-crew-transfers-french-riviera",
 title="Transferts d’équipages de yachts, Côte d’Azur | EPS",
 desc="Transferts d’équipages de yachts : relèves, capitaines et techniciens entre aéroport de Nice, gares, ports et chantiers d’Antibes, Cannes et Monaco.",
 eyebrow="Yachting · Transferts d’équipages · Côte d’Azur",
 h1="Transferts d’équipages de yachts sur la Côte d’Azur",
 intro=("Relève d’équipage, arrivée d’un capitaine, technicien attendu au chantier, ingénieur qui repart le soir même : Elite Prestige "
        "Services, chauffeur privé basé à Cannes, assure les transferts des équipages de yachts entre l’aéroport de Nice, les gares et "
        "les ports et chantiers de la Riviera, de Cannes à Monaco. Un van 7 places avec la place pour les sacs, un chauffeur qui connaît "
        "les quais, et une facture au nom du yacht ou de l’agent."),
 cta="Organiser un transfert d’équipage",
 sections=[
  ("Relèves d’équipage à l’aéroport de Nice", "<p>Les membres d’équipage arrivent souvent par petits groupes, sur des vols différents, "
   "avec de gros sacs. Envoyez-nous la liste (noms, numéros de vol, nombre de bagages) : le chauffeur suit chaque vol, attend dans le hall "
   "du Terminal 1 ou 2 avec le nom du yacht affiché et regroupe les arrivées quand c’est possible. Depuis l’aéroport, comptez environ "
   "20 à 30 minutes jusqu’à Antibes, 35 minutes jusqu’à Cannes et 30 minutes jusqu’à Monaco hors trafic. Le même service fonctionne pour "
   "les départs : prise en charge au bateau, dépôt au terminal avec une marge adaptée à la saison.</p>"),
  ("Ports et chantiers desservis", "<p><strong>Antibes, Port Vauban</strong> : environ 1 500 anneaux et un quai réservé aux grands yachts "
   "(jusqu’à 140 m), avec un chantier de réparation dans le port. <strong>Golfe-Juan</strong> et <strong>Cannes</strong> (Vieux-Port, "
   "Port Pierre Canto). <strong>Villefranche-sur-Mer</strong> et <strong>Beaulieu-sur-Mer</strong>, entre Nice et Monaco. "
   "<strong>Monaco</strong> : Port Hercule et Fontvieille. Nous desservons aussi les chantiers de Saint-Laurent-du-Var, à quelques minutes "
   "de l’aéroport, et organisons les trajets plus longs vers les chantiers de l’ouest, jusqu’à Saint-Tropez ou La Ciotat. Indiquez le nom "
   "du yacht, le quai ou la zone du chantier et un contact à bord : les accès aux chantiers sont contrôlés et le point de rendez-vous se "
   "prépare à l’avance. Voir aussi nos <a href=\"/yachting-transferts-ports-cote-dazur/\">transferts vers les ports</a>.</p>"),
  ("L’hiver, la saison des chantiers", "<p>Quand la saison des croisières s’arrête, beaucoup de yachts restent à quai ou entrent en "
   "chantier pour l’entretien et les travaux de refit, qui durent plusieurs semaines, parfois plusieurs mois. C’est la période des relèves "
   "d’équipage, des allers-retours entre le bateau, le chantier et l’aéroport, et des techniciens qui viennent pour quelques jours. Nous "
   "assurons ces trajets toute l’année, 24 h/24 sur réservation, y compris pour un vol tôt le matin ou une arrivée tardive.</p>"),
  ("Capitaines, ingénieurs et techniciens", "<p>Un capitaine qui vient prendre son commandement, un ingénieur attendu pour une panne, un "
   "expert ou un fournisseur qui fait la tournée de plusieurs chantiers dans la journée : le chauffeur peut rester à disposition et "
   "enchaîner les adresses (port, chantier, bureau de l’agent, hôtel). Pour un équipage qui loge à terre pendant les travaux, nous "
   "organisons aussi les trajets quotidiens entre l’hébergement et le chantier.</p>"),
  ("Bagages, matériel et facturation", "<p>Le <strong>Mercedes Classe V</strong> emmène jusqu’à 7 personnes avec leurs sacs ; pour un "
   "équipage plus nombreux ou beaucoup de matériel, plusieurs véhicules peuvent être coordonnés selon les disponibilités. La facture est "
   "établie au nom du yacht, de la société de gestion ou de l’agent, avec la liste des trajets et des passagers pour vos notes de frais "
   "de bord. Nous parlons anglais, la langue du milieu.</p>"),
  ("Réserver un transfert", BOOK_FR),
 ],
 faq=[
  ("Pouvez-vous récupérer plusieurs membres d’équipage arrivés sur des vols différents ?", "Oui. Envoyez la liste des vols : nous organisons un ou plusieurs passages à l’aéroport et regroupons les arrivées proches quand c’est possible."),
  ("Le chauffeur peut-il entrer dans le chantier ?", "Cela dépend des règles d’accès du chantier. Donnez-nous un contact à bord ou au chantier : nous convenons à l’avance du point de dépôt, à l’entrée ou au plus près du bateau."),
  ("La facture peut-elle être au nom du yacht ou de l’agent ?", "Oui, la facture est établie au nom du yacht, de sa société de gestion ou de l’agent, avec le détail des trajets."),
  ("Faites-vous les transferts tôt le matin ou tard le soir ?", "Oui, 24 h/24 et 7 j/7 sur réservation, ce qui est fréquent pour les relèves d’équipage."),
  ("Combien de sacs peut-on mettre dans le van ?", "Le Mercedes Classe V prend jusqu’à 7 passagers avec leurs bagages. Si l’équipage voyage avec beaucoup de matériel, prévenez-nous pour prévoir un second véhicule."),
  ("Pouvez-vous transporter un membre d’équipage seul entre deux chantiers ?", "Oui, un trajet simple entre deux ports ou chantiers de la Riviera se réserve comme un transfert classique."),
 ],
 related=[("/yachting-transferts-ports-cote-dazur/", "Yachting : ports et marinas"), ("/chauffeur-prive-cannes-yachting-ports/", "Ports de Cannes"),
          ("/chauffeur-prive-antibes/", "Chauffeur privé Antibes"), ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco"),
          ("/chauffeur-monaco-yacht-show/", "Monaco Yacht Show")],
 wa="Transfert d’équipage de yacht",
),
# ---------------------------------------------------------------- Équipages EN
dict(
 slug="en/yacht-crew-transfers-french-riviera", lang="en", alt="transfert-equipage-yacht-cote-dazur",
 title="Yacht crew transfers on the French Riviera | EPS",
 desc="Yacht crew transfers on the French Riviera: crew changes, captains and engineers between Nice airport, ports and yards in Antibes, Cannes and Monaco.",
 eyebrow="Yachting · Crew transfers · French Riviera",
 h1="Yacht crew transfers on the French Riviera",
 intro=("Crew change, a captain joining, a contractor due at the yard, an engineer flying out the same evening: Elite Prestige Services, "
        "a private chauffeur company based in Cannes, moves yacht crew between Nice airport, the railway stations and the ports and "
        "shipyards of the Riviera, from Cannes to Monaco. A 7-seat van with room for kit bags, a driver who knows the quays, and an "
        "invoice made out to the yacht or the agent."),
 cta="Book a crew transfer", cta_href="/?lang=en#reservation",
 sections=[
  ("Crew changes at Nice airport", "<p>Crew often arrive in small groups, on different flights, with large duffel bags. Send us the "
   "crew list (names, flight numbers, number of bags): the driver tracks every flight, waits in the arrivals hall of Terminal 1 or 2 with "
   "the yacht’s name on the sign and groups arrivals together where possible. From the airport, allow about 20 to 30 minutes to Antibes, "
   "35 minutes to Cannes and 30 minutes to Monaco outside traffic. Departures work the same way: pick-up at the boat, drop-off at the "
   "terminal with a margin that suits the season.</p>"),
  ("Ports and yards we serve", "<p><strong>Antibes, Port Vauban</strong>: around 1,500 berths and a dedicated quay for large yachts "
   "(up to 140 m), with a repair yard inside the port. <strong>Golfe-Juan</strong> and <strong>Cannes</strong> (Vieux-Port, Port Pierre "
   "Canto). <strong>Villefranche-sur-Mer</strong> and <strong>Beaulieu-sur-Mer</strong>, between Nice and Monaco. <strong>Monaco</strong>: "
   "Port Hercule and Fontvieille. We also cover the yards at Saint-Laurent-du-Var, minutes from the airport, and run longer transfers to "
   "yards further west, as far as Saint-Tropez or La Ciotat. Give us the yacht’s name, the berth or yard area and an onboard contact: yard "
   "access is controlled, so the meeting point is agreed in advance. See also our "
   "<a href=\"/en/monaco-yacht-show-private-chauffeur/\">Monaco Yacht Show chauffeur</a> page.</p>"),
  ("Winter is yard season", "<p>When the charter season ends, many yachts stay alongside or go into the yard for maintenance and refit "
   "work that lasts several weeks, sometimes months. That is when crew rotations, shuttles between boat, yard and airport, and visiting "
   "contractors peak. We run these transfers all year round, 24/7 on booking, including early-morning flights and late arrivals.</p>"),
  ("Captains, engineers and contractors", "<p>A captain taking command, an engineer flown in for a breakdown, a surveyor or supplier "
   "visiting several yards in one day: the driver can stay on hourly hire and chain the stops (port, yard, agent’s office, hotel). For "
   "crew living ashore during a refit, we also handle the daily runs between accommodation and the yard.</p>"),
  ("Luggage, kit and invoicing", "<p>The <strong>Mercedes V-Class</strong> carries up to 7 people with their bags; for a larger crew or "
   "a lot of equipment, several vehicles can be coordinated subject to availability. Invoices are made out to the yacht, its management "
   "company or the agent, listing each ride and passenger for the boat’s accounts. We work in English as a matter of course.</p>"),
  ("Book a transfer", BOOK_EN),
 ],
 faq=[
  ("Can you collect several crew members arriving on different flights?", "Yes. Send us the flight list: we plan one or more airport runs and group close arrivals together where possible."),
  ("Can the driver enter the shipyard?", "It depends on the yard’s access rules. Give us a contact on board or at the yard and we agree the drop-off point in advance, at the gate or as close to the boat as allowed."),
  ("Can the invoice be made out to the yacht or the agent?", "Yes, invoices are issued to the yacht, its management company or the agent, with the details of each ride."),
  ("Do you run early-morning and late-night transfers?", "Yes, 24/7 on booking, which is common for crew changes."),
  ("How many bags fit in the van?", "The Mercedes V-Class takes up to 7 passengers with their luggage. If the crew travels with a lot of kit, tell us and we add a second vehicle."),
  ("Can you move a single crew member between two yards?", "Yes, a one-way ride between two Riviera ports or yards is booked like any other transfer."),
 ],
 related=[("/en/monaco-yacht-show-private-chauffeur/", "Monaco Yacht Show"), ("/en/nice-airport-antibes-private-transfer/", "Nice airport to Antibes"),
          ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa="Yacht crew transfer",
),
]
