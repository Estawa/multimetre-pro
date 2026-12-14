# -*- coding: utf-8 -*-
"""Contenu de Multimètre Pro (source unique pour l'appli ET la notice PDF).
Lancer : python3 tools/build.py  ->  public/data.json + notices PDF
"""

VERSION = "1.0"
DATE = "14/12/2026"

APPAREIL = {
    "nom": "Pince multimètre HUAJIAYI FS9030B",
    "resume": "Pince ampèremétrique TRMS (valeur efficace vraie), catégorie CAT III 600 V. "
              "Elle mesure la tension alternative et continue, le courant alternatif à la pince, "
              "la résistance, la continuité, les diodes, les condensateurs, la fréquence, le "
              "rapport cyclique et la température, et elle détecte la tension sans contact (NCV).",
    "molette": [
        {"pos": "OFF", "texte": "Arrêt. Remets toujours la molette sur OFF après usage : la pince s'éteint aussi seule au bout d'environ 15 minutes, mais OFF économise la pile."},
        {"pos": "LoZ", "texte": "Tension alternative à basse impédance. Sert à démasquer les « tensions fantômes » : un fil débranché ou voisin d'un fil sous tension peut afficher 50 à 150 V en mode V normal sans être réellement alimenté. En LoZ, une tension fantôme tombe presque à 0, une vraie tension reste."},
        {"pos": "TEMP", "texte": "Température avec la sonde thermocouple de type K (petit fil à boule). Fiche noire (−) dans COM, fiche rouge (+) dans la borne rouge. SEL bascule entre °C et °F."},
        {"pos": "Hz %", "texte": "Fréquence (Hz) d'une tension alternative, ou rapport cyclique (%) d'un signal haché. Le bouton SEL|Hz% passe de l'un à l'autre."},
        {"pos": "V≂", "texte": "Tension. Appuie sur SEL pour choisir AC (alternatif ~, le secteur 230 V, les transformateurs) ou DC (continu, avec le symbole ⎓ : piles, batteries, adaptateurs, USB). Si tu lis environ 0 alors qu'il devrait y avoir du courant, vérifie d'abord que tu es sur le bon mode AC/DC."},
        {"pos": "Ω / diode / bip / condensateur", "texte": "Une seule position pour 4 mesures, toujours HORS TENSION. Appuie sur SEL pour faire défiler : Ω (résistance), le symbole de bip (continuité), le symbole de diode (▸|), et le symbole de condensateur (-||-, mesure en µF/nF)."},
        {"pos": "6A / 60A ~", "texte": "Courant alternatif à la pince, petits calibres (de quelques milliampères à 60 A). Le calibre se règle seul ou avec RAN. Idéal pour un appareil domestique ou un circuit de prises."},
        {"pos": "600A ~", "texte": "Courant alternatif à la pince, gros calibre (jusqu'à 600 A). Pour l'arrivée générale d'une maison ou de gros moteurs. À la maison, le calibre 60 A suffit presque toujours et il est plus précis."},
    ],
    "boutons": [
        {"nom": "NCV", "texte": "Détection de tension sans contact. Approche le bout de la pince (repère en haut de la mâchoire) d'un fil ou d'une prise : la pince bipe et clignote plus fort près d'un conducteur de phase sous tension. Pratique pour trouver la phase ou une coupure dans un câble, mais ce n'est JAMAIS une preuve d'absence de tension."},
        {"nom": "H / ☀", "texte": "Appui court : HOLD fige la valeur à l'écran (pratique quand tu ne peux pas regarder l'écran en mesurant). Réappuie pour libérer. Appui long : allume ou éteint le rétroéclairage."},
        {"nom": "SEL | Hz%", "texte": "Change de fonction dans une même position de molette : AC/DC en V, Ω/bip/diode/condensateur, °C/°F en TEMP, et Hz/% sur les mesures alternatives."},
        {"nom": "RAN", "texte": "Gamme manuelle. Par défaut la pince est en gamme automatique (AUTO à l'écran). Chaque appui fixe une gamme plus précise. Appui long : retour en automatique. Utile quand la valeur saute d'une gamme à l'autre."},
        {"nom": "MAX / MIN", "texte": "Enregistre la valeur la plus haute ou la plus basse pendant la mesure. Indispensable pour attraper une chute de tension brève (démarrage de voiture, adaptateur qui s'écroule) ou un pic de courant au démarrage d'un moteur. Appui long pour sortir."},
    ],
    "bornes": [
        {"nom": "COM", "texte": "Borne commune : toujours le cordon NOIR."},
        {"nom": "VΩHz ▸| °C/°F", "texte": "Borne rouge : cordon ROUGE pour toutes les mesures aux pointes (tension, résistance, continuité, diode, condensateur, fréquence, température)."},
        {"nom": "Mâchoire", "texte": "Pour le courant : aucun cordon n'est nécessaire, on enserre UN SEUL fil dans la mâchoire, bien centré, mâchoire fermée."},
    ],
    "ecran": [
        {"nom": "OL", "texte": "« Over Load » : valeur trop grande pour la gamme. En résistance ou en continuité, OL veut dire circuit OUVERT (coupé, ou infini). En tension ou en courant, la valeur dépasse le calibre."},
        {"nom": "DC / AC", "texte": "Indique le mode de tension choisi : continu (⎓) ou alternatif (~)."},
        {"nom": "AUTO", "texte": "Gamme automatique active."},
        {"nom": "H", "texte": "HOLD actif : la valeur est figée."},
        {"nom": "Signe −", "texte": "En tension continue, un signe moins veut juste dire que les cordons sont inversés (rouge sur le −). La valeur reste juste."},
        {"nom": "Pile", "texte": "Symbole de pile : la pile de la pince est faible, et les mesures deviennent fausses. Change-la tout de suite."},
        {"nom": "k, M, m, µ, n", "texte": "k = kilo (×1 000), M = méga (×1 000 000), m = milli (÷1 000), µ = micro (÷1 000 000), n = nano (÷1 000 000 000). Exemple : 10.0 kΩ = 10 000 Ω ; 0.250 A = 250 mA."},
    ],
}

SECURITE = [
    "Avant chaque mesure sur le 230 V, vérifie ta pince sur une prise que tu sais bonne : si elle lit bien ~230 V, elle marche. Après, mesure ce que tu veux contrôler, puis revérifie sur la prise bonne. C'est la règle « tester – mesurer – tester ».",
    "Ne mesure JAMAIS une résistance, une continuité, une diode ou un condensateur sur un circuit sous tension : débranche la prise ou coupe le disjoncteur, puis vérifie l'absence de tension en mode V.",
    "Le détecteur NCV ne prouve jamais l'absence de tension : confirme toujours en mesurant en V aux pointes.",
    "Tiens les pointes derrière la garde (le petit rebord des cordons). Une main dans la poche quand c'est possible sur du 230 V.",
    "Vérifie tes cordons avant usage : isolant fendu ou fil apparent = cordons à changer.",
    "Ne branche jamais les cordons en mesurant un courant : le courant se mesure UNIQUEMENT avec la mâchoire.",
    "Ta pince est CAT III 600 V : parfaite pour la maison (prises, tableau, appareils). Ne l'utilise pas sur une ligne extérieure ou le compteur EDF.",
    "Une bonne mesure se fait au sec : pas de mains mouillées, pas d'appareil humide branché.",
    "Un condensateur de moteur ou de micro-ondes peut rester chargé après débranchement : décharge-le avant de le toucher (voir la procédure condensateur). Ne démonte jamais un four à micro-ondes : le condensateur haute tension est mortel.",
    "Dans le doute sur un circuit 230 V : coupe le disjoncteur général, ou fais appel à un électricien.",
]

# ---------------------------------------------------------------------------
# MESURES GUIDÉES
# type de saisie : "nombre" (avec unité, OL possible) ou "choix"
# interprétation : "plages" (valeurs absolues) ou "nominal" (en % d'une valeur
# attendue calculée à partir d'une valeur saisie : calcul "identite", "r_depuis_p", "i_depuis_p")
# niveaux : ok / attention / ko
# ---------------------------------------------------------------------------

def P(mini, maxi, niveau, texte):
    return {"min": mini, "max": maxi, "niveau": niveau, "texte": texte}

OL_COUPE = {"niveau": "ko", "texte": "OL : le circuit est ouvert, donc coupé (fil cassé, élément grillé, contact rompu)."}

