# Pages trajets jet / hélicoptère (nuit du 08/12/2026), FR + EN.
# Faits repris de la brochure du partenaire aérien : Paris – Nice ≈ 1 h 20 en jet léger (Citation CJ3 / CJ4),
# Nice – Ibiza ≈ 1 h 25 en jet super léger (Phenom 300), hélicoptères H125 / H145 / AW109 (1 à 7 passagers),
# turbopropulseurs PC-12 / King Air pour les pistes courtes et altiports (Courchevel, La Môle).
# Genève – Nice : pas de temps de vol dans la brochure (seulement Paris – Genève) → pas de page.
# Hélicoptère : aucun temps de vol sourcé → aucun chiffre de durée.
# RÈGLES : aucun prix, aucun nom du courtier, textes rédigés par nous, devis WhatsApp.
import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05.py"))
from urllib.parse import quote
WA = "https://wa.me/33745495321?text="

def wa(t):
    return WA + quote(t)

HUB_FR = ("/jet-prive-helicoptere-cote-dazur/", "Jet privé et hélicoptère sur devis")
HUB_EN = ("/en/private-jet-helicopter-charter-french-riviera/", "Private jet & helicopter on request")

PAGES = [
dict(
 slug="jet-prive-paris-nice", lang="fr", alt="en/private-jet-paris-nice",
 title="Jet privé Paris – Nice sur devis, chauffeur à l’arrivée | EPS",
 desc="Jet privé Paris-Le Bourget – Nice en 1 h 20 environ, sur devis, avec votre chauffeur au Bourget et à l’arrivée à Nice.",
 eyebrow="Jet privé · Paris – Nice · Sur devis",
 h1="Jet privé Paris – Nice : 1 h 20 de vol, un chauffeur à chaque bout",
 intro=("Entre Paris et la Côte d’Azur, le jet privé part du Bourget à l’heure que vous choisissez et se pose à Nice environ 1 h 20 plus "
        "tard, en jet léger de type Citation CJ3 ou CJ4. Elite Prestige Services organise votre vol et "
        "s’occupe de la route : un chauffeur vous dépose au Bourget, un autre vous attend à Nice pour Cannes, Monaco ou Saint-Tropez."),
 cta="Demander un devis Paris – Nice", cta_href=wa("Bonjour, je souhaite un devis pour un jet privé Paris – Nice"),
 sections=[
  ("Le vol", "<p>Temps de vol indicatif : <strong>environ 1 h 20</strong> entre Paris-Le Bourget et Nice Côte d’Azur, en jet léger "
   "(Citation CJ3 / CJ4), selon la météo et le trafic aérien. Pour un groupe plus grand ou plus de bagages, un jet super léger ou "
   "midsize peut être proposé. Le vol est réalisé par une compagnie titulaire d’un certificat de transporteur aérien ; le devis précise "
   "l’appareil, l’horaire et les conditions.</p>"),
  ("Au départ de Paris", "<p>Le Bourget est l’aéroport d’affaires de Paris, au nord de la ville. Votre chauffeur vient vous chercher "
   "à votre adresse, à votre hôtel ou à la gare et vous dépose au terminal d’aviation d’affaires. Comptez en général entre 30 minutes et "
   "plus d’une heure depuis le centre de Paris selon l’heure : prévoyez large en semaine aux heures de pointe. Voir aussi "
   "<a href=\"/chauffeur-prive-paris/\">notre chauffeur privé à Paris</a>.</p>"),
  ("À l’arrivée à Nice", "<p>À Nice, l’aviation d’affaires a son propre terminal : votre chauffeur vous y attend avec votre nom, "
   "charge les bagages et vous conduit à Cannes, à Monaco, à Antibes ou à Saint-Tropez. Pour un départ en hélicoptère vers Monaco ou "
   "Saint-Tropez, la correspondance se fait sur place (voir <a href=\"/helicoptere-nice-monaco-saint-tropez/\">hélicoptère depuis Nice</a>).</p>"),
  ("Pourquoi le jet plutôt que la ligne", "<p>Pas de file d’attente ni de correspondance : on arrive au terminal privé peu avant "
   "le départ, l’embarquement prend une quinzaine de minutes et l’horaire est le vôtre. C’est utile pour un aller-retour dans la journée, "
   "un rendez-vous à Monaco ou un événement comme le Festival de Cannes, quand les vols commerciaux sont pleins.</p>"),
  ("Comment demander un devis", "<p>Écrivez-nous sur WhatsApp : date, heure souhaitée, nombre de passagers et de bagages, adresse de "
   "départ à Paris et destination finale sur la Côte d’Azur. Vous recevez une proposition d’appareils avec le devis du vol, et nous "
   "ajoutons les trajets en voiture aux deux bouts.</p>"),
 ],
 faq=[
  ("Combien de temps dure un vol Paris – Nice en jet privé ?", "Environ 1 h 20 en jet léger, selon la météo et le trafic aérien."),
  ("Combien coûte un jet privé Paris – Nice ?", "Le prix dépend de l’appareil, de la date et de sa disponibilité : nous envoyons un devis précis pour chaque demande."),
  ("Peut-on faire l’aller-retour dans la journée ?", "Oui, c’est un usage courant : l’avion peut attendre sur place ou repartir selon le devis."),
  ("Le chauffeur peut-il nous attendre au pied de l’avion à Nice ?", "Selon les règles de l’aéroport, souvent oui au terminal d’aviation d’affaires ; sinon à la sortie du terminal."),
 ],
 related=[("/jet-prive-cote-dazur/", "Jet privé sur devis"), ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice"), ("/chauffeur-prive-paris/", "Chauffeur privé Paris"),
          ("/transfert-aeroport-nice-cannes/", "Aéroport de Nice → Cannes"), ("/transfert-nice-monaco/", "Nice → Monaco")],
 wa_text="Bonjour, je souhaite un devis pour un jet privé Paris – Nice",
),
dict(
 slug="en/private-jet-paris-nice", lang="en", alt="jet-prive-paris-nice",
 title="Private jet Paris – Nice on request, chauffeur on arrival | EPS",
 desc="Private jet Paris-Le Bourget to Nice in about 1 h 20, on request, with your chauffeur at Le Bourget and on arrival in Nice.",
 eyebrow="Private jet · Paris – Nice · On request",
 h1="Private jet Paris – Nice: about 1 h 20 in the air, a chauffeur at both ends",
 intro=("Between Paris and the French Riviera, a private jet leaves Le Bourget when you choose and lands in Nice about 1 h 20 later, in a "
        "light jet such as a Citation CJ3 or CJ4. Elite Prestige Services arranges your flight and takes "
        "care of the road: a chauffeur drops you at Le Bourget, another meets you in Nice for Cannes, Monaco or Saint-Tropez."),
 cta="Request a Paris – Nice quote", cta_href=wa("Hello, I would like a quote for a private jet Paris – Nice"),
 sections=[
  ("The flight", "<p>Typical flight time: <strong>about 1 h 20</strong> between Paris-Le Bourget and Nice Côte d’Azur in a light jet "
   "(Citation CJ3 / CJ4), depending on weather and air traffic. For a bigger group or more luggage, a super light or midsize jet can be "
   "offered. The flight is operated by an airline holding an Air Operator Certificate; the quote states the aircraft, the schedule and the terms.</p>"),
  ("Leaving Paris", "<p>Le Bourget is Paris’s business airport, north of the city. Your chauffeur collects you from your address, hotel or "
   "station and drops you at the business aviation terminal. Allow anywhere from 30 minutes to over an hour from central Paris depending on "
   "the time of day. See also <a href=\"/en/private-chauffeur-paris/\">our private chauffeur in Paris</a>.</p>"),
  ("Arriving in Nice", "<p>Nice has a dedicated business aviation terminal: your chauffeur waits there with your name, loads the luggage "
   "and drives you to Cannes, Monaco, Antibes or Saint-Tropez. For a helicopter connection to Monaco or Saint-Tropez, see "
   "<a href=\"/en/helicopter-nice-monaco-saint-tropez/\">helicopter from Nice</a>.</p>"),
  ("Why a jet rather than a scheduled flight", "<p>No queues and no connections: you reach the private terminal shortly before "
   "departure, boarding takes about fifteen minutes and the timetable is yours. Useful for a same-day return, a meeting in Monaco or an event "
   "such as the Cannes Film Festival, when scheduled flights are full.</p>"),
  ("How to request a quote", "<p>Message us on WhatsApp: date, preferred time, number of passengers and bags, pick-up address in Paris and "
   "final destination on the Riviera. You receive a choice of aircraft with the flight quote, and we add the car transfers at both ends.</p>"),
 ],
 faq=[
  ("How long is a private jet flight from Paris to Nice?", "About 1 h 20 in a light jet, depending on weather and air traffic."),
  ("How much is a private jet Paris – Nice?", "It depends on the aircraft, the date and availability: we send a precise quote for every request."),
  ("Can we fly there and back in one day?", "Yes, it is common: the aircraft can wait on site or reposition, as set out in the quote."),
  ("Can the chauffeur meet us at the aircraft in Nice?", "Depending on airport rules, often yes at the business aviation terminal; otherwise at the terminal exit."),
 ],
 related=[("/en/private-jet-charter-french-riviera/", "Private jet charter"), ("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes"),
          ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco")],
 wa_text="Hello, I would like a quote for a private jet Paris – Nice",
),
dict(
 slug="jet-prive-nice-ibiza", lang="fr", alt="en/private-jet-nice-ibiza",
 title="Jet privé Nice – Ibiza sur devis, chauffeur jusqu’à l’avion | EPS",
 desc="Jet privé Nice – Ibiza en 1 h 25 environ, sur devis, avec votre chauffeur depuis Cannes, Monaco ou Saint-Tropez jusqu’à l’avion.",
 eyebrow="Jet privé · Nice – Ibiza · Sur devis",
 h1="Jet privé Nice – Ibiza : environ 1 h 25, votre chauffeur jusqu’à l’avion",
 intro=("Côte d’Azur et Baléares sont à moins d’une heure et demie l’une de l’autre en jet privé : environ 1 h 25 entre Nice et Ibiza en "
        "jet super léger de type Phenom 300. Elite Prestige Services organise votre vol et vous conduit à "
        "l’aéroport depuis votre hôtel, votre villa ou votre yacht, et vous récupère au retour."),
 cta="Demander un devis Nice – Ibiza", cta_href=wa("Bonjour, je souhaite un devis pour un jet privé Nice – Ibiza"),
 sections=[
  ("Le vol", "<p>Temps de vol indicatif : <strong>environ 1 h 25</strong> en jet super léger (Phenom 300), selon la météo et le trafic "
   "aérien. Ce type d’appareil emmène un petit groupe avec bagages ; pour plus de passagers, un appareil plus grand peut être proposé. "
   "Le vol est réalisé par une compagnie titulaire d’un certificat de transporteur aérien.</p>"),
  ("Jusqu’à l’aéroport de Nice", "<p>Votre chauffeur vient vous chercher à Cannes, Antibes, Monaco, Saint-Tropez ou au port où votre "
   "yacht est amarré, et vous dépose au terminal d’aviation d’affaires de Nice. Comptez environ 30 minutes depuis Cannes hors trafic, "
   "davantage depuis Saint-Tropez : nous calculons l’heure de départ avec vous.</p>"),
  ("Un week-end ou une saison", "<p>Le jet est pratique pour un week-end, une soirée ou un aller-retour entre deux séjours, et pour "
   "relier rapidement la Côte d’Azur et les Baléares en été, quand les vols commerciaux sont complets. Au retour à Nice, votre chauffeur "
   "vous attend au terminal privé, quelle que soit l’heure d’atterrissage.</p>"),
  ("Comment demander un devis", "<p>Écrivez-nous sur WhatsApp : dates, heures souhaitées, nombre de passagers et de bagages, adresse "
   "de départ sur la Côte d’Azur. Vous recevez une proposition d’appareils avec le devis, et nous organisons les trajets en voiture.</p>"),
 ],
 faq=[
  ("Combien de temps de vol entre Nice et Ibiza ?", "Environ 1 h 25 en jet super léger, selon la météo et le trafic aérien."),
  ("Combien coûte un jet privé Nice – Ibiza ?", "Cela dépend de l’appareil, de la date et de sa disponibilité : nous envoyons un devis pour chaque demande."),
  ("Pouvez-vous nous chercher sur un yacht ?", "Oui, au port où le yacht est amarré, avec les bagages, pour vous conduire à l’aéroport de Nice."),
 ],
 related=[("/jet-prive-cote-dazur/", "Jet privé sur devis"), ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice"), ("/yachting-transferts-ports-cote-dazur/", "Transferts ports et yachts"),
          ("/chauffeur-prive-saint-tropez/", "Chauffeur privé Saint-Tropez")],
 wa_text="Bonjour, je souhaite un devis pour un jet privé Nice – Ibiza",
),
dict(
 slug="en/private-jet-nice-ibiza", lang="en", alt="jet-prive-nice-ibiza",
 title="Private jet Nice – Ibiza on request, chauffeur included | EPS",
 desc="Private jet Nice – Ibiza in about 1 h 25, on request, with your chauffeur from Cannes, Monaco or Saint-Tropez to the aircraft.",
 eyebrow="Private jet · Nice – Ibiza · On request",
 h1="Private jet Nice – Ibiza: about 1 h 25, your chauffeur to the aircraft",
 intro=("The French Riviera and the Balearics are less than an hour and a half apart by private jet: about 1 h 25 between Nice and Ibiza in a "
        "super light jet such as a Phenom 300. Elite Prestige Services arranges your flight, drives you to "
        "the airport from your hotel, villa or yacht, and collects you on your return."),
 cta="Request a Nice – Ibiza quote", cta_href=wa("Hello, I would like a quote for a private jet Nice – Ibiza"),
 sections=[
  ("The flight", "<p>Typical flight time: <strong>about 1 h 25</strong> in a super light jet (Phenom 300), depending on weather and air "
   "traffic. This aircraft takes a small group with luggage; for more passengers a larger aircraft can be offered. The flight is operated "
   "by an airline holding an Air Operator Certificate.</p>"),
  ("To Nice airport", "<p>Your chauffeur collects you in Cannes, Antibes, Monaco, Saint-Tropez or at the harbour where your yacht is moored, "
   "and drops you at Nice’s business aviation terminal. Allow about 30 minutes from Cannes outside traffic, more from Saint-Tropez: we work "
   "out the departure time with you.</p>"),
  ("A weekend or a season", "<p>A jet is handy for a weekend, a night out or a hop between two stays, and for linking the Riviera and "
   "the Balearics in summer when scheduled flights are full. Back in Nice, your chauffeur waits at the private terminal whatever the landing time.</p>"),
  ("How to request a quote", "<p>Message us on WhatsApp: dates, preferred times, number of passengers and bags, pick-up address on the "
   "Riviera. You receive a choice of aircraft with the quote, and we arrange the car transfers.</p>"),
 ],
 faq=[
  ("How long is the flight from Nice to Ibiza?", "About 1 h 25 in a super light jet, depending on weather and air traffic."),
  ("How much is a private jet Nice – Ibiza?", "It depends on the aircraft, the date and availability: we send a quote for every request."),
  ("Can you pick us up from a yacht?", "Yes, at the harbour where the yacht is moored, with luggage, to drive you to Nice airport."),
 ],
 related=[("/en/private-jet-charter-french-riviera/", "Private jet charter"), ("/en/private-chauffeur-saint-tropez/", "Saint-Tropez private chauffeur"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa_text="Hello, I would like a quote for a private jet Nice – Ibiza",
),
dict(
 slug="helicoptere-nice-monaco-saint-tropez", lang="fr", alt="en/helicopter-nice-monaco-saint-tropez",
 title="Hélicoptère Nice – Monaco et Saint-Tropez sur devis | EPS",
 desc="Hélicoptère depuis l’aéroport de Nice vers Monaco ou Saint-Tropez, sur devis, avec votre chauffeur à l’héliport et à l’arrivée.",
 eyebrow="Hélicoptère · Nice – Monaco · Nice – Saint-Tropez",
 h1="Hélicoptère Nice – Monaco et Nice – Saint-Tropez, avec votre chauffeur",
 intro=("En saison, la route entre l’aéroport de Nice, Monaco et le golfe de Saint-Tropez peut être très chargée. L’hélicoptère passe "
        "au-dessus : quelques minutes de vol pour Monaco, un peu plus pour Saint-Tropez. Elite Prestige Services organise le vol avec un "
        "partenaire et prévoit les voitures : un chauffeur jusqu’à l’héliport, un autre à l’arrivée jusqu’à votre hôtel, votre villa ou votre bateau."),
 cta="Demander un devis hélicoptère", cta_href=wa("Bonjour, je souhaite un devis pour un hélicoptère depuis Nice (Monaco ou Saint-Tropez)"),
 sections=[
  ("Les appareils", "<p>Les vols sont faits en hélicoptères de type <strong>Airbus H125 ou H145</strong> ou <strong>Leonardo AW109</strong>, "
   "de 1 à 7 passagers selon l’appareil, par des opérateurs titulaires d’un certificat de transporteur aérien. Les bagages sont limités "
   "en hélicoptère : signalez-nous les grosses valises, elles peuvent suivre par la route avec votre chauffeur.</p>"),
  ("Nice – Monaco", "<p>Le trajet le plus demandé de la Riviera. Depuis l’aéroport de Nice, l’hélicoptère vous pose à l’héliport de "
   "Monaco ; votre chauffeur vous y attend pour l’hôtel, le port ou votre rendez-vous. Si la météo empêche le vol, la route reste "
   "possible : environ 30 minutes hors trafic, plus pendant le Grand Prix ou le Monaco Yacht Show (voir "
   "<a href=\"/transfert-nice-monaco/\">Nice → Monaco en voiture</a>).</p>"),
  ("Nice – Saint-Tropez", "<p>Par la route, l’aéroport de Nice – Saint-Tropez prend en général 1 h 30 à 2 h, beaucoup plus les samedis "
   "d’été. En hélicoptère, vous évitez les bouchons de l’entrée du golfe ; votre chauffeur vous attend au point d’atterrissage pour la "
   "villa, l’hôtel ou la plage. Voir aussi <a href=\"/chauffeur-prive-saint-tropez/\">notre chauffeur privé à Saint-Tropez</a>.</p>"),
  ("En correspondance d’un jet", "<p>Vous arrivez à Nice en jet privé ? Le passage vers l’hélicoptère se fait sur place, et nous "
   "coordonnons les horaires pour que la voiture soit là à chaque étape.</p>"),
  ("Comment demander un devis", "<p>Écrivez-nous sur WhatsApp : date, heure, nombre de passagers, bagages et destination exacte. Vous "
   "recevez le devis du vol, et nous ajoutons les trajets en voiture.</p>"),
 ],
 faq=[
  ("Combien coûte un hélicoptère Nice – Monaco ?", "Le prix dépend de l’appareil, du nombre de passagers et de la date : nous envoyons un devis pour chaque demande."),
  ("Combien de passagers dans un hélicoptère ?", "De 1 à 7 selon l’appareil (H125, H145, AW109)."),
  ("Et s’il ne peut pas voler à cause de la météo ?", "Votre chauffeur peut faire le trajet par la route."),
  ("Peut-on emporter de grosses valises ?", "La place est limitée : les grosses valises peuvent suivre en voiture avec votre chauffeur."),
 ],
 related=[("/helicoptere-prive-cote-dazur/", "Hélicoptère sur la Côte d’Azur"), ("/transfert-nice-monaco/", "Nice → Monaco en voiture"), ("/chauffeur-prive-monaco/", "Chauffeur privé Monaco"),
          ("/transfert-aeroport-nice-saint-tropez/", "Aéroport de Nice → Saint-Tropez")],
 wa_text="Bonjour, je souhaite un devis pour un hélicoptère depuis Nice (Monaco ou Saint-Tropez)",
),
dict(
 slug="en/helicopter-nice-monaco-saint-tropez", lang="en", alt="helicoptere-nice-monaco-saint-tropez",
 title="Helicopter Nice – Monaco and Saint-Tropez on request | EPS",
 desc="Helicopter from Nice airport to Monaco or Saint-Tropez, on request, with your chauffeur at the heliport and on arrival.",
 eyebrow="Helicopter · Nice – Monaco · Nice – Saint-Tropez",
 h1="Helicopter Nice – Monaco and Nice – Saint-Tropez, with your chauffeur",
 intro=("In season the road between Nice airport, Monaco and the Gulf of Saint-Tropez can be very busy. A helicopter flies over it: a few "
        "minutes to Monaco, a little longer to Saint-Tropez. Elite Prestige Services arranges the flight with a partner and the cars: a "
        "chauffeur to the heliport, another on arrival to your hotel, villa or boat."),
 cta="Request a helicopter quote", cta_href=wa("Hello, I would like a quote for a helicopter from Nice (Monaco or Saint-Tropez)"),
 sections=[
  ("The aircraft", "<p>Flights use <strong>Airbus H125 or H145</strong> or <strong>Leonardo AW109</strong> helicopters, 1 to 7 passengers "
   "depending on the aircraft, operated by companies holding an Air Operator Certificate. Luggage space is limited: tell us about large "
   "suitcases, they can follow by road with your chauffeur.</p>"),
  ("Nice – Monaco", "<p>The most requested hop on the Riviera. From Nice airport the helicopter lands at the Monaco heliport, where your "
   "chauffeur waits for the hotel, harbour or meeting. If weather grounds the flight, the road is still there: about 30 minutes outside "
   "traffic, longer during the Grand Prix or the Monaco Yacht Show (see <a href=\"/en/nice-airport-monaco-private-transfer/\">Nice airport to Monaco by car</a>).</p>"),
  ("Nice – Saint-Tropez", "<p>By road, Nice airport to Saint-Tropez usually takes 1 h 30 to 2 h, much longer on summer Saturdays. By "
   "helicopter you skip the jams at the entrance to the gulf; your chauffeur waits at the landing point for the villa, hotel or beach. See also "
   "<a href=\"/en/private-chauffeur-saint-tropez/\">our Saint-Tropez private chauffeur</a>.</p>"),
  ("Connecting from a jet", "<p>Arriving in Nice by private jet? The transfer to the helicopter happens on site, and we coordinate the "
   "times so the car is there at every step.</p>"),
  ("How to request a quote", "<p>Message us on WhatsApp: date, time, number of passengers, luggage and exact destination. You receive "
   "the flight quote, and we add the car transfers.</p>"),
 ],
 faq=[
  ("How much is a helicopter from Nice to Monaco?", "It depends on the aircraft, the number of passengers and the date: we send a quote for every request."),
  ("How many passengers fit in a helicopter?", "1 to 7 depending on the aircraft (H125, H145, AW109)."),
  ("What if weather grounds the flight?", "Your chauffeur can drive you by road."),
  ("Can we bring large suitcases?", "Space is limited: large suitcases can follow by car with your chauffeur."),
 ],
 related=[("/en/private-helicopter-french-riviera/", "Private helicopter French Riviera"), ("/en/nice-airport-monaco-private-transfer/", "Nice airport to Monaco"), ("/en/private-chauffeur-saint-tropez/", "Saint-Tropez private chauffeur")],
 wa_text="Hello, I would like a quote for a helicopter from Nice (Monaco or Saint-Tropez)",
),
dict(
 slug="vol-prive-altiport-courchevel", lang="fr", alt="en/private-flight-courchevel-altiport",
 title="Vol privé vers l’altiport de Courchevel, sur devis | EPS",
 desc="Vol privé vers l’altiport de Courchevel en turbopropulseur ou en hélicoptère, sur devis, avec votre chauffeur jusqu’à l’avion à Nice ou Cannes.",
 eyebrow="Vol privé · Altiport de Courchevel · Sur devis",
 h1="Vol privé vers l’altiport de Courchevel, avec votre chauffeur jusqu’à l’avion",
 intro=("L’altiport de Courchevel est une piste courte et en pente, au cœur de la station : seuls certains appareils et des pilotes "
        "qualifiés peuvent s’y poser. Pour y aller depuis la Côte d’Azur ou Paris, nous vous proposons un "
        "turbopropulseur ou un hélicoptère adapté, et Elite Prestige Services vous conduit jusqu’à l’appareil."),
 cta="Demander un devis Courchevel", cta_href=wa("Bonjour, je souhaite un devis pour un vol privé vers l’altiport de Courchevel"),
 sections=[
  ("Quels appareils pour l’altiport", "<p>Les <strong>turbopropulseurs</strong> comme le <strong>Pilatus PC-12</strong> ou le "
   "<strong>King Air</strong> (4 à 8 passagers) font partie des appareils capables de se poser sur les pistes courtes et les altiports. "
   "L’<strong>hélicoptère</strong> (H125, H145, AW109, 1 à 7 passagers) est une autre solution pour rejoindre directement la station. "
   "Indiquez-nous votre chalet ou votre hôtel : nous vérifions la faisabilité et la météo, qui compte beaucoup en montagne.</p>"),
  ("Au départ de la Côte d’Azur", "<p>Votre chauffeur vous conduit avec skis et bagages au terminal d’aviation d’affaires de "
   "<a href=\"/aviation-privee-aeroport-nice/\">Nice</a> ou à <a href=\"/aviation-privee-cannes-mandelieu/\">Cannes-Mandelieu</a>, "
   "depuis votre hôtel, votre villa ou votre bureau.</p>"),
  ("À l’arrivée à Courchevel", "<p>L’altiport est situé dans la station. Nos chauffeurs ne montent pas en station en hiver : le "
   "transfert entre l’altiport et votre chalet est organisé sur place, en général par le chalet, l’hôtel ou l’opérateur ; nous vous "
   "aidons à le prévoir au moment du devis.</p>"),
  ("Si la météo ne permet pas de voler", "<p>En montagne, un vol peut être décalé ou détourné vers un aéroport de vallée. Le devis "
   "précise les conditions ; dans ce cas, la fin du trajet se fait par la route, organisée avec l’opérateur.</p>"),
  ("Comment demander un devis", "<p>Écrivez-nous sur WhatsApp : dates, nombre de passagers, skis et bagages, adresse de départ et "
   "chalet ou hôtel à Courchevel. Vous recevez la proposition d’appareils et le devis.</p>"),
 ],
 faq=[
  ("Tous les avions peuvent-ils se poser à l’altiport de Courchevel ?", "Non : la piste est courte et en pente, seuls certains appareils et des pilotes qualifiés y sont autorisés."),
  ("Combien coûte un vol privé vers Courchevel ?", "Cela dépend de l’appareil, du départ et de la date : nous envoyons un devis pour chaque demande."),
  ("Pouvez-vous nous conduire jusqu’au chalet ?", "Nous vous conduisons jusqu’à l’avion au départ ; à Courchevel, le transfert jusqu’au chalet est organisé sur place."),
 ],
 related=[HUB_FR, ("/aviation-privee-aeroport-nice/", "Aviation d’affaires à Nice"), ("/aviation-privee-cannes-mandelieu/", "Aéroport de Cannes-Mandelieu")],
 wa_text="Bonjour, je souhaite un devis pour un vol privé vers l’altiport de Courchevel",
),
dict(
 slug="en/private-flight-courchevel-altiport", lang="en", alt="vol-prive-altiport-courchevel",
 title="Private flight to Courchevel altiport from Nice or Paris | EPS",
 desc="Private flight to the Courchevel altiport by turboprop or helicopter, on request, with your chauffeur to the aircraft in Nice or Cannes.",
 eyebrow="Private flight · Courchevel altiport · On request",
 h1="Private flight to the Courchevel altiport, with your chauffeur to the aircraft",
 intro=("The Courchevel altiport is a short, sloping runway in the heart of the resort: only some aircraft and qualified pilots can land "
        "there. To get there from the Riviera or Paris, we offer a suitable turboprop or helicopter, and Elite "
        "Prestige Services drives you to the aircraft."),
 cta="Request a Courchevel quote", cta_href=wa("Hello, I would like a quote for a private flight to the Courchevel altiport"),
 sections=[
  ("Which aircraft for the altiport", "<p><strong>Turboprops</strong> such as the <strong>Pilatus PC-12</strong> or the <strong>King "
   "Air</strong> (4 to 8 passengers) are among the aircraft able to land on short runways and altiports. A <strong>helicopter</strong> "
   "(H125, H145, AW109, 1 to 7 passengers) is another way to reach the resort directly. Tell us your chalet or hotel: we check "
   "feasibility and weather, which matters a lot in the mountains.</p>"),
  ("Leaving the Riviera", "<p>Your chauffeur drives you with skis and luggage to the business aviation terminal in Nice or Cannes-Mandelieu, "
   "from your hotel, villa or office.</p>"),
  ("Arriving in Courchevel", "<p>The altiport is inside the resort. Our chauffeurs do not drive up to ski resorts in winter: the transfer "
   "from the altiport to your chalet is arranged locally, usually by the chalet, hotel or operator; we help you plan it with the quote.</p>"),
  ("If weather prevents the flight", "<p>In the mountains a flight can be delayed or diverted to a valley airport. The quote sets out the "
   "terms; in that case the last leg is by road, arranged with the operator.</p>"),
  ("How to request a quote", "<p>Message us on WhatsApp: dates, number of passengers, skis and luggage, departure address and chalet or "
   "hotel in Courchevel. You receive a choice of aircraft and the quote.</p>"),
 ],
 faq=[
  ("Can any aircraft land at the Courchevel altiport?", "No: the runway is short and sloping, and only some aircraft and qualified pilots are allowed."),
  ("How much is a private flight to Courchevel?", "It depends on the aircraft, the departure point and the date: we send a quote for every request."),
  ("Can you drive us to the chalet?", "We drive you to the aircraft on departure; in Courchevel, the transfer to the chalet is arranged locally."),
 ],
 related=[HUB_EN, ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes"), ("/en/nice-airport-vip-meet-and-greet/", "Nice airport VIP meet & greet")],
 wa_text="Hello, I would like a quote for a private flight to the Courchevel altiport",
),
]
