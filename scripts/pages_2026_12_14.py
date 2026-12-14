# Pages Château de Versailles (nuit du 14/12/2026) : FR + EN. Priorité 1 (Paris).
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS.
# Sources vérifiées le 14/12/2026 :
# - en.versailles-tourisme.com (Getting to and around Versailles) : 25 à 35 min en voiture depuis Paris, 20 à 25 min depuis
#   La Défense ; Orly 35 à 50 min, Roissy-CDG 1 h à 1 h 30 en voiture.
# - interieur.gouv.fr (fermeture du tunnel de Saint-Cloud sur l'A13 pendant 9 mois) : du 16 novembre 2026 à fin août 2027,
#   sens Paris-province (tube nord) fermé ; tube sud (province-Paris) ouvert pendant la majeure partie du chantier ;
#   déviations par la RD910 puis la RN118 (A86, RN12…), ou par la RN13 puis l'A14.
# - en.chateauversailles.fr (practical information) : château et Trianon fermés le lundi, et les 25/12, 1/01, 1/05 ;
#   château 9 h-17 h 30 (basse saison) / 9 h-18 h 30 (haute saison) ; Trianon à partir de 12 h ; jardins ouverts tous les jours ;
#   parking voitures et autocars place d'Armes ; personnes handicapées : stationnement ou dépose gratuits dans la cour
#   d'Honneur près de l'entrée B sur justificatif.
# - en.chateauversailles.fr (musical fountain shows) : Grandes Eaux musicales les week-ends de fin mars à fin octobre,
#   Jardins musicaux du mardi au vendredi, Grandes Eaux nocturnes le samedi soir de mi-juin à mi-septembre.

import runpy, os
_base = runpy.run_path(os.path.join(os.path.dirname(__file__), "pages_2026_12_05c.py"))
VEH_FR, VEH_EN, WHO_FR, WHO_EN = _base["VEH_FR"], _base["VEH_EN"], _base["WHO_FR"], _base["WHO_EN"]