MESURES = [
 {
  "id": "vdc", "titre": "Tension continue (piles, batteries, adaptateurs)", "icone": "🔋",
  "molette": "V≂ puis SEL jusqu'à voir DC (⎓)", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "V", "saisie": "nombre",
  "etapes": [
    "Tourne la molette sur V≂.",
    "Appuie sur SEL jusqu'à voir « DC » (ou le symbole ⎓) à l'écran.",
    "Pointe rouge sur le + (le téton d'une pile, la borne rouge d'une batterie, le centre d'une fiche d'adaptateur en général).",
    "Pointe noire sur le − (le côté plat d'une pile, la borne noire, l'extérieur d'une fiche).",
    "Lis la valeur. Un signe − devant veut juste dire que tu as inversé les pointes.",
    "Pour attraper une chute brève (démarrage, appareil qui se met en route), appuie sur MAX/MIN avant la mesure."],
  "astuces": [
    "Une pile mesurée à vide paraît souvent bonne. Pour un vrai verdict, mesure-la DANS l'appareil allumé (pointes sur les lamelles du boîtier) : une pile usée s'écroule dès qu'elle débite.",
    "Plusieurs piles en série s'additionnent : 3 piles AA = environ 4,5 V, 4 piles = 6 V.",
    "Pour une fiche d'adaptateur ronde, glisse la pointe rouge dans le trou du centre et pose la noire sur la bague extérieure, sans les faire se toucher."],
  "contextes": [
   {"id": "aa", "nom": "Pile alcaline 1,5 V (AA, AAA, C, D)", "interp": "plages", "plages": [
     P(1.5, 99, "ok", "Pile neuve ou presque pleine."),
     P(1.3, 1.5, "ok", "Pile encore bonne, déjà entamée."),
     P(1.2, 1.3, "attention", "Pile faible : elle suffit pour une télécommande ou une horloge, plus pour une guirlande ou un jouet."),
     P(-99, 1.2, "ko", "Pile usée : à jeter dans un bac de collecte.")]},
   {"id": "nimh", "nom": "Pile rechargeable 1,2 V (NiMH)", "interp": "plages", "plages": [
     P(1.3, 1.5, "ok", "Rechargeable pleine (juste sortie du chargeur)."),
     P(1.2, 1.3, "ok", "Rechargeable chargée : c'est sa tension normale."),
     P(1.1, 1.2, "attention", "Rechargeable presque vide : recharge-la."),
     P(-99, 1.1, "ko", "Rechargeable vide. Si elle retombe aussi bas juste après une charge complète, elle est en fin de vie."),
     P(1.5, 99, "attention", "Tension trop haute pour une NiMH : vérifie qu'il ne s'agit pas d'une pile alcaline ou lithium.")],
    "astuce": "Une rechargeable ne donne que 1,2 V au lieu de 1,5 V : certaines guirlandes ou jouets prévus pour 3 piles alcalines (4,5 V) ne démarrent pas avec 3 rechargeables (3,6 V)."},
   {"id": "p9v", "nom": "Pile 9 V (rectangulaire)", "interp": "plages", "plages": [
     P(9, 99, "ok", "Pile 9 V neuve."), P(8, 9, "ok", "Pile 9 V encore bonne."),
     P(7, 8, "attention", "Pile 9 V faible : un détecteur de fumée va bientôt biper."),
     P(-99, 7, "ko", "Pile 9 V usée.")]},
   {"id": "cr2032", "nom": "Pile bouton lithium 3 V (CR2032, CR2025…)", "interp": "plages", "plages": [
     P(3.0, 99, "ok", "Pile bouton bonne."), P(2.7, 3.0, "attention", "Pile bouton faible : la portée d'une télécommande ou d'une clé de voiture diminue."),
     P(-99, 2.7, "ko", "Pile bouton usée.")]},
   {"id": "li", "nom": "Accu lithium 3,7 V (18650, batterie de lampe)", "interp": "plages", "plages": [
     P(4.25, 99, "ko", "Surchargé : danger, ne le laisse pas en charge et surveille qu'il ne chauffe pas."),
     P(4.1, 4.25, "ok", "Accu plein."), P(3.7, 4.1, "ok", "Accu à moitié ou plus."),
     P(3.3, 3.7, "attention", "Accu presque vide : recharge-le."),
     P(3.0, 3.3, "attention", "Accu vide : recharge-le tout de suite pour ne pas l'abîmer."),
     P(-99, 3.0, "ko", "Accu en décharge profonde : il est peut-être fichu. Ne force pas la charge s'il chauffe ou gonfle.")]},
   {"id": "outil18", "nom": "Batterie d'outil 18 V", "interp": "plages", "plages": [
     P(19.5, 99, "ok", "Batterie pleine (une 18 V pleine affiche environ 20 V)."), P(18, 19.5, "ok", "Batterie chargée."),
     P(16, 18, "attention", "Batterie presque vide."), P(-99, 16, "ko", "Batterie vide ou un élément est mort : si elle reste basse après charge, elle est à remplacer.")]},
   {"id": "auto_repos", "nom": "Batterie de voiture, moteur arrêté (depuis 2 h)", "interp": "plages", "plages": [
     P(12.6, 13.2, "ok", "Batterie pleine (100 %)."), P(12.4, 12.6, "ok", "Batterie à environ 75 %."),
     P(12.2, 12.4, "attention", "Batterie à 50 % : roule ou recharge-la."),
     P(12.0, 12.2, "attention", "Batterie faible (25 %) : le démarrage risque d'être difficile par temps froid."),
     P(-99, 12.0, "ko", "Batterie déchargée. Si elle retombe là après une recharge complète, elle est à changer."),
     P(13.2, 99, "attention", "Tension trop haute moteur arrêté : la voiture vient sans doute de rouler (charge de surface). Attends 2 h et remesure.")],
    "astuce": "Laisse la voiture au repos 2 h avant de mesurer, sinon la tension est faussement haute."},
   {"id": "auto_marche", "nom": "Batterie de voiture, moteur tournant (alternateur)", "interp": "plages", "plages": [
     P(13.8, 14.8, "ok", "L'alternateur charge correctement."),
     P(13.2, 13.8, "attention", "Charge faible : refais la mesure à 2 000 tr/min, phares et chauffage allumés. Si ça baisse encore, l'alternateur ou sa courroie fatigue."),
     P(-99, 13.2, "ko", "L'alternateur ne charge pas (courroie, alternateur ou régulateur)."),
     P(14.8, 99, "ko", "Surcharge : régulateur défaillant, la batterie va s'abîmer.")]},
   {"id": "auto_demarrage", "nom": "Batterie de voiture, PENDANT le démarrage (MAX/MIN)", "interp": "plages", "plages": [
     P(10, 99, "ok", "La batterie tient bien le démarrage."),
     P(9.6, 10, "attention", "Limite : la batterie fatigue, surtout en hiver."),
     P(-99, 9.6, "ko", "La batterie s'effondre au démarrage : elle est à remplacer (ou très déchargée).")],
    "astuce": "Branche la pince sur la batterie, appuie sur MAX/MIN jusqu'à afficher MIN, puis fais démarrer la voiture par quelqu'un : la pince garde la tension la plus basse atteinte."},
   {"id": "usb", "nom": "Prise ou chargeur USB (5 V)", "interp": "plages", "plages": [
     P(4.75, 5.25, "ok", "Tension USB correcte."), P(4.5, 4.75, "attention", "Tension un peu basse : charge lente possible, câble trop long ou chargeur fatigué."),
     P(-99, 4.5, "ko", "Tension trop basse : chargeur défaillant."), P(5.25, 5.6, "attention", "Un peu haut, toléré par la plupart des appareils."),
     P(5.6, 99, "attention", "Plus de 5,5 V : c'est un chargeur rapide qui a négocié une tension plus haute (9 V, 12 V) ou un chargeur défaillant.")],
    "astuce": "Sur une prise USB-A, les deux broches des bords sont l'alimentation (+5 V et masse), les deux du milieu sont les données. Utilise des pointes fines et ne fais surtout pas toucher deux broches."},
   {"id": "adapt", "nom": "Adaptateur secteur (tension écrite dessus)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Tension de sortie écrite sur l'adaptateur (V)",
    "plages": [
     P(-999, 90, "ko", "Trop bas : l'adaptateur est défaillant (ou c'est un adaptateur AC : vérifie le mode AC/DC et le symbole sur l'étiquette)."),
     P(90, 95, "attention", "Un peu bas à vide : l'adaptateur fatigue. Fais aussi la mesure en charge (appareil branché)."),
     P(95, 115, "ok", "Tension correcte à vide. Si l'appareil ne marche quand même pas, refais la mesure appareil branché et en marche (MAX/MIN) : un vieil adaptateur peut s'écrouler en charge."),
     P(115, 150, "attention", "Plus haut que prévu : c'est normal pour un adaptateur non régulé (lourd, à transformateur), qui monte à vide et redescend en charge. Pour un petit adaptateur léger, c'est anormal."),
     P(150, 9999, "ko", "Beaucoup trop haut : n'y branche pas ton appareil.")]},
   {"id": "pile_charge", "nom": "Boîtier à piles, appareil en marche", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Tension normale du boîtier (ex. 4,5 pour 3 piles AA)",
    "plages": [P(85, 120, "ok", "Les piles tiennent la charge."), P(70, 85, "attention", "Les piles faiblissent en charge : change-les bientôt."),
               P(-999, 70, "ko", "Les piles s'écroulent dès que l'appareil consomme : change-les, ou vérifie un court-circuit si le boîtier chauffe.")]},
  ]},
 {
  "id": "vac", "titre": "Tension alternative (prises 230 V, transformateurs)", "icone": "⚡",
  "molette": "V≂ puis SEL jusqu'à voir AC (~)", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "V", "saisie": "nombre",
  "etapes": [
    "Vérifie d'abord ta pince sur une prise connue bonne (règle tester – mesurer – tester).",
    "Molette sur V≂, puis SEL jusqu'à voir « AC » (~).",
    "Tiens les pointes derrière la garde, une main loin de tout objet métallique.",
    "Enfonce les deux pointes dans les deux trous de la prise (l'ordre n'a pas d'importance en alternatif).",
    "Pour la terre : une pointe dans un trou, l'autre sur la broche de terre (la tige ronde qui dépasse).",
    "Revérifie ta pince sur la prise bonne à la fin."],
  "astuces": [
    "En France, une prise a phase, neutre et terre. Phase–neutre ≈ 230 V, phase–terre ≈ 230 V, neutre–terre ≈ 0 V. Ces trois mesures disent presque tout sur une prise.",
    "Pour savoir quel trou est la phase : mode NCV, approche la pince de chaque trou, la phase fait biper plus fort.",
    "Si tu lis une tension bizarre (30, 80, 120 V) sur un fil qui devrait être coupé, refais la mesure en position LoZ : une tension fantôme disparaît."],
  "contextes": [
   {"id": "pn", "nom": "Prise : phase – neutre", "interp": "plages", "plages": [
     P(207, 253, "ok", "Tension secteur normale (230 V ± 10 %)."),
     P(195, 207, "attention", "Tension un peu basse : réseau chargé, ou mauvais contact sur la ligne (rallonge, domino qui chauffe)."),
     P(253, 265, "attention", "Tension un peu haute (fréquent près d'un transformateur ou avec des panneaux solaires)."),
     P(10, 195, "ko", "Tension anormalement basse : mauvais contact, neutre défaillant. Ne laisse pas d'appareil branché, fais vérifier."),
     P(-99, 10, "ko", "Pas de courant : disjoncteur coupé, fil débranché ou prise commandée par un interrupteur."),
     P(265, 9999, "ko", "Surtension dangereuse : débranche tes appareils et coupe le disjoncteur général.")]},
   {"id": "pt", "nom": "Prise : phase – terre", "interp": "plages", "plages": [
     P(200, 260, "ok", "La terre est bien reliée."),
     P(50, 200, "attention", "Terre douteuse (mauvaise liaison ou tension fantôme) : refais en LoZ."),
     P(-99, 50, "ko", "Pas de tension entre phase et terre : soit tu as mesuré neutre–terre (essaie l'autre trou), soit la terre n'est pas raccordée. Une prise sans terre est dangereuse pour les appareils métalliques.")]},
   {"id": "nt", "nom": "Prise : neutre – terre", "interp": "plages", "plages": [
     P(-99, 2, "ok", "Normal : le neutre et la terre sont au même potentiel."),
     P(2, 10, "attention", "Légère tension : ligne longue ou très chargée. À surveiller si ça monte."),
     P(10, 9999, "ko", "Anormal : soit tu es en fait sur la phase (fais l'autre trou), soit le neutre est mal raccordé. Fais vérifier par un électricien.")]},
   {"id": "trafo12", "nom": "Transformateur basse tension 12 V AC (halogènes, jardin)", "interp": "plages", "plages": [
     P(11, 14.5, "ok", "Sortie 12 V correcte."), P(9, 11, "attention", "Un peu bas : trop d'ampoules branchées ou câble trop long."),
     P(-99, 9, "ko", "Le transformateur ne sort rien ou presque : il est défaillant (ou sa sécurité thermique a coupé, laisse-le refroidir)."),
     P(14.5, 99, "attention", "Haut à vide : normal pour un transformateur ferromagnétique sans charge.")]},
  ]},
 {
  "id": "loz", "titre": "Tension fantôme (mode LoZ)", "icone": "👻",
  "molette": "LoZ", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "", "saisie": "choix",
  "etapes": [
    "Tu as mesuré une tension « bizarre » en mode V≂ (souvent 20 à 150 V) sur un fil qui devrait être coupé ou neutre.",
    "Tourne la molette sur LoZ.",
    "Refais exactement la même mesure, aux mêmes points.",
    "Compare : la tension reste-t-elle, ou tombe-t-elle presque à 0 ?"],
  "astuces": [
    "Les tensions fantômes viennent de l'influence d'un fil voisin sous tension dans la même gaine. Elles sont fréquentes sur les fils de va-et-vient et les câbles débranchés.",
    "Le mode LoZ charge un peu le circuit : ne l'utilise pas sur un circuit électronique sensible, il est fait pour le câblage 230 V."],
  "contextes": [
   {"id": "fantome", "nom": "Fil ou prise suspect", "interp": "choix", "choix": [
     {"label": "La tension tombe presque à 0 en LoZ", "niveau": "ok", "texte": "C'était une tension fantôme : le fil n'est pas réellement alimenté (ce qui ne veut pas dire que tu peux le toucher sans couper le disjoncteur)."},
     {"label": "La tension reste la même en LoZ", "niveau": "ko", "texte": "C'est une vraie tension : le fil est alimenté. Coupe le disjoncteur avant toute intervention."},
     {"label": "La tension baisse mais reste élevée", "niveau": "attention", "texte": "Mauvais contact ou neutre défaillant probable : la ligne est alimentée mais faiblement. Fais contrôler."}]}]},
 {
  "id": "ohm", "titre": "Résistance (Ω)", "icone": "🧪",
  "molette": "Ω / diode / bip / condensateur, puis SEL jusqu'à Ω", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "Ω", "saisie": "nombre",
  "etapes": [
    "Débranche l'appareil (ou coupe le disjoncteur). JAMAIS de mesure en Ω sous tension.",
    "Si possible, sépare l'élément à mesurer du reste du circuit (au moins une patte ou un fil détaché), sinon tu mesures aussi tout ce qui est branché autour.",
    "Molette sur la position Ω, puis SEL jusqu'à voir « Ω ».",
    "Touche les deux pointes ensemble : tu dois lire presque 0 (souvent 0,2 à 0,5 Ω, la résistance des cordons). Retiens-la pour la soustraire des petites mesures.",
    "Pose une pointe sur chaque borne de l'élément. Le sens n'a pas d'importance.",
    "Ne touche pas les deux pointes avec les doigts : ton corps fausse les mesures au-dessus de quelques kΩ.",
    "Lis la valeur, en faisant attention à l'unité : Ω, kΩ ou MΩ."],
  "astuces": [
    "OL = résistance infinie = circuit coupé.",
    "Pour un appareil chauffant, la résistance attendue se calcule : R = 230 × 230 ÷ puissance. Exemple : bouilloire 2 000 W → 26 Ω environ.",
    "La valeur d'une sonde de température (NTC) change avec la chaleur : chauffe-la entre tes doigts, la résistance doit baisser. Si elle ne bouge pas, la sonde est morte.",
    "Une ampoule à filament a une résistance à froid environ 10 fois plus faible qu'en fonctionnement : c'est normal.",
    "Pour la précision, mesure à température ambiante, appareil refroidi."],
  "contextes": [
   {"id": "chauffe", "nom": "Élément chauffant (bouilloire, radiateur, four, chauffe-eau…)", "interp": "nominal", "calcul": "r_depuis_p",
    "nominal_label": "Puissance de l'élément ou de l'appareil (W)", "ol": OL_COUPE,
    "plages": [P(-999, 10, "ko", "Presque 0 : court-circuit, l'élément est à remplacer."),
               P(10, 80, "attention", "Résistance plus faible que prévu : vérifie la puissance saisie ou l'existence de plusieurs éléments en parallèle."),
               P(80, 120, "ok", "Valeur conforme : l'élément chauffant est bon. Si l'appareil ne chauffe pas, cherche du côté du thermostat, du fusible thermique ou du câble."),
               P(120, 200, "attention", "Résistance plus forte que prévu : élément fatigué, ou l'appareil a plusieurs éléments (tu n'en mesures qu'un)."),
               P(200, 99999, "ko", "Résistance beaucoup trop forte : élément abîmé, ou mauvais contact sur ses bornes (nettoie et remesure).")]},
   {"id": "ntc", "nom": "Sonde de température NTC 10 kΩ", "interp": "plages", "ol": OL_COUPE, "plages": [
     P(-99, 100, "ko", "Court-circuit : sonde morte. L'appareil se croit en surchauffe et se bloque."),
     P(100, 5000, "attention", "Valeur basse : normal seulement si la sonde est chaude (vers 40–50 °C). À température ambiante, elle est défaillante."),
     P(5000, 15000, "ok", "Valeur normale pour une NTC 10 kΩ autour de 20–25 °C. Chauffe-la avec tes doigts : la valeur doit baisser."),
     P(15000, 40000, "attention", "Valeur haute : normal si la sonde est froide (vers 0–10 °C), sinon elle est défaillante."),
     P(40000, 9999999, "ko", "Beaucoup trop haut : sonde coupée ou fil abîmé.")]},
   {"id": "fusible", "nom": "Fusible (verre, céramique, de voiture)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : fusible grillé. Remplace-le par un fusible du MÊME calibre (ampères) et du même type, et cherche pourquoi il a grillé."}, "plages": [
     P(-99, 1, "ok", "Fusible bon."), P(1, 10, "attention", "Valeur anormale pour un fusible : contact oxydé, nettoie ses extrémités et remesure."),
     P(10, 9999999, "ko", "Fusible défectueux.")]},
   {"id": "cable", "nom": "Fil, câble, rallonge (un conducteur de bout en bout)", "interp": "plages", "ol": OL_COUPE, "plages": [
     P(-99, 1, "ok", "Le conducteur est bon."), P(1, 5, "attention", "Résistance un peu élevée : mauvais contact dans une fiche, fil partiellement cassé. Tords doucement le câble en mesurant : si la valeur saute, il est abîmé."),
     P(5, 9999999, "ko", "Conducteur défectueux (presque coupé).")]},
   {"id": "hp", "nom": "Haut-parleur (impédance écrite au dos)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Impédance du haut-parleur (Ω, souvent 4 ou 8)", "ol": {"niveau": "ko", "texte": "OL : bobine coupée, le haut-parleur est mort."},
    "plages": [P(-999, 30, "ko", "Trop bas : bobine en court-circuit."),
               P(30, 60, "attention", "Un peu bas : vérifie l'impédance saisie."),
               P(60, 110, "ok", "Normal : un haut-parleur mesure 70 à 90 % de son impédance en Ω (8 Ω → environ 6 à 7 Ω). Tu entends un petit « toc » en posant les pointes : bon signe."),
               P(110, 99999, "attention", "Plus haut que prévu : contact douteux ou mauvaise impédance saisie.")]},
   {"id": "moteur", "nom": "Bobinage de moteur ou de pompe", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobinage coupé (ou protection thermique ouverte, laisse refroidir 30 min et remesure)."}, "plages": [
     P(-99, 0.5, "attention", "Très bas : court-circuit possible, sauf sur un gros moteur. Compare avec un moteur identique si tu peux."),
     P(0.5, 300, "ok", "Valeur plausible pour un bobinage de petit moteur. Pour un moteur à 3 fils (condensateur), mesure les 3 couples : la plus grande valeur = somme des deux autres."),
     P(300, 9999999, "attention", "Valeur élevée : possible pour un tout petit moteur, sinon bobinage abîmé.")]},
   {"id": "resistance", "nom": "Résistance électronique (valeur connue)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Valeur théorique (Ω) — voir l'outil code couleurs", "ol": OL_COUPE,
    "plages": [P(-999, 90, "ko", "Hors tolérance (trop basse) : soit elle est abîmée, soit tu mesures en circuit (d'autres composants en parallèle)."),
               P(90, 95, "attention", "Juste dans la tolérance large de 10 %."),
               P(95, 105, "ok", "Conforme (tolérance 5 %)."),
               P(105, 110, "attention", "Juste dans la tolérance large de 10 %."),
               P(110, 99999, "ko", "Hors tolérance (trop haute) : résistance abîmée (souvent noircie).")]},
   {"id": "isolement", "nom": "Isolement : broche d'une fiche ↔ carcasse métallique", "interp": "plages", "ol": {"niveau": "ok", "texte": "OL : pas de fuite détectable entre le circuit et la carcasse. (Un vrai test d'isolement se fait à 500 V avec un mégohmmètre ; celui-ci repère les gros défauts.)"}, "plages": [
     P(-99, 1000000, "ko", "Fuite franche entre le circuit et la carcasse : c'est ce qui fait sauter le différentiel. N'utilise plus l'appareil."),
     P(1000000, 50000000, "attention", "Isolement faible : humidité dans l'appareil ? Laisse-le sécher 48 h et remesure."),
     P(50000000, 9e12, "ok", "Pas de fuite détectable.")],
    "astuce": "Appareil débranché, interrupteur de l'appareil sur MARCHE : une pointe sur une broche de la fiche (fais les deux), l'autre sur une partie métallique nue de la carcasse ou sur la broche de terre de la fiche."},
  ]},
 {
  "id": "bip", "titre": "Continuité (bip)", "icone": "🔔",
  "molette": "Ω / diode / bip / condensateur, puis SEL jusqu'au symbole de bip", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "", "saisie": "choix",
  "etapes": [
    "Débranche l'appareil ou coupe le disjoncteur : JAMAIS sous tension.",
    "Molette sur la position Ω, puis SEL jusqu'au symbole de bip.",
    "Touche les deux pointes ensemble : la pince doit biper. Sinon, un cordon est coupé.",
    "Pose une pointe à chaque bout de ce que tu veux tester.",
    "Bip = le courant passe (moins de ~50 Ω). Pas de bip = coupé."],
  "astuces": [
    "Pour trouver une coupure dans un long câble, pince une épingle sur le fil à mi-longueur à travers l'isolant et teste chaque moitié : c'est la recherche par moitiés.",
    "Pour identifier les fils d'un câble (lequel est lequel à l'autre bout), relie deux fils ensemble à un bout, puis cherche à l'autre bout le couple qui bipe.",
    "Teste un interrupteur dans ses deux positions : bip en marche, silence à l'arrêt."],
  "contextes": [
   {"id": "fusible_bip", "nom": "Fusible", "interp": "choix", "choix": [
     {"label": "Ça bipe", "niveau": "ok", "texte": "Le fusible est bon."},
     {"label": "Pas de bip", "niveau": "ko", "texte": "Fusible grillé : remplace-le par le même calibre et cherche la cause."}]},
   {"id": "cable_bip", "nom": "Fil, câble, rallonge", "interp": "choix", "choix": [
     {"label": "Ça bipe, même en tordant le câble", "niveau": "ok", "texte": "Le conducteur est bon."},
     {"label": "Ça bipe par moments quand je tords le câble", "niveau": "attention", "texte": "Fil partiellement cassé à l'endroit où le bip se coupe (souvent à la sortie d'une fiche) : coupe et refais le raccord."},
     {"label": "Pas de bip", "niveau": "ko", "texte": "Conducteur coupé. Cherche la coupure par moitiés."}]},
   {"id": "inter_on", "nom": "Interrupteur sur MARCHE", "interp": "choix", "choix": [
     {"label": "Ça bipe", "niveau": "ok", "texte": "L'interrupteur ferme bien le circuit."},
     {"label": "Pas de bip", "niveau": "ko", "texte": "L'interrupteur ne fait plus contact : il est à changer."}]},
   {"id": "inter_off", "nom": "Interrupteur sur ARRÊT", "interp": "choix", "choix": [
     {"label": "Pas de bip", "niveau": "ok", "texte": "L'interrupteur coupe bien."},
     {"label": "Ça bipe", "niveau": "ko", "texte": "L'interrupteur reste collé (contacts soudés) : il est à changer."}]},
   {"id": "court_circuit", "nom": "Recherche de court-circuit entre deux fils", "interp": "choix", "choix": [
     {"label": "Pas de bip", "niveau": "ok", "texte": "Pas de court-circuit entre ces deux fils."},
     {"label": "Ça bipe", "niveau": "ko", "texte": "Court-circuit entre ces deux fils (à confirmer en Ω : un appareil branché au bout peut aussi faire biper). Cherche un isolant abîmé, une LED écrasée, un raccord mal isolé."}]},
   {"id": "thermostat", "nom": "Thermostat ou sécurité thermique (appareil froid)", "interp": "choix", "choix": [
     {"label": "Ça bipe", "niveau": "ok", "texte": "Le thermostat est fermé à froid, c'est normal pour un appareil de chauffage."},
     {"label": "Pas de bip", "niveau": "ko", "texte": "Thermostat ou fusible thermique ouvert à froid : il est défectueux (un fusible thermique ne se réarme pas, il se remplace ; certains thermostats ont un bouton de réarmement)."}]},
  ]},
 {
  "id": "diode", "titre": "Diode et LED", "icone": "💡",
  "molette": "Ω / diode / bip / condensateur, puis SEL jusqu'au symbole ▸|", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "V", "saisie": "nombre",
  "etapes": [
    "Hors tension, composant de préférence dessoudé ou au moins une patte libre.",
    "Molette sur la position Ω, puis SEL jusqu'au symbole de diode (▸|).",
    "Sens passant : pointe ROUGE sur l'anode (patte longue d'une LED), pointe NOIRE sur la cathode (patte courte, ou côté de la barre sur une diode).",
    "Lis la tension de seuil affichée. Une LED s'allume souvent faiblement pendant le test.",
    "Inverse les pointes : tu dois lire OL (le courant ne passe pas dans ce sens)."],
  "astuces": [
    "Une LED bleue, verte ou blanche demande presque 3 V pour s'allumer : la pince peut afficher OL même si elle est bonne. Teste-la alors avec une pile bouton 3 V (CR2032) : patte longue sur le +.",
    "Si tu lis une valeur proche de 0 dans les deux sens, le composant est en court-circuit.",
    "OL dans les deux sens = composant coupé (sauf LED bleue/blanche, voir ci-dessus)."],
  "contextes": [
   {"id": "si", "nom": "Diode classique (silicium, 1N4007…)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL dans le sens passant : diode coupée (vérifie que la pointe rouge est bien côté anode, sans la barre)."}, "plages": [
     P(-99, 0.15, "ko", "Presque 0 : diode en court-circuit."), P(0.15, 0.45, "attention", "Seuil bas : c'est probablement une diode Schottky (normal pour elle)."),
     P(0.45, 0.85, "ok", "Diode bonne dans le sens passant. Vérifie qu'elle affiche OL dans l'autre sens."),
     P(0.85, 99, "attention", "Seuil élevé : c'est peut-être une LED ou une diode spéciale.")]},
   {"id": "led_r", "nom": "LED rouge, orange ou jaune", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : LED coupée (vérifie le sens : patte longue sur la pointe rouge)."}, "plages": [
     P(-99, 1.2, "ko", "Trop bas : LED en court-circuit."), P(1.2, 1.5, "attention", "Seuil un peu bas : LED abîmée ou LED infrarouge."),
     P(1.5, 2.3, "ok", "LED bonne (elle doit s'allumer faiblement)."), P(2.3, 99, "attention", "Seuil haut pour une LED rouge : c'est peut-être une LED verte, bleue ou blanche.")]},
   {"id": "led_b", "nom": "LED verte, bleue ou blanche", "interp": "plages", "ol": {"niveau": "attention", "texte": "OL : la pince n'a peut-être pas assez de tension pour l'allumer. Teste-la avec une pile bouton 3 V (patte longue sur le +) : si elle s'allume, elle est bonne."}, "plages": [
     P(-99, 1.5, "ko", "Trop bas : LED en court-circuit (c'est souvent elle qui coupe toute une guirlande)."),
     P(1.5, 2.4, "attention", "Seuil bas pour cette couleur : LED abîmée, ou c'est une LED rouge/jaune."),
     P(2.4, 3.4, "ok", "LED bonne."), P(3.4, 99, "attention", "Seuil élevé : vérifie le sens et le contact des pointes.")]},
   {"id": "ir_led", "nom": "LED infrarouge (télécommande)", "interp": "plages", "ol": OL_COUPE, "plages": [
     P(-99, 0.8, "ko", "Court-circuit."), P(0.8, 1.6, "ok", "LED infrarouge bonne. Vérifie aussi en pratique : regarde la LED de la télécommande à travers l'appareil photo du téléphone en appuyant sur une touche, elle doit clignoter en violet."),
     P(1.6, 99, "attention", "Seuil haut pour une LED infrarouge.")]},
  ]},
 {
  "id": "capa", "titre": "Condensateur (µF)", "icone": "🔌",
  "molette": "Ω / diode / bip / condensateur, puis SEL jusqu'au symbole -||-", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "µF", "saisie": "nombre",
  "etapes": [
    "Débranche l'appareil et attends quelques minutes.",
    "DÉCHARGE le condensateur : avec un tournevis au manche isolé, ou mieux une résistance de quelques kΩ, relie ses deux bornes quelques secondes. Un condensateur de moteur peut donner une belle étincelle.",
    "Débranche au moins un de ses fils (sinon le circuit fausse la mesure).",
    "Molette sur la position Ω, puis SEL jusqu'au symbole de condensateur (-||-).",
    "Pose une pointe sur chaque borne (respecte le + et le − pour un électrolytique : rouge sur le +).",
    "Attends : la mesure d'un gros condensateur peut prendre 10 à 30 secondes. Lis la valeur en µF (ou nF)."],
  "astuces": [
    "La valeur nominale est écrite dessus, en µF ou MFD (c'est pareil), avec la tolérance (±5 %, ±10 %…).",
    "Un condensateur de moteur (ventilateur, pompe, compresseur, volet roulant, hotte) fatigué donne un moteur qui ronronne sans démarrer, ou qui démarre seulement si on le lance à la main.",
    "Un condensateur gonflé, qui fuit ou bombé sur le dessus est mort, même s'il mesure encore."],
  "contextes": [
   {"id": "moteur_c", "nom": "Condensateur de moteur (permanent ou de démarrage)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Valeur écrite dessus (µF)", "ol": {"niveau": "ko", "texte": "OL : valeur hors calibre ou condensateur coupé. Vérifie la décharge et le branchement."},
    "plages": [P(-999, 85, "ko", "Capacité trop faible : le condensateur est usé, remplace-le par un modèle de même µF et même tension (V) ou plus."),
               P(85, 95, "attention", "Capacité un peu faible : le moteur peut peiner à démarrer, surtout par temps froid. À prévoir."),
               P(95, 110, "ok", "Condensateur bon."), P(110, 99999, "attention", "Capacité supérieure à la tolérance : vérifie la valeur saisie.")]},
   {"id": "elec", "nom": "Condensateur électrolytique (électronique)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Valeur écrite dessus (µF)", "ol": {"niveau": "ko", "texte": "OL : condensateur coupé ou hors calibre."},
    "plages": [P(-999, 70, "ko", "Capacité trop faible : condensateur sec, à remplacer (cause classique des alimentations qui ne démarrent plus)."),
               P(70, 80, "attention", "En limite basse de tolérance (−20 %)."), P(80, 125, "ok", "Condensateur dans la tolérance."),
               P(125, 99999, "attention", "Au-dessus de la tolérance habituelle : vérifie la valeur saisie.")]},
  ]},
 {
  "id": "amp", "titre": "Courant à la pince (A)", "icone": "🧲",
  "molette": "6A / 60A ~ (ou 600A ~ pour les très gros courants)", "cordons": "Aucun cordon nécessaire",
  "unite": "A", "saisie": "nombre",
  "etapes": [
    "Molette sur 6A / 60A ~.",
    "Mâchoire vide et fermée : la pince doit afficher 0 (ou presque).",
    "Ouvre la mâchoire avec la gâchette et enserre UN SEUL conducteur (la phase OU le neutre). Si tu prends tout le câble, la pince lit 0 car les courants s'annulent.",
    "Pour un appareil sur prise, utilise un séparateur de câble (petit boîtier à brancher entre la prise et l'appareil, vendu quelques euros), ou une rallonge dont tu as dénudé la gaine extérieure SANS toucher à l'isolant des fils.",
    "Centre bien le fil dans la mâchoire et referme-la complètement.",
    "Lis le courant. Appuie sur MAX/MIN pour capter le pic de démarrage d'un moteur."],
  "astuces": [
    "Puissance consommée ≈ 230 × courant mesuré. Exemple : 4,3 A → environ 1 000 W.",
    "Un tout petit courant est plus précis en faisant faire 10 tours au fil dans la mâchoire : divise ensuite la valeur lue par 10.",
    "Au tableau électrique, tu peux pincer le fil qui sort d'un disjoncteur pour savoir combien consomme ce circuit (capot fermé autant que possible, ne touche à rien d'autre).",
    "La pince ne mesure que le courant ALTERNATIF (~) : elle ne sert pas pour une batterie de voiture.",
    "Recherche de fuite : pince ENSEMBLE la phase et le neutre d'un circuit. Normalement 0 ; plus de 10 mA = une fuite qui peut faire sauter le différentiel 30 mA."],
  "contextes": [
   {"id": "appareil", "nom": "Consommation d'un appareil (puissance connue)", "interp": "nominal", "calcul": "i_depuis_p",
    "nominal_label": "Puissance écrite sur l'appareil (W)",
    "plages": [P(-999, 10, "ko", "Presque rien : l'appareil ne consomme pas (arrêté, thermostat qui coupe, élément ou moteur hors service)."),
               P(10, 70, "attention", "Consommation bien inférieure à la puissance nominale : normal si l'appareil régule (thermostat, mode éco, moteur à vide). Sinon, un élément sur plusieurs est peut-être mort."),
               P(70, 115, "ok", "Consommation conforme à la puissance de l'appareil."),
               P(115, 150, "attention", "Surconsommation : moteur qui force (roulement, filtre bouché), ou démarrage en cours. Remesure en régime établi."),
               P(150, 99999, "ko", "Forte surconsommation : défaut probable (court-circuit partiel, moteur bloqué). Arrête l'appareil.")]},
   {"id": "circuit", "nom": "Charge d'un circuit au tableau (calibre du disjoncteur)", "interp": "nominal", "calcul": "identite",
    "nominal_label": "Calibre du disjoncteur (A, ex. 16 ou 20)",
    "plages": [P(-999, 80, "ok", "Circuit pas surchargé."),
               P(80, 100, "attention", "Circuit chargé à plus de 80 % : évite d'y ajouter un appareil (bouilloire, radiateur)."),
               P(100, 99999, "ko", "Courant supérieur au calibre : le disjoncteur va sauter. Répartis tes appareils sur d'autres circuits.")]},
   {"id": "fuite", "nom": "Fuite à la terre (phase + neutre pincés ensemble)", "interp": "plages", "plages": [
     P(-99, 0.01, "ok", "Pas de fuite significative (moins de 10 mA)."),
     P(0.01, 0.02, "attention", "Petite fuite (10 à 20 mA) : un appareil fatigué ou humide sur ce circuit. Débranche-les un par un pour trouver lequel fait baisser la valeur."),
     P(0.02, 99, "ko", "Fuite importante (plus de 20 mA) : le différentiel 30 mA va sauter. Trouve l'appareil en cause en les débranchant un par un.")],
    "astuce": "La précision de la pince en milliampères est limitée : prends cette mesure comme une indication et compare avant/après avoir débranché chaque appareil."},
  ]},
 {
  "id": "hz", "titre": "Fréquence (Hz) et rapport cyclique (%)", "icone": "〰️",
  "molette": "Hz % (SEL|Hz% pour passer de Hz à %)", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "Hz", "saisie": "nombre",
  "etapes": [
    "Molette sur Hz %.",
    "Pointes sur la source, comme pour une mesure de tension (ex. les deux trous d'une prise).",
    "Lis la fréquence en Hz. Appuie sur SEL|Hz% pour passer au rapport cyclique (%)."],
  "astuces": [
    "Le secteur français est à 50 Hz très précisément : une prise qui ne donne pas 50 Hz est alimentée par autre chose (groupe électrogène, onduleur).",
    "Le rapport cyclique (%) sert pour les signaux hachés (variateurs de LED, ventilateurs PWM) : c'est le pourcentage du temps où le signal est « allumé »."],
  "contextes": [
   {"id": "secteur", "nom": "Prise secteur", "interp": "plages", "plages": [
     P(49.8, 50.2, "ok", "Fréquence secteur normale (50 Hz)."), P(48, 49.8, "attention", "Fréquence un peu basse : normal sur un groupe électrogène qui force."),
     P(50.2, 52, "attention", "Fréquence un peu haute : groupe électrogène peu chargé."), P(-99, 48, "ko", "Fréquence anormale : source instable, protège tes appareils."),
     P(52, 9999, "ko", "Fréquence anormale : source instable ou ce n'est pas du secteur.")]},
   {"id": "groupe", "nom": "Groupe électrogène", "interp": "plages", "plages": [
     P(49, 51, "ok", "Fréquence bien réglée."), P(47, 49, "attention", "Le groupe ralentit : trop chargé, ou régulateur à régler."),
     P(51, 53, "attention", "Le groupe tourne un peu vite."), P(-99, 47, "ko", "Fréquence trop basse : danger pour les moteurs et l'électronique."),
     P(53, 9999, "ko", "Fréquence trop haute : danger pour les appareils.")]},
  ]},
 {
  "id": "temp", "titre": "Température (sonde K)", "icone": "🌡️",
  "molette": "TEMP (SEL pour °C / °F)", "cordons": "Sonde thermocouple : fiche − dans COM, fiche + dans la borne rouge",
  "unite": "°C", "saisie": "nombre",
  "etapes": [
    "Branche la sonde thermocouple K : sa fiche noire (ou marquée −) dans COM, l'autre dans la borne rouge.",
    "Molette sur TEMP. Vérifie qu'il affiche °C (sinon SEL).",
    "Pose la boule de la sonde au contact de ce que tu mesures (ou plonge-la dans le liquide).",
    "Attends 20 à 30 secondes que la valeur se stabilise.",
    "Sans sonde branchée, la pince affiche la température ambiante ou OL : c'est normal."],
  "astuces": [
    "Pour un frigo, mets la sonde dans un verre d'eau au centre du frigo pendant une heure : c'est la vraie température des aliments.",
    "Pour un radiateur, compare le haut et le bas : un bas froid et un haut chaud est normal, un haut froid et un bas chaud veut dire qu'il faut le purger.",
    "La sonde fournie supporte en général jusqu'à 200–250 °C : ne la mets pas dans une flamme."],
  "contextes": [
   {"id": "frigo", "nom": "Réfrigérateur (frigo)", "interp": "plages", "plages": [
     P(-99, 0, "attention", "Trop froid : les légumes gèlent, monte le thermostat d'un cran."),
     P(0, 2, "attention", "Un peu froid mais sans danger."), P(2, 5, "ok", "Température idéale (4 °C)."),
     P(5, 8, "attention", "Un peu chaud : baisse le thermostat, vérifie le joint de porte (une feuille de papier coincée dans la porte doit résister)."),
     P(8, 99, "ko", "Trop chaud : risque pour les aliments. Grille arrière encrassée, joint, ou compresseur (mesure son courant à la pince).")]},
   {"id": "congel", "nom": "Congélateur", "interp": "plages", "plages": [
     P(-99, -18, "ok", "Température correcte (−18 °C ou moins)."), P(-18, -15, "attention", "Un peu chaud : dégivre s'il y a beaucoup de givre, vérifie le joint."),
     P(-15, 99, "ko", "Trop chaud pour conserver les surgelés.")]},
   {"id": "ecs", "nom": "Eau chaude au robinet", "interp": "plages", "plages": [
     P(-99, 40, "ko", "Eau tiède : chauffe-eau qui ne chauffe plus (résistance, thermostat, heures creuses) ou mitigeur mal réglé."),
     P(40, 50, "attention", "Eau peu chaude : le ballon devrait être à 55 °C au moins pour éviter la légionelle."),
     P(50, 60, "ok", "Température correcte."),
     P(60, 99, "attention", "Eau très chaude : risque de brûlure, surtout pour les enfants (installe un mitigeur thermostatique).")]},
   {"id": "spa", "nom": "Spa", "interp": "plages", "plages": [
     P(-99, 30, "attention", "Spa frais."), P(30, 36, "ok", "Spa tiède agréable."), P(36, 40, "ok", "Température classique d'un spa."),
     P(40, 99, "ko", "Plus de 40 °C : dangereux, baisse la consigne.")]},
   {"id": "piscine", "nom": "Piscine", "interp": "plages", "plages": [
     P(-99, 20, "attention", "Eau froide pour la baignade."), P(20, 24, "ok", "Eau fraîche."), P(24, 29, "ok", "Eau idéale."),
     P(29, 99, "attention", "Eau chaude : les algues se développent vite, surveille le chlore.")]},
   {"id": "radiateur", "nom": "Radiateur à eau (chauffage central)", "interp": "plages", "plages": [
     P(-99, 30, "ko", "Radiateur froid : robinet fermé, air dans le circuit (purge-le), ou chaudière à l'arrêt."),
     P(30, 45, "attention", "Radiateur tiède : normal avec une chaudière basse température ou une pompe à chaleur."),
     P(45, 75, "ok", "Radiateur chaud, normal."), P(75, 99, "attention", "Très chaud : brûlure possible au contact.")]},
   {"id": "prise_chaude", "nom": "Prise, fiche ou domino qui chauffe", "interp": "plages", "plages": [
     P(-99, 40, "ok", "Échauffement normal."), P(40, 55, "attention", "Ça chauffe : mauvais contact ou appareil trop puissant pour cette prise ou rallonge. À surveiller."),
     P(55, 999, "ko", "Danger d'incendie : débranche, coupe le disjoncteur et remplace la prise ou la fiche.")]},
  ]},
 {
  "id": "ncv", "titre": "Détection sans contact (NCV)", "icone": "📡",
  "molette": "N'importe quelle position allumée, puis bouton NCV", "cordons": "Aucun cordon",
  "unite": "", "saisie": "choix",
  "etapes": [
    "Allume la pince et appuie sur NCV.",
    "Vérifie d'abord le détecteur sur une prise connue sous tension : il doit biper près de la phase.",
    "Approche le bout de la mâchoire (repère NCV) du fil, du trou de prise ou du câble à tester, sans contact.",
    "Plus ça bipe vite et fort, plus tu es près d'une phase sous tension."],
  "astuces": [
    "Pour trouver la coupure dans une guirlande ou un câble secteur : branche-le, et fais glisser la pince le long du câble depuis la prise. Le bip s'arrête juste après la coupure (si la coupure est sur la phase ; sinon, retourne la fiche dans la prise et recommence).",
    "Les fils dans un mur se suivent aussi au NCV, à quelques centimètres sous le plâtre.",
    "Le NCV ne voit pas le neutre ni la terre, ni le courant continu (piles, batteries)."],
  "contextes": [
   {"id": "phase", "nom": "Trouver la phase d'une prise", "interp": "choix", "choix": [
     {"label": "Un seul trou fait biper", "niveau": "ok", "texte": "Le trou qui bipe est la phase, l'autre est le neutre."},
     {"label": "Aucun trou ne bipe", "niveau": "attention", "texte": "La prise n'est sans doute pas alimentée, mais le NCV ne suffit pas pour en être sûr : mesure en V≂ (AC)."},
     {"label": "Les deux trous bipent", "niveau": "attention", "texte": "Les trous sont trop proches pour le détecteur. Mesure plutôt phase–terre en V≂ (AC) sur chaque trou."}]},
   {"id": "coupure", "nom": "Trouver une coupure dans un câble branché", "interp": "choix", "choix": [
     {"label": "Le bip s'arrête net à un endroit", "niveau": "ok", "texte": "La coupure est juste après l'endroit où le bip s'arrête. Débranche avant de réparer."},
     {"label": "Ça bipe sur toute la longueur", "niveau": "attention", "texte": "La phase arrive jusqu'au bout : soit la coupure est sur le neutre (retourne la fiche dans la prise et recommence), soit le problème est dans l'appareil."},
     {"label": "Ça ne bipe nulle part", "niveau": "attention", "texte": "Retourne la fiche dans la prise : la phase est peut-être sur l'autre fil. Si rien ne bipe toujours, la prise n'est pas alimentée."}]},
   {"id": "absence", "nom": "Vérifier qu'un circuit est coupé", "interp": "choix", "choix": [
     {"label": "Pas de bip", "niveau": "attention", "texte": "Première indication seulement. Confirme TOUJOURS l'absence de tension en V≂ (AC) aux pointes, entre chaque fil, avant de toucher."},
     {"label": "Ça bipe", "niveau": "ko", "texte": "Il y a encore de la tension : ce n'est pas le bon disjoncteur, ou un autre circuit passe à côté. Ne touche à rien."}]},
  ]},
]

