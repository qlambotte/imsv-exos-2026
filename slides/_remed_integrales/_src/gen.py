#!/usr/bin/env python3
"""Usage : python3 _src/gen.py (depuis slides/remed_integrales, ou _remed_integrales hors ligne). Ne pas éditer les fichiers générés : corriger qcm.py, _cles.qmd, _app.qmd ou les fragments, puis relancer.

Génère la remédiation « Intégrales » (séance 10) depuis qcm.py, des morceaux écrits à la main
(_cles.qmd, _app.qmd) et les fragments du site (_socle, _transfert, _supplementaires de la séance 10).
Le diagnostic est coupé en deux QCM, un par cours théorique : QA (IMSV-10) et QB (IMSV-11), deux thèmes
du même événement Wooclap, avec un import chacun."""
import os, re, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcm import Q, QA, QB, R, COUV
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SD = next(p for p in (f"{ROOT}/seances/_seance10", f"{ROOT}/seances/seance10") if os.path.isdir(p))
RC = next(p for p in (f"{ROOT}/slides/remed_calcul", f"{ROOT}/slides/_remed_calcul") if os.path.isdir(p))   # gabarit : remédiation de la séance 8
OUT = os.path.dirname(HERE)   # slides/remed_integrales ou slides/_remed_integrales (hors ligne)
CODE = "OBMKFUU"
THEME = "Intégrales"
THEMES = {"A": "Intégrale : accumulation (IMSV-10)", "B": "Intégrale : calcul et applications (IMSV-11)"}
QR = "qr-integrales"

# ---------- lecture des fragments ----------
def parse(path, cat):
    """Encadrés « Exercice » de la catégorie cat ; le corps est lu en comptant les « ::: » (QCM imbriqués)."""
    s = open(path, encoding="utf-8").read()
    lines = s.split("\n")
    exos = []
    for i, l in enumerate(lines):
        m = re.match(r'::: \{\.callout-caution \.exo title="Exercice\|(\w+)\|(\d)\|([^"]+)"\}$', l)
        if not m or m.group(1) != cat: continue
        depth, j = 1, i + 1
        while depth:
            t = lines[j].strip()
            if t == ":::": depth -= 1
            elif t.startswith(":::"): depth += 1
            j += 1
        body = "\n".join(lines[i + 1:j - 1])
        rest = "\n".join(lines[j:])
        sol = re.search(r"## Solution\n(.*?)\n## Piège", rest, re.S).group(1)
        exos.append(dict(obj=m.group(3), body=body, sol=sol))
    return exos

EX = {}
for f, cat, p in (("_supplementaires.qmd", "Renforcement", "R"), ("_socle.qmd", "Socle", "S"), ("_transfert.qmd", "Transfert", "T")):
    for i, e in enumerate(parse(os.path.join(SD, f), cat), 1):
        e["num"] = f"{p}.{i}"; e["key"] = f"{p}{i}"
        e["lab"] = {"R": "(séance 10)", "S": "(séance 10, socle)", "T": "(séance 10, transfert)"}[p]
        EX[e["key"]] = e

def wrap_tables(t):
    out, buf = [], []
    for l in t.split("\n"):
        if l.startswith("|"): buf.append(l); continue
        if buf: out += ["::: {.tv}"] + buf + [":::"]; buf = []
        out.append(l)
    if buf: out += ["::: {.tv}"] + buf + [":::"]
    return "\n".join(out)

def qcm_plain(b):
    """Retire les blocs .qcm-q / .qcm-choix et écrit les choix sur une ligne : **A.** … · **B.** … (slides compactes)."""
    out, ch, inside = [], [], False
    for l in b.split("\n"):
        t = l.strip()
        if t.startswith("::: {.qcm-q"): continue
        if t == "::: {.qcm-choix}": inside, ch = True, []; continue
        if t == ":::":
            if inside:
                out.append(" · ".join(f"**{'ABCD'[i]}.** {c}" for i, c in enumerate(ch)))
                inside = False
            continue
        if inside:
            if l.startswith("- "): ch.append(l[2:])
            continue
        out.append(l)
    return "\n".join(out)

