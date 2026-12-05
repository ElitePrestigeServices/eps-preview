# Pages Paris (05/12/2026) : chauffeur privé Paris, transferts CDG et Orly (FR + EN).
# Les courses à Paris sont assurées par des chauffeurs partenaires sélectionnés par EPS : on le dit clairement.

VEH_FR = ("<p><strong>Business Class</strong> : Mercedes Classe E / EQE ou équivalent, 3 passagers et 3 bagages. "
          "<strong>Business Van</strong> : Mercedes Classe V ou équivalent, jusqu’à 7 passagers et 7 bagages, idéal pour une famille. "
          "<strong>First Class</strong> : Mercedes Classe S / EQS ou équivalent, 3 passagers. Sièges bébé et réhausseurs sur demande.</p>")
VEH_EN = ("<p><strong>Business Class</strong>: Mercedes E-Class / EQE or similar, 3 passengers and 3 bags. "
          "<strong>Business Van</strong>: Mercedes V-Class or similar, up to 7 passengers and 7 bags, ideal for a family. "
          "<strong>First Class</strong>: Mercedes S-Class / EQS or similar, 3 passengers. Baby seats and boosters on request.</p>")
WHO_FR = ("<p>À Paris, vos trajets sont assurés par des chauffeurs partenaires sélectionnés par Elite Prestige Services : "
          "chauffeurs VTC professionnels, documents vérifiés, véhicules haut de gamme récents. Vous gardez un seul interlocuteur, "
          "nous, de la réservation à la facture.</p>")
WHO_EN = ("<p>In Paris, your rides are carried out by partner chauffeurs selected by Elite Prestige Services: licensed professional "
          "chauffeurs, documents checked, recent premium vehicles. You keep a single point of contact, us, from booking to invoice.</p>")
BOOK_FR = ("<p>Formulaire du site ou WhatsApp : date, heure, adresses, nombre de passagers et de bagages, numéro de vol ou de train. "
           "Pour les trajets courants (aéroports, gares, Disneyland Paris, Versailles), le prix fixe par véhicule s’affiche avant "
           "l’envoi de la demande ; vous recevez ensuite la confirmation et un lien de paiement sécurisé.</p>")
BOOK_EN = ("<p>Use the booking form or WhatsApp: date, time, addresses, number of passengers and bags, flight or train number. "
           "For common routes (airports, stations, Disneyland Paris, Versailles), the fixed price per vehicle is shown before you "
           "send your request; you then receive the confirmation and a secure payment link.</p>")

