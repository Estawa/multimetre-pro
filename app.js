/* Multimètre Pro by C. Guilhem — appli autonome (hors ligne), données dans data.json */
"use strict";

let D = null;                       // contenu (data.json)
const S = {                         // état de navigation
  onglet: "mesurer", vue: null,     // vue = {type, ...}
  retourDep: null,                  // {depId, etape} quand on vient d'un dépannage
  recherche: { mesurer: "", depanner: "", astuces: "" },
};
const NIV = { ok: "✅ Bon", attention: "⚠️ À surveiller", ko: "❌ Problème" };
const NIV_CSV = { ok: "Bon", attention: "À surveiller", ko: "Problème" };

// ---------------------------------------------------------------- stockage
const store = {
  get(k, d) { try { const v = localStorage.getItem("mp_" + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem("mp_" + k, JSON.stringify(v)); } catch (e) { toast("Stockage impossible sur ce navigateur"); } },
};
const prenom = () => store.get("prenom", "") || "toi";

// ---------------------------------------------------------------- utilitaires
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const nf = (v, d = 3) => {
  if (!isFinite(v)) return "—";
  const a = Math.abs(v);
  const dec = a >= 100 ? 1 : a >= 10 ? 2 : d;
  return Number(v.toFixed(dec)).toLocaleString("fr-FR");
};
const norm = s => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
function toast(t) { const el = $("#toast"); el.textContent = t; el.classList.remove("cache"); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.add("cache"), 2200); }
function modale(html) { $("#modaleContenu").innerHTML = html; $("#modale").classList.remove("cache"); }
function fermerModale() { $("#modale").classList.add("cache"); }
function lireNombre(s) { if (s === null || s === undefined) return NaN; return parseFloat(String(s).replace(",", ".").replace(/\s/g, "")); }

// multiplicateurs d'unité
const UNITES = {
  "Ω": [["Ω", 1], ["kΩ", 1e3], ["MΩ", 1e6]],
  "µF": [["µF", 1], ["nF", 1e-3], ["mF", 1e3]],
  "A": [["A", 1], ["mA", 1e-3]],
  "V": [["V", 1], ["mV", 1e-3]],
  "Hz": [["Hz", 1], ["kHz", 1e3]],
  "°C": [["°C", 1]],
};
function fmtU(v, unite) {
  if (unite === "Ω") { if (Math.abs(v) >= 1e6) return nf(v / 1e6) + " MΩ"; if (Math.abs(v) >= 1e3) return nf(v / 1e3) + " kΩ"; }
  if (unite === "A" && Math.abs(v) < 1 && v !== 0) return nf(v * 1000) + " mA";
  if (unite === "V" && Math.abs(v) < 1 && v !== 0) return nf(v * 1000) + " mV";
  return nf(v) + " " + unite;
}

// ---------------------------------------------------------------- interprétation
function attendu(ctx, n) {
  if (ctx.calcul === "r_depuis_p") return 52900 / n;
  if (ctx.calcul === "i_depuis_p") return n / 230;
  return n;
}
function interpreter(m, ctx, valeur, nominal) {
  if (valeur === "OL") return ctx.ol ? { ...ctx.ol } : { niveau: "attention", texte: "OL : la valeur dépasse la gamme. En Ω ou en bip, ça veut dire circuit coupé ; en V ou en A, la valeur est trop grande pour le calibre." };
  let v = valeur, ref = null, info = "";
  if (ctx.interp === "nominal") {
    if (!(nominal > 0)) return { niveau: "attention", texte: "Saisis d'abord : " + ctx.nominal_label + "." };
    ref = attendu(ctx, nominal);
    v = (valeur / ref) * 100;
    info = "Valeur attendue : " + fmtU(ref, m.unite) + " — ta mesure en représente " + nf(v, 0) + " %.";
  }
  const p = ctx.plages.find(x => v >= x.min && v < x.max) || ctx.plages[ctx.plages.length - 1];
  return { niveau: p.niveau, texte: p.texte, info };
}

// ---------------------------------------------------------------- navigation
function aller(onglet, vue = null) { S.onglet = onglet; S.vue = vue; rendre(); window.scrollTo(0, 0); }
function rendre() {
  document.querySelectorAll("#onglets button").forEach(b => b.classList.toggle("actif", b.dataset.onglet === S.onglet));
  const v = $("#vue");
  const f = { mesurer: vueMesurer, depanner: vueDepanner, pince: vuePince, carnet: vueCarnet, outils: vueOutils, astuces: vueAstuces }[S.onglet];
  v.innerHTML = "";
  f(v);
}

