#!/usr/bin/env python3
"""Met une séance HORS LIGNE (préfixe « _ ») ou EN LIGNE, et gère son STATUT
d'affichage dans le tableau d'accueil (« à relire », « en construction »…).

    python3 seance-onoff.py 2 off "à relire"        # hors ligne + étiquette
    python3 seance-onoff.py 3 off                    # hors ligne ; « en construction » si aucune étiquette
    python3 seance-onoff.py 2 on                     # remet en ligne ET efface l'étiquette
    python3 seance-onoff.py 2 on --garder-statut     # remet en ligne, garde l'étiquette (vue prof du deploy)
    python3 seance-onoff.py 2 statut "à relire"      # change juste l'étiquette
    python3 seance-onoff.py 2 statut prête           # efface l'étiquette (redevient « en ligne »)
    python3 seance-onoff.py recap off                # séance récapitulative (non numérotée) : off / on
    python3 seance-onoff.py recap-s1-s4 on           # sa page « Récap S1–S4 », publiée en fin de séance
    python3 seance-onoff.py recap-s9-s10 on          # sa page « Récap S9–S10 »
    python3 seance-onoff.py recap-globale on         # sa page « Récap globale » (trois séries mélangées)

Le dossier des slides (slides/seanceNN <-> slides/_seanceNN) suit le même interrupteur :
une séance hors ligne n'est ni dans le livre ni dans /slides (visible seulement dans /prof/slides).
La remédiation de la séance (slides/remed_* dont le sous-titre contient « (séance N) ») le suit
aussi (remed_X <-> _remed_X), ainsi que les lignes balisées de slides/remed_accueil/*.qmd :
  « texte <!--si-NN--> »     visible seulement quand la séance NN est en ligne ;
  « texte <!--sinon-NN--> »  visible seulement quand elle est hors ligne.
Une ligne masquée est mise en commentaire : « <!--si-NN texte --> ».

L'étiquette est stockée dans _seances-statut.yml. Une séance remise en ligne est prête : `on`
efface donc son étiquette, sauf avec --garder-statut (utilisé par deploy.sh pour la vue prof,
qui active toutes les séances en préparation sans perdre leur étiquette).
À lancer depuis la racine, puis quarto render (rendu complet) ou ./deploy.sh.
"""
import os, re, sys

STATUT_FILE = "_seances-statut.yml"
CLEAR = {"", "prête", "prete", "prêt", "-", "none", "en ligne"}

def read_statut():
    d = {}
    if os.path.exists(STATUT_FILE):
        for line in open(STATUT_FILE, encoding="utf-8"):
            if line.strip().startswith("#"):
                continue
            m = re.match(r"\s*(\d+)\s*:\s*(.+?)\s*$", line)
            if m:
                d[int(m.group(1))] = m.group(2).strip().strip('"').strip("'")
    return d

def write_statut(d):
    head = ("# Statut des séances EN PRÉPARATION (num: étiquette). Séance absente = prête.\n"
            "# Géré par seance-onoff.py.\n")
    open(STATUT_FILE, "w", encoding="utf-8").write(head + "".join(f"{n}: {d[n]}\n" for n in sorted(d)))

def set_statut(num, label):
    d = read_statut()
    if label is None or label.strip().lower() in CLEAR:
        d.pop(num, None); print(f"statut : séance {num} → prête (étiquette retirée)")
    else:
        d[num] = label.strip(); print(f"statut : séance {num} → « {label.strip()} »")
    write_statut(d)

GARDER = "--garder-statut" in sys.argv
args = [a for a in sys.argv[1:] if a != "--garder-statut"]
if len(args) < 2 or args[1] not in ("off", "on", "statut"):
    sys.exit('Usage : python3 seance-onoff.py <numéro> <on|off|statut> [étiquette] [--garder-statut]')
# Pages de la séance récapitulative, publiées à part : fichier X.qmd <-> _X.qmd + ligne de _quarto.yml
RECAP_PAGES = {"recap-s1-s4": ("s1-s4", "#OFFR14# ", "Récap S1–S4"),
               "recap-s9-s10": ("s9-s10", "#OFFR910# ", "Récap S9–S10"),
               "recap-globale": ("globale", "#OFFRG# ", "Récap globale")}
if args[0] in RECAP_PAGES:
    nom, MARK, label = RECAP_PAGES[args[0]]
    if args[1] not in ("on", "off"):
        sys.exit(f"Usage : python3 seance-onoff.py {args[0]} <on|off>")
    d = "seances/recap" if os.path.isdir("seances/recap") else "seances/_recap"
    p, u = f"{d}/{nom}.qmd", f"{d}/_{nom}.qmd"
    if args[1] == "on" and os.path.exists(u): os.rename(u, p); print(f"en ligne  : {u} -> {p}")
    if args[1] == "off" and os.path.exists(p): os.rename(p, u); print(f"hors ligne : {p} -> {u}")
    lines = open("_quarto.yml", encoding="utf-8").read().splitlines()
    out = []
    for l in lines:
        if f"seances/recap/{nom}.qmd" in l:
            if args[1] == "on":
                l = l.replace(MARK, "", 1)
            elif MARK not in l:
                l = l.replace(f"- seances/recap/{nom}.qmd", MARK + f"- seances/recap/{nom}.qmd", 1)
        out.append(l)
    open("_quarto.yml", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"_quarto.yml : page {label} {'réactivée' if args[1] == 'on' else 'commentée (hors ligne)'}.")
    print("→ lance maintenant : quarto render  (ou ./deploy.sh tout)")
    sys.exit(0)