def statement(e):
    b = qcm_plain(e["body"])
    notes = re.findall(r"^\[\^[^\]]+\]: (.*)$", b, re.M)
    b = re.sub(r"^\[\^[^\]]+\]: .*$", "", b, flags=re.M)
    b = re.sub(r"\[\^[^\]]+\]", "", b)
    b = re.sub(r"^\((\w)\) ", r"\n\\(\1) ", b, flags=re.M)
    b = re.sub(r'(!\[\]\(img/[^)]+\))\{(fig-alt="[^"]*")[^}]*\}', r"\1{.fig \2}", b)
    b = re.sub(r"\n{3,}", "\n\n", b).strip()
    for n in notes:
        b += "\n\n::: {.xs}\n" + n + "\n:::"
    return b

def sol_units(e):
    """Groupes de paragraphes : une réponse et ses détails restent ensemble."""
    groups = []
    for kind, txt in re.findall(r"::: \{\.(reponse|details)\}\n(.*?)\n:::\n", e["sol"] + "\n", re.S):
        if kind == "reponse":
            txt = re.sub(r"^\*\*Réponses?\s*\((\w)\)\.\*\*\s*", r"\\(\1) ", txt)
            txt = re.sub(r"^\*\*Réponses?\.\*\*\s*", "", txt)
        txt = re.sub(r"^\((\w)\) ", r"\\(\1) ", txt, flags=re.M)
        paras = []
        for p_ in (p.strip() for p in re.split(r"\n\s*\n", txt.strip())):
            if p_.startswith("|") and paras: paras[-1] += "\n\n" + p_   # un tableau reste avec sa phrase d'annonce
            else: paras.append(p_)
        if kind == "reponse" or not groups: groups.append(paras)
        else: groups[-1] += paras
    return groups

def weight(p):
    return len(p) + 70 * p.count("\n|")
def chunks(groups, lim=1250):
    out, cur, w = [], [], 0
    for g in groups:
        wg = sum(weight(p) for p in g)
        if wg > lim:                      # groupe trop long : découpé par paragraphes
            for u in g:
                wu = weight(u)
                if cur and w + wu > lim: out.append(cur); cur, w = [], 0
                cur.append(u); w += wu
            continue
        if cur and w + wg > lim: out.append(cur); cur, w = [], 0
        cur += g; w += wg
    if cur: out.append(cur)
    return out
def cls(ps):
    w = sum(weight(p) for p in ps)
    return "sol" if w < 550 else ("sol long" if w < 900 else "sol xlong")

def base(k):   # « S3(a) » -> « S3 » : renvoi à une sous-question
    return re.match(r"[A-Z]\d+", k).group(0)
def lab(k):    # « S3(a) » -> « S.3 (a) »
    b = base(k); return EX[b]["num"] + (" " + k[len(b):] if k != b else "")
def exo_href(k, prefix=""):
    return f'<a href="{prefix}#/ex-e-{base(k)}">{lab(k)}</a>'

# ---------- morceaux communs ----------
HEAD = lambda sub, desc: f'''---
title: "Remédiation IMSV"
subtitle: "{sub}"
description: "{desc}"
author: "Quentin Lambotte · FMPB · UMONS"
lang: fr
format:
  revealjs:
    theme: [default, ../seance01/theme.scss]
    slide-number: c/t
    show-slide-number: all
    width: 1280
    height: 800
    margin: 0.06
    center: false
    transition: fade
    transition-speed: fast
    hash: true
    history: false
    html-math-method: katex
    embed-resources: true
    fig-align: center
    menu:
      side: right
    include-after-body: ../seance01/annotate.html
---
'''
STYLE = open(f"{RC}/01-remediation.qmd", encoding="utf-8").read()   # mêmes styles que la remédiation de la séance 8
STYLE = STYLE[STYLE.index("<style>"):STYLE.index("Tu as fait le QCM")].rstrip() + "\n"
TIMER = open(f"{RC}/01-remediation.qmd", encoding="utf-8").read()
TIMER = TIMER[TIMER.rindex("```{=html}"):].rstrip() + "\n"

def qlab(q):
    return "Réserve " + q["id"][1:] if q["id"].startswith("R") else q["id"]

def qslide(q, prefix="", back="#/nav-e"):
    s = f"## {qlab(q)} · {q['titre']} {{#q-{q['id']}}}\n\n"
    s += f"::: {{.qstem}}\n{q['stem']}\n:::\n\n"
    for i, (t, w) in enumerate(q["ch"]):
        s += f"::::: {{.qrow{' .ok' if i == 0 else ''}}}\n::: qans\n{t}\n:::\n::: qwhy\n{w}\n:::\n:::::\n\n"
    ex = " · ".join(exo_href(k, prefix) for k in q["ex"])
    s += f'<div class="qfoot"><a class="back-btn" href="{prefix}{back}">← Où aller selon les résultats</a> <span class="muted">Exercices : {ex}</span></div>\n\n'
    return s

