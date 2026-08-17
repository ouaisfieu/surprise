#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur statique de LE CABINET.

Le site livré est du HTML/CSS/JS pur. Ce script sert uniquement à ne pas
recopier huit fois l'en-tête, le bandeau satirique, le pied de page et les
balises SEO. Il n'est pas nécessaire pour servir le site.

    python3 tools/build.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import SITE, AVIS  # noqa: E402
from pages import PAGES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = [
    ("index.html", "Le Cabinet"),
    ("prestations.html", "Prestations"),
    ("devis.html", "Devis"),
    ("etudes-de-cas.html", "Études de cas"),
    ("garanties.html", "Garanties"),
    ("notes.html", "Notes"),
]


def abs_url(path):
    return SITE["base"].rstrip("/") + "/" + path.replace("index.html", "").lstrip("/")


def avis_html():
    return (
        '<div class="avis" role="note"><div class="wrap"><p><strong>Avis&nbsp;:</strong> %s</p></div></div>'
        % AVIS.replace("__NOTES__", "notes.html")
    )


def tete(path):
    items = "".join('<li><a href="%s">%s</a></li>' % (h, l) for h, l in NAV)
    return """<header class="tete">
  <div class="wrap tete__in">
    <a class="logo" href="index.html">
      <span class="logo__mot">Le Cabinet</span>
      <span class="logo__sub">Ingénierie de l’acceptabilité</span>
    </a>
    <nav class="nav" aria-label="Navigation principale">
      <ul>%s</ul>
    </nav>
    <button class="bascule" type="button" data-bascule aria-label="Changer de thème">☾</button>
  </div>
</header>""" % items


def ariane(trail):
    if not trail:
        return ""
    lis = ['<li><a href="index.html">Le Cabinet</a></li>']
    for label, href in trail[:-1]:
        lis.append('<li><a href="%s">%s</a></li>' % (href, label))
    lis.append('<li><span aria-current="page">%s</span></li>' % trail[-1][0])
    return '<nav class="ariane wrap" aria-label="Fil d\'Ariane"><ol>%s</ol></nav>' % "".join(lis)


def ariane_jsonld(trail):
    el = [{"@type": "ListItem", "position": 1, "name": "Le Cabinet", "item": SITE["base"] + "/"}]
    for n, (label, href) in enumerate(trail, start=2):
        el.append({"@type": "ListItem", "position": n, "name": label, "item": abs_url(href)})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def pied():
    def a(h, l):
        return '<li><a href="%s">%s</a></li>' % (h, l)
    return """<footer class="pied">
  <div class="wrap">
    <div class="grid grid--4">
      <div><h2>Prestations</h2><ul>%s</ul></div>
      <div><h2>Le Cabinet</h2><ul>%s</ul></div>
      <div><h2>Vérifier</h2><ul>%s</ul></div>
      <div><h2>Ailleurs</h2><ul>%s</ul></div>
    </div>
    <div class="pied__bas">
      <p><strong>Le Cabinet est une entreprise fictive.</strong> Ce site est une œuvre de satire
      politique. Il ne vend rien, ne collecte rien et n’a aucun client. Les montants, dates et
      procédures qui y figurent renvoient à des faits publics et sourcés, réunis sur la page
      <a href="notes.html">Notes</a>. Dernière mise à jour&nbsp;: %s.</p>
      <p>Aucun traqueur, aucun cookie, aucune requête vers un tiers. Code ouvert&nbsp;:
      <a href="%s">%s</a>. © <span data-annee>2026</span> — contenus sous licence CC BY 4.0,
      code sous licence MIT.</p>
    </div>
  </div>
</footer>""" % (
        "".join([
            a("prestations.html#extinction", "Gamme I — Extinction"),
            a("prestations.html#report", "Gamme II — Report"),
            a("prestations.html#acceptabilite", "Gamme III — Acceptabilité"),
            a("prestations.html#structure", "Gamme IV — Structure"),
        ]),
        "".join([
            a("garanties.html", "Nos garanties"),
            a("garanties.html#contenu", "Notre méthode"),
            a("etudes-de-cas.html", "Études de cas"),
            a("devis.html", "Établir un devis"),
        ]),
        "".join([
            a("notes.html", "Toutes les sources"),
            a("notes.html#contenu", "Pourquoi ce site existe"),
            a("mentions.html", "Mentions légales"),
        ]),
        "".join([
            '<li><a href="%s">Les autres publications</a></li>' % SITE["hub"],
            '<li><a href="%s">Le code de ce site</a></li>' % SITE["repo"],
        ]),
        SITE["updated_fr"],
        SITE["repo"],
        SITE["repo_court"],
    )


