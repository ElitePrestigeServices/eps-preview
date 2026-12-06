# Pages Paris Gare de Lyon (nuit du 06/12/2026) : FR + EN.
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS.
# Sources vérifiées le 06/12/2026 : seat61.com (plan de la gare : Hall 1 voies A à N, Hall 2 voies 5 à 23,
# Hall 3 souterrain avec consigne, Salon Grand Voyageur, station de taxis sur le parvis, Train Bleu),
# everyrail.com (Cannes → Paris Gare de Lyon direct en 5 h 10 à 5 h 25, TGV INOUI et OUIGO, trains au départ de Nice Ville).

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-gare-de-lyon-paris", lang="fr", alt="en/paris-gare-de-lyon-private-chauffeur",
 title="Chauffeur privé Gare de Lyon Paris : accueil au train | EPS",
 desc="Chauffeur privé à la Gare de Lyon : accueil à votre nom à l’arrivée du TGV de Nice ou Cannes, aide aux bagages, trajet vers hôtel, aéroport ou bureau.",
 eyebrow="Chauffeur privé · Paris Gare de Lyon",
 h1="Chauffeur privé à la Gare de Lyon, Paris",
 intro=("La Gare de Lyon est la porte d’entrée de Paris pour les voyageurs qui arrivent du Sud-Est : TGV de Nice, Cannes, Marseille, "
        "Lyon, trains pour la Suisse et l’Italie. C’est aussi une des gares les plus fréquentées de France, avec deux grands halls et "
        "un parvis souvent encombré. Avec un chauffeur privé, vous descendez du train, quelqu’un vous attend avec votre nom, prend vos "
        "valises et vous conduit directement à votre hôtel, à l’aéroport ou à votre rendez-vous."),
 cta="Réserver mon chauffeur Gare de Lyon",
 sections=[
  ("Hall 1, Hall 2 : où vous retrouve le chauffeur ?", "<p>La gare compte deux halls de départ et d’arrivée : le <strong>Hall 1</strong>, "
   "la grande halle historique (voies A à N), et le <strong>Hall 2</strong> (voies 5 à 23), relié au premier par le passage des guichets. "
   "Un troisième niveau, le Hall 3, passe sous les voies et abrite notamment la consigne. Votre numéro de train permet au chauffeur de "
   "savoir sur quelle voie vous arrivez : il vous attend en tête de quai ou à un point de rendez-vous convenu à l’avance, puis vous "
   "accompagne jusqu’au véhicule.</p>"),
  ("Arriver de la Côte d’Azur en TGV", "<p>Les TGV INOUI et OUIGO partent de Nice Ville, s’arrêtent à Cannes et arrivent à Paris Gare de "
   "Lyon ; depuis Cannes, les trains directs mettent environ 5 h 10 à 5 h 25. Après un voyage de cette durée, avec des bagages de vacances "
   "ou de salon, éviter la file de taxis du parvis fait gagner un temps précieux. Et si c’est nous qui vous avons conduit à la gare de "
   "Cannes ou de Nice, vous gardez le même interlocuteur d’un bout à l’autre : voir <a href=\"/chauffeur-prive-cannes/\">chauffeur privé à "
   "Cannes</a>.</p>"),
  ("Où aller depuis la Gare de Lyon ?", "<p>Hôtel dans le centre de Paris, domicile, bureaux de La Défense ou correspondance aérienne : le "
   "chauffeur vous conduit vers l’aéroport d’Orly (voir <a href=\"/transfert-aeroport-orly-paris/\">transfert Orly – Paris</a>), vers "
   "Roissy-Charles-de-Gaulle (voir <a href=\"/transfert-aeroport-cdg-paris/\">transfert CDG – Paris</a>) ou vers Disneyland Paris en "
   "famille. La durée dépend beaucoup de l’heure : le quartier de la gare, les quais de Seine et le périphérique sont chargés aux heures "
   "de pointe, nous en tenons compte pour fixer l’heure de prise en charge d’un départ.</p>"),
  ("Prendre son train sans stress", "<p>Pour un départ, le chauffeur vous dépose devant la gare et vous aide avec les bagages jusqu’au hall. "
   "Les numéros de voie s’affichent en général une vingtaine de minutes avant le départ : prévoyez d’arriver assez tôt, surtout avec des "
   "enfants ou beaucoup de valises. Si vous voyagez en première classe avec un billet éligible, le Salon Grand Voyageur se trouve dans le "
   "passage entre les Halls 1 et 2.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Le chauffeur attend-il si le TGV arrive en retard ?", "Oui : il suit l’arrivée réelle de votre train grâce au numéro que vous indiquez à la réservation, sans que vous ayez à le prévenir."),
  ("Dans quel hall arrivent les trains de Nice et de Cannes ?", "Cela dépend du train et du jour. Le chauffeur vérifie la voie avant votre arrivée et vous indique le point de rendez-vous exact."),
  ("Peut-on réserver un chauffeur à la Gare de Lyon pour aller à Orly ou à Roissy ?", "Oui, c’est un trajet courant ; donnez l’heure de votre vol pour que nous calculions l’heure de départ de la gare."),
  ("Est-ce le même service si je pars de Cannes et arrive à Paris ?", "Oui : nous pouvons organiser votre trajet vers la gare de Cannes ou de Nice puis votre accueil à Paris, avec une seule réservation de suivi."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/transfert-aeroport-orly-paris/", "Orly – Paris"),
          ("/transfert-aeroport-cdg-paris/", "CDG – Paris"), ("/chauffeur-prive-cannes/", "Chauffeur privé Cannes")],
 wa="Gare de Lyon Paris",
),
dict(
 slug="en/paris-gare-de-lyon-private-chauffeur", lang="en", alt="chauffeur-gare-de-lyon-paris",
 title="Paris Gare de Lyon private chauffeur: meet at your train | EPS",
 desc="Private chauffeur at Paris Gare de Lyon: name-sign welcome when your TGV from Nice or Cannes arrives, luggage help, ride to your hotel or airport.",
 eyebrow="Private chauffeur · Paris Gare de Lyon",
 h1="Private chauffeur at Paris Gare de Lyon",
 intro=("Gare de Lyon is where travellers from the south-east reach Paris: high-speed trains from Nice, Cannes, Marseille and Lyon, and "
        "services to Switzerland and Italy. It is one of the busiest stations in France, with two large halls and a crowded forecourt. "
        "With a private chauffeur, you step off the train, someone is waiting with your name, takes your suitcases and drives you straight "
        "to your hotel, the airport or your meeting."),
 cta="Book my Gare de Lyon chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("Hall 1 or Hall 2: where does the chauffeur meet you?", "<p>The station has two main halls: <strong>Hall 1</strong>, the historic "
   "train shed (platforms A to N), and <strong>Hall 2</strong> (platforms 5 to 23), linked to it by the ticket-office passage. A lower "
   "level, Hall 3, runs under the tracks and houses the left-luggage lockers. With your train number, the chauffeur knows which platform "
   "you arrive on and waits at the head of the platform or at a meeting point agreed in advance, then walks you to the car.</p>"),
  ("Coming from the French Riviera by TGV", "<p>TGV INOUI and OUIGO trains start at Nice Ville, call at Cannes and terminate at Paris Gare "
   "de Lyon; from Cannes, direct trains take about 5 h 10 to 5 h 25. After a journey that long, with holiday or trade-show luggage, "
   "skipping the taxi queue on the forecourt saves real time. If we drove you to Cannes or Nice station, you keep the same point of contact "
   "end to end: see our <a href=\"/en/private-chauffeur-cannes/\">Cannes chauffeur service</a>.</p>"),
  ("Where to from Gare de Lyon?", "<p>A hotel in central Paris, a private address, offices at La Défense or a connecting flight: the "
   "chauffeur takes you to Orly (see <a href=\"/en/paris-orly-airport-private-transfer/\">Orly to Paris transfer</a>), to "
   "Charles de Gaulle (see <a href=\"/en/paris-cdg-airport-private-transfer/\">CDG to Paris transfer</a>) or to Disneyland Paris with the "
   "family. Journey times depend heavily on the hour: the station district, the Seine embankments and the ring road are busy at rush hour, "
   "and we allow for that when setting a departure pick-up time.</p>"),
  ("Catching your train calmly", "<p>For a departure, the chauffeur drops you in front of the station and helps with your bags into the "
   "hall. Platform numbers usually appear about twenty minutes before departure, so arrive in good time, especially with children or lots "
   "of luggage. First-class travellers with an eligible ticket will find the Salon Grand Voyageur lounge in the passage between Halls 1 "
   "and 2.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("Will the chauffeur wait if my TGV is late?", "Yes: they follow your train's actual arrival using the number you give when booking, with no need to call them."),
  ("Which hall do trains from Nice and Cannes arrive in?", "It depends on the train and the day. The chauffeur checks the platform before you arrive and confirms the exact meeting point."),
  ("Can I book a chauffeur from Gare de Lyon to Orly or Charles de Gaulle?", "Yes, it is a common ride; give us your flight time and we work out when to leave the station."),
  ("Can you also handle my trip to the station on the Riviera?", "Yes: we can drive you to Cannes or Nice station and arrange your welcome in Paris, with a single point of contact."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-orly-airport-private-transfer/", "Orly to Paris"),
          ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa="Paris Gare de Lyon",
),
]