def table_rows(prefix=""):
    rows = ""
    for q in Q:
        rows += f'<tr><td class="ph">{q["id"]}</td><td><a href="#/q-{q["id"]}">{q["titre"]}</a></td><td>{" · ".join(exo_href(k) for k in q["ex"])}</td></tr>\n'
    return rows

# ---------- deck 01 ----------
# Deux parties réellement séparées : A = cours IMSV-10 (QA), B = cours IMSV-11 (QB). Chaque partie a sa page d'entrée,
# ses corrections ciblées, ses notions clés et son tableau d'exercices ; les énoncés des exercices sont communs, en fin de deck.
cles = open(os.path.join(HERE, "_cles.qmd"), encoding="utf-8").read()
app = open(os.path.join(HERE, "_app.qmd"), encoding="utf-8").read()
CLE = {m.group(2): m.group(0).rstrip() for m in re.finditer(r"^## (.+?) \{#(cle-e\d+)[^\n]*\n.*?(?=^## |\Z)", cles, re.M | re.S)}
CLE_TITRE = dict((anc, t) for t, anc in re.findall(r"^## (.+?) \{#(cle-e\d+)", cles, re.M))
PART = {"A": dict(Q=QA, cles=["cle-e1", "cle-e2", "cle-e3", "cle-e4"], app=True),
        "B": dict(Q=QB, cles=["cle-e7", "cle-e5", "cle-e6"], app=False)}
assert sorted(CLE) == sorted(PART["A"]["cles"] + PART["B"]["cles"]), sorted(CLE)
PART_OF = {k: p_ for p_, P in PART.items() for q in P["Q"] for k in map(base, q["ex"])}
USED_BY = {}
for p_, P in PART.items():
    for q in P["Q"]:
        for k in map(base, q["ex"]): USED_BY.setdefault(k, [])
        for k in map(base, q["ex"]):
            if p_ not in USED_BY[k]: USED_BY[k].append(p_)
for q in R:
    for k in map(base, q["ex"]): USED_BY.setdefault(k, [q["id"][1]])

def rows_of(QQ):
    return "".join(f'<tr><td class="ph">{q["id"]}</td><td><a href="#/q-{q["id"]}">{q["titre"]}</a></td><td>{" · ".join(exo_href(k) for k in q["ex"])}</td></tr>\n' for q in QQ)

d = HEAD(f"Thème : {THEME} (séance 10)", "Deux parties, une par cours théorique : QCM, notions clés, appli rectangles et trapèzes, corrections ciblées et exercices de renforcement (séance 10)")
d += "\n## Par où commencer ? {#start .smaller}\n\n" + STYLE + "\nTu as fait les deux QCM. Choisis la partie, puis va directement à ce dont tu as besoin.\n\n:::: {.columns}\n"
for p_, P in PART.items():
    d += f'::: {{.column width="50%"}}\n**Partie {p_} — {THEMES[p_]}**\n\n<ul>\n'
    d += f'<li><a href="#/nav-{p_.lower()}">Correctif du QCM {p_}</a> ({P["Q"][0]["id"]} à {P["Q"][-1]["id"]})</li>\n'
    d += f'<li><a href="#/cles-{p_.lower()}">Notions clés</a> : ' + " · ".join(f'<a href="#/{c}">{CLE_TITRE[c]}</a>' for c in P["cles"]) + "</li>\n"
    if P["app"]: d += '<li><a href="#/cle-app">Appli : rectangles et trapèzes</a></li>\n'
    d += f'<li><a href="#/ex-{p_.lower()}">Exercices de renforcement</a></li>\n</ul>\n:::\n'
