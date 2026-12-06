#!/usr/bin/env python3
"""Sélecteur de langue de l'en-tête : le recaler sur les versions réelles de la page (lues dans ses balises hreflang).
Corrige les pages créées par new_pages.py, dont le sélecteur pointait vers les pages Mougins du gabarit (06/12/2026).
Usage : python3 scripts/fix_lang_toggles.py chemin/index.html [...]"""
import re, sys
ORDER = [('fr', 'FR'), ('en', 'EN'), ('it', 'IT'), ('es', 'ES'), ('ru', 'RU'), ('zh-Hans', '中文')]
ORIGIN = 'https://www.elite-prestige-services.fr'

def fix(path):
    s = open(path, encoding='utf-8').read()
    if 'class="lang-toggle' not in s:
        return False
    cur = re.search(r'<html lang="([^"]+)"', s).group(1)
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="' + re.escape(ORIGIN) + r'([^"]*)">', s))
    canon = re.search(r'<link rel="canonical" href="' + re.escape(ORIGIN) + r'([^"]*)">', s).group(1)
    alts.setdefault(cur, canon)
    links = ''.join(f'<a href="{alts[hl]}" lang="{hl}"{" aria-current=\"page\"" if hl == cur else ""} hreflang="{hl}">{lab}</a>'
                    for hl, lab in ORDER if hl in alts)
    s2 = re.sub(r'(<nav class="lang-toggle[^"]*"[^>]*>).*?(</nav>)', lambda m: m.group(1) + links + m.group(2), s, flags=re.S)
    if s2 != s:
        open(path, 'w', encoding='utf-8').write(s2)
    return s2 != s

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(('corrigé ' if fix(p) else 'inchangé ') + p)
