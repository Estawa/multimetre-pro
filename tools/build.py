# -*- coding: utf-8 -*-
"""Génère data.json (lu par l'appli) et la notice PDF (noir et blanc, blocs jamais coupés).
Usage : python3 tools/build.py
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import contenu as C

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data = {
    "version": C.VERSION, "date": C.DATE, "appareil": C.APPAREIL, "securite": C.SECURITE,
    "mesures": C.MESURES, "depannages": C.DEPANNAGES,
    "astuces": [{"cat": c, "texte": t} for c, t in C.ASTUCES],
    "outils": C.OUTILS_INFO, "changelog": C.CHANGELOG,
}
# contrôle des liens dépannage -> mesure
ids = {m["id"]: {c["id"] for c in m["contextes"]} for m in C.MESURES}
for d in C.DEPANNAGES:
    for e in d["etapes"]:
        if "mesure" in e:
            assert e["mesure"] in ids, (d["id"], e["mesure"])
            if "ctx" in e:
                assert e["ctx"] in ids[e["mesure"]], (d["id"], e["mesure"], e["ctx"])

with open(os.path.join(RACINE, "data.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

# ------------------------------------------------------------------ PDF
for nom, chemin in (("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
                    ("DejaVu-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")):
    pdfmetrics.registerFont(TTFont(nom, chemin))

ss = getSampleStyleSheet()
corps = ParagraphStyle("c", parent=ss["Normal"], fontName="DejaVu", fontSize=10, leading=13.5, textColor="black", spaceAfter=3)
puce = ParagraphStyle("p", parent=corps, leftIndent=12, bulletIndent=2)
h1 = ParagraphStyle("h1", parent=corps, fontName="DejaVu-B", fontSize=16, leading=20, spaceBefore=4, spaceAfter=8)
h2 = ParagraphStyle("h2", parent=corps, fontName="DejaVu-B", fontSize=12.5, leading=16, spaceBefore=10, spaceAfter=4)
h3 = ParagraphStyle("h3", parent=corps, fontName="DejaVu-B", fontSize=10.5, leading=14, spaceBefore=6, spaceAfter=2)
titre = ParagraphStyle("t", parent=h1, fontSize=22, leading=26, alignment=1)

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def para(t, st=corps): return Paragraph(esc(t), st)
def bullet(t): return Paragraph(esc(t), puce, bulletText="•")
NIV = {"ok": "BON", "attention": "À SURVEILLER", "ko": "PROBLÈME"}

def fmt(v):
    if v <= -98 or v >= 9e5: return None
    return ("%g" % v).replace(".", ",")

def plage_txt(p, unite, nominal):
    a, b = fmt(p["min"]), fmt(p["max"])
    u = "% de la valeur attendue" if nominal else (" " + unite if unite else "")
    if a is None and b is None: r = "toute valeur"
    elif a is None: r = "moins de " + b + u
    elif b is None: r = a + u + " et plus"
    else: r = "de " + a + " à " + b + u
    return r + " → " + NIV[p["niveau"]] + " : " + p["texte"]

story = [Spacer(1, 120), para("Multimètre Pro", titre), para("by C. Guilhem", ParagraphStyle("s", parent=corps, alignment=1, fontSize=12)),
         Spacer(1, 10), para("Notice d'utilisation — version " + C.VERSION + " du " + C.DATE, ParagraphStyle("s2", parent=corps, alignment=1)),
         Spacer(1, 30), para("Le guide complet de ta pince multimètre HUAJIAYI FS9030B : chaque réglage, chaque mesure guidée pas à pas avec le résultat interprété, et les procédures de dépannage de la maison, de la voiture et de l'électronique.", ParagraphStyle("s3", parent=corps, alignment=1)),
         PageBreak()]

story.append(para("1. Prise en main de l'appli", h1))
for t in [
    "Au premier lancement, l'appli te demande ton prénom (pour s'adresser à toi) et te présente les règles de sécurité. Tu peux changer ton prénom dans Réglages (roue dentée en haut).",
    "Onglet Mesurer : choisis une mesure, puis la situation (pile, prise, fusible…). Coche les étapes au fur et à mesure (l'avancement « étape N sur M » s'affiche), saisis la valeur lue sur la pince et appuie sur Interpréter : l'appli dit si c'est BON, À SURVEILLER ou un PROBLÈME, et pourquoi. Le bouton Enregistrer range la mesure dans le carnet.",
    "Onglet Dépanner : choisis une panne. Chaque étape t'explique quoi faire ; le bouton « Mesurer » ouvre directement la bonne mesure avec la bonne situation, puis « Retour au dépannage » te ramène à l'étape suivante.",
    "Onglet Ma pince : la molette position par position, les boutons, les bornes, ce qu'affiche l'écran, et les règles de sécurité.",
    "Onglet Carnet : toutes tes mesures enregistrées (date, objet, valeur, verdict, note). Recherche, suppression, export en tableur (CSV), sauvegarde et restauration complète (JSON).",
    "Onglet Outils : loi d'Ohm, coût de consommation, résistance attendue d'un appareil chauffant, code couleurs des résistances.",
    "Onglet Astuces : toutes les astuces classées par thème, avec recherche.",
    "Le champ de recherche en haut des onglets Mesurer, Dépanner et Astuces filtre instantanément la liste.",
    "Le bouton lune/soleil bascule le mode nuit. Le numéro de version en haut ouvre l'historique des versions.",
    "L'appli fonctionne hors ligne une fois ouverte une première fois. Installe-la sur l'écran d'accueil : menu du navigateur → « Ajouter à l'écran d'accueil » / « Installer l'application ».",
    "Les mesures et réglages sont stockés dans ton téléphone. Pense à faire une sauvegarde JSON de temps en temps (Carnet → Sauvegarder)."]:
    story.append(bullet(t))

story.append(para("2. Sécurité", h1))
for t in C.SECURITE: story.append(bullet(t))

A = C.APPAREIL
story.append(para("3. Ta pince : " + A["nom"], h1))
story.append(para(A["resume"]))
for titre_s, cle, k in (("La molette", "molette", "pos"), ("Les boutons", "boutons", "nom"), ("Les bornes", "bornes", "nom"), ("L'écran", "ecran", "nom"), ("Ce que ta pince ne sait pas faire", "limites", "nom")):
    story.append(para(titre_s, h2))
    for x in A[cle]:
        story.append(KeepTogether([para(x[k], h3), para(x["texte"])]))

story.append(PageBreak())
story.append(para("4. Les mesures guidées", h1))
for m in C.MESURES:
    bloc = [para(m["icone"] + " " + m["titre"] if False else m["titre"], h2),
            para("Molette : " + m["molette"]), para("Cordons : " + m["cordons"]), para("Procédure :", h3)]
    for i, e in enumerate(m["etapes"], 1):
        bloc.append(para("%d. %s" % (i, e), puce))
    story.append(KeepTogether(bloc))
    if m.get("astuces"):
        story.append(KeepTogether([para("Astuces :", h3)] + [bullet(a) for a in m["astuces"]]))
    for c in m["contextes"]:
        b = [para("Situation : " + c["nom"], h3)]
        if c["interp"] == "nominal":
            calc = {"identite": "valeur attendue = la valeur saisie",
                    "r_depuis_p": "résistance attendue = 230 × 230 ÷ puissance saisie",
                    "i_depuis_p": "courant attendu = puissance saisie ÷ 230"}[c["calcul"]]
            b.append(para("À saisir : " + c["nominal_label"] + " (" + calc + ")."))
        if c["interp"] == "choix":
            for ch in c["choix"]:
                b.append(bullet(ch["label"] + " → " + NIV[ch["niveau"]] + " : " + ch["texte"]))
        else:
            for p in c["plages"]:
                b.append(bullet(plage_txt(p, m["unite"], c["interp"] == "nominal")))
            if c.get("ol"):
                b.append(bullet("OL → " + NIV[c["ol"]["niveau"]] + " : " + c["ol"]["texte"]))
        if c.get("astuce"):
            b.append(para("Astuce : " + c["astuce"]))
        story.append(KeepTogether(b))

story.append(PageBreak())
story.append(para("5. Les dépannages", h1))
cats = []
for d in C.DEPANNAGES:
    if d["cat"] not in cats: cats.append(d["cat"])
NOMS_M = {m["id"]: m["titre"] for m in C.MESURES}
NOMS_C = {(m["id"], c["id"]): c["nom"] for m in C.MESURES for c in m["contextes"]}
for cat in cats:
    story.append(para(cat, h2))
    for d in [x for x in C.DEPANNAGES if x["cat"] == cat]:
        b = [para(d["titre"], h3)]
        for i, e in enumerate(d["etapes"], 1):
            t = "%d. %s" % (i, e["texte"])
            if "mesure" in e:
                t += "  [Mesure : " + NOMS_M[e["mesure"]] + ((" – " + NOMS_C[(e["mesure"], e["ctx"])]) if "ctx" in e else "") + "]"
            b.append(para(t, puce))
        story.append(KeepTogether(b))

story.append(PageBreak())
story.append(para("6. Astuces", h1))
cats = []
for c, t in C.ASTUCES:
    if c not in cats: cats.append(c)
for cat in cats:
    story.append(KeepTogether([para(cat, h2)] + [bullet(t) for c, t in C.ASTUCES if c == cat]))

story.append(para("7. Outils de calcul", h1))
for t in ["Loi d'Ohm : remplis deux valeurs parmi tension (V), courant (A), résistance (Ω) et puissance (W) ; l'appli calcule les deux autres.",
          "Coût de consommation : puissance en W (ou courant mesuré à la pince en A, converti avec 230 V), heures par jour, nombre de jours et prix du kWh (modifiable, mémorisé). Résultat en kWh et en euros.",
          "Résistance attendue : puissance et tension d'un appareil chauffant → résistance normale de son élément, avec un bouton pour lancer la mesure correspondante.",
          "Code couleurs des résistances : choisis les 4 anneaux (2 chiffres, multiplicateur, tolérance) ; l'appli affiche la valeur, la plage de tolérance, et peut lancer la mesure."]:
    story.append(bullet(t))

story.append(para("8. Historique des versions", h1))
for v in reversed(C.CHANGELOG):
    story.append(KeepTogether([para("Version " + v["version"] + " — " + v["date"], h3), para(v["texte"])]))

def pied(canvas, doc):
    canvas.saveState(); canvas.setFont("DejaVu", 8); canvas.setFillColorRGB(0, 0, 0)
    canvas.drawString(50, 28, "Multimètre Pro by C. Guilhem — notice v" + C.VERSION)
    canvas.drawRightString(A4[0] - 50, 28, "page %d" % doc.page); canvas.restoreState()

sortie = os.path.join(RACINE, "notice-multimetre-pro.pdf")
SimpleDocTemplate(sortie, pagesize=A4, title="Notice Multimètre Pro", author="C. Guilhem",
                  leftMargin=50, rightMargin=50, topMargin=50, bottomMargin=50).build(story, onFirstPage=pied, onLaterPages=pied)
print("OK data.json + notice PDF")
