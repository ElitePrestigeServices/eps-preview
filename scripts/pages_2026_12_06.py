# Agenda des grands événements à Paris 2027 (06/12/2026), FR + EN.
# Dates relevées en décembre 2026 sur les sites officiels ou l'office de tourisme (FHCM, Maison&Objet, VivaTech,
# Paris je t'aime / France.fr pour Roland-Garros, le Salon de l'Agriculture et le Salon du Bourget).
# Courses à Paris assurées par des chauffeurs partenaires sélectionnés par EPS. Aucun prix.

def ev(when, name, text):
    return f'<p><strong>{when} · {name}</strong><br>{text}</p>'

JAN_FR = (ev("14 – 18 janvier 2027", "Maison&Objet", "Salon de la décoration et du design au parc des expositions Paris Nord Villepinte, à une quinzaine de minutes de l’aéroport Charles-de-Gaulle : transferts CDG, hôtels de Roissy et Paris centre.")
          + ev("19 – 24 janvier 2027", "Paris Fashion Week Homme (automne-hiver 2027-2028)", "Défilés dans tout Paris, souvent plusieurs dans la même journée : la mise à disposition évite de chercher un taxi entre deux shows.")
          + ev("25 – 28 janvier 2027", "Haute Couture (printemps-été 2027)", "Semaine courte et très demandée, avec une clientèle internationale qui arrive à CDG ou au Bourget."))
FEB_FR = (ev("27 février – 7 mars 2027", "Salon international de l’Agriculture", "Neuf jours à Paris Expo Porte de Versailles (15e). Accès en voiture plus lent aux heures d’ouverture : prévoyez de la marge.")
          + ev("1er – 9 mars 2027", "Paris Fashion Week Femme (automne-hiver 2027-2028)", "La semaine la plus chargée de l’année pour les chauffeurs à Paris : réservez dès que vos dates sont connues."))
SPRING_FR = ev("17 mai – 6 juin 2027", "Roland-Garros", "Stade Roland-Garros, porte d’Auteuil (16e). Le chauffeur vous dépose au plus près et vous récupère après le dernier match, sans chercher de taxi à la sortie.")
JUNE_FR = (ev("14 – 20 juin 2027", "Salon du Bourget", "Le salon international de l’aéronautique et de l’espace n’a lieu qu’une année sur deux : 2027 en est une. Forte demande entre les hôtels parisiens, l’aéroport de Paris-Le Bourget et CDG.")
           + ev("16 – 19 juin 2027", "VivaTech", "Le grand salon des start-up et de la tech, à Paris Expo Porte de Versailles.")
           + ev("22 – 27 juin 2027", "Paris Fashion Week Homme (printemps-été 2028)", "Même rythme qu’en janvier, avec la chaleur en plus : la climatisation du véhicule et l’eau à bord comptent.")
           + "<p>Mi-juin 2027 cumule le Salon du Bourget, VivaTech et la Fashion Week Homme : c’est la semaine où il faut réserver le plus tôt.</p>")
LATER_FR = (ev("5 – 8 juillet 2027", "Haute Couture (automne-hiver 2027-2028)", "Défilés et dîners en soirée : mise à disposition conseillée.")
            + ev("27 septembre – 5 octobre 2027", "Paris Fashion Week Femme (printemps-été 2028)", "Neuf jours de défilés dans Paris : prévoyez votre chauffeur dès l’été."))

JAN_EN = (ev("14 – 18 January 2027", "Maison&Objet", "Interior design fair at the Paris Nord Villepinte exhibition centre, about fifteen minutes from Charles de Gaulle airport: CDG transfers, Roissy hotels and central Paris.")
          + ev("19 – 24 January 2027", "Paris Fashion Week Men’s (Fall/Winter 2027-2028)", "Shows all over Paris, often several the same day: hourly hire saves you looking for a taxi between shows.")
          + ev("25 – 28 January 2027", "Haute Couture (Spring/Summer 2027)", "A short, very busy week with international guests landing at CDG or Le Bourget."))
