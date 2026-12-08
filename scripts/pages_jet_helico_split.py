# Pages séparées « Jet privé » et « Hélicoptère » (08/12/2026, idée d'Anthony : une page spéciale hélicoptère et une page spéciale jet).
# La page commune /jet-prive-helicoptere-cote-dazur/ reste la vue d'ensemble « aviation privée ».
# RÈGLES : aucun prix, aucun nom ni mention du partenaire aérien / courtier, pas d'explication du montage (demande d'Anthony).
# Après génération : python3 scripts/fleet_cards_split.py (cartes illustrées).
import urllib.parse
WA = "https://wa.me/33745495321?text="
def wa(t): return WA + urllib.parse.quote(t, safe="")
LINE_FR = "Les vols sont réalisés par des compagnies aériennes certifiées et facturés directement par le prestataire aérien ; nous nous occupons de vos trajets en voiture."
LINE_EN = "Flights are operated by certified airlines and billed directly by the air charter provider; we take care of your car transfers."
CARDS = "<!--AV-CARDS-->"

JET_ROUTES_FR = ("<table><thead><tr><th>Trajet</th><th>Temps de vol indicatif</th><th>Appareil type</th></tr></thead><tbody>"
 "<tr><td>Paris-Le Bourget — Nice</td><td>environ 1 h 20</td><td><a href=\"/jet-prive-citation-cj3-cj4/\">Citation CJ3 / CJ4</a></td></tr>"
 "<tr><td>Nice — Genève</td><td>environ 1 h</td><td>jet léger</td></tr>"
 "<tr><td>Nice — Ibiza</td><td>environ 1 h 25</td><td><a href=\"/jet-prive-phenom-300/\">Phenom 300</a></td></tr>"
 "<tr><td>Paris — Marrakech</td><td>environ 3 h 15</td><td><a href=\"/jet-prive-challenger-350/\">Challenger 350</a></td></tr>"
 "<tr><td>Paris — Doha</td><td>environ 6 h 30</td><td>super midsize</td></tr>"
 "<tr><td>Paris — New York</td><td>environ 7 h 45</td><td>jet long-courrier</td></tr>"
 "</tbody></table><p>Temps de vol indicatifs, hors météo et trafic aérien.</p>")
JET_ROUTES_EN = ("<table><thead><tr><th>Route</th><th>Typical flight time</th><th>Typical aircraft</th></tr></thead><tbody>"
 "<tr><td>Paris-Le Bourget — Nice</td><td>about 1 h 20</td><td><a href=\"/en/citation-cj3-cj4-private-jet-charter/\">Citation CJ3 / CJ4</a></td></tr>"
 "<tr><td>Nice — Geneva</td><td>about 1 h</td><td>light jet</td></tr>"
 "<tr><td>Nice — Ibiza</td><td>about 1 h 25</td><td><a href=\"/en/phenom-300-private-jet-charter/\">Phenom 300</a></td></tr>"
 "<tr><td>Paris — Marrakech</td><td>about 3 h 15</td><td><a href=\"/en/challenger-350-private-jet-charter/\">Challenger 350</a></td></tr>"
 "<tr><td>Paris — Doha</td><td>about 6 h 30</td><td>super midsize</td></tr>"
 "<tr><td>Paris — New York</td><td>about 7 h 45</td><td>long-range jet</td></tr>"
 "</tbody></table><p>Typical flight times, subject to weather and air traffic.</p>")

HELI_ROUTES_FR = ("<ul>"
 "<li><strong>Aéroport de Nice → Monaco</strong> : le trajet le plus demandé, quelques minutes de vol au lieu des bouchons de la Basse Corniche.</li>"
 "<li><strong>Nice ou Cannes → Saint-Tropez</strong> : le golfe sans la route du littoral, saturée en été.</li>"
 "<li><strong>Nice → Cannes</strong> : pendant le Festival, le MIPIM ou les Cannes Lions, quand la route est bloquée.</li>"
 "<li><strong>Côte d’Azur → stations de ski</strong> : Isola 2000, Auron, mais aussi Courchevel ou Megève selon la météo et l’appareil.</li>"
 "<li><strong>Domaines et villas</strong> : vers une propriété équipée d’une hélisurface, un domaine viticole ou un lieu de réception.</li>"
 "</ul>")
