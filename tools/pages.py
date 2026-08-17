# -*- coding: utf-8 -*-
"""Les pages de LE CABINET."""

from config import SITE, note, bloc, compteur, rangee, temoin, prestation_fiche
from donnees import PRESTATIONS, GAMMES, COMPTEURS

BASE = SITE["base"].rstrip("/")


def _oeuvre(nom, desc, path, extra=None):
    """Balisage JSON-LD.

    Volontairement CreativeWork et jamais Organization, LocalBusiness, Service
    ni Offer : il ne doit exister aucune chance qu'un agrégateur, un moteur ou
    un modèle prenne ce site pour une entreprise réelle offrant des services
    réels. La satire vise un système, pas les lecteurs.
    """
    d = {
        "@context": "https://schema.org",
        "@type": "CreativeWork",
        "name": nom,
        "headline": nom,
        "genre": ["Satire", "Fiction politique"],
        "inLanguage": "fr-BE",
        "datePublished": SITE["updated"],
        "dateModified": SITE["updated"],
        "url": BASE + "/" + path.replace("index.html", ""),
        "creativeWorkStatus": "Œuvre de fiction satirique",
        "disambiguatingDescription":
            "Ce document est une satire. « Le Cabinet » est une entreprise fictive qui n’existe pas et "
            "ne propose aucun service. Les montants, dates et procédures cités renvoient à des faits "
            "publics et sourcés relatifs à la vie politique belge.",
        "description": desc,
        "isFamilyFriendly": True,
        "author": {"@type": "Organization", "name": "Ouaisfieu"},
        "about": [
            {"@type": "Thing", "name": "Particratie"},
            {"@type": "Thing", "name": "Corruption politique en Belgique"},
            {"@type": "Thing", "name": "État de droit"},
        ],
    }
    if extra:
        d.update(extra)
    return d


def _catalogue():
    out = []
    for g in GAMMES:
        items = [p for p in PRESTATIONS if p["gamme"] == g["id"]]
        out.append(
            '<section class="gamme" id="%s"><div class="gamme__tete">'
            '<span class="gamme__num" aria-hidden="true">%s</span>'
            '<h2 class="gamme__nom">%s</h2></div>'
            '<p class="gamme__chapo">%s</p>%s</section>'
            % (g["id"], g["num"], g["nom"], g["chapo"],
               "".join(prestation_fiche(p, g) for p in items))
        )
    return "".join(out)


def _tarifs_resume():
    lignes = []
    for g in GAMMES:
        for p in [x for x in PRESTATIONS if x["gamme"] == g["id"]]:
            lignes.append(
                '<tr><td><a href="prestations.html#%s">%s</a></td><td>%s</td>'
                '<td class="num">%s</td><td>%s</td></tr>'
                % (p["id"], p["nom"], g["nom"], p["prix"], p["delai"])
            )
    return (
        '<table><caption>Catalogue complet, au %s. Les tarifs sont fermes ; '
        'les faits qui les fixent sont sur la page <a href="notes.html">Notes</a>.</caption>'
        '<thead><tr><th scope="col">Prestation</th><th scope="col">Gamme</th>'
        '<th scope="col" class="num">Montant</th><th scope="col">Délai</th></tr></thead>'
        "<tbody>%s</tbody></table>" % (SITE["updated_fr"], "".join(lignes))
    )


def _notes_sourcees():
    lignes = []
    for g in GAMMES:
        for p in [x for x in PRESTATIONS if x["gamme"] == g["id"]]:
            lignes.append(
                '<div class="presta" id="note-%s">'
                '<header class="presta__tete"><span class="presta__ref">%s</span>'
                '<h3 class="presta__nom">%s</h3><span class="presta__prix">%s</span></header>'
                '<div class="presta__corps">'
                "<p><strong>Ce que le chiffre est réellement&nbsp;:</strong> %s</p>"
                "<p>%s</p>"
                "<p><strong>Source&nbsp;:</strong> %s</p></div></div>"
                % (p["id"], p["ref"], p["nom"], p["prix"], p["prix_reel"], p["ancrage"], p["source"])
            )
    return "".join(lignes)


# ----------------------------------------------------------------- accueil --