// ================================================================ ACCUEIL / MESURER
function vueMesurer(v) {
  if (S.vue && S.vue.type === "mesure") return vueMesure(v);
  const h = new Date().getHours();
  const salut = h < 6 ? "Bonsoir" : h < 18 ? "Salut" : "Bonsoir";
  v.innerHTML = `
    <div class="accueil-salut">${salut} ${esc(prenom())} 👋</div>
    <p class="doux" style="margin-top:0">Qu'est-ce qu'on mesure ? Choisis une mesure, je te guide pas à pas et je t'explique le résultat.</p>
    <input class="recherche" id="rech" placeholder="🔎 Chercher (pile, prise, fusible, frigo…)" value="${esc(S.recherche.mesurer)}">
    <div id="res"></div>`;
  const r = $("#res", v);
  const remplir = () => {
    const q = norm(S.recherche.mesurer.trim());
    let html = "";
    if (!q) {
      html += `<div class="info secu"><b>Rappel sécurité :</b> jamais de mesure en Ω, bip, diode ou condensateur sous tension. Sur le 230 V : tester – mesurer – tester. <button class="lien" id="voirSecu" style="color:var(--ko)">Toutes les règles</button></div>`;
      html += `<div class="liste">` + D.mesures.map(m => `
        <button class="item" data-m="${m.id}"><span class="ico">${m.icone}</span><span class="tx">${esc(m.titre)}<small>${m.contextes.length} situation${m.contextes.length > 1 ? "s" : ""} · molette : ${esc(m.molette.split(",")[0].split(" puis")[0])}</small></span><span class="fl">›</span></button>`).join("") + `</div>`;
    } else {
      const lignes = [];
      D.mesures.forEach(m => m.contextes.forEach(c => {
        if (norm(m.titre + " " + c.nom).includes(q)) lignes.push(`<button class="item" data-m="${m.id}" data-c="${c.id}"><span class="ico">${m.icone}</span><span class="tx">${esc(c.nom)}<small>${esc(m.titre)}</small></span><span class="fl">›</span></button>`);
      }));
      D.depannages.forEach(d => { if (norm(d.titre + " " + d.cat).includes(q)) lignes.push(`<button class="item" data-d="${d.id}"><span class="ico">🛠️</span><span class="tx">${esc(d.titre)}<small>Dépannage · ${esc(d.cat)}</small></span><span class="fl">›</span></button>`); });
      html = lignes.length ? `<div class="liste">${lignes.join("")}</div>` : `<p class="doux">Rien trouvé pour « ${esc(S.recherche.mesurer)} ». Essaie un autre mot (ex. « batterie », « radiateur », « LED »).</p>`;
    }
    r.innerHTML = html;
    r.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { S.retourDep = null; aller("mesurer", { type: "mesure", id: b.dataset.m, ctx: b.dataset.c || null }); });
    r.querySelectorAll("[data-d]").forEach(b => b.onclick = () => aller("depanner", { type: "dep", id: b.dataset.d }));
    const vs = $("#voirSecu", r); if (vs) vs.onclick = afficherSecurite;
  };
  $("#rech", v).oninput = e => { S.recherche.mesurer = e.target.value; remplir(); };
  remplir();
}

