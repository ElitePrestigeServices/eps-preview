#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Crée les versions IT / ES / RU / ZH d'une page à partir d'un fichier de contenu (06/12/2026).
Le fichier de contenu définit GROUP (adresses des 6 versions : fr, en, it, es, ru, zh-Hans) et T (contenu par langue :
tpl, hl, book, home, brand, foot, wa, title, desc ≤ 155 car., crumbs, eyebrow, h1, intro, cta, sections, faq_title, faq, related).
Modèle : scripts/translate_gare_de_lyon.py. Gabarit de chaque langue : sa page Cannes (en-tête, pied de page déjà traduits).
Relie aussi les versions FR et EN existantes (hreflang, sélecteur de langue, liens de langue en haut de page).
Usage : python3 scripts/translate_pages.py scripts/translate_XXXX.py"""
import html, os, re, runpy, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = 'https://www.elite-prestige-services.fr'
esc = lambda s: html.escape(s, quote=True)
HL_ORDER = [('fr', 'FR'), ('en', 'EN'), ('it', 'IT'), ('es', 'ES'), ('ru', 'RU'), ('zh-Hans', '中文')]
GROUP = {}

def hreflang_links():
    out = ''.join(f'<link rel="alternate" hreflang="{hl}" href="{ORIGIN}{GROUP[hl]}">' for hl, _ in HL_ORDER)
    return out + f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{GROUP["fr"]}">'


def set_hreflang(s):
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">', '', s)
    return s.replace('<link rel="canonical"', hreflang_links() + '<link rel="canonical"', 1)


def toggle(cur):
    return ''.join(f'<a href="{GROUP[hl]}" lang="{hl}"{" aria-current=\"page\"" if hl == cur else ""} hreflang="{hl}">{lab}</a>'
                   for hl, lab in HL_ORDER)


def set_toggles(s, cur):
    return re.sub(r'(<nav class="lang-toggle[^"]*"[^>]*>).*?(</nav>)', lambda m: m.group(1) + toggle(cur) + m.group(2), s, flags=re.S)


def body_lang_nav():
    return '<nav class="lang">' + ''.join(f'<a href="{GROUP[hl]}">{lab}</a>' for hl, lab in HL_ORDER) + '</nav>'


def build(hl, d):
    s = open(os.path.join(ROOT, d['tpl'], 'index.html'), encoding='utf-8').read()
    url = ORIGIN + GROUP[hl]
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(d["title"])}</title>', s, count=1, flags=re.S)
    for prop, val in (('name="description"', d['desc']), ('property="og:title"', d['title']), ('property="og:description"', d['desc']),
                      ('property="og:url"', url)):
        s = re.sub(r'<meta ' + prop + r' content="[^"]*">', f'<meta {prop} content="{esc(val)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<script type="application/ld\+json" data-eps="(?:ariane|faq)">.*?</script>', '', s, flags=re.S)
    s = set_hreflang(s)
    s = set_toggles(s, hl)
    secs = ''.join(f'<section><h2>{esc(h)}</h2>{b}</section>' for h, b in d['sections'])
    faq = f'<section><h2>{esc(d["faq_title"])}</h2>' + ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in d['faq']) + '</section>'
    rel = '<div class="related">' + ''.join(f'<a href="{h}">{esc(l)}</a>' for h, l in d['related']) + '</div>'
    crumbs = (f'<nav class="crumbs" aria-label="{esc(d["crumbs"][0])}"><a href="{d["home"]}">{esc(d["crumbs"][1])}</a>'
              f'<span aria-hidden="true"> › </span><span aria-current="page">{esc(d["h1"])}</span></nav>')
    main = (f'{body_lang_nav()}{crumbs}<p class="eyebrow">{esc(d["eyebrow"])}</p><h1>{esc(d["h1"])}</h1><p class="intro">{esc(d["intro"])}</p>'
            f'<a class="cta" href="{d["book"]}">{esc(d["cta"])}</a>{secs}{faq}{rel}')
    i = s.index('<div class="wrap page-body">') + len('<div class="wrap page-body">')
    k = s.index('</div><section class="page-cta')
    s = s[:i] + main + s[k:]
    # guide « Que visiter à Cannes » du gabarit : retiré (hors sujet ici)
    s = re.sub(r'<section class="eps-guide-box">.*?</section>', '', s, flags=re.S)
    wa = 'https://wa.me/33745495321?text=' + quote(d['wa'], safe='')
    s = re.sub(r'https://wa\.me/33745495321(?:\?text=[^"]*)?', wa, s)
    # Paris dans l'en-tête et le pied de page (comme les pages Paris FR/EN)
    s = s.replace(f'<small>{esc(d["brand"][0])}</small>', f'<small>{esc(d["brand"][1])}</small>')
    s = s.replace(f'<p>{esc(d["foot"][0])}</p>', f'<p>{esc(d["foot"][1])}</p>')
    path = os.path.join(ROOT, GROUP[hl].strip('/'), 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    return path


def relink_fr_en():
    for hl in ('fr', 'en'):
        path = os.path.join(ROOT, GROUP[hl].strip('/'), 'index.html')
        s = open(path, encoding='utf-8').read()
        s = set_hreflang(s)
        s = set_toggles(s, hl)
        s = re.sub(r'<nav class="lang">.*?</nav>', body_lang_nav(), s, count=1, flags=re.S)
        open(path, 'w', encoding='utf-8').write(s)
        print('relié', path)


if __name__ == '__main__':
    cfg = runpy.run_path(sys.argv[1])
    GROUP.update(cfg['GROUP'])
    for hl, d in cfg['T'].items():
        print('écrit', build(hl, d))
    relink_fr_en()
