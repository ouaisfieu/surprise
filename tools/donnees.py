# -*- coding: utf-8 -*-
"""
LE CABINET — catalogue des prestations.

Source unique de vérité. Alimente à la fois :
  · la page statique prestations.html ;
  · assets/data/prestations.js, généré par tools/build.py et consommé par le
    générateur de devis.

RÈGLE ABSOLUE DU PROJET : aucune prestation ne peut entrer dans ce catalogue
sans un champ `ancrage` renvoyant à un fait public, daté et vérifiable. Le
site est une satire ; les chiffres, eux, ne le sont pas. C'est tout l'intérêt.

Chaque entrée porte :
  prix        — l'affichage tarifaire, cynique
  prix_reel   — ce que le chiffre représente réellement (pour la page Notes)
  delai       — le délai commercial
  ancrage     — le fait documenté qui fixe le prix
  source      — d'où vient ce fait
  perte       — ce que le client perd vraiment (jamais mentionné en clientèle)
"""

GAMMES = [
    {
        "id": "extinction",
        "num": "I",
        "nom": "Extinction",
        "chapo": "Faire disparaître un dossier sans qu’aucune juridiction n’ait à se prononcer sur le fond.",
    },
    {
        "id": "report",
        "num": "II",
        "nom": "Report",
        "chapo": "Ne rien refuser. Ne rien faire. Deux opérations distinctes, souvent confondues par nos concurrents.",
    },
    {
        "id": "acceptabilite",
        "num": "III",
        "nom": "Acceptabilité",
        "chapo": "Concéder le visible pour conserver le procédural. Notre cœur de métier historique.",
    },
    {
        "id": "structure",
        "num": "IV",
        "nom": "Structure",
        "chapo": "Nos abonnements. Ils ne se remarquent pas, ne s’annulent pas, et survivent à leurs souscripteurs.",
    },
]

