# Pages « mise à disposition avec chauffeur à Paris » (nuit du 16/12/2026) : FR + EN. Priorité 1 (Paris), dernier sujet de la liste.
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS. Aucun prix.
# Sources vérifiées le 16/12/2026 :
# - paris.fr (ZTL Paris Centre) et parisjetaime.com : zone à trafic limité depuis le 5/11/2024 (1er au 4e arr.), transit interdit,
#   dérogation de transit pour « Taxis et VTC ».
# - paris.fr (voie réservée du périphérique) : lundi-vendredi 7 h-10 h 30 et 16 h-20 h, ouverte aux VTC en course.
# - louvre.fr (horaires) : fermé le mardi, nocturnes mercredi et vendredi jusqu'à 21 h, créneau obligatoire du 19/12/2026 au 4/01/2027.
# - offi.fr (nocturnes) : musée d'Orsay, jeudi jusqu'à 21 h 45.
# - fondationmonetgiverny.com : Paris – Giverny env. 75 km par l'A13, 1 h 15 à 1 h 30 ; claudemonetgiverny.fr : saison 2026 du 1/04 au 1/11.
# - parisjetaime.com : Fontainebleau fermé le mardi, env. 65 km ; travelfrancebucketlist.com : Paris – Reims env. 1 h 30 par l'A4 ;
#   viamichelin.fr : Épernay à env. 30 min de Reims.

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-mise-a-disposition-paris", lang="fr", alt="en/paris-hourly-chauffeur-hire", paris=True,
 title="Mise à disposition avec chauffeur à Paris, à l’heure | EPS",
 desc="Chauffeur privé à disposition à Paris, à l’heure ou à la journée : rendez-vous, shopping, musées, soirées, Giverny ou Champagne. Devis avant de réserver.",
 eyebrow="Chauffeur privé · Mise à disposition à Paris",
 h1="Mise à disposition avec chauffeur à Paris, à l’heure ou à la journée",
 intro=("Trois rendez-vous dans trois arrondissements, une journée de shopping, une visite au musée puis un dîner : à Paris, commander une "
        "voiture à chaque étape fait perdre du temps. Avec la mise à disposition, le véhicule et le chauffeur vous sont réservés pour la "
        "durée choisie. Il vous attend pendant que vous êtes occupé, vos sacs restent à bord, et le programme peut évoluer en cours de route."),
 cta="Demander un chauffeur à disposition",
 sections=[
  ("Transfert ou mise à disposition : que choisir ?", "<p>Le transfert convient à un trajet simple, par exemple de l’aéroport à "
   "l’hôtel. La mise à disposition devient plus pratique dès que vous avez plusieurs arrêts ou que l’heure de fin est incertaine : une "
   "réunion qui déborde, un essayage, un déjeuner qui se prolonge. Vous réservez une durée, à partir de 2 heures, pour une demi-journée, "
   "une journée ou plusieurs jours de suite, et vous ne commandez qu’une seule fois.</p>"),
  ("Rendez-vous d’affaires dans Paris et à La Défense", "<p>Du quartier central des affaires à La Défense, une journée de "
   "rendez-vous tient souvent à quelques minutes près. Donnez-nous la liste des adresses, même provisoire : le chauffeur prépare l’ordre "
   "des trajets, tient compte des heures de pointe et vous retrouve à la sortie de chaque réunion. Vous passez vos appels au calme entre "
   "deux adresses. La facture peut être établie au nom de votre société. Pour un parc des expositions ou un congrès, voir notre page "
   "<a href=\"/chauffeur-salons-congres-paris/\">salons et congrès à Paris</a>.</p>"),
  ("Shopping et musées, sans porter vos achats", "<p>Avenue Montaigne, rue du Faubourg-Saint-Honoré, place Vendôme, Le Marais, "
   "Saint-Germain-des-Prés : le chauffeur vous dépose, patiente à proximité et garde vos achats dans le véhicule entre deux adresses. Pour les "
   "musées, quelques repères : le Louvre est fermé le mardi et reste ouvert jusqu’à 21 h le mercredi et le vendredi ; le musée d’Orsay "
   "ouvre en soirée le jeudi, jusqu’à 21 h 45. Pendant les fêtes, du 19 décembre 2026 au 4 janvier 2027, la réservation d’un créneau "
   "est obligatoire au Louvre : réservez votre billet avant de fixer l’heure du chauffeur.</p>"),
  ("Soirée à Paris : dîner, spectacle, retour à l’hôtel", "<p>Un opéra, un cabaret, un dîner en famille ou entre amis : à la "
   "sortie, tout le monde cherche une voiture au même moment. Avec un chauffeur réservé pour la soirée, vous convenez à l’avance d’un "
   "point de rendez-vous un peu à l’écart de la foule et vous envoyez un message WhatsApp quand vous sortez. Personne n’a à conduire ni "
   "à chercher une place, et le détour par les Champs-Élysées ou la tour Eiffel illuminée reste possible avant de rentrer.</p>"),
  ("Circuler dans Paris : ce que le chauffeur gère pour vous", "<p>Depuis le 5 novembre 2024, le centre de Paris (1er au 4e "
   "arrondissement, hors îles et certains axes) est une zone à trafic limité : on ne peut plus le traverser en voiture sans s’y arrêter. "
   "Les taxis et les VTC font partie des véhicules qui gardent ce droit de passage. Sur le périphérique, une voie est réservée du lundi au "
   "vendredi, de 7 h à 10 h 30 et de 16 h à 20 h, au covoiturage, aux taxis et aux VTC en course. Cela ne supprime pas les "
   "embouteillages, mais un chauffeur qui connaît ces règles choisit mieux son itinéraire qu’un visiteur au volant d’une voiture de "
   "location.</p>"),
  ("Une journée hors de Paris : Giverny, Fontainebleau, la Champagne", "<p>La mise à disposition permet aussi de quitter la ville "
   "sans dépendre des horaires de train :</p><ul>"
   "<li><strong>Giverny</strong>, la maison et les jardins de Claude Monet : environ 75 km par l’A13, 1 h 15 à 1 h 30 de route sans "
   "bouchon. Les jardins ferment l’hiver (saison 2026 : du 1er avril au 1er novembre) ; vérifiez les dates 2027 avant de "
   "réserver.</li>"
   "<li><strong>Fontainebleau</strong>, son château et sa forêt : environ 65 km au sud de Paris. Le château est fermé le mardi.</li>"
   "<li><strong>Reims et Épernay</strong>, pour la cathédrale et les maisons de champagne : environ 1 h 30 jusqu’à Reims par l’A4, puis "
   "une demi-heure jusqu’à Épernay. Après une dégustation, vous ne prenez pas le volant.</li>"
   "<li><strong>Versailles</strong> : voir notre page <a href=\"/chauffeur-prive-versailles/\">chauffeur pour le château de "
   "Versailles</a>.</li></ul>"),
  ("Dès votre arrivée à l’aéroport ou à la gare", "<p>La mise à disposition peut commencer à votre descente d’avion ou de train : "
   "accueil à <a href=\"/transfert-aeroport-cdg-paris/\">Roissy-CDG</a>, à <a href=\"/transfert-aeroport-orly-paris/\">Orly</a>, à la "
   "<a href=\"/chauffeur-gare-de-lyon-paris/\">Gare de Lyon</a> ou à la <a href=\"/chauffeur-gare-du-nord-paris/\">Gare du Nord</a>, "
   "bagages dans le coffre, puis premier rendez-vous sans passer par l’hôtel. C’est utile entre deux avions ou lorsque la chambre n’est "
   "prête que l’après-midi.</p>"),
  ("Préparer votre demande", "<p>Indiquez la date, l’heure et l’adresse de départ, la durée souhaitée, le nombre de passagers et "
   "les étapes prévues. Précisez aussi l’adresse de fin et vos bagages : ils comptent dans le choix du véhicule. Vous recevez un devis "
   "avant de confirmer. Si vous dépassez la durée réservée, prévenez le chauffeur dès que vous le savez ; la prolongation dépend de ses "
   "disponibilités. Pendant la <a href=\"/agenda-evenements-paris/\">Fashion Week et les grands salons</a>, réservez dès que vos dates "
   "sont fixées.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Quelle est la durée minimale d’une mise à disposition à Paris ?", "À partir de 2 heures. Vous pouvez aussi réserver une demi-journée, une journée entière ou plusieurs jours consécutifs."),
  ("Peut-on changer le programme en cours de journée ?", "Oui, dans la limite de la durée réservée et de la zone convenue. Un message WhatsApp au chauffeur suffit pour ajouter ou déplacer un arrêt ; une sortie hors de Paris doit être prévue dès la demande."),
  ("Puis-je laisser mes affaires dans le véhicule pendant un rendez-vous ?", "Vos bagages et vos achats peuvent rester à bord pendant que le chauffeur vous attend. Gardez sur vous vos papiers et vos objets de valeur."),
  ("Un VTC peut-il traverser la zone à trafic limité de Paris Centre ?", "Oui. La Ville de Paris range les taxis et les VTC parmi les véhicules autorisés à traverser la zone, alors que le transit y est interdit aux voitures particulières."),
  ("Peut-on aller à Giverny ou en Champagne et revenir dans la journée ?", "Oui. Comptez 1 h 15 à 1 h 30 de route pour Giverny et environ 1 h 30 pour Reims, dans chaque sens et hors embouteillages. Partez tôt et réservez vos visites à l’avance."),
  ("Combien de personnes peuvent voyager ensemble ?", "Jusqu’à 7 passagers dans le Business Van, jusqu’à 3 dans une berline. Pour un groupe plus important, nous pouvons prévoir plusieurs véhicules selon les disponibilités."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/chauffeur-prive-versailles/", "Château de Versailles"),
          ("/chauffeur-salons-congres-paris/", "Salons et congrès à Paris"),
          ("/location-voiture-avec-chauffeur-cote-dazur/", "Mise à disposition sur la Côte d’Azur")],
 wa="Mise à disposition à Paris",
),
dict(
 slug="en/paris-hourly-chauffeur-hire", lang="en", alt="chauffeur-mise-a-disposition-paris", paris=True,
 title="Hourly chauffeur hire in Paris, by the hour or day | EPS",
 desc="Private chauffeur in Paris by the hour or for the day: meetings, shopping, museums, evenings out, Giverny or Champagne. Quote before you book.",
 eyebrow="Private chauffeur · Hourly hire in Paris",
 h1="Hourly chauffeur hire in Paris, by the hour or for the day",
 intro=("Three meetings in three districts, a day of shopping, a museum followed by dinner: ordering a new car at every stop wastes time in "
        "Paris. With hourly hire, the car and chauffeur are yours for as long as you book. Your chauffeur waits while you are busy, your "
        "bags stay on board, and the plan can change along the way."),
 cta="Request an hourly chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("Transfer or hourly hire: which one do you need?", "<p>A transfer suits a simple journey, such as airport to hotel. Hourly hire "
   "makes more sense once you have several stops or no fixed finishing time: a meeting that overruns, a fitting, a long lunch. You book "
   "a block of time, from 2 hours up to a half day, a full day or several days in a row, and you only order once.</p>"),
  ("Business meetings in Paris and La Défense", "<p>Between the central business district and La Défense, a day of meetings often "
   "comes down to a few minutes. Send us your list of addresses, even a provisional one: the chauffeur plans the order of the stops, "
   "allows for rush hour and meets you outside each meeting. You can make your calls in peace between addresses, and the invoice can be "
   "issued to your company. For an exhibition centre or a congress, see our page on "
   "<a href=\"/en/paris-trade-show-chauffeur/\">Paris trade shows</a>.</p>"),
  ("Shopping and museums, without carrying your bags", "<p>Avenue Montaigne, rue du Faubourg-Saint-Honoré, Place Vendôme, the "
   "Marais, Saint-Germain-des-Prés: the chauffeur drops you off, waits nearby and keeps your purchases in the car between stops. A few "
   "pointers for museums: the Louvre is closed on Tuesdays and stays open until 9 pm on Wednesdays and Fridays; the Musée d’Orsay opens "
   "late on Thursdays, until 9.45 pm. Over the holidays, from 19 December 2026 to 4 January 2027, a booked time slot is compulsory at "
   "the Louvre, so get your ticket before you set the chauffeur’s pick-up time.</p>"),
  ("An evening out: dinner, a show, back to the hotel", "<p>An opera, a cabaret, dinner with family or friends: when it ends, "
   "everyone looks for a car at the same moment. With a chauffeur booked for the evening, you agree on a meeting point slightly away from "
   "the crowd and send a WhatsApp message as you leave. Nobody has to drive or look for a parking space, and there is still time to pass "
   "the Champs-Élysées or the illuminated Eiffel Tower on the way back.</p>"),
  ("Getting around Paris: what the chauffeur handles", "<p>Since 5 November 2024, central Paris (1st to 4th arrondissements, "
   "excluding the islands and some main roads) has been a limited traffic zone: cars may no longer cut through it without stopping there. "
   "Taxis and licensed private hire cars (VTC) are among the vehicles still allowed through. On the ring road, one lane is reserved on "
   "weekdays from 7 to 10.30 am and 4 to 8 pm for car sharing, taxis and VTCs carrying a client. Traffic jams do not disappear, but a "
   "chauffeur who knows these rules will pick a better route than a visitor in a rental car.</p>"),
  ("A day out of Paris: Giverny, Fontainebleau, Champagne", "<p>Hourly hire is also a way to leave the city without depending on "
   "train times:</p><ul>"
   "<li><strong>Giverny</strong>, Claude Monet’s house and gardens: about 75 km on the A13, 1 h 15 to 1 h 30 outside traffic. The "
   "gardens close in winter (2026 season: 1 April to 1 November); check the 2027 dates before booking.</li>"
   "<li><strong>Fontainebleau</strong>, its palace and forest: about 65 km south of Paris. The palace is closed on Tuesdays.</li>"
   "<li><strong>Reims and Épernay</strong>, for the cathedral and the champagne houses: about 1 h 30 to Reims on the A4, then half an "
   "hour to Épernay. After a tasting, you are not the one driving.</li>"
   "<li><strong>Versailles</strong>: see our <a href=\"/en/versailles-palace-private-chauffeur/\">Palace of Versailles chauffeur</a> "
   "page.</li></ul>"),
  ("Starting from the airport or the station", "<p>Your hire can begin as you step off the plane or train: we meet you at "
   "<a href=\"/en/paris-cdg-airport-private-transfer/\">Charles de Gaulle</a>, <a href=\"/en/paris-orly-airport-private-transfer/\">Orly</a>, "
   "<a href=\"/en/paris-gare-de-lyon-private-chauffeur/\">Gare de Lyon</a> or "
   "<a href=\"/en/paris-gare-du-nord-private-chauffeur/\">Gare du Nord</a>, load the luggage and drive to your first appointment without "
   "stopping at the hotel. This helps on a layover, or when your room is only ready in the afternoon.</p>"),
  ("What to include in your request", "<p>Tell us the date, the starting time and address, how long you need the car, the number of "
   "passengers and the planned stops. Add the final address and your luggage, as both affect the choice of vehicle. You receive a quote "
   "before confirming. If you are going to run over the booked time, let the chauffeur know as early as you can; an extension depends on "
   "availability. During <a href=\"/en/paris-events-calendar/\">Fashion Week and the major trade shows</a>, book as soon as your dates are "
   "set.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("What is the minimum booking for an hourly chauffeur in Paris?", "From 2 hours. You can also book a half day, a full day or several days in a row."),
  ("Can I change the plan during the day?", "Yes, within the time booked and the agreed area. A WhatsApp message to the chauffeur is enough to add or move a stop; a trip outside Paris should be mentioned when you first ask."),
  ("Can I leave my things in the car during a meeting?", "Luggage and shopping can stay on board while the chauffeur waits for you. Keep your documents and valuables with you."),
  ("Can a private hire car drive through the Paris limited traffic zone?", "Yes. The City of Paris lists taxis and VTCs among the vehicles allowed to cross the zone, while through traffic is banned for private cars."),
  ("Can we visit Giverny or Champagne and be back the same day?", "Yes. Allow 1 h 15 to 1 h 30 to Giverny and about 1 h 30 to Reims, each way and outside traffic jams. Leave early and book your visits in advance."),
  ("How many people can travel together?", "Up to 7 passengers in the Business Van and up to 3 in a sedan. For a larger group we can arrange several vehicles, subject to availability."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/versailles-palace-private-chauffeur/", "Palace of Versailles"),
          ("/en/paris-trade-show-chauffeur/", "Paris trade shows"), ("/en/disneyland-paris-private-chauffeur/", "Disneyland Paris")],
 wa="Hourly hire in Paris",
),
]
