# Pages créées le 05/12/2026 : Sophia Antipolis, Grasse, accueil VIP à l'aéroport de Nice (FR + EN).
# Faits vérifiés en décembre 2026 (sources dans JOURNAL.md).

VEH_FR = ("<p><strong>Business Class</strong> : Mercedes Classe E / EQE ou équivalent, 3 passagers et 3 bagages. "
          "<strong>Business Van</strong> : Mercedes Classe V Extra-Long ou équivalent, 7 passagers et 7 bagages. "
          "<strong>First Class</strong> : Mercedes Classe S / EQS ou équivalent, 3 passagers. "
          "<strong>Electric Class</strong> : EQE ou EQS 100 % électrique. Sièges bébé et réhausseurs sur demande.</p>")
VEH_EN = ("<p><strong>Business Class</strong>: Mercedes E-Class / EQE or similar, 3 passengers and 3 bags. "
          "<strong>Business Van</strong>: Mercedes V-Class Extra-Long or similar, 7 passengers and 7 bags. "
          "<strong>First Class</strong>: Mercedes S-Class / EQS or similar, 3 passengers. "
          "<strong>Electric Class</strong>: fully electric EQE or EQS. Baby seats and boosters on request.</p>")
BOOK_FR = ("<p>Formulaire du site ou WhatsApp, en français ou en anglais : date, heure, adresses, nombre de passagers et de bagages, "
           "numéro de vol ou de train. Vous recevez un devis au prix fixe par véhicule avant de confirmer, puis un lien de paiement sécurisé.</p>")
BOOK_EN = ("<p>Use the booking form or WhatsApp, in English or French: date, time, addresses, number of passengers and bags, "
           "flight or train number. You receive a fixed price per vehicle before you confirm, then a secure payment link.</p>")

