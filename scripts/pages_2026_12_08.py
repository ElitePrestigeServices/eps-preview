# Pages de la nuit du 08/12/2026 (priorité 0 c et d, décisions d'Anthony du 06/12/2026) : FR + EN.
# c) Chauffeur privé et sécurité privée : EPS NE FAIT PAS de sécurité. Le chauffeur conduit ; pour un agent de protection,
#    EPS met en relation avec des sociétés de protection rapprochée agréées CNAPS. Aucune promesse de « protéger ».
#    Cadre légal vérifié le 08/12/2026 (bpifrance-creation.fr, « Agent de protection physique des personnes ») : livre VI du code
#    de la sécurité intérieure ; agrément du dirigeant et autorisation de la société délivrés par le CNAPS ; carte professionnelle
#    de l'agent (numéro d'enregistrement, 5 ans) ; activité exclusive de toute autre activité (art. L612-2) ; port d'arme
#    exceptionnel (L613-12) ; numéro d'autorisation sur les documents commerciaux (L612-15).
# d) Chauffeur à l'héliport : héliport de Monaco à Fontvieille, près du stade Louis-II et de la roseraie Princesse-Grace,
#    Nice – Monaco ≈ 7 min de vol, une cinquantaine d'allers-retours par jour, 2 compagnies (visitmonaco.com, 08/12/2026) ;
#    aéroport de Nice : comptoirs et salons des compagnies d'hélicoptère aux terminaux 1 et 2 (nice.aeroport.fr/vols/helicopteres) ;
#    Cannes-Mandelieu : FBO ouvert dès 6 h 30, fermeture 20 h, 21 h ou 22 h selon la saison, sortie 41 de l'A8 (cannes.aeroport.fr).
# Aucun prix, aucun nom de partenaire ni de compagnie.

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05.py"))
BOOK_FR, BOOK_EN = _base["BOOK_FR"], _base["BOOK_EN"]