TMPL = """<!DOCTYPE html>
<html lang="fr-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="author" content="Ouaisfieu">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#f6f4ef" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0d1017" media="(prefers-color-scheme: dark)">

<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Le Cabinet — œuvre satirique">
<meta property="og:locale" content="fr_BE">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ogimage}">
<meta property="og:image:alt" content="Le Cabinet — satire politique belge">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogtitle}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ogimage}">

<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/cabinet.css">
<script>
/* Thème appliqué avant le premier rendu, pour éviter le flash. */
(function(){{try{{var t=localStorage.getItem('cabinet.theme');if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();
</script>
{jsonld}
</head>
<body>
<a class="skip-link" href="#contenu">Aller au contenu</a>
{avis}
{tete}
{ariane}
<main id="contenu">
{body}
</main>
{pied}
<script src="assets/js/core.js" defer></script>
{scripts}
</body>
</html>
"""


def render(page):
    trail = page.get("trail", [])
    blocs = list(page.get("jsonld", []))
    if trail:
        blocs.append(ariane_jsonld(trail))
    jsonld = "\n".join(
        '<script type="application/ld+json">%s</script>'
        % json.dumps(b, ensure_ascii=False, separators=(",", ":"))
        for b in blocs
    )
    scripts = "\n".join('<script src="%s" defer></script>' % s for s in page.get("scripts", []))
    return TMPL.format(
        title=page["title"],
        desc=page["desc"],
        canonical=abs_url(page["path"]),
        robots=page.get("robots", "index,follow,max-image-preview:large,max-snippet:-1"),
        ogtype=page.get("ogtype", "article"),
        ogtitle=page.get("ogtitle", page["title"]),
        ogimage=SITE["base"].rstrip("/") + "/assets/img/og.png",
        jsonld=jsonld,
        avis=avis_html(),
        tete=tete(page["path"]),
        ariane=ariane(trail),
        body=page["body"],
        pied=pied(),
        scripts=scripts,
    )


def write(path, text):
    full = os.path.join(ROOT, path)
    parent = os.path.dirname(full)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("  ✓", path)


def generer_prestations_js():
    """assets/data/prestations.js est généré depuis tools/donnees.py.

    Source unique : le catalogue statique et le générateur de devis ne peuvent
    pas diverger, et aucune prestation ne peut exister sans son ancrage.
    """
    import html as _html
    from donnees import PRESTATIONS, GAMMES

    def clean(v):
        return _html.unescape(v) if isinstance(v, str) else v

    p = [{k: clean(x) for k, x in item.items()} for item in PRESTATIONS]
    g = [{k: clean(x) for k, x in item.items()} for item in GAMMES]
    return (
        "/* ==========================================================================\n"
        "   LE CABINET — catalogue des prestations\n"
        "   FICHIER GÉNÉRÉ par tools/build.py depuis tools/donnees.py.\n"
        "   Ne pas modifier à la main. Chaque prestation porte obligatoirement son\n"
        "   champ `ancrage` : c'est la règle du projet, et elle est vérifiée au build.\n"
        "   ========================================================================== */\n\n"
        "window.PRESTATIONS = " + json.dumps(p, ensure_ascii=False, indent=2) + ";\n\n"
        "window.GAMMES = " + json.dumps(g, ensure_ascii=False, indent=2) + ";\n"
    )


def favicon():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
        '<rect width="32" height="32" rx="3" fill="#16223d"/>'
        '<path d="M8 9h16M8 16h16M8 23h9" stroke="#b99a5b" stroke-width="2.4" stroke-linecap="square"/>'
        "</svg>\n"
    )


def controler_ancrages():
    """Aucune prestation ne peut exister sans son fait. Vérifié au build."""
    from donnees import PRESTATIONS
    manquants = [
        p["id"] for p in PRESTATIONS
        if not p.get("ancrage") or not p.get("source") or not p.get("prix_reel")
    ]
    if manquants:
        raise SystemExit(
            "Construction refusée — prestation(s) sans ancrage documenté : " + ", ".join(manquants)
        )


def main():
    print("Construction de LE CABINET…")
    controler_ancrages()
    write("assets/data/prestations.js", generer_prestations_js())
    write("assets/img/favicon.svg", favicon())
    for page in PAGES:
        write(page["path"], render(page))

    urls = [
        "  <url><loc>{}</loc><lastmod>{}</lastmod><changefreq>{}</changefreq><priority>{}</priority></url>".format(
            abs_url(p["path"]), SITE["updated"], p.get("changefreq", "monthly"), p.get("priority", "0.7")
        )
        for p in PAGES if not p.get("robots", "").startswith("noindex")
    ]
    write(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n",
    )
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE["base"].rstrip("/"))
    write(".nojekyll", "")
    print("Terminé — %d pages." % len(PAGES))


if __name__ == "__main__":
    main()