FEB_EN = (ev("27 February – 7 March 2027", "International Agricultural Show", "Nine days at Paris Expo Porte de Versailles (15th arrondissement). Traffic is slower around opening hours: allow extra time.")
          + ev("1 – 9 March 2027", "Paris Fashion Week Women’s (Fall/Winter 2027-2028)", "The busiest week of the year for chauffeurs in Paris: book as soon as your dates are set."))
SPRING_EN = ev("17 May – 6 June 2027", "Roland-Garros (French Open)", "Stade Roland-Garros, Porte d’Auteuil (16th). Your chauffeur drops you as close as possible and picks you up after the last match, with no taxi queue.")
JUNE_EN = (ev("14 – 20 June 2027", "Paris Air Show (Le Bourget)", "The international aerospace show only takes place every other year, and 2027 is one of them. High demand between Paris hotels, Paris-Le Bourget airport and CDG.")
           + ev("16 – 19 June 2027", "VivaTech", "Europe’s big startup and tech event, at Paris Expo Porte de Versailles.")
           + ev("22 – 27 June 2027", "Paris Fashion Week Men’s (Spring/Summer 2028)", "Same pace as in January, with summer heat: air conditioning and water on board matter.")
           + "<p>Mid-June 2027 combines the Paris Air Show, VivaTech and Men’s Fashion Week: the week to book earliest.</p>")
LATER_EN = (ev("5 – 8 July 2027", "Haute Couture (Fall/Winter 2027-2028)", "Shows and evening dinners: hourly hire recommended.")
            + ev("27 September – 5 October 2027", "Paris Fashion Week Women’s (Spring/Summer 2028)", "Nine days of shows across Paris: arrange your chauffeur over the summer."))

WHO_FR = ("<p>À Paris, vos trajets sont assurés par des chauffeurs partenaires sélectionnés par Elite Prestige Services : chauffeurs VTC "
          "professionnels, documents vérifiés, véhicules haut de gamme. Un seul interlocuteur, nous, de la réservation à la facture. "
          "Pendant ces semaines, réservez le plus tôt possible : les chauffeurs disponibles partent vite.</p>")
WHO_EN = ("<p>In Paris, your rides are carried out by partner chauffeurs selected by Elite Prestige Services: licensed professionals, "
          "documents checked, premium vehicles. One point of contact, us, from booking to invoice. During these weeks, book as early "
          "as possible: available chauffeurs go fast.</p>")
NOTE_FR = "<p>Dates relevées en décembre 2026 auprès des organisateurs. Elles peuvent changer : vérifiez le calendrier officiel de chaque événement.</p>"
NOTE_EN = "<p>Dates checked in December 2026 with the organisers. They may change: check each event’s official calendar.</p>"