# ---------------------------------------------------------------------------
# DÉPANNAGES : étapes, chaque étape peut lancer une mesure guidée (mesure/ctx)
# ---------------------------------------------------------------------------

def E(texte, mesure=None, ctx=None):
    d = {"texte": texte}
    if mesure:
        d["mesure"] = mesure
        if ctx:
            d["ctx"] = ctx
    return d

DEPANNAGES = [
 {"id": "guirlande_piles", "cat": "Noël et éclairage", "titre": "Guirlande à piles qui ne s'allume plus", "etapes": [
   E("Vérifie l'interrupteur du boîtier : ON, et pas TIMER (en mode minuteur, elle ne se rallume qu'à la même heure le lendemain). S'il y a un bouton de mode, appuie plusieurs fois."),
   E("Mesure chaque pile. Attention aux rechargeables : 3 × 1,2 V = 3,6 V ne suffit pas à beaucoup de guirlandes.", "vdc", "aa"),
   E("Remets les piles et mesure la tension aux deux lamelles extrêmes du boîtier, interrupteur sur ON. Tu dois retrouver la somme des piles (environ 4,5 V pour 3 AA).", "vdc", "pile_charge"),
   E("Si la tension s'effondre ou si le boîtier chauffe : court-circuit dans la guirlande. Retire les piles tout de suite."),
   E("Court-circuit : recherche-le en continuité entre les deux fils de la guirlande, débranchée du boîtier. Une LED écrasée ou des fils dénudés qui se touchent en sont la cause habituelle.", "bip", "court_circuit"),
   E("Si tout s'est éteint après avoir touché une LED : c'est elle. Teste-la, ou coupe le fil par tronçons pour la trouver, retire-la et refais le raccord (gaine thermorétractable plutôt que du chatterton dehors).", "diode", "led_b"),
   E("Si le courant arrive bien aux fils de sortie et qu'aucune LED ne s'allume : nettoie les contacts oxydés (gomme puis alcool) et vérifie le fil à sa sortie du boîtier, là où il se plie.")]},
 {"id": "guirlande_secteur", "cat": "Noël et éclairage", "titre": "Guirlande sur secteur en panne (totalement ou en partie)", "etapes": [
   E("Vérifie la prise avec ta pince (et que ce n'est pas une prise commandée par un interrupteur).", "vac", "pn"),
   E("Si la guirlande a un adaptateur, mesure sa sortie (la tension est écrite dessus, AC ou DC).", "vdc", "adapt"),
   E("Une partie seulement est éteinte : la panne est juste avant la première LED éteinte (fil coupé ou LED morte). Inspecte cette zone."),
   E("Guirlande 230 V branchée : suis le câble avec le détecteur NCV pour localiser la coupure.", "ncv", "coupure"),
   E("Débranchée : teste la continuité de chaque fil par tronçons.", "bip", "cable_bip"),
   E("Contrôle les LED douteuses une par une en mode diode.", "diode", "led_b")]},
 {"id": "adaptateur", "cat": "Alimentations", "titre": "Appareil sur adaptateur qui ne s'allume pas (ou mal)", "etapes": [
   E("Lis l'étiquette de l'adaptateur : tension de sortie (V), courant (A ou mA), AC ou DC, et la polarité (petit schéma avec le + au centre ou à l'extérieur)."),
   E("Mesure la sortie à vide (adaptateur branché au secteur, appareil débranché).", "vdc", "adapt"),
   E("Si c'est bon à vide, mesure EN CHARGE : appareil branché et allumé, pointes sur les points d'arrivée de l'alimentation dans l'appareil, avec MAX/MIN pour voir la valeur la plus basse. Un vieil adaptateur peut afficher la bonne tension à vide et s'écrouler dès que l'appareil consomme."),
   E("Tords doucement le câble près de la fiche et près de l'adaptateur en mesurant : si la tension saute, le câble est cassé."),
   E("Remplacement : même tension, même polarité, et un courant (A) égal ou supérieur. Jamais une tension plus haute."),
   E("Si l'adaptateur est bon, la panne est dans l'appareil : sonde de température, fusible, carte oxydée (voir les autres dépannages).")]},
 {"id": "laser", "cat": "Noël et éclairage", "titre": "Projecteur laser ou LED de façade qui reste en veille", "etapes": [
   E("Teste dans le noir : beaucoup de projecteurs ont une cellule crépusculaire et ne s'allument pas en plein jour."),
   E("Vérifie l'adaptateur à vide puis en charge (voir le dépannage « adaptateur »).", "vdc", "adapt"),
   E("Ouvre le boîtier, laser débranché : cherche de l'oxydation (dépôts blancs ou verts). Nettoie à l'alcool isopropylique, laisse sécher plusieurs heures."),
   E("Mesure la sonde de température (repère NTC sur la carte) : une NTC morte bloque les lasers.", "ohm", "ntc"),
   E("Si rien ne s'allume, ni rouge ni vert, avec une alimentation et une NTC bonnes : c'est la carte (transistor de commande). Sur un modèle premier prix, la réparation ne vaut généralement pas le coup.")]},
 {"id": "prise_morte", "cat": "Installation électrique", "titre": "Prise électrique qui ne fonctionne plus", "etapes": [
   E("Branche une lampe que tu sais bonne. Regarde au tableau si un disjoncteur est descendu, ou si le différentiel (interrupteur à la tête de la rangée) a sauté."),
   E("Mesure phase–neutre.", "vac", "pn"),
   E("Si tu lis 0 : mesure phase–terre sur chaque trou. Une tension sur un trou et pas l'autre = neutre coupé.", "vac", "pt"),
   E("Une tension faible ou bizarre : vérifie si c'est une tension fantôme.", "loz", "fantome"),
   E("Si les prises voisines sont mortes aussi : panne en amont, souvent une connexion desserrée dans la première prise de la ligne. Coupe le disjoncteur et vérifie au NCV puis en V≂ avant de démonter.", "ncv", "absence"),
   E("Une prise qui noircit ou chauffe se remplace (et le fil derrière se recoupe proprement).", "temp", "prise_chaude")]},
 {"id": "differentiel", "cat": "Installation électrique", "titre": "Le différentiel saute (disjoncteur 30 mA)", "etapes": [
   E("Débranche TOUS les appareils des circuits concernés et réarme. S'il tient, rebranche les appareils un par un : celui qui le fait sauter est en cause."),
   E("Avec la pince, pince ensemble la phase et le neutre d'un circuit (à la sortie de son disjoncteur) : la valeur indique la fuite.", "amp", "fuite"),
   E("Teste l'isolement des appareils suspects (souvent ceux qui chauffent de l'eau : lave-linge, lave-vaisselle, chauffe-eau, bouilloire, et les appareils d'extérieur).", "ohm", "isolement"),
   E("S'il saute même tout débranché : défaut dans l'installation (prise extérieure humide, boîte de dérivation, fil abîmé). Coupe les disjoncteurs un par un pour isoler le circuit, et fais intervenir un électricien si besoin."),
   E("S'il saute par temps de pluie : cherche du côté des prises, lampes et câbles extérieurs.")]},
 {"id": "disjoncteur", "cat": "Installation électrique", "titre": "Un disjoncteur saute (surcharge)", "etapes": [
   E("Regarde le calibre du disjoncteur (16 A, 20 A, 32 A…)."),
   E("Mesure le courant du circuit à la pince, appareils en marche.", "amp", "circuit"),
   E("Mesure les gros appareils un par un pour savoir lesquels chargent le circuit.", "amp", "appareil"),
   E("S'il saute instantanément à la mise en marche d'un appareil (même petit) : court-circuit dans cet appareil ou son câble. Teste-les en continuité.", "bip", "court_circuit"),
   E("S'il saute au bout d'un moment : surcharge. Répartis les appareils sur d'autres circuits.")]},
 {"id": "chauffant", "cat": "Électroménager", "titre": "Appareil chauffant qui ne chauffe plus (bouilloire, grille-pain, radiateur, four…)", "etapes": [
   E("Vérifie la prise.", "vac", "pn"),
   E("Appareil branché et allumé : mesure son courant à la pince. Courant normal = il chauffe (le problème est ailleurs : thermostat mal réglé). Courant nul = continue.", "amp", "appareil"),
   E("Débranche, laisse refroidir. Mesure le cordon d'alimentation, chaque conducteur.", "ohm", "cable"),
   E("Ouvre l'appareil : mesure l'élément chauffant.", "ohm", "chauffe"),
   E("Mesure le thermostat et le fusible thermique (petit cylindre souvent sous une gaine, près de l'élément).", "bip", "thermostat"),
   E("Contrôle l'isolement avant de remettre en service.", "ohm", "isolement")]},
 {"id": "chauffe_eau", "cat": "Électroménager", "titre": "Chauffe-eau électrique : plus d'eau chaude", "etapes": [
   E("Mesure la température de l'eau au robinet le plus proche.", "temp", "ecs"),
   E("Au tableau, vérifie le disjoncteur du chauffe-eau et le contacteur heures creuses (souvent un petit sélecteur 0 / AUTO / 1 : mets-le sur 1 pour tester en marche forcée)."),
   E("Mesure le courant du chauffe-eau à la pince sur son fil, en marche forcée : un chauffe-eau de 2 000 W consomme environ 8,7 A.", "amp", "appareil"),
   E("Courant nul : coupe le disjoncteur, vérifie l'absence de tension, puis retire le capot. Beaucoup de thermostats ont un bouton rouge de réarmement de la sécurité : appuie dessus.", "ncv", "absence"),
   E("Toujours rien : mesure la résistance (le thermoplongeur) entre ses bornes, fils débranchés.", "ohm", "chauffe"),
   E("Vérifie l'isolement de la résistance (borne ↔ cuve) : une fuite fait sauter le différentiel.", "ohm", "isolement")]},
 {"id": "moteur", "cat": "Électroménager", "titre": "Moteur qui ronronne sans démarrer (ventilateur, pompe, volet, hotte)", "etapes": [
   E("Vérifie la tension d'alimentation.", "vac", "pn"),
   E("Si le moteur démarre en le lançant à la main : c'est presque toujours le condensateur. Débranche, décharge-le et mesure-le.", "capa", "moteur_c"),
   E("Mesure le courant au démarrage avec MAX/MIN : un moteur bloqué consomme beaucoup plus que la normale.", "amp", "appareil"),
   E("Débranché : mesure le bobinage.", "ohm", "moteur"),
   E("Vérifie que l'axe tourne librement à la main : un roulement grippé bloque le moteur.")]},
 {"id": "frigo", "cat": "Électroménager", "titre": "Frigo ou congélateur qui ne refroidit plus", "etapes": [
   E("Mesure la vraie température intérieure (sonde dans un verre d'eau).", "temp", "frigo"),
   E("Congélateur :", "temp", "congel"),
   E("Mesure le courant du frigo à la pince : environ 0,5 à 1,5 A quand le compresseur tourne, presque 0 quand il est à l'arrêt. Un pic au démarrage puis une coupure toutes les quelques minutes = compresseur qui n'arrive pas à démarrer (relais de démarrage ou compresseur).", "amp", "appareil"),
   E("Dépoussière la grille à l'arrière, vérifie le joint de porte, laisse 10 cm d'air derrière l'appareil."),
   E("Si le compresseur tourne en continu sans froid : fuite de gaz, réparation par un frigoriste.")]},
 {"id": "voiture", "cat": "Voiture", "titre": "Voiture qui démarre mal / batterie suspecte", "etapes": [
   E("Voiture au repos depuis au moins 2 h : mesure la batterie.", "vdc", "auto_repos"),
   E("Mesure pendant le démarrage avec MAX/MIN.", "vdc", "auto_demarrage"),
   E("Moteur tournant : vérifie l'alternateur.", "vdc", "auto_marche"),
   E("Nettoie les cosses (bicarbonate + eau chaude si dépôts blancs), resserre-les."),
   E("Batterie qui se vide la nuit : une consommation parasite (plafonnier, coffre mal fermé, accessoire). Retire les fusibles un par un en observant la tension ou l'éclairage qui s'arrête.", "ohm", "fusible")]},
 {"id": "fusible_auto", "cat": "Voiture", "titre": "Accessoire de voiture qui ne marche plus (allume-cigare, radio, feu…)", "etapes": [
   E("Repère le fusible dans la boîte à fusibles (plan dans le couvercle ou le carnet)."),
   E("Retire-le et teste-le.", "ohm", "fusible"),
   E("Astuce sans démontage : en V DC, pointe noire sur la masse (une vis du châssis), touche les deux petites lamelles métalliques visibles sur le dessus du fusible, contact mis. 12 V des deux côtés = fusible bon ; 12 V d'un côté et 0 de l'autre = fusible grillé."),
   E("Mesure la tension qui arrive à l'accessoire (pointe noire à la masse).", "vdc", "auto_repos"),
   E("Ampoule : test en continuité du filament.", "bip", "fusible_bip")]},
 {"id": "piles", "cat": "Piles et batteries", "titre": "Trier un tas de piles (bonnes / usées)", "etapes": [
   E("Piles alcalines 1,5 V.", "vdc", "aa"),
   E("Rechargeables 1,2 V.", "vdc", "nimh"),
   E("Piles 9 V.", "vdc", "p9v"),
   E("Piles bouton (télécommandes, clés, balances).", "vdc", "cr2032"),
   E("Range ensemble les piles de même niveau : ne mélange jamais neuves et usées dans un appareil."),
   E("Une pile qui coule (dépôt blanc ou bleuté) se jette, et le boîtier se nettoie au vinaigre blanc puis à l'alcool.")]},
 {"id": "usb", "cat": "Piles et batteries", "titre": "Téléphone ou appareil qui charge mal en USB", "etapes": [
   E("Mesure la tension du chargeur USB.", "vdc", "usb"),
   E("Teste chaque fil du câble en continuité (avec des pointes fines) en le tordant aux deux extrémités.", "bip", "cable_bip"),
   E("Essaie un autre câble court : un câble long ou fin perd de la tension."),
   E("Nettoie le port de charge du téléphone (cure-dent en bois, jamais de métal) : la poussière empêche le contact.")]},
 {"id": "lampe", "cat": "Noël et éclairage", "titre": "Lampe ou plafonnier qui ne s'allume pas", "etapes": [
   E("Essaie une ampoule que tu sais bonne."),
   E("Lampe sur prise : vérifie la prise et le cordon.", "ohm", "cable"),
   E("Teste l'interrupteur de la lampe, débranchée, dans les deux positions.", "bip", "inter_on"),
   E("Plafonnier : coupe le disjoncteur, vérifie l'absence de tension, puis vérifie les connexions du luminaire.", "ncv", "absence"),
   E("Lumière qui reste faiblement allumée ou clignote une fois éteinte (LED) : tension fantôme ou interrupteur sur le neutre. Vérifie en mode LoZ.", "loz", "fantome")]},
 {"id": "rallonge", "cat": "Installation électrique", "titre": "Vérifier une rallonge ou une multiprise", "etapes": [
   E("Rallonge débranchée : teste chaque conducteur de bout en bout (phase, neutre, terre) en continuité, en tordant le câble.", "bip", "cable_bip"),
   E("Vérifie qu'il n'y a aucun court-circuit entre les conducteurs.", "bip", "court_circuit"),
   E("Branchée : mesure phase–neutre et phase–terre au bout de la rallonge.", "vac", "pt"),
   E("En usage avec un gros appareil, mesure la température de la fiche après 15 minutes.", "temp", "prise_chaude"),
   E("Rappel : une rallonge enroulée chauffe. Déroule-la entièrement pour un appareil de plus de 1 000 W.")]},
 {"id": "consommation", "cat": "Économies", "titre": "Combien consomme (et coûte) un appareil ?", "etapes": [
   E("Mesure le courant de l'appareil à la pince avec un séparateur de câble.", "amp", "appareil"),
   E("Va dans Outils → Coût de consommation : saisis le courant mesuré (ou la puissance), la durée d'utilisation et le prix du kWh."),
   E("Pour un appareil qui régule (frigo, radiateur), mesure plusieurs fois ou compte le temps de marche sur une heure.")]},
 {"id": "hp", "cat": "Électronique", "titre": "Haut-parleur ou enceinte muette", "etapes": [
   E("Vérifie le câble d'enceinte en continuité.", "bip", "cable_bip"),
   E("Débranche le haut-parleur de l'ampli et mesure sa bobine.", "ohm", "hp"),
   E("Si le haut-parleur est bon, la panne est dans l'ampli (sortie, fusible interne).", "ohm", "fusible")]},
 {"id": "telecommande", "cat": "Électronique", "titre": "Télécommande qui ne marche plus", "etapes": [
   E("Mesure les piles.", "vdc", "aa"),
   E("Regarde la LED de la télécommande à travers l'appareil photo de ton téléphone en appuyant sur une touche : une lumière violette qui clignote = elle émet."),
   E("Ouvre-la et teste la LED infrarouge.", "diode", "ir_led"),
   E("Touches qui ne répondent plus : nettoie les pastilles et le circuit à l'alcool isopropylique.")]},
 {"id": "carte", "cat": "Électronique", "titre": "Carte électronique qui ne démarre plus", "etapes": [
   E("Inspecte à l'œil : composant gonflé, brûlé, oxydation, soudure fissurée."),
   E("Hors tension : teste le fusible de la carte.", "ohm", "fusible"),
   E("Teste les condensateurs suspects (bombés).", "capa", "elec"),
   E("Teste les diodes du redresseur et de protection.", "diode", "si"),
   E("Sous tension (avec prudence, et seulement sur la partie basse tension) : mesure les tensions d'alimentation marquées sur la carte (3V3, 5V, 12V…).", "vdc", "adapt")]},
 {"id": "spa_piscine", "cat": "Piscine et spa", "titre": "Spa ou piscine : contrôles électriques", "etapes": [
   E("Mesure la température de l'eau.", "temp", "spa"),
   E("Mesure la consommation du réchauffeur ou de la pompe à la pince.", "amp", "appareil"),
   E("Pompe qui ronronne sans démarrer : condensateur.", "capa", "moteur_c"),
   E("Le différentiel saute : test de fuite à la pince sur le circuit du spa.", "amp", "fuite"),
   E("Rappel : tout ce qui touche l'eau doit être sur un différentiel 30 mA. En cas de doute, coupe tout et appelle un électricien.")]},
]