RECAP = args[0] == "recap"        # séance récapitulative : dossiers seances/recap et slides/recap, sans statut
if RECAP and args[1] == "statut":
    sys.exit("La séance récapitulative n'a pas d'étiquette de statut : utilise on ou off.")
num, action = (None, args[1]) if RECAP else (int(args[0]), args[1])
label = args[2] if len(args) > 2 else None
nn = "RC" if RECAP else f"{num:02d}"

if action == "statut":
    set_statut(num, label if label is not None else "")
    sys.exit(0)

# --- on/off : renommage + _quarto.yml ---
YML, MARK = "_quarto.yml", f"#OFF{nn}# "
paths = [f"seances/seance{nn}", f"seances/methodes/seance{nn}.qmd", f"seances/feuille-seance{nn}.qmd",
         f"slides/seance{nn}"]   # le(s) deck(s) de la séance suivent le même interrupteur
if RECAP:
    paths = ["seances/recap", "slides/recap"]
if not RECAP:   # remédiation(s) de la séance : slides/remed_X <-> slides/_remed_X
    import glob
    for d in sorted(glob.glob("slides/remed_*") + glob.glob("slides/_remed_*")):
        sub = ""
        for q in glob.glob(os.path.join(d, "*.qmd")):
            if not os.path.basename(q).startswith("_"):
                m = re.search(r"^subtitle:\s*(.*)$", open(q, encoding="utf-8").read(), re.M)
                sub += (m.group(1) if m else "") + " "
        if re.search(rf"\(séance\s+{num}\)", sub):
            paths.append("slides/" + os.path.basename(d).lstrip("_"))
for p in paths:
    d, b = os.path.split(p); u = os.path.join(d, "_" + b)
    if action == "off" and os.path.exists(p): os.rename(p, u); print(f"hors ligne : {p} -> {u}")
    if action == "on"  and os.path.exists(u): os.rename(u, p); print(f"en ligne  : {u} -> {p}")

def bascule(ligne, tag, visible):
    """Ligne balisée de l'accueil des remédiations : visible « texte <!--tag--> », masquée « <!--tag texte --> »."""
    vis = re.match(rf"^(.*?)\s*<!--{tag}-->\s*$", ligne)
    cach = re.match(rf"^<!--{tag} (.*) -->\s*$", ligne)
    if visible and cach: return f"{cach.group(1)} <!--{tag}-->"
    if not visible and vis: return f"<!--{tag} {vis.group(1)} -->"
    return ligne
if not RECAP:
    import glob
    for q in glob.glob("slides/remed_accueil/*.qmd"):
        txt = open(q, encoding="utf-8").read()
        new = "\n".join(bascule(bascule(l, f"si-{nn}", action == "on"), f"sinon-{nn}", action == "off")
                        for l in txt.split("\n"))
        if new != txt:
            open(q, "w", encoding="utf-8").write(new); print(f"{q} : lignes de la séance {nn} {'affichées' if action == 'on' else 'masquées'}")

lines = open(YML, encoding="utf-8").read().splitlines()
part_re = re.compile(rf"^(\s*)- part:\s*seances/{'recap' if RECAP else 'seance' + nn}/index\.qmd\s*$")
meth_re = re.compile(rf"^\s*- seances/methodes/seance{nn}\.qmd\s*$")
if action == "off":
    res, i = [], 0
    while i < len(lines):
        l = lines[i]; m = part_re.match(l)
        if m and MARK not in l:
            indent = len(m.group(1)); res.append(re.sub(r"^(\s*)", r"\g<1>" + MARK, l)); i += 1
            while i < len(lines) and lines[i].strip() and (len(lines[i]) - len(lines[i].lstrip())) > indent:
                res.append(re.sub(r"^(\s*)", r"\g<1>" + MARK, lines[i])); i += 1
            continue
        if meth_re.match(l) and MARK not in l:
            res.append(re.sub(r"^(\s*)", r"\g<1>" + MARK, l)); i += 1; continue
        res.append(l); i += 1
    lines = res
else:
    lines = [l.replace(MARK, "", 1) for l in lines]
open(YML, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"_quarto.yml : séance {'récapitulative' if RECAP else nn} {'commentée (hors ligne)' if action == 'off' else 'réactivée'}.")
if RECAP:
    print("→ lance maintenant : quarto render  (ou ./deploy.sh tout)")
    sys.exit(0)

if action == "off":
    if label is not None:
        set_statut(num, label)
    elif num not in read_statut():   # pas d'étiquette existante : on en pose une par défaut
        set_statut(num, "en construction")
elif not GARDER:
    set_statut(num, "")   # en ligne = prête : l'étiquette disparaît
print("→ lance maintenant : quarto render  (ou ./deploy.sh)")
