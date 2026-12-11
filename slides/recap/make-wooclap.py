#!/usr/bin/env python3
"""Génère, à partir de wooclap-recap.md (source unique) :

  - wooclap-recap-import.xlsx            : import Wooclap complet (questions de la séance) ;
  - wooclap-recap-serie-<k>.xlsx         : un import par série (un événement par série, mode autonome) ;
  - _corrections.qmd                     : slides incluses dans 01-recap.qmd ; par série : titre et minuteur,
                                           puis une slide par question (énoncé, pause, bonne réponse, pause, détail) ;
  - seances/(_)recap/_series.qmd         : page « Récap S5–S8 » : chaque série dans sa version de la séance,
                                           puis, en fin de page, les questions [site] (« Exercices supplémentaires ») ;
  - seances/(_)recap/_series-s1-s4.qmd   : page « Récap S1–S4 » (séries B1 à B4, site seulement) ;
  - seances/(_)recap/_series-s9-s10.qmd  : page « Récap S9–S10 » (séries C1, C2 et CF, site seulement) ;
  - seances/(_)recap/_series-globale.qmd : page « Récap globale » (séries G1 à G3, mélangées, site seulement ;
                                           un import Wooclap par série, pour le mode autonome).
  Sur le site (QCM à cocher, js/qcm.js), l'analyse des réponses n'apparaît que si corrige-exos: true.

Source : « # Série k — … » (B1…B4 et BF : séances 1 à 4, site seulement), « ## Ek.n — Titre » (+ contexte en
lignes « > »), « ### (x) — Titre (Sx · Oy) » (+ question en lignes « > », 4 choix « - (X) » / « - ( ) »,
chacun suivi d'une sous-puce d'explication). « [site] » en fin de titre d'exercice ou de question :
absent de la séance (Wooclap, slides), présent sur le site dans « Exercices supplémentaires ».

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
XLSX_SERIE = os.path.join(HERE, "wooclap-recap-serie-{}.xlsx")
DECK = os.path.join(HERE, "_corrections.qmd")
# seances/recap (en ligne) ou seances/_recap (hors ligne, cf. seance-onoff.py recap off)
_SEANCES = os.path.join(HERE, "..", "..", "seances")
_DOSSIER = "_recap" if os.path.isdir(os.path.join(_SEANCES, "_recap")) else "recap"
SITE = os.path.join(_SEANCES, _DOSSIER, "_series.qmd")
SITE_S14 = os.path.join(_SEANCES, _DOSSIER, "_series-s1-s4.qmd")
# Séries « site seulement », par préfixe : B (séances 1 à 4), C (séances 9 et 10), G (récap globale).
PAGES = {"B": SITE_S14,
         "C": os.path.join(_SEANCES, _DOSSIER, "_series-s9-s10.qmd"),
         "G": os.path.join(_SEANCES, _DOSSIER, "_series-globale.qmd")}

WOOCLAP = "JKJODKE"   # code de l'événement Wooclap (import : wooclap-recap-import.xlsx) ; QR : img/qr-recap.png
LETTRES = "ABCD"
PAUSE_APRES = "3"      # slides : la pause (_pause.qmd : annonce du sondage, puis minuteur) suit cette série
GEN = "<!-- FICHIER GÉNÉRÉ par slides/recap/make-wooclap.py depuis wooclap-recap.md : ne pas éditer. -->\n\n"
JS = """```{=html}
<div class="qcm-actions"><button type="button" class="qcm-valider">{valider}</button><button type="button" class="qcm-reset">Recommencer</button><span class="qcm-score" aria-live="polite"></span></div>
```

"""


def parse(path):
    series, s, e, q = [], None, None, None
    for line in open(path, encoding="utf-8").read().splitlines():
        hs = re.match(r"^# Série (\S+) — (.+)$", line)
        he = re.match(r"^## (E\S+) — (.+?)( \[site\])?\s*$", line)
        hq = re.match(r"^### \((\w)\) — (.+) \((.+)\)( \[site\])?\s*$", line)
        if hs:
            s = {"num": hs.group(1), "titre": hs.group(2).strip(), "exos": [], "duree": None}
            series.append(s)
            e = q = None
        elif s is not None and e is None and re.match(r"^Durée : [\d.,]+ min\s*$", line):
            s["duree"] = line.split(":")[1].split("min")[0].strip().replace(",", ".")
        elif he and s is not None:
            e = {"id": he.group(1), "titre": he.group(2).strip(), "contexte": [], "questions": [],
                 "site": bool(he.group(3))}
            s["exos"].append(e)
            q = None
        elif hq and e is not None:
            q = {"lettre": hq.group(1), "titre": hq.group(2).strip(), "obj": hq.group(3).strip(),
                 "enonce": [], "choix": [], "site": bool(hq.group(4) or e["site"])}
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
    """Ordre d'affichage des choix (le même partout) et position de la bonne réponse."""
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