ACCUEIL = {
    "path": "index.html",
    "title": "Le Cabinet — ingénierie de l’acceptabilité politique",
    "ogtitle": "Le Cabinet — nous ne changeons pas le système, nous le rendons supportable",
    "desc": "Satire. Le site vitrine d’un cabinet de conseil fictif qui vend l’étouffement de crise aux "
            "responsables politiques belges. Chaque tarif est un fait public et sourcé.",
    "ogtype": "website",
    "priority": "1.0",
    "changefreq": "monthly",
    "jsonld": [_oeuvre(
        "Le Cabinet — ingénierie de l’acceptabilité politique",
        "Satire sous forme de site vitrine d’un cabinet de conseil fictif. Le catalogue tarifé renvoie, "
        "prestation par prestation, à des faits documentés de la vie politique belge.",
        "index.html",
    )],
    "body": """
<section class="hero wrap">
  <p class="label">Conseil aux décideurs publics · Bruxelles · depuis 1989</p>
  <h1>Nous ne changeons pas le système.<br>Nous le rendons supportable.</h1>
  <p class="chapeau">Le Cabinet accompagne les responsables politiques belges dans la gestion des
  difficultés qui n’ont pas de solution — seulement un traitement. Nous n’enfreignons aucune règle.
  Nous n’en avons jamais eu besoin&nbsp;: c’est très exactement notre proposition de valeur.</p>
  <div class="btns">
    <a class="btn" href="devis.html">Établir un devis confidentiel</a>
    <a class="btn btn--creux" href="prestations.html">Consulter le catalogue</a>
  </div>
  <p class="devise">« Aucune reconnaissance de culpabilité. »</p>
</section>

<section class="section section--rule wrap">
  <h2>Nos indicateurs de performance</h2>
  <p class="chapeau">Ils se mettent à jour tout seuls. C’est la principale qualité de notre modèle
  d’affaires&nbsp;: il ne demande aucun entretien.</p>
  <div class="grid grid--4" style="margin-top:2rem">
    __COMPTEURS__
  </div>
  <p style="margin-top:1.6rem;font-size:.86rem;color:var(--muted)">Chaque compteur part d’une date
  publique. Le détail est sur la page <a href="notes.html">Notes</a>.</p>
</section>

<section class="section section--rule wrap">
  <h2>Quatre gammes, douze prestations</h2>
  <div class="grid grid--2" style="margin-top:2rem">
    __GAMMES__
  </div>
  <div class="btns">
    <a class="btn btn--creux" href="prestations.html">Le catalogue complet et ses tarifs</a>
  </div>
</section>

<section class="section section--rule wrap">
  <h2>Notre différence</h2>
  <div class="grid grid--3" style="margin-top:2rem">
    <div class="bloc">
      <h3>La légalité intégrale</h3>
      <p>Aucune de nos prestations ne constitue une infraction. Nos concurrents vendent du risque&nbsp;;
      nous vendons son absence. Ce que nous mobilisons, ce sont des dispositifs votés, publiés au
      Moniteur, et parfaitement opposables.</p>
    </div>
    <div class="bloc">
      <h3>Le temps comme matière première</h3>
      <p>Nous ne faisons presque jamais disparaître un problème. Nous le déplaçons vers un exercice
      budgétaire où il ne sera plus le vôtre. Nos meilleures prestations n’exigent aucune action&nbsp;:
      seulement de la constance.</p>
    </div>
    <div class="bloc">
      <h3>La discrétion structurelle</h3>
      <p>Le Cabinet ne conserve aucune archive. Ce n’est pas une politique interne&nbsp;: c’est la
      conséquence mécanique de nos méthodes. Ce qui ne fait pas l’objet d’un vote ne laisse pas de
      trace, donc pas de responsable.</p>
    </div>
  </div>
</section>

<section class="section section--rule wrap">
  <h2>Ils nous ont fait confiance</h2>
  <div class="grid grid--2" style="margin-top:2rem">
    __TEMOINS__
  </div>
  <p style="margin-top:1.4rem;font-size:.86rem;color:var(--muted)">Témoignages recueillis auprès de
  clients dont l’anonymat fait partie de la prestation. Ces personnes n’existent pas&nbsp;; les
  situations qu’elles décrivent sont documentées sur la page <a href="etudes-de-cas.html">Études de
  cas</a>.</p>
</section>

<section class="section section--rule wrap">
  <h2>Avant de nous contacter</h2>
  <p class="chapeau">Ce site est une satire. Le Cabinet n’existe pas. Les douze prestations de son
  catalogue, en revanche, décrivent des mécanismes réels du système politique belge, et chaque tarif
  affiché est un montant public et daté.</p>
  <p>522 500 euros, c’est ce qu’un homme d’affaires a personnellement payé pour éteindre son volet pénal,
  cinq semaines après l’entrée en vigueur d’une loi votée par amendement sans débat en commission.
  1,6 million d’euros, c’est ce qu’une banque a payé en mai 2026 pour éviter un procès sans reconnaître
  aucune culpabilité. Zéro euro, c’est le coût de l’asphyxie d’un contre-pouvoir&nbsp;: il suffit de ne
  pas dépenser.</p>
  <p>Nous n’avons rien inventé. Nous avons mis des prix.</p>
  <div class="btns">
    <a class="btn" href="notes.html">Toutes les sources, ligne par ligne</a>
    <a class="btn btn--creux" href="mentions.html">Mentions légales</a>
  </div>
</section>
""",
}

# ------------------------------------------------------------- prestations --