function vueMesure(v) {
  const m = D.mesures.find(x => x.id === S.vue.id);
  if (!S.vue.ctx) S.vue.ctx = m.contextes[0].id;
  const ctx = m.contextes.find(c => c.id === S.vue.ctx) || m.contextes[0];
  S.vue.faites = S.vue.faites || [];
  const unites = UNITES[m.unite] || [[m.unite, 1]];
  const retour = S.retourDep ? `<button class="retour" id="ret">‹ Retour au dépannage</button>` : `<button class="retour" id="ret">‹ Toutes les mesures</button>`;
  v.innerHTML = `${retour}
    <h1>${m.icone} ${esc(m.titre)}</h1>
    <div class="carte">
      <div class="reglage"><b>🎛️ Molette</b><span>${esc(m.molette)}</span><b>🔌 Cordons</b><span>${esc(m.cordons)}</span></div>
    </div>
    <h3>1. Ta situation</h3>
    <div class="puces">${m.contextes.map(c => `<button class="puce ${c.id === ctx.id ? "actif" : ""}" data-c="${c.id}">${esc(c.nom)}</button>`).join("")}</div>
    ${ctx.astuce ? `<div class="info astuce">💡 ${esc(ctx.astuce)}</div>` : ""}
    <h3>2. La procédure</h3>
    <div class="carte">
      <div class="avancement" id="av"></div><div class="barre"><div id="barre"></div></div>
      ${m.etapes.map((e, i) => `<label class="etape ${S.vue.faites.includes(i) ? "faite" : ""}"><input type="checkbox" data-i="${i}" ${S.vue.faites.includes(i) ? "checked" : ""}><span class="num">${i + 1}</span><span class="txt">${esc(e)}</span></label>`).join("")}
    </div>
    ${m.astuces && m.astuces.length ? `<details class="carte"><summary><b>💡 Astuces pour cette mesure (${m.astuces.length})</b></summary>${m.astuces.map(a => `<p>• ${esc(a)}</p>`).join("")}</details>` : ""}
    <h3>3. Ton résultat</h3>
    <div class="carte" id="zoneSaisie"></div>
    <div id="verdict"></div>`;
  $("#ret", v).onclick = () => {
    if (S.retourDep) { const r = S.retourDep; S.retourDep = null; aller("depanner", { type: "dep", id: r.depId, etape: r.etape }); }
    else aller("mesurer");
  };
  v.querySelectorAll(".puce").forEach(b => b.onclick = () => { S.vue.ctx = b.dataset.c; S.vue.resultat = null; rendre(); });
  const maj = () => {
    const n = S.vue.faites.length, t = m.etapes.length;
    $("#av", v).textContent = n === t ? `Toutes les étapes sont faites (${t} sur ${t}) : saisis ta mesure.` : `Étape ${Math.min(n + 1, t)} sur ${t}` + (n ? ` · ${n} faite${n > 1 ? "s" : ""}` : "");
    $("#barre", v).style.width = (100 * n / t) + "%";
  };
  v.querySelectorAll(".etape input").forEach(cb => cb.onchange = () => {
    const i = +cb.dataset.i;
    S.vue.faites = cb.checked ? [...new Set([...S.vue.faites, i])] : S.vue.faites.filter(x => x !== i);
    cb.closest(".etape").classList.toggle("faite", cb.checked); maj();
  });
  maj();

  const z = $("#zoneSaisie", v);
  if (ctx.interp === "choix") {
    z.innerHTML = `<p style="margin-top:0">Qu'est-ce que tu observes ?</p><div class="choix">${ctx.choix.map((c, i) => `<button class="bouton second" data-i="${i}">${esc(c.label)}</button>`).join("")}</div>`;
    z.querySelectorAll("[data-i]").forEach(b => b.onclick = () => {
      const c = ctx.choix[+b.dataset.i];
      afficherVerdict(m, ctx, { niveau: c.niveau, texte: c.texte }, c.label, "");
    });
  } else {
    const nomVal = S.vue.nominal || "";
    z.innerHTML = `
      ${ctx.interp === "nominal" ? `<label class="lab">${esc(ctx.nominal_label)}</label><input class="champ" id="nominal" inputmode="decimal" value="${esc(nomVal)}" placeholder="ex. ${ctx.calcul === "r_depuis_p" || ctx.calcul === "i_depuis_p" ? "2000" : "12"}"><div id="attendu" class="doux" style="font-size:14px;margin-top:4px"></div>` : ""}
      <label class="lab">Valeur affichée par la pince</label>
      <div class="saisie">
        <input id="val" inputmode="decimal" placeholder="ex. 1,48">
        ${unites.length > 1 ? `<select id="mult">${unites.map(u => `<option value="${u[1]}">${u[0]}</option>`).join("")}</select>` : `<span style="align-self:center;font-weight:700">${esc(m.unite)}</span>`}
        <button class="bouton second" id="btnOL">OL</button>
      </div>
      <button class="bouton large" id="btnInterp">Interpréter ma mesure</button>`;
    const nomEl = $("#nominal", z);
    const majAttendu = () => {
      if (!nomEl) return;
      const n = lireNombre(nomEl.value); S.vue.nominal = nomEl.value;
      $("#attendu", z).textContent = n > 0 && ctx.calcul !== "identite" ? "➜ Valeur normale attendue : environ " + fmtU(attendu(ctx, n), m.unite) : "";
    };
    if (nomEl) { nomEl.oninput = majAttendu; majAttendu(); }
    const go = (ol) => {
      const n = nomEl ? lireNombre(nomEl.value) : NaN;
      if (ol) return afficherVerdict(m, ctx, interpreter(m, ctx, "OL", n), "OL", nomEl ? nomEl.value : "");
      const raw = lireNombre($("#val", z).value);
      if (isNaN(raw)) return toast("Saisis la valeur lue sur la pince");
      const mult = $("#mult", z) ? +$("#mult", z).value : 1;
      const val = raw * mult;
      afficherVerdict(m, ctx, interpreter(m, ctx, val, n), fmtU(val, m.unite), nomEl ? nomEl.value : "");
    };
    $("#btnInterp", z).onclick = () => go(false);
    $("#btnOL", z).onclick = () => go(true);
    $("#val", z).onkeydown = e => { if (e.key === "Enter") go(false); };
  }
}

function afficherVerdict(m, ctx, res, valeurTxt, nominal) {
  const el = $("#verdict");
  el.innerHTML = `<div class="verdict ${res.niveau}">
      <div class="tete">${NIV[res.niveau]}</div>
      <div><b>Mesure :</b> ${esc(valeurTxt)}${nominal && ctx.interp === "nominal" ? ` <span class="doux">(${esc(ctx.nominal_label)} : ${esc(nominal)})</span>` : ""}</div>
      ${res.info ? `<div class="doux" style="font-size:14px">${esc(res.info)}</div>` : ""}
      <p style="margin-bottom:0">${esc(res.texte)}</p>
    </div>
    <div class="carte" style="margin-top:12px">
      <label class="lab" style="margin-top:0">Objet mesuré (pour le carnet)</label>
      <input class="champ" id="objet" placeholder="ex. Guirlande cuisine, Batterie Scénic…">
      <label class="lab">Note (facultatif)</label>
      <input class="champ" id="note" placeholder="ex. mesuré à froid, après 2 h de repos…">
      <button class="bouton large" id="btnSave">📒 Enregistrer dans le carnet</button>
      ${S.retourDep ? `<button class="bouton second large" id="btnRetDep">‹ Retour au dépannage (étape suivante)</button>` : ""}
    </div>`;
  $("#btnSave").onclick = () => {
    const c = store.get("carnet", []);
    c.unshift({ id: Date.now(), date: new Date().toISOString(), objet: $("#objet").value.trim(), mesure: m.titre, contexte: ctx.nom,
      valeur: valeurTxt, nominal: ctx.interp === "nominal" ? (nominal ? ctx.nominal_label + " : " + nominal : "") : "", niveau: res.niveau, verdict: res.texte, note: $("#note").value.trim() });
    store.set("carnet", c); toast("Mesure enregistrée dans le carnet ✔");
  };
  const rd = $("#btnRetDep");
  if (rd) rd.onclick = () => { const r = S.retourDep; S.retourDep = null; aller("depanner", { type: "dep", id: r.depId, etape: r.etape + 1 }); };
  el.scrollIntoView({ behavior: "smooth", block: "start" });
}

