# Le Cabinet

**Ingénierie de l’acceptabilité politique.**
Le site vitrine d’un cabinet de conseil qui n’existe pas, et qui vend l’étouffement de crise aux
responsables politiques belges. HTML, CSS et JavaScript purs, aucune dépendance.

🔗 <https://ouaisfieu.github.io/surprise/>

> **Le Cabinet est une entreprise fictive.** Ce site est une œuvre de satire politique. Il ne vend rien,
> ne collecte rien, n’a aucun client. Les montants, dates et procédures qui y figurent renvoient à des
> faits publics et sourcés, réunis sur la page [`notes.html`](notes.html).

---

## Le principe

Il existe déjà, dans cette constellation, plus de cent quatre-vingts publications sérieuses, sourcées et
documentées sur la démocratie belge. Elles ont raison, et elles sont lues par des gens qui étaient déjà
d’accord. C’est le sort ordinaire de la documentation civique.

Ce site fait le pari inverse : **les mêmes faits, portés par leur exact contraire de forme.** Une
plaquette commerciale, un catalogue tarifé, un devis imprimable. Le montant de 522 500 € ne produit
aucun effet dans un rapport de conformité. Placé en face d’une prestation, dans une grille de prix, il
en produit un — et c’est le même chiffre, avec la même source.

**La blague, c’est la note de bas de page.** Tout le reste n’est qu’un dispositif pour vous y amener.

## Les trois règles que le projet s’impose

1. **Aucun tarif sans fait.** Une prestation ne peut entrer au catalogue que si son prix renvoie à un
   montant réellement acquitté, réellement économisé, ou nul de manière démontrable. `tools/build.py`
   **refuse de construire le site** si une prestation n’a pas ses champs `ancrage`, `source` et
   `prix_reel`. Une seule prestation déroge, et elle est signalée deux fois comme hypothèse.
2. **Aucune personne vivante nommée.** Les études de cas et l’équipe sont des archétypes. Les faits
   cités relèvent de décisions publiées, de rapports d’institutions et d’articles de presse datés ; ils
   décrivent des mécanismes, jamais des intentions individuelles.
3. **Aucun indice composite.** Pas de score de santé démocratique. Chaque chiffre mesure une seule
   grandeur, avec son échelle explicitée.

## Le catalogue

| Gamme | Prestations | De… à |
|---|---|---|
| I — Extinction | La Transaction · La Paix bancaire · Le Classement vertical | 0 € → 1 600 000 € |
| II — Report | L’Ajournement structurel · La Commission à périmètre choisi · Le Registre volontaire | 0 € → un portefeuille |
| III — Acceptabilité | Le Saupoudrage institutionnel · Le Sacrifice · Le Déplacement d’agenda | deux articles de loi |
| IV — Structure | La Dotation · L’Ordre de liste · L’Asphyxie | 0 € → 80-90 % de vos revenus |

Trois exemples d’ancrage, pour donner le ton :

- **522 500 €** — le montant réellement acquitté à titre personnel dans le volet pénal du Kazakhgate,
  cinq semaines après l’entrée en vigueur d’une loi votée par amendement sans débat en commission.
- **1 600 000 €** — la transaction pénale payée par ING Belgique le 5 mai 2026 pour éteindre le volet
  bancaire d’un dossier de blanchiment, sans reconnaissance de culpabilité.
- **0 €** — le coût de l’asphyxie d’un contre-pouvoir. L’ordre judiciaire belge représente environ
  0,5 % du budget de l’État après ~14 % de coupes cumulées. Il suffit de ne pas dépenser.

Les douze, avec leurs sources, sont sur [`notes.html`](notes.html).

## Structure du dépôt

