# Pages « salons et congrès à Paris » (nuit du 15/12/2026) : FR + EN. Priorité 1 (Paris : Fashion Week / salons parisiens).
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS. Aucun prix.
# Sources vérifiées le 15/12/2026 :
# - parisjetaime.com (fiche pratique Parc des expositions Paris Nord Villepinte) : env. 30 min de Paris centre ; env. 10 min de CDG
#   par l'A104 sortie 2 « Parc des Expositions » ; RER B station Parc des Expositions ; stations de taxis devant les halls 2/3 ;
#   parking P1 pour les halls 1 et 2, P3/P4 les plus proches des halls 5 à 8.
# - parisjetaime.com (fiche pratique Paris Expo Porte de Versailles) : 15e, sortie périphérique Porte de Versailles, parking P6
#   souterrain avec accès direct aux halls ; stations de taxi devant le Pavillon 1 et le Hall 5, zones de dépose rapide VTC ;
#   métro 12, tram T2/T3a.
# - parisjetaime.com (practical information Palais des Congrès) : 2 place de la Porte Maillot, 17e ; sortie périphérique Porte
#   Maillot ; parking souterrain de 1 800 places ; taxis devant le Palais ; métro 1, RER E.
# - Dates 2027 reprises de /agenda-evenements-paris/ (relevées en décembre 2026 auprès des organisateurs).

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-salons-congres-paris", lang="fr", alt="en/paris-trade-show-chauffeur", paris=True,
 title="Chauffeur privé salons, congrès et Fashion Week à Paris | EPS",
 desc="Chauffeur privé pour vos salons à Paris : Villepinte, Porte de Versailles, Palais des Congrès, Fashion Week. Dépose au bon hall, attente, journée entière.",
 eyebrow="Chauffeur privé · Salons et congrès à Paris",
 h1="Chauffeur privé pour les salons, congrès et la Fashion Week à Paris",
 intro=("Un salon à Paris, c’est souvent une journée chargée : arrivée à Roissy, stand à monter, rendez-vous clients, dîner le soir, "
        "et des sites d’exposition éloignés les uns des autres. Avec un chauffeur privé, vous êtes déposé devant le bon hall, vos "
        "échantillons et vos valises restent dans le véhicule, et le chauffeur vous attend à la sortie au lieu de vous laisser dans la "
        "file des taxis. Nous organisons vos trajets vers Paris Nord Villepinte, Paris Expo Porte de Versailles, le Palais des Congrès "
        "et les défilés de la Fashion Week."),
 cta="Réserver mon chauffeur pour un salon",
 sections=[
  ("Paris Nord Villepinte, à côté de Roissy-CDG", "<p>Le parc des expositions de Villepinte se trouve au nord-est de Paris, à "
   "environ 10 minutes en voiture de l’aéroport Charles-de-Gaulle par l’A104 (sortie 2 « Parc des Expositions ») et à une trentaine de "
   "minutes du centre de Paris hors embouteillages. C’est là que se tient Maison&amp;Objet chaque mois de janvier. Les halls sont "
   "grands et répartis sur plusieurs parkings : P1 dessert les halls 1 et 2, P3 et P4 sont les plus proches des halls 5 à 8. Donnez-nous "
   "le numéro de votre hall : le chauffeur vous dépose au plus près, sans vous laisser traverser tout le parc avec vos valises.</p>"),
  ("Paris Expo Porte de Versailles, dans le 15e", "<p>Paris Expo Porte de Versailles est le grand parc des expositions dans Paris "
   "même, à la sortie « Porte de Versailles » du périphérique. Il accueille notamment le Salon international de l’Agriculture et VivaTech. "
   "Des zones de dépose rapide sont prévues pour les VTC et des stations de taxi se trouvent devant le Pavillon 1 et le Hall 5 : aux "
   "heures d’ouverture et de fermeture, les files y sont longues. Le chauffeur se gare et vous rejoint au point convenu, prévenu par "
   "WhatsApp quand vous quittez votre stand.</p>"),
  ("Palais des Congrès, porte Maillot", "<p>Le Palais des Congrès de Paris est situé place de la Porte-Maillot, dans le 17e, entre "
   "l’Étoile et La Défense, avec un accès direct depuis le périphérique. Congrès médicaux, conventions d’entreprise, spectacles : les "
   "sorties de séance se font souvent toutes à la même heure. Un chauffeur qui vous attend évite la station de taxis devant le Palais et "
   "vous emmène directement à votre hôtel, à un dîner ou à la gare.</p>"),
  ("Fashion Week et Haute Couture", "<p>Pendant la Paris Fashion Week, les défilés ont lieu dans toute la ville, parfois quatre ou cinq "
   "dans la même journée, et les rues autour des lieux de show sont saturées. La mise à disposition est alors la formule la plus "
   "simple : le même chauffeur vous conduit d’un show à l’autre, attend à proximité et garde vos affaires dans le véhicule. Les "
   "dates 2027 (Homme en janvier et juin, Femme en mars et fin septembre, Haute Couture en janvier et juillet) figurent dans notre "
   "<a href=\"/agenda-evenements-paris/\">agenda des grands événements à Paris</a>.</p>"),
  ("Une journée de salon avec le même chauffeur", "<p>Accueil à l’aéroport le matin, dépose au salon, déjeuner client dans Paris, "
   "retour au stand, dîner le soir : pour ce type de programme, la mise à disposition à l’heure vous laisse le véhicule et le chauffeur "
   "entre deux rendez-vous. La Mercedes Classe V accueille jusqu’à 7 passagers, ce qui permet de déplacer une petite équipe ou des "
   "clients invités en un seul trajet, avec la place pour des valises, des présentoirs ou des échantillons.</p>"),
  ("Réserver tôt pendant les grandes semaines", "<p>Certaines semaines cumulent plusieurs événements, comme mi-juin 2027 avec le Salon "
   "du Bourget, VivaTech et la Fashion Week Homme. Les chauffeurs disponibles partent alors très vite : envoyez votre demande dès que vos "
   "dates de salon sont fixées, même si les horaires précis viendront plus tard. Pour les invités qui arrivent en jet privé, nous "
   "assurons aussi l’accueil à l’<a href=\"/transfert-aeroport-le-bourget-paris/\">aéroport de Paris-Le Bourget</a>.</p>"),
  ("Venir de la Côte d’Azur pour un salon parisien", "<p>Vous partez de Cannes, de Nice ou de Monaco pour un salon à Paris ? Nous "
   "organisons le transfert jusqu’à l’aéroport de Nice, puis l’accueil à <a href=\"/transfert-aeroport-cdg-paris/\">Roissy-CDG</a> "
   "ou à <a href=\"/transfert-aeroport-orly-paris/\">Orly</a> et la route vers le parc des expositions ou votre hôtel. En TGV, le "
   "chauffeur vous attend à la <a href=\"/chauffeur-gare-de-lyon-paris/\">Gare de Lyon</a>.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Combien de temps faut-il entre l’aéroport Charles-de-Gaulle et Paris Nord Villepinte ?", "Environ 10 minutes en voiture par l’A104, sortie 2 « Parc des Expositions », hors embouteillages. Comptez une trentaine de minutes depuis le centre de Paris."),
  ("Le chauffeur peut-il me déposer devant mon hall ?", "Oui : indiquez le numéro du hall ou du pavillon à la réservation. Le chauffeur vous dépose au plus près, dans les zones prévues par le parc des expositions."),
  ("Peut-on garder le chauffeur toute la journée du salon ?", "Oui, avec une mise à disposition à l’heure : le chauffeur reste disponible entre vos rendez-vous et vous le prévenez par WhatsApp quand vous sortez."),
  ("Comment se déplacer entre plusieurs défilés pendant la Fashion Week ?", "Le plus simple est de garder le même chauffeur pour la journée : il vous conduit d’un show à l’autre et vos affaires restent dans le véhicule."),
  ("Quand faut-il réserver un chauffeur pour un salon à Paris ?", "Dès que vos dates sont connues, surtout pour les semaines chargées comme la Fashion Week Femme de mars ou mi-juin 2027 (Salon du Bourget, VivaTech, Fashion Week Homme)."),
  ("Qui conduit pour un salon ou un congrès à Paris ?", "Un chauffeur partenaire professionnel, choisi par Elite Prestige Services pour Paris. Vous gardez un seul interlocuteur : nous prenons la réservation, suivons la course et émettons la facture, au nom de votre société si besoin."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/agenda-evenements-paris/", "Agenda des événements à Paris"),
          ("/transfert-aeroport-cdg-paris/", "Transfert CDG – Paris"), ("/transfert-aeroport-le-bourget-paris/", "Aéroport du Bourget")],
 wa="Salon ou congrès à Paris",
),
dict(
 slug="en/paris-trade-show-chauffeur", lang="en", alt="chauffeur-salons-congres-paris", paris=True,
 title="Private chauffeur for Paris trade shows and Fashion Week | EPS",
 desc="Private chauffeur for Paris trade fairs: Villepinte, Porte de Versailles, Palais des Congrès, Fashion Week. Drop-off at your hall, waiting, full-day hire.",
 eyebrow="Private chauffeur · Paris trade shows and congresses",
 h1="Private chauffeur for trade shows, congresses and Fashion Week in Paris",
 intro=("A trade show in Paris usually means a packed day: landing at Charles de Gaulle, setting up the stand, client meetings, a "
        "dinner in the evening, and exhibition centres far apart from each other. With a private chauffeur you are dropped at the right "
        "hall, your samples and suitcases stay in the car, and the chauffeur is waiting when you come out instead of leaving you in the "
        "taxi queue. We arrange your journeys to Paris Nord Villepinte, Paris Expo Porte de Versailles, the Palais des Congrès and the "
        "Fashion Week shows."),
 cta="Book my trade show chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("Paris Nord Villepinte, next to Charles de Gaulle", "<p>The Villepinte exhibition centre lies north-east of Paris, about 10 "
   "minutes by car from Charles de Gaulle Airport via the A104 (exit 2, “Parc des Expositions”) and around 30 minutes from central "
   "Paris outside traffic jams. It hosts Maison&amp;Objet every January. The halls are large and served by different car parks: P1 for "
   "halls 1 and 2, P3 and P4 closest to halls 5 to 8. Give us your hall number and the chauffeur will drop you as close as possible, "
   "so you don’t cross the whole site with your luggage.</p>"),
  ("Paris Expo Porte de Versailles, in the 15th", "<p>Paris Expo Porte de Versailles is the large exhibition centre inside Paris "
   "itself, at the “Porte de Versailles” exit of the ring road. It hosts the International Agricultural Show and VivaTech, among "
   "others. There are quick drop-off areas for private hire cars and taxi ranks in front of Pavilion 1 and Hall 5, where queues get "
   "long at opening and closing time. The chauffeur parks and meets you at the agreed point once you message them on WhatsApp as you "
   "leave your stand.</p>"),
  ("Palais des Congrès, Porte Maillot", "<p>The Palais des Congrès de Paris stands on Place de la Porte-Maillot, in the 17th "
   "arrondissement, between the Étoile and La Défense, with direct access from the ring road. Medical congresses, corporate "
   "conventions, shows: sessions often end all at once. A chauffeur waiting for you saves the taxi rank in front of the building and "
   "takes you straight to your hotel, a dinner or the station.</p>"),
  ("Fashion Week and Haute Couture", "<p>During Paris Fashion Week, shows take place all over the city, sometimes four or five on the "
   "same day, and the streets around the venues are gridlocked. Hourly hire is then the simplest option: the same chauffeur drives you "
   "from one show to the next, waits nearby and keeps your things in the car. The 2027 dates (Men’s in January and June, Women’s in "
   "March and late September, Haute Couture in January and July) are in our "
   "<a href=\"/en/paris-events-calendar/\">Paris events calendar</a>.</p>"),
  ("A trade show day with the same chauffeur", "<p>Airport pick-up in the morning, drop-off at the show, client lunch in Paris, back "
   "to the stand, dinner in the evening: for this kind of schedule, hourly hire keeps the car and chauffeur with you between meetings. "
   "The Mercedes V-Class seats up to 7 passengers, so a small team or invited clients can travel together, with room for suitcases, "
   "displays or samples.</p>"),
  ("Book early for the busy weeks", "<p>Some weeks stack several events, such as mid-June 2027 with the Paris Air Show, VivaTech and "
   "Men’s Fashion Week. Available chauffeurs go very quickly then: send your request as soon as your show dates are set, even if the "
   "exact times come later. For guests flying in by private jet, we also provide meet-and-greet at "
   "<a href=\"/en/paris-le-bourget-airport-transfer/\">Paris-Le Bourget Airport</a>.</p>"),
  ("Coming from the French Riviera for a Paris show", "<p>Leaving Cannes, Nice or Monaco for a trade show in Paris? We arrange the "
   "transfer to Nice airport, then the meet-and-greet at <a href=\"/en/paris-cdg-airport-private-transfer/\">Charles de Gaulle</a> or "
   "<a href=\"/en/paris-orly-airport-private-transfer/\">Orly</a> and the drive to the exhibition centre or your hotel. By TGV, the "
   "chauffeur meets you at <a href=\"/en/paris-gare-de-lyon-private-chauffeur/\">Gare de Lyon</a>.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("How long is the drive from Charles de Gaulle Airport to Paris Nord Villepinte?", "About 10 minutes by car via the A104, exit 2 “Parc des Expositions”, outside traffic jams. Allow around 30 minutes from central Paris."),
  ("Can the chauffeur drop me in front of my hall?", "Yes: give the hall or pavilion number when booking. The chauffeur drops you as close as possible, in the areas set aside by the exhibition centre."),
  ("Can we keep the chauffeur for the whole show day?", "Yes, with hourly hire: the chauffeur stays available between your meetings and you message them on WhatsApp when you come out."),
  ("How do I get between shows during Fashion Week?", "The easiest way is to keep the same chauffeur for the day: they drive you from one show to the next and your things stay in the car."),
  ("When should I book a chauffeur for a Paris trade show?", "As soon as your dates are known, especially for busy weeks such as Women’s Fashion Week in March or mid-June 2027 (Paris Air Show, VivaTech, Men’s Fashion Week)."),
  ("Who drives for a trade show or congress in Paris?", "A professional partner chauffeur chosen by Elite Prestige Services for Paris. You keep a single point of contact: we take the booking, follow the journey and issue the invoice, in your company’s name if needed."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-events-calendar/", "Paris events calendar"),
          ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris"), ("/en/paris-le-bourget-airport-transfer/", "Paris-Le Bourget Airport")],
 wa="Trade show or congress in Paris",
),
]