// ================================================================ DÉPANNER
function vueDepanner(v) {
  if (S.vue && S.vue.type === "dep") return vueDep(v);
  v.innerHTML = `<h1>🛠️ Dépanner</h1>
    <p class="doux" style="margin-top:0">Choisis ta panne, ${esc(prenom())}. Je te donne les étapes dans l'ordre, et chaque mesure s'ouvre en un geste.</p>
    <input class="recherche" id="rech" placeholder="🔎 Chercher une panne (guirlande, prise, voiture…)" value="${esc(S.recherche.depanner)}">
    <div id="res"></div>`;
  const r = $("#res", v);
  const remplir = () => {
    const q = norm(S.recherche.depanner.trim());
    const liste = D.depannages.filter(d => !q || norm(d.titre + " " + d.cat + " " + d.etapes.map(e => e.texte).join(" ")).includes(q));
    const cats = [...new Set(liste.map(d => d.cat))];
    r.innerHTML = liste.length ? cats.map(c => `<div class="cat-titre">${esc(c)}</div><div class="liste">` + liste.filter(d => d.cat === c).map(d =>
      `<button class="item" data-d="${d.id}"><span class="tx">${esc(d.titre)}<small>${d.etapes.length} étapes</small></span><span class="fl">›</span></button>`).join("") + `</div>`).join("")
      : `<p class="doux">Aucune panne ne correspond. Essaie un autre mot.</p>`;
    r.querySelectorAll("[data-d]").forEach(b => b.onclick = () => aller("depanner", { type: "dep", id: b.dataset.d }));
  };
  $("#rech", v).oninput = e => { S.recherche.depanner = e.target.value; remplir(); };
  remplir();
}

function vueDep(v) {
  const d = D.depannages.find(x => x.id === S.vue.id);
  const faites = store.get("dep_" + d.id, []);
  const total = d.etapes.length;
  v.innerHTML = `<button class="retour" id="ret">‹ Toutes les pannes</button>
    <h1>${esc(d.titre)}</h1>
    <div class="doux" style="margin-top:-6px;margin-bottom:8px">${esc(d.cat)}</div>
    <div class="carte">
      <div class="avancement" id="av"></div><div class="barre"><div id="barre"></div></div>
      ${d.etapes.map((e, i) => {
        const m = e.mesure ? D.mesures.find(x => x.id === e.mesure) : null;
        const c = m && e.ctx ? m.contextes.find(x => x.id === e.ctx) : null;
        return `<div class="etape ${faites.includes(i) ? "faite" : ""}" id="et${i}">
          <input type="checkbox" data-i="${i}" ${faites.includes(i) ? "checked" : ""}>
          <span class="num">${i + 1}</span>
          <div style="flex:1"><div class="txt">${esc(e.texte)}</div>
          ${m ? `<button class="bouton petit" style="margin-top:6px" data-m="${m.id}" data-c="${c ? c.id : ""}" data-i="${i}">${m.icone} Mesurer : ${esc(c ? c.nom : m.titre)}</button>` : ""}</div></div>`;
      }).join("")}
      <button class="bouton second petit" id="raz" style="margin-top:10px">Tout décocher</button>
    </div>
    <div class="info">💡 Si tu bloques, va du plus simple au plus compliqué : alimentation, câble, interrupteur, fusible, puis l'intérieur de l'appareil.</div>`;
  $("#ret", v).onclick = () => aller("depanner");
  const maj = () => {
    const f = store.get("dep_" + d.id, []);
    const prochaine = d.etapes.findIndex((_, i) => !f.includes(i));
    $("#av", v).textContent = prochaine === -1 ? `Toutes les étapes sont faites (${total} sur ${total}).` : `Étape ${prochaine + 1} sur ${total} · ${f.length} faite${f.length > 1 ? "s" : ""}`;
    $("#barre", v).style.width = (100 * f.length / total) + "%";
  };
  v.querySelectorAll(".etape input").forEach(cb => cb.onchange = () => {
    const i = +cb.dataset.i; let f = store.get("dep_" + d.id, []);
    f = cb.checked ? [...new Set([...f, i])] : f.filter(x => x !== i);
    store.set("dep_" + d.id, f); cb.closest(".etape").classList.toggle("faite", cb.checked); maj();
  });
  v.querySelectorAll("[data-m]").forEach(b => b.onclick = () => {
    const i = +b.dataset.i; let f = store.get("dep_" + d.id, []);
    if (!f.includes(i)) { f.push(i); store.set("dep_" + d.id, f); }
    S.retourDep = { depId: d.id, etape: i };
    aller("mesurer", { type: "mesure", id: b.dataset.m, ctx: b.dataset.c || null });
  });
  $("#raz", v).onclick = () => { store.set("dep_" + d.id, []); rendre(); };
  maj();
  if (S.vue.etape !== undefined) { const el = $("#et" + Math.min(S.vue.etape, total - 1), v); if (el) setTimeout(() => el.scrollIntoView({ behavior: "smooth", block: "center" }), 50); }
}