PAGES = [
dict(
 slug="chauffeur-prive-versailles", lang="fr", alt="en/versailles-palace-private-chauffeur", paris=True,
 title="Chauffeur privé Château de Versailles depuis Paris | EPS",
 desc="Chauffeur privé pour le château de Versailles depuis Paris, Orly, Roissy ou une gare : dépose place d’Armes, attente et retour à l’heure choisie.",
 eyebrow="Chauffeur privé · Château de Versailles",
 h1="Chauffeur privé pour le château de Versailles",
 intro=("Le château de Versailles se trouve à une vingtaine de kilomètres au sud-ouest de Paris. En train, il faut rejoindre une gare de "
        "Versailles puis finir à pied ; en voiture privée, le chauffeur vous prend à votre hôtel, à l’aéroport ou à la gare et vous dépose "
        "devant les grilles du château, place d’Armes. Il revient vous chercher à l’heure convenue, après le château, les jardins ou le "
        "domaine de Trianon, pour vous ramener à Paris ou vous conduire à votre prochaine étape."),
 cta="Réserver mon chauffeur pour Versailles",
 sections=[
  ("Combien de temps depuis Paris ?", "<p>Hors heures de pointe, comptez en général 25 à 35 minutes de route entre le centre de Paris et "
   "Versailles, et 20 à 25 minutes depuis La Défense. Le matin en semaine, les accès à l’ouest de Paris sont chargés : nous fixons l’heure "
   "de départ pour que vous soyez devant le château à l’ouverture, avant l’arrivée des groupes, plutôt que dans les bouchons.</p>"),
  ("Tunnel de Saint-Cloud (A13) fermé vers Versailles jusqu’à fin août 2027", "<p>Depuis le 16 novembre 2026 et jusqu’à fin août "
   "2027, le tunnel de Saint-Cloud est fermé sur l’A13 dans le sens Paris-province, c’est-à-dire dans le sens Paris → Versailles. Les "
   "déviations officielles passent par la RD910 puis la RN118, ou par la RN13 puis l’A14, et ces axes saturent plus vite qu’avant. Le "
   "chauffeur choisit l’itinéraire selon la circulation du moment et prévoit une marge à l’aller ; le sens Versailles → Paris reste ouvert "
   "pendant la plus grande partie du chantier.</p>"),
  ("Depuis Orly, Roissy-CDG ou une gare parisienne", "<p>Vous atterrissez et voulez visiter Versailles avant de rejoindre votre hôtel ? "
   "Par la route, comptez environ 35 à 50 minutes depuis Orly et 1 h à 1 h 30 depuis Roissy-Charles-de-Gaulle. Le chauffeur suit votre vol, "
   "vous accueille dans le hall avec une pancarte à votre nom et garde les bagages dans le véhicule pendant la visite. Même principe à "
   "l’arrivée d’un TGV à la <a href=\"/chauffeur-gare-de-lyon-paris/\">Gare de Lyon</a> ou d’un Eurostar à la "
   "<a href=\"/chauffeur-gare-du-nord-paris/\">Gare du Nord</a> (voir aussi <a href=\"/transfert-aeroport-orly-paris/\">transfert Orly – "
   "Paris</a> et <a href=\"/transfert-aeroport-cdg-paris/\">transfert CDG – Paris</a>).</p>"),
  ("Horaires du château : à vérifier avant de partir", "<p>Le château et le domaine de Trianon sont fermés le lundi, ainsi que le 25 "
   "décembre, le 1er janvier et le 1er mai. Le château ouvre à 9 h et ferme à 17 h 30 en basse saison, 18 h 30 en haute saison ; le "
   "domaine de Trianon n’ouvre qu’à 12 h. Les jardins sont ouverts tous les jours. Réservez votre créneau d’entrée à l’avance : nous "
   "calons l’heure de prise en charge sur ce créneau.</p>"),
  ("Dépose place d’Armes et retour à l’heure que vous choisissez", "<p>Le chauffeur vous dépose place d’Armes, face aux grilles du "
   "château, où se trouvent aussi les parkings voitures et autocars. Pendant la visite, il reste disponible : un message WhatsApp suffit "
   "pour avancer ou retarder le retour. Les visiteurs en situation de handicap peuvent, sur justificatif, être déposés gratuitement dans la "
   "cour d’Honneur, près de l’entrée B : signalez-le à la réservation pour que le chauffeur s’y présente.</p>"),
  ("Jardins, Trianon et Grandes Eaux", "<p>Le domaine est immense : entre le château, le Grand Canal, les Trianon et le Hameau de la "
   "Reine, une visite complète prend facilement la journée. De fin mars à fin octobre, les Grandes Eaux musicales animent les bassins le "
   "week-end, et les Jardins musicaux du mardi au vendredi ; de mi-juin à mi-septembre, les Grandes Eaux nocturnes ont lieu le samedi soir. "
   "Pour un soir de Grandes Eaux nocturnes, le chauffeur vient vous rechercher à la sortie, à la fin du spectacle, pour le retour à "
   "Paris.</p>"),
  ("Une journée entière avec chauffeur", "<p>Pour enchaîner Versailles le matin et Paris l’après-midi, ou combiner Versailles et "
   "<a href=\"/chauffeur-disneyland-paris/\">Disneyland Paris</a> sur un séjour en famille, une mise à disposition à l’heure est souvent "
   "plus simple que des trajets séparés : le même chauffeur et le même véhicule restent avec vous toute la journée. La Mercedes Classe V "
   "accueille jusqu’à 7 passagers, et les sièges enfants sont fournis sur demande.</p>"),
  ("Venir de la Côte d’Azur", "<p>Vous partez de Cannes, de Nice ou de Monaco pour quelques jours à Paris ? Nous organisons le transfert "
   "jusqu’à l’aéroport de Nice, puis l’accueil à Orly ou à Roissy et la route vers Versailles ou votre hôtel. En TGV, les trains de la Côte "
   "d’Azur arrivent à la Gare de Lyon, où le chauffeur vous attend avec vos bagages.</p>"),
  ("Qui conduit à Paris ?", WHO_FR),
  ("Véhicules disponibles", VEH_FR),
 ],
 faq=[
  ("Combien de temps faut-il pour aller de Paris au château de Versailles en voiture ?", "En général 25 à 35 minutes depuis le centre de Paris hors heures de pointe ; prévoyez davantage à l’aller tant que le tunnel de Saint-Cloud est fermé vers Versailles (jusqu’à fin août 2027)."),
  ("Le château de Versailles est-il ouvert le lundi ?", "Non : le château et le domaine de Trianon sont fermés le lundi. Les jardins, eux, sont ouverts tous les jours."),
  ("Où le chauffeur nous dépose-t-il à Versailles ?", "Place d’Armes, face aux grilles du château. Sur justificatif, une personne en situation de handicap peut être déposée dans la cour d’Honneur, près de l’entrée B."),
  ("Le chauffeur peut-il attendre pendant la visite ?", "Oui, avec une mise à disposition à l’heure : il reste sur place ou à proximité et vous prévenez par WhatsApp quand vous sortez."),
  ("Peut-on aller directement de l’aéroport d’Orly à Versailles ?", "Oui, comptez environ 35 à 50 minutes de route. Les bagages restent dans le véhicule pendant la visite."),
  ("Qui conduit le véhicule pour une visite de Versailles ?", "Un chauffeur partenaire professionnel sélectionné par Elite Prestige Services ; la réservation, le suivi et la facture restent chez nous."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé Paris"), ("/transfert-aeroport-orly-paris/", "Orly – Paris"),
          ("/chauffeur-disneyland-paris/", "Disneyland Paris"), ("/chauffeur-gare-de-lyon-paris/", "Gare de Lyon Paris")],
 wa="Château de Versailles",
),
dict(
 slug="en/versailles-palace-private-chauffeur", lang="en", alt="chauffeur-prive-versailles", paris=True,
 title="Palace of Versailles private chauffeur from Paris | EPS",
 desc="Private chauffeur to the Palace of Versailles from Paris, Orly, CDG or a station: drop-off at Place d’Armes, waiting and return at your chosen time.",
 eyebrow="Private chauffeur · Palace of Versailles",
 h1="Private chauffeur to the Palace of Versailles",
 intro=("The Palace of Versailles lies about twenty kilometres south-west of Paris. By train you have to reach one of the Versailles "
        "stations and walk the rest; with a private car, the chauffeur collects you from your hotel, the airport or the station and drops you "
        "at the palace gates on Place d’Armes. They come back for you at the agreed time, after the palace, the gardens or the Trianon estate, "
        "to drive you back to Paris or on to your next stop."),
 cta="Book my Versailles chauffeur", cta_href="/?lang=en#reservation",
 sections=[
  ("How long is the drive from Paris?", "<p>Outside rush hour, allow 25 to 35 minutes between central Paris and Versailles, and 20 to 25 "
   "minutes from La Défense. On weekday mornings the roads west of Paris are busy, so we set the departure time to get you to the palace "
   "for opening, ahead of the tour groups, rather than stuck in traffic.</p>"),
  ("Saint-Cloud tunnel (A13) closed towards Versailles until late August 2027", "<p>From 16 November 2026 until the end of August 2027, "
   "the Saint-Cloud tunnel on the A13 is closed in the Paris-to-provinces direction, which is the Paris → Versailles direction. Official "
   "diversions run via the RD910 then the RN118, or via the RN13 then the A14, and these routes fill up faster than before. The chauffeur "
   "picks the route according to live traffic and allows extra time on the way out; the Versailles → Paris direction stays open for most "
   "of the works.</p>"),
  ("From Orly, Charles de Gaulle or a Paris station", "<p>Landing and want to see Versailles before checking in? By road, allow about "
   "35 to 50 minutes from Orly and 1 h to 1 h 30 from Charles de Gaulle. The chauffeur tracks your flight, meets you in the arrivals hall "
   "with a name sign and keeps your luggage in the car during the visit. The same applies when you arrive by TGV at "
   "<a href=\"/en/paris-gare-de-lyon-private-chauffeur/\">Gare de Lyon</a> or by Eurostar at "
   "<a href=\"/en/paris-gare-du-nord-private-chauffeur/\">Gare du Nord</a> (see also "
   "<a href=\"/en/paris-orly-airport-private-transfer/\">Orly to Paris transfer</a> and "
   "<a href=\"/en/paris-cdg-airport-private-transfer/\">CDG to Paris transfer</a>).</p>"),
  ("Palace opening times: check before you go", "<p>The palace and the Trianon estate are closed on Mondays, as well as on 25 December, "
   "1 January and 1 May. The palace opens at 9:00 and closes at 17:30 in the low season and 18:30 in the high season; the Trianon estate "
   "only opens at noon. The gardens are open every day. Book your entry slot in advance and we will time the pick-up around it.</p>"),
  ("Drop-off at Place d’Armes and return when you choose", "<p>The chauffeur drops you on Place d’Armes, opposite the palace gates, where "
   "the car and coach parks are. During your visit they remain available: a WhatsApp message is enough to bring the return forward or push "
   "it back. Visitors with a disability can, on proof, be dropped off free of charge in the Main Courtyard near entrance B: mention it when "
   "booking so the chauffeur goes there.</p>"),
  ("Gardens, Trianon and the fountain shows", "<p>The estate is vast: between the palace, the Grand Canal, the Trianon palaces and the "
   "Queen’s Hamlet, a full visit easily takes the whole day. From late March to the end of October, the Musical Fountains Show brings the "
   "fountains to life at weekends, with the Musical Gardens from Tuesday to Friday; from mid-June to mid-September, the Night Fountains Show "
   "takes place on Saturday evenings. On a Night Fountains evening, the chauffeur collects you at the exit after the show for the drive "
   "back to Paris.</p>"),
  ("A full day with a chauffeur", "<p>To combine Versailles in the morning with Paris in the afternoon, or Versailles and "
   "<a href=\"/en/disneyland-paris-private-chauffeur/\">Disneyland Paris</a> on a family trip, hourly hire is often simpler than separate "
   "transfers: the same chauffeur and car stay with you all day. The Mercedes V-Class seats up to 7 passengers, and child seats are "
   "provided on request.</p>"),
  ("Coming from the French Riviera", "<p>Leaving Cannes, Nice or Monaco for a few days in Paris? We arrange the transfer to Nice airport, "
   "then the meet-and-greet at Orly or Charles de Gaulle and the drive to Versailles or your hotel. By TGV, trains from the Riviera arrive "
   "at Gare de Lyon, where the chauffeur meets you and takes care of your luggage.</p>"),
  ("Who drives in Paris?", WHO_EN),
  ("Vehicles", VEH_EN),
 ],
 faq=[
  ("How long does it take to drive from Paris to the Palace of Versailles?", "Usually 25 to 35 minutes from central Paris outside rush hour; allow more on the way out while the Saint-Cloud tunnel is closed towards Versailles (until late August 2027)."),
  ("Is the Palace of Versailles open on Mondays?", "No: the palace and the Trianon estate are closed on Mondays. The gardens are open every day."),
  ("Where does the chauffeur drop us at Versailles?", "On Place d’Armes, opposite the palace gates. On proof, a visitor with a disability can be dropped in the Main Courtyard near entrance B."),
  ("Can the chauffeur wait during the visit?", "Yes, with hourly hire: they stay on site or nearby and you message them on WhatsApp when you come out."),
  ("Can we go straight from Orly Airport to Versailles?", "Yes, allow about 35 to 50 minutes by road. Your luggage stays in the car during the visit."),
  ("Who drives the car for a Versailles visit?", "A professional partner chauffeur selected by Elite Prestige Services; booking, follow-up and invoicing stay with us."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-orly-airport-private-transfer/", "Orly to Paris"),
          ("/en/disneyland-paris-private-chauffeur/", "Disneyland Paris"), ("/en/paris-gare-de-lyon-private-chauffeur/", "Paris Gare de Lyon")],
 wa="Palace of Versailles",
),
]