d += '::::\n\n**Pas encore fait les QCM ?** <a href="#/qcm-e">par ici</a>\n\n'
TIMER20 = '<div class="et-timer"><div class="et-box" data-default="600">\n<div class="et-row"><button class="et-btn et-minus" type="button">−1 min</button><div class="et-display">10:00</div><button class="et-btn et-plus" type="button">+1 min</button></div>\n<div class="et-row"><button class="et-btn et-primary et-toggle" type="button">Démarrer</button><button class="et-btn et-reset" type="button">↺ Réinitialiser</button></div>\n</div></div>\n\n'
for p_, P in PART.items():
    l = p_.lower()
    d += f'# Partie {p_} — {THEMES[p_]} {{.divider background-color="#14304a"}}\n\n'
    d += f'## QCM {p_} : où aller selon les résultats {{#nav-{l}}}\n\n<table class="deroule" style="font-size:.6em"><thead><tr><th>QCM</th><th>Correction</th><th>Exercices</th></tr></thead><tbody>\n' + rows_of(P["Q"]) + "</tbody></table>\n\n"
    for q in P["Q"]: d += qslide(q, back=f"#/nav-{l}")
    d += f'## Partie {p_} : notions clés {{#cles-{l}}}\n\n<ul>\n' + "".join(f'<li><a href="#/{c}">{CLE_TITRE[c]}</a></li>\n' for c in P["cles"])
    if P["app"]: d += '<li><a href="#/cle-app">Joue avec les rectangles et les trapèzes (appli)</a></li>\n'
    d += "</ul>\n\n"
    for c in P["cles"]: d += CLE[c] + "\n\n"
    if P["app"]: d += app.strip() + "\n\n"
    d += f'## Partie {p_} : exercices pour consolider {{#ex-{l}}}\n\n<table class="deroule" style="font-size:.55em"><thead><tr><th>QCM</th><th>Sujet</th><th>Exercices</th></tr></thead><tbody>\n'
    for q in P["Q"]: d += f'<tr><td class="ph">{q["id"]}</td><td>{q["titre"]}</td><td>{" · ".join(exo_href(k) for k in q["ex"])}</td></tr>\n'
    d += '</tbody></table>\n\n<p style="font-size:.5em">R.n : renforcement de la séance 10 ; S.n : socle ; T.n : transfert.</p>\n\n' + TIMER20
d += '# Énoncés des exercices {.divider background-color="#14304a"}\n\n'
used = []
for q in Q + R:   # les questions de réserve renvoient aussi aux slides d'exercices du deck 01
    for k in map(base, q["ex"]):
        if k not in used: used.append(k)
order = sorted(used, key=lambda k: ("RST".index(k[0]), int(k[1:])))
def backs(k, prefix=""):
    return " ".join(f'<a class="back-btn" href="{prefix}#/ex-{p_.lower()}">← Exercices {p_}</a>' for p_ in USED_BY[k])
for k in order:
    e = EX[k]
    d += f'## Exercice {e["num"]} {e["lab"]} <span class="obj">{e["obj"]}</span> {{#ex-e-{k} .smaller .scrollable}}\n\n{statement(e)}\n\n'
    d += f'<div class="qfoot">{backs(k)}<span class="muted">Solution rédigée : <a href="02-annexe.html#/sol-e-{k}">annexe — {e["num"]} {e["lab"]}</a></span></div>\n\n'
d += '## Pour la suite\n\n- Les **solutions rédigées** des exercices et les corrections des questions de réserve sont dans le deck « Annexe » ([ouvrir l\'annexe](02-annexe.html)).\n- L\'**appli** reste disponible : <a href="#/cle-app">Joue avec les rectangles et les trapèzes</a>.\n- Les **cartes de méthode** de la séance 10 sont dans la boîte à outils du site.\n\n'
d += f'## Pas encore fait le QCM ? {{#qcm-e}}\n\n::: wooclap\n::: wc-play\n▶\n:::\n\n:::: wc-body\n**Ouvre le Wooclap, réponds seul·e**\n\n::: wc-lien\nCode : {CODE}\n:::\n::::\n\n::: {{.wc-qr}}\n![](img/{QR}.png)\n:::\n:::\n\nDeux QCM, un par cours théorique (partie A puis partie B) : « {THEMES["A"]} » ({len(QA)} questions) et « {THEMES["B"]} » ({len(QB)} questions), une seule réponse correcte par question. Le Wooclap contient tous les thèmes : ouvre ces deux-là.\n\n<div class="et-timer"><div class="et-box" data-default="960">\n<div class="et-row"><button class="et-btn et-minus" type="button">−1 min</button><div class="et-display">16:00</div><button class="et-btn et-plus" type="button">+1 min</button></div>\n<div class="et-row"><button class="et-btn et-primary et-toggle" type="button">Démarrer</button><button class="et-btn et-reset" type="button">↺ Réinitialiser</button></div>\n</div></div>\n\n' + TIMER
os.makedirs(f"{OUT}/img", exist_ok=True)
open(f"{OUT}/01-remediation.qmd", "w", encoding="utf-8").write(d)