PAGES = [
# ---------------------------------------------------------------- Sophia Antipolis FR
dict(
 slug="chauffeur-prive-sophia-antipolis", lang="fr", alt="en/private-chauffeur-sophia-antipolis",
 title="Chauffeur privé Sophia Antipolis : aéroport, rendez-vous | EPS",
 desc="Chauffeur privé VTC à Sophia Antipolis : transferts depuis l’aéroport de Nice, rendez-vous d’affaires, séminaires, mise à disposition. Prix fixe.",
 eyebrow="Chauffeur privé · VTC · Sophia Antipolis",
 h1="Chauffeur privé à Sophia Antipolis",
 intro=("Vous venez à Sophia Antipolis pour un rendez-vous, un séminaire, une soutenance ou un recrutement ? Elite Prestige Services, "
        "chauffeur privé VTC basé à Cannes, vous conduit depuis l’aéroport de Nice, la gare d’Antibes ou votre hôtel jusqu’à la porte "
        "du bâtiment, 24 h/24 et 7 j/7 sur réservation. Le prix est fixe, par véhicule et non par personne, et la facture peut être "
        "établie au nom de votre société."),
 cta="Réserver mon chauffeur à Sophia Antipolis",
 sections=[
  ("La première technopole d’Europe", "<p>Créée en 1969 à l’initiative de Pierre Laffitte, Sophia Antipolis s’étend sur cinq communes "
   "entre Antibes, Biot, Valbonne, Mougins et Vallauris. Au 1er janvier 2025, la technopole comptait environ 2 650 entreprises et "
   "46 000 emplois, avec de nombreux centres de recherche, écoles d’ingénieurs et de commerce. Les bureaux sont dispersés dans une "
   "grande zone boisée, entre plusieurs parcs d’activités : avoir un chauffeur qui connaît les accès vous évite de chercher la bonne "
   "entrée à l’heure du rendez-vous.</p>"),
  ("Depuis l’aéroport de Nice", "<p>Depuis l’aéroport Nice Côte d’Azur, comptez environ 25 à 35 minutes jusqu’à Sophia Antipolis hors "
   "heures de pointe, par l’A8. Le chauffeur suit l’heure réelle de votre vol, vous attend dans le hall du Terminal 1 ou 2 avec votre "
   "nom affiché et prend vos bagages. Aux heures de pointe du matin et du soir, les abords de la technopole sont souvent chargés : "
   "nous en tenons compte pour l’heure de départ, notamment pour un vol retour en fin de journée.</p>"),
  ("Rendez-vous, journées de réunions et visiteurs", "<p>Pour une journée de rendez-vous sur plusieurs sites, la mise à disposition, "
   "sur devis, vous laisse le chauffeur et le véhicule pour la durée de votre programme : il vous attend entre deux réunions et vous "
   "emmène déjeuner à Valbonne, Mougins ou Antibes. Vous recevez des clients, des candidats ou des partenaires étrangers ? Nous "
   "organisons leurs transferts depuis l’aéroport et leur retour, avec un seul interlocuteur. Plus d’informations sur notre page "
   "<a href=\"/chauffeur-entreprises-evenements/\">entreprises et événements</a>.</p>"),
  ("Séminaires et groupes", "<p>Pour un séminaire ou une délégation, le Business Van emmène jusqu’à 7 passagers et leurs bagages "
   "dans un même véhicule. Plusieurs véhicules peuvent être coordonnés selon les disponibilités, pour les arrivées à l’aéroport comme "
   "pour une soirée à Cannes ou à Antibes. Voir aussi nos <a href=\"/chauffeur-prive-seminaire-cannes/\">séminaires à Cannes</a>.</p>"),
  ("Hôtels et soirées autour de la technopole", "<p>Beaucoup de visiteurs logent à Antibes, Juan-les-Pins, Cannes ou Mougins et "
   "rejoignent la technopole chaque matin. Un aller simple, un aller-retour ou une soirée avec retour à l’hôtel : le prix est fixé à "
   "l’avance. Antibes est à environ 15 à 20 minutes de la technopole, Cannes à environ 25 minutes hors trafic. Consultez aussi nos "
   "pages <a href=\"/chauffeur-prive-antibes/\">chauffeur privé à Antibes</a> et <a href=\"/chauffeur-prive-mougins/\">chauffeur "
   "privé à Mougins</a>.</p>"),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre chauffeur", BOOK_FR + '<a class="cta" href="/#reservation">Demander mon prix fixe</a>'),
 ],
 faq=[
  ("Combien de temps entre l’aéroport de Nice et Sophia Antipolis ?", "Environ 25 à 35 minutes hors heures de pointe, par l’A8."),
  ("La facture peut-elle être au nom de mon entreprise ?", "Oui, la facture est établie au nom de votre société."),
  ("Peut-on garder le chauffeur toute la journée ?", "Oui, en mise à disposition sur devis, pour enchaîner plusieurs rendez-vous."),
  ("Pouvez-vous accueillir nos visiteurs à l’aéroport ?", "Oui. Donnez-nous leur nom et leur numéro de vol : le chauffeur les attend dans le hall d’arrivée."),
  ("Combien de temps entre Sophia Antipolis et Cannes ?", "Environ 25 minutes hors trafic, davantage aux heures de pointe."),
 ],
 related=[("/chauffeur-entreprises-evenements/", "Entreprises et événements"), ("/chauffeur-prive-antibes/", "Chauffeur privé Antibes")],
 wa="Chauffeur privé Sophia Antipolis",
),
# ---------------------------------------------------------------- Sophia Antipolis EN
dict(
 slug="en/private-chauffeur-sophia-antipolis", lang="en", alt="chauffeur-prive-sophia-antipolis",
 title="Private chauffeur Sophia Antipolis: airport, business trips | EPS",
 desc="Private chauffeur in Sophia Antipolis: transfers from Nice Airport, business meetings, seminars and chauffeur by the hour. Fixed price per vehicle.",
 eyebrow="Private chauffeur · Sophia Antipolis",
 h1="Private chauffeur in Sophia Antipolis",
 intro=("Coming to Sophia Antipolis for a meeting, a seminar or an interview? Elite Prestige Services, a private chauffeur company "
        "based in Cannes, drives you from Nice Airport, Antibes station or your hotel to the door of the building, 24/7 on booking. "
        "The price is fixed per vehicle, not per person, and the invoice can be issued in your company’s name."),
 cta="Book my chauffeur in Sophia Antipolis",
 sections=[
  ("Europe’s first science park", "<p>Founded in 1969 on the initiative of Pierre Laffitte, Sophia Antipolis spreads over five "
   "municipalities between Antibes, Biot, Valbonne, Mougins and Vallauris. On 1 January 2025 it was home to about 2,650 companies "
   "and 46,000 jobs, along with research centres and engineering and business schools. Offices are scattered across a large wooded "
   "area and several business parks, so a chauffeur who knows the entrances saves you looking for the right building when you are "
   "due in a meeting.</p>"),
  ("From Nice Airport", "<p>From Nice Côte d’Azur Airport, allow about 25 to 35 minutes to Sophia Antipolis outside rush hour, via "
   "the A8. Your chauffeur tracks your actual landing time, waits in the arrivals hall of Terminal 1 or 2 with your name displayed "
   "and takes care of your luggage. Roads around the science park are often busy at morning and evening rush hours, which we allow "
   "for when planning a late-afternoon flight back.</p>"),
  ("Meetings, site visits and guests", "<p>For a day of meetings at several sites, our hourly service (on quotation) keeps the "
   "chauffeur and vehicle with you for your whole programme: they wait between meetings and take you to lunch in Valbonne, Mougins "
   "or Antibes. Welcoming clients, candidates or foreign partners? We organise their airport pick-up and their return, with a "
   "single point of contact. See our <a href=\"/en/corporate-events-chauffeur/\">corporate and events chauffeur</a> page.</p>"),
  ("Seminars and groups", "<p>For a seminar or a delegation, the Business Van takes up to 7 passengers and their luggage in one "
   "vehicle. Several vehicles can be coordinated subject to availability, for airport arrivals or an evening in Cannes or Antibes.</p>"),
  ("Hotels and evenings around the science park", "<p>Many visitors stay in Antibes, Juan-les-Pins, Cannes or Mougins and drive up "
   "to the science park every morning. One way, return or an evening out with a ride back to your hotel: the price is agreed in "
   "advance. Antibes is about 15 to 20 minutes away and Cannes about 25 minutes outside peak traffic. See also our "
   "<a href=\"/en/nice-airport-antibes-private-transfer/\">Nice Airport to Antibes transfer</a> and "
   "<a href=\"/en/private-chauffeur-cannes/\">private chauffeur in Cannes</a> pages.</p>"),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">Get my fixed price</a>'),
 ],
 faq=[
  ("How long from Nice Airport to Sophia Antipolis?", "About 25 to 35 minutes outside rush hour, via the A8."),
  ("Can the invoice be issued to my company?", "Yes, the invoice is made out in your company’s name."),
  ("Can we keep the chauffeur for the whole day?", "Yes, with our hourly service on quotation, to link several meetings."),
  ("Can you meet our visitors at the airport?", "Yes. Send us their name and flight number: the chauffeur waits for them in the arrivals hall."),
  ("How long from Sophia Antipolis to Cannes?", "About 25 minutes outside peak traffic, longer at rush hour."),
 ],
 related=[("/en/corporate-events-chauffeur/", "Corporate and events chauffeur"), ("/en/nice-airport-antibes-private-transfer/", "Nice Airport to Antibes")],
 wa="Private chauffeur Sophia Antipolis",
),
# ---------------------------------------------------------------- Grasse FR
dict(
 slug="chauffeur-prive-grasse", lang="fr", alt="en/private-chauffeur-grasse",
 title="Chauffeur privé Grasse : parfumeries, aéroport de Nice | EPS",
 desc="Chauffeur privé VTC à Grasse : transfert depuis l’aéroport de Nice ou Cannes, visite des parfumeries Fragonard, Galimard et Molinard, mise à disposition.",
 eyebrow="Chauffeur privé · VTC · Grasse",
 h1="Chauffeur privé à Grasse",
 intro=("Grasse, capitale du parfum, se visite sans voiture de location ni recherche de stationnement. Elite Prestige Services, "
        "chauffeur privé VTC basé à Cannes, vous y conduit depuis l’aéroport de Nice, Cannes ou votre villa, vous attend pendant les "
        "visites et vous ramène, 24 h/24 et 7 j/7 sur réservation. Le prix est fixe, par véhicule et non par personne."),
 cta="Réserver mon chauffeur à Grasse",
 sections=[
  ("Rejoindre Grasse", "<p>Depuis l’aéroport Nice Côte d’Azur, comptez environ 40 à 50 minutes jusqu’à Grasse hors trafic ; depuis "
   "Cannes, environ 25 à 30 minutes ; depuis Mougins, une quinzaine de minutes. Le centre historique est en grande partie piéton et "
   "le stationnement y est difficile : le chauffeur vous dépose au plus près et revient vous chercher à l’heure convenue.</p>"),
  ("Les trois parfumeries historiques", "<p>Trois maisons grassoises ouvrent leurs ateliers au public, avec des visites guidées "
   "gratuites : <strong>Galimard</strong>, fondée en 1747, route de Cannes ; <strong>Fragonard</strong>, parfumeur à Grasse depuis "
   "1926, dont l’usine historique du boulevard Fragonard abrite aussi un musée du parfum en entrée libre ; et <strong>Molinard</strong>, "
   "maison familiale depuis 1849, dans sa bastide du boulevard Victor-Hugo. Galimard et Molinard proposent aussi des ateliers de "
   "création de parfum, sur réservation. Les horaires varient selon la saison : vérifiez-les avant votre visite (informations "
   "relevées en décembre 2026).</p>"),
  ("Le Musée international de la parfumerie", "<p>Ouvert en 1989 en plein centre-ville, le Musée international de la parfumerie "
   "retrace l’histoire du parfum de l’Antiquité à nos jours. De septembre à juin, il est ouvert de 10 h à 18 h. Les savoir-faire liés "
   "au parfum en Pays de Grasse sont inscrits depuis 2018 au patrimoine culturel immatériel de l’humanité de l’UNESCO.</p>"),
  ("Une demi-journée ou une journée avec chauffeur", "<p>En mise à disposition, sur devis, le chauffeur vous attend entre deux visites. "
   "Une demi-journée suffit pour une parfumerie, le musée et une promenade dans la vieille ville ; une journée permet d’ajouter "
   "Mougins, Valbonne ou Saint-Paul-de-Vence. Des idées d’itinéraires sont sur notre page "
   "<a href=\"/excursions-chauffeur-prive-cote-dazur/\">excursions avec chauffeur privé</a>. Le chauffeur conduit et s’occupe de la "
   "logistique ; il n’est pas guide-conférencier.</p>"),
  ("Villas et mariages dans le Pays de Grasse", "<p>Les collines autour de Grasse, de Mouans-Sartoux à Châteauneuf et Cabris, "
   "accueillent de nombreuses villas et domaines de réception. Nous assurons les transferts des invités depuis l’aéroport et les "
   "retours de fin de soirée : voir notre page <a href=\"/chauffeur-prive-mariage-cote-dazur/\">mariages sur la Côte d’Azur</a>. "
   "Pour une villa, donnez-nous l’adresse exacte et le code du portail.</p>"),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre chauffeur", BOOK_FR + '<a class="cta" href="/#reservation">Demander mon prix fixe</a>'),
 ],
 faq=[
  ("Combien de temps entre l’aéroport de Nice et Grasse ?", "Environ 40 à 50 minutes hors trafic."),
  ("Et entre Cannes et Grasse ?", "Environ 25 à 30 minutes hors trafic."),
  ("Les visites des parfumeries sont-elles payantes ?", "Les visites guidées de Galimard, Fragonard et Molinard sont gratuites ; les ateliers de création de parfum sont payants et sur réservation."),
  ("Le chauffeur peut-il nous attendre pendant les visites ?", "Oui, en mise à disposition sur devis, à la demi-journée ou à la journée."),
  ("Peut-on combiner Grasse avec Mougins dans la même journée ?", "Oui, Mougins est à une quinzaine de minutes de Grasse : idéal pour un déjeuner ou une fin de journée."),
 ],
 related=[("/chauffeur-prive-mougins/", "Chauffeur privé Mougins"), ("/excursions-chauffeur-prive-cote-dazur/", "Excursions avec chauffeur")],
 guide_title="Que visiter à Grasse ?", guide_intro="Idées de visites dans le guide de notre partenaire officiel Clic&Site :",
 guide=[("https://clicandsite.fr/cote-d-azur/grasse/", "Grasse"), ("https://clicandsite.fr/cote-d-azur/mougins/", "Mougins")],
 wa="Chauffeur privé Grasse",
),
# ---------------------------------------------------------------- Grasse EN
dict(
 slug="en/private-chauffeur-grasse", lang="en", alt="chauffeur-prive-grasse",
 title="Private chauffeur Grasse: perfumeries, Nice Airport | EPS",
 desc="Private chauffeur in Grasse: transfers from Nice Airport or Cannes, visits to the Fragonard, Galimard and Molinard perfumeries, chauffeur by the hour.",
 eyebrow="Private chauffeur · Grasse",
 h1="Private chauffeur in Grasse",
 intro=("Grasse, the world capital of perfume, is best visited without a hire car or a hunt for parking. Elite Prestige Services, "
        "a private chauffeur company based in Cannes, drives you there from Nice Airport, Cannes or your villa, waits during your "
        "visits and brings you back, 24/7 on booking. The price is fixed per vehicle, not per person."),
 cta="Book my chauffeur in Grasse",
 sections=[
  ("Getting to Grasse", "<p>From Nice Côte d’Azur Airport, allow about 40 to 50 minutes to Grasse outside peak traffic; from Cannes, "
   "about 25 to 30 minutes; from Mougins, around 15 minutes. The historic centre is largely pedestrianised and parking is difficult: "
   "your chauffeur drops you as close as possible and comes back at the agreed time.</p>"),
  ("The three historic perfumeries", "<p>Three Grasse perfume houses open their workshops to the public with free guided tours: "
   "<strong>Galimard</strong>, founded in 1747, on the route de Cannes; <strong>Fragonard</strong>, a Grasse perfumer since 1926, "
   "whose historic factory on boulevard Fragonard also houses a perfume museum with free entry; and <strong>Molinard</strong>, a "
   "family house since 1849, in its bastide on boulevard Victor-Hugo. Galimard and Molinard also run perfume-making workshops on "
   "booking. Opening hours vary with the season, so check before you go (information checked in December 2026).</p>"),
  ("The International Perfume Museum", "<p>Opened in 1989 in the town centre, the Musée International de la Parfumerie tells the "
   "story of perfume from Antiquity to today. From September to June it is open from 10 am to 6 pm. The perfume skills of the Pays "
   "de Grasse have been on UNESCO’s list of the Intangible Cultural Heritage of Humanity since 2018.</p>"),
  ("A half day or a full day with a chauffeur", "<p>With our hourly service (on quotation), the chauffeur waits for you between "
   "visits. A half day is enough for a perfumery, the museum and a stroll through the old town; a full day lets you add Mougins, "
   "Valbonne or Saint-Paul-de-Vence. Your chauffeur drives and handles the logistics; they are not a licensed tour guide.</p>"),
  ("Villas and weddings around Grasse", "<p>The hills around Grasse, from Mouans-Sartoux to Châteauneuf and Cabris, are home to many "
   "villas and wedding venues. We handle guest transfers from the airport and late-night returns. For a villa, send us the exact "
   "address and the gate code.</p>"),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">Get my fixed price</a>'),
 ],
 faq=[
  ("How long from Nice Airport to Grasse?", "About 40 to 50 minutes outside peak traffic."),
  ("And from Cannes to Grasse?", "About 25 to 30 minutes outside peak traffic."),
  ("Do the perfumery tours cost anything?", "The guided tours of Galimard, Fragonard and Molinard are free; perfume-making workshops are paid and must be booked."),
  ("Can the chauffeur wait during our visits?", "Yes, with our hourly service on quotation, for a half day or a full day."),
  ("Can we combine Grasse and Mougins in one day?", "Yes, Mougins is about 15 minutes from Grasse, ideal for lunch or the end of the day."),
 ],
 related=[("/en/nice-airport-mougins-private-transfer/", "Nice Airport to Mougins"), ("/en/private-chauffeur-cannes/", "Private chauffeur Cannes")],
 wa="Private chauffeur Grasse",
),
# ---------------------------------------------------------------- Accueil VIP aéroport FR
dict(
 slug="accueil-vip-aeroport-nice", lang="fr", alt="en/nice-airport-vip-meet-and-greet",
 title="Accueil VIP à l’aéroport de Nice et chauffeur privé | EPS",
 desc="Accueil VIP à l’aéroport Nice Côte d’Azur : chauffeur privé dans le hall, suivi du vol, bagages, et comment l’associer au service VIP de l’aéroport.",
 eyebrow="Aéroport Nice Côte d’Azur · Accueil VIP · Chauffeur privé",
 h1="Accueil VIP à l’aéroport de Nice avec chauffeur privé",
 intro=("Pour une arrivée sans attente à l’aéroport Nice Côte d’Azur, Elite Prestige Services, chauffeur privé VTC basé à Cannes, "
        "vous accueille dans le hall du Terminal 1 ou 2 et vous conduit directement à votre adresse, 24 h/24 et 7 j/7 sur "
        "réservation. Cette page explique ce que fait votre chauffeur et comment l’associer, si vous le souhaitez, au service "
        "d’accueil VIP proposé par l’aéroport lui-même."),
 cta="Réserver mon accueil à l’aéroport",
 sections=[
  ("Ce que fait votre chauffeur", "<p>À la réservation, vous nous donnez votre numéro de vol. Le chauffeur suit l’heure réelle "
   "d’atterrissage, vous attend dans le hall d’arrivée avec votre nom affiché, prend en charge vos bagages et vous accompagne "
   "jusqu’au véhicule. Vous partez directement vers votre hôtel, votre villa, le port ou votre rendez-vous, sans file d’attente aux "
   "taxis ni arrêts intermédiaires. Le prix est fixe, par véhicule, et confirmé avant le trajet.</p>"),
  ("Le service d’accueil VIP de l’aéroport", "<p>L’aéroport Nice Côte d’Azur propose son propre accueil VIP, réservable sur son site "
   "internet, pour les VIP, les passagers d’affaires, les groupes et les congrès. À l’arrivée, des assistants multilingues vous "
   "accompagnent aux contrôles aux frontières, organisent l’aide d’un porteur pour les bagages, vous donnent accès à un salon "
   "d’attente privé et vous accompagnent jusqu’à votre véhicule. Au départ, le service comprend le passage prioritaire aux contrôles "
   "de sûreté, l’accès au salon VIP et l’accompagnement à l’embarquement selon les conditions de la compagnie. L’assistant vous prend "
   "en charge dans le terminal : le transport sur les pistes n’est pas inclus, car il est réservé aux prestataires agréés.</p>"),
  ("Associer l’accueil VIP et votre chauffeur", "<p>Les deux services se complètent : l’assistant de l’aéroport vous guide dans le "
   "terminal, puis vous confie à votre chauffeur au point convenu. Indiquez-nous simplement, lors de la réservation, que vous avez "
   "réservé l’accueil VIP de l’aéroport : nous adaptons le point de rencontre. Pour un départ, nous calculons l’heure de prise en "
   "charge en fonction de votre vol et du trafic, pour que vous arriviez à l’heure à votre rendez-vous avec l’assistant.</p>"),
  ("File prioritaire et salons", "<p>Sans prendre l’accueil VIP complet, vous pouvez réserver sur le site de l’aéroport l’accès à la "
   "file prioritaire aux contrôles ou à un salon VIP, comme le salon Infinity du Terminal 2, avec vue sur la Méditerranée et sur les "
   "pistes. Le programme de fidélité de l’aéroport, Club Airport Premier, donne aussi accès à des avantages pour les voyageurs "
   "réguliers (informations relevées en décembre 2026, à vérifier sur le site de l’aéroport).</p>"),
  ("Aviation d’affaires et arrivées en hélicoptère", "<p>Vous arrivez en jet privé ? Le point de rencontre se fait au terminal "
   "d’aviation d’affaires, selon les règles d’accès : voir notre page <a href=\"/aviation-privee-aeroport-nice/\">aviation privée à "
   "l’aéroport de Nice</a>. Pour Cannes-Mandelieu, voir <a href=\"/aviation-privee-cannes-mandelieu/\">aviation privée à "
   "Cannes-Mandelieu</a>. Vous enchaînez avec un hélicoptère vers Monaco ? Nous pouvons aussi vous conduire par la route, en environ "
   "30 minutes hors trafic : voir <a href=\"/transfert-nice-monaco/\">transfert Nice – Monaco</a>.</p>"),
  ("Véhicules disponibles", VEH_FR),
  ("Réserver votre chauffeur", BOOK_FR + '<a class="cta" href="/#reservation">Demander mon prix fixe</a>'),
 ],
 faq=[
  ("Le chauffeur attend-il si mon vol est en retard ?", "Oui, il suit l’heure réelle d’atterrissage grâce à votre numéro de vol."),
  ("Où le chauffeur m’attend-il ?", "Dans le hall d’arrivée du Terminal 1 ou du Terminal 2, avec votre nom affiché, ou au point convenu avec l’assistant VIP de l’aéroport."),
  ("Réservez-vous l’accueil VIP de l’aéroport pour moi ?", "Non, il se réserve directement sur le site de l’aéroport. Indiquez-nous simplement que vous l’avez réservé."),
  ("Proposez-vous l’accueil de groupes ou de délégations ?", "Oui, avec un ou plusieurs véhicules selon les disponibilités, sur devis."),
  ("Le service fonctionne-t-il pour les vols de nuit ?", "Oui, 24 h/24 et 7 j/7 sur réservation, y compris pour les arrivées très tôt ou très tard."),
 ],
 related=[("/transfert-aeroport-nice-cannes/", "Aéroport de Nice – Cannes"), ("/aviation-privee-aeroport-nice/", "Aviation privée Nice")],
 wa="Accueil VIP aéroport de Nice",
),
# ---------------------------------------------------------------- VIP meet & greet EN
dict(
 slug="en/nice-airport-vip-meet-and-greet", lang="en", alt="accueil-vip-aeroport-nice",
 title="Nice Airport VIP meet and greet with private chauffeur | EPS",
 desc="VIP welcome at Nice Airport: private chauffeur in the arrivals hall, flight tracking, luggage, and how to combine it with the airport’s own VIP service.",
 eyebrow="Nice Côte d’Azur Airport · VIP meet and greet · Private chauffeur",
 h1="Nice Airport VIP meet and greet with a private chauffeur",
 intro=("For a smooth arrival at Nice Côte d’Azur Airport, Elite Prestige Services, a private chauffeur company based in Cannes, "
        "meets you in the arrivals hall of Terminal 1 or 2 and drives you straight to your address, 24/7 on booking. This page "
        "explains what your chauffeur does and how to combine it, if you wish, with the VIP welcome service run by the airport itself."),
 cta="Book my airport welcome",
 sections=[
  ("What your chauffeur does", "<p>When booking, you give us your flight number. Your chauffeur tracks the actual landing time, "
   "waits in the arrivals hall with your name displayed, takes care of your luggage and walks you to the car. You go straight to "
   "your hotel, villa, port or meeting, with no taxi queue and no shared stops. The price is fixed per vehicle and confirmed before "
   "the ride.</p>"),
  ("The airport’s own VIP service", "<p>Nice Côte d’Azur Airport offers its own meet and greet service, bookable on its website, "
   "for VIPs, business passengers, groups and conventions. On arrival, multilingual assistants accompany you through border control, "
   "arrange a porter for your luggage, give you access to a private waiting lounge and walk you to your vehicle. On departure, the "
   "service includes fast track at security, access to the VIP lounge and assistance to boarding, subject to airline conditions. "
   "The assistant meets you inside the terminal: transport on the airfield is not included, as it is reserved for approved "
   "ground handlers.</p>"),
  ("Combining the VIP welcome and your chauffeur", "<p>The two services work well together: the airport assistant guides you "
   "through the terminal, then hands you over to your chauffeur at the agreed point. Just tell us when booking that you have "
   "reserved the airport’s VIP welcome, and we will adjust the meeting point. For a departure, we set the pick-up time according to "
   "your flight and the traffic, so that you arrive on time to meet the assistant.</p>"),
  ("Fast track and lounges", "<p>Without taking the full VIP welcome, you can book fast-track access at security or a VIP lounge "
   "on the airport’s website, such as the Infinity lounge in Terminal 2, with views over the Mediterranean and the runways. The "
   "airport’s loyalty programme, Club Airport Premier, also offers benefits for frequent travellers (information checked in "
   "December 2026; please confirm on the airport’s website).</p>"),
  ("Private jets and helicopter connections", "<p>Arriving by private jet? We meet you at the business aviation terminal, according "
   "to its access rules. Heading on to Monaco? We can also drive you there by road in about 30 minutes outside peak traffic: see our "
   "<a href=\"/en/nice-airport-monaco-private-transfer/\">Nice Airport to Monaco transfer</a> page.</p>"),
  ("Vehicles", VEH_EN),
  ("How to book", BOOK_EN + '<a class="cta" href="/?lang=en#reservation">Get my fixed price</a>'),
 ],
 faq=[
  ("Will the chauffeur wait if my flight is late?", "Yes, they track the actual landing time using your flight number."),
  ("Where does the chauffeur meet me?", "In the arrivals hall of Terminal 1 or Terminal 2 with your name displayed, or at the point agreed with the airport’s VIP assistant."),
  ("Do you book the airport’s VIP service for me?", "No, it is booked directly on the airport’s website. Just let us know you have booked it."),
  ("Can you welcome groups or delegations?", "Yes, with one or several vehicles subject to availability, on quotation."),
  ("Do you cover late-night or early flights?", "Yes, 24/7 on booking, including very early or very late arrivals."),
 ],
 related=[("/en/nice-airport-cannes-private-transfer/", "Nice Airport to Cannes"), ("/en/nice-airport-monaco-private-transfer/", "Nice Airport to Monaco")],
 wa="Nice Airport VIP meet and greet",
),
]