PAGES = [
dict(
 slug="agenda-evenements-paris", lang="fr", alt="en/paris-events-calendar",
 title="Agenda des grands événements à Paris en 2027 | EPS",
 desc="Fashion Week, Salon du Bourget, Roland-Garros, VivaTech, Salon de l’Agriculture : les dates 2027 à Paris et votre chauffeur privé.",
 eyebrow="Agenda · Paris 2027",
 h1="Les grands événements à Paris en 2027",
 intro=("Salons, défilés et tournois font exploser la demande de chauffeurs à Paris. Voici les grands rendez-vous de 2027 et "
        "leurs dates, pour réserver votre <a href=\"/chauffeur-prive-paris/\">chauffeur privé à Paris</a> à temps : "
        "transferts <a href=\"/transfert-aeroport-cdg-paris/\">CDG</a>, <a href=\"/transfert-aeroport-orly-paris/\">Orly</a> "
        "et Le Bourget, hôtels, mise à disposition."),
 cta="Réserver mon chauffeur à Paris",
 sections=[
  ("Janvier : Maison&Objet et la Fashion Week Homme", JAN_FR),
  ("Fin février et mars : Salon de l’Agriculture et Fashion Week Femme", FEB_FR),
  ("Mai et juin : Roland-Garros", SPRING_FR),
  ("Juin : Salon du Bourget, VivaTech et Fashion Week Homme", JUNE_FR),
  ("Juillet et automne : Haute Couture et Fashion Week Femme", LATER_FR),
  ("Qui conduit à Paris ?", WHO_FR + NOTE_FR),
 ],
 faq=[
  ("Quand réserver un chauffeur pour la Fashion Week ?", "Dès que vos dates sont connues : la semaine Femme de mars est la plus chargée de l’année."),
  ("Le Salon du Bourget a-t-il lieu tous les ans ?", "Non, une année sur deux : la prochaine édition se tient du 14 au 20 juin 2027."),
  ("Peut-on garder le chauffeur toute la journée ?", "Oui, la mise à disposition sur devis vous laisse le véhicule et le chauffeur entre vos rendez-vous."),
  ("Venez-vous chercher les invités à l’aéroport du Bourget ?", "Oui, ainsi qu’à Charles-de-Gaulle et à Orly, avec suivi du vol."),
 ],
 related=[("/chauffeur-prive-paris/", "Chauffeur privé à Paris"), ("/transfert-aeroport-cdg-paris/", "Transfert CDG – Paris"),
          ("/transfert-aeroport-orly-paris/", "Transfert Orly – Paris"), ("/agenda-evenements-cote-dazur/", "Agenda de la Côte d’Azur")],
 wa="Chauffeur pour un événement à Paris",
),
dict(
 slug="en/paris-events-calendar", lang="en", alt="agenda-evenements-paris",
 title="Major events in Paris in 2027: dates and chauffeur | EPS",
 desc="Paris Fashion Week, Paris Air Show, Roland-Garros, VivaTech and the Agricultural Show: 2027 dates in Paris and your private chauffeur.",
 eyebrow="Events · Paris 2027",
 h1="Major events in Paris in 2027",
 intro=("Trade shows, fashion weeks and tennis push chauffeur demand to its peak in Paris. Here are the big 2027 dates, so you can "
        "book your <a href=\"/en/private-chauffeur-paris/\">private chauffeur in Paris</a> in time: "
        "<a href=\"/en/paris-cdg-airport-private-transfer/\">CDG</a>, <a href=\"/en/paris-orly-airport-private-transfer/\">Orly</a> "
        "and Le Bourget transfers, hotels, hourly hire."),
 cta="Book my chauffeur in Paris",
 sections=[
  ("January: Maison&Objet and Men’s Fashion Week", JAN_EN),
  ("Late February and March: Agricultural Show and Women’s Fashion Week", FEB_EN),
  ("May and June: Roland-Garros", SPRING_EN),
  ("June: Paris Air Show, VivaTech and Men’s Fashion Week", JUNE_EN),
  ("July and autumn: Haute Couture and Women’s Fashion Week", LATER_EN),
  ("Who drives in Paris?", WHO_EN + NOTE_EN),
 ],
 faq=[
  ("When should I book a chauffeur for Paris Fashion Week?", "As soon as your dates are set: the March Women’s week is the busiest of the year."),
  ("Is the Paris Air Show held every year?", "No, every other year: the next edition runs from 14 to 20 June 2027."),
  ("Can I keep the chauffeur all day?", "Yes, hourly hire on quotation keeps the car and chauffeur with you between appointments."),
  ("Do you pick up guests at Le Bourget airport?", "Yes, as well as Charles de Gaulle and Orly, with flight tracking."),
 ],
 related=[("/en/private-chauffeur-paris/", "Private chauffeur Paris"), ("/en/paris-cdg-airport-private-transfer/", "CDG to Paris transfer"),
          ("/en/paris-orly-airport-private-transfer/", "Orly to Paris transfer")],
 wa="Chauffeur for an event in Paris",
),
]