PAGES = [
dict(
 slug="chauffeur-prive-paris", lang="fr", alt="en/private-chauffeur-paris",
 title="Chauffeur privé à Paris : aéroports, gares, hôtels | EPS",
 desc="Chauffeur privé à Paris : transferts CDG, Orly, Le Bourget, gares, Disneyland, Versailles, mise à disposition. Prix fixe affiché avant réservation.",
 eyebrow="Chauffeur privé · VTC · Paris",
 h1="Chauffeur privé à Paris",
 intro=("Vous arrivez à Paris en avion ou en train, ou vous y avez une journée de rendez-vous ? Elite Prestige Services organise "
        "vos transferts et vos mises à disposition à Paris et en Île-de-France, avec le même niveau de service que sur la Côte "
        "d’Azur : accueil à votre nom, suivi du vol ou du train, aide pour les bagages, prix fixe par véhicule et non par personne."),
 cta="Réserver mon chauffeur à Paris",
 sections=[
  ("Aéroports de Paris", "<p>Nous assurons les transferts entre Paris et l’aéroport Paris-Charles-de-Gaulle (voir "
   "<a href=\"/transfert-aeroport-cdg-paris/\">transfert CDG – Paris</a>), l’aéroport Paris-Orly (voir "
   "<a href=\"/transfert-aeroport-orly-paris/\">transfert Orly – Paris</a>) et l’aéroport d’affaires de Paris-Le Bourget. "
   "Le chauffeur suit l’heure réelle d’arrivée de votre vol et vous attend dans le hall avec votre nom affiché.</p>"),
  ("Gares parisiennes", "<p>Gare de Lyon, Gare du Nord, Gare de l’Est, Montparnasse, Saint-Lazare ou Austerlitz : donnez-nous "
   "votre numéro de train, le chauffeur suit son arrivée et vous attend à la sortie convenue. Pratique si vous arrivez en TGV de "
   "Nice, Cannes ou Marseille, à la Gare de Lyon.</p>"),
  ("Disneyland Paris et Versailles", "<p>En famille, le Business Van emmène jusqu’à 7 passagers et leurs bagages jusqu’à Disneyland "
   "Paris, à Marne-la-Vallée, ou jusqu’au château de Versailles, sans changement ni attente. Ces deux trajets ont un prix fixe "
   "affiché avant la réservation.</p>"),
  ("Mise à disposition et rendez-vous d’affaires", "<p>Pour une journée de rendez-vous, un salon, un défilé ou une soirée, la mise à "
   "disposition, sur devis, vous laisse le chauffeur et le véhicule le temps qu’il vous faut : il vous attend entre deux étapes. "
   "La facture peut être établie au nom de votre société.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Paris et la Côte d’Azur", "<p>Vous partez ensuite sur la Riviera ? Nous organisons aussi votre arrivée à l’aéroport de Nice ou à "
   "la gare de Cannes, et vos trajets sur place : voir <a href=\"/transfert-aeroport-nice-cannes/\">aéroport de Nice – Cannes</a> et "
   "<a href=\"/chauffeur-prive-cote-dazur-depuis-paris/\">vacances sur la Côte d’Azur depuis Paris</a>.</p>"),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre chauffeur", BOOK_FR + '<a class="cta" href="/#reservation">Voir mon prix fixe</a>'),
 ],
 faq=[
  ("Le prix est-il affiché avant de réserver ?", "Oui, pour les trajets courants (aéroports, gares, Disneyland Paris, Versailles), le prix fixe par véhicule s’affiche dans le formulaire."),
  ("Le chauffeur attend-il si mon train ou mon vol est en retard ?", "Oui, il suit l’heure réelle d’arrivée grâce à votre numéro de vol ou de train."),
  ("Qui assure les courses à Paris ?", "Des chauffeurs VTC partenaires sélectionnés par Elite Prestige Services, qui reste votre seul interlocuteur."),
  ("Peut-on réserver pour un groupe ou une famille ?", "Oui, le Business Van emmène jusqu’à 7 passagers ; au-delà, plusieurs véhicules selon les disponibilités."),
  ("La facture peut-elle être au nom de mon entreprise ?", "Oui, la facture est établie au nom de votre société."),
 ],
 related=[("/transfert-aeroport-cdg-paris/", "Transfert CDG – Paris"), ("/transfert-aeroport-orly-paris/", "Transfert Orly – Paris")],
 wa="Chauffeur privé Paris",
),
dict(
 slug="transfert-aeroport-cdg-paris", lang="fr", alt="en/paris-cdg-airport-private-transfer",
 title="Transfert aéroport CDG – Paris avec chauffeur privé | EPS",
 desc="Transfert privé entre l’aéroport Paris-Charles-de-Gaulle et Paris : accueil à votre nom, suivi du vol, prix fixe par véhicule affiché avant réservation.",
 eyebrow="Transfert privé · Roissy-Charles-de-Gaulle · Paris",
 h1="Transfert aéroport Charles-de-Gaulle – Paris avec chauffeur privé",
 intro=("Entre l’aéroport Paris-Charles-de-Gaulle et votre hôtel, votre appartement ou votre bureau à Paris, votre chauffeur privé "
        "vous attend à la sortie du vol avec votre nom affiché, prend vos bagages et vous conduit directement à destination. "
        "Le prix est fixe, par véhicule et non par personne, et s’affiche avant la réservation."),
 cta="Voir mon prix fixe CDG – Paris",
 sections=[
  ("Un accueil calé sur votre vol", "<p>À la réservation, vous indiquez votre numéro de vol et votre terminal. Le chauffeur suit "
   "l’heure réelle d’atterrissage : en cas de retard, il est là quand vous sortez, sans que vous ayez à le prévenir. Il vous attend "
   "dans le hall d’arrivée avec votre nom affiché et vous accompagne jusqu’au véhicule.</p>"),
  ("Combien de temps jusqu’à Paris ?", "<p>Comptez en général 45 minutes à 1 heure entre Roissy et le centre de Paris, et davantage "
   "aux heures de pointe du matin et du soir sur l’A1 et l’A3. Pour un vol retour, nous fixons l’heure de prise en charge en "
   "fonction de l’heure de votre vol et du trafic prévu.</p>"),
  ("Taxi, navette ou chauffeur privé ?", "<p>Le chauffeur privé vous évite la file d’attente des taxis à l’arrivée, les changements "
   "du RER avec des bagages et les arrêts d’une navette partagée. Le véhicule est réservé pour vous seuls, le prix est connu "
   "d’avance et ne dépend ni du trafic ni du nombre de passagers.</p>"),
  ("Familles, groupes et bagages", "<p>Avec des enfants ou beaucoup de bagages, choisissez le Business Van : jusqu’à 7 passagers et 7 "
   "bagages dans le même véhicule, au même prix fixe. Indiquez les sièges bébé ou réhausseurs nécessaires lors de la réservation.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre transfert", BOOK_FR + '<a class="cta" href="/#reservation">Voir mon prix fixe</a>'),
 ],
 faq=[
  ("Combien de temps entre CDG et Paris ?", "En général 45 minutes à 1 heure, davantage aux heures de pointe."),
  ("Le prix change-t-il si le trafic est chargé ?", "Non, le prix est fixe, par véhicule, et connu avant la réservation."),
  ("Que se passe-t-il si mon vol a du retard ?", "Le chauffeur suit l’heure réelle d’atterrissage grâce à votre numéro de vol."),
  ("Puis-je aller de CDG à Orly ?", "Oui, le trajet entre les deux aéroports a aussi un prix fixe affiché dans le formulaire."),
  ("Puis-je aller directement à Disneyland Paris ?", "Oui, sur demande : indiquez Disneyland Paris comme destination."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/transfert-aeroport-orly-paris/", "Transfert Orly – Paris")],
 wa="Transfert CDG Paris",
),
dict(
 slug="transfert-aeroport-orly-paris", lang="fr", alt="en/paris-orly-airport-private-transfer",
 title="Transfert aéroport Orly – Paris avec chauffeur privé | EPS",
 desc="Transfert privé entre l’aéroport de Paris-Orly et Paris : accueil à votre nom, suivi du vol, bagages, prix fixe par véhicule affiché avant réservation.",
 eyebrow="Transfert privé · Paris-Orly · Paris",
 h1="Transfert aéroport Orly – Paris avec chauffeur privé",
 intro=("Vous atterrissez à Paris-Orly, par exemple au retour de Nice ? Votre chauffeur privé vous attend à la sortie avec votre nom "
        "affiché, prend vos bagages et vous conduit à votre hôtel, votre domicile ou votre rendez-vous à Paris. Le prix est fixe, par "
        "véhicule, et s’affiche avant la réservation."),
 cta="Voir mon prix fixe Orly – Paris",
 sections=[
  ("Un accueil calé sur votre vol", "<p>Donnez-nous votre numéro de vol : le chauffeur suit l’heure réelle d’atterrissage et vous "
   "attend dans le hall d’arrivée de votre terminal, votre nom affiché. Il vous aide avec les bagages jusqu’au véhicule.</p>"),
  ("Combien de temps jusqu’à Paris ?", "<p>Orly est l’aéroport le plus proche du centre de Paris : comptez en général 30 à 45 minutes, "
   "davantage aux heures de pointe sur l’A6 et le périphérique. Pour un départ, nous fixons l’heure de prise en charge selon votre "
   "vol et le trafic prévu.</p>"),
  ("Les vols depuis la Côte d’Azur", "<p>Beaucoup de vols depuis Nice arrivent à Orly. Si vous voyagez dans les deux sens, nous "
   "organisons aussi votre transfert à l’aéroport de Nice, avec le même interlocuteur : voir "
   "<a href=\"/transfert-aeroport-nice-cannes/\">aéroport de Nice – Cannes</a>.</p>"),
  ("Familles, groupes et bagages", "<p>Le Business Van emmène jusqu’à 7 passagers et 7 bagages au même prix fixe. Sièges bébé et "
   "réhausseurs sur demande, à préciser lors de la réservation.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre transfert", BOOK_FR + '<a class="cta" href="/#reservation">Voir mon prix fixe</a>'),
 ],
 faq=[
  ("Combien de temps entre Orly et Paris ?", "En général 30 à 45 minutes, davantage aux heures de pointe."),
  ("Le chauffeur m’attend-il si mon vol est en retard ?", "Oui, il suit l’heure réelle d’atterrissage."),
  ("Peut-on aller d’Orly à Charles-de-Gaulle ?", "Oui, le trajet entre les deux aéroports a un prix fixe affiché dans le formulaire."),
  ("Le prix dépend-il du nombre de passagers ?", "Non, il est fixé par véhicule, dans la limite de sa capacité."),
  ("Puis-je payer par carte ?", "Oui, par lien de paiement sécurisé envoyé avec la confirmation."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/transfert-aeroport-cdg-paris/", "Transfert CDG – Paris")],
 wa="Transfert Orly Paris",
),
dict(
 slug="en/private-chauffeur-paris", lang="en", alt="chauffeur-prive-paris",
 title="Private chauffeur in Paris: airports, stations, hotels | EPS",
 desc="Private chauffeur in Paris: CDG, Orly and Le Bourget transfers, stations, Disneyland, Versailles, hourly hire. Fixed price shown before booking.",
 eyebrow="Private chauffeur · Paris",
 h1="Private chauffeur in Paris",
 intro=("Arriving in Paris by plane or train, or spending a day in meetings? Elite Prestige Services arranges your transfers and "
        "hourly chauffeur service in Paris and the Île-de-France region, with the same standard as on the French Riviera: name "
        "sign welcome, flight or train tracking, luggage help and a fixed price per vehicle, not per person."),
 cta="Book my chauffeur in Paris", cta_href="/?lang=en#reservation",
 sections=[
  ("Paris airports", "<p>We handle transfers between Paris and Paris-Charles de Gaulle Airport (see "
   "<a href=\"/en/paris-cdg-airport-private-transfer/\">CDG to Paris transfer</a>), Paris-Orly Airport (see "
   "<a href=\"/en/paris-orly-airport-private-transfer/\">Orly to Paris transfer</a>) and Paris-Le Bourget business airport. "
   "Your chauffeur tracks your actual arrival time and waits in the arrivals hall with your name displayed.</p>"),
  ("Paris train stations", "<p>Gare de Lyon, Gare du Nord, Gare de l’Est, Montparnasse, Saint-Lazare or Austerlitz: send us your "
   "train number, your chauffeur tracks its arrival and meets you at the agreed exit. Handy if you arrive by TGV from Nice, Cannes "
   "or Marseille at Gare de Lyon.</p>"),
  ("Disneyland Paris and Versailles", "<p>For a family, the Business Van takes up to 7 passengers and their luggage to Disneyland "
   "Paris at Marne-la-Vallée, or to the Palace of Versailles, with no changes and no waiting. Both routes have a fixed price shown "
   "before booking.</p>"),
  ("Hourly hire and business meetings", "<p>For a day of meetings, a trade show, a fashion show or an evening out, our hourly service "
   "(on quotation) keeps the chauffeur and vehicle with you for as long as you need. The invoice can be issued in your company’s "
   "name.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Paris and the French Riviera", "<p>Heading on to the Riviera? We also arrange your arrival at Nice Airport and your journeys "
   "there: see <a href=\"/en/nice-airport-cannes-private-transfer/\">Nice Airport to Cannes</a>.</p>"),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">See my fixed price</a>'),
 ],
 faq=[
  ("Is the price shown before booking?", "Yes, for common routes (airports, stations, Disneyland Paris, Versailles) the fixed price per vehicle is shown in the form."),
  ("Will the chauffeur wait if my train or flight is late?", "Yes, they track the actual arrival time using your flight or train number."),
  ("Who carries out the rides in Paris?", "Partner chauffeurs selected by Elite Prestige Services, which remains your single point of contact."),
  ("Can you take a group or a family?", "Yes, the Business Van takes up to 7 passengers; beyond that, several vehicles subject to availability."),
  ("Can the invoice be issued to my company?", "Yes, the invoice is made out in your company’s name."),
 ],
 related=[("/en/paris-cdg-airport-private-transfer/", "CDG to Paris transfer"), ("/en/paris-orly-airport-private-transfer/", "Orly to Paris transfer")],
 wa="Private chauffeur Paris",
),
dict(
 slug="en/paris-cdg-airport-private-transfer", lang="en", alt="transfert-aeroport-cdg-paris",
 title="Paris CDG Airport to Paris private transfer | EPS",
 desc="Private transfer between Paris-Charles de Gaulle Airport and Paris: name sign welcome, flight tracking, fixed price per vehicle shown before booking.",
 eyebrow="Private transfer · Charles de Gaulle Airport · Paris",
 h1="Paris CDG Airport to Paris private transfer with chauffeur",
 intro=("Between Paris-Charles de Gaulle Airport and your hotel, apartment or office in Paris, your private chauffeur meets you as "
        "you come out with your name displayed, takes your luggage and drives you straight to your destination. The price is fixed "
        "per vehicle, not per person, and shown before booking."),
 cta="See my fixed price CDG – Paris", cta_href="/?lang=en#reservation",
 sections=[
  ("A welcome timed to your flight", "<p>When booking, give us your flight number and terminal. Your chauffeur tracks the actual "
   "landing time, so if you are delayed they are there when you come out, with no need to call. They wait in the arrivals hall with "
   "your name displayed and walk you to the car.</p>"),
  ("How long to central Paris?", "<p>Allow usually 45 minutes to 1 hour between Roissy and central Paris, and longer at morning and "
   "evening rush hours on the A1 and A3. For your return flight, we set the pick-up time according to your flight and expected "
   "traffic.</p>"),
  ("Taxi, shuttle or private chauffeur?", "<p>A private chauffeur saves you the taxi queue on arrival, RER changes with luggage and "
   "the stops of a shared shuttle. The vehicle is yours alone and the price is known in advance, whatever the traffic or the "
   "number of passengers.</p>"),
  ("Families, groups and luggage", "<p>With children or lots of luggage, choose the Business Van: up to 7 passengers and 7 bags in "
   "one vehicle, for the same fixed price. Let us know about baby seats or boosters when booking.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">See my fixed price</a>'),
 ],
 faq=[
  ("How long from CDG to Paris?", "Usually 45 minutes to 1 hour, longer at rush hour."),
  ("Does the price change with traffic?", "No, the price is fixed per vehicle and known before booking."),
  ("What if my flight is delayed?", "Your chauffeur tracks the actual landing time using your flight number."),
  ("Can I go from CDG to Orly?", "Yes, the transfer between the two airports also has a fixed price shown in the form."),
  ("Can I go straight to Disneyland Paris?", "Yes, on request: enter Disneyland Paris as your destination."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-orly-airport-private-transfer/", "Orly to Paris transfer")],
 wa="CDG to Paris transfer",
),
dict(
 slug="en/paris-orly-airport-private-transfer", lang="en", alt="transfert-aeroport-orly-paris",
 title="Paris Orly Airport to Paris private transfer | EPS",
 desc="Private transfer between Paris-Orly Airport and Paris: name sign welcome, flight tracking, luggage help, fixed price per vehicle shown before booking.",
 eyebrow="Private transfer · Paris-Orly Airport · Paris",
 h1="Paris Orly Airport to Paris private transfer with chauffeur",
 intro=("Landing at Paris-Orly, for example on a flight from Nice? Your private chauffeur meets you as you come out with your name "
        "displayed, takes your luggage and drives you to your hotel, home or meeting in Paris. The price is fixed per vehicle and "
        "shown before booking."),
 cta="See my fixed price Orly – Paris", cta_href="/?lang=en#reservation",
 sections=[
  ("A welcome timed to your flight", "<p>Send us your flight number: your chauffeur tracks the actual landing time and waits in the "
   "arrivals hall of your terminal with your name displayed, then helps with your luggage to the car.</p>"),
  ("How long to central Paris?", "<p>Orly is the closest airport to central Paris: allow usually 30 to 45 minutes, longer at rush hour "
   "on the A6 and the ring road. For a departure, we set the pick-up time according to your flight and expected traffic.</p>"),
  ("Flights from the French Riviera", "<p>Many flights from Nice land at Orly. If you travel both ways, we also arrange your transfer "
   "at Nice Airport with the same point of contact: see <a href=\"/en/nice-airport-cannes-private-transfer/\">Nice Airport to "
   "Cannes</a>.</p>"),
  ("Families, groups and luggage", "<p>The Business Van takes up to 7 passengers and 7 bags for the same fixed price. Baby seats and "
   "boosters on request, to be specified when booking.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">See my fixed price</a>'),
 ],
 faq=[
  ("How long from Orly to Paris?", "Usually 30 to 45 minutes, longer at rush hour."),
  ("Will the chauffeur wait if my flight is late?", "Yes, they track the actual landing time."),
  ("Can I go from Orly to Charles de Gaulle?", "Yes, the transfer between the two airports has a fixed price shown in the form."),
  ("Does the price depend on the number of passengers?", "No, it is per vehicle, within its capacity."),
  ("Can I pay by card?", "Yes, by secure payment link sent with your confirmation."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris transfer")],
 wa="Orly to Paris transfer",
),
]
