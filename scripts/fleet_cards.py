#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cartes « Nos appareils » avec photos sur les 6 versions de la page jet privé / hélicoptère (08/12/2026).
Transforme la liste <ul> de la section « Quel appareil pour quel voyage ? » en cartes illustrées
(photos tirées de la brochure du courtier partenaire, avec son accord). AUCUN prix : « Sur devis » + bouton WhatsApp.
Idempotent. À relancer après new_pages.py ou translate_pages.py sur ces pages.
Usage : python3 scripts/fleet_cards.py"""
import re, urllib.parse

IMGS = ["helico", "turbo", "light", "long", "regional", "airliner"]
ALTS = {
 "fr": ["Hélicoptère Airbus H125", "Turbopropulseur Pilatus PC-12", "Jet privé léger", "Jet privé long-courrier",
        "Avion régional", "Avion de ligne affrété"],
 "en": ["Airbus H125 helicopter", "Pilatus PC-12 turboprop", "Light private jet", "Long-range private jet",
        "Regional aircraft", "Chartered airliner"],
}
PAGES = {
 "fr": ("jet-prive-helicoptere-cote-dazur", "Sur devis", "Demander un devis",
        "Bonjour, je souhaite un devis pour un vol privé : "),
 "en": ("en/private-jet-helicopter-charter-french-riviera", "On request", "Request a quote",
        "Hello, I would like a quote for a private flight: "),
 "it": ("it/jet-privato-elicottero-costa-azzurra", "Su preventivo", "Richiedi un preventivo",
        "Buongiorno, vorrei un preventivo per un volo privato: "),
 "es": ("es/jet-privado-helicoptero-costa-azul", "Bajo presupuesto", "Pedir presupuesto",
        "Hola, quisiera un presupuesto para un vuelo privado: "),
 "ru": ("ru/chastnyj-samolet-vertolet-lazurnyj-bereg", "По запросу", "Запросить предложение",
        "Здравствуйте, хочу получить предложение на частный рейс: "),
 "zh": ("zh/french-riviera-private-jet-helicopter", "按需报价", "获取报价",
        "您好，我想咨询私人飞行报价："),
}
# pages modèles (FR / EN seulement)
LINKS = {
 "fr": {0: [("/helicoptere-h125-cote-dazur/", "Hélicoptère H125")],
        1: [("/pilatus-pc-12-courchevel-saint-tropez/", "Pilatus PC-12")],
        2: [("/jet-prive-citation-cj3-cj4/", "Citation CJ3 / CJ4"), ("/jet-prive-phenom-300/", "Phenom 300"),
            ("/jet-prive-challenger-350/", "Challenger 350")]},
 "en": {0: [("/en/h125-helicopter-charter-french-riviera/", "H125 helicopter")],
        1: [("/en/pilatus-pc-12-charter-courchevel-saint-tropez/", "Pilatus PC-12")],
        2: [("/en/citation-cj3-cj4-private-jet-charter/", "Citation CJ3 / CJ4"), ("/en/phenom-300-private-jet-charter/", "Phenom 300"),
            ("/en/challenger-350-private-jet-charter/", "Challenger 350")]},
}
STYLE = ("<style>.av-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin:18px 0}"
 ".av-card{border:1px solid rgba(201,169,97,.28);border-radius:14px;overflow:hidden;background:rgba(255,255,255,.02);display:flex;flex-direction:column}"
 ".av-card img{width:100%;height:auto;display:block;aspect-ratio:16/9;object-fit:cover}"
 ".av-card .av-tx{padding:14px 16px 16px;display:flex;flex-direction:column;gap:8px;flex:1}"
 ".av-card h3{margin:0;font-size:1.05rem}.av-card p{margin:0;font-size:.93rem;line-height:1.5}"
 ".av-card .av-models{display:flex;flex-wrap:wrap;gap:6px 12px;font-size:.88rem}.av-card .av-models a{color:var(--gold,#c9a961)}"
 ".av-card .av-foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:10px;padding-top:6px}"
 ".av-card .av-foot span{font-weight:700;color:var(--gold,#c9a961);font-size:.9rem}"
 ".av-card .av-foot a{border:1px solid var(--gold,#c9a961);border-radius:999px;padding:7px 14px;font-size:.85rem;text-decoration:none;color:inherit;white-space:nowrap}"
 "</style>")


def cards(lang, ul):
    slug, on_req, btn, wa = PAGES[lang]
    items = re.findall(r"<li><strong>(.*?)</strong>\s*(.*?)</li>", ul, re.S)
    alts = ALTS.get(lang, ALTS["en"])
    out = []
    for i, (name, txt) in enumerate(items):
        txt = re.sub(r"^\s*[:：]\s*", "", txt).strip()
        href = "https://wa.me/33745495321?text=" + urllib.parse.quote(wa + re.sub("<[^>]+>", "", name), safe="")
        links = "".join(f'<a href="{h}">{l} →</a>' for h, l in LINKS.get(lang, {}).get(i, []))
        out.append(f'<article class="av-card"><img src="/assets/v2/aviation/fleet-{IMGS[i]}.webp" alt="{alts[i]}" width="800" height="450" loading="lazy" decoding="async">'
                   f'<div class="av-tx"><h3>{name}</h3><p>{txt}</p>'
                   + (f'<p class="av-models">{links}</p>' if links else "")
                   + f'<div class="av-foot"><span>{on_req}</span><a href="{href}" target="_blank" rel="noopener">{btn}</a></div></div></article>')
    return STYLE + '<div class="av-grid">' + "".join(out) + "</div>"


for lang, (slug, *_r) in PAGES.items():
    path = f"{slug}/index.html"
    s = open(path, encoding="utf-8").read()
    if 'class="av-grid"' in s:
        print("déjà fait", path); continue
    m = re.search(r"(<section><h2>[^<]*</h2>)<ul>(.*?)</ul>", s, re.S)
    assert m and m.group(2).count("<li>") == 6, path
    s = s[:m.start()] + m.group(1) + cards(lang, m.group(2)) + s[m.end():]
    open(path, "w", encoding="utf-8").write(s)
    print("ok", path)