ASTUCES = [
 ("Bien utiliser ta pince", "Avant de chercher une panne, vérifie toujours ta pince sur quelque chose de connu : une prise bonne en V≂, les deux pointes qui se touchent en bip, une pile neuve en V DC."),
 ("Bien utiliser ta pince", "Une pile faible dans la pince donne des mesures fausses : change-la dès que le symbole de pile apparaît."),
 ("Bien utiliser ta pince", "HOLD fige la valeur : pratique quand tu mesures dans un endroit où tu ne vois pas l'écran (derrière un meuble, sous une voiture)."),
 ("Bien utiliser ta pince", "MAX/MIN attrape les variations rapides : le pic de démarrage d'un moteur, la chute de tension d'une batterie au démarrage, un adaptateur qui s'écroule."),
 ("Bien utiliser ta pince", "Des pinces crocodiles qui se clipsent sur les pointes te libèrent les mains : utile pour les mesures longues."),
 ("Bien utiliser ta pince", "Touche les deux pointes ensemble en Ω avant une petite mesure : la valeur affichée (0,2 à 0,5 Ω) est la résistance des cordons, à soustraire."),
 ("Bien utiliser ta pince", "La gamme automatique est un peu lente : si la valeur saute, appuie sur RAN pour fixer une gamme."),
 ("Bien utiliser ta pince", "Ne mesure jamais en Ω, bip, diode ou condensateur sous tension : tu peux abîmer la pince et tu lis n'importe quoi."),
 ("Méthode de dépannage", "Va toujours du plus simple au plus compliqué : alimentation (prise, piles, adaptateur), puis câble, puis interrupteur, puis fusible, puis l'intérieur de l'appareil."),
 ("Méthode de dépannage", "Coupe en deux : dans un circuit en panne, mesure au milieu. Si c'est bon au milieu, la panne est après ; sinon, avant. Recommence. Tu trouves vite, même sur un long câble."),
 ("Méthode de dépannage", "Compare avec un appareil identique qui marche : c'est le moyen le plus sûr de savoir quelle valeur est normale."),
 ("Méthode de dépannage", "Prends une photo avant de débrancher des fils : tu sauras les remettre."),
 ("Méthode de dépannage", "Note tes mesures dans le carnet : en revenant dans un mois, tu sauras si une batterie ou un condensateur s'use."),
 ("Méthode de dépannage", "Une panne qui apparaît par temps humide ou froid : pense oxydation, condensation, ou sécurité thermique."),
 ("Méthode de dépannage", "Une panne intermittente : tords doucement câbles et connecteurs pendant la mesure. Le défaut apparaît souvent au mouvement."),
 ("Électricité de la maison", "Une prise de courant : le trou de droite est normalement la phase (en regardant la prise, terre en haut), mais ce n'est pas toujours respecté : vérifie au NCV."),
 ("Électricité de la maison", "Fils : marron, rouge ou noir = phase ; bleu = neutre ; vert-jaune = terre. Les anciennes installations ne respectent pas toujours ces couleurs."),
 ("Électricité de la maison", "Calibres courants : 2 A ou 10 A pour l'éclairage, 16 A pour les prises, 20 A pour le lave-linge et le four, 32 A pour la plaque de cuisson."),
 ("Électricité de la maison", "Une odeur de chaud ou un noircissement sur une prise ou une fiche = mauvais contact : à traiter tout de suite, c'est une cause d'incendie."),
 ("Électricité de la maison", "Le bouton TEST d'un interrupteur différentiel se teste une fois par mois : il doit couper. S'il ne coupe pas, il est à remplacer."),
 ("Calculs utiles", "Puissance (W) = tension (V) × courant (A). En 230 V : 1 A ≈ 230 W."),
 ("Calculs utiles", "Résistance d'un appareil chauffant : R = 230 × 230 ÷ P. 1 000 W → 53 Ω ; 2 000 W → 26 Ω ; 3 000 W → 18 Ω."),
 ("Calculs utiles", "Coût = puissance (kW) × heures × prix du kWh. Un radiateur de 2 000 W allumé 5 h consomme 10 kWh."),
 ("Calculs utiles", "Piles en série : les tensions s'additionnent. Piles en parallèle : la tension reste la même, l'autonomie s'additionne."),
 ("Piles et batteries", "Ne mélange jamais des piles neuves et usées, ni des marques différentes dans un même appareil."),
 ("Piles et batteries", "Une batterie de voiture qui descend sous 12 V et y reste s'abîme (sulfatation) : recharge-la vite."),
 ("Piles et batteries", "Un accu lithium qui gonfle, chauffe ou sent bizarre : ne le charge plus, sors-le dehors sur une surface non inflammable et dépose-le en déchetterie."),
 ("Piles et batteries", "Pour stocker un accu lithium longtemps, garde-le à moitié chargé (vers 3,8 V par élément)."),
 ("Noël et éclairage", "Les guirlandes d'extérieur meurent surtout par l'eau : protège les raccords avec de la gaine thermorétractable et oriente le boîtier à piles ouverture vers le bas."),
 ("Noël et éclairage", "Une LED en court-circuit éteint toute la guirlande à piles : c'est souvent celle qui a été écrasée ou tordue."),
 ("Noël et éclairage", "Pour une installation de façade, choisis du matériel IP65 ou plus plutôt qu'IP44."),
 ("Électronique", "Un condensateur bombé sur le dessus est mort, même s'il mesure encore : remplace-le par un modèle de même µF et de tension égale ou supérieure."),
 ("Électronique", "L'alcool isopropylique (pas l'alcool ménager) nettoie l'oxydation sur une carte sans l'abîmer."),
 ("Électronique", "Sur une carte, les repères de test portent souvent le nom de la tension : 3V3 = 3,3 V, 5V, 12V, GND = la masse (pointe noire)."),
 ("Sécurité", "Pour couper un circuit, coupe le disjoncteur, puis vérifie l'absence de tension à la pince sur le fil lui-même. Le disjoncteur peut être mal repéré."),
 ("Sécurité", "Ne travaille jamais seul sur le tableau électrique et prévient la maison avant de couper."),
]