// ================================================================ MA PINCE
function vuePince(v) {
  const A = D.appareil;
  const bloc = (titre, arr, k) => `<h2>${titre}</h2>` + arr.map(x => `<div class="carte"><b>${esc(x[k])}</b><div>${esc(x.texte)}</div></div>`).join("");
  v.innerHTML = `<h1>🔴 Ma pince</h1>
    <div class="carte"><b>${esc(A.nom)}</b><p style="margin-bottom:0">${esc(A.resume)}</p></div>
    <button class="bouton large" id="secu" style="background:var(--ko)">⚠️ Les règles de sécurité</button>
    ${bloc("🎛️ La molette, position par position", A.molette, "pos")}
    ${bloc("🔘 Les boutons", A.boutons, "nom")}
    ${bloc("🔌 Les bornes et la mâchoire", A.bornes, "nom")}
    ${bloc("🖥️ Ce que veut dire l'écran", A.ecran, "nom")}
    ${A.limites ? bloc("🚫 Ce que ta pince ne sait pas faire", A.limites, "nom") : ""}`;
  $("#secu", v).onclick = afficherSecurite;
}
function afficherSecurite() {
  modale(`<h2 style="margin-top:0">⚠️ Sécurité</h2>` + D.securite.map(s => `<div class="info secu">${esc(s)}</div>`).join(""));
}

// ================================================================ CARNET
function vueCarnet(v) {
  const c = store.get("carnet", []);
  v.innerHTML = `<h1>📒 Carnet de mesures</h1>
    <input class="recherche" id="rech" placeholder="🔎 Chercher dans le carnet">
    <div class="grille2">
      <button class="bouton second petit" id="csv">⬇️ Export tableur (CSV)</button>
      <button class="bouton second petit" id="sauv">💾 Sauvegarder (JSON)</button>
      <button class="bouton second petit" id="rest">📂 Restaurer une sauvegarde</button>
      <button class="bouton second petit" id="vider">🗑️ Tout effacer</button>
    </div>
    <input type="file" id="fichier" accept=".json,application/json" class="cache">
    <div id="liste" style="margin-top:12px"></div>`;
  const L = $("#liste", v);
  const remplir = q => {
    q = norm(q || "");
    const f = c.filter(x => !q || norm([x.objet, x.mesure, x.contexte, x.valeur, x.verdict, x.note].join(" ")).includes(q));
    L.innerHTML = !c.length ? `<p class="doux">Ton carnet est vide, ${esc(prenom())}. Après chaque mesure interprétée, appuie sur « Enregistrer dans le carnet ».</p>`
      : `<p class="doux">${f.length} mesure${f.length > 1 ? "s" : ""}</p>` + f.map(x => `<div class="carte">
        <div class="ligne-carnet"><div><b>${esc(x.objet || "Sans nom")}</b><div class="doux" style="font-size:13px">${new Date(x.date).toLocaleString("fr-FR")}</div></div><div class="val">${esc(x.valeur)}</div></div>
        <div style="margin:6px 0"><span class="pastille ${x.niveau}">${NIV_CSV[x.niveau]}</span> <span class="doux" style="font-size:14px">${esc(x.contexte)}</span></div>
        <div style="font-size:14px">${esc(x.verdict)}</div>
        ${x.nominal ? `<div class="doux" style="font-size:13px">${esc(x.nominal)}</div>` : ""}
        ${x.note ? `<div style="font-size:14px;margin-top:4px">📝 ${esc(x.note)}</div>` : ""}
        <button class="bouton second petit" data-sup="${x.id}" style="margin-top:8px">Supprimer</button></div>`).join("");
    L.querySelectorAll("[data-sup]").forEach(b => b.onclick = () => {
      if (!confirm("Supprimer cette mesure ?")) return;
      const i = c.findIndex(x => String(x.id) === b.dataset.sup); c.splice(i, 1); store.set("carnet", c); remplir($("#rech", v).value);
    });
  };
  $("#rech", v).oninput = e => remplir(e.target.value);
  const telecharger = (nom, contenu, type) => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([contenu], { type })); a.download = nom; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); };
  const jour = () => new Date().toISOString().slice(0, 10);
  $("#csv", v).onclick = () => {
    if (!c.length) return toast("Carnet vide");
    const q = s => `"${String(s || "").replace(/"/g, '""')}"`;
    const lignes = [["Date", "Objet", "Mesure", "Situation", "Valeur", "Référence", "Verdict", "Explication", "Note"].join(";")]
      .concat(c.map(x => [new Date(x.date).toLocaleString("fr-FR"), x.objet, x.mesure, x.contexte, x.valeur, x.nominal, NIV_CSV[x.niveau], x.verdict, x.note].map(q).join(";")));
    telecharger("carnet-multimetre-" + jour() + ".csv", "﻿" + lignes.join("\r\n"), "text/csv;charset=utf-8");
  };
  $("#sauv", v).onclick = () => {
    const tout = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith("mp_")) tout[k] = localStorage.getItem(k); }
    telecharger("sauvegarde-multimetre-pro-" + jour() + ".json", JSON.stringify({ appli: "multimetre-pro", version: D.version, donnees: tout }), "application/json");
  };
  $("#rest", v).onclick = () => $("#fichier", v).click();
  $("#fichier", v).onchange = e => {
    const f = e.target.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => {
      try {
        const j = JSON.parse(r.result);
        if (j.appli !== "multimetre-pro") throw 0;
        if (!confirm("Remplacer tes données actuelles par cette sauvegarde ?")) return;
        Object.entries(j.donnees).forEach(([k, val]) => localStorage.setItem(k, val));
        toast("Sauvegarde restaurée ✔"); appliquerTheme(); rendre();
      } catch (er) { toast("Ce fichier n'est pas une sauvegarde de Multimètre Pro"); }
    };
    r.readAsText(f);
  };
  $("#vider", v).onclick = () => { if (c.length && confirm("Effacer toutes les mesures du carnet ? (pense à sauvegarder avant)")) { store.set("carnet", []); rendre(); } };
  remplir("");
}

