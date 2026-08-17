/* ==========================================================================
   LE CABINET — noyau commun
   Thème, navigation courante, compteurs, année. Aucune dépendance.
   Aucun traqueur, aucun cookie, aucune requête vers un tiers : la seule chose
   que ce site conserve est votre préférence de thème, et il la conserve chez
   vous.
   ========================================================================== */
(function () {
  "use strict";

  var CLE = "cabinet.theme";
  var memoire = {};
  var stock = {
    lire: function (k) {
      try { var v = localStorage.getItem(k); return v === null ? memoire[k] : v; }
      catch (e) { return memoire[k]; }
    },
    ecrire: function (k, v) {
      memoire[k] = v;
      try { localStorage.setItem(k, v); } catch (e) { /* navigation privée */ }
    },
  };

  function appliquer(t) {
    if (t === "dark" || t === "light") document.documentElement.setAttribute("data-theme", t);
    else document.documentElement.removeAttribute("data-theme");
  }
  appliquer(stock.lire(CLE));

  function actuel() {
    return document.documentElement.getAttribute("data-theme") || "light";
  }

  function brancherTheme() {
    var b = document.querySelector("[data-bascule]");
    if (!b) return;
    function sync() {
      var t = actuel();
      b.textContent = t === "dark" ? "☼" : "☾";
      b.setAttribute("aria-label", t === "dark" ? "Passer au thème clair" : "Passer au thème sombre");
      b.setAttribute("title", b.getAttribute("aria-label"));
    }
    sync();
    b.addEventListener("click", function () {
      var suivant = actuel() === "dark" ? "light" : "dark";
      appliquer(suivant); stock.ecrire(CLE, suivant); sync();
    });
  }

  function marquerPage() {
    var ici = location.pathname.replace(/index\.html$/, "").replace(/\/+$/, "/") || "/";
    document.querySelectorAll(".nav a[href]").forEach(function (a) {
      var p = new URL(a.getAttribute("href"), location.href).pathname
        .replace(/index\.html$/, "").replace(/\/+$/, "/") || "/";
      if (p === ici) a.setAttribute("aria-current", "page");
    });
  }

  function annee() {
    document.querySelectorAll("[data-annee]").forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  /* Les compteurs. Ils ne comptent rien d'autre que le temps qui passe depuis
     une date publique. C'est leur seule fonction, et elle suffit. */
  function compteurs() {
    var els = document.querySelectorAll("[data-depuis]");
    if (!els.length) return;
    var maintenant = Date.now();
    els.forEach(function (el) {
      var d = new Date(el.getAttribute("data-depuis") + "T00:00:00Z").getTime();
      if (isNaN(d)) return;
      var jours = Math.floor((maintenant - d) / 86400000);
      if (jours < 0) jours = 0;
      var cible = el.querySelector("[data-valeur]");
      if (!cible) return;
      if (jours >= 730) {
        var ans = Math.floor(jours / 365.2425);
        cible.innerHTML = ans + '<span class="compteur__unite">ans</span>';
        cible.setAttribute("title", jours.toLocaleString("fr-BE") + " jours");
      } else {
        cible.innerHTML = jours.toLocaleString("fr-BE") + '<span class="compteur__unite">jours</span>';
      }
    });
  }

  function init() { marquerPage(); brancherTheme(); annee(); compteurs(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();

  window.CABINET = {
    esc: function (s) {
      return String(s).replace(/[&<>"']/g, function (c) {
        return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
      });
    },
  };
})();
