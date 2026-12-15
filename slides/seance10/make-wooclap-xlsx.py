#!/usr/bin/env python3
"""Produit, pour chaque wooclap-*.md de ce dossier, le fichier d'import Wooclap wooclap-*-import.xlsx.

Source unique : les fichiers .md (« **Énoncé à coller :** » puis « > … », choix « - (X) … » / « - ( ) … »).
Format d'import : feuille « Questions », colonnes Type, Title, Correct, Choice ×4 (comme la remédiation) ;
\\dfrac et \\tfrac deviennent \\frac ; la position de la bonne réponse est mélangée (graine fixe : résultat stable).
Usage : python3 make-wooclap-xlsx.py   (depuis ce dossier ; à relancer après toute modification d'un .md)
"""
import glob, os, random, re
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
flat = lambda s: s.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac").strip()

for md in sorted(glob.glob(os.path.join(HERE, "wooclap-*.md"))):
    txt = open(md, encoding="utf-8").read()
    rnd = random.Random(os.path.basename(md))
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Questions"
    ws.append(["Type", "Title", "Correct", "Choice", "Choice", "Choice", "Choice"])
    n = 0
    for bloc in re.split(r"\n## ", txt)[1:]:
        m = re.search(r"\*\*Énoncé à coller :\*\*\s*\n((?:> .*\n?)+)", bloc)
        if not m:
            continue                      # « Réglages Wooclap suggérés », etc.
        stem = " ".join(l[2:].strip() for l in m.group(1).strip().split("\n"))
        bons = re.findall(r"^- \(X\) (.+)$", bloc, re.M)
        faux = re.findall(r"^- \( \) (.+)$", bloc, re.M)
        assert len(bons) == 1 and len(faux) == 3, (md, bloc[:40])
        n += 1
        pos = rnd.randrange(4); chs = [flat(c) for c in faux]; chs.insert(pos, flat(bons[0]))
        ws.append(["MCQ", f"Q{n}. " + flat(stem), pos + 1] + chs)
    out = md[:-3] + "-import.xlsx"
    wb.save(out); print(f"{os.path.basename(out)} : {n} questions")