PRESTATIONS = [
    # ------------------------------------------------------------ Extinction
    {
        "id": "transaction",
        "ref": "EXT-216",
        "gamme": "extinction",
        "nom": "La Transaction",
        "accroche": "Éteindre les poursuites pénales sans casier judiciaire ni reconnaissance de culpabilité.",
        "prix": "à partir de 522 500 €",
        "prix_num": 522500,
        "delai": "cinq semaines",
        "detail": "Nous ne plaidons pas votre innocence : nous la rendons sans objet. Le dossier s’éteint, "
                  "le casier reste vierge, et aucune juridiction n’aura eu à examiner les faits. La procédure "
                  "existe, elle est légale, et elle a été conçue par des avocats de secteur privé avant d’être "
                  "votée par amendement.",
        "ancrage": "La loi du 14 avril 2011 élargissant la transaction pénale (article 216bis) a été votée par "
                   "amendement, sans débat en commission. Entrée en vigueur le 16 mai 2011, elle était utilisée "
                   "cinq semaines plus tard, le 17 juin. Le récit public mentionnait 23 millions d’euros ; le "
                   "bénéficiaire a personnellement payé 522 500 euros pour clore son volet pénal.",
        "prix_reel": "Le montant réellement acquitté à titre personnel dans le volet pénal du dossier Kazakhgate.",
        "source": "Loi du 14 avril 2011 ; arrêt 83/2016 de la Cour constitutionnelle, qui a dû rendre au juge un "
                  "pouvoir de contrôle sur ce mécanisme.",
        "perte": "Rien, immédiatement. À terme : la conviction, chez ceux qui vous regardent, que la loi a deux "
                 "tarifs.",
        "note": "Depuis l’arrêt 83/2016, un juge contrôle l’homologation. Nous en tenons compte dans nos délais.",
    },
    {
        "id": "paix-bancaire",
        "ref": "EXT-330",
        "gamme": "extinction",
        "nom": "La Paix bancaire",
        "accroche": "Solder un dossier de blanchiment avant l’audience. L’établissement paie, personne ne reconnaît rien.",
        "prix": "1 600 000 €",
        "prix_num": 1600000,
        "delai": "un trimestre",
        "detail": "Prestation réservée aux dossiers où un tiers solvable peut absorber la charge à votre place. "
                  "L’établissement financier acquitte la somme, évite le procès, et vous n’êtes cité nulle part "
                  "dans l’accord.",
        "ancrage": "Le 5 mai 2026, ING Belgique a payé une transaction pénale de 1,6 million d’euros pour "
                   "éteindre le volet bancaire d’un dossier de blanchiment, sans reconnaissance de culpabilité. "
                   "L’instrument utilisé avait été voté en 2011, alors que la personne au centre du dossier "
                   "était en fonction.",
        "prix_reel": "Le montant exact de la transaction pénale acquittée par ING Belgique.",
        "source": "RTBF, La Libre, VRT NWS, Trends-Tendances, L-Post — 5 et 6 mai 2026.",
        "perte": "Un an de couverture presse. Vous la récupérerez : elle est déjà terminée.",
        "note": "Nous appelons cela la boucle institutionnelle : l’outil que vous avez contribué à créer vous "
                "protège quinze ans plus tard. Nos clients apprécient rarement la formule. Ils apprécient le "
                "résultat.",
    },
    {
        "id": "classement",
        "ref": "EXT-901",
        "gamme": "extinction",
        "nom": "Le Classement vertical",
        "accroche": "Ne rien faire, correctement, jusqu’à la prescription.",
        "prix": "0 €",
        "prix_num": 0,
        "delai": "le temps qu’il faudra",
        "detail": "Notre prestation la plus économique et la plus fiable. Elle ne requiert aucune intervention, "
                  "aucune instruction, aucune trace. Elle exploite une ressource déjà en place et entièrement "
                  "financée par le contribuable : l’arriéré judiciaire.",
        "ancrage": "L’ordre judiciaire belge représente environ 0,5 % du budget de l’État, après des coupes "
                   "cumulées de l’ordre de 14 %. Les cadres légaux d’effectifs ne sont pas remplis. En 2025, des "
                   "audiences ont été suspendues à la cour d’appel de Bruxelles faute de magistrats et de "
                   "greffiers.",
        "prix_reel": "Zéro, littéralement. C’est le prix de l’inaction, et il est exact.",
        "source": "Mémorandum commun de la Cour constitutionnelle, de la Cour de cassation et du Conseil d’État, "
                  "juillet 2024.",
        "perte": "Le droit d’être jugé dans un délai raisonnable — mais ce droit appartenait à la partie adverse.",
        "note": "Cette prestation est offerte. Elle l’est depuis une quinzaine d’exercices budgétaires.",
    },
    # ---------------------------------------------------------------- Report
    {
        "id": "ajournement",
        "ref": "REP-102",
        "gamme": "report",
        "nom": "L’Ajournement structurel",
        "accroche": "Reporter une réforme sans jamais la refuser. Renouvelable sans limite.",
        "prix": "0 €",
        "prix_num": 0,
        "delai": "dix-huit mois, reconductibles",
        "detail": "Vous n’opposez aucun refus. Vous invoquez l’urgence budgétaire, la complexité "
                  "institutionnelle, la nécessité d’une concertation préalable. Chacun de ces arguments est "
                  "vrai. C’est ce qui les rend inattaquables.",
        "ancrage": "Le rapport annuel de la Commission européenne sur l’état de droit du 17 juillet 2026 "
                   "constate qu’aucune avancée n’a eu lieu sur la loi encadrant le lobbying, faute d’accord "
                   "politique, et qu’aucune action n’a été prise sur le pantouflage.",
        "prix_reel": "Aucun coût direct. Le report est la seule prestation dont le prix ne figure dans aucun budget.",
        "source": "Commission européenne, rapport annuel sur l’état de droit, 17 juillet 2026.",
        "perte": "Rien pendant votre mandat. Le montant est payé par la législature suivante, qui n’a pas voix "
                 "au chapitre.",
        "note": "Le report se distingue du refus sur un point décisif : il ne produit pas de vote, donc pas de "
                "trace, donc pas de responsable.",
    },
    {
        "id": "commission",
        "ref": "REP-340",
        "gamme": "report",
        "nom": "La Commission à périmètre choisi",
        "accroche": "Devancer la demande d’enquête en rédigeant vous-même le mandat.",
        "prix": "un portefeuille ministériel",
        "prix_num": None,
        "delai": "dix-huit mois d’auditions",
        "detail": "Le principe est simple : celui qui écrit les questions décide des réponses possibles. Vous "
                  "proposez l’enquête avant qu’on ne vous l’impose, vous en fixez le périmètre, vous en "
                  "accueillez les conclusions avec gravité. Les recommandations relèveront de la législature "
                  "suivante.",
        "ancrage": "Les commissions d’enquête parlementaires belges ont historiquement produit des séries de "
                   "recommandations — trente-quatre pour certaines — dont la mise en œuvre a dépendu des "
                   "majorités qui les avaient créées.",
        "prix_reel": "Le coût réel est politique : il faut concéder un poste pour obtenir la présidence du "
                     "périmètre.",
        "source": "Pratique parlementaire belge documentée ; synthèse « Quarante ans de scandales belges, "
                  "1988-2026 ».",
        "perte": "Trois semaines de mauvaise presse au moment de la remise du rapport. Personne ne le lira.",
        "note": "Nous déconseillons cette prestation si votre majorité est susceptible de ne pas être reconduite.",
    },
    {
        "id": "registre",
        "ref": "REP-150",
        "gamme": "report",
        "nom": "Le Registre volontaire",
        "accroche": "Répondre à une exigence de transparence sans jamais la satisfaire.",
        "prix": "une conférence de presse",
        "prix_num": None,
        "delai": "quarante-huit heures",
        "detail": "On vous demande un registre contraignant. Vous annoncez un registre. Le mot est le même, "
                  "l’adjectif ne l’est pas, et l’adjectif n’entre pas dans les titres de presse. Le dispositif "
                  "existera, il sera cité comme un progrès, et il ne créera aucune obligation opposable.",
        "ancrage": "Le GRECO recommande à la Belgique un encadrement contraignant du lobbying, assorti d’une "
                   "empreinte législative. En novembre 2025, huit recommandations sur vingt-deux du cinquième "
                   "cycle seulement avaient été traitées de manière satisfaisante.",
        "prix_reel": "Le coût d’organisation d’une conférence de presse. Nous n’avons pas jugé utile de le chiffrer.",
        "source": "GRECO, addendum GrecoRC5(2025), novembre 2025.",
        "perte": "Dix-huit mois de crédit. C’est le délai avant le rapport suivant, qui reclassera la "
                 "recommandation comme non satisfaite.",
        "note": "Prestation à renouveler à chaque cycle d’évaluation. Nous proposons un forfait pluriannuel.",
    },
    # -------------------------------------------------------- Acceptabilité
    {
        "id": "saupoudrage",
        "ref": "ACC-220",
        "gamme": "acceptabilite",
        "nom": "Le Saupoudrage institutionnel",
        "accroche": "Concéder deux articles pour éviter une déclaration publique de non-conformité.",
        "prix": "deux articles de loi",
        "prix_num": None,
        "delai": "un semestre",
        "detail": "Notre meilleur rapport qualité-prix. Un délai de viduité de six mois pour les ministres. Un "
                  "accès très restreint aux déclarations de patrimoine, réservé à un organe assermenté. Ni l’un "
                  "ni l’autre ne touche au financement, aux nominations ou au lieu où se prennent les "
                  "décisions. La procédure internationale se désactive, la structure reste intacte.",
        "ancrage": "Le scénario de concessions minimales permettant de désactiver la règle 32 du GRECO sans "
                   "toucher au cœur du système est celui auquel les analyses de conformité attribuent la "
                   "probabilité la plus élevée.",
        "prix_reel": "Deux dispositions législatives. C’est le tarif constaté pour éviter d’être rangé, "
                     "publiquement, dans la catégorie des États non conformes.",
        "source": "Synthèse « Conformité GRECO règle 32 — Belgique », scénario 1.",
        "perte": "Une soirée désagréable en congrès. Deux fédérations vous le reprocheront, puis passeront à "
                 "autre chose.",
        "note": "Nous facturons cette prestation au forfait. Elle est notre plus vendue depuis trois cycles.",
    },
    {
        "id": "sacrifice",
        "ref": "ACC-410",
        "gamme": "acceptabilite",
        "nom": "Le Sacrifice",
        "accroche": "Une démission présentée comme volontaire. La règle ne change pas ; l’exemple, si.",
        "prix": "un mandataire",
        "prix_num": None,
        "delai": "dix jours",
        "detail": "Prestation d’urgence. Nous identifions le mandataire dont le départ referme la séquence au "
                  "moindre coût, nous rédigeons le communiqué, nous plaçons le mot « personnel » dans la "
                  "deuxième phrase. Le mécanisme de désignation qui a produit la situation demeure inchangé.",
        "ancrage": "Après les affaires d’intercommunales de 2016-2017, la réponse a d’abord pris la forme de "
                   "démissions individuelles, puis de décrets plafonnant les rémunérations des mandataires. Le "
                   "mécanisme de désignation partisane des postes techniques, lui, n’a pas été modifié.",
        "prix_reel": "Une carrière. Généralement locale, rarement la vôtre.",
        "source": "Synthèse « Quarante ans de scandales belges, 1988-2026 ».",
        "perte": "La loyauté d’une fédération. Elle vous le rappellera au moment de composer les listes.",
        "note": "Nous refusons cette prestation lorsque le mandataire pressenti détient des informations qu’il "
                "n’a pas encore utilisées. Il s’agit d’une règle interne, pas d’un scrupule.",
    },
    {
        "id": "agenda",
        "ref": "ACC-505",
        "gamme": "acceptabilite",
        "nom": "Le Déplacement d’agenda",
        "accroche": "Occuper trois semaines de couverture avec un dossier régalien.",
        "prix": "sur devis",
        "prix_num": None,
        "delai": "72 heures",
        "detail": "L’état de droit ne fait pas d’audience. La sécurité, si. Nous ne créons aucun événement : "
                  "nous choisissons, dans le stock permanent de dossiers disponibles, celui dont le calendrier "
                  "recouvre exactement la publication qui vous gêne.",
        "ancrage": "Construction de travail. Le déplacement d’agenda n’est pas un fait documenté mais un "
                   "instrument de communication publique classique ; il est ici présenté comme une hypothèse, "
                   "conformément à la règle éditoriale du site.",
        "prix_reel": "Non chiffrable. C’est la seule ligne de ce catalogue qui ne repose pas sur un fait daté, "
                     "et elle est signalée comme telle.",
        "source": "Hypothèse assumée. Aucune source ne l’établit.",
        "perte": "Rien de mesurable. C’est précisément le problème.",
        "note": "Signalée comme hypothèse. Nous ne facturons pas ce que nous ne pouvons pas documenter.",
    },
    # -------------------------------------------------------------- Structure
    {
        "id": "dotation",
        "ref": "STR-1989",
        "gamme": "structure",
        "nom": "La Dotation",
        "accroche": "Un financement annuel garanti, indexé, versé par l’État, contrôlé par vos pairs.",
        "prix": "80 à 90 % de vos revenus",
        "prix_num": None,
        "delai": "reconduction automatique",
        "detail": "L’abonnement fondateur. Vous ne dépendez plus de vos donateurs — c’était l’objectif — mais "
                  "vous ne dépendez plus non plus de vos membres, ce qui n’était pas prévu et s’est révélé "
                  "beaucoup plus confortable. Le contrôle des comptes est exercé par une commission composée de "
                  "parlementaires.",
        "ancrage": "La loi Dhoore du 4 juillet 1989, adoptée après un scandale de financement occulte, interdit "
                   "les dons de personnes morales et instaure un financement public. Entre 80 % et 90 % des "
                   "revenus des partis représentés au Parlement en proviennent. Les dotations aux groupes "
                   "parlementaires et à leurs collaborateurs dépassaient 104 millions d’euros pour le seul "
                   "exercice 2024.",
        "prix_reel": "La part des ressources des partis belges d’origine publique — parmi les plus élevées "
                     "d’Europe.",
        "source": "Loi du 4 juillet 1989 ; synthèse « Particratie et démocratie en Belgique ».",
        "perte": "Vos militants. Vous ne vous en apercevrez pas : vous n’en avez plus besoin.",
        "note": "Le contrôle par les contrôlés fait l’objet d’une recommandation internationale non satisfaite "
                "depuis le troisième cycle d’évaluation. Nous suivons le dossier.",
    },
    {
        "id": "ordre-de-liste",
        "ref": "STR-886",
        "gamme": "structure",
        "nom": "L’Ordre de liste",
        "accroche": "Le droit de décider qui, dans votre groupe, sera réélu.",
        "prix": "inclus",
        "prix_num": 0,
        "delai": "immédiat",
        "detail": "Vous ne pouvez pas retirer son siège à un parlementaire en cours de législature : la "
                  "Constitution l’interdit. Vous pouvez décider de sa place sur la prochaine liste. La "
                  "différence entre les deux est théorique ; la seconde est plus élégante et ne nécessite "
                  "aucune procédure.",
        "ancrage": "En 2024, 88,6 % des bourgmestres wallons désignés occupaient la tête de liste, contre 92,4 % "
                   "en 2018. L’effet dévolutif des votes de liste, réduit de moitié par des réformes "
                   "successives, continue de hisser les candidats dans l’ordre fixé par le parti.",
        "prix_reel": "Gratuit, au sens strict : aucune dépense n’est engagée. Le pouvoir de désignation est un "
                     "effet du droit électoral, pas un achat.",
        "source": "Synthèse « Particratie et démocratie en Belgique » ; article 42 de la Constitution.",
        "perte": "Le débat parlementaire. Il ne vous manquera pas.",
        "note": "L’article 42 de la Constitution exclut le mandat impératif. Notre prestation ne l’enfreint pas : "
                "elle le contourne, ce qui est différent et parfaitement licite.",
    },
    {
        "id": "asphyxie",
        "ref": "STR-005",
        "gamme": "structure",
        "nom": "L’Asphyxie",
        "accroche": "Neutraliser un contre-pouvoir sans jamais avoir à le décider.",
        "prix": "0 €",
        "prix_num": 0,
        "delai": "une décennie",
        "detail": "Notre prestation la plus aboutie, et la seule dont nous soyons vraiment fiers. Aucune loi "
                  "n’est abrogée. Aucune indépendance n’est remise en cause. On procède par arbitrages "
                  "budgétaires successifs, chacun défendable pris isolément, dont l’effet cumulé produit le "
                  "même résultat qu’une mise au pas — sans qu’aucune décision de mise au pas n’ait jamais été "
                  "prise, ni donc reprochée à quiconque.",
        "ancrage": "0,5 % du budget de l’État pour l’ordre judiciaire, après environ 14 % de coupes cumulées. "
                   "Cadres légaux d’effectifs non remplis, arriéré, transition numérique constamment différée. "
                   "En juillet 2024, les trois plus hautes juridictions du pays ont publié un mémorandum commun "
                   "inédit. En 2025, les magistrats ont mené un mouvement de grève sans précédent après une "
                   "réforme de leurs pensions estimée à 30-40 % de pouvoir d’achat futur en moins.",
        "prix_reel": "Zéro. L’asphyxie ne coûte rien : elle consiste à ne pas dépenser.",
        "source": "Mémorandum commun des trois hautes juridictions, juillet 2024 ; Commission européenne, "
                  "17 juillet 2026.",
        "perte": "Un contre-pouvoir. Vous en aurez besoin le jour où vous serez dans l’opposition, et il ne "
                 "sera pas là.",
        "note": "Effet différé, irréversible à court terme. Nous recommandons de ne pas y recourir si vous "
                "envisagez de perdre les élections.",
    },
]

