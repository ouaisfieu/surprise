/* ==========================================================================
   LE CABINET — questionnaire d'orientation client
   Quatre questions. Chaque réponse pondère les prestations du catalogue.
   Aucun tirage aléatoire : à réponses identiques, devis identique.
   Exposé sur window.DEVIS.
   ========================================================================== */

window.DEVIS = {
  questions: [
    {
      id: "nature",
      titre: "Quelle est la nature exacte de la difficulté ?",
      aide: "Répondez précisément. Nous ne jugeons pas, nous chiffrons.",
      options: [
        {
          nom: "Un dossier judiciaire est ouvert",
          desc: "Une instruction est en cours, ou sur le point de l’être.",
          poids: { transaction: 4, "paix-bancaire": 3, classement: 3 },
          resume: "Dossier judiciaire ouvert",
        },
        {
          nom: "Une institution internationale insiste",
          desc: "Une recommandation, un rapport annuel, une procédure de conformité.",
          poids: { registre: 4, saupoudrage: 4, ajournement: 3 },
          resume: "Pression institutionnelle externe",
        },
        {
          nom: "La presse tient quelque chose",
          desc: "Une rédaction travaille dessus. Vous ne savez pas encore quoi.",
          poids: { sacrifice: 4, agenda: 3, commission: 2 },
          resume: "Exposition médiatique en cours",
        },
        {
          nom: "Aucune difficulté. J’anticipe.",
          desc: "Vous n’avez pas de problème. Vous préférez ne jamais en avoir.",
          poids: { dotation: 4, "ordre-de-liste": 4, asphyxie: 4 },
          resume: "Démarche préventive",
        },
      ],
    },
    {
      id: "horizon",
      titre: "De combien de temps disposez-vous ?",
      aide: "Le délai détermine le prix bien plus que la gravité des faits.",
      options: [
        {
          nom: "Soixante-douze heures",
          desc: "La publication est imminente ou déjà sortie.",
          poids: { agenda: 4, sacrifice: 3, registre: 2 },
          resume: "72 heures",
        },
        {
          nom: "Un trimestre",
          desc: "Le temps d’une procédure, d’une négociation, d’un été.",
          poids: { transaction: 3, "paix-bancaire": 4, saupoudrage: 2 },
          resume: "Un trimestre",
        },
        {
          nom: "Avant le prochain scrutin",
          desc: "Tout ce qui n’est pas réglé d’ici là redevient négociable après.",
          poids: { commission: 4, ajournement: 3, saupoudrage: 3 },
          resume: "Avant le prochain scrutin",
        },
        {
          nom: "Au-delà de mon mandat",
          desc: "Vous ne serez peut-être plus là. Le dispositif, si.",
          poids: { asphyxie: 5, dotation: 3, "ordre-de-liste": 3, classement: 2 },
          resume: "Au-delà du mandat",
        },
      ],
    },
    {
      id: "exposition",
      titre: "Qui a déjà écrit sur le sujet ?",
      aide: "Nous ne travaillons pas contre l’information. Nous travaillons contre son calendrier.",
      options: [
        {
          nom: "Personne",
          desc: "Le dossier est interne. C’est la configuration la moins coûteuse, et la plus rare.",
          poids: { classement: 4, asphyxie: 3, ajournement: 3 },
          resume: "Aucune couverture",
        },
        {
          nom: "Une seule rédaction",
          desc: "Un journaliste, un dossier, une question posée par écrit.",
          poids: { sacrifice: 3, registre: 3, agenda: 3 },
          resume: "Une rédaction",
        },
        {
          nom: "Tout le monde, depuis trois jours",
          desc: "Le sujet est installé. Il faut le déplacer, pas le nier.",
          poids: { agenda: 5, sacrifice: 4, commission: 3 },
          resume: "Couverture générale",
        },
        {
          nom: "Une institution dotée d’un pouvoir de contrainte",
          desc: "Ce n’est plus de la presse. Cela ne s’oublie pas au bout de trois jours.",
          poids: { saupoudrage: 5, registre: 3, "paix-bancaire": 3, transaction: 2 },
          resume: "Institution contraignante",
        },
      ],
    },
    {
      id: "priorite",
      titre: "Que refusez-vous de perdre ?",
      aide: "Une seule réponse. C’est la question la plus utile du questionnaire, et la seule à laquelle nos clients hésitent.",
      options: [
        {
          nom: "Ma liberté",
          desc: "Le reste se rachète.",
          poids: { transaction: 5, "paix-bancaire": 4, classement: 3 },
          resume: "Liberté personnelle",
        },
        {
          nom: "Ma trésorerie",
          desc: "Vous préférez payer en autre chose qu’en argent.",
          poids: { classement: 4, ajournement: 4, asphyxie: 4, "ordre-de-liste": 3 },
          resume: "Trésorerie",
        },
        {
          nom: "Ma place sur la liste",
          desc: "Vous voulez encore être là dans quatre ans.",
          poids: { "ordre-de-liste": 5, dotation: 3, commission: 3 },
          resume: "Position sur la liste",
        },
        {
          nom: "Ma réputation",
          desc: "Le choix le plus onéreux de ce questionnaire, et de très loin.",
          poids: { saupoudrage: 4, registre: 4, sacrifice: 3, commission: 2 },
          resume: "Réputation",
        },
      ],
    },
  ],

  /* Les honoraires sont indexés sur la seule variable qui compte. */
  honoraires: [
    { seuil: 0, texte: "12 % du préjudice évité", note: "Nous estimons le préjudice évité. Vous n’avez pas de contradicteur." },
    { seuil: 12, texte: "18 % du préjudice évité", note: "Majoration d’urgence. Elle s’applique à partir du moment où vous nous appelez, c’est-à-dire trop tard." },
    { seuil: 16, texte: "24 % du préjudice évité", note: "Tarif appliqué aux dossiers déjà publics. Vous payez notre risque réputationnel, pas notre travail." },
  ],

  conditions: [
    "Les honoraires du Cabinet sont dus que la prestation aboutisse ou non. C’est la seule clause que nos clients relisent.",
    "Aucune des prestations figurant au présent devis ne constitue une infraction. Nous tenons à le préciser — non par prudence, mais parce que c’est le produit.",
    "Le délai court à compter de la première publication, et non de la première alerte interne. Dans votre cas, l’écart entre les deux est de plusieurs mois et il vous a déjà été facturé par d’autres.",
    "En cas d’alternance, la présente offre est transférable à votre successeur, quelle que soit son étiquette. C’est notre clause la plus rentable.",
    "Le Cabinet ne conserve aucune archive de ses interventions. Vous non plus, désormais.",
    "TVA non applicable : la présente prestation n’est pas une prestation.",
  ],
};