PAGES = [
# ---------------------------------------------------------------- Sécurité FR
dict(
 slug="chauffeur-prive-securite-privee-cote-dazur", lang="fr", alt="en/private-chauffeur-close-protection-french-riviera",
 title="Chauffeur privé et sécurité privée, Côte d’Azur | EPS",
 desc="Chauffeur privé discret sur la Côte d’Azur, en lien avec des sociétés de protection rapprochée agréées CNAPS si vous souhaitez un agent.",
 eyebrow="Chauffeur privé · Discrétion · Protection rapprochée",
 h1="Chauffeur privé et sécurité privée sur la Côte d’Azur",
 intro=("Dirigeant en déplacement, personnalité pendant le Festival de Cannes, famille qui tient à sa tranquillité : Elite Prestige "
        "Services, chauffeur privé haut de gamme basé à Cannes, assure des trajets discrets et préparés à l’avance. Soyons clairs dès le "
        "départ : notre métier, c’est la conduite. Si vous souhaitez un agent de protection rapprochée, nous vous mettons en relation avec "
        "des sociétés de sécurité privée agréées par le CNAPS, et notre chauffeur travaille en coordination avec elles."),
 cta="Organiser un trajet discret",
 sections=[
  ("Deux métiers différents : le chauffeur conduit, l’agent protège", "<p>En France, la protection physique des personnes est une "
   "activité de sécurité privée réglementée par le livre VI du code de la sécurité intérieure. La société doit être autorisée par le "
   "<strong>CNAPS</strong> (Conseil national des activités privées de sécurité), son dirigeant agréé, et chaque agent doit détenir une "
   "<strong>carte professionnelle</strong> délivrée par le CNAPS. La loi précise aussi que cette activité est exclusive de toute autre : "
   "un agent de protection ne fait pas le chauffeur, et un chauffeur n’est pas un agent de protection. Elite Prestige Services n’exerce "
   "donc aucune activité de sécurité et ne vous promettra jamais de « vous protéger » : nous conduisons, avec sérieux et discrétion.</p>"),
  ("Ce que fait votre chauffeur", "<p>Le chauffeur prépare chaque trajet : itinéraire principal et itinéraire de repli, temps de "
   "parcours selon l’heure et les fermetures de rues, point de dépose et de reprise convenus à l’avance (entrée de service d’un hôtel, "
   "parking, quai). Il reste à proximité du véhicule pendant les rendez-vous, garde votre programme pour lui et n’affiche votre nom que "
   "si vous le souhaitez : à l’aéroport, une pancarte au nom de la société ou un simple code suffit. Pour une "
   "<a href=\"/mise-a-disposition/\">mise à disposition</a> à la journée, vous gardez le même chauffeur et le même véhicule.</p>"),
  ("Si vous souhaitez un agent de protection", "<p>Nous pouvons vous mettre en relation avec des sociétés de protection rapprochée "
   "agréées CNAPS qui interviennent sur la Côte d’Azur. Le contrat, l’analyse des risques et le nombre d’agents se décident directement "
   "avec la société de sécurité. Un réflexe utile : demandez-lui son numéro d’autorisation CNAPS, qui doit figurer sur ses documents "
   "commerciaux, et le numéro de carte professionnelle des agents. Une fois l’agent désigné, notre chauffeur se coordonne avec lui : "
   "place dans le véhicule, horaires, points de rendez-vous, entrées discrètes. À Monaco, ce sont les règles de la Principauté qui "
   "s’appliquent aux activités de sécurité.</p>"),
  ("Discrétion et confidentialité", "<p>Les informations de votre réservation (noms, adresses, horaires, invités) ne servent qu’à "
   "organiser vos trajets et ne sont transmises qu’aux personnes qui en ont besoin, par exemple l’agent de protection que vous avez "
   "choisi. Pas de photo, pas de publication, pas de commentaire : c’est la règle pour toutes nos courses. Sur demande, nous signons "
   "un engagement de confidentialité avant la mission.</p>"),
  ("Les moments où on nous le demande le plus", "<p>Le <a href=\"/chauffeur-festival-cannes/\">Festival de Cannes</a> et les montées "
   "des marches, le <a href=\"/chauffeur-grand-prix-monaco/\">Grand Prix de Monaco</a>, les congrès et salons du Palais des Festivals, "
   "les séjours de familles dans les villas du Cap d’Antibes ou de Saint-Jean-Cap-Ferrat, les arrivées en jet privé à Nice ou à "
   "Cannes-Mandelieu. Pendant les grands événements, les rues autour des lieux sont fermées ou filtrées : un trajet préparé à l’avance, "
   "avec un point de dépose validé, fait gagner un temps précieux.</p>"),
  ("Véhicules", "<p>Selon vos besoins et les disponibilités : <strong>First Class</strong> (Mercedes Classe S / EQS ou équivalent, "
   "3 passagers), <strong>Business Class</strong> (Mercedes Classe E / EQE ou équivalent) ou <strong>Mercedes Classe V</strong> jusqu’à "
   "7 passagers, pratique quand l’agent voyage avec vous ou pour un petit groupe. Plusieurs véhicules peuvent être coordonnés pour un "
   "déplacement en convoi.</p>"),
  ("Réserver", BOOK_FR),
 ],
 faq=[
  ("Votre chauffeur est-il aussi garde du corps ?", "Non. En France, la protection rapprochée est une activité réglementée et exclusive, réservée aux agents titulaires d’une carte professionnelle du CNAPS. Notre chauffeur conduit ; l’agent, s’il y en a un, est fourni par une société de sécurité agréée."),
  ("Pouvez-vous nous trouver un agent de protection ?", "Nous pouvons vous mettre en relation avec des sociétés de protection rapprochée agréées CNAPS. Le contrat et les conditions sont fixés directement avec la société choisie."),
  ("Comment vérifier qu’une société de sécurité est en règle ?", "Demandez son numéro d’autorisation délivré par le CNAPS, qui doit figurer sur ses documents commerciaux, et le numéro de carte professionnelle de chaque agent."),
  ("Le chauffeur peut-il travailler avec notre propre équipe de sécurité ?", "Oui. Donnez-nous le contact du responsable : nous partageons les horaires, l’itinéraire et les points de dépose pour que tout soit coordonné."),
  ("Peut-on éviter que notre nom apparaisse à l’aéroport ?", "Oui. Le chauffeur peut afficher le nom de votre société, un code convenu à l’avance, ou vous attendre sans pancarte à un point précis."),
  ("Signez-vous un accord de confidentialité ?", "Oui, sur demande, avant la mission. Dans tous les cas, vos informations ne servent qu’à organiser les trajets."),
 ],
 related=[("/chauffeur-evenements-vip-cote-dazur/", "Événements VIP"), ("/chauffeur-entreprises-evenements/", "Entreprises et événements"),
          ("/chauffeur-festival-cannes/", "Festival de Cannes"), ("/aviation-privee-aeroport-nice/", "Aviation privée Nice"),
          ("/mise-a-disposition/", "Mise à disposition")],
 wa="Chauffeur discret / sécurité privée",
),
# ---------------------------------------------------------------- Sécurité EN
dict(
 slug="en/private-chauffeur-close-protection-french-riviera", lang="en", alt="chauffeur-prive-securite-privee-cote-dazur",
 title="Private chauffeur and close protection, French Riviera | EPS",
 desc="Discreet private chauffeur on the French Riviera, working with CNAPS-licensed close protection companies when you want a security officer.",
 eyebrow="Private chauffeur · Discretion · Close protection",
 h1="Private chauffeur and close protection on the French Riviera",
 intro=("An executive on a business trip, a public figure during the Cannes Film Festival, a family that values its privacy: Elite "
        "Prestige Services, a premium private chauffeur company based in Cannes, runs discreet, carefully planned journeys. To be clear "
        "from the start: our job is driving. If you want a close protection officer, we put you in touch with private security companies "
        "licensed by the CNAPS, the French regulator, and our chauffeur works alongside them."),
 cta="Plan a discreet journey", cta_href="/?lang=en#reservation",
 sections=[
  ("Two different jobs: the chauffeur drives, the officer protects", "<p>In France, close protection is a regulated private "
   "security activity under Book VI of the Internal Security Code. The company must be authorised by the <strong>CNAPS</strong> "
   "(Conseil national des activités privées de sécurité), its manager approved, and every officer must hold a <strong>professional "
   "card</strong> issued by the CNAPS. The law also makes close protection exclusive of any other activity: a protection officer does "
   "not double as a driver, and a chauffeur is not a protection officer. Elite Prestige Services therefore carries out no security "
   "work and will never promise to “protect” you: we drive, carefully and discreetly.</p>"),
  ("What your chauffeur does", "<p>The chauffeur prepares every journey: a main route and a fallback route, travel times for the hour "
   "and any road closures, drop-off and pick-up points agreed in advance (hotel service entrance, car park, quay). They stay close to "
   "the car during your meetings, keep your schedule to themselves and only display your name if you wish: at the airport, a sign "
   "with your company name or a simple code works just as well. With full-day hire you keep the same chauffeur and the same car.</p>"),
  ("If you want a protection officer", "<p>We can introduce you to CNAPS-licensed close protection companies working on the French "
   "Riviera. The contract, the risk assessment and the number of officers are agreed directly with the security company. A useful "
   "check: ask for its CNAPS authorisation number, which must appear on its commercial documents, and for each officer’s professional "
   "card number. Once the officer is assigned, our chauffeur coordinates with them: seating in the car, timings, meeting points, "
   "discreet entrances. In Monaco, security work is governed by the Principality’s own rules.</p>"),
  ("Discretion and confidentiality", "<p>Your booking details (names, addresses, times, guests) are used only to organise your rides "
   "and shared only with those who need them, such as the protection officer you have chosen. No photos, no posts, no comments: that "
   "rule applies to every ride we do. On request, we sign a non-disclosure agreement before the assignment.</p>"),
  ("When clients ask for it most", "<p>The <a href=\"/en/cannes-film-festival-chauffeur/\">Cannes Film Festival</a> and red-carpet "
   "evenings, the <a href=\"/en/monaco-grand-prix-private-chauffeur/\">Monaco Grand Prix</a>, congresses at the Palais des Festivals, "
   "family stays in villas on Cap d’Antibes or Saint-Jean-Cap-Ferrat, private jet arrivals at Nice or Cannes-Mandelieu. During major "
   "events the streets around the venues are closed or filtered: a journey planned in advance, with an approved drop-off point, saves "
   "precious time.</p>"),
  ("Vehicles", "<p>Depending on your needs and availability: <strong>First Class</strong> (Mercedes S-Class / EQS or similar, "
   "3 passengers), <strong>Business Class</strong> (Mercedes E-Class / EQE or similar) or a <strong>Mercedes V-Class</strong> for up to "
   "7 passengers, handy when the officer travels with you or for a small group. Several vehicles can be coordinated for a convoy.</p>"),
  ("Book", BOOK_EN),
 ],
 faq=[
  ("Is your chauffeur also a bodyguard?", "No. In France, close protection is a regulated, exclusive activity reserved for officers holding a CNAPS professional card. Our chauffeur drives; any officer is provided by a licensed security company."),
  ("Can you find us a protection officer?", "We can introduce you to CNAPS-licensed close protection companies. The contract and terms are agreed directly with the company you choose."),
  ("How do we check a security company is properly licensed?", "Ask for its CNAPS authorisation number, which must appear on its commercial documents, and for each officer’s professional card number."),
  ("Can the chauffeur work with our own security team?", "Yes. Give us the team leader’s contact: we share timings, routes and drop-off points so everything is coordinated."),
  ("Can we keep our name off the airport sign?", "Yes. The chauffeur can show your company name, a code agreed in advance, or meet you without a sign at an agreed spot."),
  ("Do you sign a non-disclosure agreement?", "Yes, on request, before the assignment. In any case, your details are used only to organise your rides."),
 ],
 related=[("/en/corporate-events-chauffeur/", "Corporate events"), ("/en/cannes-film-festival-chauffeur/", "Cannes Film Festival"),
          ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet and greet"), ("/en/private-chauffeur-monaco/", "Private chauffeur Monaco")],
 wa="Discreet chauffeur / close protection",
),
# ---------------------------------------------------------------- Héliport FR
dict(
 slug="chauffeur-heliport-monaco-nice-cannes", lang="fr", alt="en/heliport-transfer-chauffeur-monaco-nice-cannes",
 title="Chauffeur à l’héliport de Monaco, Nice et Cannes | EPS",
 desc="Chauffeur privé jusqu’à l’hélicoptère : héliport de Monaco, aéroport de Nice, Cannes-Mandelieu. Le chauffeur vous dépose et vous attend à l’arrivée.",
 eyebrow="Hélicoptère · Héliport de Monaco · Nice · Cannes-Mandelieu",
 h1="Votre chauffeur jusqu’à l’hélicoptère : Monaco, Nice et Cannes-Mandelieu",
 intro=("Un vol en hélicoptère ne dure que quelques minutes sur la Riviera ; ce qui prend du temps, c’est d’arriver à l’héliport et d’en "
        "repartir. Elite Prestige Services, chauffeur privé haut de gamme basé à Cannes, vous conduit jusqu’au terminal de la compagnie, "
        "vous attend à l’atterrissage et vous emmène à l’hôtel, à la villa, au port ou à votre rendez-vous. Pas encore de vol ? Nous "
        "pouvons aussi vous mettre en relation avec des compagnies d’hélicoptère."),
 cta="Réserver mon chauffeur héliport",
 sections=[
  ("Héliport de Monaco, à Fontvieille", "<p>L’héliport de Monaco se trouve dans le quartier de Fontvieille, à quelques dizaines de "
   "mètres de la roseraie Princesse-Grace et du stade Louis-II. Il est relié à l’aéroport Nice Côte d’Azur par des vols d’environ "
   "7 minutes, une cinquantaine d’allers-retours par jour assurés par deux compagnies. À l’arrivée, votre chauffeur vous attend devant "
   "le terminal de l’héliport : Monte-Carlo, le Port Hercule et les grands hôtels sont à quelques minutes. Au départ, indiquez-nous "
   "l’heure de convocation donnée par la compagnie, pas seulement l’heure du vol. Voir aussi "
   "<a href=\"/chauffeur-prive-monaco/\">chauffeur privé à Monaco</a>.</p>"),
  ("Aéroport Nice Côte d’Azur", "<p>À Nice, les compagnies d’hélicoptère ont leurs comptoirs et leurs salons dans les terminaux 1 et "
   "2. Si vous arrivez par un vol commercial et repartez en hélicoptère, le passage se fait sur place. Si vous arrivez en hélicoptère à "
   "Nice pour reprendre un avion, le chauffeur n’est pas nécessaire ; en revanche, pour rejoindre Cannes, Antibes ou une villa, il vous "
   "attend au point convenu avec la compagnie. Pour les jets privés, voir "
   "<a href=\"/aviation-privee-aeroport-nice/\">aviation privée à l’aéroport de Nice</a>.</p>"),
  ("Aéroport de Cannes-Mandelieu", "<p>L’aéroport d’affaires de Cannes-Mandelieu, à la sortie 41 de l’A8, accueille jets et "
   "hélicoptères. Le terminal ouvre dès 6 h 30 et ferme à 20 h, 21 h ou 22 h selon la saison : un vol tardif en hiver peut donc être "
   "dérouté vers Nice, et votre chauffeur suit le changement. La Croisette est à environ 10 à 20 minutes de route. Le point de rencontre "
   "est confirmé à l’avance selon les accès autorisés aux véhicules (voir "
   "<a href=\"/aviation-privee-cannes-mandelieu/\">aviation privée à Cannes-Mandelieu</a>).</p>"),
  ("Météo, bagages et plan B", "<p>L’hélicoptère ne vole pas par tous les temps : vent fort, orages ou plafond bas peuvent annuler "
   "un vol au dernier moment. Avec un chauffeur réservé, le plan B est déjà là : environ 30 minutes de route entre l’aéroport de Nice et "
   "Monaco hors trafic. Les bagages sont limités en cabine d’hélicoptère : les grosses valises, sacs de golf ou malles peuvent partir par "
   "la route avec le chauffeur et vous attendre à l’hôtel.</p>"),
  ("Les jours de Grand Prix, de Yacht Show ou de Festival", "<p>Pendant le <a href=\"/chauffeur-grand-prix-monaco/\">Grand Prix de "
   "Monaco</a>, le <a href=\"/chauffeur-monaco-yacht-show/\">Monaco Yacht Show</a> ou le Festival de Cannes, l’hélicoptère est le moyen "
   "le plus rapide de rejoindre la Principauté ou la Croisette, et les vols se réservent tôt. Les abords de l’héliport et du circuit sont "
   "très encombrés : prévoyez de la marge au départ, et convenons ensemble d’un point de reprise réaliste à l’arrivée.</p>"),
  ("Mise en relation avec des compagnies d’hélicoptère", "<p>Elite Prestige Services n’exploite pas d’hélicoptère. Pour un vol "
   "régulier Nice – Monaco, un vol privé vers Saint-Tropez ou un transfert depuis un jet, nous pouvons vous mettre en relation avec des "
   "compagnies d’hélicoptère et organiser les voitures à chaque étape. Voir notre page "
   "<a href=\"/jet-prive-helicoptere-cote-dazur/\">jet privé et hélicoptère sur devis</a> et "
   "<a href=\"/helicoptere-nice-monaco-saint-tropez/\">hélicoptère Nice – Monaco et Saint-Tropez</a>.</p>"),
  ("Réserver", BOOK_FR),
 ],
 faq=[
  ("Où se trouve l’héliport de Monaco ?", "Dans le quartier de Fontvieille, près de la roseraie Princesse-Grace et du stade Louis-II. Le chauffeur vous attend devant le terminal."),
  ("Combien de temps dure le vol Nice – Monaco ?", "Environ 7 minutes. Par la route, comptez environ 30 minutes hors trafic entre l’aéroport de Nice et Monaco."),
  ("À quelle heure faut-il arriver à l’héliport ?", "À l’heure de convocation donnée par la compagnie d’hélicoptère. Donnez-nous cette heure : nous calculons le départ en fonction de la circulation."),
  ("Que se passe-t-il si le vol est annulé à cause de la météo ?", "Le chauffeur peut faire le trajet par la route. Prévenez-nous dès que la compagnie vous informe de l’annulation."),
  ("Mes grosses valises tiennent-elles dans l’hélicoptère ?", "La place est limitée. Les bagages volumineux peuvent partir en voiture avec le chauffeur et vous attendre à destination."),
  ("Vendez-vous les vols en hélicoptère ?", "Non, nous n’exploitons pas d’appareil. Nous pouvons vous mettre en relation avec des compagnies d’hélicoptère et nous occupons des trajets en voiture."),
 ],
 related=[("/helicoptere-nice-monaco-saint-tropez/", "Hélicoptère Nice – Monaco / Saint-Tropez"), ("/aviation-privee-aeroport-nice/", "Aviation privée Nice"),
          ("/aviation-privee-cannes-mandelieu/", "Aviation privée Cannes-Mandelieu"), ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco"),
          ("/transfert-nice-monaco/", "Nice → Monaco en voiture")],
 wa="Chauffeur pour un vol en hélicoptère (héliport)",
),
# ---------------------------------------------------------------- Héliport EN
dict(
 slug="en/heliport-transfer-chauffeur-monaco-nice-cannes", lang="en", alt="chauffeur-heliport-monaco-nice-cannes",
 title="Heliport chauffeur in Monaco, Nice and Cannes | EPS",
 desc="Private chauffeur to and from your helicopter: Monaco heliport, Nice airport, Cannes-Mandelieu. Dropped at the terminal, met on landing.",
 eyebrow="Helicopter · Monaco heliport · Nice · Cannes-Mandelieu",
 h1="Your chauffeur to and from the helicopter: Monaco, Nice and Cannes-Mandelieu",
 intro=("A helicopter hop on the Riviera lasts only minutes; what takes time is getting to the heliport and away from it. Elite Prestige "
        "Services, a premium private chauffeur company based in Cannes, drives you to the operator’s terminal, waits for you on landing "
        "and takes you on to your hotel, villa, yacht or meeting. No flight yet? We can also put you in touch with helicopter operators."),
 cta="Book my heliport chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("Monaco heliport, in Fontvieille", "<p>Monaco heliport is in the Fontvieille district, a few dozen metres from the Princess Grace "
   "Rose Garden and the Stade Louis II. It is linked to Nice Côte d’Azur airport by flights of about 7 minutes, around fifty return "
   "flights a day run by two operators. On arrival, your chauffeur waits outside the heliport terminal: Monte-Carlo, Port Hercule and "
   "the main hotels are minutes away. For departures, give us the check-in time set by the operator, not just the flight time. See also "
   "our <a href=\"/en/private-chauffeur-monaco/\">Monaco private chauffeur</a> page.</p>"),
  ("Nice Côte d’Azur airport", "<p>At Nice, helicopter operators have their desks and lounges in Terminals 1 and 2. If you land on a "
   "scheduled flight and connect to a helicopter, the transfer happens inside the airport. If you fly into Nice by helicopter to go on to "
   "Cannes, Antibes or a villa, your chauffeur meets you at the point agreed with the operator. For private jets, see "
   "<a href=\"/en/nice-airport-vip-meet-and-greet/\">Nice airport VIP meet and greet</a>.</p>"),
  ("Cannes-Mandelieu airport", "<p>Cannes-Mandelieu business airport, at exit 41 of the A8 motorway, handles jets and helicopters. "
   "The terminal opens at 6:30 am and closes at 8, 9 or 10 pm depending on the season, so a late winter flight may be diverted to "
   "Nice, and your chauffeur follows the change. The Croisette is about 10 to 20 minutes away by road. The meeting point is confirmed in "
   "advance according to vehicle access rules.</p>"),
  ("Weather, luggage and plan B", "<p>Helicopters do not fly in every weather: strong wind, storms or low cloud can cancel a flight "
   "at the last minute. With a chauffeur booked, plan B is already there: about 30 minutes by road between Nice airport and Monaco "
   "outside traffic. Luggage space on board is limited: large suitcases, golf bags or trunks can travel by road with the chauffeur and "
   "wait for you at the hotel.</p>"),
  ("Grand Prix, Yacht Show and Festival days", "<p>During the <a href=\"/en/monaco-grand-prix-private-chauffeur/\">Monaco Grand "
   "Prix</a>, the <a href=\"/en/monaco-yacht-show-private-chauffeur/\">Monaco Yacht Show</a> or the Cannes Film Festival, the "
   "helicopter is the fastest way into the Principality or onto the Croisette, and flights book up early. The streets around the "
   "heliport and the circuit are very congested: allow extra time on departure, and let us agree a realistic pick-up point on arrival.</p>"),
  ("Introductions to helicopter operators", "<p>Elite Prestige Services does not operate helicopters. For a scheduled Nice – Monaco "
   "flight, a private flight to Saint-Tropez or a connection from a jet, we can put you in touch with helicopter operators and arrange "
   "the cars at every stage. See <a href=\"/en/private-jet-helicopter-charter-french-riviera/\">private jet and helicopter on "
   "request</a> and <a href=\"/en/helicopter-nice-monaco-saint-tropez/\">helicopter Nice – Monaco and Saint-Tropez</a>.</p>"),
  ("Book", BOOK_EN),
 ],
 faq=[
  ("Where is Monaco heliport?", "In the Fontvieille district, near the Princess Grace Rose Garden and the Stade Louis II. The chauffeur waits outside the terminal."),
  ("How long is the Nice – Monaco helicopter flight?", "About 7 minutes. By road, allow about 30 minutes between Nice airport and Monaco outside traffic."),
  ("What time should we reach the heliport?", "By the check-in time given by the helicopter operator. Send it to us and we time the departure around the traffic."),
  ("What if the flight is cancelled because of the weather?", "The chauffeur can drive you by road instead. Let us know as soon as the operator tells you."),
  ("Will our large suitcases fit in the helicopter?", "Space is limited. Bulky luggage can travel by car with the chauffeur and wait for you at your destination."),
  ("Do you sell helicopter flights?", "No, we do not operate aircraft. We can introduce you to helicopter operators and handle all the car transfers."),
 ],
 related=[("/en/helicopter-nice-monaco-saint-tropez/", "Helicopter Nice – Monaco / Saint-Tropez"), ("/en/private-jet-helicopter-charter-french-riviera/", "Private jet and helicopter"),
          ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco by car"), ("/en/private-chauffeur-monaco/", "Private chauffeur Monaco")],
 wa="Chauffeur for a helicopter flight (heliport)",
),
]
