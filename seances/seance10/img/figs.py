#!/usr/bin/env python3
"""Figures de la séance 10 (intégrale).

    python3 figs.py      # écrit les SVG à côté du script

Socle : s2-debit (S.1, débit affine par morceaux) ; s7-taux et s7-candidats (S.3, graphe de f et quatre graphes candidats pour A).
Deck : q1-aire-signee et q5-aire-entre-courbes (corrections des questions Q1 et Q5 de l'échauffement), copiée aussi dans slides/seance10/img.
Pas de gris (photocopie) : noir et bleu.
"""
import os
import shutil
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

for LM in ("/usr/share/texmf/fonts/opentype/public/lm/", "/usr/share/texlive/texmf-dist/fonts/opentype/public/lm/"):
    for f_ in ("lmroman10-regular.otf", "lmroman10-italic.otf", "lmroman10-bold.otf"):
        if os.path.exists(LM + f_):
            font_manager.fontManager.addfont(LM + f_)
plt.rcParams.update({"mathtext.fontset": "cm", "svg.fonttype": "path", "font.family": "serif",
                     "font.serif": ["Latin Modern Roman"], "svg.hashsalt": "imsv-s10"})
OUT = os.path.dirname(os.path.abspath(__file__))
_SL = os.path.normpath(os.path.join(OUT, "..", "..", "..", "slides"))
# Le deck suit l'interrupteur de seance-onoff.py : slides/seance10 en ligne, slides/_seance10 hors ligne.
SLIDES = os.path.join(_SL, "_seance10" if os.path.isdir(os.path.join(_SL, "_seance10")) else "seance10", "img")
BLUE, BLACK, ORANGE = "#1f5fbf", "#000000", "#c24a00"
LW = 2.2


def axes(ax, xlim, ylim, xt, yt, xlabel="$x$", ylabel="$y$", origin=True):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if origin:
        ax.spines["bottom"].set_position(("data", 0 if ylim[0] < 0 < ylim[1] else ylim[0]))
        ax.spines["left"].set_position(("data", 0 if xlim[0] < 0 < xlim[1] else xlim[0]))
    for s in ("left", "bottom"):
        ax.spines[s].set_linewidth(1.1)
    ax.set_xticks([t for t in xt if not (origin and t == 0)])
    ax.set_yticks([t for t in yt if not (origin and t == 0)])
    ax.tick_params(labelsize=12, width=1, length=4)
    ax.grid(True, color=BLACK, lw=0.4, ls=(0, (1, 3))); ax.set_axisbelow(True)
    y0 = 0 if (origin and ylim[0] < 0 < ylim[1]) else ylim[0]
    x0 = 0 if (origin and xlim[0] < 0 < xlim[1]) else xlim[0]
    ax.annotate(xlabel, xy=(xlim[1], y0), xytext=(0, 6), textcoords="offset points", ha="right", fontsize=14)
    ax.annotate(ylabel, xy=(x0, ylim[1]), xytext=(6, -4), textcoords="offset points", va="top", fontsize=14)


def plein(ax, x, y):
    ax.plot([x], [y], "o", ms=7, color=BLUE, zorder=5)


def vide(ax, x, y):
    ax.plot([x], [y], "o", ms=7, mfc="white", mec=BLUE, mew=1.8, zorder=5)


def save(fig, nom, slides=False):
    p = os.path.join(OUT, nom)
    fig.savefig(p, facecolor="white", metadata={"Date": None})
    plt.close(fig)
    if slides:
        os.makedirs(SLIDES, exist_ok=True)
        shutil.copy(p, os.path.join(SLIDES, nom))



# --- S.1 : débit net q(t), affine par morceaux : (0 ; 4), (2 ; 0), (4 ; -2), (6 ; -2) -------------
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot([0, 2, 4, 6], [4, 0, -2, -2], color=BLUE, lw=LW)
axes(ax, (-0.3, 6.6), (-3.2, 4.8), range(0, 7), range(-3, 5), xlabel="$t$", ylabel="$q(t)$")
fig.tight_layout()
save(fig, "s2-debit.svg")