OUTILS_INFO = {
 "kwh_defaut": 0.20,
}

CHANGELOG = [
 {"version": "1.0", "date": DATE, "texte": "Première version : présentation complète de la pince FS9030B (molette, boutons, bornes, écran), 11 mesures guidées pas à pas avec interprétation automatique du résultat (52 situations), 22 procédures de dépannage reliées aux mesures, carnet de mesures avec export, outils de calcul (loi d'Ohm, coût de consommation, résistance attendue, code couleurs des résistances), règles de sécurité, plus de 35 astuces, prénom personnalisé, mode jour/nuit, fonctionnement hors ligne."},
]


# ===========================================================================
# VERSION 1.1 — ajouts
# ===========================================================================
VERSION = "1.1"
DATE = "14/12/2026"

def _m(mid):
    return next(m for m in MESURES if m["id"] == mid)

APPAREIL["limites"] = [
    {"nom": "Pas de courant continu à la pince", "texte": "La mâchoire ne mesure que le courant ALTERNATIF (~). Impossible donc de mesurer directement le courant d'une batterie de voiture, d'un panneau solaire ou d'une batterie de vélo. Astuce de contournement : mesurer en mV la petite chute de tension aux bornes d'un fusible (dépannage « Batterie de voiture qui se vide »)."},
    {"nom": "Pas de vrai test d'isolement", "texte": "Un vrai contrôle d'isolement se fait à 500 V avec un mégohmmètre. Ta pince mesure en Ω avec une petite tension : elle repère les gros défauts (appareil franchement en fuite), pas les isolements fatigués."},
    {"nom": "Pas de mesure de la prise de terre", "texte": "La valeur de la terre de la maison (en Ω, à comparer aux 100 Ω maximum conseillés) se mesure avec un appareil spécial (telluromètre ou contrôleur d'installation). Ta pince vérifie seulement qu'une terre est présente (phase–terre ≈ 230 V) et la continuité de terre d'un appareil."},
    {"nom": "Pas de test des différentiels", "texte": "Le bon déclenchement d'un différentiel 30 mA (temps et courant de coupure) se contrôle avec un testeur dédié. Toi, tu peux appuyer sur son bouton TEST chaque mois."},
    {"nom": "Précision faible en milliampères", "texte": "La pince est conçue pour des ampères. Sous 0,1 A, prends les valeurs comme des indications (astuce des 10 tours de fil dans la mâchoire pour gagner en précision)."},
    {"nom": "Ne pas utiliser sur", "texte": "Le compteur et l'arrivée EDF, les lignes extérieures, l'intérieur d'un four à micro-ondes (haute tension mortelle même débranché), les circuits haute tension des voitures hybrides et électriques (câbles orange)."},
]

