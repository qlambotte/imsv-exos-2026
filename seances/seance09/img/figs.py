#!/usr/bin/env python3
"""Figures de la séance 9 (exploiter la dérivée).

    python3 figs.py      # écrit les SVG à côté du script, et copie ceux des slides dans slides/seance09/img

Socle : s-derivee (S.5, graphe de f') ; s4-derivees et s4-derivees-secondes (S.4, graphes à associer à des tableaux). Pas de gris (photocopie) : noir et bleu.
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
                     "font.serif": ["Latin Modern Roman"], "svg.hashsalt": "imsv-s09"})
OUT = os.path.dirname(os.path.abspath(__file__))
_SL = os.path.normpath(os.path.join(OUT, "..", "..", "..", "slides"))
# Le deck suit l'interrupteur de seance-onoff.py : slides/seance09 en ligne, slides/_seance09 hors ligne.
SLIDES = os.path.join(_SL, "_seance09" if os.path.isdir(os.path.join(_SL, "_seance09")) else "seance09", "img")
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


# --- S.6 : graphe de f' (et non de f) --------------------------------------------------------
# f'(x) = (x + 1)(3 - x)/2 sur ]-3, 5[ : zéros en -1 et 3, sommet (1 ; 2).
fig, ax = plt.subplots(figsize=(6.4, 4.6))
xs = np.linspace(-3, 5, 400)
ax.plot(xs, (xs + 1) * (3 - xs) / 2, color=BLUE, lw=LW)
axes(ax, (-3.2, 5.4), (-6.4, 3.2), range(-3, 6), range(-6, 4), ylabel="$y$")
ax.text(4.1, -3.4, "$f'$", fontsize=16, color=BLUE)
fig.tight_layout()
save(fig, "s-derivee.svg", slides=True)

# --- S.4 : graphes de dérivées et de dérivées secondes, à associer à des tableaux ----------------
def trio(nom, panneaux):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    for ax, (lab, g, xl, yl) in zip(axs, panneaux):
        xs = np.linspace(xl[0], xl[1], 400)
        ax.plot(xs, g(xs), color=BLUE, lw=LW)
        axes(ax, (xl[0] - 0.2, xl[1] + 0.3), yl, range(int(np.ceil(xl[0])), int(np.floor(xl[1])) + 1),
             range(int(np.ceil(yl[0])), int(np.floor(yl[1])) + 1))
        ax.set_title(lab, fontsize=16, color=BLUE)
    fig.tight_layout()
    save(fig, nom)

# (a) f'(x) = (x - 1)(x + 2)/2, g'(x) = (4 - x²)/2, h'(x) = 2(x - 1)/(x² + 1)
trio("s4-derivees.svg", [
    ("$f'$", lambda x: (x - 1) * (x + 2) / 2, (-3.5, 2.5), (-2, 3.6)),
    ("$g'$", lambda x: (4 - x ** 2) / 2, (-3.5, 3.5), (-4.4, 2.6)),
    ("$h'$", lambda x: 2 * (x - 1) / (x ** 2 + 1), (-3.5, 4), (-3, 1.6)),
])
# (b) p''(x) = x - 2, q''(x) = x² - 1, r''(x) = -(x² + 1)/2
trio("s4-derivees-secondes.svg", [
    ("$p''$", lambda x: x - 2, (-1, 5), (-3.4, 3.4)),
    ("$q''$", lambda x: x ** 2 - 1, (-2.5, 2.5), (-1.6, 5.6)),
    ("$r''$", lambda x: -(x ** 2 + 1) / 2, (-2.5, 2.5), (-4, 1.2)),
])

print("figures écrites dans", OUT)