# ---------- annexe 02 ----------
a = HEAD(f"Thème : {THEME} (séance 10) · annexe (solutions rédigées)", "Questions de réserve, énoncés et solutions des exercices de renforcement, du socle et du transfert (séance 10)")
a += '\n# Questions de réserve {.divider background-color="#14304a"}\n\n' + STYLE + "\n"
for q in R: a += qslide(q, prefix="01-remediation.html", back=f"#/nav-{q['id'][1].lower()}")
a += '# Solutions des exercices {.divider background-color="#14304a"}\n\n'
for k in order:
    e = EX[k]
    a += f'## Énoncé {e["num"]} {e["lab"]} <span class="obj">{e["obj"]}</span> {{#st-e-{k} .smaller .scrollable}}\n\n{statement(e)}\n\n'
    for i, ch in enumerate(chunks(sol_units(e))):
        a += f'## Solution {e["num"]} {e["lab"]}{" (suite) " if i else ""}{"" if i else " {#sol-e-" + k + "}"}\n\n::: {{.{cls(ch).replace(" ", " .")}}}\n' + wrap_tables("\n\n".join(ch)) + "\n:::\n\n"
        a += f'<div class="qfoot">{backs(k, "01-remediation.html")}</div>\n\n'
open(f"{OUT}/02-annexe.qmd", "w", encoding="utf-8").write(a)

# ---------- wooclap .md ----------
def txt(s): return s
w = f"# Wooclap — QCM de remédiation : intégrales (séance 10)\n\nDeux QCM **à réponse unique**, un par cours théorique, à placer comme deux thèmes du même événement : « {THEMES['A']} » ({len(QA)} questions, objectifs O1 à O9, AAV d'IMSV-10) et « {THEMES['B']} » ({len(QB)} questions, objectifs O10 à O15, AAV d'IMSV-11). Questions nouvelles, rédigées pour cette remédiation : elles ne reprennent ni les exercices de la séance, ni les exemples des slides IMSV-10 et IMSV-11. Les distracteurs correspondent aux erreurs classiques ; tous les résultats ont été vérifiés par script. En fin de fichier : {len(R)} questions de réserve, corrigées dans le deck « Annexe ».\n\nCode Wooclap : **{CODE}** (version en autonomie : un seul événement pour tous les thèmes ; ajouter ces deux thèmes à l'événement). Imports : wooclap-integrales-A-import.xlsx et wooclap-integrales-B-import.xlsx.\n\nAucune question ne comporte de figure.\n\n---\n\n"
def wq(q, n):
    s = f"## {n} — {q['titre']} ({q['obj']})\n\n**Type Wooclap :** QCM · réponse unique\n\n**Énoncé à coller :**\n> {q['stem']}\n\n**Choix :**\n"
    for i, (t, _) in enumerate(q["ch"]): s += f"- ({'X' if i == 0 else ' '}) {t}\n"
    dis = " ".join(f"« {t} » : {why}" for t, why in q["ch"][1:])
    s += f"\n**Justification (à dire à voix haute après le vote) :** {q['ch'][0][1]} Distracteurs — {dis}\n\n**Exercices associés :** {', '.join(lab(k) for k in q['ex'])}.\n\n---\n\n"
    return s
for k_, QQ in (("A", QA), ("B", QB)):
    w += f"# QCM {k_} — {THEMES[k_]}\n\n"
    for q in QQ: w += wq(q, q["id"])
w += "# Questions de réserve\n\n"
for q in R: w += wq(q, qlab(q))
w += "## Réglages Wooclap suggérés\n\n- Version en autonomie : afficher la bonne réponse et la justification après chaque question.\n- Pas de chronomètre : les étudiants avancent à leur rythme.\n"
open(f"{OUT}/wooclap-integrales.md", "w", encoding="utf-8").write(w)