ASTUCES.extend([
 ("Électricité de la maison", "Fil pilote : c'est le fil noir (ou gris) des radiateurs électriques. Il reçoit les ordres du programmateur (confort, éco, hors-gel, arrêt). Il est sous tension : on le mesure, on ne le touche pas."),
 ("Électricité de la maison", "Va-et-vient : les deux fils qui relient les deux interrupteurs s'appellent les navettes. Une lampe qui ne marche que dans certaines positions = une navette coupée ou mal serrée."),
 ("Électricité de la maison", "Le contacteur heures creuses (au tableau) a souvent un petit sélecteur 0 / AUTO / 1. En position 1, le chauffe-eau chauffe tout de suite : pratique pour tester, mais remets AUTO après."),
 ("Électricité de la maison", "Un appareil à carcasse métallique (classe I, fiche avec terre) doit avoir moins de 1 Ω entre sa carcasse et la broche de terre de sa fiche. Sinon, il n'est plus protégé."),
 ("Électroménager", "Lave-linge qui ne vidange pas : avant de mesurer la pompe, nettoie le filtre (trappe en bas à l'avant). Une pièce ou un élastique y bloque souvent la turbine."),
 ("Électroménager", "Les sondes de four PT1000 font environ 1 100 Ω à température ambiante et montent quand elles chauffent. Une sonde à 0 ou OL fait afficher une erreur au four."),
 ("Piles et batteries", "Batterie de vélo électrique : sa tension pleine est plus haute que sa tension nominale. 36 V pleine = 42 V ; 48 V pleine = 54,6 V."),
 ("Piles et batteries", "Batterie lithium 12 V (LiFePO4) de camping : sa tension bouge très peu entre 90 % et 20 % (13,0 à 13,3 V). Elle ne chute qu'à la toute fin."),
 ("Voiture", "Recherche de consommation parasite : en mV, la petite chute de tension aux bornes d'un fusible trahit le circuit qui consomme, sans rien débrancher."),
 ("Voiture", "Ne mesure jamais les câbles ORANGE d'une voiture hybride ou électrique : c'est de la haute tension (200 à 800 V continu)."),
 ("Méthode de dépannage", "Un relais ou un contacteur qui « claque » mais n'alimente rien : la bobine est bonne, ce sont les contacts qui sont usés."),
 ("Chauffage", "Chaudière gaz à veilleuse qui s'éteint quand on lâche le bouton : c'est presque toujours le thermocouple, une pièce à quelques euros. Pour tout le reste du circuit gaz, appelle un chauffagiste."),
])

# --------------------------------------------------------------- nouvelles situations
_m("vdc")["contextes"].extend([
 {"id": "velo36", "nom": "Batterie de vélo / trottinette 36 V", "interp": "plages", "plages": [
   P(43, 99, "ko", "Trop haut : chargeur défaillant, débranche-le."), P(40, 43, "ok", "Batterie pleine (42 V maximum)."),
   P(36, 40, "ok", "Batterie à moitié ou plus."), P(33, 36, "attention", "Batterie faible : recharge-la."),
   P(30, 33, "attention", "Batterie presque vide : recharge-la tout de suite."),
   P(-99, 30, "ko", "Décharge profonde : le système de protection (BMS) a peut-être coupé. Essaie le chargeur d'origine ; si elle ne remonte pas, un élément est mort.")]},
 {"id": "velo48", "nom": "Batterie de vélo / trottinette 48 V", "interp": "plages", "plages": [
   P(55.5, 99, "ko", "Trop haut : chargeur défaillant."), P(52, 55.5, "ok", "Batterie pleine (54,6 V maximum)."),
   P(47, 52, "ok", "Batterie à moitié ou plus."), P(43, 47, "attention", "Batterie faible."),
   P(39, 43, "attention", "Batterie presque vide : recharge-la."), P(-99, 39, "ko", "Décharge profonde ou BMS en protection.")]},
 {"id": "lifepo4", "nom": "Batterie lithium 12 V LiFePO4 (camping, au repos)", "interp": "plages", "plages": [
   P(14.7, 99, "ko", "Surcharge : vérifie le chargeur ou le régulateur solaire (réglage « lithium »)."),
   P(13.4, 14.7, "ok", "Batterie pleine (ou en charge)."), P(13.1, 13.4, "ok", "Batterie entre 50 et 90 %."),
   P(12.9, 13.1, "attention", "Batterie entre 20 et 50 %."), P(12.0, 12.9, "attention", "Batterie presque vide : recharge-la."),
   P(-99, 12.0, "ko", "Batterie vide ou BMS en protection.")]},
 {"id": "solaire", "nom": "Panneau solaire, tension à vide (plein soleil)", "interp": "nominal", "calcul": "identite",
  "nominal_label": "Tension à vide Voc écrite sur l'étiquette (V)",
  "plages": [P(-999, 50, "ko", "Très bas : panneau à l'ombre, câble coupé, connecteur oxydé ou cellule abîmée."),
             P(50, 80, "attention", "Un peu bas : nuages, panneau sale, mal orienté ou chaud (la tension baisse quand il chauffe)."),
             P(80, 110, "ok", "Le panneau produit normalement."), P(110, 9999, "attention", "Plus haut que l'étiquette : vérifie la valeur saisie (ou panneaux en série).")],
  "astuce": "Débranche le panneau du régulateur, puis mesure entre ses deux connecteurs (MC4) en plein soleil."},
 {"id": "thermocouple", "nom": "Thermocouple de chaudière gaz (en mV, flamme allumée)", "interp": "plages", "plages": [
   P(0.020, 99, "ok", "Thermocouple bon (plus de 20 mV)."),
   P(0.010, 0.020, "attention", "Thermocouple faible : vérifie que la flamme de la veilleuse l'enveloppe bien (veilleuse encrassée ?), sinon il est à changer."),
   P(-99, 0.010, "ko", "Thermocouple mort : la vanne gaz se referme dès que tu lâches le bouton. Pièce à remplacer (universelle, quelques euros).")],
  "astuce": "Choisis « mV » dans l'unité. Thermocouple dévissé de la vanne, pointe rouge sur le bout central, noire sur le corps, veilleuse allumée (bouton maintenu). Si tu sens le gaz : arrête tout, aère, appelle un professionnel."},
 {"id": "fusible_mv", "nom": "Chute de tension sur un fusible (recherche de fuite, en mV)", "interp": "plages", "plages": [
   P(-99, 0.0002, "ok", "Aucun courant notable dans ce circuit : ce n'est pas lui qui vide la batterie."),
   P(0.0002, 0.002, "attention", "Un petit courant passe dans ce circuit : c'est un suspect (module qui ne s'endort pas, accessoire)."),
   P(0.002, 99, "ko", "Courant notable dans ce circuit : c'est très probablement lui qui vide la batterie.")],
  "astuce": "Unité « mV ». Voiture fermée et endormie (attends 20 à 30 min), pose les pointes sur les deux petites lamelles métalliques visibles sur le dessus de chaque fusible, sans le retirer. Plus la valeur est grande, plus le circuit consomme."},
 {"id": "driver_led", "nom": "Sortie d'un driver ou transformateur LED (12 V / 24 V)", "interp": "nominal", "calcul": "identite",
  "nominal_label": "Tension de sortie écrite sur le driver (V)",
  "plages": [P(-999, 85, "ko", "Sortie trop basse ou nulle : driver défaillant (ou en protection : débranche les LED et remesure)."),
             P(85, 95, "attention", "Un peu bas : driver fatigué ou trop chargé (puissance des LED supérieure à celle du driver ?)."),
             P(95, 110, "ok", "Driver correct."), P(110, 9999, "attention", "Trop haut : driver défaillant, risque pour les LED.")]},
])

_m("vac")["contextes"].extend([
 {"id": "sonnette", "nom": "Transformateur de sonnette / carillon (8 à 12 V AC)", "interp": "plages", "plages": [
   P(7, 15, "ok", "Le transformateur de sonnette fonctionne (8 ou 12 V selon le modèle)."),
   P(3, 7, "attention", "Tension faible : transformateur fatigué ou fil abîmé."),
   P(-99, 3, "ko", "Pas de tension : transformateur mort (souvent au tableau, petit module modulaire) ou son disjoncteur coupé."),
   P(15, 99, "attention", "Plus haut que prévu : vérifie que tu es bien sur le transformateur de sonnette.")]},
 {"id": "arrosage24", "nom": "Programmateur d'arrosage, sortie de zone (24 V AC)", "interp": "plages", "plages": [
   P(22, 32, "ok", "Le programmateur envoie bien du 24 V à cette zone : si la vanne ne s'ouvre pas, c'est la vanne (bobine) ou le fil."),
   P(15, 22, "attention", "Tension faible : transformateur du programmateur fatigué, ou plusieurs zones ouvertes en même temps."),
   P(-99, 15, "ko", "Pas de tension : la zone n'est pas commandée (programme, test manuel) ou la sortie du programmateur est morte.")],
  "astuce": "Lance la zone en manuel sur le programmateur, puis mesure entre la borne COM (commun) et la borne de la zone."},
 {"id": "commande_hc", "nom": "Bobine du contacteur heures creuses (A1–A2)", "interp": "plages", "plages": [
   P(200, 253, "ok", "Le compteur envoie bien l'ordre « heures creuses » : le contacteur doit coller (bruit de claquement, voyant)."),
   P(-99, 20, "attention", "Pas d'ordre en ce moment : normal pendant les heures pleines. Refais la mesure en heures creuses."),
   P(20, 200, "attention", "Tension anormale : mauvais contact sur le fil de commande.")],
  "astuce": "Disjoncteur du chauffe-eau sous tension, mesure sur les deux petites bornes A1 et A2 du contacteur. Intervention au tableau : capot en place autant que possible, une main dans la poche."},
])

