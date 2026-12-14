# Multimètre Pro — by C. Guilhem

Le guide complet de la pince multimètre **HUAJIAYI FS9030B**, dans une appli autonome (PWA, hors ligne) :

- **Mesurer** : 12 mesures guidées pas à pas (81 situations), avec interprétation automatique du résultat (Bon / À surveiller / Problème).
- **Dépanner** : 43 procédures de dépannage reliées aux mesures (maison, chauffage, électroménager, éclairage, voiture, batteries, solaire, arrosage, électronique…).
- **Ma pince** : molette, boutons, bornes, écran, limites de la pince, règles de sécurité.
- **Carnet** : historique des mesures, export CSV, sauvegarde/restauration JSON.
- **Outils** : loi d'Ohm, coût de consommation, résistance attendue, code couleurs.
- **Astuces** : plus de 85 astuces avec recherche.

## Structure
- `index.html`, `style.css`, `app.js` : l'appli (aucune dépendance, aucun build).
- `data.json` : tout le contenu, généré par `tools/build.py` depuis `tools/contenu.py`.
- `notice-multimetre-pro.pdf` : notice imprimable (noir et blanc), générée en même temps.
- `sw.js`, `manifest.json`, icônes : installation et hors ligne.

## Modifier le contenu
Éditer `tools/contenu.py`, puis `python3 tools/build.py` (régénère `data.json` et la notice).

## Déploiement
Site statique : Vercel (importer le dépôt, aucun réglage) ou GitHub Pages (branche `main`, dossier racine).
