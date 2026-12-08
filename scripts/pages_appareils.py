# Pages « modèle d'appareil » (08/12/2026, demande d'Anthony : pages par modèle à partir de la brochure du partenaire aérien).
# RÈGLES : aucun prix, aucun nom du partenaire, chiffres arrondis « selon la configuration », vol facturé par l'opérateur / le partenaire,
# EPS = mise en relation + trajets en voiture. Photos : brochure du partenaire (avec son accord), légendes génériques.
WA = "https://wa.me/33745495321?text="
import urllib.parse
def wa(t): return WA + urllib.parse.quote(t, safe="")
def fig(src, alt): return f'<figure style="margin:0 0 18px;max-width:720px"><img src="/assets/v2/aviation/{src}" alt="{alt}" width="800" height="450" loading="eager" decoding="async" style="width:100%;height:auto;border-radius:14px;display:block"></figure>'

HUB_FR = ("/jet-prive-cote-dazur/", "Jet privé : tous les appareils")
HELI_FR = ("/helicoptere-prive-cote-dazur/", "Hélicoptère sur la Côte d’Azur")
HUB_EN = ("/en/private-jet-charter-french-riviera/", "Private jet: all aircraft")
HELI_EN = ("/en/private-helicopter-french-riviera/", "Private helicopter French Riviera")

ON_GROUND_FR = ("<p>Votre chauffeur Elite Prestige Services vient vous chercher à l’hôtel, à la villa ou au bureau et vous dépose au terminal "
 "d’aviation d’affaires : <a href=\"/aviation-privee-aeroport-nice/\">aéroport de Nice</a>, <a href=\"/aviation-privee-cannes-mandelieu/\">Cannes-Mandelieu</a> "
 "ou Paris-Le Bourget. À l’arrivée, un chauffeur vous attend à la sortie du terminal ou au pied de l’appareil quand l’aéroport le permet. "
 "Les vols sont réalisés par des compagnies aériennes certifiées et facturés directement par le prestataire aérien ; nous nous occupons de vos trajets en voiture.</p>")
ON_GROUND_EN = ("<p>Your Elite Prestige Services chauffeur picks you up at your hotel, villa or office and drops you at the business aviation "
 "terminal: Nice airport, Cannes-Mandelieu or Paris-Le Bourget. On arrival a chauffeur meets you at the terminal exit, or planeside where the "
 "airport allows it. Flights are operated by certified airlines and billed directly by the air charter provider; we take care of your car transfers.</p>")
HOW_FR = ("<p>Écrivez-nous sur WhatsApp avec le départ, la destination, la date et le nombre de passagers et de bagages. Vous recevez un devis "
 "pour l’appareil proposé, avec d’autres modèles si un appareil plus adapté est disponible. Le prix dépend du trajet, de la date et de "
 "l’endroit où se trouve l’appareil : il est donné pour chaque demande, sans engagement.</p>")
HOW_EN = ("<p>Message us on WhatsApp with departure, destination, date and number of passengers and bags. You receive a quote for the "
 "proposed aircraft, with alternatives if a better-suited one is available. The price depends on the route, the date and where the aircraft "
 "is: it is quoted for each request, with no commitment.</p>")
SPEC_NOTE_FR = "<p>Chiffres indicatifs : ils varient selon la version, l’aménagement de la cabine, la charge et la météo.</p>"
SPEC_NOTE_EN = "<p>Indicative figures: they vary with the version, cabin layout, payload and weather.</p>"

def specs(rows, lang):
    h = ("Caractéristique", "Valeur indicative") if lang == "fr" else ("Feature", "Indicative value")
    return ("<table><thead><tr><th>" + h[0] + "</th><th>" + h[1] + "</th></tr></thead><tbody>"
            + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</tbody></table>"
            + (SPEC_NOTE_FR if lang == "fr" else SPEC_NOTE_EN))

