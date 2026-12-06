#!/usr/bin/env python3
"""Crée des pages de contenu à partir des gabarits existants (FR : Mougins, EN : Mougins).
Chaque page : dict avec slug, lang, title, desc, eyebrow, h1, intro, cta, sections [(h2, html)], faq [(q, a)],
related [(href, label)], alt (slug de la version dans l'autre langue), wa (texte WhatsApp), guide [(href,label)] optionnel.
Usage : python3 scripts/new_pages.py scripts/pages_XXXX.py
Puis : add_structured_data.py, seo_audit.py, prepare_production_seo.py.
"""
import html, re, sys, urllib.parse, runpy, os

BASE = "https://www.elite-prestige-services.fr"
TPL = {"fr": "chauffeur-prive-mougins/index.html", "en": "en/nice-airport-mougins-private-transfer/index.html"}

def esc(s):
    return html.escape(s, quote=True)

PARIS_BRAND = {
    "fr": [("<small>Chauffeur privé · Côte d’Azur &amp; Paris</small>", "<small>Chauffeur privé · Paris &amp; Côte d’Azur</small>"),
           ("<p>Chauffeur privé VTC basé à Cannes. Transferts aéroport, hôtels, ports et événements sur toute la Côte d’Azur.",
            "<p>Chauffeur privé haut de gamme à Paris et sur la Côte d’Azur. Transferts aéroports et gares, hôtels, événements et mise à disposition.")],
    "en": [("<small>Private chauffeur · French Riviera &amp; Paris</small>", "<small>Private chauffeur · Paris &amp; French Riviera</small>"),
           ("<p>Private chauffeur service based in Cannes. Airport, hotel, port and event transfers across the French Riviera.",
            "<p>Premium private chauffeur service in Paris and on the French Riviera. Airport and station transfers, hotels, events and hourly hire.")],
}


def paris_brand(html, lang):
    """Pages Paris : en-tête et pied de page qui annoncent Paris (05/12/2026)."""
    for a, b in PARIS_BRAND[lang]:
        html = html.replace(a, b)
    return html


def build(p):
    tpl = open(TPL[p["lang"]], encoding="utf-8").read()
    url = f"{BASE}/{p['slug']}/"
    head, rest = tpl.split("</head>", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(p['title'])}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(p["desc"])}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(p["title"])}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(p["desc"])}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,follow">', head)
    head = re.sub(r'<script type="application/ld\+json" data-eps="(?:ariane|faq)">.*?</script>', "", head, flags=re.S)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
    if p.get("alt"):
        fr_url = url if p["lang"] == "fr" else f"{BASE}/{p['alt']}/"
        en_url = url if p["lang"] == "en" else f"{BASE}/{p['alt']}/"
        alts = (f'<link rel="alternate" hreflang="fr" href="{fr_url}"><link rel="alternate" hreflang="en" href="{en_url}">'
                f'<link rel="alternate" hreflang="x-default" href="{fr_url}">')
        head = head.replace('<link rel="canonical"', alts + '<link rel="canonical"', 1)
    pre_main, post = rest.split('<main class="page">', 1)
    _, post_main = post.split("</main>", 1)
    page_cta = re.search(r'<section class="page-cta wrap".*?</section>', post, re.S).group(0)
    book = "/?lang=en#reservation" if p["lang"] == "en" else "/#reservation"
    body = ['<div class="wrap page-body">']
    if p.get("alt"):
        fr_href = f"/{p['slug']}/" if p["lang"] == "fr" else f"/{p['alt']}/"
        en_href = f"/{p['slug']}/" if p["lang"] == "en" else f"/{p['alt']}/"
        body.append(f'<nav class="lang"><a href="{fr_href}">FR</a><a href="{en_href}">EN</a></nav>')
    body.append(f'<p class="eyebrow">{esc(p["eyebrow"])}</p><h1>{esc(p["h1"])}</h1><p class="intro">{p["intro"]}</p>')
    body.append(f'<a class="cta" href="{p.get("cta_href", book)}">{esc(p["cta"])}</a>')
    for h2, content in p["sections"]:
        body.append(f"<section><h2>{esc(h2)}</h2>{content}</section>")
    faq_title = "Questions fréquentes" if p["lang"] == "fr" else "Frequently asked questions"
    body.append(f"<section><h2>{faq_title}</h2>" + "".join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in p["faq"]) + "</section>")
    if p.get("related"):
        body.append('<div class="related">' + "".join(f'<a href="{h}">{esc(l)}</a>' for h, l in p["related"]) + "</div>")
    if p.get("guide"):
        gt = "Que visiter" if p["lang"] == "fr" else "What to visit"
        body.append(f'<section class="eps-guide-box"><h2>{esc(p["guide_title"])}</h2><p>{esc(p["guide_intro"])}</p>'
                    '<p style="display:flex;flex-wrap:wrap;gap:10px;margin-top:14px">'
                    + "".join(f'<a class="btn btn-line" href="{h}">{esc(l)}</a>' for h, l in p["guide"]) + "</p></section>")
    body.append("</div>")
    main = '<main class="page">' + "".join(body) + page_cta + "</main>"
    out = head + "</head>" + pre_main + main + post_main
    # texte WhatsApp propre à la page
    wa = urllib.parse.quote(p["wa_text"], safe="") if p.get("wa_text") else wa_prefix(p["lang"]) + urllib.parse.quote(p["wa"], safe="")
    out = re.sub(r'(https://wa\.me/33745495321\?text=)[^"]*', lambda m: m.group(1) + wa, out)
    if "paris" in p["slug"] or p.get("paris"):
        out = paris_brand(out, p["lang"])
    os.makedirs(p["slug"], exist_ok=True)
    path = os.path.join(p["slug"], "index.html")
    open(path, "w", encoding="utf-8").write(out)
    # sélecteur de langue de l'en-tête : versions de cette page, pas celles du gabarit (06/12/2026)
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fix_lang_toggles.py"))["fix"](path)
    return p["slug"]

def wa_prefix(lang):
    if lang == "en":
        return urllib.parse.quote("Hello, I would like a quote for a chauffeur ride: ", safe="")
    return urllib.parse.quote("Bonjour, je souhaite un devis pour un trajet avec chauffeur : ", safe="")

if __name__ == "__main__":
    pages = runpy.run_path(sys.argv[1])["PAGES"]
    for p in pages:
        print("ok", build(p))