# ---------------------------------------------------------------------------
# Les compteurs de la page d'accueil : des durées qui s'allongent toutes seules.
# ---------------------------------------------------------------------------

COMPTEURS = [
    {
        "id": "dhoore",
        "depuis": "1989-07-04",
        "label": "Le contrôle des comptes des partis est exercé par les partis",
        "note": "Loi du 4 juillet 1989. Une recommandation internationale demande un contrôle indépendant "
                "depuis le troisième cycle d’évaluation.",
    },
    {
        "id": "transaction",
        "depuis": "2011-05-16",
        "label": "La transaction pénale élargie est en vigueur",
        "note": "Votée par amendement le 14 avril 2011, sans débat en commission. Première utilisation "
                "cinq semaines après son entrée en vigueur.",
    },
    {
        "id": "memorandum",
        "depuis": "2024-07-01",
        "label": "Les trois plus hautes juridictions attendent une réponse",
        "note": "Mémorandum commun de la Cour constitutionnelle, de la Cour de cassation et du Conseil d’État, "
                "juillet 2024.",
    },
    {
        "id": "rapport",
        "depuis": "2026-07-17",
        "label": "Depuis le dernier rapport européen sur l’état de droit",
        "note": "Commission européenne, 17 juillet 2026 : « le respect par le gouvernement des décisions "
                "définitives des tribunaux et des astreintes reste problématique ».",
    },
]