// ================================================================ OUTILS
const COULEURS = [["Noir", "#000"], ["Marron", "#7b3f00"], ["Rouge", "#d32f2f"], ["Orange", "#f57c00"], ["Jaune", "#fbc02d"], ["Vert", "#388e3c"], ["Bleu", "#1976d2"], ["Violet", "#7b1fa2"], ["Gris", "#9e9e9e"], ["Blanc", "#fff"]];
const MULT = [["Noir ×1", 1, "#000"], ["Marron ×10", 10, "#7b3f00"], ["Rouge ×100", 100, "#d32f2f"], ["Orange ×1 k", 1e3, "#f57c00"], ["Jaune ×10 k", 1e4, "#fbc02d"], ["Vert ×100 k", 1e5, "#388e3c"], ["Bleu ×1 M", 1e6, "#1976d2"], ["Or ×0,1", 0.1, "#c9a227"], ["Argent ×0,01", 0.01, "#bdbdbd"]];
const TOL = [["Or ±5 %", 5, "#c9a227"], ["Argent ±10 %", 10, "#bdbdbd"], ["Marron ±1 %", 1, "#7b3f00"], ["Rouge ±2 %", 2, "#d32f2f"]];

function vueOutils(v) {
  const kwh = store.get("kwh", D.outils.kwh_defaut);
  v.innerHTML = `<h1>🧮 Outils</h1>
  <details class="carte" open><summary><b>⚡ Loi d'Ohm et puissance</b></summary>
    <p class="doux" style="font-size:14px">Remplis 2 cases, je calcule les 2 autres.</p>
    <div class="grille2">
      <div><label class="lab">Tension U (V)</label><input class="champ" id="oU" inputmode="decimal"></div>
      <div><label class="lab">Courant I (A)</label><input class="champ" id="oI" inputmode="decimal"></div>
      <div><label class="lab">Résistance R (Ω)</label><input class="champ" id="oR" inputmode="decimal"></div>
      <div><label class="lab">Puissance P (W)</label><input class="champ" id="oP" inputmode="decimal"></div>
    </div>
    <div class="grille2"><button class="bouton large" id="oCalc">Calculer</button><button class="bouton second large" id="oRaz">Effacer</button></div>
    <div class="resultat" id="oRes"></div>
  </details>
  <details class="carte"><summary><b>💶 Coût de consommation</b></summary>
    <div class="grille2">
      <div><label class="lab">Puissance (W)</label><input class="champ" id="cW" inputmode="decimal" placeholder="ex. 2000"></div>
      <div><label class="lab">…ou courant mesuré (A)</label><input class="champ" id="cA" inputmode="decimal" placeholder="ex. 8,7"></div>
      <div><label class="lab">Heures par jour</label><input class="champ" id="cH" inputmode="decimal" value="1"></div>
      <div><label class="lab">Nombre de jours</label><input class="champ" id="cJ" inputmode="decimal" value="30"></div>
    </div>
    <label class="lab">Prix du kWh (€) — mémorisé</label><input class="champ" id="cK" inputmode="decimal" value="${String(kwh).replace(".", ",")}">
    <button class="bouton large" id="cCalc">Calculer</button>
    <div class="resultat" id="cRes"></div>
  </details>
  <details class="carte"><summary><b>🔥 Résistance attendue d'un appareil chauffant</b></summary>
    <div class="grille2">
      <div><label class="lab">Puissance (W)</label><input class="champ" id="rP" inputmode="decimal" placeholder="ex. 2000"></div>
      <div><label class="lab">Tension (V)</label><input class="champ" id="rU" inputmode="decimal" value="230"></div>
    </div>
    <div class="resultat" id="rRes"></div>
    <button class="bouton second large" id="rMes">🧪 Mesurer cet élément chauffant</button>
  </details>
  <details class="carte"><summary><b>🌈 Code couleurs des résistances (4 anneaux)</b></summary>
    <div class="anneaux"><div class="resis"><span id="a1"></span><span id="a2"></span><span id="a3"></span><span id="a4"></span></div></div>
    <div class="grille2">
      <div><label class="lab">1er anneau</label><select class="champ" id="s1">${COULEURS.map((c, i) => `<option value="${i}" ${i === 1 ? "selected" : ""}>${c[0]} (${i})</option>`).join("")}</select></div>
      <div><label class="lab">2e anneau</label><select class="champ" id="s2">${COULEURS.map((c, i) => `<option value="${i}">${c[0]} (${i})</option>`).join("")}</select></div>
      <div><label class="lab">Multiplicateur</label><select class="champ" id="s3">${MULT.map((c, i) => `<option value="${i}" ${i === 3 ? "selected" : ""}>${c[0]}</option>`).join("")}</select></div>
      <div><label class="lab">Tolérance</label><select class="champ" id="s4">${TOL.map((c, i) => `<option value="${i}">${c[0]}</option>`).join("")}</select></div>
    </div>
    <div class="resultat" id="sRes"></div>
    <p class="doux" style="font-size:14px">Lis les anneaux en partant du côté opposé à l'anneau or ou argent.</p>
    <button class="bouton second large" id="sMes">🧪 Vérifier cette résistance à la pince</button>
  </details>
  <details class="carte"><summary><b>🔁 Conversions d'unités</b></summary>
    <p>1 kΩ = 1 000 Ω · 1 MΩ = 1 000 kΩ<br>1 A = 1 000 mA · 1 mA = 1 000 µA<br>1 V = 1 000 mV<br>1 µF = 1 000 nF · 1 nF = 1 000 pF · MFD = µF<br>1 kW = 1 000 W · 1 kWh = 1 kW pendant 1 heure<br>°F = °C × 1,8 + 32</p>
  </details>`;
  // Ohm
  const champs = ["oU", "oI", "oR", "oP"];
  $("#oCalc", v).onclick = () => {
    let [U, I, R, P] = champs.map(id => lireNombre($("#" + id, v).value));
    const ok = x => !isNaN(x);
    const n = [U, I, R, P].filter(ok).length;
    if (n < 2) return toast("Remplis au moins 2 cases");
    if (ok(U) && ok(I)) { R = U / I; P = U * I; }
    else if (ok(U) && ok(R)) { I = U / R; P = U * I; }
    else if (ok(U) && ok(P)) { I = P / U; R = U / I; }
    else if (ok(I) && ok(R)) { U = I * R; P = U * I; }
    else if (ok(I) && ok(P)) { U = P / I; R = U / I; }
    else if (ok(R) && ok(P)) { U = Math.sqrt(P * R); I = U / R; }
    $("#oRes", v).innerHTML = `U = ${nf(U)} V · I = ${fmtU(I, "A")}<br>R = ${fmtU(R, "Ω")} · P = ${nf(P)} W`;
  };
  $("#oRaz", v).onclick = () => { champs.forEach(id => $("#" + id, v).value = ""); $("#oRes", v).textContent = ""; };
  // coût
  $("#cCalc", v).onclick = () => {
    let W = lireNombre($("#cW", v).value); const A = lireNombre($("#cA", v).value);
    if (isNaN(W) && !isNaN(A)) W = A * 230;
    const H = lireNombre($("#cH", v).value), J = lireNombre($("#cJ", v).value), K = lireNombre($("#cK", v).value);
    if ([W, H, J, K].some(isNaN)) return toast("Remplis la puissance (ou le courant), les heures, les jours et le prix");
    store.set("kwh", K);
    const e = W / 1000 * H * J;
    $("#cRes", v).innerHTML = `${nf(W, 0)} W → ${nf(e)} kWh sur ${nf(J, 0)} jour${J > 1 ? "s" : ""}<br>Coût : ${nf(e * K, 2)} € (soit ${nf(e * K / J * 365, 0)} € par an au même rythme)`;
  };
  // R attendue
  const majR = () => { const P = lireNombre($("#rP", v).value), U = lireNombre($("#rU", v).value); $("#rRes", v).textContent = P > 0 && U > 0 ? `Résistance normale : environ ${fmtU(U * U / P, "Ω")} (courant ${fmtU(P / U, "A")})` : ""; };
  $("#rP", v).oninput = majR; $("#rU", v).oninput = majR;
  $("#rMes", v).onclick = () => { S.retourDep = null; aller("mesurer", { type: "mesure", id: "ohm", ctx: "chauffe", nominal: $("#rP", v).value }); };
  // couleurs
  let valeurRes = 0;
  const majS = () => {
    const a = +$("#s1", v).value, b = +$("#s2", v).value, m = MULT[+$("#s3", v).value], t = TOL[+$("#s4", v).value];
    valeurRes = (a * 10 + b) * m[1];
    $("#a1", v).style.background = COULEURS[a][1]; $("#a2", v).style.background = COULEURS[b][1]; $("#a3", v).style.background = m[2]; $("#a4", v).style.background = t[2];
    $("#sRes", v).textContent = `${fmtU(valeurRes, "Ω")} ±${t[1]} % (de ${fmtU(valeurRes * (1 - t[1] / 100), "Ω")} à ${fmtU(valeurRes * (1 + t[1] / 100), "Ω")})`;
  };
  ["s1", "s2", "s3", "s4"].forEach(id => $("#" + id, v).onchange = majS); majS();
  $("#sMes", v).onclick = () => { S.retourDep = null; aller("mesurer", { type: "mesure", id: "ohm", ctx: "resistance", nominal: String(valeurRes).replace(".", ",") }); };
}

