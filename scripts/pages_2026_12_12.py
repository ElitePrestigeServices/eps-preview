# Pages Paris Gare du Nord (nuit du 12/12/2026) : FR + EN. Priorité 1 (Paris).
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS.
# Sources vérifiées le 12/12/2026 :
# - seat61.com/stations/paris-gare-du-nord.htm : Hall 1 voies 1 à 19, Hall 2 (balcon, terminal Eurostar Londres au 1er étage,
#   escalator face à la voie 17), Hall 3 (voies 20-21 et 30-36), Hall 4 (RER) ; Eurostar Londres voies 3 à 6 ;
#   consigne au sous-sol face à la voie 3 (guichets, bagages passés aux rayons X) ; salon Grand Voyageur face à la voie 14.
# - garesetconnexions.sncf (gare du Nord prête pour les JO 2024) : parvis principal rue de Dunkerque piétonnisé et végétalisé,
#   nouvelle sortie et parvis à l'est, cour des taxis à l'ouest réorganisée (dépose en sous-sol, reprise rue de Maubeuge),
#   parking souterrain restructuré, 720 000 voyageurs par jour.
# - help.eurostar.com : contrôles fermés 30 min avant le départ (Standard/Plus), 15 min (Premier) pour Londres ;
#   prévoir le temps des contrôles de sûreté et de frontière, dont l'enregistrement EES.
# - sncf-voyageurs.com (Eurostar) : Paris–Londres 2 h 17, Paris–Bruxelles 1 h 22 env., Paris–Amsterdam 3 h 20 env.

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-gare-du-nord-paris", lang="fr", alt="en/paris-gare-du-nord-private-chauffeur",
 title="Chauffeur privé Gare du Nord Paris : accueil Eurostar | EPS",
 desc="Chauffeur privé à la Gare du Nord : accueil à votre nom à l’arrivée de l’Eurostar de Londres, Bruxelles ou Amsterdam, bagages, hôtel ou aéroport.",
 eyebrow="Chauffeur privé · Paris Gare du Nord",
 h1="Chauffeur privé à la Gare du Nord, Paris",
 intro=("La Gare du Nord est la gare des voyageurs internationaux : Eurostar de Londres, de Bruxelles, d’Amsterdam et de Cologne, TGV de "
        "Lille et du nord de la France, RER vers Roissy. Avec quelque 720 000 voyageurs par jour, c’est aussi l’une des gares les plus "
        "chargées d’Europe. Un chauffeur privé vous attend à la descente du train avec votre nom, prend vos bagages et vous conduit "
        "directement à votre hôtel, à l’aéroport ou à votre rendez-vous, sans file de taxis ni correspondance."),
 cta="Réserver mon chauffeur Gare du Nord",
 sections=[
  ("Où le chauffeur vous attend-il ?", "<p>La gare est organisée en plusieurs halls : le <strong>Hall 1</strong>, la grande halle des "
   "voies 1 à 19 ; le <strong>Hall 2</strong>, un balcon à l’étage qui abrite le terminal Eurostar pour Londres ; le <strong>Hall 3</strong>, "
   "à l’est (voies 20-21 et 30 à 36) ; et le <strong>Hall 4</strong>, en sous-sol, pour le RER. Les Eurostar de Londres arrivent en général "
   "voies 3 à 6 et les voyageurs sortent directement dans le hall principal. Grâce à votre numéro de train, le chauffeur vous attend en tête "
   "de quai ou à un point de rendez-vous convenu à l’avance, puis vous accompagne jusqu’au véhicule.</p>"),
  ("Un parvis piéton : pourquoi c’est plus simple avec un chauffeur", "<p>Les abords de la gare ont été réaménagés avant les Jeux de 2024 : "
   "le parvis principal, rue de Dunkerque, est devenu piéton et végétalisé, la circulation y est réduite à une voie, et la cour des taxis, côté "
   "ouest, a été réorganisée (reprise des taxis rue de Maubeuge). Résultat : on ne s’arrête plus devant la façade. Le chauffeur connaît les "
   "accès, gare le véhicule à proximité selon l’heure et la circulation, et vous y guide avec vos valises, au lieu de vous laisser chercher "
   "votre voiture dans la foule.</p>"),
  ("Arriver de Londres, Bruxelles ou Amsterdam", "<p>L’Eurostar relie Londres St Pancras à Paris en environ 2 h 17, Bruxelles en 1 h 22 "
   "environ et Amsterdam en 3 h 20 environ. Les voyageurs d’affaires enchaînent souvent avec un rendez-vous, un salon ou un vol : le chauffeur "
   "suit l’arrivée réelle du train et adapte la prise en charge en cas de retard. Pour les familles et les groupes, la Mercedes Classe V "
   "accueille jusqu’à 7 passagers avec leurs bagages.</p>"),
  ("Prendre l’Eurostar pour Londres sans courir", "<p>Au départ, l’enregistrement pour Londres se fait au premier étage, dans le terminal "
   "Eurostar, accessible par l’escalator situé face à la voie 17. Les contrôles ferment 30 minutes avant le départ (15 minutes en Business "
   "Premier), et il faut compter avec la sûreté et les contrôles aux frontières, dont l’enregistrement au nouveau système européen "
   "d’entrée-sortie (EES) quand il s’applique. Nous fixons donc l’heure de prise en charge en fonction de l’heure indiquée sur votre billet "
   "et de la circulation, pour que vous arriviez avec de la marge.</p>"),
  ("Bagages, consigne et salons", "<p>La consigne se trouve au sous-sol, par les escalators face à la voie 3 : ce sont des guichets, et "
   "les bagages passent aux rayons X. Le salon Grand Voyageur de la SNCF est situé face à la voie 14, et le salon affaires d’Eurostar se trouve "
   "dans le terminal de départ pour Londres. Le chauffeur vous aide à porter vos valises jusqu’au hall de départ.</p>"),
  ("Où aller depuis la Gare du Nord ?", "<p>Hôtel dans le centre de Paris, bureaux de La Défense, Disneyland Paris en famille ou "
   "correspondance aérienne : le chauffeur vous conduit vers Roissy-Charles-de-Gaulle (voir <a href=\"/transfert-aeroport-cdg-paris/\">transfert "
   "CDG – Paris</a>), Orly (voir <a href=\"/transfert-aeroport-orly-paris/\">transfert Orly – Paris</a>) ou l’aéroport d’affaires du Bourget "
   "(voir <a href=\"/transfert-aeroport-le-bourget-paris/\">transfert Le Bourget – Paris</a>). Vous continuez vers la Côte d’Azur en TGV ? "
   "Les trains pour Nice et Cannes partent de la <a href=\"/chauffeur-gare-de-lyon-paris/\">Gare de Lyon</a> : le chauffeur fait la liaison "
   "entre les deux gares avec vos bagages.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Le chauffeur peut-il m’attendre à la sortie de l’Eurostar de Londres ?", "Oui : il vous attend à l’arrivée de votre train avec une pancarte à votre nom et suit l’heure réelle d’arrivée grâce au numéro de train."),
  ("Combien de temps avant l’Eurostar pour Londres faut-il arriver à la Gare du Nord ?", "Suivez l’heure indiquée sur votre billet : les contrôles ferment 30 minutes avant le départ (15 minutes en Business Premier). Nous prévoyons la marge nécessaire pour la circulation."),
  ("Peut-on être déposé devant l’entrée principale de la gare ?", "Le parvis principal, rue de Dunkerque, est désormais piéton. Le chauffeur stationne à proximité et vous accompagne à pied jusqu’au hall avec vos bagages."),
  ("Pouvez-vous faire la liaison entre la Gare du Nord et la Gare de Lyon ?", "Oui, c’est un trajet fréquent pour les voyageurs qui arrivent de Londres ou de Bruxelles et continuent en TGV vers Nice ou Cannes."),
  ("Qui assure les courses à Paris ?", "Des chauffeurs partenaires professionnels sélectionnés par Elite Prestige Services ; vous gardez un seul interlocuteur, de la réservation à la facture."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/chauffeur-gare-de-lyon-paris/", "Gare de Lyon Paris"),
          ("/transfert-aeroport-cdg-paris/", "CDG – Paris"), ("/transfert-aeroport-orly-paris/", "Orly – Paris")],
 wa="Gare du Nord Paris",
),
dict(
 slug="en/paris-gare-du-nord-private-chauffeur", lang="en", alt="chauffeur-gare-du-nord-paris",
 title="Paris Gare du Nord private chauffeur: Eurostar meet & greet | EPS",
 desc="Private chauffeur at Paris Gare du Nord: name-sign welcome off the Eurostar from London, Brussels or Amsterdam, luggage help, hotel or airport.",
 eyebrow="Private chauffeur · Paris Gare du Nord",
 h1="Private chauffeur at Paris Gare du Nord",
 intro=("Gare du Nord is the station for international travellers: Eurostar from London, Brussels, Amsterdam and Cologne, TGV trains from "
        "Lille and northern France, and the RER to Charles de Gaulle. With around 720,000 passengers a day, it is also one of the busiest "
        "stations in Europe. A private chauffeur meets you off the train with your name, takes your luggage and drives you straight to your "
        "hotel, the airport or your meeting, with no taxi queue and no change of train."),
 cta="Book my Gare du Nord chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("Where does the chauffeur meet you?", "<p>The station is split into several halls: <strong>Hall 1</strong>, the main train shed with "
   "platforms 1 to 19; <strong>Hall 2</strong>, an upstairs balcony housing the Eurostar terminal for London; <strong>Hall 3</strong>, on the "
   "east side (platforms 20-21 and 30 to 36); and <strong>Hall 4</strong>, downstairs, for the RER. Eurostar trains from London usually arrive "
   "at platforms 3 to 6, and passengers walk straight out onto the main concourse. With your train number, the chauffeur waits at the head of "
   "the platform or at a meeting point agreed in advance, then walks you to the car.</p>"),
  ("A pedestrian forecourt: why a chauffeur makes it easier", "<p>The area around the station was redesigned before the 2024 Games: the main "
   "forecourt on rue de Dunkerque is now pedestrianised and planted, traffic is down to a single lane, and the taxi court on the west side has "
   "been reorganised (taxi pick-up on rue de Maubeuge). In short, cars no longer pull up in front of the façade. Your chauffeur knows the "
   "access points, parks close by depending on the time and traffic, and guides you there with your suitcases instead of leaving you to look "
   "for a car in the crowd.</p>"),
  ("Arriving from London, Brussels or Amsterdam", "<p>Eurostar links London St Pancras to Paris in about 2 h 17, Brussels in about 1 h 22 "
   "and Amsterdam in about 3 h 20. Business travellers often go straight on to a meeting, a trade show or a flight: the chauffeur follows the "
   "train's actual arrival and adjusts the pick-up if it runs late. For families and groups, the Mercedes V-Class seats up to 7 passengers with "
   "their luggage.</p>"),
  ("Catching the Eurostar to London without rushing", "<p>For departures to London, check-in is on the first floor in the Eurostar terminal, "
   "reached by the escalator opposite platform 17. Ticket checks close 30 minutes before departure (15 minutes for Business Premier), and you "
   "also need time for security and border controls, including registration in the new EU Entry/Exit System (EES) where it applies. We set the "
   "pick-up time from the arrival time shown on your ticket and the traffic, so you arrive with time to spare.</p>"),
  ("Luggage, left-luggage and lounges", "<p>Left luggage is downstairs, via the escalators opposite platform 3: it is a staffed desk and bags "
   "are X-rayed. The SNCF Grand Voyageur lounge is opposite platform 14, and the Eurostar business lounge is inside the London departures "
   "terminal. The chauffeur helps carry your bags into the departure hall.</p>"),
  ("Where to from Gare du Nord?", "<p>A hotel in central Paris, offices at La Défense, Disneyland Paris with the family or a connecting "
   "flight: the chauffeur takes you to Charles de Gaulle (see <a href=\"/en/paris-cdg-airport-private-transfer/\">CDG to Paris transfer</a>), "
   "Orly (see <a href=\"/en/paris-orly-airport-private-transfer/\">Orly to Paris transfer</a>) or Le Bourget business airport (see "
   "<a href=\"/en/paris-le-bourget-airport-transfer/\">Le Bourget transfer</a>). Heading on to the French Riviera by TGV? Trains to Nice and "
   "Cannes leave from <a href=\"/en/paris-gare-de-lyon-private-chauffeur/\">Gare de Lyon</a>: the chauffeur handles the transfer between the "
   "two stations, luggage included.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("Can the chauffeur meet me off the Eurostar from London?", "Yes: they wait at your train's arrival with a name sign and track the real arrival time using your train number."),
  ("How early should I get to Gare du Nord for the Eurostar to London?", "Follow the time shown on your ticket: checks close 30 minutes before departure (15 minutes for Business Premier). We build in extra time for traffic."),
  ("Can I be dropped right outside the main entrance?", "The main forecourt on rue de Dunkerque is now pedestrian-only. The chauffeur parks nearby and walks you to the hall with your luggage."),
  ("Can you take me from Gare du Nord to Gare de Lyon?", "Yes, it is a frequent ride for travellers arriving from London or Brussels and continuing by TGV to Nice or Cannes."),
  ("Who carries out rides in Paris?", "Professional partner chauffeurs selected by Elite Prestige Services; you keep a single point of contact from booking to invoice."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-gare-de-lyon-private-chauffeur/", "Paris Gare de Lyon"),
          ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris"), ("/en/paris-orly-airport-private-transfer/", "Orly to Paris")],
 wa="Paris Gare du Nord",
),
]