# ---------- import xlsx ----------
import openpyxl
def flat(s): return s.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac")
rnd = random.Random(10)
for k_, QQ in (("A", QA), ("B", QB)):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Questions"
    ws.append(["Type", "Title", "Correct", "Choice", "Choice", "Choice", "Choice"])
    for q in QQ:
        chs = [flat(t) for t, _ in q["ch"]]; pos = rnd.randrange(4)
        good = chs.pop(0); chs.insert(pos, good)
        ws.append(["MCQ", f"{q['id']}. " + flat(q["stem"]), pos + 1] + chs)
    wb.save(f"{OUT}/wooclap-integrales-{k_}-import.xlsx")

# ---------- trame ----------
def plain(s):
    s = re.sub(r"\$([^$]*)\$", lambda m: m.group(1), s)
    for a_, b_ in ((r"\dfrac", ""), (r"\tfrac", ""), (r"\mathbb{R}", "ℝ"), (r"\leq", "≤"), (r"\geq", "≥"), ("{", ""), ("}", ""), ("\\,", " "), ("\\", "")):
        s = s.replace(a_, b_)
    return s
T = open(f"{RC}/trame-remediation.html", encoding="utf-8").read()
head = T[:T.index("<body>") + 6].replace("Le calcul différentiel", THEME)
rows = [("0–1", 1, "Accueil", f"« Un seul thème aujourd'hui : les intégrales (séance 10). Deux QCM, un par cours, puis on revoit ce qu'il faut savoir, puis on reprend ce qui a été moins réussi, puis tu cherches des exercices. »", "« Par où commencer ? »"),
        ("1–17", 16, "Deux QCM Wooclap", f"« Seul·e, sans discuter. Deux QCM : {len(QA)} questions sur le cours 10, puis {len(QB)} sur le cours 11, une seule réponse correcte. » Je ne commente aucune question. Je lance le minuteur.", "« Pas encore fait le QCM ? » (code, QR, minuteur 16:00)")]
cle_say = {anc: (t, say) for t, anc, say in re.findall(r"^## (.+?) \{#(cle-e\d+).*?\n<!-- trame: (.*?) -->", cles, re.M | re.S)}
def cle_rows(P, t0, minutes):
    out = []
    for c, du in zip(P["cles"], minutes):
        t, say = cle_say[c]; out.append((f"{t0}–{t0 + du}", du, t, say, f"« {t} »")); t0 += du
    return out, t0
corr = "Lire les résultats Wooclap du QCM {p}, appliquer les seuils (section 2). « Voici les questions les moins réussies. » Corriger dans l'ordre des moins réussies."
r_, t = cle_rows(PART["A"], 17, [1, 1, 1, 1]); rows += r_
rows += [(f"{t}–{t + 2}", 2, "Appli rectangles et trapèzes", "« Surestimation ou sous-estimation ? » Faire prédire avant de lire la note, puis augmenter n.", "« Joue avec les rectangles et les trapèzes »")]; t += 2
rows += [(f"{t}–{t + 6}", 6, "Corrections ciblées, partie A", corr.format(p="A"), "« QCM A : où aller selon les résultats », puis les slides A concernées")]; t += 6
r_, t = cle_rows(PART["B"], t, [1, 1, 1]); rows += r_
rows += [(f"{t}–{t + 5}", 5, "Corrections ciblées, partie B", corr.format(p="B"), "« QCM B : où aller selon les résultats », puis les slides B concernées")]; t += 5
rows += [(f"{t}–56", 56 - t, "Exercices", "« Choisis, dans le tableau de chaque partie, les exercices des questions que tu as ratées. Recherche sur papier, la solution rédigée est dans l'annexe. » Rappel : R.n = renforcement de la séance 10 ; S.n = socle ; T.n = transfert. Passer dans les rangs.", "« Partie A : exercices pour consolider », « Partie B : exercices pour consolider »"),
         ("56–60", 4, "Questions, clôture", "Traiter les questions du mur les plus votées. « Les solutions rédigées sont dans le deck Annexe. Pas de réponse écrite aux questions du mur. »", "« Pour la suite »")]