PAGES = [
# ---------------- Citation CJ3 / CJ4 ----------------
dict(slug="jet-prive-citation-cj3-cj4", lang="fr", alt="en/citation-cj3-cj4-private-jet-charter",
 title="Location jet privé Citation CJ3 / CJ4, Nice et Paris | EPS",
 desc="Citation CJ3 ou CJ4 sur devis : jet léger idéal pour Paris – Nice, Londres ou Genève, avec votre chauffeur jusqu’à l’appareil.",
 eyebrow="Jet léger · Cessna Citation CJ3 / CJ4 · Sur devis",
 h1="Jet privé Citation CJ3 / CJ4 sur devis, au départ de Nice, Cannes ou Paris",
 intro="Le Citation CJ3 et son successeur le CJ4 sont parmi les jets légers les plus utilisés en Europe : rapides, économiques à l’heure de vol et capables de se poser sur des pistes plus courtes qu’un gros jet. C’est l’appareil type d’un Paris – Nice d’environ 1 h 20.",
 cta="Demander un devis Citation", cta_href=wa("Bonjour, je souhaite un devis pour un vol en Citation CJ3 / CJ4 : "),
 sections=[
  ("L’appareil", fig("fleet-light.webp", "Jet privé léger") + specs([("Passagers", "6 à 8 selon l’aménagement"), ("Rayon d’action", "environ 3 500 à 3 800 km"), ("Vitesse de croisière", "environ 750 à 830 km/h"), ("Cabine", "sièges club en cuir, petit espace bagages en cabine, soute à l’arrière")], "fr")),
  ("Pour quels trajets ?", "<p>Le CJ3 / CJ4 est fait pour les liaisons européennes de 1 à 3 heures : Paris-Le Bourget – Nice (environ 1 h 20), Nice – Genève, Nice – Londres, Cannes-Mandelieu – Milan, Munich ou Barcelone. Pour un aller-retour dans la journée, c’est souvent le meilleur rapport entre confort et prix. Au-delà de 8 passagers ou pour un vol de plus de 3 heures, un <a href=\"/jet-prive-challenger-350/\">Challenger 350</a> est plus adapté.</p>"),
  ("Comment demander un devis", HOW_FR),
  ("Votre chauffeur avant et après le vol", ON_GROUND_FR),
 ],
 faq=[("Combien de passagers dans un Citation CJ3 ?", "En général 6 à 7 passagers, jusqu’à 8 selon l’aménagement, avec des bagages de taille raisonnable."),
      ("Le CJ3 peut-il atterrir à Cannes-Mandelieu ?", "Oui, les jets légers comme le Citation CJ3 et CJ4 fréquentent l’aéroport de Cannes-Mandelieu, sous réserve des règles et horaires de l’aéroport."),
      ("Quel est le prix d’un vol en Citation CJ3 ?", "Pour un Citation, le prix dépend surtout du trajet, de la date et de la base de l’avion : nous vous envoyons un devis à chaque demande."),
      ("Qui exploite l’avion ?", "Une compagnie aérienne certifiée, titulaire d’un certificat de transporteur aérien, qui facture le vol. Elite Prestige Services s’occupe de votre demande et des trajets en voiture.")],
 related=[HUB_FR, ("/jet-prive-paris-nice/", "Jet privé Paris – Nice"), ("/jet-prive-phenom-300/", "Phenom 300"), ("/aviation-privee-cannes-mandelieu/", "Aéroport de Cannes-Mandelieu")],
 wa_text="Bonjour, je souhaite un devis pour un vol en Citation CJ3 / CJ4"),
dict(slug="en/citation-cj3-cj4-private-jet-charter", lang="en", alt="jet-prive-citation-cj3-cj4",
 title="Citation CJ3 / CJ4 private jet charter, Nice & Paris | EPS",
 desc="Citation CJ3 or CJ4 on request: the light jet for Paris – Nice, London or Geneva, with your chauffeur right to the aircraft.",
 eyebrow="Light jet · Cessna Citation CJ3 / CJ4 · On request",
 h1="Citation CJ3 / CJ4 private jet charter from Nice, Cannes or Paris",
 intro="The Citation CJ3 and its successor the CJ4 are among the most flown light jets in Europe: fast, efficient per flight hour and able to use shorter runways than a large jet. It is the typical aircraft for a Paris – Nice flight of about 1 h 20.",
 cta="Request a Citation quote", cta_href=wa("Hello, I would like a quote for a Citation CJ3 / CJ4 flight: "),
 sections=[
  ("The aircraft", fig("fleet-light.webp", "Light private jet") + specs([("Passengers", "6 to 8 depending on layout"), ("Range", "about 3,500 to 3,800 km"), ("Cruise speed", "about 750 to 830 km/h"), ("Cabin", "leather club seats, small in-cabin luggage space, rear baggage hold")], "en")),
  ("Which routes?", "<p>The CJ3 / CJ4 is made for European flights of 1 to 3 hours: Paris-Le Bourget – Nice (about 1 h 20), Nice – Geneva, Nice – London, Cannes-Mandelieu – Milan, Munich or Barcelona. For a same-day return trip it is often the best balance between comfort and price. Above 8 passengers or beyond 3 hours, a <a href=\"/en/challenger-350-private-jet-charter/\">Challenger 350</a> is a better fit.</p>"),
  ("How to get a quote", HOW_EN),
  ("Your chauffeur before and after the flight", ON_GROUND_EN),
 ],
 faq=[("How many passengers fit in a Citation CJ3?", "Usually 6 to 7 passengers, up to 8 depending on layout, with reasonably sized luggage."),
      ("Can the CJ3 land at Cannes-Mandelieu?", "Yes, light jets such as the Citation CJ3 and CJ4 use Cannes-Mandelieu airport, subject to the airport's rules and opening hours."),
      ("How much is a Citation CJ3 flight?", "For a Citation, the price mostly depends on the route, the date and the aircraft's home base: we send a quote for every request."),
      ("Who operates the aircraft?", "A certified airline holding an Air Operator Certificate, which bills the flight. Elite Prestige Services handles your request and car transfers.")],
 related=[HUB_EN, ("/en/private-jet-paris-nice/", "Private jet Paris – Nice"), ("/en/phenom-300-private-jet-charter/", "Phenom 300"), ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet & greet")],
 wa_text="Hello, I would like a quote for a Citation CJ3 / CJ4 flight"),
# ---------------- Phenom 300 ----------------
dict(slug="jet-prive-phenom-300", lang="fr", alt="en/phenom-300-private-jet-charter",
 title="Location jet privé Phenom 300, Côte d’Azur et Paris | EPS",
 desc="Embraer Phenom 300 sur devis : jet léger rapide pour Nice – Ibiza, Paris ou Genève, avec votre chauffeur au pied de l’avion.",
 eyebrow="Jet super léger · Embraer Phenom 300 · Sur devis",
 h1="Jet privé Phenom 300 sur devis, depuis Nice, Cannes ou Paris",
 intro="L’Embraer Phenom 300 est le jet léger le plus vendu au monde depuis des années. Plus rapide et plus spacieux que la plupart des jets de sa catégorie, il relie par exemple Nice à Ibiza en environ 1 h 25.",
 cta="Demander un devis Phenom 300", cta_href=wa("Bonjour, je souhaite un devis pour un vol en Phenom 300 : "),
 sections=[
  ("L’appareil", fig("photo-phenom.webp", "Jet privé en vol au-dessus des Alpes") + specs([("Passagers", "6 à 8 selon l’aménagement"), ("Rayon d’action", "environ 3 300 à 3 600 km"), ("Vitesse de croisière", "environ 830 km/h"), ("Cabine", "grands hublots, toilettes à l’arrière, soute à bagages spacieuse pour la catégorie")], "fr")),
  ("Pour quels trajets ?", "<p>Le Phenom 300 est idéal pour les vols de 1 à 3 heures : Nice – Ibiza, Nice – Paris, Cannes – Genève, Nice – Olbia pour la Sardaigne, Nice – Mykonos avec une escale selon la charge. Sa soute plus grande que celle de nombreux jets légers en fait un bon choix pour les séjours avec bagages ou sacs de golf.</p>"),
  ("Comment demander un devis", HOW_FR),
  ("Votre chauffeur avant et après le vol", ON_GROUND_FR),
 ],
 faq=[("Combien de passagers dans un Phenom 300 ?", "En général 6 à 7 passagers, jusqu’à 8 selon l’aménagement."),
      ("Phenom 300 ou Citation CJ3 ?", "Les deux sont des jets légers. Le Phenom 300 est un peu plus rapide et a une soute plus grande ; le choix dépend aussi de la disponibilité des appareils le jour de votre vol."),
      ("Quel est le prix d’un vol en Phenom 300 ?", "Le tarif d’un Phenom 300 varie selon la distance, la date et l’aéroport où stationne l’appareil ; un devis précis est envoyé pour chaque demande."),
      ("Peut-on faire Nice – Ibiza dans la journée ?", "Oui, environ 1 h 25 de vol : un aller-retour dans la journée est possible selon les horaires des aéroports.")],
 related=[HUB_FR, ("/jet-prive-nice-ibiza/", "Jet privé Nice – Ibiza"), ("/jet-prive-citation-cj3-cj4/", "Citation CJ3 / CJ4"), ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice")],
 wa_text="Bonjour, je souhaite un devis pour un vol en Phenom 300"),
dict(slug="en/phenom-300-private-jet-charter", lang="en", alt="jet-prive-phenom-300",
 title="Phenom 300 private jet charter, French Riviera & Paris | EPS",
 desc="Embraer Phenom 300 on request: fast light jet for Nice – Ibiza, Paris or Geneva, with your chauffeur right to the aircraft.",
 eyebrow="Super light jet · Embraer Phenom 300 · On request",
 h1="Phenom 300 private jet charter from Nice, Cannes or Paris",
 intro="The Embraer Phenom 300 has been the best-selling light jet in the world for years. Faster and roomier than most jets in its class, it flies Nice to Ibiza in about 1 h 25.",
 cta="Request a Phenom 300 quote", cta_href=wa("Hello, I would like a quote for a Phenom 300 flight: "),
 sections=[
  ("The aircraft", fig("photo-phenom.webp", "Private jet flying over the Alps") + specs([("Passengers", "6 to 8 depending on layout"), ("Range", "about 3,300 to 3,600 km"), ("Cruise speed", "about 830 km/h"), ("Cabin", "large windows, aft lavatory, generous baggage hold for its class")], "en")),
  ("Which routes?", "<p>The Phenom 300 is ideal for 1 to 3 hour flights: Nice – Ibiza, Nice – Paris, Cannes – Geneva, Nice – Olbia for Sardinia, Nice – Mykonos with a stop depending on payload. Its hold is larger than many light jets, which makes it a good choice for trips with luggage or golf bags.</p>"),
  ("How to get a quote", HOW_EN),
  ("Your chauffeur before and after the flight", ON_GROUND_EN),
 ],
 faq=[("How many passengers fit in a Phenom 300?", "Usually 6 to 7 passengers, up to 8 depending on layout."),
      ("Phenom 300 or Citation CJ3?", "Both are light jets. The Phenom 300 is slightly faster with a larger hold; the choice also depends on which aircraft are available on your date."),
      ("How much is a Phenom 300 flight?", "A Phenom 300 is priced on distance, date and the airport where the aircraft is parked; a detailed quote is sent for each request."),
      ("Can we do Nice – Ibiza and back in a day?", "Yes, about 1 h 25 each way: a same-day return is possible depending on airport hours.")],
 related=[HUB_EN, ("/en/private-jet-nice-ibiza/", "Private jet Nice – Ibiza"), ("/en/citation-cj3-cj4-private-jet-charter/", "Citation CJ3 / CJ4"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa_text="Hello, I would like a quote for a Phenom 300 flight"),
# ---------------- Challenger 350 ----------------
dict(slug="jet-prive-challenger-350", lang="fr", alt="en/challenger-350-private-jet-charter",
 title="Location jet privé Challenger 350, Nice et Paris | EPS",
 desc="Challenger 350 sur devis : jet super midsize avec cabine où l’on tient debout, pour Marrakech, Moscou ou le Moyen-Orient depuis Nice.",
 eyebrow="Super midsize · Bombardier Challenger 350 · Sur devis",
 h1="Jet privé Challenger 350 sur devis, au départ de Nice, Cannes ou Paris",
 intro="Le Bombardier Challenger 350 est l’un des jets d’affaires les plus demandés de sa catégorie : une cabine large où l’on tient debout, jusqu’à une dizaine de passagers et un rayon d’action qui permet Paris – Marrakech ou Nice – Moyen-Orient sans escale selon la charge.",
 cta="Demander un devis Challenger", cta_href=wa("Bonjour, je souhaite un devis pour un vol en Challenger 350 : "),
 sections=[
  ("L’appareil", fig("photo-challenger.webp", "Jet d’affaires sur un tarmac enneigé") + specs([("Passagers", "8 à 10 selon l’aménagement"), ("Rayon d’action", "environ 5 500 à 5 900 km"), ("Vitesse de croisière", "environ 850 à 870 km/h"), ("Cabine", "plancher plat, hauteur debout, sièges convertibles en couchettes, grande soute accessible en vol")], "fr")),
  ("Pour quels trajets ?", "<p>Le Challenger 350 prend le relais des jets légers dès que le vol dépasse 3 heures ou que le groupe compte plus de 7 personnes : Paris – Marrakech (environ 3 h 15), Nice – Moscou, Nice – Tel-Aviv, Paris – Doha (environ 6 h 30). C’est aussi un choix confortable pour les familles avec beaucoup de bagages.</p>"),
  ("Comment demander un devis", HOW_FR),
  ("Votre chauffeur avant et après le vol", ON_GROUND_FR),
 ],
 faq=[("Combien de passagers dans un Challenger 350 ?", "En général 8 à 9 passagers, jusqu’à 10 selon l’aménagement."),
      ("Peut-on dormir à bord ?", "Oui, les sièges se convertissent en couchettes pour les vols de nuit."),
      ("Quel est le prix d’un vol en Challenger 350 ?", "Un Challenger 350 se chiffre selon la durée du vol, la date et le positionnement de l’avion : chaque demande reçoit son devis."),
      ("Le Challenger 350 peut-il se poser à Cannes-Mandelieu ?", "Cela dépend des restrictions de l’aéroport et de l’appareil ; sinon le vol se pose à Nice, à environ 35 minutes de Cannes en voiture.")],
 related=[HUB_FR, ("/jet-prive-citation-cj3-cj4/", "Citation CJ3 / CJ4"), ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice"), ("/chauffeur-prive-paris/", "Chauffeur privé Paris")],
 wa_text="Bonjour, je souhaite un devis pour un vol en Challenger 350"),
dict(slug="en/challenger-350-private-jet-charter", lang="en", alt="jet-prive-challenger-350",
 title="Challenger 350 private jet charter, Nice & Paris | EPS",
 desc="Challenger 350 on request: super midsize jet with stand-up cabin for Marrakech, the Middle East or Moscow from Nice or Paris.",
 eyebrow="Super midsize · Bombardier Challenger 350 · On request",
 h1="Challenger 350 private jet charter from Nice, Cannes or Paris",
 intro="The Bombardier Challenger 350 is one of the most requested business jets in its class: a wide stand-up cabin, up to about ten passengers and the range for Paris – Marrakech or Nice – Middle East non-stop depending on payload.",
 cta="Request a Challenger quote", cta_href=wa("Hello, I would like a quote for a Challenger 350 flight: "),
 sections=[
  ("The aircraft", fig("photo-challenger.webp", "Business jet on a snowy apron") + specs([("Passengers", "8 to 10 depending on layout"), ("Range", "about 5,500 to 5,900 km"), ("Cruise speed", "about 850 to 870 km/h"), ("Cabin", "flat floor, stand-up height, seats that convert to beds, large baggage hold accessible in flight")], "en")),
  ("Which routes?", "<p>The Challenger 350 takes over from light jets once the flight is longer than 3 hours or the group is larger than 7: Paris – Marrakech (about 3 h 15), Nice – Moscow, Nice – Tel Aviv, Paris – Doha (about 6 h 30). It is also a comfortable choice for families with a lot of luggage.</p>"),
  ("How to get a quote", HOW_EN),
  ("Your chauffeur before and after the flight", ON_GROUND_EN),
 ],
 faq=[("How many passengers fit in a Challenger 350?", "Usually 8 to 9 passengers, up to 10 depending on layout."),
      ("Can we sleep on board?", "Yes, the seats convert to beds for overnight flights."),
      ("How much is a Challenger 350 flight?", "A Challenger 350 is priced on flight time, date and aircraft positioning: each request gets its own quote."),
      ("Can the Challenger 350 land at Cannes-Mandelieu?", "It depends on airport restrictions and the aircraft; otherwise the flight lands in Nice, about 35 minutes from Cannes by car.")],
 related=[HUB_EN, ("/en/citation-cj3-cj4-private-jet-charter/", "Citation CJ3 / CJ4"), ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet & greet"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa_text="Hello, I would like a quote for a Challenger 350 flight"),
# ---------------- Pilatus PC-12 ----------------
dict(slug="pilatus-pc-12-courchevel-saint-tropez", lang="fr", alt="en/pilatus-pc-12-charter-courchevel-saint-tropez",
 title="Pilatus PC-12 : vol privé Courchevel et Saint-Tropez | EPS",
 desc="Pilatus PC-12 sur devis : le turbopropulseur des pistes courtes, pour l’altiport de Courchevel ou La Môle – Saint-Tropez.",
 eyebrow="Turbopropulseur · Pilatus PC-12 · Sur devis",
 h1="Vol privé en Pilatus PC-12 vers Courchevel et Saint-Tropez",
 intro="Le Pilatus PC-12 est un monomoteur turbopropulseur suisse, apprécié pour sa capacité à se poser sur des pistes courtes où les jets ne vont pas : l’altiport de Courchevel en hiver, l’aérodrome de La Môle au plus près de Saint-Tropez en été.",
 cta="Demander un devis PC-12", cta_href=wa("Bonjour, je souhaite un devis pour un vol en Pilatus PC-12 : "),
 sections=[
  ("L’appareil", fig("fleet-turbo.webp", "Turbopropulseur Pilatus PC-12") + specs([("Passagers", "6 à 8 selon l’aménagement"), ("Rayon d’action", "environ 3 000 à 3 400 km"), ("Vitesse de croisière", "environ 500 à 540 km/h"), ("Atout", "pistes courtes et altiports, grande porte cargo pour les skis et bagages volumineux")], "fr")),
  ("Courchevel et La Môle – Saint-Tropez", "<p>L’altiport de Courchevel a une piste courte et en pente, réservée à des pilotes qualifiés : le PC-12 fait partie des appareils qui peuvent s’y poser, à quelques minutes des pistes de ski. En été, l’aérodrome de La Môle évite la route très chargée vers Saint-Tropez. Pour un <a href=\"/vol-prive-altiport-courchevel/\">vol vers Courchevel</a>, nos chauffeurs vous déposent à l’aéroport de Nice ou de Cannes-Mandelieu ; à La Môle, un chauffeur peut vous attendre pour rejoindre <a href=\"/chauffeur-prive-saint-tropez/\">Saint-Tropez</a>.</p>"),
  ("Comment demander un devis", HOW_FR),
  ("Votre chauffeur avant et après le vol", ON_GROUND_FR),
 ],
 faq=[("Combien de passagers dans un Pilatus PC-12 ?", "En général 6 passagers en configuration affaires, jusqu’à 8 selon l’aménagement."),
      ("Peut-on emporter ses skis ?", "Oui, la grande porte cargo arrière permet de charger skis et bagages volumineux ; indiquez-les dans la demande."),
      ("Quel est le prix d’un vol en PC-12 ?", "Pour un PC-12, comptez sur un devis sur mesure : il tient compte du terrain d’arrivée, de la date et de l’endroit où se trouve l’appareil."),
      ("Le vol vers Courchevel est-il toujours possible ?", "L’altiport dépend fortement de la météo et des horaires d’ouverture. En cas d’impossibilité, une solution via un autre aéroport est proposée.")],
 related=[HUB_FR, ("/vol-prive-altiport-courchevel/", "Vol privé vers Courchevel"), ("/helicoptere-nice-monaco-saint-tropez/", "Hélicoptère Nice, Monaco, Saint-Tropez"), ("/chauffeur-prive-saint-tropez/", "Chauffeur privé Saint-Tropez")],
 wa_text="Bonjour, je souhaite un devis pour un vol en Pilatus PC-12"),
dict(slug="en/pilatus-pc-12-charter-courchevel-saint-tropez", lang="en", alt="pilatus-pc-12-courchevel-saint-tropez",
 title="Pilatus PC-12 charter: Courchevel & Saint-Tropez | EPS",
 desc="Pilatus PC-12 on request: the short-runway turboprop for the Courchevel altiport or La Môle – Saint-Tropez, with your chauffeur.",
 eyebrow="Turboprop · Pilatus PC-12 · On request",
 h1="Pilatus PC-12 private flights to Courchevel and Saint-Tropez",
 intro="The Pilatus PC-12 is a Swiss single-engine turboprop, valued for landing on short runways where jets cannot go: the Courchevel altiport in winter, La Môle airfield closest to Saint-Tropez in summer.",
 cta="Request a PC-12 quote", cta_href=wa("Hello, I would like a quote for a Pilatus PC-12 flight: "),
 sections=[
  ("The aircraft", fig("fleet-turbo.webp", "Pilatus PC-12 turboprop") + specs([("Passengers", "6 to 8 depending on layout"), ("Range", "about 3,000 to 3,400 km"), ("Cruise speed", "about 500 to 540 km/h"), ("Strength", "short runways and altiports, large cargo door for skis and bulky luggage")], "en")),
  ("Courchevel and La Môle – Saint-Tropez", "<p>The Courchevel altiport has a short, sloping runway restricted to qualified pilots: the PC-12 is one of the aircraft that can land there, minutes from the slopes. In summer, La Môle airfield avoids the congested road to Saint-Tropez. For a <a href=\"/en/private-flight-courchevel-altiport/\">flight to Courchevel</a>, our chauffeurs drop you at Nice or Cannes-Mandelieu airport; at La Môle a chauffeur can meet you for the drive to <a href=\"/en/private-chauffeur-saint-tropez/\">Saint-Tropez</a>.</p>"),
  ("How to get a quote", HOW_EN),
  ("Your chauffeur before and after the flight", ON_GROUND_EN),
 ],
 faq=[("How many passengers fit in a Pilatus PC-12?", "Usually 6 passengers in executive layout, up to 8 depending on configuration."),
      ("Can we bring skis?", "Yes, the large rear cargo door takes skis and bulky luggage; mention them in your request."),
      ("How much is a PC-12 flight?", "A PC-12 flight gets a tailored quote that takes into account the arrival airfield, the date and where the aircraft is."),
      ("Is the Courchevel flight always possible?", "The altiport depends heavily on weather and opening hours. If it cannot be used, an alternative via another airport is offered.")],
 related=[HUB_EN, ("/en/private-flight-courchevel-altiport/", "Private flight to Courchevel"), ("/en/helicopter-nice-monaco-saint-tropez/", "Helicopter Nice, Monaco, Saint-Tropez"), ("/en/private-chauffeur-saint-tropez/", "Saint-Tropez private chauffeur")],
 wa_text="Hello, I would like a quote for a Pilatus PC-12 flight"),
# ---------------- Hélicoptère H125 ----------------
dict(slug="helicoptere-h125-cote-dazur", lang="fr", alt="en/h125-helicopter-charter-french-riviera",
 title="Hélicoptère H125 sur la Côte d’Azur : vol privé | EPS",
 desc="Hélicoptère Airbus H125 sur devis : Nice, Monaco, Cannes, Saint-Tropez ou les stations de ski, avec votre chauffeur à l’héliport.",
 eyebrow="Hélicoptère · Airbus H125 · Sur devis",
 h1="Vol privé en hélicoptère H125 sur la Côte d’Azur",
 intro="L’Airbus H125 (ex-Écureuil AS350) est l’hélicoptère monomoteur le plus répandu pour les vols privés sur la Côte d’Azur et dans les Alpes. Il relie l’aéroport de Nice à Monaco, Cannes ou le golfe de Saint-Tropez en quelques minutes, sans les bouchons de la saison.",
 cta="Demander un devis hélicoptère", cta_href=wa("Bonjour, je souhaite un devis pour un vol en hélicoptère H125 : "),
 sections=[
  ("L’appareil", fig("fleet-helico.webp", "Hélicoptère Airbus H125") + specs([("Passagers", "5 à 6 selon l’aménagement"), ("Rayon d’action", "environ 600 km"), ("Vitesse de croisière", "environ 230 à 250 km/h"), ("Bagages", "soute latérale : bagages souples conseillés, à préciser dans la demande")], "fr")),
  ("Pour quels trajets ?", "<p>Nice – Monaco, Nice – Cannes, Nice ou Cannes – Saint-Tropez, mais aussi les stations des Alpes du Sud et les domaines privés équipés d’une hélisurface. Pour un groupe plus grand ou plus de bagages, un bimoteur comme le H145 ou l’AW109 peut être proposé. Voir aussi nos trajets <a href=\"/helicoptere-nice-monaco-saint-tropez/\">hélicoptère Nice, Monaco, Saint-Tropez</a>.</p>"),
  ("Comment demander un devis", HOW_FR),
  ("Votre chauffeur à l’héliport", "<p>Votre chauffeur vous dépose à l’héliport ou au terminal de l’aéroport de Nice, et un autre chauffeur peut vous attendre à l’arrivée (héliport de Monaco, Cannes, Saint-Tropez) pour vous conduire à l’hôtel, à la villa ou au port. Si la météo empêche le vol, la route reste possible avec nos chauffeurs. Les vols sont réalisés par des compagnies aériennes certifiées et facturés directement par le prestataire aérien ; nous nous occupons de vos trajets en voiture.</p>"),
 ],
 faq=[("Combien de passagers dans un H125 ?", "En général 5 à 6 passagers selon l’aménagement, avec des bagages limités."),
      ("Quel est le prix d’un vol en hélicoptère Nice – Monaco ?", "Le prix dépend de l’appareil, de la date et de l’horaire : un devis est envoyé pour chaque demande."),
      ("Que se passe-t-il en cas de mauvais temps ?", "Le vol peut être annulé ou décalé par l’opérateur. Nos chauffeurs peuvent assurer le trajet par la route."),
      ("Peut-on réserver un vol privé (sans autres passagers) ?", "Oui, l’hélicoptère est réservé pour vous seul ou votre groupe.")],
 related=[HELI_FR, ("/helicoptere-nice-monaco-saint-tropez/", "Hélicoptère Nice, Monaco, Saint-Tropez"), ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco"), ("/pilatus-pc-12-courchevel-saint-tropez/", "Pilatus PC-12")],
 wa_text="Bonjour, je souhaite un devis pour un vol en hélicoptère H125"),
dict(slug="en/h125-helicopter-charter-french-riviera", lang="en", alt="helicoptere-h125-cote-dazur",
 title="H125 helicopter charter on the French Riviera | EPS",
 desc="Airbus H125 helicopter on request: Nice, Monaco, Cannes, Saint-Tropez or ski resorts, with your chauffeur at the heliport.",
 eyebrow="Helicopter · Airbus H125 · On request",
 h1="Private H125 helicopter flights on the French Riviera",
 intro="The Airbus H125 (formerly the AS350 Écureuil) is the most common single-engine helicopter for private flights on the French Riviera and in the Alps. It links Nice airport with Monaco, Cannes or the Gulf of Saint-Tropez in minutes, without the summer traffic.",
 cta="Request a helicopter quote", cta_href=wa("Hello, I would like a quote for an H125 helicopter flight: "),
 sections=[
  ("The aircraft", fig("fleet-helico.webp", "Airbus H125 helicopter") + specs([("Passengers", "5 to 6 depending on layout"), ("Range", "about 600 km"), ("Cruise speed", "about 230 to 250 km/h"), ("Luggage", "side hold: soft bags recommended, mention them in your request")], "en")),
  ("Which routes?", "<p>Nice – Monaco, Nice – Cannes, Nice or Cannes – Saint-Tropez, as well as Southern Alps ski resorts and private estates with a helipad. For a larger group or more luggage, a twin-engine H145 or AW109 can be offered. See also <a href=\"/en/helicopter-nice-monaco-saint-tropez/\">helicopter Nice, Monaco, Saint-Tropez</a>.</p>"),
  ("How to get a quote", HOW_EN),
  ("Your chauffeur at the heliport", "<p>Your chauffeur drops you at the heliport or Nice airport terminal, and another chauffeur can meet you on arrival (Monaco, Cannes or Saint-Tropez heliport) to drive you to your hotel, villa or harbour. If weather grounds the flight, our chauffeurs can still take you by road. Flights are operated by certified airlines and billed directly by the air charter provider; we take care of your car transfers.</p>"),
 ],
 faq=[("How many passengers fit in an H125?", "Usually 5 to 6 passengers depending on layout, with limited luggage."),
      ("How much is a Nice – Monaco helicopter flight?", "It depends on the aircraft, date and time: a quote is sent for every request."),
      ("What happens in bad weather?", "The operator may cancel or delay the flight. Our chauffeurs can drive you instead."),
      ("Can we book a private flight with no other passengers?", "Yes, the helicopter is reserved for you or your group only.")],
 related=[HELI_EN, ("/en/helicopter-nice-monaco-saint-tropez/", "Helicopter Nice, Monaco, Saint-Tropez"), ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco"), ("/en/pilatus-pc-12-charter-courchevel-saint-tropez/", "Pilatus PC-12")],
 wa_text="Hello, I would like a quote for an H125 helicopter flight"),
]
