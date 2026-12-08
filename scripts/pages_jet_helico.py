# Pages « Jet privé et hélicoptère sur devis » (07/12/2026, demande d'Anthony à partir de la brochure de notre courtier partenaire).
# NB (08/12/2026) : après régénération de ces pages, relancer scripts/fleet_cards.py (cartes « Nos appareils » avec photos).
# Faits repris de la brochure (temps de vol, catégories d'appareils, modèles, places, rayons d'action, altiports, FBO, opérateurs CTA).
# RÈGLES : aucun prix, aucun nom de partenaire, textes rédigés par nous (pas de copie de la brochure). Devis sur demande via WhatsApp.
import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05.py"))

ROUTES_FR = ("<table><thead><tr><th>Trajet</th><th>Temps de vol indicatif</th><th>Appareil type</th></tr></thead><tbody>"
 "<tr><td>Paris-Le Bourget — Nice</td><td>environ 1 h 20</td><td>jet léger (Citation CJ3 / CJ4)</td></tr>"
 "<tr><td>Paris — Londres</td><td>environ 50 min</td><td>jet léger (Citation M2)</td></tr>"
 "<tr><td>Paris — Genève</td><td>environ 1 h</td><td>jet super léger (Pilatus PC-24, Citation XLS+)</td></tr>"
 "<tr><td>Nice — Ibiza</td><td>environ 1 h 25</td><td>jet super léger (Phenom 300)</td></tr>"
 "<tr><td>Paris — Marrakech</td><td>environ 3 h 15</td><td>super midsize (Challenger 350)</td></tr>"
 "<tr><td>Paris — Doha</td><td>environ 6 h 30</td><td>super midsize (Challenger 350, Praetor 600)</td></tr>"
 "<tr><td>Paris — New York</td><td>environ 7 h 45</td><td>jet lourd (Falcon 900, Challenger 650)</td></tr>"
 "<tr><td>Paris — Singapour</td><td>environ 12 h 30</td><td>ultra long-courrier (Global 7500, G650)</td></tr>"
 "</tbody></table><p>Temps de vol indicatifs, hors conditions météo et trafic aérien.</p>")
ROUTES_EN = ("<table><thead><tr><th>Route</th><th>Typical flight time</th><th>Typical aircraft</th></tr></thead><tbody>"
 "<tr><td>Paris-Le Bourget — Nice</td><td>about 1 h 20</td><td>light jet (Citation CJ3 / CJ4)</td></tr>"
 "<tr><td>Paris — London</td><td>about 50 min</td><td>light jet (Citation M2)</td></tr>"
 "<tr><td>Paris — Geneva</td><td>about 1 h</td><td>super light jet (Pilatus PC-24, Citation XLS+)</td></tr>"
 "<tr><td>Nice — Ibiza</td><td>about 1 h 25</td><td>super light jet (Phenom 300)</td></tr>"
 "<tr><td>Paris — Marrakech</td><td>about 3 h 15</td><td>super midsize (Challenger 350)</td></tr>"
 "<tr><td>Paris — Doha</td><td>about 6 h 30</td><td>super midsize (Challenger 350, Praetor 600)</td></tr>"
 "<tr><td>Paris — New York</td><td>about 7 h 45</td><td>heavy jet (Falcon 900, Challenger 650)</td></tr>"
 "<tr><td>Paris — Singapore</td><td>about 12 h 30</td><td>ultra long range (Global 7500, G650)</td></tr>"
 "</tbody></table><p>Typical flight times, subject to weather and air traffic.</p>")

FLEET_FR = ("<ul>"
 "<li><strong>Hélicoptères</strong> (Airbus H125 / H145, Leonardo AW109) : 1 à 7 passagers, vols courts point à point, stations de ski, domaines privés.</li>"
 "<li><strong>Turbopropulseurs</strong> (Pilatus PC-12, King Air 350) : 4 à 8 passagers, pistes courtes comme La Môle – Saint-Tropez ou l’altiport de Courchevel.</li>"
 "<li><strong>Jets légers et midsize</strong> (Phenom 300, Citation CJ4, XLS+) : jusqu’à 8 passagers, liaisons directes en Europe en moins de 2 h 30.</li>"
 "<li><strong>Jets long-courriers</strong> (Falcon 7X / 8X, Gulfstream G650, Global) : 8 à 16 passagers, cabine où l’on tient debout, vols intercontinentaux sans escale.</li>"
 "<li><strong>Avions régionaux</strong> (ATR 42 / 72, Embraer 145 / 190) : 20 à 70 passagers, équipes sportives, délégations, séminaires.</li>"
 "<li><strong>Avions de ligne affrétés</strong> (Airbus A320, Boeing 737) : à partir de 100 passagers, congrès et grands événements d’entreprise.</li>"
 "</ul>")
