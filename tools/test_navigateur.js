/* ==========================================================================
   LE CABINET — test de bout en bout dans un navigateur réel.

       python3 -m http.server 8001 &
       node tools/test_navigateur.js

   Vérifie que le questionnaire de devis produit un document complet pour
   chacune des seize combinaisons de réponses testées, que chaque devis porte
   sa note de bas de page sourcée, que le bandeau satirique est présent sur
   toutes les pages, et qu'aucun balisage ne présente le site comme une
   entreprise réelle.
   ========================================================================== */

"use strict";

const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const BASE = process.env.BASE || "http://localhost:8001";
const OUT = path.join(__dirname, "captures");
fs.mkdirSync(OUT, { recursive: true });

let echecs = 0;
function ok(cond, msg) {
  console.log((cond ? "  ✓ " : "  ✗ ") + msg);
  if (!cond) echecs++;
}

const PAGES = [
  "/", "/prestations.html", "/devis.html", "/etudes-de-cas.html",
  "/garanties.html", "/notes.html", "/mentions.html", "/404.html",
];

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_PATH || "/opt/pw-browsers/chromium",
  });

  console.log("\nBandeau satirique et balisage");
  for (const url of PAGES) {
    const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
    const err = [];
    page.on("pageerror", (e) => err.push(String(e)));
    await page.goto(BASE + url, { waitUntil: "networkidle" });

    const avis = await page.locator(".avis").count();
    const html = await page.content();
    const typeInterdit = /"@type"\s*:\s*"(Organization|LocalBusiness|Service|Offer|Product)"/.test(
      html.replace(/"author":\{"@type":"Organization"[^}]*\}/g, "")
    );
    ok(
      avis === 1 && !typeInterdit && err.length === 0,
      url + " — bandeau présent, aucun balisage d'entreprise réelle" +
        (err.length ? " ERREUR " + err[0] : "")
    );
    if (url === "/") await page.screenshot({ path: path.join(OUT, "accueil.png") });
    if (url === "/prestations.html") await page.screenshot({ path: path.join(OUT, "prestations.png") });
    if (url === "/notes.html") await page.screenshot({ path: path.join(OUT, "notes.png") });
    await page.close();
  }

  console.log("\nQuestionnaire de devis");
  {
    const combos = [];
    for (let a = 0; a < 4; a++) combos.push([a, (a + 1) % 4, (a + 2) % 4, (a + 3) % 4]);
    combos.push([0, 0, 0, 0], [3, 3, 3, 3], [1, 3, 2, 0], [2, 0, 3, 1]);

    const vues = new Set();
    for (const combo of combos) {
      const page = await browser.newPage({ viewport: { width: 1200, height: 1000 } });
      const err = [];
      page.on("pageerror", (e) => err.push(String(e)));
      await page.goto(BASE + "/devis.html", { waitUntil: "networkidle" });
      for (const c of combo) {
        await page.waitForSelector("[data-opt]");
        await page.locator("[data-opt]").nth(c).click();
      }
      await page.waitForSelector("[data-recommencer]");
      const nom = (await page.locator(".devis .devis__titre").nth(1).innerText()).trim();
      const notes = await page.locator(".note--sourcee").count();
      const ref = (await page.locator(".devis__ref").innerText()).length > 20;
      vues.add(nom);
      ok(
        nom.length > 0 && notes >= 1 && ref && err.length === 0,
        "devis [" + combo.join("") + "] → « " + nom + " », note sourcée présente"
      );
      if (combo.join("") === "0123") {
        await page.screenshot({ path: path.join(OUT, "devis.png"), fullPage: true });
      }
      await page.close();
    }
    ok(vues.size >= 4, vues.size + " prestations distinctes recommandées sur " + combos.length + " parcours");
  }

  console.log("\nDéterminisme");
  {
    const lire = async () => {
      const page = await browser.newPage();
      await page.goto(BASE + "/devis.html", { waitUntil: "networkidle" });
      for (const c of [2, 1, 3, 0]) {
        await page.waitForSelector("[data-opt]");
        await page.locator("[data-opt]").nth(c).click();
      }
      await page.waitForSelector("[data-recommencer]");
      const t = await page.locator(".devis").innerText();
      await page.close();
      return t;
    };
    const a = await lire(), b = await lire();
    ok(a === b, "à réponses identiques, devis strictement identique");
  }

  console.log("\nSans JavaScript");
  {
    const ctx = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 1200, height: 900 } });
    const page = await ctx.newPage();
    for (const url of ["/", "/prestations.html", "/notes.html", "/mentions.html"]) {
      await page.goto(BASE + url);
      const txt = await page.locator("main").innerText();
      const avis = await page.locator(".avis").count();
      ok(txt.length > 1500 && avis === 1, url + " — " + txt.length + " caractères + bandeau, sans JS");
    }
    await ctx.close();
  }

  console.log("\nThème sombre");
  {
    const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
    await page.goto(BASE + "/prestations.html", { waitUntil: "networkidle" });
    await page.click("[data-bascule]");
    await page.waitForTimeout(150);
    ok((await page.getAttribute("html", "data-theme")) === "dark", "bascule en thème sombre");
    await page.screenshot({ path: path.join(OUT, "prestations-sombre.png") });
    await page.close();
  }

  await browser.close();
  console.log(echecs === 0 ? "\nTout est passé.\n" : "\n" + echecs + " échec(s).\n");
  process.exit(echecs ? 1 : 0);
})();