HELI_ROUTES_EN = ("<ul>"
 "<li><strong>Nice airport → Monaco</strong>: the most requested hop, a few minutes in the air instead of the coastal traffic.</li>"
 "<li><strong>Nice or Cannes → Saint-Tropez</strong>: the gulf without the coast road, jammed in summer.</li>"
 "<li><strong>Nice → Cannes</strong>: during the Film Festival, MIPIM or Cannes Lions, when the road is blocked.</li>"
 "<li><strong>French Riviera → ski resorts</strong>: Isola 2000, Auron, and Courchevel or Megève depending on weather and aircraft.</li>"
 "<li><strong>Estates and villas</strong>: to a property with a helipad, a wine estate or a wedding venue.</li>"
 "</ul>")

PAGES = [
dict(slug="jet-prive-cote-dazur", lang="fr", alt="en/private-jet-charter-french-riviera",
 title="Jet privé sur devis : Nice, Cannes, Paris-Le Bourget | EPS",
 desc="Location de jet privé sur devis au départ de Nice, Cannes-Mandelieu ou Paris-Le Bourget, avec votre chauffeur jusqu’au pied de l’avion.",
 eyebrow="Aviation privée · Jet privé · Sur devis",
 h1="Jet privé sur devis, avec votre chauffeur jusqu’au pied de l’avion",
 intro="Paris – Nice pour une réunion, Ibiza ou Mykonos pour le week-end, Genève, Londres ou Marrakech : Elite Prestige Services organise votre vol en jet privé, à l’heure que vous choisissez, et votre chauffeur vous dépose au terminal d’aviation d’affaires puis vous attend à l’arrivée. " + LINE_FR,
 cta="Demander un devis jet privé", cta_href=wa("Bonjour, je souhaite un devis pour un vol en jet privé : "),
 sections=[
  ("Nos appareils", CARDS),
  ("Exemples de trajets", JET_ROUTES_FR),
  ("Depuis la Côte d’Azur et Paris", "<p>Les jets privés partent de l’<a href=\"/aviation-privee-aeroport-nice/\">aéroport de Nice</a> (terminal d’aviation d’affaires), de <a href=\"/aviation-privee-cannes-mandelieu/\">Cannes-Mandelieu</a> pour les jets légers, et de Paris-Le Bourget. Pour les altiports et les pistes courtes comme Courchevel ou La Môle – Saint-Tropez, un <a href=\"/pilatus-pc-12-courchevel-saint-tropez/\">turbopropulseur Pilatus PC-12</a> est souvent la bonne solution. Voir aussi <a href=\"/jet-prive-paris-nice/\">Paris – Nice</a>, <a href=\"/jet-prive-nice-ibiza/\">Nice – Ibiza</a> et <a href=\"/vol-prive-altiport-courchevel/\">Courchevel</a>.</p>"),
  ("Comment réserver", "<p>Écrivez-nous sur WhatsApp avec le départ, la destination, la date et le nombre de passagers et de bagages : vous recevez un devis, en général en quelques heures. Votre chauffeur vous conduit au terminal, au plus près de l’appareil quand l’aéroport le permet, et un autre vous attend à l’arrivée.</p>"),
  ("Groupes et événements", "<p>Pour une délégation, une équipe sportive ou les invités d’un mariage, des avions régionaux ou des avions de ligne peuvent être affrétés, de 20 à plus de 150 passagers. Nos chauffeurs organisent ensuite les navettes entre l’aéroport et l’hôtel ou le lieu de l’événement.</p>"),
 ],
 faq=[("Combien coûte un vol en jet privé ?", "Le prix dépend de l’appareil, de la distance, de la date et de l’aéroport où se trouve l’avion : nous envoyons un devis précis pour chaque demande."),
      ("Peut-on partir le jour même ?", "Souvent oui, selon la disponibilité des appareils. Plus la demande est faite tôt, plus le choix est large."),
      ("Quel jet pour 8 passagers ou plus ?", "Au-delà de 7 à 8 passagers ou pour un vol de plus de 3 heures, un super midsize comme le Challenger 350 est plus adapté qu’un jet léger."),
      ("Le chauffeur peut-il aller jusqu’à l’avion ?", "Dans les terminaux d’aviation d’affaires, l’accès au pied de l’appareil est souvent possible selon les règles de l’aéroport ; sinon le chauffeur vous attend à la sortie du terminal.")],
 related=[("/helicoptere-prive-cote-dazur/", "Hélicoptère sur la Côte d’Azur"), ("/jet-prive-helicoptere-cote-dazur/", "Aviation privée : jet et hélicoptère"),
          ("/jet-prive-paris-nice/", "Jet privé Paris – Nice"), ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice")],
 wa_text="Bonjour, je souhaite un devis pour un vol en jet privé"),
dict(slug="en/private-jet-charter-french-riviera", lang="en", alt="jet-prive-cote-dazur",
 title="Private jet charter: Nice, Cannes, Paris-Le Bourget | EPS",
 desc="Private jet charter on request from Nice, Cannes-Mandelieu or Paris-Le Bourget, with your chauffeur right to the aircraft.",
 eyebrow="Private aviation · Private jet · On request",
 h1="Private jet charter, with your chauffeur right to the aircraft",
 intro="Paris – Nice for a meeting, Ibiza or Mykonos for the weekend, Geneva, London or Marrakech: Elite Prestige Services arranges your private jet flight at the time you choose, and your chauffeur drops you at the business aviation terminal and meets you on arrival. " + LINE_EN,
 cta="Request a private jet quote", cta_href=wa("Hello, I would like a quote for a private jet flight: "),
 sections=[
  ("Our aircraft", CARDS),
  ("Sample routes", JET_ROUTES_EN),
  ("From the French Riviera and Paris", "<p>Private jets leave from Nice airport (business aviation terminal), Cannes-Mandelieu for light jets, and Paris-Le Bourget. For altiports and short runways such as Courchevel or La Môle – Saint-Tropez, a <a href=\"/en/pilatus-pc-12-charter-courchevel-saint-tropez/\">Pilatus PC-12 turboprop</a> is often the right choice. See also <a href=\"/en/private-jet-paris-nice/\">Paris – Nice</a>, <a href=\"/en/private-jet-nice-ibiza/\">Nice – Ibiza</a> and <a href=\"/en/private-flight-courchevel-altiport/\">Courchevel</a>.</p>"),
  ("How to book", "<p>Message us on WhatsApp with departure, destination, date and number of passengers and bags: you receive a quote, usually within a few hours. Your chauffeur drives you to the terminal, as close to the aircraft as the airport allows, and another meets you on arrival.</p>"),
  ("Groups and events", "<p>For a delegation, a sports team or wedding guests, regional aircraft or airliners can be chartered for 20 to more than 150 passengers. Our chauffeurs then run the shuttles between airport and hotel or venue.</p>"),
 ],
 faq=[("How much does a private jet flight cost?", "It depends on the aircraft, distance, date and the airport where the aircraft is: we send a detailed quote for every request."),
      ("Can we fly the same day?", "Often yes, depending on aircraft availability. The earlier you ask, the wider the choice."),
      ("Which jet for 8 passengers or more?", "Above 7 to 8 passengers or for flights over 3 hours, a super midsize such as the Challenger 350 suits better than a light jet."),
      ("Can the chauffeur drive to the aircraft?", "At business aviation terminals, planeside access is often possible depending on airport rules; otherwise the chauffeur waits at the terminal exit.")],
 related=[("/en/private-helicopter-french-riviera/", "Helicopter on the French Riviera"), ("/en/private-jet-helicopter-charter-french-riviera/", "Private aviation: jet & helicopter"),
          ("/en/private-jet-paris-nice/", "Private jet Paris – Nice"), ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet & greet")],
 wa_text="Hello, I would like a quote for a private jet flight"),
dict(slug="helicoptere-prive-cote-dazur", lang="fr", alt="en/private-helicopter-french-riviera",
 title="Hélicoptère privé Côte d’Azur : Nice, Monaco, Saint-Tropez | EPS",
 desc="Vol privé en hélicoptère sur devis : Nice, Monaco, Cannes, Saint-Tropez et stations de ski, avec votre chauffeur à l’héliport.",
 eyebrow="Aviation privée · Hélicoptère · Sur devis",
 h1="Hélicoptère privé sur la Côte d’Azur, avec votre chauffeur à l’héliport",
 intro="De l’aéroport de Nice à Monaco en quelques minutes, du port de Cannes au golfe de Saint-Tropez, ou jusqu’aux pistes de ski : Elite Prestige Services organise votre vol en hélicoptère privé et prévoit les voitures, un chauffeur jusqu’à l’héliport et un autre à l’arrivée. " + LINE_FR,
 cta="Demander un devis hélicoptère", cta_href=wa("Bonjour, je souhaite un devis pour un vol en hélicoptère : "),
 sections=[
  ("Nos hélicoptères", CARDS),
  ("Les trajets les plus demandés", HELI_ROUTES_FR),
  ("Héliports et chauffeur", "<p>Les vols partent de l’aéroport de Nice et des héliports de Cannes, Monaco et Saint-Tropez. Votre chauffeur vous y dépose avec les bagages et un autre vous attend à l’arrivée pour l’hôtel, la villa ou le port. Si la météo empêche le vol, nos chauffeurs assurent le trajet par la route. Voir aussi notre page <a href=\"/helicoptere-nice-monaco-saint-tropez/\">hélicoptère Nice, Monaco, Saint-Tropez</a>.</p>"),
  ("Comment réserver", "<p>Écrivez-nous sur WhatsApp avec le départ, l’arrivée, la date, l’heure et le nombre de passagers et de bagages : vous recevez un devis rapidement. Les bagages sont limités en hélicoptère : préférez des sacs souples et indiquez-les dans la demande.</p>"),
 ],
 faq=[("Combien coûte un vol en hélicoptère Nice – Monaco ?", "Le tarif dépend de l’appareil, de la date et de l’horaire : un devis vous est envoyé pour chaque demande, sans engagement."),
      ("Combien de passagers dans un hélicoptère ?", "En général 5 à 6 dans un H125, jusqu’à 7 dans un bimoteur comme le H145 ou l’AW109."),
      ("L’hélicoptère est-il privatisé ?", "Oui, il est réservé pour vous seul ou votre groupe."),
      ("Et en cas de mauvais temps ?", "Le vol peut être décalé ou annulé par la compagnie ; nos chauffeurs peuvent assurer le trajet en voiture.")],
 related=[("/jet-prive-cote-dazur/", "Jet privé sur devis"), ("/helicoptere-h125-cote-dazur/", "Hélicoptère H125"),
          ("/helicoptere-nice-monaco-saint-tropez/", "Hélicoptère Nice, Monaco, Saint-Tropez"), ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco")],
 wa_text="Bonjour, je souhaite un devis pour un vol en hélicoptère"),
dict(slug="en/private-helicopter-french-riviera", lang="en", alt="helicoptere-prive-cote-dazur",
 title="Private helicopter French Riviera: Nice, Monaco, St-Tropez | EPS",
 desc="Private helicopter flights on request: Nice, Monaco, Cannes, Saint-Tropez and ski resorts, with your chauffeur at the heliport.",
 eyebrow="Private aviation · Helicopter · On request",
 h1="Private helicopter on the French Riviera, with your chauffeur at the heliport",
 intro="From Nice airport to Monaco in minutes, from Cannes harbour to the Gulf of Saint-Tropez, or up to the ski slopes: Elite Prestige Services arranges your private helicopter flight and the cars, a chauffeur to the heliport and another on arrival. " + LINE_EN,
 cta="Request a helicopter quote", cta_href=wa("Hello, I would like a quote for a helicopter flight: "),
 sections=[
  ("Our helicopters", CARDS),
  ("Most requested routes", HELI_ROUTES_EN),
  ("Heliports and chauffeur", "<p>Flights leave from Nice airport and the Cannes, Monaco and Saint-Tropez heliports. Your chauffeur drops you there with your luggage and another meets you on arrival for your hotel, villa or harbour. If weather grounds the flight, our chauffeurs take you by road. See also <a href=\"/en/helicopter-nice-monaco-saint-tropez/\">helicopter Nice, Monaco, Saint-Tropez</a>.</p>"),
  ("How to book", "<p>Message us on WhatsApp with departure, arrival, date, time and number of passengers and bags: you receive a quote quickly. Luggage space is limited in a helicopter: soft bags are best, mention them in your request.</p>"),
 ],
 faq=[("How much is a Nice – Monaco helicopter flight?", "The price depends on the aircraft, date and time: a quote is sent for every request, with no commitment."),
      ("How many passengers fit in a helicopter?", "Usually 5 to 6 in an H125, up to 7 in a twin-engine such as the H145 or AW109."),
      ("Is the helicopter private?", "Yes, it is reserved for you or your group only."),
      ("What if the weather is bad?", "The airline may delay or cancel the flight; our chauffeurs can drive you instead.")],
 related=[("/en/private-jet-charter-french-riviera/", "Private jet charter"), ("/en/h125-helicopter-charter-french-riviera/", "H125 helicopter"),
          ("/en/helicopter-nice-monaco-saint-tropez/", "Helicopter Nice, Monaco, Saint-Tropez"), ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco")],
 wa_text="Hello, I would like a quote for a helicopter flight"),
]