_m("ohm")["contextes"].extend([
 {"id": "terre_app", "nom": "Continuité de terre d'un appareil (carcasse ↔ broche de terre)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : la carcasse n'est pas reliée à la terre. En cas de défaut, elle pourrait être sous tension : n'utilise plus l'appareil avant réparation (fil de terre débranché dans l'appareil ou dans la fiche)."}, "plages": [
   P(-99, 1, "ok", "La carcasse est bien reliée à la terre."), P(1, 2, "attention", "Liaison de terre médiocre : vérifie le serrage du fil de terre dans la fiche et dans l'appareil."),
   P(2, 9e12, "ko", "Liaison de terre défectueuse.")],
  "astuce": "Appareil débranché : pointe sur la broche de terre de la fiche (la partie femelle ronde des fiches françaises, ou les clips latéraux), l'autre sur une vis ou une partie métallique nue de la carcasse. Tords le cordon pendant la mesure."},
 {"id": "pt1000", "nom": "Sonde PT1000 (four, chaudière, pompe à chaleur)", "interp": "plages", "ol": OL_COUPE, "plages": [
   P(-99, 900, "ko", "Trop bas : sonde en court-circuit ou ce n'est pas une PT1000."),
   P(900, 1040, "attention", "Valeur d'une PT1000 vers −25 à +10 °C : normal seulement si la sonde est froide."),
   P(1040, 1125, "ok", "Valeur normale à température ambiante (environ 1 080 Ω à 20 °C). Elle doit monter quand tu la chauffes."),
   P(1125, 2000, "attention", "Valeur d'une sonde chaude (1 385 Ω à 100 °C, 1 758 Ω à 200 °C) : normal si le four ou l'eau est chaud, sinon sonde défaillante."),
   P(2000, 9e12, "ko", "Trop haut : sonde abîmée ou mauvais contact.")]},
 {"id": "pt500", "nom": "Sonde PT500 (certains fours)", "interp": "plages", "ol": OL_COUPE, "plages": [
   P(-99, 450, "ko", "Trop bas : sonde en court-circuit ou ce n'est pas une PT500."),
   P(450, 520, "attention", "Valeur d'une sonde froide : normal seulement sous 10 °C."),
   P(520, 565, "ok", "Valeur normale à température ambiante (environ 540 Ω à 20 °C)."),
   P(565, 1000, "attention", "Valeur d'une sonde chaude : normal si le four est chaud."), P(1000, 9e12, "ko", "Trop haut : sonde abîmée.")]},
 {"id": "electrovanne230", "nom": "Électrovanne 230 V (arrivée d'eau lave-linge, lave-vaisselle)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobine coupée, l'électrovanne est à remplacer (la machine ne prend plus l'eau)."}, "plages": [
   P(-99, 500, "ko", "Trop bas : bobine en court-circuit."), P(500, 2000, "attention", "Un peu bas : à comparer avec l'autre bobine si la vanne en a deux."),
   P(2000, 6000, "ok", "Bobine bonne (en général 3 à 5 kΩ)."), P(6000, 12000, "attention", "Un peu haut : contact douteux, nettoie les cosses."),
   P(12000, 9e12, "ko", "Bobine défectueuse.")]},
 {"id": "electrovanne24", "nom": "Électrovanne d'arrosage 24 V AC", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobine (solénoïde) coupée ou fil coupé entre le programmateur et la vanne."}, "plages": [
   P(-99, 10, "ko", "Trop bas : bobine en court-circuit (ou deux fils qui se touchent dans le regard)."),
   P(10, 15, "attention", "Un peu bas pour une électrovanne 24 V."), P(15, 70, "ok", "Bobine bonne (en général 20 à 60 Ω)."),
   P(70, 150, "attention", "Un peu haut : connexion oxydée dans le regard (refais les raccords avec des connecteurs étanches à gel)."),
   P(150, 9e12, "ko", "Bobine ou câble défectueux.")],
  "astuce": "Mesure d'abord au programmateur (entre COM et la borne de zone, câbles débranchés) : tu testes d'un coup la bobine ET le câble. Si c'est mauvais, remesure directement sur la vanne dans le regard."},
 {"id": "pompe_vidange", "nom": "Pompe de vidange (lave-linge, lave-vaisselle)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobinage de la pompe coupé, elle est à remplacer."}, "plages": [
   P(-99, 50, "ko", "Trop bas : bobinage en court-circuit."), P(50, 100, "attention", "Un peu bas pour une pompe de vidange."),
   P(100, 300, "ok", "Bobinage bon (en général 150 à 250 Ω). Si elle ne tourne pas, vérifie que sa turbine n'est pas bloquée (filtre)."),
   P(300, 9e12, "attention", "Valeur haute : contact douteux sur les cosses.")]},
 {"id": "relais", "nom": "Bobine de relais ou de contacteur", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobine coupée, le relais ne collera plus."}, "plages": [
   P(-99, 5, "ko", "Trop bas : bobine en court-circuit."),
   P(5, 30000, "ok", "Valeur plausible (12 V : 50 à 400 Ω environ ; 230 V : quelques kΩ). Si le relais claque mais n'alimente rien, ce sont ses contacts qui sont usés (teste-les en continuité)."),
   P(30000, 9e12, "attention", "Valeur très haute : bobine abîmée ou mauvais contact.")]},
 {"id": "transfo", "nom": "Enroulement de transformateur", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : enroulement coupé. Beaucoup de petits transformateurs ont un fusible thermique caché sous l'isolant du primaire : c'est souvent lui."}, "plages": [
   P(-99, 0.05, "attention", "Presque 0 : normal pour le secondaire d'un gros transformateur basse tension, suspect pour un primaire (court-circuit)."),
   P(0.05, 5000, "ok", "Enroulement continu. Repère : le primaire (côté 230 V) a la plus grande résistance, le secondaire la plus petite."),
   P(5000, 9e12, "attention", "Valeur très haute pour un transformateur : enroulement abîmé ou très petit transformateur.")],
  "astuce": "Vérifie aussi l'isolement : entre primaire et secondaire, et entre chaque enroulement et la carcasse, tu dois lire OL."},
 {"id": "injecteur", "nom": "Injecteur de voiture (essence ou diesel électrique)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : bobine de l'injecteur coupée."}, "plages": [
   P(-99, 1.5, "ko", "Trop bas : bobine en court-circuit (sauf injecteur piézo de diesel récent : ne se teste pas comme ça)."),
   P(1.5, 5, "ok", "Injecteur basse impédance (2 à 5 Ω) : bon. Compare avec les autres injecteurs du moteur : écart de moins de 0,5 Ω."),
   P(5, 11, "attention", "Valeur intermédiaire : compare avec les autres injecteurs."),
   P(11, 18, "ok", "Injecteur haute impédance (12 à 17 Ω) : bon. Compare avec les autres : écart de moins de 1 Ω."),
   P(18, 9e12, "attention", "Valeur haute : connecteur oxydé ou bobine fatiguée.")]},
 {"id": "bobine_prim", "nom": "Bobine d'allumage : primaire", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : primaire coupé, la bobine est morte."}, "plages": [
   P(-99, 0.2, "ko", "Trop bas : primaire en court-circuit (pense à soustraire la résistance des cordons)."),
   P(0.2, 2, "ok", "Primaire bon (en général 0,3 à 1,5 Ω)."), P(2, 9e12, "attention", "Valeur haute pour un primaire : vérifie le brochage.")]},
 {"id": "bobine_sec", "nom": "Bobine d'allumage : secondaire (haute tension)", "interp": "plages", "ol": {"niveau": "ko", "texte": "OL : secondaire coupé, la bobine est morte."}, "plages": [
   P(-99, 3000, "attention", "Valeur basse : vérifie que tu mesures bien entre la sortie haute tension et la masse ou le + selon le modèle."),
   P(3000, 20000, "ok", "Secondaire bon (en général 6 à 15 kΩ)."), P(20000, 9e12, "ko", "Secondaire abîmé.")]},
 {"id": "sonde_auto", "nom": "Sonde de température moteur (voiture, moteur froid)", "interp": "plages", "ol": OL_COUPE, "plages": [
   P(-99, 100, "ko", "Trop bas moteur froid : sonde en court-circuit (le ventilateur tourne en permanence, jauge au maximum)."),
   P(100, 1000, "attention", "Valeur d'un moteur chaud (environ 200 à 400 Ω à 80–90 °C) : normal si le moteur a tourné."),
   P(1000, 6000, "ok", "Valeur normale moteur froid (environ 2 à 3 kΩ à 20 °C). Elle doit baisser quand le moteur chauffe."),
   P(6000, 9e12, "attention", "Valeur haute : moteur très froid, ou sonde/connecteur défaillant.")]},
])

_m("bip")["contextes"].extend([
 {"id": "thermo_ambiance_on", "nom": "Contact de thermostat d'ambiance EN DEMANDE de chauffe", "interp": "choix", "choix": [
   {"label": "Ça bipe", "niveau": "ok", "texte": "Le thermostat ferme bien son contact : il demande la chauffe. Si la chaudière ne démarre pas, la panne est côté chaudière ou dans le câble."},
   {"label": "Pas de bip", "niveau": "ko", "texte": "Le thermostat ne ferme pas : piles du thermostat, réglage, ou thermostat défaillant. Pour un thermostat sans fil, vérifie le récepteur près de la chaudière."}]},
 {"id": "thermo_ambiance_off", "nom": "Contact de thermostat d'ambiance HORS demande (consigne basse)", "interp": "choix", "choix": [
   {"label": "Pas de bip", "niveau": "ok", "texte": "Le contact s'ouvre bien quand il n'y a pas besoin de chauffer."},
   {"label": "Ça bipe", "niveau": "ko", "texte": "Contact collé : la chaudière chauffe en permanence. Thermostat à remplacer."}]},
 {"id": "filament", "nom": "Filament (tube néon, ampoule halogène ou à incandescence)", "interp": "choix", "choix": [
   {"label": "Ça bipe", "niveau": "ok", "texte": "Le filament est intact."},
   {"label": "Pas de bip", "niveau": "ko", "texte": "Filament coupé : ampoule ou tube grillé."}]},
 {"id": "starter", "nom": "Starter de tube néon (au repos)", "interp": "choix", "choix": [
   {"label": "Pas de bip", "niveau": "ok", "texte": "Normal : un starter est ouvert au repos. S'il est noirci, change-le quand même (quelques euros)."},
   {"label": "Ça bipe", "niveau": "ko", "texte": "Starter collé : le tube reste rougeoyant aux extrémités sans s'allumer. Change le starter."}]},
 {"id": "fin_course", "nom": "Fin de course de volet roulant (moteur débranché)", "interp": "choix", "choix": [
   {"label": "Ça bipe dans un sens et pas dans l'autre", "niveau": "ok", "texte": "Normal si le volet est en butée (tout en haut ou tout en bas) : la fin de course de ce sens est ouverte."},
   {"label": "Pas de bip dans les deux sens, volet à mi-course", "niveau": "ko", "texte": "Le moteur est en sécurité thermique (attends 30 min qu'il refroidisse) ou il est grillé."},
   {"label": "Ça bipe dans les deux sens", "niveau": "ok", "texte": "Les deux sens sont libres : si le volet ne bouge pas, cherche du côté de l'inverseur ou du condensateur."}]},
 {"id": "ethernet", "nom": "Fil d'un câble réseau (Ethernet) ou d'antenne", "interp": "choix", "choix": [
   {"label": "Ça bipe sur le bon fil, et seulement lui", "niveau": "ok", "texte": "Le fil est bon et bien placé."},
   {"label": "Pas de bip", "niveau": "ko", "texte": "Fil coupé ou mal serti : recoupe la prise et resertis-la."},
   {"label": "Ça bipe sur plusieurs fils à la fois", "niveau": "ko", "texte": "Court-circuit entre fils : prise mal sertie ou câble écrasé (et sur un câble d'antenne : âme qui touche la tresse)."}]},
])

MESURES.insert(3, {
  "id": "pilote", "titre": "Fil pilote des radiateurs électriques", "icone": "🌡️⚡",
  "molette": "V≂ : mesure en AC, puis refais en DC (SEL)", "cordons": "Noir sur COM, rouge sur VΩHz",
  "unite": "", "saisie": "choix",
  "etapes": [
    "Le fil pilote est sous tension : ne le touche pas, tu ne fais que mesurer.",
    "Repère le fil pilote : fil noir (parfois gris) du radiateur, ou borne marquée « FP » / « pilote » sur le programmateur ou la boîte de raccordement.",
    "Pointe noire sur le NEUTRE (fil bleu), pointe rouge sur le fil pilote.",
    "Molette sur V≂, SEL sur AC : note la valeur.",
    "SEL sur DC : note la valeur et son signe (+ ou −). Garde bien le noir sur le neutre, sinon le signe s'inverse.",
    "Compare avec ce que le programmateur est censé envoyer à ce moment-là."],
  "astuces": [
    "L'ordre est codé par la forme du signal : rien = confort, alternance complète = éco, demi-alternance négative = hors-gel, demi-alternance positive = arrêt (délestage).",
    "En mode « confort −1 °C » et « confort −2 °C », le fil pilote envoie le 230 V seulement 3 ou 7 secondes toutes les 5 minutes : utilise MAX/MIN pour l'attraper.",
    "Si le radiateur ignore les ordres alors qu'ils arrivent bien, vérifie qu'il est réglé sur « programme » / « auto » et non sur confort fixe."],
  "contextes": [
   {"id": "ordre", "nom": "Lire l'ordre reçu par le radiateur", "interp": "choix", "choix": [
     {"label": "≈ 0 V en AC et en DC", "niveau": "ok", "texte": "Ordre CONFORT (aucun signal). Si le programmateur devait envoyer autre chose, le fil pilote est peut-être coupé ou débranché."},
     {"label": "≈ 230 V en AC, ≈ 0 V en DC", "niveau": "ok", "texte": "Ordre ÉCO (alternance complète) : le radiateur baisse de 3 à 4 °C."},
     {"label": "Environ −100 V en DC", "niveau": "ok", "texte": "Ordre HORS-GEL (demi-alternance négative) : le radiateur maintient environ 7 °C."},
     {"label": "Environ +100 V en DC", "niveau": "ok", "texte": "Ordre ARRÊT / délestage (demi-alternance positive) : le radiateur ne chauffe pas."},
     {"label": "Le 230 V apparaît quelques secondes toutes les 5 minutes", "niveau": "ok", "texte": "Ordre CONFORT −1 °C (3 secondes) ou CONFORT −2 °C (7 secondes)."},
     {"label": "Une valeur bizarre qui ne correspond à rien", "niveau": "attention", "texte": "Signal douteux : diode du programmateur abîmée, fil pilote mal raccordé ou mélangé avec un autre circuit. Vérifie le raccordement (disjoncteur coupé)."}]}]})

# --------------------------------------------------------------- nouveaux dépannages
for d in DEPANNAGES:
    if d["id"] == "voiture":
        d["etapes"][-1] = E("Batterie qui se vide la nuit : voir le dépannage « Batterie de voiture qui se vide (fuite de courant) », avec la méthode des fusibles en mV.")

