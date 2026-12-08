#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cartes illustrées des pages séparées jet privé / hélicoptère (08/12/2026). Remplace <!--AV-CARDS-->. Aucun prix."""
import re, runpy, os, urllib.parse
STYLE = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fleet_cards.py"))["STYLE"]
def wa(t): return "https://wa.me/33745495321?text=" + urllib.parse.quote(t, safe="")
def card(img, alt, name, txt, links, on_req, btn, wtxt):
    l = "".join(f'<a href="{h}">{t} →</a>' for h, t in links)
    return (f'<article class="av-card"><img src="/assets/v2/aviation/{img}" alt="{alt}" width="800" height="450" loading="lazy" decoding="async">'
            f'<div class="av-tx"><h3>{name}</h3><p>{txt}</p>' + (f'<p class="av-models">{l}</p>' if l else "")
            + f'<div class="av-foot"><span>{on_req}</span><a href="{wa(wtxt)}" target="_blank" rel="noopener">{btn}</a></div></div></article>')
FR = ("Sur devis", "Demander un devis", "Bonjour, je souhaite un devis pour un vol privé : ")
EN = ("On request", "Request a quote", "Hello, I would like a quote for a private flight: ")
C = {
 "jet-prive-cote-dazur": (FR, [
  ("fleet-light.webp", "Jet privé léger", "Jets légers", "Citation CJ3 / CJ4, Phenom 300 : 6 à 8 passagers, liaisons européennes de 1 à 3 heures.", [("/jet-prive-citation-cj3-cj4/", "Citation CJ3 / CJ4"), ("/jet-prive-phenom-300/", "Phenom 300")]),
  ("card-challenger.webp", "Jet d’affaires sur un tarmac enneigé", "Super midsize", "Challenger 350, Citation XLS+ : 8 à 10 passagers, cabine où l’on tient debout, vols de 3 à 7 heures.", [("/jet-prive-challenger-350/", "Challenger 350")]),
  ("fleet-long.webp", "Jet privé long-courrier", "Jets long-courriers", "Falcon 7X / 8X, Gulfstream G650, Global : 8 à 16 passagers, vols intercontinentaux sans escale.", []),
  ("fleet-turbo.webp", "Turbopropulseur Pilatus PC-12", "Turbopropulseurs", "Pilatus PC-12, King Air : pistes courtes et altiports, Courchevel et La Môle – Saint-Tropez.", [("/pilatus-pc-12-courchevel-saint-tropez/", "Pilatus PC-12")]),
  ("fleet-regional.webp", "Avion régional", "Avions régionaux", "ATR, Embraer : 20 à 70 passagers pour équipes, délégations et séminaires.", []),
  ("fleet-airliner.webp", "Avion de ligne affrété", "Avions de ligne affrétés", "Airbus A320, Boeing 737 : à partir de 100 passagers, congrès et grands événements.", []),
 ]),
 "en/private-jet-charter-french-riviera": (EN, [
  ("fleet-light.webp", "Light private jet", "Light jets", "Citation CJ3 / CJ4, Phenom 300: 6 to 8 passengers, European flights of 1 to 3 hours.", [("/en/citation-cj3-cj4-private-jet-charter/", "Citation CJ3 / CJ4"), ("/en/phenom-300-private-jet-charter/", "Phenom 300")]),
  ("card-challenger.webp", "Business jet on a snowy apron", "Super midsize", "Challenger 350, Citation XLS+: 8 to 10 passengers, stand-up cabin, 3 to 7 hour flights.", [("/en/challenger-350-private-jet-charter/", "Challenger 350")]),
  ("fleet-long.webp", "Long-range private jet", "Long-range jets", "Falcon 7X / 8X, Gulfstream G650, Global: 8 to 16 passengers, non-stop intercontinental flights.", []),
  ("fleet-turbo.webp", "Pilatus PC-12 turboprop", "Turboprops", "Pilatus PC-12, King Air: short runways and altiports, Courchevel and La Môle – Saint-Tropez.", [("/en/pilatus-pc-12-charter-courchevel-saint-tropez/", "Pilatus PC-12")]),
  ("fleet-regional.webp", "Regional aircraft", "Regional aircraft", "ATR, Embraer: 20 to 70 passengers for teams, delegations and seminars.", []),
  ("fleet-airliner.webp", "Chartered airliner", "Chartered airliners", "Airbus A320, Boeing 737: from 100 passengers, conferences and large events.", []),
 ]),
 "helicoptere-prive-cote-dazur": (FR, [
  ("fleet-helico.webp", "Hélicoptère Airbus H125", "Monomoteur Airbus H125", "5 à 6 passagers, l’hélicoptère le plus utilisé sur la Côte d’Azur : Nice, Monaco, Cannes, Saint-Tropez.", [("/helicoptere-h125-cote-dazur/", "Hélicoptère H125")]),
  ("photo-helico-montagne.webp", "Hélicoptère en vol au-dessus des montagnes enneigées", "Bimoteurs H145 / AW109", "Jusqu’à 7 passagers, plus de confort et de bagages, pour les groupes et les vols vers les Alpes.", []),
 ]),
 "en/private-helicopter-french-riviera": (EN, [
  ("fleet-helico.webp", "Airbus H125 helicopter", "Airbus H125 single-engine", "5 to 6 passengers, the most flown helicopter on the Riviera: Nice, Monaco, Cannes, Saint-Tropez.", [("/en/h125-helicopter-charter-french-riviera/", "H125 helicopter")]),
  ("photo-helico-montagne.webp", "Helicopter flying over snowy mountains", "Twin-engine H145 / AW109", "Up to 7 passengers, more comfort and luggage, for groups and flights to the Alps.", []),
 ]),
}
for slug, ((on, btn, wt), items) in C.items():
    p = f"{slug}/index.html"; s = open(p, encoding="utf-8").read()
    if "<!--AV-CARDS-->" not in s: print("déjà fait", p); continue
    html = STYLE + '<div class="av-grid">' + "".join(card(*it, on, btn, wt + it[2]) for it in items) + "</div>"
    open(p, "w", encoding="utf-8").write(s.replace("<!--AV-CARDS-->", html)); print("ok", p)
