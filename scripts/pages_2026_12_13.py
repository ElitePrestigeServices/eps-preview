# Pages Disneyland Paris (nuit du 13/12/2026) : FR + EN. Priorité 1 (Paris).
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS.
# Sources vérifiées le 13/12/2026 :
# - sortiraparis.com (guide d'accès à Disneyland Paris) : 35 km à l'est de Paris ; A4 vers l'est puis sortie 14 « Parcs Disney » ;
#   bouchons en semaine entre 7 h 30 et 9 h au rétrécissement du pont de Nogent-sur-Marne ; RER A 35 à 45 min ;
#   TGV Roissy-CDG T2 – Marne-la-Vallée–Chessy en 10 min ; TGV directs de Lyon, Nantes, Lille, Marseille, gare à quelques
#   mètres de l'entrée de Disney Village ; navettes aéroport 45 à 70 min selon les bouchons de l'A4 et de l'A86.
# - disneylandparisexplorer.fr (venir en voiture) : A4 direction Metz/Nancy, sortie 14 ; 35 à 45 min depuis le centre de Paris
#   hors bouchons ; dépose-minute gratuite 15 min ; parking gratuit pour les clients des hôtels.
# - dlpguide.com (aéroports) : environ 40 min de route depuis CDG, 50 min depuis Orly, 1 h 30 depuis Beauvais.
# - wdwnt.com (nov. 2025) : le parc Walt Disney Studios devient Disney Adventure World le 29 mars 2026, avec World of Frozen
#   (attraction Frozen Ever After), Adventure Way et le spectacle nocturne Disney Cascade of Lights.

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-disneyland-paris", lang="fr", alt="en/disneyland-paris-private-chauffeur",
 title="Chauffeur privé Disneyland Paris : transfert en famille | EPS",
 desc="Chauffeur privé pour Disneyland Paris : depuis Paris, CDG, Orly ou une gare, jusqu’à votre hôtel Disney. Van 7 places, sièges enfants sur demande.",
 eyebrow="Chauffeur privé · Disneyland Paris",
 h1="Chauffeur privé pour Disneyland Paris",
 intro=("Disneyland Paris se trouve à Marne-la-Vallée, à environ 35 km à l’est de Paris. Avec des enfants, des valises et parfois une "
        "poussette, le trajet depuis l’aéroport ou depuis votre hôtel parisien compte autant que la journée dans les parcs. Un chauffeur "
        "privé vous prend en charge à la sortie de l’avion, du train ou de l’hôtel et vous dépose devant votre hôtel Disney, sans changement "
        "de RER ni navette à attendre, puis revient vous chercher à l’heure convenue."),
 cta="Réserver mon chauffeur pour Disneyland",
 sections=[
  ("Combien de temps de route depuis Paris ?", "<p>Depuis le centre de Paris, on rejoint Disneyland Paris par l’autoroute A4 en direction "
   "de Metz et Nancy, jusqu’à la sortie 14 « Parcs Disney ». Comptez en général 35 à 45 minutes hors heures de pointe. En semaine, le matin "
   "entre 7 h 30 et 9 h, l’A4 se charge vers le pont de Nogent-sur-Marne : nous fixons l’heure de départ en conséquence pour que vous "
   "arriviez à l’ouverture des parcs plutôt qu’au milieu des bouchons.</p>"),
  ("Depuis l’aéroport : Roissy-CDG, Orly ou Beauvais", "<p>Beaucoup de familles vont directement de l’avion à l’hôtel Disney. Par la route, "
   "comptez environ 40 minutes depuis Roissy-Charles-de-Gaulle, 50 minutes depuis Orly et 1 h 30 depuis Beauvais, selon la circulation. "
   "Le chauffeur suit votre vol, vous attend dans le hall d’arrivée avec une pancarte à votre nom et charge les bagages pendant que vous "
   "vous occupez des enfants. Les navettes collectives mettent de 45 à 70 minutes et s’arrêtent à plusieurs hôtels ; en voiture privée, "
   "vous allez directement au vôtre (voir aussi <a href=\"/transfert-aeroport-cdg-paris/\">transfert CDG – Paris</a> et "
   "<a href=\"/transfert-aeroport-orly-paris/\">transfert Orly – Paris</a>).</p>"),
  ("Voyager en famille : sièges enfants, poussette et bagages", "<p>La Mercedes Classe V (Business Van) accueille jusqu’à 7 passagers et "
   "7 bagages : de quoi loger deux familles, ou une famille avec grands-parents, valises et poussette pliée. Les sièges bébé et réhausseurs "
   "sont fournis sur demande : indiquez l’âge et le poids des enfants au moment de la réservation pour que le véhicule soit équipé avant "
   "votre arrivée. Pour un couple ou une petite famille, une berline Business ou First Class suffit.</p>"),
  ("Jusqu’à la porte de votre hôtel", "<p>Les hôtels Disney (Disneyland Hotel, Disney Hotel New York – The Art of Marvel, Newport Bay "
   "Club, Sequoia Lodge, Hotel Cheyenne, Hotel Santa Fe) sont à quelques minutes à pied ou en navette des parcs ; le chauffeur vous dépose "
   "devant la réception avec vos bagages. Le Davy Crockett Ranch, installé en forêt à l’écart des parcs, se rejoint en voiture : c’est "
   "là qu’un chauffeur rend le plus de services. Même chose pour les hôtels partenaires de Val d’Europe ou de Val de France, ou pour un "
   "appartement loué dans les environs.</p>"),
  ("Deux parcs, dont Disney Adventure World depuis mars 2026", "<p>Le site compte deux parcs côte à côte : le Parc Disneyland, avec le "
   "château de la Belle au bois dormant, et Disney Adventure World, nouveau nom de l’ancien parc Walt Disney Studios depuis le 29 mars "
   "2026. Ce second parc accueille désormais World of Frozen (le royaume d’Arendelle et l’attraction Frozen Ever After), la promenade "
   "Adventure Way et un spectacle nocturne sur le lac. Entre les deux parcs se trouve Disney Village, avec ses restaurants et boutiques, "
   "ouvert le soir.</p>"),
  ("Une journée sans horaires imposés", "<p>Vous logez à Paris et venez pour la journée ? Le chauffeur vous dépose le matin et revient "
   "vous chercher le soir, à l’heure que vous lui indiquez par WhatsApp, même après le spectacle de clôture : plus besoin de reprendre "
   "le RER avec des enfants endormis. Pour enchaîner plusieurs visites (Disneyland le matin, Paris ou Versailles l’après-midi), une mise à "
   "disposition à l’heure est souvent plus simple que des allers-retours séparés.</p>"),
  ("Venir de la Côte d’Azur", "<p>Vous partez de Nice, de Cannes ou de Monaco ? Nous organisons tout le trajet : transfert jusqu’à "
   "l’aéroport de Nice, puis accueil à Roissy ou à Orly et route vers Disneyland. Si vous préférez le TGV, les trains de Nice et Cannes "
   "arrivent à la <a href=\"/chauffeur-gare-de-lyon-paris/\">Gare de Lyon</a> : le chauffeur vous y attend et vous conduit à Marne-la-Vallée "
   "avec vos bagages. Les voyageurs qui arrivent de Londres par l’Eurostar sont accueillis à la "
   "<a href=\"/chauffeur-gare-du-nord-paris/\">Gare du Nord</a>.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Combien de temps faut-il pour aller de Paris à Disneyland Paris en voiture ?", "En général 35 à 45 minutes depuis le centre de Paris par l’A4 (sortie 14), davantage aux heures de pointe du matin en semaine."),
  ("Fournissez-vous des sièges enfants pour aller à Disneyland ?", "Oui, sièges bébé et réhausseurs sont fournis sur demande. Précisez l’âge et le poids de chaque enfant lors de la réservation."),
  ("Le chauffeur peut-il nous déposer au Davy Crockett Ranch ou dans un hôtel partenaire ?", "Oui : il vous conduit jusqu’à la réception de n’importe quel hôtel Disney ou hôtel partenaire, y compris le Davy Crockett Ranch, en forêt."),
  ("Peut-on être raccompagné à Paris après le spectacle du soir ?", "Oui. Indiquez l’heure de retour souhaitée, et prévenez le chauffeur par WhatsApp si vous restez plus longtemps dans le parc."),
  ("Combien de temps prévoir entre Disneyland et l’aéroport le jour du départ ?", "Environ 40 minutes de route vers Roissy-CDG et 50 minutes vers Orly hors bouchons ; nous ajoutons une marge pour la circulation et l’enregistrement."),
  ("Qui conduit le véhicule lors d’un transfert vers Disneyland ?", "Un chauffeur partenaire professionnel sélectionné par Elite Prestige Services ; la réservation, le suivi et la facture restent chez nous."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/transfert-aeroport-cdg-paris/", "CDG – Paris"),
          ("/transfert-aeroport-orly-paris/", "Orly – Paris"), ("/chauffeur-gare-de-lyon-paris/", "Gare de Lyon Paris")],
 wa="Disneyland Paris",
),
dict(
 slug="en/disneyland-paris-private-chauffeur", lang="en", alt="chauffeur-disneyland-paris",
 title="Disneyland Paris private chauffeur: family transfers | EPS",
 desc="Private chauffeur to Disneyland Paris from central Paris, CDG, Orly or a station, right to your Disney hotel. 7-seat van, child seats on request.",
 eyebrow="Private chauffeur · Disneyland Paris",
 h1="Private chauffeur to Disneyland Paris",
 intro=("Disneyland Paris is in Marne-la-Vallée, about 35 km east of Paris. With children, suitcases and often a pushchair, getting there "
        "from the airport or your Paris hotel matters as much as the day in the parks. A private chauffeur picks you up off the plane, the "
        "train or at your hotel and drops you outside your Disney hotel, with no RER changes and no shuttle to wait for, then comes back for "
        "you at the agreed time."),
 cta="Book my Disneyland chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("How long is the drive from Paris?", "<p>From central Paris, the route is the A4 motorway towards Metz and Nancy, as far as exit 14, "
   "“Parcs Disney”. Allow 35 to 45 minutes outside rush hour. On weekday mornings between 7:30 and 9:00, the A4 slows near the "
   "Nogent-sur-Marne bridge, so we set the departure time to get you there for park opening rather than stuck in traffic.</p>"),
  ("From the airport: Charles de Gaulle, Orly or Beauvais", "<p>Many families go straight from the plane to their Disney hotel. By road, "
   "allow about 40 minutes from Charles de Gaulle, 50 minutes from Orly and 1 h 30 from Beauvais, depending on traffic. The chauffeur "
   "tracks your flight, waits in the arrivals hall with a name sign and loads the luggage while you look after the children. Shared "
   "shuttles take 45 to 70 minutes and stop at several hotels; by private car you go straight to yours (see also "
   "<a href=\"/en/paris-cdg-airport-private-transfer/\">CDG to Paris transfer</a> and "
   "<a href=\"/en/paris-orly-airport-private-transfer/\">Orly to Paris transfer</a>).</p>"),
  ("Travelling as a family: child seats, pushchair and luggage", "<p>The Mercedes V-Class (Business Van) seats up to 7 passengers with "
   "7 bags: room for two families, or a family with grandparents, suitcases and a folded pushchair. Baby seats and boosters are provided on "
   "request: give each child’s age and weight when you book so the car is fitted before you arrive. For a couple or a small family, a "
   "Business or First Class saloon is enough.</p>"),
  ("Right to your hotel door", "<p>The Disney hotels (Disneyland Hotel, Disney Hotel New York – The Art of Marvel, Newport Bay Club, "
   "Sequoia Lodge, Hotel Cheyenne, Hotel Santa Fe) are a few minutes’ walk or shuttle ride from the parks; the chauffeur drops you at "
   "reception with your bags. Davy Crockett Ranch, set in woodland away from the parks, is reached by car, which is where a chauffeur "
   "helps most. The same goes for partner hotels in Val d’Europe or Val de France, or a rented flat nearby.</p>"),
  ("Two parks, including Disney Adventure World since March 2026", "<p>The resort has two parks side by side: Disneyland Park, with "
   "Sleeping Beauty Castle, and Disney Adventure World, the new name of the former Walt Disney Studios Park since 29 March 2026. The second "
   "park is now home to World of Frozen (the kingdom of Arendelle and the Frozen Ever After ride), the Adventure Way promenade and a "
   "night-time show on the lake. Between the two parks is Disney Village, with restaurants and shops open in the evening.</p>"),
  ("A day out on your own schedule", "<p>Staying in Paris and coming for the day? The chauffeur drops you in the morning and picks you up "
   "in the evening at the time you send by WhatsApp, even after the closing show, so there is no RER ride home with sleeping children. To "
   "combine visits (Disneyland in the morning, Paris or Versailles in the afternoon), hourly hire is often simpler than separate "
   "transfers.</p>"),
  ("Coming from the French Riviera", "<p>Setting off from Nice, Cannes or Monaco? We arrange the whole journey: a transfer to Nice airport, "
   "then a meet-and-greet at Charles de Gaulle or Orly and the drive to Disneyland. If you prefer the TGV, trains from Nice and Cannes arrive "
   "at <a href=\"/en/paris-gare-de-lyon-private-chauffeur/\">Gare de Lyon</a>: the chauffeur meets you there and drives you to "
   "Marne-la-Vallée with your luggage. Travellers arriving from London by Eurostar are met at "
   "<a href=\"/en/paris-gare-du-nord-private-chauffeur/\">Gare du Nord</a>.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("How long does it take to drive from Paris to Disneyland Paris?", "Usually 35 to 45 minutes from central Paris via the A4 (exit 14), longer during the weekday morning rush."),
  ("Do you provide child seats for Disneyland transfers?", "Yes, baby seats and boosters are provided on request. Give each child’s age and weight when booking."),
  ("Can the chauffeur drop us at Davy Crockett Ranch or a partner hotel?", "Yes: they take you to the reception of any Disney or partner hotel, including Davy Crockett Ranch in the woods."),
  ("Can we be driven back to Paris after the evening show?", "Yes. Give your preferred return time, and message the chauffeur on WhatsApp if you decide to stay longer in the park."),
  ("How much time should I allow from Disneyland to the airport on departure day?", "About 40 minutes’ drive to Charles de Gaulle and 50 minutes to Orly outside rush hour; we add a margin for traffic and check-in."),
  ("Who drives the car on a Disneyland transfer?", "A professional partner chauffeur selected by Elite Prestige Services; booking, follow-up and invoicing stay with us."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris"),
          ("/en/paris-orly-airport-private-transfer/", "Orly to Paris"), ("/en/paris-gare-de-lyon-private-chauffeur/", "Paris Gare de Lyon")],
 wa="Disneyland Paris",
),
]