DEPANNAGES.extend([
 {"id": "fil_pilote", "cat": "Chauffage", "titre": "Radiateur électrique qui n'obéit pas au programmateur (fil pilote)", "etapes": [
   E("Vérifie le réglage du radiateur : il doit être sur « programme » / « auto », pas sur confort fixe."),
   E("Lis l'ordre qui arrive au radiateur par le fil pilote.", "pilote", "ordre"),
   E("Rien n'arrive alors que le programmateur envoie un ordre : mesure à la sortie du programmateur. S'il sort bien, le fil est coupé entre les deux ; s'il ne sort rien, c'est le programmateur.", "pilote", "ordre"),
   E("L'ordre arrive bien et le radiateur l'ignore : électronique du radiateur. Vérifie que le radiateur chauffe en mode confort fixe en mesurant son courant.", "amp", "appareil")]},
 {"id": "chaudiere_thermostat", "cat": "Chauffage", "titre": "La chaudière ne se déclenche pas (thermostat d'ambiance)", "etapes": [
   E("Change les piles du thermostat et monte la consigne bien au-dessus de la température de la pièce."),
   E("Thermostat filaire : coupe l'alimentation de la chaudière, débranche les deux fils du thermostat à la chaudière et teste le contact en demande de chauffe.", "bip", "thermo_ambiance_on"),
   E("Puis consigne au minimum : le contact doit s'ouvrir.", "bip", "thermo_ambiance_off"),
   E("Le thermostat est bon : relie provisoirement les deux bornes thermostat de la chaudière avec un petit fil (pont). Si la chaudière démarre, c'est le câble ; sinon, c'est la chaudière (appelle un chauffagiste)."),
   E("Thermostat sans fil : vérifie que le récepteur près de la chaudière est alimenté et que son voyant suit les demandes.", "vac", "pn")]},
 {"id": "thermocouple", "cat": "Chauffage", "titre": "La veilleuse de la chaudière gaz s'éteint quand on lâche le bouton", "etapes": [
   E("Sécurité : si tu sens le gaz, n'allume rien, aère, ferme le robinet gaz et appelle un professionnel. Cette procédure ne concerne que les vieilles chaudières et chauffe-eau à veilleuse."),
   E("Regarde la flamme de la veilleuse : elle doit être bleue et bien envelopper le bout du thermocouple. Une flamme jaune ou faible = veilleuse encrassée (chauffagiste)."),
   E("Mesure la tension du thermocouple flamme allumée.", "vdc", "thermocouple"),
   E("Thermocouple faible ou mort : il se remplace (modèle universel de la bonne longueur, quelques euros). Serre-le à la main puis un quart de tour, sans forcer."),
   E("Thermocouple bon mais la veilleuse s'éteint toujours : c'est l'aimant de la vanne gaz, à faire remplacer par un professionnel.")]},
 {"id": "volet", "cat": "Maison", "titre": "Volet roulant électrique bloqué", "etapes": [
   E("Écoute : un claquement ou un bourdonnement = le moteur reçoit du courant ; rien du tout = alimentation ou commande. Si le volet a beaucoup fonctionné, attends 30 min (sécurité thermique du moteur)."),
   E("Coupe le disjoncteur, démonte l'interrupteur. Remets le courant et mesure entre le neutre (bleu) et chaque sortie (montée, descente) en appuyant sur l'inverseur.", "vac", "pn"),
   E("Le courant arrive mais rien ne bouge : coupe, débranche le moteur et teste chaque sens. Le moteur a 4 fils : bleu = commun, noir et marron = montée et descente, vert-jaune = terre.", "bip", "fin_course"),
   E("Mesure les bobinages : bleu–noir et bleu–marron doivent être proches ; noir–marron = leur somme.", "ohm", "moteur"),
   E("Le moteur ronronne sans tourner : son condensateur (souvent dans la tête du moteur) est en cause.", "capa", "moteur_c"),
   E("Volet sur télécommande radio : vérifie les piles de la télécommande et refais l'appairage avant de démonter.", "vdc", "cr2032")]},
 {"id": "sonnette", "cat": "Maison", "titre": "Sonnette ou carillon muet", "etapes": [
   E("Sonnette sans fil : piles du bouton et du carillon.", "vdc", "aa"),
   E("Sonnette filaire : mesure la sortie du transformateur de sonnette (petit module au tableau).", "vac", "sonnette"),
   E("Tension présente : démonte le bouton (disjoncteur coupé si tu doutes), teste-le en continuité appuyé et relâché.", "bip", "inter_on"),
   E("Relie les deux fils du bouton : si le carillon sonne, c'est le bouton ; sinon, mesure la tension arrivant au carillon et teste le câble.", "bip", "cable_bip")]},
 {"id": "heures_creuses", "cat": "Maison", "titre": "Chauffe-eau et heures creuses : il ne chauffe jamais (ou en permanence)", "etapes": [
   E("Repère au tableau le contacteur heures creuses (module avec un sélecteur 0 / AUTO / 1)."),
   E("Sélecteur sur 1 (marche forcée) : mesure le courant du chauffe-eau. S'il chauffe, le chauffe-eau est bon, le problème est dans la commande heures creuses.", "amp", "appareil"),
   E("En heures creuses, vérifie que le compteur envoie bien l'ordre au contacteur.", "vac", "commande_hc"),
   E("L'ordre arrive mais le contacteur ne colle pas : bobine du contacteur.", "ohm", "relais"),
   E("Il chauffe en permanence : sélecteur resté sur 1, ou contacteur collé. Remets sur AUTO."),
   E("Avec un compteur Linky, l'heure des heures creuses peut avoir changé : vérifie sur ton espace client.")]},
 {"id": "terre_appareil", "cat": "Installation électrique", "titre": "Vérifier qu'un appareil métallique est bien relié à la terre", "etapes": [
   E("Concerne les appareils à fiche avec terre et carcasse métallique (lave-linge, four, radiateur, frigo, outils)."),
   E("Débranche l'appareil et mesure la continuité de terre.", "ohm", "terre_app"),
   E("Vérifie aussi l'isolement entre les broches et la carcasse.", "ohm", "isolement"),
   E("Côté prise, vérifie que la terre arrive.", "vac", "pt")]},
 {"id": "va_et_vient", "cat": "Installation électrique", "titre": "Va-et-vient : la lampe ne marche que dans certaines positions", "etapes": [
   E("Note les combinaisons : quelles positions des deux interrupteurs allument, lesquelles non. Si une seule navette est coupée, la lampe ne s'allume que dans les combinaisons qui passent par l'autre."),
   E("Coupe le disjoncteur de l'éclairage et vérifie l'absence de tension.", "ncv", "absence"),
   E("Démonte les deux interrupteurs. Chacun a 3 bornes : le commun (souvent marqué L ou d'une couleur différente) et les 2 navettes."),
   E("À un interrupteur, relie les deux fils de navette ensemble ; à l'autre, cherche le couple de fils qui bipe. Puis teste chaque navette seule (en la reliant à un fil de terre au premier interrupteur).", "bip", "cable_bip"),
   E("Navettes bonnes : teste chaque interrupteur, le commun doit biper avec une navette dans une position, avec l'autre dans l'autre position.", "bip", "inter_on"),
   E("Remonte en respectant : phase sur le commun du premier, lampe sur le commun du second, navettes entre les deux.")]},
 {"id": "lave_linge", "cat": "Électroménager", "titre": "Lave-linge ou lave-vaisselle : ne vidange pas, ne prend pas l'eau, porte bloquée", "etapes": [
   E("Ne vidange pas : nettoie d'abord le filtre (trappe en bas à l'avant, prévois une serpillière)."),
   E("Toujours rien : machine débranchée, mesure la pompe de vidange.", "ohm", "pompe_vidange"),
   E("Ne prend pas l'eau : robinet ouvert, tuyau non plié, filtre de l'électrovanne propre (petite grille au raccord du tuyau). Puis mesure l'électrovanne.", "ohm", "electrovanne230"),
   E("Ne chauffe pas (linge froid, cycle très long) : mesure la résistance de chauffe (à l'arrière ou à l'avant sous la cuve).", "ohm", "chauffe"),
   E("Le différentiel saute au chauffage : isolement de la résistance.", "ohm", "isolement"),
   E("Porte bloquée : attends 2 à 3 minutes après la fin du cycle (sécurité). Si elle reste bloquée, vérifie qu'il ne reste pas d'eau (vidange) avant d'accuser la sécurité de porte.")]},
 {"id": "four", "cat": "Électroménager", "titre": "Four qui chauffe mal ou affiche une erreur", "etapes": [
   E("Mesure la vraie température dans le four (sonde K posée au centre sur la grille, porte fermée sur le fil) et compare avec la consigne.", "temp", "radiateur"),
   E("Four débranché et froid : mesure chaque résistance (voûte en haut, sole sous le fond, circulaire derrière le ventilateur).", "ohm", "chauffe"),
   E("Mesure la sonde de température (souvent en haut au fond).", "ohm", "pt1000"),
   E("Certains fours ont une sonde PT500.", "ohm", "pt500"),
   E("Le four ne chauffe plus du tout : sécurité thermique (petit disque à 2 cosses à l'arrière).", "bip", "thermostat"),
   E("Le différentiel saute : isolement des résistances.", "ohm", "isolement")]},
 {"id": "led_ampoule", "cat": "Noël et éclairage", "titre": "Spots ou rubans LED qui clignotent ou ne s'allument plus", "etapes": [
   E("Spots 230 V (GU10, E27) : échange avec un spot qui marche pour savoir si c'est l'ampoule ou le support."),
   E("Spots ou ruban 12 / 24 V : mesure la sortie du driver ou du transformateur.", "vdc", "driver_led"),
   E("Vérifie l'arrivée 230 V au driver.", "vac", "pn"),
   E("LED qui reste faiblement allumée ou clignote éteinte : tension fantôme ou interrupteur sur le neutre.", "loz", "fantome"),
   E("Ruban LED dont une partie est éteinte : la panne est à la coupure entre la dernière partie allumée et la première éteinte (soudure, connecteur clipsé)."),
   E("Vérifie que la puissance totale des LED ne dépasse pas 80 % de celle du driver.")]},
 {"id": "neon", "cat": "Noël et éclairage", "titre": "Tube néon (fluorescent) qui ne s'allume pas ou clignote", "etapes": [
   E("Tube noirci aux extrémités ou qui clignote : commence par changer le starter (quelques euros)."),
   E("Hors tension, teste les filaments du tube : chaque extrémité a 2 broches, elles doivent biper entre elles.", "bip", "filament"),
   E("Teste le starter.", "bip", "starter"),
   E("Vérifie l'arrivée du 230 V au luminaire.", "vac", "pn"),
   E("Tube et starter bons : c'est le ballast. Pense à remplacer par un tube LED (avec le starter LED fourni) : plus économique et plus fiable.")]},
 {"id": "vmc", "cat": "Maison", "titre": "VMC qui ne tourne plus ou fait du bruit", "etapes": [
   E("Vérifie le disjoncteur de la VMC et la tension qui arrive au caisson.", "vac", "pn"),
   E("Mesure le courant du moteur : une VMC consomme peu (0,1 à 0,5 A).", "amp", "appareil"),
   E("Moteur qui ronronne ou démarre mal : condensateur.", "capa", "moteur_c"),
   E("Moteur muet : bobinages, VMC débranchée.", "ohm", "moteur"),
   E("Bruit : nettoie les pales (poussière grasse) et vérifie que la turbine tourne librement à la main.")]},
 {"id": "arrosage", "cat": "Piscine et spa", "titre": "Arrosage automatique : une zone ne s'ouvre pas", "etapes": [
   E("Lance la zone en manuel au programmateur et mesure sa sortie 24 V.", "vac", "arrosage24"),
   E("La tension sort : programmateur hors tension, mesure la bobine et le câble depuis le programmateur.", "ohm", "electrovanne24"),
   E("Mauvais depuis le programmateur : mesure directement sur la vanne dans le regard. Bonne sur la vanne = câble ou raccord abîmé.", "ohm", "electrovanne24"),
   E("Bobine bonne mais la vanne ne s'ouvre pas : membrane ou petit trou de la vanne bouché (démontage et nettoyage), ou ouverture manuelle (vis de purge) mal refermée."),
   E("Toutes les zones mortes : transformateur du programmateur.", "vac", "arrosage24")]},
 {"id": "velo", "cat": "Piles et batteries", "titre": "Vélo ou trottinette électrique : batterie suspecte", "etapes": [
   E("Mesure la batterie juste après la charge complète (36 V).", "vdc", "velo36"),
   E("Ou si elle est en 48 V.", "vdc", "velo48"),
   E("Mesure la sortie du chargeur : à vide, il doit donner un peu plus que la tension pleine (environ 42 V pour du 36 V, 54,6 V pour du 48 V)."),
   E("Batterie pleine au repos mais qui coupe en montée : un élément est faible, la tension s'écroule en charge. Mesure en roulant (MAX/MIN, mode MIN) avec un ami qui tient la pince, ou fais tester la batterie."),
   E("Nettoie les contacts entre la batterie et le cadre (souvent oxydés).")]},
 {"id": "camping", "cat": "Piles et batteries", "titre": "Batterie 12 V de camping / installation solaire", "etapes": [
   E("Batterie plomb ou AGM au repos.", "vdc", "auto_repos"),
   E("Batterie lithium LiFePO4.", "vdc", "lifepo4"),
   E("Panneau solaire, tension à vide en plein soleil.", "vdc", "solaire"),
   E("Panneau rebranché, mesure aux bornes de la batterie en plein soleil : elle doit monter (13,5 à 14,6 V en charge). Sinon, régulateur en cause (vérifie son réglage : plomb, AGM ou lithium)."),
   E("Ta pince ne mesure pas le courant continu : pour le courant de charge, regarde l'écran du régulateur ou utilise un petit wattmètre DC.")]},
 {"id": "fuite_voiture", "cat": "Voiture", "titre": "Batterie de voiture qui se vide (fuite de courant)", "etapes": [
   E("Recharge la batterie, puis mesure-la au repos le soir et le lendemain matin. Une baisse de plus de 0,1 à 0,2 V en une nuit révèle une fuite.", "vdc", "auto_repos"),
   E("Ta pince ne mesure pas le courant continu : on utilise la méthode des fusibles. Ferme la voiture et laisse-la s'endormir 20 à 30 minutes (vitre ouverte pour accéder à la boîte à fusibles si besoin, mais capot/portes fermés au verrouillage)."),
   E("Mesure en mV la chute de tension sur chaque fusible, sans les retirer.", "vdc", "fusible_mv"),
   E("Le fusible qui montre une valeur nettement plus forte que les autres désigne le circuit qui consomme : plafonnier, coffre, autoradio, alarme, attelage, accessoire ajouté."),
   E("Pour connaître la consommation exacte en milliampères, il faut un ampèremètre DC ou une pince AC/DC : la tienne ne mesure que l'alternatif. Une voiture endormie consomme normalement moins de 50 mA.")]},
 {"id": "moteur_voiture", "cat": "Voiture", "titre": "Moteur de voiture : injecteur, bobine, sonde", "etapes": [
   E("Moteur arrêté, contact coupé. Débranche le connecteur de l'injecteur et mesure sa bobine ; fais-le pour tous et compare.", "ohm", "injecteur"),
   E("Bobine d'allumage (moteur essence) : primaire.", "ohm", "bobine_prim"),
   E("Bobine d'allumage : secondaire.", "ohm", "bobine_sec"),
   E("Sonde de température moteur (ventilateur qui ne s'arrête plus, jauge folle, démarrage difficile à froid).", "ohm", "sonde_auto"),
   E("Relais (pompe à essence, ventilateur…) : bobine.", "ohm", "relais"),
   E("Jamais de mesure sur les câbles orange d'une hybride ou d'une électrique.")]},
 {"id": "relais_contacteur", "cat": "Électronique", "titre": "Relais ou contacteur qui ne colle pas (ou n'alimente rien)", "etapes": [
   E("Mesure la tension qui arrive sur la bobine quand elle devrait être commandée (AC ou DC selon le modèle, écrite sur le relais).", "vdc", "adapt"),
   E("Hors tension, mesure la bobine.", "ohm", "relais"),
   E("Il claque mais n'alimente rien : teste les contacts, relais collé (alimente la bobine avec sa tension) et relais au repos.", "bip", "inter_on"),
   E("Au repos, les contacts « travail » (NO) ne doivent pas biper.", "bip", "inter_off")]},
 {"id": "transfo", "cat": "Électronique", "titre": "Transformateur (halogènes, jouet, ancien appareil) qui ne sort plus rien", "etapes": [
   E("Branché, mesure la sortie (AC pour un transformateur classique).", "vac", "trafo12"),
   E("Rien : débranche et mesure le primaire (côté 230 V) et le secondaire.", "ohm", "transfo"),
   E("Primaire OL : souvent le fusible thermique caché sous le ruban isolant du primaire. Il se remplace, mais ça montre une surcharge : vérifie la puissance branchée."),
   E("Contrôle l'isolement primaire ↔ secondaire (doit être OL).", "ohm", "isolement")]},
 {"id": "reseau", "cat": "Électronique", "titre": "Câble réseau (Ethernet) ou d'antenne TV défectueux", "etapes": [
   E("Ethernet : à un bout, relie les fils 1 et 2 (avec une épingle ou un bout de fil dans la prise), et cherche à l'autre bout le couple qui bipe. Fais de même pour 3-6, 4-5 et 7-8.", "bip", "ethernet"),
   E("Vérifie l'ordre des couleurs dans les deux prises (norme T568B la plus courante : blanc-orange, orange, blanc-vert, bleu, blanc-bleu, vert, blanc-marron, marron)."),
   E("Câble d'antenne : l'âme centrale doit biper d'un bout à l'autre, la tresse aussi, et l'âme ne doit PAS biper avec la tresse.", "bip", "ethernet"),
   E("Recoupe et refais la prise au moindre doute : c'est la cause numéro 1.")]},
])

CHANGELOG.append({"version": "1.1", "date": DATE, "texte": "Grosse extension : nouvelle mesure « fil pilote » des radiateurs électriques ; 29 nouvelles situations (batteries de vélo 36/48 V, lithium 12 V, panneau solaire, thermocouple de chaudière, recherche de fuite de batterie par les fusibles en mV, driver LED, transformateur de sonnette, arrosage 24 V, contacteur heures creuses, continuité de terre d'un appareil, sondes PT1000/PT500, électrovannes, pompe de vidange, relais, transformateurs, injecteurs, bobine d'allumage, sonde moteur, thermostat d'ambiance, filaments et starters, fins de course de volet, câbles réseau et antenne) ; 21 nouveaux dépannages (fil pilote, chaudière, veilleuse gaz, volet roulant, sonnette, heures creuses, terre d'un appareil, va-et-vient, lave-linge, four, LED, néon, VMC, arrosage, vélo électrique, camping/solaire, fuite de batterie de voiture, moteur de voiture, relais, transformateur, réseau) ; nouvelle rubrique « Ce que ta pince ne sait pas faire » ; nouvelles astuces."})
