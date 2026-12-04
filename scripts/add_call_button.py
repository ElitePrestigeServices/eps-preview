#!/usr/bin/env python3
"""Ajoute (ou remet à jour) un bouton flottant « appeler » au-dessus du bouton WhatsApp
sur chaque page qui a le bouton WhatsApp flottant (04/12/2026 : seulement 2 pages sur 123
avaient un lien d'appel ; Anthony veut que les clients l'appellent directement).

Le libellé est le numéro lui-même : il se lit dans toutes les langues.
Idempotent : l'ancien bouton (repéré par data-eps="appel") est remplacé.
Lancé aussi à la fin de scripts/add_structured_data.py, pour survivre aux reconstructions.
Usage : python3 scripts/add_call_button.py [racine]
"""
import glob
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SKIP = ("admin", "client", "chauffeur/", "eps-preview", "scripts", "node_modules", ".git", "test", "dispatch")
PHONE = "+33745495321"
LABEL = "+33 7 45 49 53 21"
ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25'
        ' 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2'
        ' 2.45.57 3.6a1 1 0 0 1-.25 1Z"/></svg>')
ARIA = {"fr": "Appeler Elite Prestige Services", "en": "Call Elite Prestige Services", "es": "Llamar a Elite Prestige Services",
        "it": "Chiama Elite Prestige Services", "ru": "Позвонить Elite Prestige Services", "zh": "致电 Elite Prestige Services"}
OLD = re.compile(r'<a [^>]*data-eps="appel(?:-barre)?"[^>]*>.*?</a>', re.S)


def run(root=ROOT):
    n = 0
    for path in sorted(glob.glob(os.path.join(root, "**/index.html"), recursive=True)):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        if rel.startswith(SKIP):
            continue
        h = open(path, encoding="utf-8").read()
        if 'class="eps-wa-float"' not in h:
            continue
        lang = (re.search(r'<html lang="([a-z]{2})', h) or [None, "fr"])[1]
        btn = (f'<a class="eps-call-float" data-eps="appel" href="tel:{PHONE}" '
               f'aria-label="{ARIA.get(lang, ARIA["fr"])}">{ICON}<span>{LABEL}</span></a>')
        bar = (f'<a class="eps-cta-call" data-eps="appel-barre" href="tel:{PHONE}" '
               f'aria-label="{ARIA.get(lang, ARIA["fr"])}">{ICON}</a>')
        h2 = OLD.sub("", h)
        h2 = h2.replace('<a class="eps-wa-float"', btn + '<a class="eps-wa-float"', 1)
        h2 = h2.replace('<a class="eps-cta-wa"', bar + '<a class="eps-cta-wa"', 1) if 'class="eps-cta-bar"' in h2 else h2
        if h2 != h:
            open(path, "w", encoding="utf-8").write(h2)
        n += 1
    return n


if __name__ == "__main__":
    print(f"Bouton d'appel : {run()} pages")