def bonus(s):
    return s["num"][0] in PAGES


def selection(s, garder):
    """[(exercice, [questions])] retenues par garder(q), les questions renumérotées (a), (b)… dans q["ls"].
    Attention : q["ls"] est réécrit à chaque appel ; l'utiliser aussitôt."""
    out = []
    for e in s["exos"]:
        qs = [q for q in e["questions"] if garder(q)]
        for i, q in enumerate(qs):
            q["ls"] = "abcdefgh"[i]
        if qs:
            out.append((e, qs))
    return out


def seance(s):
    return selection(s, lambda q: not q["site"])


def wooclap_tex(t):
    return t.replace(r"\dfrac", r"\frac").replace(r"\limits", "")


def write_xlsx(series):
    def feuille():
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Questions"
        ws.append(["Type", "Title", "Correct", "Choice", "Choice", "Choice", "Choice"])
        return wb, ws

    wb_all, ws_all = feuille()
    for old in os.listdir(HERE):          # anciens fichiers par série (séries renommées ou retirées)
        if re.fullmatch(r"wooclap-recap-serie-.+\.xlsx", old):
            os.remove(os.path.join(HERE, old))
    for s in series:
        if bonus(s) and not s["num"].startswith("G"):   # G : un import par série (mode autonome), hors import complet
            continue
        wb, ws = feuille()
        for e, qs in seance(s):
            for q in qs:
                titre = f"{e['id']}({q['ls']}). " + (e["contexte"] + " " if e["contexte"] else "") + q["enonce"]
                row = ["MCQ", wooclap_tex(titre), q["correct"]] + [wooclap_tex(c[1]) for c in q["ordre"]]
                ws.append(row)
                if not bonus(s):
                    ws_all.append(row)
        wb.save(XLSX_SERIE.format(s["num"].lower()))
    wb_all.save(XLSX)