PRESTATIONS_PAGE = {
    "path": "prestations.html",
    "title": "Catalogue et tarifs — Le Cabinet",
    "ogtitle": "Le catalogue : douze prestations, de 0 € à 1,6 million",
    "desc": "Satire. Douze prestations tarifées d’étouffement de crise politique, de la transaction "
            "pénale à l’asphyxie budgétaire d’un contre-pouvoir. Chaque prix est un fait sourcé.",
    "trail": [("Prestations", "prestations.html")],
    "priority": "0.95",
    "jsonld": [_oeuvre(
        "Catalogue et tarifs du Cabinet",
        "Douze prestations satiriques tarifées, chacune adossée à un fait documenté de la vie "
        "politique belge : transaction pénale, dotation publique, ordre de liste, asphyxie budgétaire.",
        "prestations.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Catalogue général · exercice 2026</p>
  <h1>Nos prestations</h1>
  <p class="chapeau">Quatre gammes. Douze interventions. Aucune infraction. Les tarifs indiqués sont
  fermes et correspondent à des montants réellement acquittés, ou réellement économisés, dans des
  dossiers publics.</p>
</section>

<section class="section wrap">
  __RESUME__
</section>

<section class="section section--rule wrap">
  __CATALOGUE__
</section>

<section class="section section--rule wrap">
  <h2>Vous ne savez pas ce qu’il vous faut</h2>
  <p class="chapeau">C’est le cas de la plupart de nos clients au moment du premier contact. Quatre
  questions suffisent à établir une recommandation.</p>
  <div class="btns">
    <a class="btn" href="devis.html">Établir mon devis</a>
    <a class="btn btn--creux" href="notes.html">Vérifier d’où viennent ces chiffres</a>
  </div>
</section>
""",
}

# -------------------------------------------------------------------- devis --

DEVIS_PAGE = {
    "path": "devis.html",
    "title": "Établir un devis confidentiel — Le Cabinet",
    "ogtitle": "Établissez votre devis : quatre questions, une recommandation",
    "desc": "Satire interactive. Quatre questions sur votre situation politique, et le Cabinet établit "
            "un devis : prestation, montant, délai, et ce que vous perdez vraiment.",
    "trail": [("Devis", "devis.html")],
    "priority": "0.95",
    "scripts": ["assets/data/prestations.js", "assets/data/devis.js", "assets/js/devis.js"],
    "jsonld": [_oeuvre(
        "Établir un devis confidentiel",
        "Questionnaire satirique en quatre questions produisant un devis fictif d’étouffement de crise, "
        "assorti de la source réelle du montant proposé.",
        "devis.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Entretien préalable · sans engagement</p>
  <h1>Établir un devis</h1>
  <p class="chapeau">Quatre questions. Vos réponses ne quittent pas votre navigateur — nous n’en avons
  pas besoin, et leur conservation constituerait précisément le genre de trace que nous vous aidons à
  ne pas produire.</p>
</section>

<section class="section wrap">
  <div data-devis aria-live="polite">
    <div class="bloc">
      <h2 style="margin-top:0">Le questionnaire nécessite JavaScript</h2>
      <p>Les douze prestations et leurs tarifs restent intégralement lisibles sur la page
      <a href="prestations.html">Catalogue</a>, et toutes leurs sources sur la page
      <a href="notes.html">Notes</a>.</p>
    </div>
  </div>
</section>

<section class="section section--rule wrap">
  <h2>Comment nous établissons une recommandation</h2>
  <p>Aucun tirage aléatoire n’intervient&nbsp;: à réponses identiques, devis identique. Chaque réponse
  pondère les douze prestations du catalogue, et celle qui obtient le total le plus élevé vous est
  proposée. Le montant des honoraires dépend de ce total, c’est-à-dire de votre degré d’urgence — ce
  qui est, nous en convenons, la définition même d’un conflit d’intérêts.</p>
  <p>La dernière question du formulaire est la seule qui ait un intérêt analytique. Elle vous demande
  ce que vous refusez de perdre. Nos clients répondent «&nbsp;ma liberté&nbsp;» lorsqu’un juge est déjà
  saisi, et «&nbsp;ma place sur la liste&nbsp;» dans tous les autres cas.</p>
  <div class="btns">
    <a class="btn btn--creux" href="etudes-de-cas.html">Voir des situations réelles</a>
  </div>
</section>
""",
}

# ------------------------------------------------------------ études de cas --

ETUDES = {
    "path": "etudes-de-cas.html",
    "title": "Études de cas — Le Cabinet",
    "ogtitle": "Quatre dossiers, dont un que nous avons refusé",
    "desc": "Satire. Quatre situations archétypales traitées par un cabinet fictif : le mandataire "
            "local, l’établissement financier, l’État membre, et le dossier que nous avons décliné.",
    "trail": [("Études de cas", "etudes-de-cas.html")],
    "priority": "0.9",
    "jsonld": [_oeuvre(
        "Études de cas du Cabinet",
        "Quatre situations archétypales de gestion de crise politique, sans personne nommée, chacune "
        "adossée à un précédent public documenté.",
        "etudes-de-cas.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Références · anonymisées par construction</p>
  <h1>Études de cas</h1>
  <p class="chapeau">Aucune personne réelle n’est décrite dans ces pages. Les quatre situations sont
  des archétypes&nbsp;; les précédents qui les rendent crédibles, eux, sont datés et sourcés en fin de
  chaque dossier.</p>
</section>

<section class="section wrap">
  <article class="presta">
    <h2>Dossier I — Le mandataire local</h2>
    <p class="chapeau">Un élu siège dans onze conseils d’administration d’organismes publics ou
    para-publics. Il n’a enfreint aucune règle. Il ne sait pas répondre à la question «&nbsp;que
    faites-vous exactement dans le sixième&nbsp;?&nbsp;»</p>
    __R1__
    <p>Nous avons recommandé une prestation de gamme III. Le mandataire a quitté ses fonctions dans un
    communiqué évoquant des raisons personnelles, publié un vendredi à seize heures. La séquence était
    close en dix jours. Le mécanisme qui l’avait désigné dans ces onze conseils n’a pas été modifié, et
    a depuis désigné quelqu’un d’autre.</p>
    __N1__
  </article>

  <article class="presta">
    <h2>Dossier II — L’établissement financier</h2>
    <p class="chapeau">Une banque figure au dossier d’une instruction pour blanchiment visant une
    personnalité publique. Le procès approche. Ses conseils estiment les chances d’acquittement
    correctes, et le coût réputationnel d’un procès public inacceptable.</p>
    __R2__
    <p>Prestation de gamme I. L’établissement a versé une somme, éteint les poursuites le concernant, et
    n’a reconnu aucune culpabilité. Le mécanisme employé avait été introduit dans le droit belge quinze
    ans plus tôt, par voie d’amendement, sans débat en commission — à une époque où la personnalité
    publique concernée exerçait des responsabilités gouvernementales.</p>
    __N2__
  </article>

  <article class="presta">
    <h2>Dossier III — L’État membre</h2>
    <p class="chapeau">Notre client était un pays. Il faisait l’objet d’une procédure de non-conformité
    renforcée devant une organisation dont il est membre fondateur, et hébergeait par ailleurs les
    institutions qui exigent des autres ce qu’il n’applique pas chez lui.</p>
    __R3__
    <p>Prestation de gamme III, complétée d’un abonnement de gamme II. Deux dispositions ont été
    adoptées&nbsp;: un délai d’attente pour les anciens ministres, et un accès restreint aux
    déclarations de patrimoine réservé à un organe assermenté. Ni le financement des partis, ni le
    contrôle de ce financement, ni le lieu où se prennent les décisions n’ont été touchés. La procédure
    a été désactivée. Le client nous a recontactés au cycle d’évaluation suivant.</p>
    __N3__
  </article>

  <article class="presta">
    <h2>Dossier IV — Celui que nous avons refusé</h2>
    <p class="chapeau">Une femme de cinquante-trois ans nous a écrit. Elle attendait depuis quatre ans
    une décision judiciaire dans un litige qui l’opposait à une administration. Elle avait lu notre
    page d’accueil et souhaitait acquérir la prestation EXT-901, «&nbsp;Le Classement vertical&nbsp;»,
    afin que son propre dossier, lui, cesse d’être classé.</p>
    __R4__
    <p>Nous avons dû décliner. Notre prestation la moins chère — zéro euro — n’est pas disponible à
    l’unité pour les particuliers&nbsp;: elle s’obtient en votant les budgets, pas en les payant. Nous
    lui avons répondu qu’elle en était déjà bénéficiaire, du mauvais côté, et depuis quatre ans.</p>
    <p>C’est le seul dossier de ce site pour lequel Le Cabinet a refusé un client. Ce n’est pas parce
    qu’il était pauvre. C’est parce qu’il n’avait rien à étouffer.</p>
    __N4__
  </article>
</section>

<section class="section section--rule wrap">
  <h2>Ce que ces quatre dossiers ont en commun</h2>
  <p class="chapeau">Rien d’illégal, dans aucun des quatre. C’est l’unique point que ce site cherche à
  établir, et il n’a pas besoin d’être démontré&nbsp;: il suffit de mettre les tarifs à côté.</p>
  <div class="btns">
    <a class="btn" href="notes.html">Les sources de chaque dossier</a>
    <a class="btn btn--creux" href="devis.html">Établir votre propre devis</a>
  </div>
</section>
""",
}

# ---------------------------------------------------------------- garanties --

GARANTIES = {
    "path": "garanties.html",
    "title": "Garanties, méthode et équipe — Le Cabinet",
    "ogtitle": "Nos garanties : ce que nous ne promettons jamais",
    "desc": "Satire. Les cinq garanties d’un cabinet fictif d’étouffement de crise, sa méthode en trois "
            "principes, et une équipe composée entièrement d’archétypes.",
    "trail": [("Garanties", "garanties.html")],
    "priority": "0.8",
    "jsonld": [_oeuvre(
        "Garanties, méthode et équipe du Cabinet",
        "Pages institutionnelles satiriques : garanties, méthode et équipe d’un cabinet de conseil "
        "fictif en gestion de crise politique.",
        "garanties.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Engagements contractuels</p>
  <h1>Nos garanties</h1>
  <p class="chapeau">Un cabinet sérieux se reconnaît moins à ce qu’il promet qu’à ce qu’il refuse de
  promettre. Voici les deux listes.</p>
</section>

<section class="section wrap">
  <h2>Ce que nous garantissons</h2>
  <ul class="liste-nue">
    <li><strong>Aucune reconnaissance de culpabilité.</strong> Elle ne figure dans aucun de nos
    livrables. Ce n’est pas une clause de style&nbsp;: c’est la définition même de l’instrument
    principal de notre gamme I.</li>
    <li><strong>Aucune infraction.</strong> Nous ne mobilisons que des dispositifs votés et publiés.
    Un client qui nous demande de sortir de la légalité est réorienté vers un confrère&nbsp;; nous
    n’en connaissons pas, et cela n’a jamais posé de difficulté.</li>
    <li><strong>Aucune trace.</strong> Nos meilleures prestations ne produisent ni vote, ni arrêté, ni
    procès-verbal. Ce qui n’est pas décidé ne peut être reproché.</li>
    <li><strong>Aucune archive.</strong> Le Cabinet ne conserve rien. Nos clients apprécient. Nos
    anciens clients, qui aimeraient parfois prouver ce qu’ils ont demandé, apprécient moins.</li>
    <li><strong>Aucune exclusivité partisane.</strong> Nous travaillons avec toutes les formations
    représentées. C’est une position éthique&nbsp;: nous refusons de faire de la politique.</li>
  </ul>

  <h2>Ce que nous ne garantissons pas</h2>
  <ul class="liste-nue">
    <li><strong>Que vous ayez raison.</strong> Ce n’est pas notre métier et cela n’a jamais influé sur
    nos tarifs, dans un sens ni dans l’autre.</li>
    <li><strong>Que le problème disparaisse.</strong> Nous le déplaçons vers un exercice où il ne sera
    plus le vôtre. C’est différent, et c’est ce que vous achetez.</li>
    <li><strong>Que vous soyez réélu.</strong> Nos prestations de gamme IV augmentent significativement
    vos chances. Elles ne les garantissent pas, et nous facturons quand même.</li>
    <li><strong>Que le dispositif ne se retourne pas contre vous.</strong> L’outil que vous faites voter
    aujourd’hui protégera quelqu’un d’autre dans quinze ans. Statistiquement, ce sera votre adversaire.
    Statistiquement, ce sera aussi vous.</li>
  </ul>
</section>

<section class="section section--rule wrap">
  <h2>Notre méthode</h2>
  <div class="grid grid--3" style="margin-top:2rem">
    <div class="bloc">
      <h3>1. Ne jamais refuser</h3>
      <p>Un refus produit un vote, un vote produit une trace, une trace produit un responsable. On
      n’oppose pas un non&nbsp;: on invoque l’urgence budgétaire, la complexité institutionnelle, la
      nécessité d’une concertation. Ces trois arguments sont vrais, ce qui les rend inattaquables.</p>
    </div>
    <div class="bloc">
      <h3>2. Concéder le visible</h3>
      <p>Le symbolique se rend, le procédural se garde. Un registre non contraignant, un plafond de
      rémunération, une démission «&nbsp;pour raisons personnelles&nbsp;» — chacune de ces concessions
      referme une séquence sans modifier un seul mécanisme de désignation.</p>
    </div>
    <div class="bloc">
      <h3>3. Laisser le temps facturer</h3>
      <p>Notre prestation la plus efficace coûte zéro euro et prend dix ans. Elle consiste à ne pas
      dépenser. Aucun client n’a jamais eu à défendre publiquement une ligne budgétaire qu’il n’avait
      pas augmentée.</p>
    </div>
  </div>
</section>

<section class="section section--rule wrap">
  <h2>L’équipe</h2>
  <p class="chapeau">Quatre profils, aucun nom. Ce ne sont pas des personnes&nbsp;: ce sont des
  fonctions, et elles existent dans chaque appareil politique du pays.</p>
  <div class="grid grid--2" style="margin-top:2rem">
    <div class="bloc">
      <h3>L’ancien chef de cabinet</h3>
      <p>Vingt-deux ans en cabinet ministériel, trois portefeuilles, deux familles politiques. Il est
      passé au privé sans délai d’attente, parce qu’aucun texte fédéral n’en impose. Il connaît le nom
      du fonctionnaire qui rédige réellement les arrêtés, dans chaque administration. C’est notre actif
      le plus valorisé et le plus impossible à remplacer.</p>
    </div>
    <div class="bloc">
      <h3>La spécialiste des délais</h3>
      <p>Elle ne plaide pas. Elle calcule. Prescription, saisine, recevabilité, ordre du jour des
      commissions, calendrier des cycles d’évaluation internationaux. Elle sait à un mois près quand un
      dossier cesse d’être un problème, et son travail consiste uniquement à faire tenir votre mandat
      jusque-là.</p>
    </div>
    <div class="bloc">
      <h3>Le rédacteur d’amendements</h3>
      <p>Il écrit court. Son record personnel est une disposition de trente-huit mots, introduite en
      commission un jeudi soir dans un texte portant sur autre chose, et dont les effets se mesurent
      encore quinze ans plus tard. Il considère que la nuit du jeudi est le meilleur créneau
      législatif du pays et il n’a jamais été contredit.</p>
    </div>
    <div class="bloc">
      <h3>Le stagiaire</h3>
      <p>Il est ici pour six mois, non rémunérés, dans le cadre d’une convention. Il lit les rapports
      que personne ne lit. C’est lui qui a repéré que huit recommandations sur vingt-deux avaient été
      traitées, et que ce chiffre n’avait pas bougé d’un cycle à l’autre. Nous ne l’avons pas embauché.
      Nous avons trouvé le chiffre très utile.</p>
    </div>
  </div>
</section>

<section class="section section--rule wrap">
  <h2>Honoraires</h2>
  __HONORAIRES__
  <p style="margin-top:1.4rem">Nos honoraires sont indexés sur le degré d’urgence du client, c’est-à-dire
  sur sa perte de marge de négociation. Nous avons conscience qu’il s’agit de la définition exacte d’un
  conflit d’intérêts. Nous l’avons signalé à nos clients, qui ont trouvé la remarque intéressante, puis
  ont signé.</p>
  <div class="btns">
    <a class="btn" href="devis.html">Établir un devis</a>
    <a class="btn btn--creux" href="notes.html">Vérifier nos chiffres</a>
  </div>
</section>
""",
}

# -------------------------------------------------------------------- notes --

NOTES = {
    "path": "notes.html",
    "title": "Notes — d’où vient chaque chiffre de ce site | Le Cabinet",
    "ogtitle": "Notes : les douze tarifs et leurs sources, ligne par ligne",
    "desc": "La page qui lève le masque. Chacun des douze tarifs du Cabinet renvoie à un fait public "
            "et daté de la vie politique belge : montants, arrêts, rapports, dates de vote.",
    "trail": [("Notes", "notes.html")],
    "priority": "1.0",
    "jsonld": [_oeuvre(
        "Notes — d’où vient chaque chiffre",
        "Appareil de notes du site satirique Le Cabinet : chaque tarif fictif est rattaché au fait "
        "public, daté et sourcé qui le fixe.",
        "notes.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Appareil critique</p>
  <h1>Notes</h1>
  <p class="chapeau">Ici, le site s’arrête de jouer. Chacun des douze tarifs affichés dans le catalogue
  correspond à un fait public, daté et vérifiable. Cette page les donne un par un, avec ce que le
  chiffre est réellement et d’où il vient.</p>
</section>

<section class="section wrap">
  <h2>Pourquoi ce site existe</h2>
  <p>Il existe déjà, dans cette constellation, plus de cent quatre-vingts publications sérieuses,
  sourcées et documentées sur la démocratie belge. Elles sont lues par des gens qui étaient déjà
  d’accord. C’est le sort ordinaire de la documentation civique&nbsp;: elle a raison, et elle
  n’atteint personne.</p>
  <p>Le Cabinet fait le pari inverse. Les mêmes faits, portés par leur exact contraire de forme&nbsp;:
  une plaquette commerciale, un catalogue tarifé, un devis imprimable. Le montant de 522 500 euros ne
  produit aucun effet dans un rapport. Placé en face d’une prestation, dans une grille de prix, il en
  produit un — et c’est le même chiffre, avec la même source.</p>
  <p>La blague, ici, c’est la note de bas de page. Tout le reste n’est qu’un dispositif pour vous
  amener à la lire.</p>

  <h2>Les trois règles que ce site s’impose</h2>
  <ul class="liste-nue">
    <li><strong>Aucun tarif sans fait.</strong> Une prestation ne peut entrer au catalogue que si son
    prix renvoie à un montant réellement acquitté, réellement économisé, ou nul de manière
    démontrable. Une seule prestation du catalogue déroge&nbsp;: elle est explicitement signalée comme
    hypothèse, et elle est signalée deux fois.</li>
    <li><strong>Aucune personne vivante nommée.</strong> Les études de cas sont des archétypes. Les
    faits cités relèvent de décisions publiées, de rapports d’institutions et d’articles de presse
    datés&nbsp;; ils décrivent des mécanismes, jamais des intentions individuelles.</li>
    <li><strong>Aucun indice composite.</strong> Ce site ne produit pas de score de santé démocratique.
    Chaque chiffre mesure une seule grandeur, avec son échelle explicitée.</li>
  </ul>
</section>

<section class="section section--rule wrap">
  <h2>Les douze tarifs et leurs sources</h2>
  <p class="chapeau">Dans l’ordre du catalogue.</p>
  __NOTES__
</section>

<section class="section section--rule wrap">
  <h2>Les compteurs de la page d’accueil</h2>
  __COMPTEURS_NOTES__
</section>

<section class="section section--rule wrap">
  <h2>Sources générales</h2>
  <ul class="liste-nue">
    <li>Commission européenne, rapport annuel sur l’état de droit, <strong>17 juillet 2026</strong>.</li>
    <li>GRECO (Conseil de l’Europe), cinquième cycle d’évaluation&nbsp;: deuxième rapport de conformité
    (mars 2024) et addendum GrecoRC5(2025) de <strong>novembre 2025</strong>.</li>
    <li>Mémorandum commun de la Cour constitutionnelle, de la Cour de cassation et du Conseil d’État,
    <strong>juillet 2024</strong>.</li>
    <li>Cour constitutionnelle, arrêt <strong>83/2016</strong> (contrôle juridictionnel de la
    transaction pénale)&nbsp;; loi du <strong>14 avril 2011</strong>&nbsp;; loi Dhoore du
    <strong>4 juillet 1989</strong>.</li>
    <li>Conseil d’État, arrêt de suspension du <strong>27 mars 2026</strong>.</li>
    <li>Presse&nbsp;: RTBF, VRT NWS, La Libre, L’Avenir, Le Vif / Trends-Tendances, DH/Les Sports+,
    L-Post — notamment sur la transaction du <strong>5 mai 2026</strong>.</li>
    <li>Travaux de synthèse&nbsp;: «&nbsp;Particratie et démocratie en Belgique&nbsp;», «&nbsp;Failles
    systémiques de la Belgique&nbsp;», «&nbsp;Conformité GRECO règle 32&nbsp;», «&nbsp;Crise de
    séparation des pouvoirs&nbsp;», «&nbsp;Quarante ans de scandales belges, 1988-2026&nbsp;».</li>
  </ul>

  <h2>Pour lire la version sérieuse</h2>
  <p>Ce site est le versant satirique d’un travail documentaire beaucoup plus large. Si les chiffres
  de cette page vous intéressent davantage que les blagues qui les entourent — ce qui serait la
  réaction souhaitable — l’ensemble des publications est réuni sur le
  <a href="__HUB__">hub</a>.</p>
  <div class="btns">
    <a class="btn" href="__HUB__">Les autres publications</a>
    <a class="btn btn--creux" href="mentions.html">Mentions légales</a>
  </div>
</section>
""",
}

# ----------------------------------------------------------------- mentions --

MENTIONS = {
    "path": "mentions.html",
    "title": "Mentions légales — Le Cabinet",
    "ogtitle": "Mentions légales : ce site est une satire, et voici pourquoi c’est dit ici",
    "desc": "Mentions légales du site satirique Le Cabinet : nature de l’œuvre, absence de personnes "
            "réelles, traitement des données, licences et droit de réponse.",
    "trail": [("Mentions légales", "mentions.html")],
    "priority": "0.5",
    "jsonld": [_oeuvre(
        "Mentions légales du Cabinet",
        "Mentions légales et note d’intention du site satirique Le Cabinet.",
        "mentions.html",
    )],
    "body": """
<section class="hero hero--mince wrap">
  <p class="label">Informations légales</p>
  <h1>Mentions légales</h1>
  <p class="chapeau">C’est la seule page de ce site qui ne joue pas du tout. Elle est écrite au premier
  degré, du premier mot au dernier.</p>
</section>

<section class="section wrap prose">
  <h2>Nature de la publication</h2>
  <p><strong>Le Cabinet est une entreprise fictive.</strong> Elle n’existe pas, n’a jamais existé, n’a
  aucun salarié, aucun client, aucun local, aucun numéro d’entreprise, et ne propose aucun service. Le
  présent site est une œuvre de satire politique. Il ne constitue ni une offre commerciale, ni un
  conseil juridique, ni une incitation à quoi que ce soit.</p>
  <p>Le balisage sémantique du site est volontairement déclaré en <code>CreativeWork</code> avec le
  genre <em>Satire</em>, et jamais en <code>Organization</code>, <code>LocalBusiness</code>,
  <code>Service</code> ou <code>Offer</code>. Il ne doit exister aucune chance qu’un moteur de
  recherche, un agrégateur ou un système automatisé présente ce site comme une entreprise réelle.</p>

  <h2>Personnes</h2>
  <p>Aucune personne physique vivante n’est nommée sur ce site. Les quatre profils de la page
  «&nbsp;Garanties&nbsp;» et les quatre dossiers de la page «&nbsp;Études de cas&nbsp;» sont des
  archétypes construits&nbsp;: toute ressemblance avec une personne déterminée serait fortuite et
  n’est pas recherchée.</p>
  <p>Les faits cités relèvent de décisions de justice publiées, de rapports d’institutions publiques et
  d’articles de presse datés. Ils sont rapportés pour décrire des <em>mécanismes</em> — un dispositif
  légal, une pratique administrative, une trajectoire budgétaire — et non pour imputer une intention à
  quiconque. La liste complète figure sur la page <a href="notes.html">Notes</a>.</p>

  <h2>Erreurs et droit de réponse</h2>
  <p>Un chiffre inexact, une date fausse, une source périmée, une formulation qui laisserait entendre
  une accusation personnelle&nbsp;: ce sont des erreurs, et elles seront corrigées en priorité sur tout
  le reste. Ouvrez une issue ou une pull request sur <a href="__REPO__">__REPO_COURT__</a>.</p>
  <p>Toute personne qui s’estimerait visée peut demander une correction ou l’ajout de sa réponse par la
  même voie. La demande sera traitée avant les autres.</p>

  <h2>Données personnelles</h2>
  <p>Ce site ne collecte rien. Aucun traqueur, aucune analytique, aucun cookie publicitaire, aucune
  requête vers un domaine tiers, aucun formulaire de contact. Les réponses au questionnaire de devis
  ne quittent jamais votre navigateur et ne sont enregistrées nulle part&nbsp;: le devis est calculé
  localement, en mémoire, et disparaît quand vous fermez l’onglet.</p>
  <p>La seule chose conservée est votre préférence de thème clair ou sombre, dans le
  <code>localStorage</code> de votre navigateur, sur votre appareil. Elle n’est transmise à personne.</p>

  <h2>Accessibilité</h2>
  <p>Un seul <code>h1</code> par page, hiérarchie de titres sans saut, repères ARIA, fil d’Ariane,
  navigation clavier complète, lien d’évitement, contrastes vérifiés dans les deux thèmes, animations
  désactivées si <code>prefers-reduced-motion</code>. L’intégralité du contenu textuel est lisible sans
  JavaScript&nbsp;; seul le questionnaire de devis en dépend, et il indique où lire les mêmes contenus.</p>

  <h2>Hébergement et licence</h2>
  <p>Site statique hébergé par GitHub Pages. Code source ouvert sous licence <strong>MIT</strong>,
  contenus rédactionnels sous <strong>CC BY 4.0</strong>. Les données chiffrées appartiennent à leurs
  producteurs respectifs et sont citées avec leur source.</p>

  <h2>Une dernière chose</h2>
  <p>Si vous êtes arrivé jusqu’ici en cherchant les coordonnées du Cabinet pour lui confier un dossier,
  c’est que la satire a atteint sa cible et manqué son but en même temps. Il n’y a pas de numéro de
  téléphone. Il y a une page de <a href="notes.html">notes</a>, et elle est plus utile.</p>
</section>
""",
}

PAGE404 = {
    "path": "404.html",
    "title": "Dossier introuvable — Le Cabinet",
    "desc": "Cette page n’existe pas. Le Cabinet non plus.",
    "robots": "noindex,follow",
    "body": """
<section class="hero wrap">
  <p class="label">Erreur 404</p>
  <h1>Ce dossier n’existe pas</h1>
  <p class="chapeau">Nous ne conservons aucune archive. Vous venez d’en faire l’expérience, et c’est la
  seule de nos garanties que vous pouviez vérifier gratuitement.</p>
  <div class="btns">
    <a class="btn" href="prestations.html">Le catalogue</a>
    <a class="btn btn--creux" href="devis.html">Établir un devis</a>
    <a class="btn btn--creux" href="notes.html">Les sources</a>
  </div>
</section>
""",
}

# ------------------------------------------------------------------ montage --

ACCUEIL["body"] = (
    ACCUEIL["body"]
    .replace("__COMPTEURS__", "".join(compteur(c["depuis"], c["label"], c["note"]) for c in COMPTEURS))
    .replace("__GAMMES__", "".join(
        bloc(
            "Gamme %s — %s" % (g["num"], g["nom"]),
            "<p>%s</p><p style='font-size:.86rem;color:var(--muted);margin-bottom:0'>%s</p>" % (
                g["chapo"],
                " · ".join(p["nom"] for p in PRESTATIONS if p["gamme"] == g["id"]),
            ),
            href="prestations.html#%s" % g["id"],
        )
        for g in GAMMES
    ))
    .replace("__TEMOINS__", "".join([
        temoin(
            "« J’avais un problème judiciaire. J’ai maintenant un problème comptable. C’est un progrès "
            "considérable et personne dans mon entourage n’a compris à quel point. »",
            "Un client de la gamme I",
            "Dossier clos sans reconnaissance de culpabilité.",
        ),
        temoin(
            "« Ils ne m’ont rien fait gagner. Ils m’ont fait gagner du temps. Au bout de dix-huit mois, "
            "j’ai compris que c’était la même chose. »",
            "Un client de la gamme II",
            "Réforme ajournée, puis ajournée, puis oubliée.",
        ),
        temoin(
            "« Deux articles. Ils m’avaient dit deux articles et une conférence de presse. C’était deux "
            "articles et une conférence de presse. »",
            "Un client de la gamme III",
            "Procédure internationale désactivée.",
        ),
        temoin(
            "« Le plus étrange, c’est que je n’ai jamais rien signé, jamais rien voté, jamais rien "
            "décidé. Et pourtant ça a marché. Ils appellent ça la gamme IV. »",
            "Un client de la gamme IV",
            "Abonnement en cours depuis plusieurs législatures.",
        ),
    ]))
)

PRESTATIONS_PAGE["body"] = (
    PRESTATIONS_PAGE["body"]
    .replace("__RESUME__", _tarifs_resume())
    .replace("__CATALOGUE__", _catalogue())
)

ETUDES["body"] = (
    ETUDES["body"]
    .replace("__R1__", rangee([
        ("Prestation", "ACC-410 — Le Sacrifice"),
        ("Montant", "un mandataire"),
        ("Délai obtenu", "dix jours"),
        ("Ce que le client a conservé", "sa position sur la liste"),
        ("Ce qu’il a perdu", "la loyauté d’une fédération locale"),
    ]))
    .replace("__N1__", note(
        "Note de bas de page",
        "<p>Après les affaires d’intercommunales de 2016-2017, la réponse législative belge a pris la "
        "forme de décrets de transparence et d’un plafonnement des rémunérations des mandataires. Le "
        "mécanisme de désignation partisane des postes techniques n’a pas été modifié. Dans l’un de ces "
        "dossiers, les indemnités de rupture contestées d’un seul mandataire atteignaient 11,6 millions "
        "d’euros.</p><p><strong>Source&nbsp;:</strong> synthèse «&nbsp;Quarante ans de scandales belges, "
        "1988-2026&nbsp;».</p>", "sourcee"))
    .replace("__R2__", rangee([
        ("Prestation", "EXT-330 — La Paix bancaire"),
        ("Montant", "1 600 000 €"),
        ("Délai obtenu", "un trimestre"),
        ("Ce que le client a conservé", "l’absence de procès public"),
        ("Ce qu’il a perdu", "une ligne dans ses comptes annuels"),
    ]))
    .replace("__N2__", note(
        "Note de bas de page",
        "<p>Le 5 mai 2026, ING Belgique a payé une transaction pénale de 1,6 million d’euros pour "
        "éteindre le volet bancaire d’un dossier de blanchiment, sans reconnaissance de culpabilité. "
        "L’instrument — la transaction pénale élargie de l’article 216bis — avait été introduit par la "
        "loi du 14 avril 2011, votée par amendement sans débat en commission.</p>"
        "<p><strong>Source&nbsp;:</strong> RTBF, La Libre, VRT NWS, Trends-Tendances, 5 et 6 mai 2026&nbsp;; "
        "loi du 14 avril 2011&nbsp;; arrêt 83/2016 de la Cour constitutionnelle.</p>", "sourcee"))
    .replace("__R3__", rangee([
        ("Prestations", "ACC-220 — Le Saupoudrage · REP-150 — Le Registre volontaire"),
        ("Montant", "deux articles de loi et une conférence de presse"),
        ("Délai obtenu", "un cycle d’évaluation"),
        ("Ce que le client a conservé", "le financement, le contrôle du financement, le lieu de décision"),
        ("Ce qu’il a perdu", "rien de mesurable"),
    ]))
    .replace("__N3__", note(
        "Note de bas de page",
        "<p>La Belgique est placée sous la règle 32 du GRECO, procédure de non-conformité renforcée. "
        "L’addendum de novembre 2025 constatait que huit recommandations sur vingt-deux du cinquième "
        "cycle seulement avaient été traitées de manière satisfaisante. Le rapport de la Commission "
        "européenne du 17 juillet 2026 relève l’absence d’avancée sur la loi encadrant le lobbying, "
        "faute d’accord politique, et l’absence d’action sur le pantouflage.</p>"
        "<p><strong>Source&nbsp;:</strong> GRECO, addendum GrecoRC5(2025)&nbsp;; Commission européenne, "
        "rapport annuel sur l’état de droit, 17 juillet 2026.</p>", "sourcee"))
    .replace("__R4__", rangee([
        ("Prestation demandée", "EXT-901 — Le Classement vertical"),
        ("Montant", "0 €"),
        ("Suite donnée", "refus"),
        ("Motif du refus", "la prestation n’est pas disponible à l’unité"),
    ]))
    .replace("__N4__", note(
        "Note de bas de page",
        "<p>L’ordre judiciaire belge représente environ 0,5&nbsp;% du budget de l’État, après des coupes "
        "cumulées de l’ordre de 14&nbsp;%. Les cadres légaux d’effectifs ne sont pas remplis. En 2025, "
        "des audiences ont été suspendues à la cour d’appel de Bruxelles faute de magistrats et de "
        "greffiers. En juillet 2024, la Cour constitutionnelle, la Cour de cassation et le Conseil d’État "
        "ont publié un mémorandum commun inédit soulignant que ce manque empêche de rendre la justice "
        "dans un délai raisonnable.</p><p>Ce dossier est une fiction. La situation qu’il décrit est la "
        "condition ordinaire de milliers de justiciables belges.</p>"
        "<p><strong>Source&nbsp;:</strong> mémorandum commun des trois hautes juridictions, juillet 2024&nbsp;; "
        "Commission européenne, 17 juillet 2026.</p>", "sourcee"))
)

GARANTIES["body"] = GARANTIES["body"].replace("__HONORAIRES__", (
    '<table><caption>Barème d’honoraires, exercice 2026. Le degré d’urgence est établi par nos soins.</caption>'
    '<thead><tr><th scope="col">Situation du client</th><th scope="col" class="num">Honoraires</th>'
    '<th scope="col">Observation</th></tr></thead><tbody>'
    '<tr><td>Aucune publication, démarche préventive</td><td class="num">12 %</td>'
    "<td>Nous estimons nous-mêmes le préjudice évité. Vous n’avez pas de contradicteur.</td></tr>"
    '<tr><td>Une rédaction travaille sur le sujet</td><td class="num">18 %</td>'
    "<td>Majoration d’urgence, applicable à compter de votre appel — c’est-à-dire trop tard.</td></tr>"
    '<tr><td>Le dossier est public</td><td class="num">24 %</td>'
    "<td>Vous payez notre risque réputationnel, pas notre travail.</td></tr>"
    "</tbody></table>"
))

NOTES["body"] = (
    NOTES["body"]
    .replace("__NOTES__", _notes_sourcees())
    .replace("__COMPTEURS_NOTES__", (
        '<table><caption>Les quatre compteurs de la page d’accueil et leur point de départ.</caption>'
        '<thead><tr><th scope="col">Compteur</th><th scope="col">Date de départ</th>'
        '<th scope="col">Fait</th></tr></thead><tbody>'
        + "".join(
            "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (c["label"], c["depuis"], c["note"])
            for c in COMPTEURS
        )
        + "</tbody></table>"
    ))
    .replace("__HUB__", SITE["hub"])
)

MENTIONS["body"] = (
    MENTIONS["body"]
    .replace("__REPO_COURT__", SITE["repo_court"])
    .replace("__REPO__", SITE["repo"])
)

PAGES = [ACCUEIL, PRESTATIONS_PAGE, DEVIS_PAGE, ETUDES, GARANTIES, NOTES, MENTIONS, PAGE404]