```
.
├── index.html              # la plaquette
├── prestations.html        # le catalogue et ses tarifs
├── devis.html              # le questionnaire en quatre questions
├── etudes-de-cas.html      # quatre dossiers, dont un que le Cabinet refuse
├── garanties.html          # garanties, méthode, équipe, honoraires
├── notes.html              # la page qui lève le masque : toutes les sources
├── mentions.html           # écrite au premier degré, du premier mot au dernier
├── 404.html
├── sitemap.xml, robots.txt, .nojekyll
├── assets/
│   ├── css/cabinet.css     # design system corporate clair + thème sombre
│   ├── js/core.js          # thème, compteurs, navigation
│   ├── js/devis.js         # moteur de devis
│   ├── data/prestations.js # GÉNÉRÉ depuis tools/donnees.py
│   ├── data/devis.js       # le questionnaire et ses pondérations
│   └── img/
└── tools/                  # générateur et vérifications (hors site livré)
```

## Servir et modifier

```bash
python3 -m http.server 8001    # servir
python3 tools/build.py         # reconstruire les pages
python3 tools/og.py            # régénérer l'image de partage et les icônes
```

| Ce que vous voulez changer | Fichier | Rebuild |
|---|---|---|
| Une prestation, un tarif, une source | `tools/donnees.py` | oui — source unique, la page **et** le JS en découlent |
| Texte des pages | `tools/pages.py` | oui |
| En-tête, bandeau, pied de page, SEO | `tools/build.py` | oui |
| Composants | `tools/config.py` | oui |
| Questions du devis et pondérations | `assets/data/devis.js` | **non** |

> `assets/data/prestations.js` est **généré**. Ne l’éditez pas à la main : la prochaine construction
> l’écraserait. Cette contrainte garantit que le catalogue affiché et le moteur de devis ne peuvent pas
> diverger, et qu’aucun tarif ne peut exister sans son fait.

## Vérifications

```bash
python3 tools/verifier.py       # liens morts, ancres, titres uniques, JSON-LD, hiérarchie h1-h6
node tools/test_navigateur.js   # 8 parcours de devis dans Chromium + déterminisme + sans-JS
```

Le test navigateur contrôle notamment deux choses propres à ce projet :

- **le bandeau satirique est présent sur les huit pages**, y compris sans JavaScript ;
- **aucun balisage ne présente le site comme une entreprise réelle.** Le JSON-LD est déclaré en
  `CreativeWork` avec `genre: Satire` et un `disambiguatingDescription` explicite, jamais en
  `Organization`, `LocalBusiness`, `Service`, `Offer` ni `Product`. Le test échoue si l’un de ces types
  réapparaît. Il ne doit exister aucune chance qu’un moteur, un agrégateur ou un système automatisé
  prenne Le Cabinet pour un prestataire.

Le devis est **déterministe** : à réponses identiques, devis identique, numéro de référence compris.

## Vie privée

Aucun traqueur, aucune analytique, aucun cookie, aucune requête vers un tiers, aucun formulaire de
contact. Les réponses au questionnaire ne quittent jamais le navigateur : le devis est calculé en
mémoire et disparaît à la fermeture de l’onglet. Seule la préférence de thème est conservée localement.

## Erreurs et droit de réponse

Un chiffre inexact, une date fausse, une source périmée, une formulation qui laisserait entendre une
accusation personnelle : ce sont des erreurs, et elles seront corrigées en priorité sur tout le reste.
Ouvrez une issue ou une pull request. Toute personne qui s’estimerait visée peut demander une
correction ou l’ajout de sa réponse par la même voie ; la demande sera traitée avant les autres.

## Le reste du travail

Ce site est le versant satirique d’un travail documentaire beaucoup plus large. Les publications
sérieuses — dont les dossiers sur la particratie, les failles systémiques, la conformité GRECO et
quarante ans de scandales belges qui alimentent ce catalogue — sont réunies sur le
[hub](https://ouaisfieu.github.io/hub/).

## Licence

Contenus rédactionnels sous **CC BY 4.0**. Code source sous **MIT**. Les données chiffrées appartiennent
à leurs producteurs respectifs et sont citées avec leur source.
