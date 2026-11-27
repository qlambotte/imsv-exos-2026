#!/usr/bin/env python3
"""Génère, à partir de wooclap-recap.md (source unique) :

  - wooclap-recap-import.xlsx       : import Wooclap (QCM, bonne réponse à position variable,
                                           contexte de l'exercice repris dans chaque question) ;
  - _corrections.qmd                     : slides incluses dans 01-recap.qmd ; par exercice :
                                           énoncé, puis bonnes réponses, puis détail ;
  - ../../seances/recap/_series.qmd : les séries sur le site, en QCM à cocher (js/qcm.js), y compris la
                                           série bonus (séances 1 à 4), absente de Wooclap et des slides ;
                                           l'analyse de chaque réponse n'y figure que si corrige-exos: true.

Structure de la source : « # Série k — … », « ## Ek.n — Titre » (+ contexte en lignes « > »),
« ### (x) — Titre (Sx · Oy) » (+ question en lignes « > », puis 4 choix « - (X) » / « - ( ) »,
chacun suivi d'une sous-puce d'explication).

À lancer dans ce dossier :  python3 make-wooclap.py
Ne pas éditer les fichiers générés : corriger le .md, puis relancer.
"""
import os
import re
import sys

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "wooclap-recap.md")
XLSX = os.path.join(HERE, "wooclap-recap-import.xlsx")
DECK = os.path.join(HERE, "_corrections.qmd")
# seances/recap (en ligne) ou seances/_recap (hors ligne, cf. seance-onoff.py recap off)
_SEANCES = os.path.join(HERE, "..", "..", "seances")
_DOSSIER = "_recap" if os.path.isdir(os.path.join(_SEANCES, "_recap")) else "recap"
SITE = os.path.join(_SEANCES, _DOSSIER, "_series.qmd")

LETTRES = "ABCD"
GEN = "<!-- FICHIER GÉNÉRÉ par slides/recap/make-wooclap.py depuis wooclap-recap.md : ne pas éditer. -->\n\n"


def parse(path):
    series, s, e, q = [], None, None, None
    for line in open(path, encoding="utf-8").read().splitlines():
        hs = re.match(r"^# Série (\S+) — (.+)$", line)
        he = re.match(r"^## (E\S+) — (.+?)( \[site\])?\s*$", line)
        hq = re.match(r"^### \((\w)\) — (.+) \((.+)\)( \[site\])?\s*$", line)
        if hs:
            s = {"num": hs.group(1), "titre": hs.group(2).strip(), "exos": []}
            series.append(s)
            e = q = None
        elif he and s is not None:
            e = {"id": he.group(1), "titre": he.group(2).strip(), "contexte": [], "questions": [],
                 "site": bool(he.group(3))}
            s["exos"].append(e)
            q = None
        elif hq and e is not None:
            q = {"lettre": hq.group(1), "titre": hq.group(2).strip(), "obj": hq.group(3).strip(),
                 "enonce": [], "choix": [], "site": bool(hq.group(4))}
            e["questions"].append(q)
        elif e is not None and line.startswith("> "):
            (q["enonce"] if q else e["contexte"]).append(line[2:].strip())
        elif q is not None and re.match(r"^- \((X| )\) ", line):
            q["choix"].append([line[3] == "X", line[6:].strip(), ""])
        elif q is not None and line.startswith("  - ") and q["choix"]:
            q["choix"][-1][2] = line[4:].strip()
    for s in series:
        for e in s["exos"]:
            e["contexte"] = " ".join(e["contexte"])
            if not e["questions"]:
                sys.exit(f"{e['id']} : aucune question.")
            for q in e["questions"]:
                q["enonce"] = " ".join(q["enonce"])
                ok = [c for c in q["choix"] if c[0]]
                if len(q["choix"]) != 4 or len(ok) != 1 or not q["enonce"] or not all(c[2] for c in q["choix"]):
                    sys.exit(f"{e['id']}({q['lettre']}) : il faut une question, 4 choix dont 1 seul correct, "
                             "et une explication par choix.")
    return series


def numeroter(series):
    """Fixe, une fois pour toutes, l'ordre d'affichage des choix (même ordre partout) et la position de la bonne réponse."""
    rang = 0
    for s in series:
        for e in s["exos"]:
            for q in e["questions"]:
                bon = [c for c in q["choix"] if c[0]][0]
                autres = [c for c in q["choix"] if not c[0]]
                pos = rang % 4
                q["ordre"] = autres[:pos] + [bon] + autres[pos:]
                q["correct"] = pos + 1
                q["bon"] = bon
                rang += 1


def en_seance(series):
    """[(série, [(exercice, [question…])…])…] : ce qui est fait en séance (sans les [site]),
    les questions restantes étant renumérotées (a), (b)… dans q["ls"]."""
    out = []
    for s in series:
        if s["num"] in SITE_SEUL:
            continue
        exos = []
        for e in s["exos"]:
            qs = [q for q in e["questions"] if not q["site"]]
            if e["site"] or not qs:
                continue
            for i, q in enumerate(qs):
                q["ls"] = "abcdefgh"[i]
            exos.append((e, qs))
        if exos:
            out.append((s, exos))
    return out


