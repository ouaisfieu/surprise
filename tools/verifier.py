#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification du site construit.

    python3 tools/verifier.py

Contrôle : liens internes, ancres, unicité des titres et des descriptions,
un seul <h1> par page, hiérarchie de titres sans saut, JSON-LD parsable,
présence des balises SEO obligatoires, cohérence du sitemap.
Sort en code 1 si une erreur est trouvée.
"""

import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERREURS = []
AVERTS = []


def err(f, m):
    ERREURS.append("%s : %s" % (f, m))


def avert(f, m):
    AVERTS.append("%s : %s" % (f, m))


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titres = []
        self.liens = []
        self.ids = set()
        self.jsonld = []
        self._in_ld = False
        self._in_title = False
        self.title = ""
        self.langs = []
        self.imgs_sans_alt = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.titres.append(int(tag[1]))
        elif tag == "a" and a.get("href"):
            self.liens.append(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld = True
        elif tag == "title":
            self._in_title = True
        elif tag == "html":
            self.langs.append(a.get("lang", ""))
        elif tag == "img" and "alt" not in a:
            self.imgs_sans_alt += 1

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_ld = False
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_ld:
            self.jsonld.append(data)
        if self._in_title:
            self.title += data


def pages():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "tools", "node_modules")]
        for fn in sorted(filenames):
            if fn.endswith(".html"):
                yield os.path.relpath(os.path.join(dirpath, fn), ROOT)


def main():
    titres_vus = {}
    descs_vues = {}
    fichiers = list(pages())
    if not fichiers:
        err("(global)", "aucun fichier HTML trouvé — lancez d'abord tools/build.py")

    ids_par_page = {}
    parsed = {}

    for rel in fichiers:
        raw = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        p = Page()
        p.feed(raw)
        parsed[rel] = p
        ids_par_page[rel] = p.ids

        # balises obligatoires
        for balise, motif in [
            ("meta description", r'<meta name="description" content="([^"]{40,300})"'),
            ("canonical", r'<link rel="canonical" href="https://'),
            ("og:title", r'<meta property="og:title"'),
            ("og:image", r'<meta property="og:image"'),
            ("twitter:card", r'<meta name="twitter:card"'),
            ("viewport", r'<meta name="viewport"'),
        ]:
            if not re.search(motif, raw):
                err(rel, "balise manquante ou invalide : " + balise)

        if p.langs != ["fr-BE"]:
            err(rel, "attribut lang attendu fr-BE, trouvé %r" % p.langs)

        # titre unique
        t = p.title.strip()
        if not t:
            err(rel, "<title> vide")
        elif len(t) > 95:
            avert(rel, "<title> de %d caractères (> 95)" % len(t))
        if t in titres_vus:
            err(rel, "<title> identique à %s" % titres_vus[t])
        titres_vus[t] = rel

        m = re.search(r'<meta name="description" content="([^"]*)"', raw)
        if m:
            d = m.group(1)
            if len(d) > 175:
                avert(rel, "meta description de %d caractères (> 175)" % len(d))
            if d in descs_vues:
                err(rel, "meta description identique à %s" % descs_vues[d])
            descs_vues[d] = rel

        # structure de titres
        h1 = p.titres.count(1)
        if h1 != 1:
            err(rel, "%d élément(s) h1 (il en faut exactement 1)" % h1)
        prec = 0
        for n in p.titres:
            if prec and n > prec + 1:
                err(rel, "saut de niveau de titre : h%d après h%d" % (n, prec))
            prec = n

        # JSON-LD
        for bloc in p.jsonld:
            try:
                json.loads(bloc)
            except Exception as e:
                err(rel, "JSON-LD invalide : %s" % e)

        if p.imgs_sans_alt:
            err(rel, "%d image(s) sans attribut alt" % p.imgs_sans_alt)

    # liens internes
    for rel in fichiers:
        base = os.path.dirname(rel)
        for href in parsed[rel].liens:
            if href.startswith(("http://", "https://", "mailto:", "#")):
                if href.startswith("#") and href[1:] and href[1:] not in ids_par_page[rel]:
                    err(rel, "ancre interne introuvable : " + href)
                continue
            cible, _, frag = href.partition("#")
            if not cible:
                continue
            chemin = os.path.normpath(os.path.join(base, cible))
            if not os.path.exists(os.path.join(ROOT, chemin)):
                err(rel, "lien mort : %s" % href)
            elif frag and chemin in ids_par_page and frag not in ids_par_page[chemin]:
                err(rel, "ancre introuvable dans %s : #%s" % (chemin, frag))

    # sitemap
    sm = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(sm):
        err("sitemap.xml", "absent")
    else:
        contenu = open(sm, encoding="utf-8").read()
        n = contenu.count("<url>")
        attendu = len([f for f in fichiers if "404" not in f])
        if n != attendu:
            avert("sitemap.xml", "%d URL pour %d pages indexables" % (n, attendu))

    # rapport
    print("Pages vérifiées : %d" % len(fichiers))
    for a in AVERTS:
        print("  ⚠︎  " + a)
    for e in ERREURS:
        print("  ✗  " + e)
    if not ERREURS:
        print("  ✓  aucune erreur")
    return 1 if ERREURS else 0


if __name__ == "__main__":
    sys.exit(main())