h = head + f'\n<h1>Trame — Remédiation IMSV · {THEME} (séance 10)</h1>\n<table class="meta"><tr><td class="l">Date</td><td>À COMPLÉTER</td><td class="l">Effectif attendu</td><td>À COMPLÉTER</td></tr><tr><td class="l">Format</td><td>☐ présentiel &nbsp; ☐ distanciel (Teams) — À COMPLÉTER</td><td class="l">Durée</td><td>60 min (hypothèse de travail, à confirmer)</td></tr><tr><td class="l">Wooclap mur</td><td>Code : XELAEPI</td><td class="l">Wooclap QCM</td><td>Code : {CODE} (en autonomie ; deux thèmes à ajouter à l\'événement)</td></tr><tr><td class="l">Decks</td><td colspan="3">01-remediation.html · 02-annexe.html</td></tr></table>\n<h2>1. Déroulé minute par minute</h2>\n<table class="g t1"><tr><th class="nw">Min</th><th>Durée</th><th>Étape</th><th>Ce que je dis</th><th>Ce que je montre</th><th>Fait</th></tr>\n'
for mn, du, et, say, show in rows:
    h += f'<tr><td class="nw">{mn}</td><td class="c">{du}</td><td class="b">{et}</td><td>{say}</td><td>{show}</td><td class="c">☐</td></tr>\n'
h += "</table>\n"
seuils = T[T.index('<h2 class="pb">2. Seuils'):T.index("<h2>3. Résultats")].replace(" Elles sont distinctes de celles du QCM Moodle de la séance 8.", "")
h += seuils
h += '<h2>3. Résultats du QCM à remplir</h2>\n<p>Répondants : ………… &nbsp;&nbsp; Distracteur le plus choisi : lettre ou début de l\'énoncé.</p>\n<table class="g t1"><tr><th>Question</th><th>Sujet</th><th>% bonne réponse</th><th>Distracteur le plus choisi (et %)</th><th class="c">≥ 80</th><th class="c">60–79</th><th class="c">&lt; 60</th><th class="c">Corrigée</th></tr>\n'
for q in Q: h += f'<tr><td class="b">{q["id"]}</td><td>{q["titre"]}</td><td class="blank"></td><td></td><td class="c">☐</td><td class="c">☐</td><td class="c">☐</td><td class="c">☐</td></tr>\n'
h += '</table>\n<p>Réserve (annexe) : questions utilisées ?</p>\n<table class="g t1"><tr><th>Réserve</th><th>Sujet</th><th class="c">Utilisée</th><th>Remplace</th></tr>\n'
for q in R: h += f'<tr><td class="b">{q["id"]}</td><td>{q["titre"]}</td><td class="c">☐</td><td></td></tr>\n'
h += '</table>\n<h2 class="pb">4. QCM → exercices à réaliser, et écarts de couverture</h2>\n<p>Exercices de renforcement (R.n), du socle (S.n) et de transfert (T.n) de la séance 10, repris tels quels du site (état du 12/12/2026).</p>\n<table class="g t1"><tr><th>QCM</th><th>Notion</th><th>Exercices</th><th>Couverture</th></tr>\n'
for q in Q + R: h += f'<tr><td class="b">{q["id"]}</td><td>{q["titre"]}{" (réserve)" if q in R else ""}</td><td class="nw">{" · ".join(lab(k) for k in q["ex"])}</td><td>{plain(COUV[q["id"]])}</td></tr>\n'
h += '</table>\n<h2>5. Points de vigilance</h2>\n<ul><li>Valeurs des questions du QCM : choisies pour les questions, sans donnée réelle. Les exercices sont ceux du site.</li><li>Notation : celle des slides IMSV-10 et IMSV-11 (Δ(t), primitive, condition initiale, changement de variable u et du, u(x) et v\'(x), f<sub>m</sub>, « haut − bas », trapèzes).</li><li>L\'appli « Joue avec les rectangles et les trapèzes » fonctionne hors ligne (tout est dans le deck) ; les flèches du clavier règlent le curseur sans changer de slide.</li><li>Les énoncés et solutions des exercices sont générés depuis les fragments de la séance 10 : à régénérer si le site change.</li></ul>\n<h2>6. Questions du mur, à trier</h2>\n<table class="g"><tr><th class="c">Votes</th><th>Question</th><th class="c">Traitée</th></tr>' + '<tr><td class="blank"></td><td></td><td class="c">☐</td></tr>' * 4 + '</table>\n</body>\n</html>\n'
open(f"{OUT}/trame-remediation.html", "w", encoding="utf-8").write(h)
print("ok :", OUT, "exercices :", ", ".join(EX[k]["num"] for k in order))
import shutil, glob
for svg in glob.glob(os.path.join(SD, "img", "*.svg")):   # figures des exercices (S.2, S.7), source unique dans la séance
    shutil.copy(svg, os.path.join(OUT, "img", os.path.basename(svg)))