FLEET_EN = ("<ul>"
 "<li><strong>Helicopters</strong> (Airbus H125 / H145, Leonardo AW109): 1 to 7 passengers, short point-to-point hops, ski resorts, private estates.</li>"
 "<li><strong>Turboprops</strong> (Pilatus PC-12, King Air 350): 4 to 8 passengers, short runways such as La Môle – Saint-Tropez or the Courchevel altiport.</li>"
 "<li><strong>Light and midsize jets</strong> (Phenom 300, Citation CJ4, XLS+): up to 8 passengers, direct flights across Europe in under 2 h 30.</li>"
 "<li><strong>Long-range jets</strong> (Falcon 7X / 8X, Gulfstream G650, Global): 8 to 16 passengers, stand-up cabin, non-stop intercontinental flights.</li>"
 "<li><strong>Regional aircraft</strong> (ATR 42 / 72, Embraer 145 / 190): 20 to 70 passengers, sports teams, delegations, seminars.</li>"
 "<li><strong>Chartered airliners</strong> (Airbus A320, Boeing 737): from 100 passengers, conferences and large corporate events.</li>"
 "</ul>")

PAGES = [
dict(
 slug="jet-prive-helicoptere-cote-dazur", lang="fr", alt="en/private-jet-helicopter-charter-french-riviera",
 title="Jet privé et hélicoptère sur devis, Côte d’Azur et Paris | EPS",
 desc="Jet privé ou hélicoptère sur devis depuis Nice, Cannes-Mandelieu ou Paris-Le Bourget, avec votre chauffeur jusqu’au pied de l’appareil.",
 eyebrow="Aviation privée · Jet & hélicoptère · Sur devis",
 h1="Jet privé et hélicoptère sur devis, avec votre chauffeur jusqu’à l’appareil",
 intro=("Un vol Paris – Nice pour une réunion, un saut en hélicoptère vers Monaco ou Saint-Tropez, un week-end à Ibiza ou à Courchevel : "
        "Elite Prestige Services organise votre vol privé avec un courtier aérien partenaire, et votre chauffeur vous dépose au pied de "
        "l’avion puis vous attend à l’arrivée. Le vol est facturé directement par notre partenaire ; nous nous occupons de vos trajets en voiture."),
 cta="Demander un devis de vol", cta_href="https://wa.me/33745495321?text=Bonjour%2C%20je%20souhaite%20un%20devis%20pour%20un%20vol%20priv%C3%A9%20(jet%20ou%20h%C3%A9licopt%C3%A8re)",
 sections=[
  ("Comment ça se passe", "<p><strong>1. Vous nous écrivez</strong> sur WhatsApp : départ, destination, date, heure souhaitée et nombre de "
   "passagers et de bagages. <strong>2. Vous recevez une sélection d’appareils</strong> avec leur devis, en général en quelques heures. "
   "<strong>3. Vous validez</strong> : le vol est confirmé par contrat électronique avec l’opérateur. <strong>4. Votre chauffeur</strong> "
   "vient vous chercher et vous conduit au terminal d’aviation d’affaires, au plus près de l’appareil ; à l’arrivée, un chauffeur vous "
   "attend au pied de la passerelle ou à la sortie du terminal. Les vols sont réservés à l’unité : pas de forfait d’heures ni d’adhésion.</p>"),
  ("Des opérateurs certifiés", "<p>Les vols sont réalisés par des compagnies aériennes titulaires d’un certificat de transporteur aérien "
   "(CTA / AOC), sélectionnées par notre courtier partenaire parmi des milliers d’appareils en Europe et dans le monde. Elite Prestige "
   "Services n’exploite pas d’avions ni d’hélicoptères : nous vous mettons en relation et nous assurons les trajets au sol. Le contrat de "
   "vol est conclu avec l’opérateur.</p>"),
  ("Exemples de trajets et temps de vol", ROUTES_FR),
  ("Quel appareil pour quel voyage ?", FLEET_FR),
  ("L’hélicoptère sur la Côte d’Azur", "<p>Depuis l’aéroport de Nice, l’hélicoptère relie Monaco, Cannes ou le golfe de Saint-Tropez en "
   "quelques minutes, au lieu d’une route souvent chargée en saison. C’est aussi la solution pour rejoindre une station de ski des Alpes, "
   "un domaine viticole ou un lieu sans aéroport. Votre chauffeur vous attend à l’héliport ou au point autorisé pour vous conduire à "
   "l’hôtel, à la villa ou au port. Si la météo empêche le vol, la route reste possible : environ 30 minutes de Nice à Monaco et 35 "
   "minutes jusqu’à Cannes hors trafic.</p>"),
  ("Au sol, avant et après le vol", "<p>En aviation d’affaires, on passe par un terminal privé (FBO) : accueil personnalisé, formalités "
   "rapides, embarquement en une quinzaine de minutes. Votre chauffeur vous y dépose à <a href=\"/aviation-privee-aeroport-nice/\">l’aéroport "
   "de Nice</a>, à <a href=\"/aviation-privee-cannes-mandelieu/\">Cannes-Mandelieu</a> ou au Bourget, avec les bagages. Restauration à bord, "
   "régimes particuliers et Wi-Fi peuvent être demandés avec le devis.</p>"),
  ("Pistes courtes et altiports", "<p>Certains terrains demandent des appareils et des pilotes qualifiés : l’altiport de Courchevel, "
   "La Môle – Saint-Tropez, Sion ou Samedan pour Saint-Moritz. Les turbopropulseurs et certains jets légers y ont accès ; indiquez-nous "
   "votre destination finale et nous vérifions la faisabilité.</p>"),
  ("Groupes, équipes et séminaires", "<p>Délégation d’entreprise, équipe sportive, invités d’un mariage ou d’un séminaire : des avions "
   "régionaux ou des avions de ligne peuvent être affrétés pour 20 à plus de 150 personnes. Nos chauffeurs et nos partenaires assurent "
   "ensuite les navettes entre l’aéroport et l’hôtel ou le lieu de l’événement.</p>"),
 ],
 faq=[
  ("Combien coûte un vol en jet privé ?", "Le prix dépend de l’appareil, du trajet, de la date et de l’endroit où se trouve l’avion au moment de la demande. Nous vous envoyons un devis précis pour chaque demande."),
  ("Dans quel délai peut-on partir ?", "Il n’y a pas de délai minimum : selon la disponibilité des appareils, un départ peut être organisé le jour même. Plus la demande est anticipée, plus le choix est large."),
  ("Qui réalise le vol ?", "Une compagnie aérienne titulaire d’un certificat de transporteur aérien, choisie par notre courtier partenaire. Elite Prestige Services organise la demande et les trajets au sol."),
  ("Le chauffeur peut-il aller jusqu’à l’avion ?", "Dans les terminaux d’aviation d’affaires, l’accès au pied de l’appareil est souvent possible selon les règles de l’aéroport ; sinon le chauffeur vous attend à la sortie du terminal."),
  ("Peut-on réserver un hélicoptère de Nice à Monaco ?", "Oui, sur devis. Votre chauffeur peut vous déposer à l’héliport et un autre vous attendre à l’arrivée."),
  ("Peut-on voyager avec des animaux ou beaucoup de bagages ?", "Oui, à préciser dans la demande : le choix de l’appareil en tient compte."),
 ],
 related=[("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice"), ("/aviation-privee-cannes-mandelieu/", "Aéroport de Cannes-Mandelieu"),
          ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco"), ("/chauffeur-prive-saint-tropez/", "Chauffeur privé Saint-Tropez"),
          ("/chauffeur-prive-paris/", "Chauffeur privé Paris")],
 wa_text="Bonjour, je souhaite un devis pour un vol privé (jet ou hélicoptère)",
),
dict(
 slug="en/private-jet-helicopter-charter-french-riviera", lang="en", alt="jet-prive-helicoptere-cote-dazur",
 title="Private jet and helicopter charter, French Riviera & Paris | EPS",
 desc="Private jet or helicopter on request from Nice, Cannes-Mandelieu or Paris-Le Bourget, with your chauffeur right to the aircraft.",
 eyebrow="Private aviation · Jet & helicopter · On request",
 h1="Private jet and helicopter charter, with your chauffeur to the aircraft",
 intro=("A Paris – Nice flight for a meeting, a helicopter hop to Monaco or Saint-Tropez, a weekend in Ibiza or Courchevel: Elite Prestige "
        "Services arranges your private flight with a partner air charter broker, and your chauffeur drops you at the aircraft and meets "
        "you on arrival. The flight is billed directly by our partner; we take care of your car transfers."),
 cta="Request a flight quote", cta_href="https://wa.me/33745495321?text=Hello%2C%20I%20would%20like%20a%20quote%20for%20a%20private%20flight%20(jet%20or%20helicopter)",
 sections=[
  ("How it works", "<p><strong>1. Message us</strong> on WhatsApp: departure, destination, date, preferred time, number of passengers "
   "and bags. <strong>2. You receive a choice of aircraft</strong> with quotes, usually within a few hours. <strong>3. You confirm</strong>: "
   "the flight is booked by e-contract with the operator. <strong>4. Your chauffeur</strong> picks you up and drives you to the business "
   "aviation terminal, as close to the aircraft as allowed; on arrival a chauffeur waits at the steps or at the terminal exit. Flights are "
   "booked one at a time: no hour packages, no membership.</p>"),
  ("Certified operators", "<p>Flights are operated by airlines holding an Air Operator Certificate (AOC), selected by our partner broker "
   "from thousands of aircraft in Europe and worldwide. Elite Prestige Services does not operate aircraft: we make the introduction and "
   "handle the ground transport. The flight contract is with the operator.</p>"),
  ("Sample routes and flight times", ROUTES_EN),
  ("Which aircraft for which trip?", FLEET_EN),
  ("Helicopters on the French Riviera", "<p>From Nice airport, a helicopter reaches Monaco, Cannes or the Gulf of Saint-Tropez in minutes "
   "instead of a road that is often jammed in season. It is also the way to an Alpine ski resort, a wine estate or a site with no airport. "
   "Your chauffeur meets you at the heliport or the authorised point and drives you to your hotel, villa or harbour. If weather grounds the "
   "flight, the road is still there: about 30 minutes from Nice to Monaco and 35 minutes to Cannes outside traffic.</p>"),
  ("On the ground, before and after the flight", "<p>Business aviation uses private terminals (FBOs): personal welcome, quick formalities, "
   "boarding in around fifteen minutes. Your chauffeur drops you there at Nice, Cannes-Mandelieu or Le Bourget, luggage included. Catering, "
   "dietary requests and Wi-Fi can be added to the quote.</p>"),
  ("Short runways and altiports", "<p>Some airfields need specific aircraft and qualified pilots: the Courchevel altiport, La Môle – "
   "Saint-Tropez, Sion or Samedan for St. Moritz. Turboprops and some light jets can land there; tell us your final destination and we "
   "check feasibility.</p>"),
  ("Groups, teams and seminars", "<p>Corporate delegations, sports teams, wedding or seminar guests: regional aircraft or airliners can be "
   "chartered for 20 to more than 150 people. Our chauffeurs and partners then run the shuttles between airport and hotel or venue.</p>"),
 ],
 faq=[
  ("How much does a private jet flight cost?", "It depends on the aircraft, the route, the date and where the aircraft is when you ask. We send a detailed quote for every request."),
  ("How soon can we fly?", "There is no minimum notice: depending on aircraft availability, a same-day departure can be arranged. The earlier you ask, the wider the choice."),
  ("Who operates the flight?", "An airline holding an Air Operator Certificate, chosen by our partner broker. Elite Prestige Services handles the request and the ground transport."),
  ("Can the chauffeur drive to the aircraft?", "At business aviation terminals, planeside access is often possible depending on airport rules; otherwise the chauffeur waits at the terminal exit."),
  ("Can we book a helicopter from Nice to Monaco?", "Yes, on request. A chauffeur can drop you at the heliport and another meet you on arrival."),
  ("Can we travel with pets or a lot of luggage?", "Yes, just say so in your request: the aircraft is chosen accordingly."),
 ],
 related=[("/en/private-chauffeur-cannes/", "Private chauffeur Cannes"), ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco"),
          ("/en/private-chauffeur-saint-tropez/", "Saint-Tropez private chauffeur"), ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet & greet")],
 wa_text="Hello, I would like a quote for a private flight (jet or helicopter)",
),
]