# --- S.3 : f(t) = 2 - t sur [0, 4], puis quatre candidats pour A(x) = 2x - x²/2 -------------------
fig, ax = plt.subplots(figsize=(4.6, 3.6))
ts = np.linspace(0, 4, 200)
ax.plot(ts, 2 - ts, color=BLUE, lw=LW)
axes(ax, (-0.3, 4.6), (-2.6, 2.8), range(0, 5), range(-2, 3), xlabel="$t$", ylabel="$f(t)$")
fig.tight_layout()
save(fig, "s7-taux.svg")

A = lambda x: 2 * x - x ** 2 / 2
cands = [("Graphe 1", lambda x: 2 - x),             # f elle-même
         ("Graphe 2", lambda x: 2 * x - x ** 2 / 4), # toujours croissante
         ("Graphe 3", A),                            # la bonne
         ("Graphe 4", lambda x: -A(x))]              # signe inversé
fig, axs = plt.subplots(2, 2, figsize=(8.4, 6.2))
for ax, (lab, g) in zip(axs.flat, cands):
    xs = np.linspace(0, 4, 200)
    ax.plot(xs, g(xs), color=BLUE, lw=LW)
    axes(ax, (-0.3, 4.6), (-2.6, 4.6), range(0, 5), range(-2, 5))
    ax.set_title(lab, fontsize=15, color=BLUE)
fig.tight_layout()
save(fig, "s7-candidats.svg")

# --- Deck, correction de l'échauffement Q1 : aire signée de 2 - x sur [0, 4] -----------------------
fig, ax = plt.subplots(figsize=(6.4, 4.2))
xs = np.linspace(0, 4, 200)
ax.fill_between([0, 2], [2, 0], 0, facecolor="none", edgecolor=BLUE, hatch="///", lw=0)
ax.fill_between([2, 4], [0, -2], 0, facecolor="none", edgecolor=ORANGE, hatch="\\\\\\", lw=0)
ax.plot(xs, 2 - xs, color=BLACK, lw=LW)
ax.text(0.65, 0.55, "$+2$", fontsize=18, color=BLUE, ha="center", va="center",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(3.35, -0.55, "$-2$", fontsize=18, color=ORANGE, ha="center", va="center",
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.annotate("$y = 2 - x$", xy=(0.4, 1.6), xytext=(1.2, 2.2), fontsize=15,
            arrowprops=dict(arrowstyle="-", color=BLACK, lw=0.8))
axes(ax, (-0.3, 4.6), (-2.6, 2.8), range(0, 5), range(-2, 3))
fig.tight_layout()
save(fig, "q1-aire-signee.svg", slides=True)

# --- Deck, correction de l'échauffement Q5 : aire entre y = 2x et y = x² sur [0, 3] ----------------
fig, ax = plt.subplots(figsize=(6.4, 4.2))
x1, x2 = np.linspace(0, 2, 200), np.linspace(2, 3, 100)
ax.fill_between(x1, 2 * x1, x1 ** 2, facecolor="none", edgecolor=BLUE, hatch="///", lw=0)
ax.fill_between(x2, x2 ** 2, 2 * x2, facecolor="none", edgecolor=ORANGE, hatch="\\\\\\", lw=0)
xs = np.linspace(0, 3.2, 200)
ax.plot(xs, 2 * xs, color=BLACK, lw=LW)
ax.plot(xs, xs ** 2, color=BLACK, lw=LW, ls=(0, (5, 3)))
ax.plot([3, 3], [0, 9], color=BLACK, lw=0.8, ls=(0, (2, 2)))
plein(ax, 2, 4)
ax.annotate(r"$\frac{4}{3}$", xy=(1.0, 1.5), xytext=(1.55, 0.7), fontsize=20, color=BLUE, va="center",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
ax.annotate(r"$\frac{4}{3}$", xy=(2.75, 6.6), xytext=(3.3, 5.2), fontsize=20, color=ORANGE, va="center",
            arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8))
ax.annotate("$y = 2x$", xy=(1.5, 3), xytext=(0.35, 5.2), fontsize=15,
            arrowprops=dict(arrowstyle="-", color=BLACK, lw=0.8))
ax.annotate("$y = x^{2}$", xy=(2.9, 8.41), xytext=(1.85, 8.6), fontsize=15,
            arrowprops=dict(arrowstyle="-", color=BLACK, lw=0.8))
axes(ax, (-0.3, 3.9), (-0.6, 10.2), range(0, 4), range(0, 11, 2))
fig.tight_layout()
save(fig, "q5-aire-entre-courbes.svg", slides=True)

print("figures écrites dans", OUT)