def write_qr():
    """QR code de l'événement Wooclap (même lien et mêmes couleurs que les autres decks)."""
    import qrcode
    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    qr = qrcode.QRCode(box_size=10, border=2, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(f"https://app.wooclap.com/{WOOCLAP}?from=instruction-slide")
    qr.make(fit=True)
    qr.make_image(fill_color="#14304a", back_color="white").save(os.path.join(HERE, "img", "qr-recap.png"))


WOOCLAP_BLOC = f"""::::: wooclap
:::: wc-body
**Réponds sur Wooclap**

::: wc-lien
Code : {WOOCLAP}
:::
::::

::: {{.wc-qr}}
![](img/qr-recap.png)
:::

:::::

"""


def write_deck(series):
    """Par série : une slide de titre avec le minuteur (durée de travail), puis une slide par question :
    contexte, question et choix ; pause ; bonne réponse ; pause ; détail."""
    out = [GEN]
    for s in series:
        if bonus(s):
            continue
        sel = seance(s)
        sid = "serie-" + s["num"].lower()
        nq = sum(len(qs) for _, qs in sel)
        if not s["duree"]:
            sys.exit(f"Série {s['num']} : il manque la ligne « Durée : X min ».")
        d = s["duree"]
        dtxt = d.replace(".5", " min 30") if ".5" in d else f"{d} min"
        out.append(f"# Série {s['num']} {{#{sid} .divider background-color=\"#14304a\"}}\n\n")
        out.append(f"<p class=\"serie-theme\">{s['titre']}</p>\n\n")
        out.append(f"<p class=\"serie-consigne\">{nq} questions · {dtxt} · sur papier, réponses sur Wooclap "
                   "au fur et à mesure</p>\n\n")
        out.append(":::: {.serie-outils}\n\n" + WOOCLAP_BLOC)
        out.append(f"::: {{.minuteur data-minutes=\"{d}\"}}\n{{{{< include ../seance01/_minuteur.md >}}}}\n:::\n\n::::\n\n")
        for e, qs in sel:
            for q in qs:
                qid = f"q-{e['id'].lower().replace('.', '-')}-{q['ls']}"
                out.append(f"## {e['id']} ({q['ls']}) {{#{qid} .smaller}}\n\n")
                if e["contexte"]:
                    out.append(f"::: {{.ctx}}\n{e['contexte']}\n:::\n\n")
                out.append(f"::: {{.qq}}\n**({q['ls']})** {q['enonce']}\n\n")
                out.append("::: {.ch}\n" + "".join(f"[{LETTRES[i]}]{{.lt}} {c[1]}\n\n" for i, c in enumerate(q["ordre"]))
                           + ":::\n:::\n\n")
                out.append(". . .\n\n")
                out.append(f"::: {{.rq}}\n**Bonne réponse :** [{LETTRES[q['correct'] - 1]}]{{.lt}} {q['bon'][1]}\n:::\n\n")
                out.append(". . .\n\n")
                out.append(f"::: {{.dq}}\n{q['bon'][2]}\n:::\n\n")
        if s["num"] == PAUSE_APRES:
            out.append("{{< include _pause.qmd >}}\n\n")
    open(DECK, "w", encoding="utf-8").write("".join(out))


def bloc_site(sel, niv, valider="Valider la série"):
    """Un bloc QCM (une validation) : un encadré « Exercice » par exercice."""
    out = ["::: {.qcm}\n\n"]
    for e, qs in sel:
        objs = sorted({q["obj"].split(" · ")[0] for q in qs})
        out.append(f"::: {{.callout-caution .exo title=\"Exercice|Entraînement|{niv}|{' · '.join(objs)}\"}}\n")
        if e["contexte"]:
            out.append(e["contexte"] + "\n\n")
        for q in qs:
            out.append(f"::: {{.qcm-q data-correct=\"{q['correct']}\"}}\n**({q['ls']})** {q['enonce']}\n\n")
            out.append("::: {.qcm-choix}\n" + "".join(f"- {c[1]}\n" for c in q["ordre"]) + ":::\n\n")
            # Analyse des réponses : absente du HTML tant que corrige-exos vaut false.
            out.append("::: {.content-visible when-meta=\"corrige-exos\"}\n::: {.qcm-expl}\n")
            for ok, txt, why in q["ordre"]:
                tag = "**Bonne réponse.**" if ok else "**Faux.**"
                out.append(f"- {txt.rstrip('.')} — {tag} {why}\n")
            out.append(":::\n:::\n:::\n\n")
        out.append(":::\n\n")
    out.append(JS.replace("{valider}", valider) + ":::\n\n")
    return "".join(out)


def write_site(series):
    out, supp = [GEN], []
    pages = {k: [GEN] for k in PAGES}
    for s in series:
        if bonus(s):
            k = s["num"][0]
            titre = f"Série {s['num'][1:]}" if k == "G" else s["titre"][0].upper() + s["titre"][1:]
            pages[k].append(f"## {titre}\n\n")
            niv_b = 2 if (s["num"].endswith("F") or k == "G") else 1
            pages[k].append(bloc_site(selection(s, lambda q: True), niv_b))
            continue
        niv = 2 if s["num"] == "finale" else 1
        out.append(f"## Série {s['num']} — {s['titre']}\n\n")
        out.append(bloc_site(seance(s), niv))
        for e, qs in selection(s, lambda q: q["site"]):   # questions [site] : regroupées en fin de page
            supp.append(bloc_site([(e, qs)], niv, "Valider l'exercice"))
    if supp:
        out.append("## Exercices supplémentaires\n\n" + "".join(supp))
    os.makedirs(os.path.dirname(SITE), exist_ok=True)
    open(SITE, "w", encoding="utf-8").write("".join(out))
    for k, f in PAGES.items():
        open(f, "w", encoding="utf-8").write("".join(pages[k]))


if __name__ == "__main__":
    series = parse(SRC)
    numeroter(series)
    write_qr()
    write_xlsx(series)
    write_deck(series)
    write_site(series)
    n_seance = sum(len(qs) for s in series if not bonus(s) for _, qs in seance(s))
    n_tot = sum(len(e["questions"]) for s in series if not bonus(s) for e in s["exos"])
    n_p = {k: sum(len(e["questions"]) for s in series if s["num"][0] == k for e in s["exos"]) for k in PAGES}
    print(f"séance : {n_seance} questions (Wooclap, slides) · site : Récap S5–S8 {n_tot} questions, "
          f"Récap S1–S4 {n_p['B']}, Récap S9–S10 {n_p['C']}, Récap globale {n_p['G']} questions -> seances/{_DOSSIER}/")
