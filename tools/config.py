# -*- coding: utf-8 -*-
"""Configuration et composants HTML de LE CABINET."""

SITE = {
    "nom": "Le Cabinet",
    "base": "https://ouaisfieu.github.io/surprise",
    "repo": "https://github.com/ouaisfieu/surprise",
    "repo_court": "github.com/ouaisfieu/surprise",
    "hub": "https://ouaisfieu.github.io/hub/",
    "updated": "2026-08-17",
    "updated_fr": "17 août 2026",
}

AVIS = (
    "Œuvre satirique. Le Cabinet n’existe pas, n’a jamais existé et ne vend rien. "
    "Les tarifs, eux, sont des faits publics et datés — "
    "<a href=\"__NOTES__\">ils sont tous sourcés ici</a>."
)


def label(t):
    return '<p class="label">%s</p>' % t


def note(tag, corps, variante=""):
    cls = "note" + (" note--" + variante if variante else "")
    return '<div class="%s"><span class="note__tag">%s</span>%s</div>' % (cls, tag, corps)


def bloc(titre, corps, href=None, kicker=None):
    k = '<p class="label" style="margin-bottom:.6rem">%s</p>' % kicker if kicker else ""
    inner = "%s<h3>%s</h3>%s" % (k, titre, corps)
    if href:
        return '<a class="bloc" href="%s">%s</a>' % (href, inner)
    return '<div class="bloc">%s</div>' % inner


def compteur(depuis, label_txt, note_txt):
    return (
        '<div class="compteur" data-depuis="%s">'
        '<p class="compteur__val" data-valeur>—</p>'
        '<p class="compteur__label">%s</p>'
        '<p class="compteur__note">%s</p></div>' % (depuis, label_txt, note_txt)
    )


def rangee(paires):
    lignes = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, v) for k, v in paires)
    return '<dl class="rangee">%s</dl>' % lignes


def temoin(citation, qui, quoi):
    return (
        '<figure class="temoin"><blockquote>%s</blockquote>'
        "<figcaption><b>%s</b>%s</figcaption></figure>" % (citation, qui, quoi)
    )


def prestation_fiche(p, gm):
    return """<article class="presta" id="{id}">
  <header class="presta__tete">
    <span class="presta__ref">{ref}</span>
    <h3 class="presta__nom">{nom}</h3>
    <span class="presta__prix">{prix}</span>
  </header>
  <p class="presta__accroche">{accroche}</p>
  <div class="presta__corps"><p>{detail}</p></div>
  <p class="presta__meta"><span><b>Délai&nbsp;:</b> {delai}</span><span><b>Gamme&nbsp;:</b> {gamme}</span></p>
  {note_cabinet}
  {note_source}
</article>""".format(
        id=p["id"], ref=p["ref"], nom=p["nom"], prix=p["prix"], accroche=p["accroche"],
        detail=p["detail"], delai=p["delai"], gamme=gm["nom"],
        note_cabinet=note("Remarque du Cabinet", "<p>%s</p>" % p["note"]),
        note_source=note(
            "Note de bas de page",
            "<p>%s</p><p><strong>Source&nbsp;:</strong> %s</p>" % (p["ancrage"], p["source"]),
            "hypothese" if p["id"] == "agenda" else "sourcee",
        ),
    )