// ================================================================ ASTUCES
function vueAstuces(v) {
  v.innerHTML = `<h1>💡 Astuces</h1>
    <input class="recherche" id="rech" placeholder="🔎 Chercher une astuce" value="${esc(S.recherche.astuces)}"><div id="res"></div>`;
  const r = $("#res", v);
  const tout = D.astuces.concat(D.mesures.flatMap(m => (m.astuces || []).map(t => ({ cat: m.icone + " " + m.titre, texte: t }))));
  const remplir = () => {
    const q = norm(S.recherche.astuces.trim());
    const f = tout.filter(a => !q || norm(a.cat + " " + a.texte).includes(q));
    const cats = [...new Set(f.map(a => a.cat))];
    r.innerHTML = `<p class="doux">${f.length} astuce${f.length > 1 ? "s" : ""}</p>` + cats.map(c => `<div class="cat-titre">${esc(c)}</div>` + f.filter(a => a.cat === c).map(a => `<div class="info astuce">${esc(a.texte)}</div>`).join("")).join("");
  };
  $("#rech", v).oninput = e => { S.recherche.astuces = e.target.value; remplir(); };
  remplir();
}

// ================================================================ RÉGLAGES, VERSION, THÈME, ACCUEIL
function afficherReglages() {
  modale(`<h2 style="margin-top:0">⚙️ Réglages</h2>
    <label class="lab">Ton prénom</label><input class="champ" id="regPrenom" value="${esc(store.get("prenom", ""))}">
    <button class="bouton large" id="regOk">Enregistrer</button>
    <h3>📄 Notice</h3>
    <p>La notice complète (PDF imprimable) est intégrée à l'appli.</p>
    <a class="bouton second large" style="display:block;text-align:center;text-decoration:none" href="notice-multimetre-pro.pdf" target="_blank">Ouvrir la notice PDF</a>
    <button class="bouton second large" id="regSecu">⚠️ Revoir les règles de sécurité</button>
    <button class="bouton second large" id="regMaj">🔄 Chercher une mise à jour</button>
    <p class="doux" style="font-size:13px">Multimètre Pro by C. Guilhem · version ${D.version} du ${D.date}<br>Tes données restent dans ce téléphone. Pense à sauvegarder ton carnet (onglet Carnet).</p>`);
  $("#regOk").onclick = () => { store.set("prenom", $("#regPrenom").value.trim()); fermerModale(); toast("C'est noté, " + prenom() + " !"); rendre(); };
  $("#regSecu").onclick = afficherSecurite;
  $("#regMaj").onclick = async () => {
    toast("Recherche de mise à jour…");
    try { const reg = await navigator.serviceWorker.getRegistration(); if (reg) await reg.update(); } catch (e) {}
    setTimeout(() => location.reload(), 900);
  };
}
function afficherVersions() {
  modale(`<h2 style="margin-top:0">📜 Historique des versions</h2>` + D.changelog.slice().reverse().map(c => `<div class="carte"><b>v${esc(c.version)} — ${esc(c.date)}</b><p style="margin-bottom:0">${esc(c.texte)}</p></div>`).join(""));
}
function appliquerTheme() {
  const nuit = store.get("nuit", window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
  document.body.classList.toggle("nuit", nuit); $("#btnTheme").textContent = nuit ? "☀️" : "🌙";
}
function premierLancement() {
  $("#vue").innerHTML = `<div class="carte" style="margin-top:10px">
    <div style="font-size:44px;text-align:center">🔴📏</div>
    <h1 style="text-align:center">Bienvenue dans Multimètre Pro</h1>
    <p>Je vais t'apprendre à te servir de ta pince multimètre de A à Z : chaque réglage, chaque mesure pas à pas, et comment dépanner tout ce qui tombe en panne à la maison.</p>
    <label class="lab">Pour commencer, comment tu t'appelles ?</label>
    <input class="champ" id="pr" placeholder="Ton prénom" autocomplete="given-name">
    <h3>⚠️ Avant tout, 3 règles d'or</h3>
    <div class="info secu">1. Jamais de mesure en Ω, bip, diode ou condensateur sous tension.</div>
    <div class="info secu">2. Sur le 230 V : vérifie ta pince sur une prise bonne, mesure, puis revérifie (tester – mesurer – tester).</div>
    <div class="info secu">3. Le détecteur NCV ne prouve jamais qu'un fil est coupé : confirme toujours en V.</div>
    <button class="bouton large" id="go">C'est parti !</button></div>`;
  $("#go").onclick = () => {
    const p = $("#pr").value.trim();
    if (!p) return toast("Dis-moi ton prénom 🙂");
    store.set("prenom", p); store.set("bienvenue", true);
    document.getElementById("onglets").classList.remove("cache"); aller("mesurer");
  };
}

// ---------------------------------------------------------------- démarrage
async function demarrer() {
  appliquerTheme();
  $("#btnTheme").onclick = () => { store.set("nuit", !document.body.classList.contains("nuit")); appliquerTheme(); };
  $("#btnReglages").onclick = () => D && afficherReglages();
  $("#btnVersion").onclick = () => D && afficherVersions();
  $("#modaleFermer").onclick = fermerModale;
  $("#modale").onclick = e => { if (e.target.id === "modale") fermerModale(); };
  document.querySelectorAll("#onglets button").forEach(b => b.onclick = () => { S.retourDep = null; aller(b.dataset.onglet); });
  try {
    const r = await fetch("data.json", { cache: "no-cache" });
    D = await r.json();
  } catch (e) {
    $("#vue").innerHTML = `<p class="chargement">Impossible de charger le contenu. Ouvre l'appli une première fois avec internet.</p>`; return;
  }
  $("#numVersion").textContent = D.version;
  if (!store.get("bienvenue", false)) { document.getElementById("onglets").classList.add("cache"); premierLancement(); }
  else rendre();
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
}
demarrer();
