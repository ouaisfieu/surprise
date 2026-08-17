/* ==========================================================================
   LE CABINET — établissement du devis
   Quatre questions, une recommandation déterministe, un document imprimable.
   Dépend de core.js, prestations.js et devis.js (chargés avant).
   ========================================================================== */
(function () {
  "use strict";

  var hote = document.querySelector("[data-devis]");
  if (!hote || !window.DEVIS || !window.PRESTATIONS) return;

  var esc = window.CABINET.esc;
  var Q = window.DEVIS.questions;
  var P = window.PRESTATIONS;
  var G = window.GAMMES;

  var reponses = [];

  function presta(id) {
    for (var i = 0; i < P.length; i++) if (P[i].id === id) return P[i];
    return null;
  }
  function gamme(id) {
    for (var i = 0; i < G.length; i++) if (G[i].id === id) return G[i];
    return null;
  }

  /* Référence de devis dérivée des réponses : deux clients qui répondent la
     même chose reçoivent le même numéro. Nous n'avons jamais prétendu que nos
     dossiers étaient uniques. */
  function reference() {
    var n = reponses.join("");
    return "LC-" + n + "-" + (1000 + parseInt(n, 5) * 37).toString().slice(0, 4);
  }

  function scores() {
    var s = {};
    reponses.forEach(function (idx, q) {
      var poids = Q[q].options[idx].poids;
      Object.keys(poids).forEach(function (k) { s[k] = (s[k] || 0) + poids[k]; });
    });
    return s;
  }

  function recommandation() {
    var s = scores();
    var meilleur = null, valeur = -1, second = null, valeur2 = -1;
    P.forEach(function (p) {
      var v = s[p.id] || 0;
      if (v > valeur) { second = meilleur; valeur2 = valeur; meilleur = p; valeur = v; }
      else if (v > valeur2) { second = p; valeur2 = v; }
    });
    return { principale: meilleur, complement: second, score: valeur };
  }

  function honoraires(score) {
    var h = window.DEVIS.honoraires;
    var out = h[0];
    for (var i = 0; i < h.length; i++) if (score >= h[i].seuil) out = h[i];
    return out;
  }

  function jalons(n) {
    var out = '<div class="jalons" role="presentation">';
    for (var i = 0; i < Q.length; i++) out += '<span class="jalon" data-on="' + (i <= n) + '"></span>';
    return out + "</div>";
  }

  function ecranQuestion(i) {
    var q = Q[i];
    hote.innerHTML =
      jalons(i - 1) +
      '<p class="label">Question ' + (i + 1) + " sur " + Q.length + "</p>" +
      "<h2>" + esc(q.titre) + "</h2>" +
      '<p class="chapeau">' + esc(q.aide) + "</p>" +
      '<ul class="questions">' +
      q.options
        .map(function (o, k) {
          return '<li><button class="opt" type="button" data-opt="' + k + '">' +
            "<strong>" + esc(o.nom) + "</strong><small>" + esc(o.desc) + "</small></button></li>";
        })
        .join("") +
      "</ul>" +
      (i > 0
        ? '<div class="btns"><button class="btn btn--creux" type="button" data-retour>Revenir à la question précédente</button></div>'
        : "");

    hote.querySelectorAll("[data-opt]").forEach(function (b) {
      b.addEventListener("click", function () {
        reponses[i] = parseInt(b.getAttribute("data-opt"), 10);
        if (i + 1 < Q.length) ecranQuestion(i + 1);
        else ecranDevis();
      });
    });
    var r = hote.querySelector("[data-retour]");
    if (r) r.addEventListener("click", function () { ecranQuestion(i - 1); });
    focus();
  }

  function ecranDevis() {
    var rec = recommandation();
    var p = rec.principale;
    var c = rec.complement;
    var gm = gamme(p.gamme);
    var h = honoraires(rec.score);
    var aujourdhui = new Date().toLocaleDateString("fr-BE", { day: "numeric", month: "long", year: "numeric" });

    var recap = Q.map(function (q, i) {
      return '<div class="devis__ligne"><dt>' + esc(q.titre.replace(/\s*\?$/, "")) + "</dt><dd>" +
        esc(q.options[reponses[i]].resume) + "</dd></div>";
    }).join("");

    hote.innerHTML =
      '<div class="devis">' +
      '<div class="devis__entete">' +
      '<div><p class="label" style="margin-bottom:.5rem">Proposition d’intervention</p>' +
      '<p class="devis__titre">Devis n° ' + esc(reference()) + "</p></div>" +
      '<p class="devis__ref">Établi le ' + esc(aujourdhui) + "<br>Validité&nbsp;: une législature<br>Réf. prestation&nbsp;: " +
      esc(p.ref) + "</p>" +
      "</div>" +

      "<h3>Votre situation, telle que vous nous l’avez décrite</h3>" +
      "<dl style='margin:0'>" + recap + "</dl>" +

      "<h3>Prestation recommandée</h3>" +
      '<p class="label" style="margin-bottom:.4rem">Gamme ' + esc(gm.num) + " — " + esc(gm.nom) + "</p>" +
      '<p class="devis__titre" style="margin-bottom:.6rem">' + esc(p.nom) + "</p>" +
      '<p class="chapeau">' + esc(p.accroche) + "</p>" +
      "<p>" + esc(p.detail) + "</p>" +

      '<dl style="margin:1.6rem 0 0">' +
      '<div class="devis__ligne"><dt>Montant de la prestation</dt><dd>' + esc(p.prix) + "</dd></div>" +
      '<div class="devis__ligne"><dt>Délai d’exécution</dt><dd>' + esc(p.delai) + "</dd></div>" +
      '<div class="devis__ligne"><dt>Honoraires du Cabinet</dt><dd>' + esc(h.texte) + "</dd></div>" +
      '<div class="devis__ligne"><dt>Taxe sur la valeur ajoutée</dt><dd>sans objet</dd></div>' +
      "</dl>" +
      '<div class="devis__total"><span>Ce que vous conservez</span><span>' +
      esc(Q[3].options[reponses[3]].resume) + "</span></div>" +

      '<div class="note note--hypothese"><span class="note__tag">Ce que vous perdez</span><p>' +
      esc(p.perte) + "</p></div>" +

      (c && c.id !== p.id
        ? '<h3>Prestation complémentaire suggérée</h3><p><strong>' + esc(c.nom) + "</strong> — " +
          esc(c.accroche) + " " + esc(c.prix) + ", " + esc(c.delai) + ".</p>"
        : "") +

      '<div class="devis__pied">' +
      "<h4 style='margin-top:1.5rem'>Conditions particulières</h4>" +
      window.DEVIS.conditions.map(function (t) { return "<p>" + esc(t) + "</p>"; }).join("") +
      "<p><em>" + esc(h.note) + "</em></p>" +
      "</div>" +
      "</div>" +

      '<div class="note note--sourcee"><span class="note__tag">Note de bas de page</span>' +
      "<p>" + esc(p.ancrage) + "</p>" +
      "<p><strong>Source&nbsp;:</strong> " + esc(p.source) + "</p>" +
      '<p>Ce devis est une fiction. Le fait qui en fixe le prix ne l’est pas. Les autres sont sur la page ' +
      '<a href="notes.html">Notes</a>.</p></div>' +

      '<div class="btns">' +
      '<button class="btn" type="button" data-recommencer>Établir un autre devis</button>' +
      '<button class="btn btn--creux" type="button" data-imprimer>Imprimer</button>' +
      '<a class="btn btn--creux" href="prestations.html">Voir tout le catalogue</a>' +
      "</div>";

    hote.querySelector("[data-recommencer]").addEventListener("click", function () {
      reponses = [];
      ecranQuestion(0);
    });
    hote.querySelector("[data-imprimer]").addEventListener("click", function () { window.print(); });
    focus();
  }

  function focus() {
    var h = hote.querySelector("h2, .devis__titre");
    if (!h) return;
    h.setAttribute("tabindex", "-1");
    try { h.focus({ preventScroll: true }); } catch (e) { h.focus(); }
  }

  ecranQuestion(0);
})();