def wooclap_tex(s):
    return s.replace(r"\dfrac", r"\frac").replace(r"\limits", "")


def write_xlsx(series):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Questions"
    ws.append(["Type", "Title", "Correct", "Choice", "Choice", "Choice", "Choice"])
    for s, exos in en_seance(series):
        for e, qs in exos:
            for q in qs:
                titre = f"{e['id']}({q['ls']}). " + (e["contexte"] + " " if e["contexte"] else "") + q["enonce"]
                ws.append(["MCQ", wooclap_tex(titre), q["correct"]] + [wooclap_tex(c[1]) for c in q["ordre"]])
    wb.save(XLSX)


SITE_SEUL = {"bonus"}   # séries publiées sur le site uniquement (ni Wooclap ni slides)


def serie_label(s):
    return f"Série {s['num']}"


def write_deck(series):
    out = [GEN]
    for s, exos in en_seance(series):
        sid = "serie-" + s["num"].lower()
        nq = sum(len(qs) for _, qs in exos)
        out.append(f"# {serie_label(s)} {{#{sid} .divider background-color=\"#14304a\"}}\n\n")
        out.append(f"<p class=\"serie-theme\">{s['titre']}</p>\n\n")
        out.append(f"<p class=\"serie-consigne\">{len(exos)} exercice{'s' if len(exos) > 1 else ''} · {nq} questions · "
                   "sur papier, puis vote sur Wooclap</p>\n\n")
        for e, qs in exos:
            base = "ex-" + e["id"].lower().replace(".", "-")
            # 1. énoncé
            out.append(f"## {e['id']} · {e['titre']} {{#{base} .smaller}}\n\n")
            if e["contexte"]:
                out.append(f"::: {{.ctx}}\n{e['contexte']}\n:::\n\n")
            for q in qs:
                out.append(f"::: {{.qq}}\n**({q['ls']})** {q['enonce']}\n\n")
                out.append("::: {.ch}\n" + "".join(f"[{LETTRES[i]}]{{.lt}} {c[1]}\n\n" for i, c in enumerate(q["ordre"]))
                           + ":::\n:::\n\n")
            # 2. bonnes réponses
            out.append(f"## {e['id']} · réponses {{#{base}-rep .smaller}}\n\n")
            for q in qs:
                out.append(f"::: {{.rq}}\n**({q['ls']})** [{LETTRES[q['correct'] - 1]}]{{.lt}} {q['bon'][1]}\n:::\n\n")
            # 3. détail
            out.append(f"## {e['id']} · détail {{#{base}-det .smaller}}\n\n")
            for q in qs:
                out.append(f"::: {{.dq}}\n**({q['ls']})** {q['bon'][2]}\n:::\n\n")
    open(DECK, "w", encoding="utf-8").write("".join(out))


def write_site(series):
    out = [GEN]
    for s in series:
        out.append(f"## {serie_label(s)} — {s['titre']}\n\n")
        out.append("::: {.qcm}\n\n")
        for e in s["exos"]:
            objs = sorted({q["obj"].split(" · ")[0] for q in e["questions"]})
            niv = 2 if s["num"] == "finale" else 1
            out.append(f"::: {{.callout-caution .exo title=\"Exercice|Entraînement|{niv}|{' · '.join(objs)}\"}}\n")
            out.append(f"**{e['titre']}.** " + (e["contexte"] if e["contexte"] else "") + "\n\n")
            for q in e["questions"]:
                out.append(f"::: {{.qcm-q data-correct=\"{q['correct']}\"}}\n**({q['lettre']})** {q['enonce']}\n\n")
                out.append("::: {.qcm-choix}\n" + "".join(f"- {c[1]}\n" for c in q["ordre"]) + ":::\n\n")
                # Analyse des réponses : absente du HTML tant que corrige-exos vaut false.
                out.append("::: {.content-visible when-meta=\"corrige-exos\"}\n::: {.qcm-expl}\n")
                for ok, txt, why in q["ordre"]:
                    tag = "**Bonne réponse.**" if ok else "**Faux.**"
                    out.append(f"- {txt.rstrip('.')} — {tag} {why}\n")
                out.append(":::\n:::\n:::\n\n")
            out.append(":::\n\n")
        out.append("```{=html}\n<div class=\"qcm-actions\"><button type=\"button\" class=\"qcm-valider\">Valider la série</button>"
                   "<button type=\"button\" class=\"qcm-reset\">Recommencer</button><span class=\"qcm-score\" aria-live=\"polite\"></span></div>\n```\n\n")
        out.append(":::\n\n")
    os.makedirs(os.path.dirname(SITE), exist_ok=True)
    open(SITE, "w", encoding="utf-8").write("".join(out))


if __name__ == "__main__":
    series = parse(SRC)
    numeroter(series)
    write_xlsx(series)
    write_deck(series)
    write_site(series)
    ne = sum(len(s["exos"]) for s in series)
    nq = sum(len(e["questions"]) for s in series for e in s["exos"])
    print(f"{len(series)} séries, {ne} exercices, {nq} questions -> {os.path.basename(XLSX)}, "
          f"_corrections.qmd, seances/{_DOSSIER}/_series.qmd")
