# Wooclap — Séance récapitulative : séries d'entraînement sur l'analyse (séances 5 à 8)

Un événement Wooclap, 24 questions **QCM à réponse unique**, réparties en cinq séries : une série par séance (de la séance 5 à la séance 8), de deux exercices en contexte et cinq questions, puis une série finale de quatre questions sur une seule situation. Budget : 100 minutes utiles (2 h moins la pause et une marge), soit environ 3 min 30 par question (travail sur papier, vote, correction de la bonne réponse et du détail).

**Séance ou site.** Un exercice ou une question marqué `[site]` (en fin de titre) n'est que sur le site : le script le retire de l'import Wooclap et des slides, et renumérote les questions restantes (a), (b)… Sur le site, chaque série reprend la version de la séance, puis, en fin de page, les questions `[site]` dans la section « Exercices supplémentaires ». Les distracteurs correspondent aux erreurs classiques. Tout se fait sans calculatrice.

**Source unique.** Ce fichier alimente, via `python3 make-wooclap.py` (à lancer dans ce dossier) :

- `wooclap-recap-import.xlsx` : l'import Wooclap complet, et `wooclap-recap-serie-*.xlsx` : un import par série, pour un événement par série en mode autonome (la bonne réponse change de position d'une question à l'autre ; le contexte de l'exercice est repris dans chaque question) ;
- `_corrections.qmd` : les slides, incluses dans `01-recap.qmd` ; pour chaque série, tous les énoncés (pendant le travail), puis, exercice par exercice, les bonnes réponses et le détail ;
- `../../seances/recap/_series.qmd` (page « Récap S5–S8 ») et `_series-s1-s4.qmd` (page « Récap S1–S4 ») : les séries sur le site, en QCM à cocher ; l'analyse de chaque réponse n'y apparaît que si `corrige-exos: true` (dans `seances/recap/_metadata.yml`).

Ne pas éditer ces trois fichiers à la main : corriger ici, puis relancer le script.

**Format.** `# Série k — Thème (séance N)`, suivi de `Durée : X min` (temps de travail de la série, réglé sur le minuteur des slides) ; `## Ek.n — Titre de l'exercice`, suivi éventuellement du contexte commun (lignes `> `) ; `### (x) — Titre court (Sx · Oy)`, suivi de la question (lignes `> `) et des quatre choix (`- (X)` pour la bonne réponse, `- ( )` sinon). Chaque choix est suivi d'une sous-puce : pour la bonne réponse, le détail de la résolution (montré sur les slides et sur le site) ; pour les autres, l'origine de l'erreur (sur le site seulement, après la séance).

Les **séries B1 à B4 et BF** (séances 1 à 4) n'existent que sur le site, sur une page à part (« Récap S1–S4 »), publiée en fin de séance : le script ne les met ni dans l'import Wooclap ni dans les slides, qui se contentent de les annoncer à la fin. Les **séries C1, C2 et CF** (séances 9 et 10) suivent le même principe, sur la page « Récap S9–S10 ». Les **séries G1 à G3** (vingt questions chacune, mélangées sur les séances 1 à 10) forment la page « Récap globale » ; le script en tire aussi un import Wooclap par série, pour un événement en mode autonome. Pages publiées avec `python3 seance-onoff.py recap-s9-s10 on` et `recap-globale on`. La version précédente en huit manches est gardée dans `archive-manches-s5-s8.md`.

Aucune question ne comporte de figure.

---

# Série 1 — Fonctions et représentations (séance 5)

Durée : 9 min

## E1.1 — Domaine et signe

> Soit $f(x) = \dfrac{\sqrt{x - 2}}{x - 5}$.

### (a) — Domaine (S5 · O1)

> Quel est le domaine de $f$ ?

- (X) $[2,\,+\infty[ \setminus \{5\}$
  - La racine impose $x - 2 \geq 0$, c'est-à-dire $x \geq 2$. Le dénominateur impose $x - 5 \neq 0$, c'est-à-dire $x \neq 5$.
- ( ) $]2,\,+\infty[ \setminus \{5\}$
  - La racine de $0$ existe : $2$ appartient au domaine.
- ( ) $[2,\,+\infty[$
  - On a oublié que le dénominateur s'annule en $5$.
- ( ) $\mathbb{R} \setminus \{5\}$
  - On a oublié la condition imposée par la racine.

### (b) — Étude de signe (S5 · O2)

> Sur quel ensemble $f$ est-elle strictement positive ?

- (X) $]5,\,+\infty[$
  - Sur le domaine, le numérateur $\sqrt{x - 2}$ est positif, et nul seulement en $2$. Le signe de $f$ est donc celui du dénominateur $x - 5$, strictement positif pour $x > 5$.
- ( ) $]2,\,+\infty[ \setminus \{5\}$
  - Une racine est positive, mais le dénominateur $x - 5$ est négatif sur $]2,\,5[$.
- ( ) $]2,\,5[$
  - C'est l'ensemble où $f$ est strictement négative.
- ( ) $[2,\,+\infty[ \setminus \{5\}$
  - En $2$, $f$ s'annule, et sur $]2,\,5[$, elle est négative.

## E1.2 — Composer et inverser

> Soit $f(x) = 2x - 6$ et $g(x) = x^{2}$, définies sur $\mathbb{R}$.

### (a) — Composée (S5 · O5)

> Que vaut $(g \circ f)(x)$ ?

- (X) $(2x - 6)^{2}$
  - $(g \circ f)(x) = g\big(f(x)\big)$ : on applique d'abord $f$, puis on élève le résultat au carré.
- ( ) $2x^{2} - 6$
  - C'est $(f \circ g)(x)$ : l'ordre est inversé.
- ( ) $(2x - 6)\,x^{2}$
  - La composée n'est pas le produit $f(x) \cdot g(x)$.
- ( ) $4x^{2} - 36$
  - Le développement est faux : $(2x - 6)^{2} = 4x^{2} - 24x + 36$.

### (b) — Équation avec une composée (S5 · O5)

> Quelles sont les solutions de $(g \circ f)(x) = 4$ ?

- (X) $2$ et $4$
  - $(2x - 6)^{2} = 4$ équivaut à $2x - 6 = 2$ ou $2x - 6 = -2$, donc à $x = 4$ ou $x = 2$.
- ( ) $4$ seulement
  - On a oublié la solution négative de $y^{2} = 4$ : $2x - 6 = -2$ convient aussi.
- ( ) $-2$ et $2$
  - Ce sont les solutions de $x^{2} = 4$ : on a résolu $g(x) = 4$ au lieu de $g\big(f(x)\big) = 4$.
- ( ) $5$
  - On a résolu $f(x) = 4$.

### (c) — Réciproque (S5 · O6)

> Quelle est la réciproque de $f$ ?

- (X) $f^{-1}(x) = \dfrac{x + 6}{2}$
  - De $y = 2x - 6$, on tire $x = \dfrac{y + 6}{2}$, puis on renomme la variable. Contrôle : $f^{-1}\big(f(1)\big) = f^{-1}(-4) = 1$.
- ( ) $f^{-1}(x) = \dfrac{1}{2x - 6}$
  - C'est l'inverse $\dfrac{1}{f(x)}$, pas la réciproque.
- ( ) $f^{-1}(x) = \dfrac{x - 6}{2}$
  - Erreur de signe en isolant $x$ : il faut ajouter $6$.
- ( ) $f^{-1}(x) = 2x + 6$
  - On a changé les signes au lieu d'isoler $x$ : $f^{-1}\big(f(1)\big)$ vaudrait $2 \cdot (-4) + 6 = -2 \neq 1$.

## E1.3 — Image et injectivité [site]

> Soit $f(x) = x^{2} - 2x + 3$, définie sur $\mathbb{R}$.

### (a) — Image (S5 · O1)

> Quelle est l'image de $f$ ?

- (X) $[2,\,+\infty[$
  - $f(x) = (x - 1)^{2} + 2$. Un carré est positif, donc $f(x) \geq 2$, et la valeur $2$ est atteinte en $x = 1$.
- ( ) $\mathbb{R}$
  - $(x - 1)^{2} + 2 \geq 2$ : $f$ ne prend aucune valeur inférieure à $2$.
- ( ) $[3,\,+\infty[$
  - $3$ est $f(0)$, mais $f(1) = 2$ est plus petit.
- ( ) $]2,\,+\infty[$
  - La valeur $2$ est atteinte en $x = 1$.

### (b) — Injectivité (S5 · O3)

> Sur lequel de ces ensembles $f$ est-elle injective ?

- (X) $[1,\,+\infty[$
  - Sur $[1,\,+\infty[$, $f(x) = (x - 1)^{2} + 2$ est strictement croissante : deux réels différents ont des images différentes.
- ( ) $\mathbb{R}$
  - $f(0) = f(2) = 3$ : deux réels différents ont la même image.
- ( ) $[0,\,+\infty[$
  - $0$ et $2$ appartiennent à cet ensemble, et $f(0) = f(2)$.
- ( ) $[-1,\,3]$
  - $f(-1) = f(3) = 6$.

---

# Série 2 — Modèles polynomiaux, exponentiels, logarithmiques et périodiques (séance 6)

Durée : 9.5 min

## E2.1 — Une culture de bactéries

> Une culture compte $500$ bactéries au départ, et son effectif double toutes les $3$ heures. On note $N(t)$ l'effectif après $t$ heures.

### (a) — Modélisation (S6 · O1)

> Quel modèle décrit $N(t)$ ?

- (X) $N(t) = 500 \cdot 2^{t/3}$
  - Après $t$ heures, l'effectif a doublé $\dfrac{t}{3}$ fois. Contrôle : $N(3) = 1000$ et $N(6) = 2000$.
- ( ) $N(t) = 500 \cdot 2^{3t}$
  - Avec ce modèle, l'effectif double toutes les $\dfrac{1}{3}$ heure : $N(1) = 4000$.
- ( ) $N(t) = 500 + \dfrac{500}{3}\,t$
  - Ce modèle ajoute $500$ bactéries toutes les $3$ heures : la croissance serait linéaire, pas un doublement.
- ( ) $N(t) = 2 \cdot 500^{t/3}$
  - La base et le coefficient sont échangés : $N(0)$ vaudrait $2$.

### (b) — Calcul d'effectif (S6 · O5)

> Combien de bactéries compte-t-on après $12$ heures ?

- (X) $8000$
  - $12$ heures font $4$ doublements : $N(12) = 500 \cdot 2^{4} = 8000$.
- ( ) $2000$
  - On a multiplié par le nombre de doublements, $4$, au lieu de $2^{4}$.
- ( ) $4000$
  - On a compté $3$ doublements au lieu de $4$.
- ( ) $6000$
  - On a multiplié par $12$ : la croissance n'est pas proportionnelle au temps.

### (c) — Résoudre une équation exponentielle (S6 · O4)

> Au bout de combien d'heures la culture compte-t-elle $64\,000$ bactéries ?

- (X) $21$
  - $500 \cdot 2^{t/3} = 64\,000$ donne $2^{t/3} = 128 = 2^{7}$, donc $\dfrac{t}{3} = 7$.
- ( ) $7$
  - $7$ est le nombre de doublements, pas le nombre d'heures.
- ( ) $128$
  - $128$ est le facteur de croissance, pas une durée.
- ( ) $42$
  - On a multiplié le nombre de doublements par $6$ au lieu de $3$.

## E2.2 — Température corporelle au cours d'une journée

> Sur une journée, la température corporelle d'une personne oscille entre $36{,}5$ °C, atteinte à $4$ h, et $37{,}5$ °C, atteinte à $16$ h (valeurs choisies). On la modélise par $f(t) = M + A\cos\left(\dfrac{2\pi}{T}(t - h)\right)$, où $t$ est l'heure de la journée.

### (a) — Paramètres (S6 · O2)

> Que valent $M$ et $A$ ?

- (X) $M = 37$ et $A = 0{,}5$
  - $M$ est la valeur moyenne $\dfrac{36{,}5 + 37{,}5}{2} = 37$, et $A$ est l'écart entre le maximum et la valeur moyenne : $37{,}5 - 37 = 0{,}5$.
- ( ) $M = 37$ et $A = 1$
  - $1$ est l'écart entre le maximum et le minimum. L'amplitude en est la moitié.
- ( ) $M = 36{,}5$ et $A = 1$
  - $M$ n'est pas le minimum, mais la valeur autour de laquelle la température oscille.
- ( ) $M = 37{,}5$ et $A = 0{,}5$
  - $M$ n'est pas le maximum, mais la valeur moyenne.

### (b) — Période et décalage (S6 · O7)

> Que valent $T$ et $h$ ?

- (X) $T = 24$ et $h = 16$
  - Le phénomène se répète chaque jour : $T = 24$ h. Le cosinus vaut $1$ quand $t - h = 0$, c'est-à-dire au maximum, atteint à $16$ h : $h = 16$.
- ( ) $T = 24$ et $h = 4$
  - En $t = h$, le cosinus vaut $1$ : $f$ est maximale. Or, à $4$ h, la température est minimale.
- ( ) $T = 12$ et $h = 16$
  - $12$ h est l'écart entre le minimum et le maximum, soit une demi-période.
- ( ) $T = \dfrac{\pi}{12}$ et $h = 16$
  - $\dfrac{\pi}{12}$ est le coefficient $\dfrac{2\pi}{T}$, pas la période.

### (c) — Valeur du modèle (S6 · O7) [site]

> Avec $M = 37$, $A = 0{,}5$, $T = 24$ et $h = 16$, que prévoit le modèle à $10$ h ?

- (X) $37$ °C
  - $f(10) = 37 + 0{,}5\cos\left(\dfrac{\pi}{12} \cdot (-6)\right) = 37 + 0{,}5\cos\left(-\dfrac{\pi}{2}\right) = 37$.
- ( ) $37{,}5$ °C
  - $\cos\left(-\dfrac{\pi}{2}\right) = 0$, pas $1$.
- ( ) $36{,}5$ °C
  - $\cos\left(-\dfrac{\pi}{2}\right) = 0$, pas $-1$.
- ( ) $37{,}25$ °C
  - On a pris $\cos\left(-\dfrac{\pi}{2}\right) = \dfrac{1}{2}$ : c'est $\cos\left(\dfrac{\pi}{3}\right)$ qui vaut $\dfrac{1}{2}$.

## E2.3 — Exponentielles et logarithmes [site]

### (a) — Bases et logarithmes (S6 · O3)

> Que vaut $\log_{2}(32) - \log_{10}(0{,}01)$ ?

- (X) $7$
  - $\log_{2}(32) = 5$ car $2^{5} = 32$, et $\log_{10}(0{,}01) = -2$ car $10^{-2} = 0{,}01$. Donc $5 - (-2) = 7$.
- ( ) $3$
  - Erreur de signe : $\log_{10}(0{,}01) = -2$, pas $2$.
- ( ) $16$
  - On a divisé $32$ par $2$ : $\log_{2}(32)$ est l'exposant $x$ tel que $2^{x} = 32$.
- ( ) $5$
  - On a oublié le second terme.

### (b) — Équation exponentielle (S6 · O4)

> Quelle est la solution de $e^{2x} = 5$ ?

- (X) $x = \dfrac{\ln(5)}{2}$
  - On applique $\ln$ aux deux membres : $2x = \ln(5)$.
- ( ) $x = \ln\left(\dfrac{5}{2}\right)$
  - On a divisé $5$ par $2$ avant d'appliquer $\ln$. Le $2$ est dans l'exposant, pas en facteur de l'exponentielle.
- ( ) $x = \ln(5) - 2$
  - On a soustrait $2$ au lieu de diviser par $2$.
- ( ) $x = 2\ln(5)$
  - On a multiplié par $2$ au lieu de diviser.

---

# Série 3 — Variations, limites et dérivées (séance 7)

Durée : 9.5 min

## E3.1 — Une population qui croît

> Une population, en milliers d'individus, est modélisée par $N(t) = 2t^{2} + 10$, où $t$ est le temps en années.

### (a) — Taux de variation moyen (S7 · O1)

> Que vaut $T_{[1,3]}(N)$ ?

- (X) $8$ milliers d'individus par an
  - $T_{[1,3]}(N) = \dfrac{N(3) - N(1)}{3 - 1} = \dfrac{28 - 12}{2} = 8$.
- ( ) $16$ milliers d'individus par an
  - $16$ est la variation absolue $\Delta_{[1,3]}(N)$, en milliers d'individus : il faut encore diviser par la durée.
- ( ) $12$ milliers d'individus par an
  - C'est $N'(3)$, le taux instantané en $3$, pas le taux moyen sur $[1,3]$.
- ( ) $\dfrac{1}{8}$ millier d'individus par an
  - Le quotient est inversé.

### (b) — Dérivée par le quotient différentiel (S7 · O7)

> Que vaut $N'(1)$ ?

- (X) $4$ milliers d'individus par an
  - $\dfrac{N(1 + h) - N(1)}{h} = \dfrac{2(1 + h)^{2} - 2}{h} = \dfrac{4h + 2h^{2}}{h} = 4 + 2h$, qui tend vers $4$ quand $h$ tend vers $0$.
- ( ) $12$ milliers d'individus par an
  - C'est $N(1)$, pas $N'(1)$.
- ( ) $2$ milliers d'individus par an
  - Le développement est faux : $2(1 + h)^{2} = 2 + 4h + 2h^{2}$.
- ( ) $8$ milliers d'individus par an
  - C'est le taux moyen sur $[1,3]$, pas le taux instantané en $1$.

### (c) — Tangente (S7 · O7)

> Quelle est l'équation de la tangente au graphe de $N$ au point d'abscisse $1$ ?

- (X) $y = 4t + 8$
  - La tangente passe par $(1, 12)$ avec la pente $N'(1) = 4$ : $y = 12 + 4(t - 1) = 4t + 8$.
- ( ) $y = 4t + 12$
  - La pente est bonne, mais cette droite ne passe pas par $(1, 12)$.
- ( ) $y = 4t + 16$
  - Erreur de signe en développant $4(t - 1)$.
- ( ) $y = 12t$
  - On a pris $N(1) = 12$ comme pente.

## E3.2 — Limites et asymptotes

> Soit $f(x) = \dfrac{2x + 1}{x - 3}$, pour $x \neq 3$.

### (a) — Limite à droite (S7 · O3) [site]

> Que vaut $\lim\limits_{x \to 3^+} f(x)$ ?

- (X) $+\infty$
  - Quand $x$ tend vers $3$ par la droite, le numérateur tend vers $7$, et le dénominateur tend vers $0$ en restant strictement positif.
- ( ) $-\infty$
  - C'est la limite à gauche : pour $x < 3$, le dénominateur est négatif.
- ( ) $7$
  - $7$ est la limite du numérateur seul.
- ( ) $2$
  - C'est la limite en $+\infty$.

### (b) — Limite à l'infini (S7 · O4)

> Que vaut $\lim\limits_{x \to +\infty} f(x)$ ?

- (X) $2$
  - On met $x$ en évidence : $f(x) = \dfrac{2 + \frac{1}{x}}{1 - \frac{3}{x}}$, qui tend vers $\dfrac{2}{1}$.
- ( ) $+\infty$
  - Le numérateur et le dénominateur tendent tous deux vers $+\infty$ : c'est une indétermination, qu'il faut lever.
- ( ) $1$
  - Une indétermination « $\dfrac{\infty}{\infty}$ » ne vaut pas $1$ : il faut comparer les termes dominants.
- ( ) $-\dfrac{1}{3}$
  - C'est $f(0)$, pas la limite en $+\infty$.

### (c) — Asymptotes (S7 · O5)

> Quelles sont les asymptotes au graphe de $f$ ?

- (X) Les droites d'équations $x = 3$ et $y = 2$
  - La limite infinie en $3$ donne l'asymptote verticale $x = 3$, et la limite $2$ en $+\infty$ donne l'asymptote horizontale $y = 2$.
- ( ) Les droites d'équations $x = 2$ et $y = 3$
  - Les équations sont échangées : l'asymptote verticale est là où le dénominateur s'annule.
- ( ) Les droites d'équations $x = 3$ et $x = -\dfrac{1}{2}$
  - En $-\dfrac{1}{2}$, c'est le numérateur qui s'annule : $f\left(-\dfrac{1}{2}\right) = 0$.
- ( ) La droite d'équation $x = 3$ seulement
  - La limite finie en $+\infty$ donne aussi une asymptote horizontale.

## E3.3 — Vitesse et accélération [site]

> La position d'un objet est $s(t) = 3t^{2} + 2t$, en mètres, où $t$ est le temps en secondes.

### (a) — Vitesse (S7 · O7)

> Que vaut la vitesse $s'(1)$ ?

- (X) $8$ m/s
  - $s'(t) = 6t + 2$, donc $s'(1) = 8$.
- ( ) $5$ m
  - C'est la position $s(1)$, en mètres, pas la vitesse.
- ( ) $6$ m/s
  - On a oublié la contribution du terme $2t$, dont la dérivée vaut $2$.
- ( ) $5$ m/s
  - C'est le taux moyen $T_{[0,1]}(s)$, pas la vitesse en $1$.

### (b) — Dérivée seconde (S7 · O9)

> Que vaut l'accélération $s''(t)$ ?

- (X) $6$ m/s²
  - $s'(t) = 6t + 2$ est la vitesse, et sa dérivée $s''(t) = 6$ est l'accélération, constante.
- ( ) $6t + 2$ m/s
  - C'est la vitesse $s'(t)$ : il faut dériver une seconde fois.
- ( ) $3$ m/s²
  - On a oublié de multiplier par l'exposant $2$.
- ( ) $0$ m/s²
  - On a dérivé trois fois.

---

# Série 4 — Calcul différentiel (séance 8)

Durée : 8 min

## E4.1 — Dériver selon la structure

### (a) — Règle de Leibniz (S8 · O2)

> Soit $f(x) = x^{2}\,e^{x - 1}$. Que vaut $f'(1)$ ?

- (X) $3$
  - $f'(x) = 2x\,e^{x - 1} + x^{2}\,e^{x - 1}$, et $e^{1 - 1} = 1$ : $f'(1) = 2 + 1 = 3$.
- ( ) $2$
  - On n'a dérivé que le facteur $x^{2}$.
- ( ) $1$
  - On n'a dérivé que le facteur $e^{x - 1}$.
- ( ) $3e$
  - On a remplacé $e^{x - 1}$ par $e^{x}$. En $1$, $e^{1 - 1} = e^{0} = 1$.

### (b) — Règle du quotient (S8 · O2)

> Que vaut la dérivée de $f(x) = \dfrac{x}{x^{2} + 1}$ ?

- (X) $\dfrac{1 - x^{2}}{(x^{2} + 1)^{2}}$
  - $f'(x) = \dfrac{1 \cdot (x^{2} + 1) - x \cdot 2x}{(x^{2} + 1)^{2}} = \dfrac{1 - x^{2}}{(x^{2} + 1)^{2}}$.
- ( ) $\dfrac{1}{2x}$
  - On a dérivé le numérateur et le dénominateur séparément.
- ( ) $\dfrac{3x^{2} + 1}{(x^{2} + 1)^{2}}$
  - Erreur de signe au numérateur : on soustrait $x \cdot 2x$.
- ( ) $\dfrac{1 - x^{2}}{x^{2} + 1}$
  - Le dénominateur doit être élevé au carré.

### (c) — Chain rule (S8 · O3)

> Que vaut la dérivée de $f(x) = \cos(x^{2})$ ?

- (X) $-2x\sin(x^{2})$
  - La fonction intérieure est $x^{2}$, de dérivée $2x$. La dérivée de $\cos$ est $-\sin$ : $f'(x) = -\sin(x^{2}) \cdot 2x$.
- ( ) $-\sin(x^{2})$
  - Il manque la dérivée de la fonction intérieure.
- ( ) $-\sin(2x)$
  - On a dérivé la fonction intérieure à la place de la variable : le sinus reçoit $x^{2}$.
- ( ) $2x\sin(x^{2})$
  - Erreur de signe : la dérivée de $\cos$ est $-\sin$.

## E4.2 — Une racine composée [site]

> Soit $f(x) = \sqrt{x^{2} + 9}$.

### (a) — Chain rule (S8 · O3)

> Que vaut $f'(x)$ ?

- (X) $\dfrac{x}{\sqrt{x^{2} + 9}}$
  - La fonction intérieure $x^{2} + 9$ a pour dérivée $2x$, et $\left(\sqrt{y}\right)' = \dfrac{1}{2\sqrt{y}}$ : $f'(x) = \dfrac{2x}{2\sqrt{x^{2} + 9}}$.
- ( ) $\dfrac{1}{2\sqrt{x^{2} + 9}}$
  - Il manque la dérivée de la fonction intérieure.
- ( ) $\dfrac{2x}{\sqrt{x^{2} + 9}}$
  - On a oublié le facteur $\dfrac{1}{2}$ de la dérivée de la racine.
- ( ) $\sqrt{2x}$
  - On a dérivé sous la racine sans appliquer la chain rule.

### (b) — Valeur de la dérivée (S8 · O3)

> Que vaut $f'(4)$ ?

- (X) $\dfrac{4}{5}$
  - $f'(4) = \dfrac{4}{\sqrt{16 + 9}} = \dfrac{4}{5}$.
- ( ) $\dfrac{1}{10}$
  - On a utilisé une dérivée sans la fonction intérieure : $\dfrac{1}{2\sqrt{25}}$.
- ( ) $\dfrac{8}{5}$
  - On a oublié le facteur $\dfrac{1}{2}$ de la dérivée de la racine.
- ( ) $5$
  - C'est $f(4)$, pas $f'(4)$.

### (c) — Domaine de la dérivée (S8 · O1)

> Quel est le domaine de $f'$ ?

- (X) $\mathbb{R}$
  - $x^{2} + 9 \geq 9 > 0$ pour tout réel $x$ : la racine est définie et le dénominateur de $f'(x)$ ne s'annule jamais.
- ( ) $\mathbb{R}^{+}_0$
  - C'est le domaine de la dérivée de $\sqrt{x}$. Ici, la racine porte sur $x^{2} + 9$, qui est toujours strictement positif.
- ( ) $\mathbb{R} \setminus \{-3,\,3\}$
  - $x^{2} + 9$ ne s'annule pas : $x^{2} = -9$ n'a pas de solution réelle.
- ( ) $\mathbb{R}^{+}$
  - Les réels négatifs conviennent aussi : $(-x)^{2} = x^{2}$.

## E4.3 — Une cellule qui grossit

> Le rayon $r$ d'une cellule sphérique augmente de $0{,}1$ µm par minute. Son volume vaut $V = \dfrac{4}{3}\pi r^{3}$.

### (a) — Taux composé (S8 · O6)

> Quelle expression donne la vitesse d'augmentation du volume, $V'(t)$ ?

- (X) $4\pi r^{2} \cdot r'(t)$
  - $V$ dépend de $t$ à travers $r$ : par la chain rule, $V'(t) = \dfrac{4}{3}\pi \cdot 3r^{2} \cdot r'(t)$.
- ( ) $4\pi r^{2}$
  - C'est la dérivée de $V$ par rapport à $r$. Il manque le facteur $r'(t)$.
- ( ) $4\pi r^{2} + r'(t)$
  - La chain rule multiplie par la dérivée de la fonction intérieure, elle ne l'ajoute pas.
- ( ) $\dfrac{4}{3}\pi\big(r'(t)\big)^{3}$
  - On a remplacé $r$ par $r'(t)$ au lieu de dériver.

### (b) — Valeur du taux (S8 · O6)

> À quelle vitesse le volume augmente-t-il quand $r = 5$ µm ?

- (X) $10\pi$ µm³/min
  - $V'(t) = 4\pi \cdot 5^{2} \cdot 0{,}1 = 10\pi$ µm³/min.
- ( ) $100\pi$ µm³/min
  - On a oublié de multiplier par $r'(t) = 0{,}1$ µm/min.
- ( ) $10\pi$ µm/min
  - La valeur est bonne, mais l'unité est fausse : un volume par minute s'exprime en µm³/min.
- ( ) $\dfrac{50}{3}\pi$ µm³/min
  - On a multiplié $V$ par $0{,}1$ sans dériver.

---

# Série finale — Une situation à modéliser

Durée : 8 min

## EF.1 — L'élimination d'un médicament

> Juste après une injection, la concentration d'un médicament dans le sang vaut $80$ mg/L. Elle est ensuite divisée par $2$ toutes les $4$ heures (valeurs choisies). On note $C(t)$ la concentration, en mg/L, $t$ heures après l'injection. On donne $\ln(2) \approx 0{,}69$.

### (a) — Modélisation (S6 · O1)

> Quel modèle décrit $C(t)$ ?

- (X) $C(t) = 80 \cdot 2^{-t/4}$
  - La concentration est divisée par $2$ toutes les $4$ heures : après $t$ heures, elle a été divisée $\dfrac{t}{4}$ fois par $2$. Contrôle : $C(4) = 40$.
- ( ) $C(t) = 80 \cdot 2^{-4t}$
  - Avec ce modèle, la concentration est divisée par $2$ tous les quarts d'heure.
- ( ) $C(t) = 80 - 10t$
  - Ce modèle retire $40$ mg/L toutes les $4$ heures : il est linéaire, et la concentration deviendrait négative après $8$ heures.
- ( ) $C(t) = 80 \cdot 2^{-t}$
  - Avec ce modèle, la concentration est divisée par $2$ toutes les heures.

### (b) — Calcul d'une valeur (S6 · O5)

> Que vaut $C(12)$ ?

- (X) $10$ mg/L
  - $12$ heures font $3$ demi-vies : $C(12) = 80 \cdot 2^{-3} = 10$.
- ( ) $20$ mg/L
  - On a compté $2$ demi-vies au lieu de $3$.
- ( ) $\dfrac{80}{3}$ mg/L
  - On a divisé par le nombre de demi-vies au lieu de diviser $3$ fois par $2$.
- ( ) $-40$ mg/L
  - C'est le résultat du modèle linéaire $80 - 10t$ : une concentration ne peut pas être négative.

### (c) — Résoudre une inéquation (S5 · O1) [site]

> À partir de quand la concentration est-elle inférieure à $5$ mg/L ?

- (X) Après $16$ heures
  - $80 \cdot 2^{-t/4} < 5$ équivaut à $2^{t/4} > 16 = 2^{4}$, donc à $\dfrac{t}{4} > 4$, c'est-à-dire $t > 16$.
- ( ) Après $4$ heures
  - $4$ est le nombre de demi-vies nécessaires, pas le nombre d'heures.
- ( ) Après $64$ heures
  - On a multiplié le facteur $16$ par $4$. C'est l'exposant de $2$, ici $4$, qu'il faut multiplier par $4$.
- ( ) Après $7{,}5$ heures
  - C'est le résultat du modèle linéaire $80 - 10t$.

### (d) — Taux de variation moyen (S7 · O1)

> Que vaut $T_{[0,4]}(C)$ ?

- (X) $-10$ mg/L par heure
  - $T_{[0,4]}(C) = \dfrac{C(4) - C(0)}{4 - 0} = \dfrac{40 - 80}{4} = -10$.
- ( ) $-40$ mg/L par heure
  - $-40$ mg/L est la variation absolue $\Delta_{[0,4]}(C)$ : il faut encore diviser par la durée.
- ( ) $-50\,\%$
  - C'est la variation relative $\Delta^{rel}_{[0,4]}(C)$, pas le taux moyen.
- ( ) $10$ mg/L par heure
  - Erreur de signe : la concentration diminue.

### (e) — Limite et asymptote (S7 · O5) [site]

> Que dit le modèle à long terme ?

- (X) $\lim\limits_{t \to +\infty} C(t) = 0$ : la droite d'équation $y = 0$ est une asymptote horizontale.
  - $2^{-t/4} = \dfrac{1}{2^{t/4}}$ tend vers $0$ quand $t$ tend vers $+\infty$. La concentration devient négligeable sans jamais s'annuler.
- ( ) La concentration s'annule après $8$ heures.
  - Le modèle ne s'annule jamais : après $8$ heures, il reste $20$ mg/L. On a raisonné comme si la diminution était linéaire.
- ( ) La droite d'équation $y = 80$ est une asymptote horizontale.
  - $80$ est la valeur initiale, pas la limite en $+\infty$.
- ( ) Le graphe de $C$ n'a pas d'asymptote.
  - La limite finie en $+\infty$ donne une asymptote horizontale.

### (f) — Taux instantané (S8 · O6)

> Que vaut $C'(4)$ ?

- (X) Environ $-6{,}9$ mg/L par heure
  - $C(t) = 80\,e^{-\frac{\ln(2)}{4}t}$, donc $C'(t) = -\dfrac{\ln(2)}{4} \cdot C(t)$. Avec $C(4) = 40$ : $C'(4) = -\dfrac{0{,}69}{4} \cdot 40 = -6{,}9$.
- ( ) $-10$ mg/L par heure
  - C'est le taux moyen sur $[0,4]$, pas le taux instantané en $4$.
- ( ) Environ $-27{,}6$ mg/L par heure
  - On a oublié de diviser par $4$ : la dérivée de l'exposant $-\dfrac{\ln(2)}{4}t$ vaut $-\dfrac{\ln(2)}{4}$.
- ( ) Environ $6{,}9$ mg/L par heure
  - Erreur de signe : la concentration diminue, donc $C'(4) < 0$.

---

# Série B1 — Langage et raisonnement (séance 1)

## EB1.1 — Une culture de bactéries

> On note $B$ l'ensemble des bactéries d'une culture et, pour $x \in B$, $\alpha(x)$ la proposition « $x$ est résistante à l'antibiotique ».

### (a) — Traduction (S1 · O1)

> Quelle écriture traduit « toutes les bactéries de la culture sont résistantes » ?

- (X) $\forall\, x \in B,\ \alpha(x)$
  - « Toutes » se traduit par $\forall$, et la propriété $\alpha$ porte sur chaque bactérie $x$ de $B$.
- ( ) $\exists\, x \in B,\ \alpha(x)$
  - Cette écriture traduit « au moins une bactérie est résistante ».
- ( ) $\forall\, x \in B,\ \lnot\alpha(x)$
  - Cette écriture traduit « aucune bactérie n'est résistante ».
- ( ) $\exists\, x \in B,\ \lnot\alpha(x)$
  - Cette écriture traduit « au moins une bactérie n'est pas résistante ».

### (b) — Négation (S1 · O2)

> Quelle est la négation de $\forall\, x \in B,\ \alpha(x)$ ?

- (X) $\exists\, x \in B,\ \lnot\alpha(x)$
  - La négation échange $\forall$ et $\exists$, et nie la propriété : il suffit d'une bactérie non résistante pour que « toutes sont résistantes » soit faux.
- ( ) $\forall\, x \in B,\ \lnot\alpha(x)$
  - Cette proposition dit qu'aucune bactérie n'est résistante : elle est bien plus forte que la négation.
- ( ) $\exists\, x \in B,\ \alpha(x)$
  - Le quantificateur a changé, mais la propriété n'a pas été niée.
- ( ) $\lnot\big(\exists\, x \in B,\ \alpha(x)\big)$
  - Cette proposition dit, elle aussi, qu'aucune bactérie n'est résistante.

### (c) — Réfuter (S1 · O3)

> Pour réfuter « toutes les bactéries de la culture sont résistantes », que suffit-il de faire ?

- (X) Trouver une bactérie de la culture qui n'est pas résistante.
  - Un seul contre-exemple suffit à réfuter une affirmation « pour tout ».
- ( ) Montrer qu'aucune bactérie de la culture n'est résistante.
  - C'est beaucoup plus que nécessaire : une seule bactérie non résistante suffit.
- ( ) Trouver une bactérie de la culture qui est résistante.
  - C'est un exemple : il ne contredit pas l'affirmation.
- ( ) Tester les bactéries une à une, jusqu'à la dernière.
  - C'est inutile : dès qu'on trouve une bactérie non résistante, l'affirmation est réfutée.

## EB1.2 — Négations et ensembles

### (a) — Négation d'un énoncé quantifié (S1 · O1)

> Quelle est la négation de $\forall\, x \in \mathbb{R},\ x^{2} \geq 0$ ?

- (X) $\exists\, x \in \mathbb{R},\ x^{2} < 0$
  - La négation échange $\forall$ et $\exists$, et nie la propriété : le contraire de $x^{2} \geq 0$ est $x^{2} < 0$.
- ( ) $\forall\, x \in \mathbb{R},\ x^{2} < 0$
  - Le quantificateur n'a pas changé. Pour contredire « pour tout », il suffit d'un seul $x$.
- ( ) $\exists\, x \in \mathbb{R},\ x^{2} \leq 0$
  - Le contraire de $\geq$ est $<$, pas $\leq$ : l'égalité $x^{2} = 0$ ne contredit pas $x^{2} \geq 0$.
- ( ) $\exists\, x \in \mathbb{R},\ x^{2} \geq 0$
  - Seul le quantificateur a changé. La propriété doit aussi être niée.

### (b) — Négation d'une disjonction (S1 · O2)

> Quelle proposition est équivalente à $\lnot(\alpha \lor \beta)$ ?

- (X) $\lnot\alpha \land \lnot\beta$
  - Nier « $\alpha$ ou $\beta$ », c'est dire qu'aucune des deux n'est vraie : le $\lor$ devient un $\land$ et chaque proposition est niée.
- ( ) $\lnot\alpha \lor \lnot\beta$
  - C'est la négation de $\alpha \land \beta$. Le connecteur doit changer.
- ( ) $\lnot\alpha \lor \beta$
  - Seule $\alpha$ a été niée, et le connecteur n'a pas changé.
- ( ) $\alpha \land \beta$
  - Le connecteur a changé, mais les propositions n'ont pas été niées.

### (c) — Différence d'ensembles (S1 · O2)

> Soit $A = \{1, 2, 3, 4, 6, 12\}$ l'ensemble des diviseurs de $12$ et $D = \{1, 2, 4, 8\}$ celui des diviseurs de $8$. Quel est l'ensemble $A \setminus D$ ?

- (X) $\{3, 6, 12\}$
  - On garde les éléments de $A$ qui n'appartiennent pas à $D$.
- ( ) $\{8\}$
  - C'est $D \setminus A$ : l'ordre est inversé.
- ( ) $\{1, 2, 4\}$
  - Ce sont les éléments communs à $A$ et à $D$, ceux qu'on retire justement.
- ( ) $\{3, 6, 8, 12\}$
  - $8$ n'est pas un élément de $A$ : il ne peut pas appartenir à $A \setminus D$.

### (d) — Inclusion (S1 · O2)

> Avec $A = \{1, 2, 3, 4, 6, 12\}$ et $D = \{1, 2, 4, 8\}$, quelle affirmation est correcte ?

- (X) $D \subseteq A$ est faux : $8$ appartient à $D$, mais pas à $A$.
  - Pour que $D \subseteq A$, il faut que chaque élément de $D$ appartienne à $A$. Le contre-exemple $8$ suffit à le réfuter.
- ( ) $D \subseteq A$ est vrai : $1$, $2$ et $4$ appartiennent à $A$.
  - Il faut que tous les éléments de $D$ appartiennent à $A$, y compris $8$.
- ( ) $A \subseteq D$ est vrai.
  - $3$ appartient à $A$, mais pas à $D$.
- ( ) $D \subseteq A$ est faux, car $A$ a plus d'éléments que $D$.
  - Le nombre d'éléments ne décide pas d'une inclusion : seule compte l'appartenance de chaque élément.

## EB1.3 — Démontrer ou réfuter

### (a) — Exemple ou preuve (S1 · O3)

> Pour l'affirmation « pour tout naturel $n$, $n^{2} + n$ est pair », on vérifie qu'elle est vraie pour $n = 1$, $n = 2$ et $n = 3$. Qu'a-t-on fait ?

- (X) On a donné des exemples, pas une preuve.
  - Trois cas vérifiés ne disent rien des autres naturels. Une preuve traite un $n$ quelconque, par exemple en écrivant $n^{2} + n = n(n + 1)$, produit de deux naturels consécutifs.
- ( ) On a démontré l'affirmation.
  - Une affirmation « pour tout » ne se démontre pas par des exemples, aussi nombreux soient-ils.
- ( ) On a réfuté l'affirmation.
  - Réfuter demande un contre-exemple : une valeur de $n$ pour laquelle $n^{2} + n$ est impair. On n'en a trouvé aucune.
- ( ) On n'a rien appris sur l'affirmation.
  - Les exemples ne prouvent rien, mais ils rendent l'affirmation plausible et peuvent suggérer une preuve.

### (b) — Trouver un contre-exemple (S1 · O2)

> L'affirmation $\forall\, x \in \mathbb{R},\ x^{2} > x$ est fausse. Quelle valeur de $x$ est un contre-exemple ?

- (X) $x = \dfrac{1}{2}$
  - $\left(\dfrac{1}{2}\right)^{2} = \dfrac{1}{4}$, qui n'est pas strictement supérieur à $\dfrac{1}{2}$.
- ( ) $x = -\dfrac{1}{2}$
  - $\left(-\dfrac{1}{2}\right)^{2} = \dfrac{1}{4} > -\dfrac{1}{2}$ : l'affirmation est vraie pour cette valeur.
- ( ) $x = 2$
  - $2^{2} = 4 > 2$ : l'affirmation est vraie pour cette valeur.
- ( ) $x = -1$
  - $(-1)^{2} = 1 > -1$ : l'affirmation est vraie pour cette valeur.

### (c) — Démontrer une existence (S1 · O3)

> Pour démontrer $\exists\, x \in \mathbb{R},\ x^{2} = 2x$, que suffit-il de faire ?

- (X) Donner une valeur qui convient, par exemple $x = 2$.
  - Pour une affirmation « il existe », un seul exemple vérifié suffit : $2^{2} = 4 = 2 \cdot 2$.
- ( ) Vérifier l'égalité pour tous les réels.
  - Ce serait nécessaire pour « pour tout », et c'est d'ailleurs faux : $1^{2} \neq 2 \cdot 1$.
- ( ) Trouver un contre-exemple.
  - Un contre-exemple sert à réfuter une affirmation « pour tout » ; ici, on veut démontrer une existence.
- ( ) Rien : l'égalité n'est pas vraie pour tous les réels, donc l'affirmation est fausse.
  - « Il existe » demande seulement que l'égalité soit vraie pour au moins un réel.

---

# Série B2 — Calcul fiable et trigonométrie (séance 2)

## EB2.1 — Calculer sans calculatrice

### (a) — Puissances (S2 · O1)

> Que vaut $\dfrac{2^{3} \cdot 2^{-5}}{2^{-4}}$ ?

- (X) $4$
  - $2^{3 + (-5) - (-4)} = 2^{2} = 4$.
- ( ) $\dfrac{1}{64}$
  - On a soustrait $4$ au lieu de $-4$ : $2^{3 - 5 - 4} = 2^{-6}$. Diviser par $2^{-4}$ revient à multiplier par $2^{4}$.
- ( ) $\dfrac{1}{4}$
  - On a oublié le dénominateur : $2^{3 - 5} = 2^{-2}$.
- ( ) $16$
  - Le signe de $-5$ s'est perdu : $2^{3 + 5 - 4} = 2^{4}$.

### (b) — Fractions (S2 · O1)

> Que vaut $\left(\dfrac{2}{3} - \dfrac{1}{4}\right) \div \dfrac{5}{6}$ ?

- (X) $\dfrac{1}{2}$
  - $\dfrac{2}{3} - \dfrac{1}{4} = \dfrac{8}{12} - \dfrac{3}{12} = \dfrac{5}{12}$. Diviser par $\dfrac{5}{6}$, c'est multiplier par $\dfrac{6}{5}$ : $\dfrac{5}{12} \cdot \dfrac{6}{5} = \dfrac{1}{2}$.
- ( ) $\dfrac{25}{72}$
  - On a multiplié par $\dfrac{5}{6}$ au lieu de diviser.
- ( ) $\dfrac{1}{10}$
  - On a soustrait les numérateurs sans réduire au même dénominateur : $\dfrac{2}{3} - \dfrac{1}{4}$ vaut $\dfrac{5}{12}$, pas $\dfrac{1}{12}$.
- ( ) $2$
  - Le quotient est inversé : on a calculé $\dfrac{5}{6} \div \dfrac{5}{12}$.

### (c) — Pourcentage (S2 · O2)

> Que vaut $0{,}4\,\%$ de $250$ ?

- (X) $1$
  - $0{,}4\,\% = \dfrac{0{,}4}{100} = 0{,}004$, et $0{,}004 \cdot 250 = 1$.
- ( ) $100$
  - On a calculé $0{,}4 \cdot 250$, c'est-à-dire $40\,\%$ de $250$.
- ( ) $10$
  - C'est $4\,\%$ de $250$ : un facteur $10$ de trop.
- ( ) $0{,}1$
  - C'est $0{,}04\,\%$ de $250$ : un facteur $10$ de moins.

## EB2.2 — Une solution saline

> Une solution saline à $0{,}9\,\%$ contient $0{,}9$ g de sel pour $100$ g de solution.

### (a) — Masse de sel (S2 · O2)

> Quelle masse de sel contiennent $500$ g de cette solution ?

- (X) $4{,}5$ g
  - $0{,}9\,\%$ de $500$ g : $0{,}009 \cdot 500 = 4{,}5$ g.
- ( ) $0{,}45$ g
  - Il manque un facteur $10$ : $500$ g, c'est $5$ fois $100$ g, donc $5 \cdot 0{,}9 = 4{,}5$ g.
- ( ) $45$ g
  - Un facteur $10$ de trop : $45$ g, ce serait $9\,\%$ de $500$ g.
- ( ) $450$ g
  - On a oublié de diviser par $100$ : $0{,}9\,\% = 0{,}009$.

### (b) — Dilution (S2 · O3)

> On ajoute de l'eau à ces $500$ g de solution jusqu'à obtenir $1000$ g. Quelle est la nouvelle concentration ?

- (X) $0{,}45\,\%$
  - La masse de sel ne change pas : $4{,}5$ g pour $1000$ g de solution, soit $0{,}45\,\%$.
- ( ) $0{,}9\,\%$
  - L'eau ajoutée dilue la solution : la concentration diminue.
- ( ) $1{,}8\,\%$
  - On a multiplié par $2$ au lieu de diviser : la même masse de sel est répartie dans deux fois plus de solution.
- ( ) $0{,}4\,\%$
  - On a soustrait $0{,}5$ au lieu de diviser par $2$.

### (c) — Fraction et pourcentage (S2 · O2)

> Quelle fraction est égale à $0{,}45\,\%$ ?

- (X) $\dfrac{9}{2000}$
  - $0{,}45\,\% = \dfrac{0{,}45}{100} = \dfrac{45}{10\,000} = \dfrac{9}{2000}$.
- ( ) $\dfrac{9}{20}$
  - C'est $45\,\%$.
- ( ) $\dfrac{9}{200}$
  - C'est $4{,}5\,\%$.
- ( ) $\dfrac{9}{20\,000}$
  - C'est $0{,}045\,\%$.

## EB2.3 — Ordres de grandeur et trigonométrie

### (a) — Ordre de grandeur (S2 · O3)

> Une cellule mesure environ $10$ µm de diamètre. Combien de cellules faut-il aligner pour couvrir $1$ cm ?

- (X) $1000$
  - $1$ cm $= 10$ mm $= 10^{4}$ µm, et $\dfrac{10^{4}}{10} = 10^{3}$.
- ( ) $100$
  - On a pris $1$ cm $= 10^{3}$ µm. Or $1$ mm $= 1000$ µm, et $1$ cm $= 10$ mm.
- ( ) $10\,000$
  - C'est le nombre de micromètres dans $1$ cm : il faut encore diviser par le diamètre d'une cellule.
- ( ) $100\,000$
  - On a converti $1$ m $= 10^{6}$ µm au lieu de $1$ cm.

### (b) — Cercle trigonométrique (S2 · O4)

> Que vaut $\cos\left(\dfrac{2\pi}{3}\right)$ ?

- (X) $-\dfrac{1}{2}$
  - $\dfrac{2\pi}{3}$ est dans le deuxième quadrant, où le cosinus est négatif. L'angle associé est $\dfrac{\pi}{3}$, de cosinus $\dfrac{1}{2}$.
- ( ) $\dfrac{1}{2}$
  - La valeur absolue est bonne, mais le cosinus est négatif dans le deuxième quadrant.
- ( ) $-\dfrac{\sqrt{3}}{2}$
  - C'est $\cos\left(\dfrac{5\pi}{6}\right)$ : on a confondu $\dfrac{\pi}{3}$ et $\dfrac{\pi}{6}$.
- ( ) $\dfrac{\sqrt{3}}{2}$
  - C'est $\sin\left(\dfrac{2\pi}{3}\right)$ : on a lu l'ordonnée au lieu de l'abscisse.

### (c) — Valeurs remarquables (S2 · O4)

> Que vaut $\sin\left(\dfrac{\pi}{6}\right) + \cos\left(\dfrac{\pi}{3}\right)$ ?

- (X) $1$
  - $\sin\left(\dfrac{\pi}{6}\right) = \dfrac{1}{2}$ et $\cos\left(\dfrac{\pi}{3}\right) = \dfrac{1}{2}$.
- ( ) $\sqrt{3}$
  - On a pris $\dfrac{\sqrt{3}}{2}$ pour les deux valeurs : c'est $\cos\left(\dfrac{\pi}{6}\right)$ et $\sin\left(\dfrac{\pi}{3}\right)$.
- ( ) $\dfrac{1 + \sqrt{3}}{2}$
  - Une des deux valeurs est fausse : relis-les sur le cercle trigonométrique.
- ( ) $\dfrac{1}{2}$
  - On n'a compté qu'un des deux termes.

---

# Série B3 — Équations, proportions et géométrie analytique (séance 3)

## EB3.1 — Préparer un mélange

> Pour préparer $10$ mL d'une solution à $32\,\%$, on mélange $x$ mL d'une solution à $20\,\%$ et $y$ mL d'une solution à $50\,\%$.

### (a) — Mise en équation (S3 · O1)

> Quel système traduit la situation ?

- (X) $\begin{cases} x + y = 10, \\ 0{,}2\,x + 0{,}5\,y = 3{,}2. \end{cases}$
  - La première équation porte sur les volumes. La seconde porte sur le produit dissous : $20\,\%$ de $x$, plus $50\,\%$ de $y$, doivent donner $32\,\%$ de $10$ mL, soit $3{,}2$ mL.
- ( ) $\begin{cases} x + y = 10, \\ 0{,}2\,x + 0{,}5\,y = 32. \end{cases}$
  - Le second membre doit être $32\,\%$ de $10$ mL, soit $3{,}2$, et non $32$.
- ( ) $\begin{cases} x + y = 32, \\ 0{,}2\,x + 0{,}5\,y = 10. \end{cases}$
  - Les seconds membres sont échangés : le volume total vaut $10$ mL.
- ( ) $\begin{cases} x + y = 10, \\ 20\,x + 50\,y = 32. \end{cases}$
  - Il faut comparer des quantités de produit : $20\,x + 50\,y$ doit valoir $32 \cdot 10 = 320$, pas $32$.

### (b) — Résolution (S3 · O2)

> Quelle est la solution du système ?

- (X) $x = 6$ et $y = 4$
  - De $x = 10 - y$, on tire $0{,}2(10 - y) + 0{,}5\,y = 3{,}2$, soit $2 + 0{,}3\,y = 3{,}2$, donc $y = 4$ et $x = 6$.
- ( ) $x = 4$ et $y = 6$
  - Les valeurs sont échangées : $0{,}2 \cdot 4 + 0{,}5 \cdot 6 = 3{,}8 \neq 3{,}2$.
- ( ) $x = 5$ et $y = 5$
  - Un mélange moitié-moitié donne $35\,\%$, pas $32\,\%$ : $0{,}2 \cdot 5 + 0{,}5 \cdot 5 = 3{,}5$.
- ( ) $x = 7$ et $y = 3$
  - $0{,}2 \cdot 7 + 0{,}5 \cdot 3 = 2{,}9 \neq 3{,}2$.

### (c) — Interpréter la solution (S3 · O3)

> On veut maintenant $10$ mL d'une solution à $60\,\%$, avec les mêmes solutions de départ. Que donne le système ?

- (X) Une solution avec $x < 0$ : ce mélange est impossible.
  - Le système donne $y = \dfrac{40}{3}$ et $x = -\dfrac{10}{3}$. Un volume ne peut pas être négatif : en mélangeant des solutions à $20\,\%$ et à $50\,\%$, on ne dépasse jamais $50\,\%$.
- ( ) $x = 0$ et $y = 10$
  - Avec la seule solution à $50\,\%$, on obtient $50\,\%$, pas $60\,\%$.
- ( ) Aucune solution : le système n'en a pas.
  - Le système a une solution, $x = -\dfrac{10}{3}$ et $y = \dfrac{40}{3}$ ; c'est son sens dans le contexte qui pose problème.
- ( ) $x = 2$ et $y = 8$
  - $0{,}2 \cdot 2 + 0{,}5 \cdot 8 = 4{,}4$ : ce mélange est à $44\,\%$.

## EB3.2 — Droites

### (a) — Droite par deux points (S3 · O4)

> Quelle est l'équation de la droite passant par $(1, 2)$ et $(3, 8)$ ?

- (X) $y = 3x - 1$
  - La pente vaut $\dfrac{8 - 2}{3 - 1} = 3$. La droite passe par $(1, 2)$, donc l'ordonnée à l'origine vaut $2 - 3 \cdot 1 = -1$.
- ( ) $y = 3x + 2$
  - On a pris l'ordonnée du premier point comme ordonnée à l'origine. Or $(1, 2)$ n'est pas sur l'axe vertical.
- ( ) $y = \dfrac{1}{3}x + \dfrac{5}{3}$
  - Le quotient est inversé : la pente est la variation de $y$ divisée par la variation de $x$.
- ( ) $y = 6x - 4$
  - On a oublié de diviser par la variation de $x$, qui vaut $2$.

### (b) — Intersection de deux droites (S3 · O4)

> En quel point les droites d'équations $y = 3x - 1$ et $y = -x + 7$ se coupent-elles ?

- (X) $(2, 5)$
  - $3x - 1 = -x + 7$ donne $4x = 8$, donc $x = 2$, puis $y = 3 \cdot 2 - 1 = 5$.
- ( ) $(5, 2)$
  - Les coordonnées sont échangées.
- ( ) $(4, 11)$
  - Erreur en regroupant les termes en $x$ : $3x - 1 = -x + 7$ donne $3x + x = 8$, pas $3x - x = 8$.
- ( ) $(0, 7)$
  - C'est le point d'intersection de la seconde droite avec l'axe des ordonnées.

### (c) — Intersection avec l'axe des abscisses (S3 · O4)

> En quel point la droite d'équation $y = 3x - 1$ coupe-t-elle l'axe des abscisses ?

- (X) $\left(\dfrac{1}{3}, 0\right)$
  - Sur l'axe des abscisses, $y = 0$ : $3x - 1 = 0$ donne $x = \dfrac{1}{3}$.
- ( ) $(0, -1)$
  - C'est l'intersection avec l'axe des ordonnées.
- ( ) $\left(-\dfrac{1}{3}, 0\right)$
  - Erreur de signe : $3x = 1$ donne $x = \dfrac{1}{3}$.
- ( ) $(3, 0)$
  - $3$ est la pente, pas l'abscisse du point.

## EB3.3 — Équations et inéquations

### (a) — Équation du premier degré (S3 · O2)

> Quelle est la solution de $3(x - 2) = x + 4$ ?

- (X) $x = 5$
  - $3x - 6 = x + 4$, donc $2x = 10$.
- ( ) $x = 3$
  - Le $3$ n'a pas été distribué : $3x - 2 = x + 4$ donne $2x = 6$.
- ( ) $x = 10$
  - On s'est arrêté à $2x = 10$ sans diviser par $2$.
- ( ) $x = -1$
  - En passant $-6$ dans l'autre membre, on a gardé son signe : $2x = 4 - 6$.

### (b) — Inéquation (S3 · O2)

> Quelles sont les solutions de $-2x + 1 > 7$ ?

- (X) $x < -3$
  - $-2x > 6$, puis on divise par $-2$, qui est négatif : le sens de l'inégalité change.
- ( ) $x > -3$
  - On a divisé par $-2$ sans changer le sens de l'inégalité.
- ( ) $x < 3$
  - Erreur de signe dans la division : $\dfrac{6}{-2} = -3$.
- ( ) $x < -4$
  - On a ajouté $1$ au lieu de le soustraire : $-2x > 8$.

### (c) — Second degré (S3 · O5)

> Quelles sont les solutions de $2x^{2} - 3x + 1 = 0$ ?

- (X) $\dfrac{1}{2}$ et $1$
  - $\Delta = (-3)^{2} - 4 \cdot 2 \cdot 1 = 1$, donc $x = \dfrac{3 \pm 1}{4}$.
- ( ) $-\dfrac{1}{2}$ et $-1$
  - Erreur sur le signe de $b$ : $b = -3$, donc $-b = 3$.
- ( ) $1$ et $2$
  - On a divisé par $a$ au lieu de $2a$ : $\dfrac{3 \pm 1}{2}$.
- ( ) Aucune solution réelle
  - $\Delta = 1 > 0$. On a sans doute calculé $-3^{2} = -9$ au lieu de $(-3)^{2} = 9$.

### (d) — Signe du discriminant (S3 · O5)

> Pour quelles valeurs de $k$ l'équation $x^{2} - 4x + k = 0$ a-t-elle deux solutions réelles distinctes ?

- (X) $k < 4$
  - Il faut $\Delta = 16 - 4k > 0$, c'est-à-dire $k < 4$.
- ( ) $k > 4$
  - Le sens de l'inégalité est inversé : $16 - 4k > 0$ donne $k < 4$.
- ( ) $k = 4$
  - Pour $k = 4$, $\Delta = 0$ : l'équation n'a qu'une solution.
- ( ) $k < 16$
  - On a oublié le facteur $4$ : $\Delta = (-4)^{2} - 4 \cdot 1 \cdot k = 16 - 4k$.

---

# Série B4 — Vecteurs et systèmes de coordonnées (séance 4)

## EB4.1 — Calculer avec des vecteurs

### (a) — Combinaison de vecteurs (S4 · O2)

> Soit $\vec u = (2, -1)$ et $\vec v = (1, 3)$. Que vaut $2\vec u - \vec v$ ?

- (X) $(3, -5)$
  - $2\vec u = (4, -2)$, puis $(4 - 1, -2 - 3)$.
- ( ) $(5, 1)$
  - On a additionné : $(4 + 1, -2 + 3)$.
- ( ) $(3, -4)$
  - Le facteur $2$ n'a été appliqué qu'à la première composante : $(4 - 1, -1 - 3)$.
- ( ) $(-3, 5)$
  - C'est $\vec v - 2\vec u$ : l'ordre de la soustraction est inversé.

### (b) — Produit scalaire (S4 · O2)

> Soit $\vec u = (2, -1)$ et $\vec v = (1, 3)$. Que vaut $\vec u \cdot \vec v$ ?

- (X) $-1$
  - $2 \cdot 1 + (-1) \cdot 3 = 2 - 3 = -1$.
- ( ) $(2, -3)$
  - Le produit scalaire est un nombre, pas un vecteur : on additionne les produits des composantes.
- ( ) $5$
  - Erreur de signe : $(-1) \cdot 3 = -3$.
- ( ) $7$
  - On a multiplié les composantes en croix : $2 \cdot 3 - (-1) \cdot 1$.

### (c) — Norme (S4 · O3)

> Que vaut $\left\Vert \vec w \right\Vert$ pour $\vec w = (3, -4)$ ?

- (X) $5$
  - $\left\Vert \vec w \right\Vert = \sqrt{3^{2} + (-4)^{2}} = \sqrt{25}$.
- ( ) $7$
  - On a additionné les valeurs absolues des composantes.
- ( ) $-1$
  - On a additionné les composantes. Une norme n'est jamais négative.
- ( ) $25$
  - On a oublié la racine carrée.

## EB4.2 — Le trajet d'une fourmi

> Une fourmi part du point $O$, parcourt $3$ m vers l'est, puis $4$ m vers le nord. L'axe des abscisses est orienté vers l'est, l'axe des ordonnées vers le nord, et l'unité est le mètre.

### (a) — Vecteur déplacement (S4 · O1)

> Quelles sont les coordonnées du vecteur déplacement total de la fourmi ?

- (X) $(3, 4)$
  - Le déplacement total est la somme des deux déplacements : $(3, 0) + (0, 4) = (3, 4)$.
- ( ) $(4, 3)$
  - Les composantes sont échangées : l'est correspond aux abscisses.
- ( ) $(7, 0)$
  - On a additionné les longueurs, alors que les deux déplacements n'ont pas la même direction.
- ( ) $(3, -4)$
  - Le nord correspond aux ordonnées positives.

### (b) — Distance (S4 · O3)

> À quelle distance de $O$ la fourmi se trouve-t-elle ?

- (X) $5$ m
  - C'est la norme du déplacement total : $\sqrt{3^{2} + 4^{2}} = \sqrt{25} = 5$.
- ( ) $7$ m
  - C'est la longueur du trajet, pas la distance à $O$.
- ( ) $25$ m
  - On a oublié la racine carrée.
- ( ) $1$ m
  - On a soustrait les longueurs : la norme se calcule avec les carrés des composantes.

### (c) — Vecteur opposé (S4 · O2)

> Quel vecteur ramène la fourmi en $O$ en ligne droite ?

- (X) $(-3, -4)$
  - C'est l'opposé du déplacement total : $(3, 4) + (-3, -4) = (0, 0)$.
- ( ) $(3, 4)$
  - C'est le déplacement aller : il éloigne encore la fourmi de $O$.
- ( ) $(-3, 4)$
  - Seule la première composante a changé de signe.
- ( ) $(4, 3)$
  - Les composantes sont échangées, et le sens n'est pas inversé.

## EB4.3 — Produits de vecteurs

### (a) — Vecteurs orthogonaux (S4 · O2)

> Pour quelle valeur de $k$ les vecteurs $(2, k)$ et $(3, -6)$ sont-ils orthogonaux ?

- (X) $k = 1$
  - Le produit scalaire doit être nul : $2 \cdot 3 + k \cdot (-6) = 6 - 6k = 0$.
- ( ) $k = -4$
  - C'est la valeur pour laquelle les vecteurs sont colinéaires, pas orthogonaux.
- ( ) $k = -1$
  - Erreur de signe : $k \cdot (-6) = -6k$.
- ( ) $k = 0$
  - $(2, 0) \cdot (3, -6) = 6 \neq 0$.

### (b) — Produit vectoriel (S4 · O2)

> Que vaut $(1, 0, 0) \times (0, 1, 0)$ ?

- (X) $(0, 0, 1)$
  - Les composantes valent $0 \cdot 0 - 0 \cdot 1 = 0$, $0 \cdot 0 - 1 \cdot 0 = 0$ et $1 \cdot 1 - 0 \cdot 0 = 1$. Le résultat est orthogonal aux deux vecteurs.
- ( ) $0$
  - C'est le produit scalaire de ces deux vecteurs. Le produit vectoriel est un vecteur.
- ( ) $(0, 0, -1)$
  - C'est $(0, 1, 0) \times (1, 0, 0)$ : échanger les facteurs change le sens du résultat.
- ( ) $(1, 1, 0)$
  - On a additionné les deux vecteurs.

### (c) — Travail d'une force (S4 · O2)

> Une force $\vec F = (2, 1)$, en newtons, déplace un objet selon le vecteur $\vec d = (3, -2)$, en mètres. Le travail de la force vaut $W = \vec F \cdot \vec d$. Que vaut $W$ ?

- (X) $4$ J
  - $W = 2 \cdot 3 + 1 \cdot (-2) = 6 - 2 = 4$.
- ( ) $8$ J
  - Erreur de signe : $1 \cdot (-2) = -2$.
- ( ) $(6, -2)$
  - Le produit scalaire est un nombre, pas un vecteur : on additionne les produits des composantes.
- ( ) $-7$ J
  - On a multiplié les composantes en croix : $2 \cdot (-2) - 1 \cdot 3$.

---

# Série BF — Une situation à modéliser (séances 1 à 3)

## EBF.1 — Deux plants qui grandissent

> Deux plants poussent côte à côte. Le premier mesure $10$ cm et grandit de $2$ cm par semaine ; le second mesure $4$ cm et grandit de $3{,}5$ cm par semaine. On note $h_1(s)$ et $h_2(s)$ leurs hauteurs, en cm, après $s$ semaines.

### (a) — Modélisation (S3 · O1)

> Quelle expression donne $h_1(s)$ ?

- (X) $h_1(s) = 10 + 2s$
  - On part de $10$ cm et on ajoute $2$ cm par semaine.
- ( ) $h_1(s) = 2 + 10s$
  - La hauteur initiale et la croissance hebdomadaire sont échangées : $h_1(0)$ vaudrait $2$.
- ( ) $h_1(s) = 12s$
  - On a additionné la hauteur initiale et la croissance hebdomadaire : $h_1(0)$ vaudrait $0$.
- ( ) $h_1(s) = 10 + s$
  - Le plant grandit de $2$ cm par semaine, pas de $1$ cm.

### (b) — Résoudre une équation (S3 · O2)

> Après combien de semaines les deux plants ont-ils la même hauteur ?

- (X) $4$
  - $10 + 2s = 4 + 3{,}5\,s$ donne $6 = 1{,}5\,s$, donc $s = 4$.
- ( ) $6$
  - $6$ cm est l'écart initial : il faut le diviser par l'écart de croissance, $1{,}5$ cm par semaine.
- ( ) $1{,}5$
  - $1{,}5$ cm par semaine est l'écart de croissance, pas une durée.
- ( ) $12$
  - On a divisé $6$ par $0{,}5$ au lieu de $1{,}5$.

### (c) — Interpréter la solution (S3 · O3)

> Quelle hauteur les deux plants ont-ils alors ?

- (X) $18$ cm
  - $h_1(4) = 10 + 2 \cdot 4 = 18$, et $h_2(4) = 4 + 3{,}5 \cdot 4 = 18$ : le contrôle confirme la réponse.
- ( ) $14$ cm
  - On a ajouté $s$ au lieu de $2s$ : $10 + 4$.
- ( ) $8$ cm
  - C'est ce que le premier plant a gagné, pas sa hauteur.
- ( ) $12$ cm
  - On a mélangé les deux plants : $4 + 2 \cdot 4$.

### (d) — Pourcentage (S2 · O2)

> De combien de pourcents le premier plant a-t-il grandi pendant ces $4$ semaines ?

- (X) $80\,\%$
  - Il a gagné $8$ cm sur $10$ cm : $\dfrac{8}{10} = 80\,\%$.
- ( ) $8\,\%$
  - On a divisé par $100$ au lieu de diviser par la hauteur initiale.
- ( ) $44\,\%$
  - On a divisé par la hauteur finale, $18$ cm : un pourcentage d'augmentation se rapporte à la valeur initiale.
- ( ) $180\,\%$
  - C'est la hauteur finale exprimée en pourcentage de la hauteur initiale, pas l'augmentation.

### (e) — Démontrer une affirmation (S1 · O2)

> L'affirmation $\forall\, s \geq 4,\ h_2(s) \geq h_1(s)$ est-elle vraie ?

- (X) Oui : $h_2(s) - h_1(s) = 1{,}5\,(s - 4) \geq 0$ pour tout $s \geq 4$.
  - Le calcul littéral traite toutes les valeurs de $s$ à la fois : c'est une preuve.
- ( ) Non : en $s = 0$, $h_2(0) < h_1(0)$.
  - $s = 0$ n'est pas concerné : l'affirmation porte seulement sur $s \geq 4$.
- ( ) Oui, car elle est vérifiée pour $s = 4$ et pour $s = 10$.
  - Deux exemples ne démontrent pas une affirmation « pour tout ».
- ( ) On ne peut pas le savoir sans tester toutes les valeurs de $s$.
  - Un calcul littéral permet de conclure pour toutes les valeurs à la fois.

---

# Série C1 — Exploiter la dérivée : variations, optimisation et approximation (séance 9)

## EC1.1 — Étudier une fonction

> Soit $f(x) = 2x^{3} - 9x^{2} + 12x$, définie sur $\mathbb{R}$.

### (a) — Sens de variation (S9 · O1)

> Sur quel intervalle $f$ est-elle décroissante ?

- (X) $[1,\,2]$
  - $f'(x) = 6x^{2} - 18x + 12 = 6(x - 1)(x - 2)$. Cette expression du second degré est convexe : elle est négative entre ses racines $1$ et $2$, donc $f$ est décroissante sur $[1,\,2]$.
- ( ) $]-\infty,\,1] \cup [2,\,+\infty[$
  - Le signe est inversé : $f'$ est positive à l'extérieur de ses racines, donc $f$ est croissante sur $]-\infty,\,1]$ et sur $[2,\,+\infty[$.
- ( ) $\left]-\infty,\,\dfrac{3}{2}\right]$
  - On a étudié le signe de $f''(x) = 12x - 18$, négatif sur $\left]-\infty,\,\dfrac{3}{2}\right[$ : c'est la concavité de $f$, pas son sens de variation.
- ( ) $[-2,\,-1]$
  - On a changé le signe des racines de $6(x - 1)(x - 2)$ : elles valent $1$ et $2$.

### (b) — Extremum local (S9 · O2)

> Quel est le maximum local de $f$ ?

- (X) Valeur $5$, atteinte en $x = 1$
  - $f'$ passe de positive à négative en $x = 1$ : c'est un maximum local, de valeur $f(1) = 2 - 9 + 12 = 5$.
- ( ) Valeur $1$, atteinte en $x = 5$
  - La position et la valeur sont échangées : le maximum est atteint en $x = 1$, et il vaut $5$.
- ( ) Valeur $4$, atteinte en $x = 2$
  - En $x = 2$, $f'$ passe de négative à positive : c'est le minimum local, pas le maximum.
- ( ) Valeur $0$, atteinte en $x = 1$
  - $0$ est la valeur de $f'(1)$, pas celle de $f(1)$.

### (c) — Extremum global sur un intervalle (S9 · O3)

> Quel est le maximum global de $f$ sur $[0,\,3]$ ?

- (X) Valeur $9$, atteinte en $x = 3$
  - Sur $[0,\,3]$, les candidats sont les bornes et les points critiques : $f(0) = 0$, $f(1) = 5$, $f(2) = 4$ et $f(3) = 9$. Le maximum global est $9$, atteint en la borne $x = 3$.
- ( ) Valeur $5$, atteinte en $x = 1$
  - C'est le maximum local, mais $f(3) = 9$ est plus grand : on a oublié de comparer avec les bornes.
- ( ) Valeur $12$, atteinte en $x = 3$
  - $12$ est la valeur de $f'(3)$, pas celle de $f(3)$.
- ( ) Valeur $0$, atteinte en $x = 0$
  - C'est le minimum global : $f(0) = 0$ est la plus petite des valeurs, pas la plus grande.

### (d) — Point d'inflexion (S9 · O4)

> Quelles sont les coordonnées du point d'inflexion du graphe de $f$ ?

- (X) $\left(\dfrac{3}{2},\,\dfrac{9}{2}\right)$
  - $f''(x) = 12x - 18$ s'annule en $\dfrac{3}{2}$ en changeant de signe, et $f\left(\dfrac{3}{2}\right) = \dfrac{27}{4} - \dfrac{81}{4} + 18 = \dfrac{9}{2}$.
- ( ) $\left(\dfrac{3}{2},\,0\right)$
  - $0$ est la valeur de $f''\left(\dfrac{3}{2}\right)$ : l'ordonnée du point du graphe est $f\left(\dfrac{3}{2}\right)$.
- ( ) $(1,\,5)$
  - C'est le maximum local, qui se lit sur le signe de $f'$ : l'inflexion se lit sur celui de $f''$.
- ( ) $(2,\,4)$
  - C'est le minimum local : $f''$ ne change pas de signe en $2$, où elle vaut $6 > 0$.

## EC1.2 — Un rendement durable

> Dans un lac qui ne peut pas nourrir plus de $800$ poissons, la vitesse de croissance de la population est modélisée par $g(N) = 0{,}5\,N\left(1 - \dfrac{N}{800}\right)$, où $N$ est l'effectif et $g(N)$ le nombre de poissons gagnés par an (valeurs choisies). Si l'on pêche chaque année exactement $g(N)$ poissons, l'effectif reste constant.

### (a) — Domaine (S9 · O5)

> Quelles valeurs de $N$ ont un sens dans ce problème ?

- (X) $[0,\,800]$
  - Un effectif n'est pas négatif, et le lac ne peut pas nourrir plus de $800$ poissons.
- ( ) $[0,\,+\infty[$
  - On a oublié la contrainte de capacité du lac : $N \leq 800$.
- ( ) $[0,\,400]$
  - $400$ est l'effectif pour lequel $g$ est maximale, pas la capacité du lac.
- ( ) $\mathbb{R}$
  - Un effectif ne peut pas être négatif.

### (b) — Maximiser la vitesse de croissance (S9 · O5)

> Pour quel effectif $N$ la vitesse de croissance $g(N)$ est-elle maximale ?

- (X) $N = 400$
  - $g(N) = 0{,}5\,N - \dfrac{N^{2}}{1600}$, donc $g'(N) = 0{,}5 - \dfrac{N}{800}$, qui s'annule en $N = 400$. Comme $g$ est une parabole tournée vers le bas, c'est un maximum global sur $[0,\,800]$.
- ( ) $N = 800$
  - On a dérivé $\dfrac{N^{2}}{1600}$ en $\dfrac{N}{1600}$ : le facteur $2$ a été oublié.
- ( ) $N = 100$
  - $100$ est la valeur maximale de $g$, pas l'effectif pour lequel elle est atteinte.
- ( ) $N = 200$
  - $200$ est la valeur du terme $0{,}5\,N$ en $N = 400$ : on a oublié de retrancher le terme en $N^{2}$.

### (c) — Interpréter le maximum (S9 · O5)

> Quel est le plus grand nombre de poissons que l'on peut pêcher chaque année sans faire diminuer l'effectif ?

- (X) $100$ poissons par an
  - $g(400) = 0{,}5 \cdot 400 \cdot \left(1 - \dfrac{400}{800}\right) = 200 \cdot \dfrac{1}{2} = 100$.
- ( ) $400$ poissons par an
  - $400$ est l'effectif qui rend la pêche maximale, pas le nombre de poissons pêchés.
- ( ) $200$ poissons par an
  - On a calculé $0{,}5 \cdot 400$ sans le facteur $1 - \dfrac{N}{800}$, qui vaut $\dfrac{1}{2}$.
- ( ) $0$ poisson par an
  - C'est $g(800)$ : à la capacité du lac, la population ne croît plus, et la pêche durable est nulle.

## EC1.3 — Estimer un inverse

> On estime $\dfrac{1}{1{,}2}$ à l'aide de l'approximation affine $L_{f,1}$ de $f(x) = \dfrac{1}{x}$ au point d'appui $a = 1$, avec $h = 0{,}2$.

### (a) — Approximation affine (S9 · O6)

> Que vaut $L_{f,1}(1{,}2)$ ?

- (X) $0{,}8$
  - $f'(x) = -\dfrac{1}{x^{2}}$, donc $f'(1) = -1$ et $L_{f,1}(1{,}2) = f(1) + f'(1) \cdot h = 1 - 0{,}2 = 0{,}8$.
- ( ) $1{,}2$
  - On a oublié le signe de la dérivée : la pente est $-1$, pas $1$.
- ( ) $-0{,}2$
  - On a oublié $f(1) = 1$ : l'approximation est $f(a) + f'(a) \cdot h$.
- ( ) $\dfrac{5}{6}$
  - C'est la valeur exacte de $\dfrac{1}{1{,}2}$, pas son estimation par l'approximation affine.

### (b) — Sens de l'erreur (S9 · O4)

> L'estimation $L_{f,1}(1{,}2)$ est-elle supérieure ou inférieure à $\dfrac{1}{1{,}2}$ ?

- (X) Inférieure, car $f$ est convexe : la tangente est au-dessous du graphe.
  - $f''(x) = \dfrac{2}{x^{3}} > 0$ pour $x > 0$ : $f$ est convexe, donc sa tangente reste sous le graphe. Contrôle : $0{,}8 < \dfrac{5}{6}$.
- ( ) Supérieure, car $f$ est convexe : la tangente est au-dessus du graphe.
  - C'est l'inverse : pour une fonction convexe, la tangente est au-dessous du graphe.
- ( ) Supérieure, car $f$ est décroissante.
  - Le sens de l'erreur dépend de la courbure de $f$, pas de son sens de variation.
- ( ) On ne peut pas le savoir sans calculer $\dfrac{1}{1{,}2}$.
  - Le signe de $f''$ suffit : il détermine de quel côté du graphe se trouve la tangente.

### (c) — Erreur absolue (S9 · O7)

> Que vaut l'erreur absolue $E_{\text{abs}}$ de cette estimation ?

- (X) $\dfrac{1}{30}$
  - $E_{\text{abs}} = \left|\dfrac{5}{6} - \dfrac{4}{5}\right| = \dfrac{25 - 24}{30} = \dfrac{1}{30}$.
- ( ) $\dfrac{1}{6}$
  - C'est l'écart entre $f(1) = 1$ et $f(1{,}2) = \dfrac{5}{6}$ : on n'a pas comparé la valeur exacte à l'estimation.
- ( ) $\dfrac{1}{5}$
  - C'est l'écart entre l'estimation $0{,}8$ et $f(1) = 1$ : il faut comparer l'estimation à la valeur exacte $\dfrac{5}{6}$.
- ( ) $\dfrac{1}{25}$
  - C'est l'erreur relative : on a divisé $\dfrac{1}{30}$ par la valeur exacte $\dfrac{5}{6}$.

### (d) — Erreur relative (S9 · O7)

> Que vaut l'erreur relative $E_{\text{rel}}$ de cette estimation ?

- (X) $\dfrac{1}{25}$, soit $4\,\%$
  - $E_{\text{rel}} = \dfrac{E_{\text{abs}}}{\left|f(1{,}2)\right|} = \dfrac{1/30}{5/6} = \dfrac{1}{25}$.
- ( ) $\dfrac{1}{24}$
  - On a divisé par l'estimation $\dfrac{4}{5}$ au lieu de la valeur exacte $\dfrac{5}{6}$.
- ( ) $\dfrac{1}{30}$
  - C'est l'erreur absolue : on n'a pas divisé par la valeur exacte.
- ( ) $\dfrac{1}{5}$
  - C'est le rapport $\dfrac{h}{a}$ : une variation relative de $x$, pas l'erreur de l'estimation.

---

# Série C2 — Intégrale : accumulation, calcul et applications (séance 10)

## EC2.1 — Un débit de perfusion

> Le débit $d(t)$ d'une perfusion, en mL par minute, est mesuré toutes les deux minutes : $d(0) = 12$, $d(2) = 10$, $d(4) = 6$ et $d(6) = 0$, où $t$ est le temps en minutes. On admet que $d$ est décroissante sur $[0,\,6]$ et que sa courbe est concave.

### (a) — Rectangles à gauche (S10 · O2)

> Quel volume perfusé entre $0$ et $6$ minutes obtient-on avec des rectangles mesurés à gauche ?

- (X) $56$ mL
  - Chaque rectangle a une largeur de $2$ minutes : $2 \cdot (12 + 10 + 6) = 56$.
- ( ) $32$ mL
  - C'est l'estimation avec des rectangles mesurés à droite : $2 \cdot (10 + 6 + 0) = 32$.
- ( ) $28$ mL
  - On a additionné les débits sans les multiplier par la largeur $2$ des rectangles.
- ( ) $44$ mL
  - C'est l'estimation par la méthode des trapèzes, pas par des rectangles mesurés à gauche.

### (b) — Surestimation ou sous-estimation (S10 · O2)

> L'estimation par des rectangles mesurés à gauche est-elle une surestimation ou une sous-estimation ?

- (X) Une surestimation : $d$ est décroissante, donc chaque rectangle mesuré à gauche dépasse la courbe.
  - Sur chaque intervalle, la valeur à gauche est la plus grande de l'intervalle : la hauteur du rectangle dépasse celle de la courbe.
- ( ) Une sous-estimation : $d$ est décroissante, donc chaque rectangle mesuré à gauche reste sous la courbe.
  - C'est l'inverse : pour une fonction décroissante, la valeur à gauche est la plus grande de l'intervalle.
- ( ) Une surestimation, parce que $d$ est concave.
  - La courbure intervient pour les trapèzes. Pour les rectangles, c'est le sens de variation de $d$ qui décide.
- ( ) On ne peut pas le savoir sans connaître l'expression de $d$.
  - Le sens de variation de $d$ suffit à conclure.

### (c) — Méthode des trapèzes (S10 · O15)

> Quelle estimation du volume perfusé entre $0$ et $6$ minutes obtient-on par la méthode des trapèzes ?

- (X) $44$ mL
  - $A_i = (t_{i+1} - t_i)\,\dfrac{d_i + d_{i+1}}{2}$ donne $2 \cdot \dfrac{12 + 10}{2} + 2 \cdot \dfrac{10 + 6}{2} + 2 \cdot \dfrac{6 + 0}{2} = 22 + 16 + 6 = 44$.
- ( ) $88$ mL
  - On a oublié de diviser par $2$ dans chaque trapèze : l'aire d'un trapèze est la largeur multipliée par la moyenne des deux hauteurs.
- ( ) $42$ mL
  - On a multiplié la moyenne des quatre débits par la durée totale : les valeurs aux extrémités comptent deux fois moins que les autres.
- ( ) $56$ mL
  - C'est l'estimation avec des rectangles mesurés à gauche.

## EC2.2 — Une population de poissons

> Le nombre de poissons d'un lac, en milliers, varie à la vitesse $N'(t) = 6 - 2t$, en milliers par an, pour $t \in [0,\,6]$ en années. Au départ, $N(0) = 20$.

### (a) — Bilan signé (S10 · O4)

> Quelle est la variation du nombre de poissons entre $0$ et $6$ ans ?

- (X) $0$ millier
  - $\displaystyle\int_0^6 (6 - 2t)\,dt = \Big[6t - t^{2}\Big]_0^6 = 36 - 36 = 0$ : c'est $N(6) - N(0)$. Les $9$ milliers gagnés entre $0$ et $3$ ans sont perdus entre $3$ et $6$ ans.
- ( ) $18$ milliers
  - Les $9$ milliers gagnés et les $9$ milliers perdus ont été additionnés en valeur absolue : l'intégrale est un bilan signé.
- ( ) $9$ milliers
  - On n'a compté que la phase de croissance, entre $0$ et $3$ ans.
- ( ) $36$ milliers
  - On n'a intégré que le terme $6$ : le terme $-2t$ a été oublié.

### (b) — Condition initiale (S10 · O8)

> Que vaut $N(t)$ ?

- (X) $N(t) = 20 + 6t - t^{2}$
  - Une primitive de $6 - 2t$ est $6t - t^{2} + c$, et $N(0) = 20$ donne $c = 20$.
- ( ) $N(t) = 6t - t^{2}$
  - On a oublié la condition initiale : la constante $c$ vaut $N(0) = 20$, pas $0$.
- ( ) $N(t) = 26 - 2t$
  - On a ajouté la constante à $N'(t)$ sans chercher une primitive.
- ( ) $N(t) = 20 + 6t - 2t^{2}$
  - Une primitive de $2t$ est $t^{2}$, pas $2t^{2}$ : on a oublié de diviser par l'exposant $2$.

### (c) — Instant du maximum (S10 · O6)

> À quel instant le nombre de poissons est-il maximal ?

- (X) En $t = 3$
  - $N'(t) = 6 - 2t$ est positive avant $3$ et négative après : $N$ croît, puis décroît, et son maximum est atteint en $t = 3$.
- ( ) En $t = 6$
  - On a pris la borne de l'intervalle, comme si $N$ était croissante. Or $N'(t) < 0$ pour $t > 3$.
- ( ) En $t = 0$
  - C'est l'instant où la vitesse $N'$ est maximale, pas celui où l'effectif $N$ l'est.
- ( ) En $t = 29$
  - $29$ est la valeur du maximum, $N(3) = 20 + 18 - 9$, pas l'instant où il est atteint.

## EC2.3 — Additivité et linéarité

> On sait que $\displaystyle\int_0^3 f(x)\,dx = 4$, $\displaystyle\int_3^5 f(x)\,dx = -1$ et $\displaystyle\int_0^3 g(x)\,dx = 2$.

### (a) — Combinaison linéaire (S10 · O5)

> Que vaut $\displaystyle\int_0^3 \bigl(3f(x) - 2g(x)\bigr)\,dx$ ?

- (X) $8$
  - Par linéarité, $3 \cdot 4 - 2 \cdot 2 = 12 - 4 = 8$.
- ( ) $10$
  - On a oublié le coefficient $2$ devant $g$ : $12 - 2$.
- ( ) $16$
  - Erreur de signe : on a calculé $12 + 4$ au lieu de $12 - 4$.
- ( ) $2$
  - Les coefficients ont été oubliés : $4 - 2$.

### (b) — Orientation et additivité (S10 · O5)

> Que vaut $\displaystyle\int_5^0 f(x)\,dx$ ?

- (X) $-3$
  - Par additivité, $\displaystyle\int_0^5 f(x)\,dx = 4 + (-1) = 3$. Échanger les bornes change le signe : $\displaystyle\int_5^0 f(x)\,dx = -3$.
- ( ) $3$
  - On a oublié que l'orientation est inversée : $\displaystyle\int_5^0 f(x)\,dx = -\displaystyle\int_0^5 f(x)\,dx$.
- ( ) $5$
  - On a lu $\displaystyle\int_3^5 f(x)\,dx$ comme $+1$, et on a oublié l'orientation.
- ( ) $-5$
  - On a lu $\displaystyle\int_3^5 f(x)\,dx$ comme $+1$ : l'orientation a été prise en compte, mais pas le signe de cette intégrale.

## EC2.4 — Calculer et interpréter

### (a) — Changement de variable (S10 · O11)

> Que vaut $\displaystyle\int_0^2 x\,e^{x^{2}}\,dx$ ?

- (X) $\dfrac{e^{4} - 1}{2}$
  - On pose $u = x^{2}$, donc $du = 2x\,dx$ et $x\,dx = \dfrac{1}{2}\,du$. Les bornes deviennent $u(0) = 0$ et $u(2) = 4$ : $\dfrac{1}{2}\Big[e^{u}\Big]_0^4$.
- ( ) $e^{4} - 1$
  - On a oublié le facteur de compensation $\dfrac{1}{2}$ : $x\,dx = \dfrac{1}{2}\,du$.
- ( ) $2\,(e^{4} - 1)$
  - Le facteur de compensation a été multiplié au lieu d'être divisé : $du = 2x\,dx$, donc $x\,dx = \dfrac{1}{2}\,du$.
- ( ) $\dfrac{e^{2} - 1}{2}$
  - Les bornes n'ont pas été adaptées : après le changement de variable, elles valent $0$ et $4$, pas $0$ et $2$.

### (b) — Intégration par parties (S10 · O12)

> Que vaut $\displaystyle\int_0^1 x\,e^{x}\,dx$ ?

- (X) $1$
  - On pose $u(x) = x$ et $v'(x) = e^{x}$ : $\Big[x\,e^{x}\Big]_0^1 - \displaystyle\int_0^1 e^{x}\,dx = e - (e - 1) = 1$.
- ( ) $e$
  - Le terme $-\displaystyle\int_0^1 u'(x)\,v(x)\,dx = -(e - 1)$ a été oublié.
- ( ) $2e - 1$
  - Erreur de signe : on a ajouté $\displaystyle\int_0^1 e^{x}\,dx$ au lieu de le retrancher.
- ( ) $\dfrac{e - 1}{2}$
  - On a multiplié les intégrales de $x$ et de $e^{x}$ : l'intégrale d'un produit n'est pas le produit des intégrales.

### (c) — Valeur moyenne (S10 · O13)

> La concentration d'une substance vaut $C(t) = 3t^{2}$, en mg/L, pour $t \in [0,\,4]$ en heures. Quelle est sa valeur moyenne $C_{\mathrm{m}}$ sur $[0,\,4]$ ?

- (X) $16$ mg/L
  - $C_{\mathrm{m}} = \dfrac{1}{4 - 0}\displaystyle\int_0^4 3t^{2}\,dt = \dfrac{1}{4}\Big[t^{3}\Big]_0^4 = \dfrac{64}{4} = 16$.
- ( ) $64$ mg·h/L
  - C'est l'exposition cumulée $\displaystyle\int_0^4 C(t)\,dt$ : on a oublié de diviser par la durée $b - a = 4$.
- ( ) $48$ mg/L
  - C'est la valeur finale $C(4)$, pas la valeur moyenne.
- ( ) $24$ mg/L
  - On a pris la moyenne de $C(0) = 0$ et de $C(4) = 48$ : la valeur moyenne tient compte de toutes les valeurs de $C$ sur l'intervalle.

### (d) — Aire entre deux courbes (S10 · O14)

> Quelle est l'aire comprise entre les courbes de $f(x) = 3x$ et de $g(x) = x^{2}$ sur $[0,\,3]$ ?

- (X) $\dfrac{9}{2}$
  - Sur $[0,\,3]$, $3x \geq x^{2}$ : la courbe du haut est celle de $f$. L'aire vaut $\displaystyle\int_0^3 (3x - x^{2})\,dx = \left[\dfrac{3x^{2}}{2} - \dfrac{x^{3}}{3}\right]_0^3 = \dfrac{27}{2} - 9$.
- ( ) $-\dfrac{9}{2}$
  - On a calculé « bas − haut » : l'aire est $\displaystyle\int_a^b (\text{haut} - \text{bas})$, donc positive.
- ( ) $\dfrac{27}{2}$
  - C'est l'aire sous la courbe de $f$ seule : il faut retrancher l'aire sous celle de $g$.
- ( ) $9$
  - C'est l'aire sous la courbe de $g$ seule : on n'a intégré qu'une des deux courbes.

---

# Série CF — Une situation à modéliser (séances 9 et 10)

## ECF.1 — L'absorption d'un polluant

> Une plante absorbe un polluant du sol à la vitesse $v(t) = 12t - 3t^{2}$, en mg par heure, où $t \in [0,\,4]$ est le temps en heures (valeurs choisies). On note $A(t)$ la quantité absorbée, en mg, entre $0$ et $t$ : $A(0) = 0$ et $A'(t) = v(t)$.

### (a) — Vitesse maximale (S9 · O5)

> À quel instant la vitesse d'absorption est-elle maximale ?

- (X) En $t = 2$
  - $v'(t) = 12 - 6t$ s'annule en $t = 2$, et $v''(t) = -6 < 0$ : c'est un maximum. Il vaut $v(2) = 24 - 12 = 12$, plus grand que $v(0) = v(4) = 0$.
- ( ) En $t = 4$
  - On a résolu $v(t) = 0$ au lieu de $v'(t) = 0$ : en $t = 4$, la vitesse est nulle.
- ( ) En $t = 12$
  - $12$ est la valeur maximale de $v$, pas l'instant où elle est atteinte.
- ( ) En $t = 6$
  - On a dérivé $3t^{2}$ en $2t$ : le coefficient $3$ a été oublié. De plus, $6$ n'appartient pas à $[0,\,4]$.

### (b) — Approximation affine (S9 · O6)

> On estime $v(2{,}1)$ par l'approximation affine de $v$ au point d'appui $a = 2$. Que vaut cette estimation ?

- (X) $12$
  - $v'(2) = 12 - 12 = 0$ : la tangente est horizontale au maximum, donc $L_{v,2}(2{,}1) = v(2) + v'(2) \cdot 0{,}1 = 12$.
- ( ) $11{,}4$
  - On a utilisé $v''(2) = -6$ comme pente : la pente est $v'(2) = 0$.
- ( ) $13{,}2$
  - On a utilisé $v(2) = 12$ comme pente : la pente est $v'(2) = 0$.
- ( ) $11{,}97$
  - C'est la valeur exacte de $v(2{,}1) = 25{,}2 - 13{,}23$, pas l'estimation par l'approximation affine.

### (c) — Quantité absorbée (S10 · O8)

> Que vaut $A(t)$ ?

- (X) $A(t) = 6t^{2} - t^{3}$
  - Une primitive de $12t - 3t^{2}$ est $6t^{2} - t^{3} + c$, et $A(0) = 0$ donne $c = 0$.
- ( ) $A(t) = 12 - 6t$
  - C'est la dérivée de $v$ : on a dérivé au lieu de chercher une primitive.
- ( ) $A(t) = 6t^{2} - 3t^{3}$
  - Une primitive de $3t^{2}$ est $t^{3}$, pas $3t^{3}$ : on a oublié de diviser par l'exposant $3$.
- ( ) $A(t) = 12t^{2} - t^{3}$
  - Une primitive de $12t$ est $6t^{2}$, pas $12t^{2}$ : on a oublié de diviser par l'exposant $2$.

### (d) — Quantité totale (S10 · O4)

> Quelle quantité de polluant la plante a-t-elle absorbée entre $0$ et $4$ heures ?

- (X) $32$ mg
  - $\displaystyle\int_0^4 (12t - 3t^{2})\,dt = \Big[6t^{2} - t^{3}\Big]_0^4 = 96 - 64 = 32$.
- ( ) $12$ mg
  - $12$ est la vitesse maximale, en mg par heure : ce n'est pas une quantité.
- ( ) $96$ mg
  - On n'a intégré que le terme $12t$ : le terme $-3t^{2}$ a été oublié.
- ( ) $8$ mg
  - C'est la valeur moyenne de $v$, en mg par heure : il faut la multiplier par la durée pour obtenir la quantité.

### (e) — Vitesse moyenne (S10 · O13)

> Quelle est la valeur moyenne $v_{\mathrm{m}}$ de la vitesse d'absorption sur $[0,\,4]$ ?

- (X) $8$ mg par heure
  - $v_{\mathrm{m}} = \dfrac{1}{4 - 0}\displaystyle\int_0^4 v(t)\,dt = \dfrac{32}{4} = 8$.
- ( ) $32$ mg par heure
  - $32$ est la quantité absorbée, en mg : on a oublié de diviser par la durée $b - a = 4$.
- ( ) $12$ mg par heure
  - C'est la vitesse maximale, pas la vitesse moyenne.
- ( ) $0$ mg par heure
  - On a pris la moyenne de $v(0) = 0$ et de $v(4) = 0$ : la valeur moyenne tient compte de toutes les valeurs de $v$ sur l'intervalle.

---

# Série G1 — Récap globale, série 1

## EG1.1 — Multiples de 6

> Soit $\alpha$ la proposition « $n$ est un multiple de $6$ » et $\beta$ la proposition « $n$ est un multiple de $3$ ». On considère l'implication $\alpha \Rightarrow \beta$.

### (a) — Contraposée (S1 · O2)

> Quelle est la contraposée de $\alpha \Rightarrow \beta$ ?

- ( ) $\beta \Rightarrow \alpha$
  - C'est la réciproque : on a échangé $\alpha$ et $\beta$ sans les nier. Elle est fausse, par exemple pour $n = 3$.
- ( ) $\lnot\alpha \Rightarrow \lnot\beta$
  - On a nié les deux propositions sans les échanger. Cette implication est fausse, par exemple pour $n = 3$ : il n'est pas un multiple de $6$, mais c'est un multiple de $3$.
- (X) $\lnot\beta \Rightarrow \lnot\alpha$
  - On échange $\alpha$ et $\beta$, puis on nie les deux propositions. La contraposée est équivalente à l'implication de départ : elle dit que si $n$ n'est pas un multiple de $3$, alors $n$ n'est pas un multiple de $6$.
- ( ) $\lnot\beta \Rightarrow \alpha$
  - Une seule des deux propositions a été niée : la contraposée nie $\alpha$ et $\beta$.

## EG1.2 — Équation exponentielle

### (a) — Résolution exacte (S6 · O4)

> Quelle est la solution de $3 \cdot 2^{x} = 30$ ?

- (X) $x = \dfrac{\ln(10)}{\ln(2)}$
  - On divise les deux membres par $3$ : $2^{x} = 10$. Comme $10$ n'est pas une puissance entière de $2$, on applique $\ln$ aux deux membres : $x\ln(2) = \ln(10)$. Contrôle : $2^{3} = 8 < 10 < 16 = 2^{4}$, donc $x$ est compris entre $3$ et $4$.
- ( ) $x = \dfrac{\ln(30)}{\ln(2)}$
  - On a appliqué le logarithme sans diviser d'abord par $3$ : le facteur $3$ ne fait pas partie de la puissance $2^{x}$.
- ( ) $x = 5$
  - On a divisé $10$ par la base $2$. La base n'est pas un facteur : $2^{5} = 32 \neq 10$.
- ( ) $x = \ln\left(\dfrac{10}{2}\right)$
  - On a écrit le quotient $\dfrac{\ln(10)}{\ln(2)}$ comme le logarithme du quotient $\dfrac{10}{2}$ : le logarithme d'un quotient est une différence, pas un quotient de logarithmes.

## EG1.3 — Une équation à dénominateurs

### (a) — Résolution (S3 · O2)

> Quelle est la solution de $\dfrac{x + 1}{2} + \dfrac{x - 2}{3} = 4$ ?

- ( ) $x = 1$
  - On a multiplié le membre de gauche par $6$, mais pas le membre de droite : $3(x + 1) + 2(x - 2) = 4$.
- ( ) $x = \dfrac{27}{5}$
  - La distribution est incomplète : on a écrit $3(x + 1) = 3x + 1$, d'où $3x + 1 + 2x - 4 = 24$.
- ( ) $x = \dfrac{1}{2}$
  - On n'a multiplié par $6$ que la première fraction : $3(x + 1) + \dfrac{x - 2}{3} = 4$.
- (X) $x = 5$
  - On multiplie les deux membres par $6$ : $3(x + 1) + 2(x - 2) = 24$, donc $5x - 1 = 24$ et $x = 5$. Vérification : $\dfrac{6}{2} + \dfrac{3}{3} = 3 + 1 = 4$.

## EG1.4 — Dérivée d'un logarithme

### (a) — Chain rule (S8 · O3)

> Que vaut la dérivée de $f(x) = \ln\left(x^{2} + 5\right)$ ?

- ( ) $\dfrac{1}{x^{2} + 5}$
  - Il manque la dérivée de la fonction intérieure.
- (X) $\dfrac{2x}{x^{2} + 5}$
  - La fonction extérieure est $\ln$, de dérivée $\dfrac{1}{y}$, et la fonction intérieure $x^{2} + 5$ a pour dérivée $2x$ : $f'(x) = \dfrac{1}{x^{2} + 5} \cdot 2x$.
- ( ) $2x$
  - On n'a dérivé que la fonction intérieure, sans appliquer la dérivée de $\ln$.
- ( ) $\dfrac{x}{x^{2} + 5}$
  - La dérivée de la fonction intérieure est fausse : $\left(x^{2} + 5\right)' = 2x$, et non $x$.

## EG1.5 — Extrema sur un intervalle

> Soit $f(x) = x^{2} - 2x - 3$, définie sur $\mathbb{R}$.

### (a) — Extrema (S5 · O3)

> Que dire de $f$ sur l'intervalle $]1,\,4]$ ?

- ( ) Elle admet un maximum, $5$, et un minimum, $-4$, atteint en $1$.
  - L'abscisse $1$ n'appartient pas à l'intervalle : la valeur $-4$ n'est pas atteinte.
- ( ) Elle admet uniquement un minimum, $-4$.
  - On a retenu le sommet de la parabole, $(1,\,-4)$, qui n'est pas dans l'intervalle, et on a oublié l'extrémité $4$, qui est incluse.
- (X) Elle admet un maximum, $5$, atteint en $4$, mais pas de minimum.
  - On a $f(x) = (x - 1)^{2} - 4$, strictement croissante sur $[1,\,+\infty[$, donc sur $]1,\,4]$. Le maximum est $f(4) = 5$. Le seul candidat pour un minimum serait $f(1) = -4$, mais $1$ est exclu de l'intervalle : aucune valeur de $f$ n'est la plus petite.
- ( ) Elle n'admet ni maximum ni minimum.
  - On a conclu qu'un intervalle à moitié ouvert n'a pas d'extremum. Or la borne $4$ est incluse, et $f(4) = 5$ est le maximum.

## EG1.6 — Débit d'un bassin

> Le débit net d'eau entrant dans un bassin vaut $q(t) = 4 - 2t$, en L/min, pour $t \in [0,\,4]$ en minutes : un débit négatif correspond à une sortie d'eau.

### (a) — Bilan et total (S10 · O4)

> Que vaut $\displaystyle\int_0^4 q(t)\,dt$, et que signifie ce résultat ?

- (X) $0$ L : le volume d'eau du bassin est le même en $t = 4$ qu'en $t = 0$.
  - Une primitive de $q$ est $4t - t^{2}$, donc $\displaystyle\int_0^4 q(t)\,dt = \left[4t - t^{2}\right]_0^4 = 16 - 16 = 0$. L'intégrale est un bilan signé : $4$ L entrent entre $0$ et $2$ minutes, $4$ L sortent entre $2$ et $4$ minutes.
- ( ) $8$ L : le volume total d'eau qui a traversé la paroi, dans un sens ou dans l'autre.
  - On a additionné les valeurs absolues des deux phases, $4 + 4$. L'intégrale est un bilan signé, pas un total de contributions en valeur absolue.
- ( ) $4$ L : le volume d'eau entré dans le bassin pendant les $4$ minutes.
  - On n'a retenu que la première phase, celle où $q$ est positive : la seconde phase fait ressortir $4$ L.
- ( ) $-4$ L/min : le débit en $t = 4$.
  - $-4$ est la valeur $q(4)$. Une intégrale de débit n'est pas un débit : elle s'exprime en litres.

## EG1.7 — Ordre des opérations

### (a) — Calcul (S2 · O1)

> Que vaut $5 - 2 \cdot 3^{2}$ ?

- ( ) $27$
  - On a soustrait avant de multiplier : $(5 - 2) \cdot 3^{2} = 3 \cdot 9$.
- ( ) $-31$
  - Le carré a été appliqué au produit $2 \cdot 3$ : $5 - (2 \cdot 3)^{2} = 5 - 36$. L'exposant ne porte que sur $3$.
- ( ) $-7$
  - On a lu $3^{2}$ comme $3 \cdot 2 = 6$ : $5 - 2 \cdot 6 = -7$.
- (X) $-13$
  - On évalue d'abord la puissance, $3^{2} = 9$, puis le produit, $2 \cdot 9 = 18$, et enfin la soustraction : $5 - 18 = -13$.

## EG1.8 — Points critiques

> Dans chaque affirmation, $f$ est deux fois dérivable sur $\mathbb{R}$.

### (a) — Affirmation vraie (S9 · O2)

> Quelle affirmation est vraie ?

- ( ) Si $f'(a) = 0$, alors $f$ admet un extremum local en $a$.
  - Contre-exemple : $f(x) = x^{3}$ vérifie $f'(0) = 0$, mais $f$ est croissante sur $\mathbb{R}$. Une tangente horizontale ne suffit pas pour que $f$ change de sens.
- (X) Si $f'(a) = 0$ et $f''(a) < 0$, alors $f$ admet un maximum local en $a$.
  - Comme $f''(a) < 0$, la dérivée $f'$ est décroissante près de $a$. Elle s'annule en $a$ : elle est donc positive avant $a$ et négative après, et $f$ passe de croissante à décroissante.
- ( ) Si $f''(a) = 0$, alors le graphe de $f$ a un point d'inflexion en $a$.
  - Contre-exemple : $f(x) = x^{4}$ vérifie $f''(0) = 0$, mais $f''(x) = 12x^{2}$ est positive de part et d'autre de $0$ : il n'y a pas de changement de courbure.
- ( ) Si $f$ atteint son maximum sur $[0,\,5]$ en $5$, alors $f'(5) = 0$.
  - Contre-exemple : $f(x) = x$ atteint son maximum sur $[0,\,5]$ en $5$, et $f'(5) = 1$. Le résultat « extremum, donc $f'(a) = 0$ » demande un point à l'intérieur du domaine, pas une borne.

## EG1.9 — Produit scalaire

> Soit $\vec u$ et $\vec v$ deux vecteurs non nuls tels que $\vec u \cdot \vec v < 0$.

### (a) — Angle (S4 · O2)

> Que peut-on affirmer ?

- ( ) Les vecteurs $\vec u$ et $\vec v$ ont des sens opposés.
  - C'est un cas particulier, celui de $\theta = \pi$. Par exemple, $(1, 0) \cdot (-1, 1) = -1 < 0$, et ces vecteurs ne sont pas colinéaires.
- ( ) L'angle entre $\vec u$ et $\vec v$ est aigu.
  - Un angle aigu a un cosinus positif, donc un produit scalaire positif.
- (X) L'angle entre $\vec u$ et $\vec v$ est obtus ou plat.
  - On a $\vec u \cdot \vec v = \left\Vert \vec u \right\Vert\,\left\Vert \vec v \right\Vert\cos\theta$, et les normes sont strictement positives : le signe du produit scalaire est celui de $\cos\theta$. Or $\cos\theta < 0$ pour $\theta \in \left]\dfrac{\pi}{2},\,\pi\right]$.
- ( ) Le produit des normes $\left\Vert \vec u \right\Vert\,\left\Vert \vec v \right\Vert$ est négatif.
  - Une norme est toujours positive, et strictement positive pour un vecteur non nul : le signe vient de $\cos\theta$.

## EG1.10 — Limite d'une composée

> Soit $f(x) = x^{2} + 1$ et $h(x) = \sqrt{x + 4}$. On admet que $\lim\limits_{x \to a} f(x) = f(a)$ pour tout réel $a$, et que $h$ est continue en tout point $a > -4$.

### (a) — Limite (S7 · O4)

> Que vaut $\lim\limits_{x \to 2} (h \circ f)(x)$ ?

- (X) $3$
  - Quand $x$ tend vers $2$, $f(x)$ tend vers $f(2) = 5$. Comme $h$ est continue en $5$, la limite vaut $h(5) = \sqrt{9} = 3$.
- ( ) $\sqrt{6}$
  - On a calculé $h(2)$ au lieu de $h\big(f(2)\big)$.
- ( ) $7$
  - On a composé dans l'autre ordre : $(f \circ h)(2) = \left(\sqrt{6}\right)^{2} + 1 = 7$.
- ( ) $5$
  - C'est la limite de $f$ seule : il faut encore appliquer $h$.

## EG1.11 — Dériver correctement

### (a) — Calcul correct (S8 · O5)

> Quel calcul de dérivée est correct ?

- ( ) $\left(x^{2}e^{x}\right)' = 2x\,e^{x}$
  - La règle de Leibniz n'a pas été respectée : il manque le second terme $x^{2}e^{x}$. On a $\left(x^{2}e^{x}\right)' = 2x\,e^{x} + x^{2}e^{x}$.
- ( ) $\left(e^{3x}\right)' = e^{3x}$
  - Il manque la dérivée de la fonction intérieure $3x$ : $\left(e^{3x}\right)' = 3e^{3x}$. L'exponentielle n'est sa propre dérivée que pour $e^{x}$.
- ( ) $\big(\cos(2x)\big)' = -\sin(2x)$
  - Il manque la dérivée de la fonction intérieure $2x$ : $\big(\cos(2x)\big)' = -2\sin(2x)$.
- (X) $\left(\dfrac{1}{x^{3}}\right)' = -\dfrac{3}{x^{4}}$
  - On écrit $\dfrac{1}{x^{3}} = x^{-3}$, dont la dérivée est $-3x^{-4}$. Le signe négatif est cohérent : $\dfrac{1}{x^{3}}$ est décroissante sur $\mathbb{R}^{+}_0$.

## EG1.12 — Cosinus et sinus

> Soit $\theta \in \left[0,\,\dfrac{\pi}{2}\right]$ tel que $\cos\theta = \dfrac{12}{13}$.

### (a) — Sinus (S2 · O4)

> Que vaut $\sin\theta$ ?

- ( ) $\dfrac{25}{169}$
  - On a oublié la racine carrée : $\dfrac{25}{169}$ est $\sin^{2}\theta$.
- (X) $\dfrac{5}{13}$
  - On a $\sin^{2}\theta = 1 - \left(\dfrac{12}{13}\right)^{2} = \dfrac{25}{169}$. Comme $\theta$ est dans le premier quadrant, son sinus est positif : $\sin\theta = \dfrac{5}{13}$.
- ( ) $\dfrac{1}{13}$
  - On a écrit $\sin\theta = 1 - \cos\theta$. La relation correcte est $\sin^{2}\theta + \cos^{2}\theta = 1$.
- ( ) $-\dfrac{5}{13}$
  - On a retenu la racine négative. Le sinus est positif dans le premier quadrant.

## EG1.13 — Signe d'un quotient

> Soit $f(x) = \dfrac{(x - 1)(x + 2)}{x - 3}$.

### (a) — Inéquation (S5 · O2)

> Quel est l'ensemble des solutions de $f(x) \geq 0$ ?

- (X) $[-2,\,1] \cup\ ]3,\,+\infty[$
  - Le domaine est $\mathbb{R} \setminus \{3\}$ et les racines sont $-2$ et $1$. Le tableau de signes donne $f < 0$ sur $]-\infty,\,-2[$, $f > 0$ sur $]-2,\,1[$, $f < 0$ sur $]1,\,3[$ et $f > 0$ sur $]3,\,+\infty[$. On garde aussi les racines, où $f$ s'annule, mais pas $3$, où $f$ n'est pas définie.
- ( ) $[-2,\,1] \cup [3,\,+\infty[$
  - Le dénominateur s'annule en $3$ : $f(3)$ n'existe pas, donc le crochet est ouvert en $3$.
- ( ) $]-2,\,1[\ \cup\ ]3,\,+\infty[$
  - L'inégalité est large : les racines $-2$ et $1$ sont solutions, car $f(x) = 0 \geq 0$.
- ( ) $]-\infty,\,-2] \cup [1,\,3[$
  - Les signes sont inversés : c'est l'ensemble où $f(x) \leq 0$. La règle des signes d'un quotient a été mal appliquée.

## EG1.14 — Approximation affine

> On estime $\sqrt{25{,}5}$ par l'approximation affine de $f(x) = \sqrt{x}$ au point d'appui $a = 25$, avec $h = 0{,}5$.

### (a) — Estimation (S9 · O6)

> Quelle est la valeur approchée obtenue, et est-elle supérieure ou inférieure à la valeur exacte ?

- ( ) $5{,}05$, inférieure à la valeur exacte
  - On a lu le sens de l'erreur sur le signe de $f'$, positif parce que $f$ est croissante. C'est le signe de $f''$, la courbure, qui le donne.
- ( ) $5{,}1$, supérieure à la valeur exacte
  - On a oublié de multiplier par $h$ : $5 + \dfrac{1}{10}$ au lieu de $5 + \dfrac{1}{10} \cdot 0{,}5$.
- (X) $5{,}05$, supérieure à la valeur exacte
  - On a $f(25) = 5$ et $f'(x) = \dfrac{1}{2\sqrt{x}}$, donc $f'(25) = \dfrac{1}{10}$ et $\sqrt{25{,}5} \approx 5 + \dfrac{0{,}5}{10} = 5{,}05$. Comme $f''(x) < 0$, $f$ est concave : son graphe est sous sa tangente, et l'approximation est supérieure à la valeur exacte.
- ( ) $5{,}01$, inférieure à la valeur exacte
  - On a écrit la dérivée de $\sqrt{x}$ comme $\dfrac{1}{2x}$ : $f'(25) = \dfrac{1}{50}$ et $5 + \dfrac{0{,}5}{50} = 5{,}01$.

## EG1.15 — Exemple et preuve

> Affirmation : « La somme de deux entiers impairs est un entier pair. » Pour l'appuyer, on écrit : « $3 + 5 = 8$ est pair, donc l'affirmation est vraie. »

### (a) — Nature d'un argument (S1 · O3)

> De quel type d'argument s'agit-il ?

- ( ) Une preuve : l'affirmation est établie.
  - Une affirmation « pour tout » ne se démontre pas à partir d'un seul cas.
- ( ) Un contre-exemple : l'affirmation est réfutée.
  - Un contre-exemple contredit l'affirmation. Ici, le cas la confirme.
- ( ) Un exemple, et il suffit d'en vérifier quelques autres pour établir l'affirmation.
  - Aucun nombre fini d'exemples ne démontre une affirmation valable pour tous les entiers impairs.
- (X) Un exemple : il ne permet pas de conclure sur l'affirmation.
  - Un seul cas favorable ne dit rien des autres entiers impairs. Une preuve traiterait deux entiers impairs quelconques, $2k + 1$ et $2k' + 1$, dont la somme $2(k + k' + 1)$ est paire.

## EG1.16 — Vecteur et angle

> Un vecteur $\vec w$ a pour norme $6$ et fait un angle de $120°$ avec l'axe des abscisses.

### (a) — Coordonnées (S4 · O3)

> Quelles sont les coordonnées de $\vec w$ ?

- ( ) $\left(3,\ 3\sqrt{3}\right)$
  - On a oublié le signe du cosinus : $\cos 120° < 0$.
- (X) $\left(-3,\ 3\sqrt{3}\right)$
  - On a $\vec w = 6\,(\cos 120°,\ \sin 120°) = 6\left(-\dfrac{1}{2},\ \dfrac{\sqrt{3}}{2}\right)$. Le cosinus est négatif : $\vec w$ pointe vers la gauche.
- ( ) $\left(3\sqrt{3},\ -3\right)$
  - Les valeurs du cosinus et du sinus sont échangées : on a pris $\cos 120° = \dfrac{\sqrt{3}}{2}$ et $\sin 120° = -\dfrac{1}{2}$.
- ( ) $\left(-\dfrac{1}{2},\ \dfrac{\sqrt{3}}{2}\right)$
  - C'est le point du cercle trigonométrique, de norme $1$ : on a oublié de multiplier par la norme $6$.

## EG1.17 — Continuité et dérivabilité

> Soit la fonction $g$ définie par $g(x) = 2x$ si $x < 1$ et $g(x) = x + 1$ si $x \geq 1$.

### (a) — Point anguleux (S7 · O6)

> Que dire de $g$ en $1$ ?

- (X) Elle est continue, mais pas dérivable.
  - On a $\lim\limits_{x \to 1^-} g(x) = 2$, $\lim\limits_{x \to 1^+} g(x) = 2$ et $g(1) = 2$ : $g$ est continue en $1$. Les pentes valent $2$ à gauche et $1$ à droite : le graphe a un point anguleux, et $g$ n'est pas dérivable en $1$.
- ( ) Elle est continue et dérivable.
  - On a conclu à la dérivabilité à partir de la continuité. Une fonction continue n'est pas toujours dérivable.
- ( ) Elle n'est ni continue ni dérivable.
  - On a vu deux expressions différentes et conclu à une rupture. Pourtant, les deux morceaux se rejoignent au point $(1\,;\,2)$.
- ( ) Elle est dérivable, mais pas continue.
  - Une fonction dérivable en un point y est continue : cette situation est impossible.

## EG1.18 — Modèle affine

> Une concentration $C$, en mg/L, évolue de façon linéaire avec le temps $t$, en heures. Elle vaut $30$ mg/L à $t = 0$ et $18$ mg/L à $t = 3$.

### (a) — Équation de la droite (S3 · O4)

> Quelle est l'équation de $C$ ?

- ( ) $C(t) = -\dfrac{t}{4} + 30$
  - Le rapport de la pente est inversé : on a calculé $\dfrac{3 - 0}{18 - 30}$.
- ( ) $C(t) = 4t + 30$
  - Le signe de la pente est faux : la concentration diminue, donc la pente est négative.
- (X) $C(t) = -4t + 30$
  - La pente vaut $\dfrac{18 - 30}{3 - 0} = -4$ mg/L par heure, et l'ordonnée à l'origine est la valeur initiale, $30$ mg/L. Contrôle : $C(3) = -12 + 30 = 18$.
- ( ) $C(t) = -4t + 18$
  - $18$ est la valeur en $t = 3$, pas en $t = 0$ : l'ordonnée à l'origine est la valeur initiale.

## EG1.19 — Concentration d'un médicament

> La concentration sanguine $C(t)$ d'un médicament, en mg/L, varie à la vitesse $C'(t) = 8 - 2t$, en mg/L par heure, pour $t \in [0,\,6]$ en heures. Au départ, $C(0) = 3$ mg/L.

### (a) — Condition initiale (S10 · O8)

> Que vaut $C(3)$ ?

- ( ) $15$ mg/L
  - On a oublié la condition initiale : $15 = \displaystyle\int_0^3 C'(t)\,dt = C(3) - C(0)$ est la variation de la concentration entre $0$ et $3$ h, pas sa valeur en $3$ h.
- (X) $18$ mg/L
  - Une primitive de $8 - 2t$ est $8t - t^{2}$, donc $C(t) = 8t - t^{2} + c$. La condition $C(0) = 3$ donne $c = 3$, puis $C(3) = 24 - 9 + 3 = 18$.
- ( ) $2$ mg/L
  - On a calculé la vitesse $C'(3) = 8 - 6 = 2$ au lieu de la valeur $C(3)$.
- ( ) $9$ mg/L
  - On a pris pour primitive $8t - 2t^{2}$, en oubliant de diviser par $2$ en intégrant $-2t$ : avec cette expression, $C(3) = 24 - 18 + 3$.

## EG1.20 — Phénomène périodique

> Une grandeur $g$ oscille entre $1$ et $7$. Sa période vaut $12$ et son maximum est atteint à l'instant $t = 3$.

### (a) — Choix du modèle (S6 · O7)

> Quel modèle convient ?

- ( ) $g(t) = 4 + 6\cos\left(\dfrac{\pi}{6}(t - 3)\right)$
  - $6$ est l'écart entre le maximum et le minimum. L'amplitude en est la moitié, soit $3$.
- ( ) $g(t) = 4 + 3\cos\left(\dfrac{\pi}{12}(t - 3)\right)$
  - On a pris $\dfrac{\pi}{T}$ au lieu de $\dfrac{2\pi}{T}$ : ce modèle a pour période $24$.
- ( ) $g(t) = 4 + 3\cos\left(\dfrac{\pi}{6}(t + 3)\right)$
  - On a oublié le signe du décalage : $t + 3 = t - (-3)$, donc le maximum est atteint en $t = -3$, pas en $t = 3$.
- (X) $g(t) = 4 + 3\cos\left(\dfrac{\pi}{6}(t - 3)\right)$
  - La valeur moyenne est $M = \dfrac{1 + 7}{2} = 4$, l'amplitude est $A = \dfrac{7 - 1}{2} = 3$, le coefficient de la parenthèse est $\dfrac{2\pi}{T} = \dfrac{2\pi}{12} = \dfrac{\pi}{6}$, et le cosinus vaut $1$ en $t = 3$, qui est le maximum.

---

# Série G2 — Récap globale, série 2

## EG2.1 — Des règles enchaînées

> On admet deux règles : (R1) « tout oiseau est un vertébré », notée $\beta \Rightarrow \alpha$ ; (R2) « aucun vertébré n'est un insecte », notée $\alpha \Rightarrow \lnot\gamma$. Ici, $\alpha$ signifie « être un vertébré », $\beta$ « être un oiseau » et $\gamma$ « être un insecte ».

### (a) — Contraposées enchaînées (S1 · O2)

> On observe un insecte. Que peut-on affirmer ?

- ( ) Ce n'est pas un vertébré, mais on ne peut rien dire sur le fait que ce soit un oiseau.
  - On s'est arrêté à la contraposée de (R2) sans utiliser celle de (R1), $\lnot\alpha \Rightarrow \lnot\beta$.
- (X) Ce n'est ni un vertébré ni un oiseau.
  - La contraposée de (R2) donne $\gamma \Rightarrow \lnot\alpha$ : un insecte n'est pas un vertébré. La contraposée de (R1) donne $\lnot\alpha \Rightarrow \lnot\beta$ : ce qui n'est pas un vertébré n'est pas un oiseau. En enchaînant, $\gamma \Rightarrow \lnot\beta$.
- ( ) C'est un vertébré, mais pas un oiseau.
  - On a lu (R2) à l'envers : elle dit qu'un vertébré n'est pas un insecte, et non qu'un insecte est un vertébré.
- ( ) On ne peut rien affirmer, car aucune règle ne part de $\gamma$.
  - On a oublié qu'une implication équivaut à sa contraposée : (R2) peut aussi se lire à partir de $\gamma$.

## EG2.2 — Hausse puis baisse

> L'effectif d'une population de poissons dans un étang augmente de $20\,\%$ une année, puis diminue de $20\,\%$ l'année suivante.

### (a) — Variations successives (S2 · O2)

> De quel pourcentage l'effectif a-t-il varié au total ?

- ( ) Il n'a pas varié.
  - On a additionné les pourcentages : $+20 - 20 = 0$. La baisse porte sur l'effectif déjà augmenté, donc elle retire plus que la hausse n'avait ajouté.
- ( ) Il a augmenté de $4\,\%$.
  - On a multiplié les taux $0{,}2 \cdot 0{,}2 = 0{,}04$ au lieu des facteurs, et on a oublié que l'une des variations est une baisse.
- ( ) Il a diminué de $96\,\%$.
  - On a lu le facteur $0{,}96$ comme un pourcentage de baisse ; la baisse est $1 - 0{,}96 = 0{,}04$.
- (X) Il a diminué de $4\,\%$.
  - Les variations se multiplient : $1{,}2 \cdot 0{,}8 = 0{,}96$, et $0{,}96 = 1 - 0{,}04$ traduit une baisse de $4\,\%$.

## EG2.3 — Une culture qui double

> Une culture de levures double chaque jour. Après avoir doublé deux jours de suite, on prélève $60$ cellules pour une analyse ; il en reste alors $180$.

### (a) — Effectif de départ (S3 · O1)

> Combien de cellules la culture comptait-elle au départ ?

- (X) $60$
  - Avec $x$ l'effectif de départ, deux doublements donnent $4x$, puis on retire $60$ : $4x - 60 = 180$, donc $x = 60$. Contrôle : $60 \to 120 \to 240$, puis $240 - 60 = 180$.
- ( ) $105$
  - On a retiré les $60$ cellules avant les doublements : $4(x - 60) = 180$.
- ( ) $120$
  - On n'a doublé qu'une seule fois : $2x - 60 = 180$.
- ( ) $30$
  - On a ajouté les $60$ cellules au lieu de les retirer : $4x + 60 = 180$.

## EG2.4 — Deux brins de corde

> Pour une traction orthopédique de la jambe, deux brins d'une même corde tirent sur le pied. Chaque brin exerce une force de norme $20$ N et fait un angle de $60°$ avec l'axe horizontal de la jambe, l'un vers le haut, l'autre vers le bas. L'origine du repère est au point de contact, l'axe des $x$ est horizontal et orienté vers la droite, l'axe des $y$ est vertical et orienté vers le haut.

### (a) — Résultante (S4 · O3)

> Quelle est la norme de la résultante $\vec R = \vec F_1 + \vec F_2$ ?

- ( ) $40$ N
  - On a additionné les normes, ou oublié le signe de la composante verticale de $\vec F_2$ : on obtient alors $2\vec F_1$, de norme $40$.
- ( ) $20\sqrt{3}$ N
  - On a échangé $\cos$ et $\sin$ : on a pris la composante verticale $2 \cdot 20 \sin 60°$ au lieu de la composante horizontale $2 \cdot 20 \cos 60°$.
- (X) $20$ N
  - On a $\vec F_1 = (20\cos 60°,\ 20\sin 60°) = (10,\ 10\sqrt{3})$ et $\vec F_2 = (10,\ -10\sqrt{3})$. Les composantes verticales se compensent : $\vec R = (20,\ 0)$ et $\left\Vert \vec R \right\Vert = 20$.
- ( ) $0$ N
  - Seules les composantes verticales se compensent : les composantes horizontales s'additionnent.

## EG2.5 — Surface corporelle

> La formule de Mosteller donne la surface corporelle $S$, en m², à partir de la taille $h$, en cm, et de la masse $w$, en kg : $S = \sqrt{\dfrac{h\,w}{3600}}$. Un patient mesure $150$ cm, donc $S = \sqrt{\dfrac{w}{24}}$.

### (a) — Fonction réciproque (S5 · O6)

> Quelle est la masse $w$ de ce patient en fonction de sa surface corporelle $S$ ?

- ( ) $w = \dfrac{S^{2}}{24}$
  - On a divisé par $24$ au lieu de multiplier : $\dfrac{w}{24} = S^{2}$ donne $w = 24\,S^{2}$.
- ( ) $w = 24\,S$
  - On a multiplié par $24$ sans élever $S$ au carré : pour défaire la racine, il faut élever au carré.
- (X) $w = 24\,S^{2}$
  - De $S = \sqrt{\dfrac{w}{24}}$, on tire $S^{2} = \dfrac{w}{24}$, donc $w = 24\,S^{2}$. Contrôle : $w = 96$ donne $S = \sqrt{4} = 2$, et $24 \cdot 2^{2} = 96$.
- ( ) $w = 24\sqrt{S}$
  - On a appliqué une racine carrée au lieu de défaire celle de la formule : l'opération réciproque de la racine est le carré.

## EG2.6 — Concentration d'un médicament

> La concentration d'un médicament dans le sang décroît de façon exponentielle après la prise. Elle vaut $12$ mg/L trois heures après la prise, puis $3$ mg/L neuf heures après la prise (valeurs choisies).

### (a) — Demi-vie (S6 · O5)

> Quelle était la concentration à la prise ?

- (X) $24$ mg/L
  - Entre $3$ h et $9$ h, la concentration est divisée par $4$ : deux demi-vies en $6$ h, donc $T_{1/2} = 3$ h. Entre la prise et $3$ h, il s'écoule une demi-vie : la concentration était le double de $12$, soit $24$ mg/L.
- ( ) $48$ mg/L
  - On a multiplié $12$ par le facteur $4$ observé entre les deux mesures, qui correspond à $6$ h, alors qu'entre la prise et $3$ h il ne s'écoule qu'une demi-vie.
- ( ) $16{,}5$ mg/L
  - On a prolongé la droite passant par les deux mesures : la décroissance serait linéaire, de $1{,}5$ mg/L par heure, et non exponentielle.
- ( ) $36$ mg/L
  - On a multiplié $12$ par $3$, le nombre d'heures : la décroissance n'est pas proportionnelle au temps.

## EG2.7 — Taille d'un plant

> La hauteur d'un plant, en cm, est une fonction $h$ du temps $t$, en jours. La tangente au graphe de $h$ au point d'abscisse $4$ passe par les points $(4,\,20)$ et $(6,\,30)$.

### (a) — Dérivée et tangente (S7 · O7)

> Que vaut $h'(4)$ ?

- ( ) $20$ cm
  - C'est la hauteur $h(4)$, pas la dérivée : $h'(4)$ est une vitesse de croissance, en cm/jour.
- ( ) $10$ cm/jour
  - On a calculé la variation $30 - 20$ sans la diviser par la durée $6 - 4$.
- ( ) $0{,}2$ jour/cm
  - Le quotient est inversé : on a divisé la variation de $t$ par celle de $h$.
- (X) $5$ cm/jour
  - $h'(4)$ est la pente de la tangente : $\dfrac{30 - 20}{6 - 4} = 5$, en cm par jour.

## EG2.8 — Une réaction enzymatique

> La vitesse d'une réaction catalysée par une enzyme, en µmol/min, dépend de la concentration $s$ du substrat, en mmol/L : $v(s) = \dfrac{6s}{2 + s}$.

### (a) — Règle du quotient (S8 · O2)

> Que vaut $v'(2)$ ?

- ( ) $6$ µmol/min par mmol/L
  - On a dérivé le numérateur et le dénominateur séparément : $\dfrac{6}{1}$. La dérivée d'un quotient n'est pas le quotient des dérivées.
- (X) $\dfrac{3}{4}$ µmol/min par mmol/L
  - $v'(s) = \dfrac{6(2 + s) - 6s \cdot 1}{(2 + s)^{2}} = \dfrac{12}{(2 + s)^{2}}$, donc $v'(2) = \dfrac{12}{16} = \dfrac{3}{4}$.
- ( ) $3$ µmol/min par mmol/L
  - On a oublié d'élever le dénominateur au carré : $\dfrac{12}{2 + s}$ vaut $3$ en $s = 2$.
- ( ) $\dfrac{9}{4}$ µmol/min par mmol/L
  - Erreur de signe dans le numérateur : $6(2 + s) + 6s$ au lieu de $6(2 + s) - 6s$.

## EG2.9 — Un engrais

> Le rendement d'une culture, en tonnes par hectare, dépend de la quantité $x$ d'engrais apportée, en centaines de kg par hectare : $R(x) = -x^{2} + 6x + 2$ pour $x \in [0,\,5]$ (valeurs choisies).

### (a) — Optimisation (S9 · O5)

> Quel est le rendement maximal ?

- ( ) $3$ tonnes par hectare
  - $3$ est la quantité d'engrais pour laquelle $R$ est maximale, pas la valeur du maximum : il faut calculer $R(3)$.
- (X) $11$ tonnes par hectare
  - $R'(x) = -2x + 6$ s'annule en $x = 3$, et $R$ y est maximale sur $[0,\,5]$ : $R(0) = 2$, $R(3) = -9 + 18 + 2 = 11$ et $R(5) = -25 + 30 + 2 = 7$.
- ( ) $7$ tonnes par hectare
  - C'est la valeur à la borne $x = 5$ : le maximum est atteint à l'intérieur de l'intervalle, en $x = 3$, et vaut $11$.
- ( ) $2$ tonnes par hectare
  - C'est la valeur à la borne $x = 0$, la plus petite des trois valeurs comparées, pas la plus grande.

## EG2.10 — Exposition à un médicament

> Après une prise orale, la concentration sanguine d'un médicament vaut $C(t) = \dfrac{6t}{(t^{2} + 1)^{2}}$, en mg/L, où $t$ est le temps en heures.

### (a) — Changement de variable (S10 · O11)

> Que vaut $\displaystyle\int_1^3 C(t)\,dt$, en mg·h/L ?

- ( ) $2$
  - On a gardé les bornes $1$ et $3$ en $u$ : $\left[-\dfrac{3}{u}\right]_1^3 = 2$. Les bornes doivent être $u(1) = 2$ et $u(3) = 10$.
- ( ) $\dfrac{12}{5}$
  - On a écrit $6t\,dt = 6\,du$ au lieu de $3\,du$ : on a oublié le facteur $2$ de $du = 2t\,dt$.
- ( ) $3\ln(5)$
  - On a pris pour primitive de $\dfrac{3}{u^{2}}$ la fonction $3\ln(u)$ : la primitive de $\dfrac{1}{u^{2}}$ est $-\dfrac{1}{u}$.
- (X) $\dfrac{6}{5}$
  - On pose $u = t^{2} + 1$, donc $du = 2t\,dt$ et $6t\,dt = 3\,du$. Les bornes deviennent $u(1) = 2$ et $u(3) = 10$ : $\displaystyle\int_2^{10} \dfrac{3}{u^{2}}\,du = \left[-\dfrac{3}{u}\right]_2^{10} = -\dfrac{3}{10} + \dfrac{3}{2} = \dfrac{6}{5}$.

## EG2.11 — Respiration

> Au repos, une personne effectue $20$ cycles respiratoires par minute. Le volume d'air dans ses poumons oscille entre $2{,}5$ L, en fin d'expiration, et $3{,}5$ L, en fin d'inspiration. On choisit $t = 0$ à la fin d'une expiration, avec $t$ en secondes, et on modélise ce volume par $V(t) = M + A\cos\left(\dfrac{2\pi}{T}(t - h)\right)$.

### (a) — Modèle périodique (S6 · O7)

> Quelle expression convient pour $V(t)$ ?

- (X) $3 + \dfrac{1}{2}\cos\left(\dfrac{2\pi}{3}\left(t - \dfrac{3}{2}\right)\right)$
  - $M = \dfrac{2{,}5 + 3{,}5}{2} = 3$ et $A = 3{,}5 - 3 = \dfrac{1}{2}$. Un cycle dure $\dfrac{60}{20} = 3$ s, donc $T = 3$. Le volume est minimal en $t = 0$ et maximal une demi-période plus tard : $h = \dfrac{3}{2}$.
- ( ) $3 + \dfrac{1}{2}\cos\left(\dfrac{2\pi}{3}\,t\right)$
  - On a pris $h = 0$ : en $t = h$, le cosinus vaut $1$ et le volume est maximal, alors qu'il est minimal en $t = 0$.
- ( ) $3 + \cos\left(\dfrac{2\pi}{3}\left(t - \dfrac{3}{2}\right)\right)$
  - On a pris $A = 1$, l'écart entre le maximum et le minimum. L'amplitude en est la moitié.
- ( ) $3 + \dfrac{1}{2}\cos\left(\dfrac{2\pi}{20}\left(t - \dfrac{3}{2}\right)\right)$
  - On a pris $T = 20$, le nombre de cycles par minute. La période est la durée d'un cycle, soit $3$ s.

## EG2.12 — Dérivée plausible

> La concentration d'un médicament dans le sang est $C(t) = 40 \cdot \left(\dfrac{1}{2}\right)^{t/4}$, en mg/L, où $t$ est le temps écoulé depuis la prise, en heures. On donne $\ln(2) \approx 0{,}69$.

### (a) — Plausibilité d'une dérivée (S7 · O8)

> Laquelle de ces valeurs de $C'(4)$, en mg/L par heure, est compatible avec les taux de variation moyens $T_{[0,4]}(C)$ et $T_{[4,8]}(C)$ ?

- ( ) $5\ln(2)$
  - La valeur est positive, alors que $C$ est décroissante : $C'(4)$ est négative.
- ( ) $-10\ln(2)$
  - Cette valeur vaut environ $-6{,}9$, en dessous de $T_{[0,4]}(C) = -5$. C'est $C'(0)$ : on a oublié le facteur $\left(\dfrac{1}{2}\right)^{t/4}$, qui vaut $\dfrac{1}{2}$ en $t = 4$.
- (X) $-5\ln(2)$
  - On a $C(0) = 40$, $C(4) = 20$, $C(8) = 10$, donc $T_{[0,4]}(C) = -5$ et $T_{[4,8]}(C) = -2{,}5$. Comme $C$ est décroissante et que sa décroissance ralentit, $C'(4)$ est compris entre ces deux nombres, et $-5\ln(2) \approx -3{,}45$ convient.
- ( ) $-20\ln(2)$
  - Cette valeur vaut environ $-13{,}8$, bien plus négative que les deux taux moyens : on a oublié le facteur $\dfrac{1}{4}$ de la chain rule.

## EG2.13 — Croissance bactérienne

> Une culture compte $800$ bactéries au départ, et son effectif double toutes les $10$ minutes. On note $N(t) = 800 \cdot 2^{t/10}$ le nombre de bactéries, où $t$ est le temps écoulé, en minutes.

### (a) — Taux de variation instantané (S8 · O6)

> Que vaut $N'(10)$ ?

- ( ) $1600\ln(2)$ bactéries par minute
  - On a oublié le facteur $\dfrac{1}{10}$ de la chain rule, la dérivée de l'exposant $\dfrac{t}{10}$.
- ( ) $160$ bactéries par minute
  - On a oublié le facteur $\ln(2)$ : la dérivée de $2^{u}$ est $\ln(2)\,2^{u}\,u'$.
- ( ) $800$ bactéries par minute
  - On a appliqué la règle des puissances : $800 \cdot \dfrac{t}{10}\,2^{t/10 - 1}$ vaut $800$ en $t = 10$. Ici, la variable est dans l'exposant.
- (X) $160\ln(2)$ bactéries par minute
  - Par la chain rule, $\left(2^{t/10}\right)' = \dfrac{\ln(2)}{10}\,2^{t/10}$. Donc $N'(10) = 800 \cdot \dfrac{\ln(2)}{10} \cdot 2 = 160\ln(2)$.

## EG2.14 — Rétrécissement d'une artère

> Le débit sanguin dans une artère de rayon $r$ est $Q(r) = k\,r^{4}$, où $k$ est une constante strictement positive. Un dépôt de plaque réduit de $20\,\%$ le rayon, qui passe de $r_0$ à $0{,}8\,r_0$.

### (a) — Approximation parabolique (S9 · O6)

> Quelle valeur l'approximation parabolique de $Q$ au point d'appui $r_0$ donne-t-elle pour le quotient $\dfrac{Q(0{,}8\,r_0)}{Q(r_0)}$ ?

- ( ) $0{,}2$
  - C'est l'approximation affine $1 + 4(-0{,}2)$ : on s'est arrêté avant le terme du second degré.
- (X) $0{,}44$
  - Avec $h = -0{,}2\,r_0$, $Q(r_0 + h) \approx Q(r_0) + Q'(r_0)\,h + \dfrac{Q''(r_0)}{2}\,h^{2}$, avec $Q'(r_0) = 4k\,r_0^{3}$ et $Q''(r_0) = 12k\,r_0^{2}$. Le quotient vaut $1 + 4(-0{,}2) + 6 \cdot 0{,}04 = 0{,}44$.
- ( ) $0{,}68$
  - On a oublié le facteur $\dfrac{1}{2}$ du terme parabolique : $1 - 0{,}8 + 12 \cdot 0{,}04 = 0{,}68$.
- ( ) $0{,}8$
  - C'est le quotient des rayons, pas celui des débits : le débit dépend de $r^{4}$.

## EG2.15 — Deux courbes qui se coupent

> On considère les courbes de $f(x) = x + 2$ et de $g(x) = x^{2}$. Elles se coupent en $x = -1$ et en $x = 2$.

### (a) — Aire entre deux courbes (S10 · O14)

> Quelle est l'aire comprise entre ces deux courbes ?

- ( ) $-\dfrac{9}{2}$
  - On a intégré « bas − haut » : une aire est positive. Sur $[-1,\,2]$, la droite est au-dessus de la parabole.
- (X) $\dfrac{9}{2}$
  - Sur $[-1,\,2]$, $x + 2 \geq x^{2}$ : $\displaystyle\int_{-1}^{2} \left(x + 2 - x^{2}\right)dx = \left[\dfrac{x^{2}}{2} + 2x - \dfrac{x^{3}}{3}\right]_{-1}^{2} = \dfrac{10}{3} + \dfrac{7}{6} = \dfrac{9}{2}$.
- ( ) $\dfrac{10}{3}$
  - On a intégré sur $[0,\,2]$ : l'aire commence au premier point d'intersection, $x = -1$.
- ( ) $\dfrac{15}{2}$
  - C'est l'aire sous la droite seule : il faut retrancher celle sous la parabole.

## EG2.16 — Vaccins et virus

> Pour un vaccin $v$ et un virus $e$, $\alpha(v, e)$ signifie « $v$ protège contre $e$ ».

### (a) — Traduction d'un énoncé quantifié (S1 · O1)

> Quelle phrase traduit $\exists\, v,\ \forall\, e,\ \alpha(v, e)$ ?

- ( ) Pour tout virus, il existe un vaccin qui protège contre lui.
  - L'ordre des quantificateurs est inversé : c'est la traduction de $\forall\, e,\ \exists\, v,\ \alpha(v, e)$, où le vaccin peut dépendre du virus.
- ( ) Tout vaccin protège contre au moins un virus.
  - C'est la traduction de $\forall\, v,\ \exists\, e,\ \alpha(v, e)$ : les quantificateurs portent sur les mauvaises variables.
- (X) Il existe un vaccin qui protège contre tous les virus.
  - On commence par choisir un vaccin ($\exists\, v$), puis on demande qu'il convienne pour tous les virus ($\forall\, e$) : le vaccin ne dépend pas du virus.
- ( ) Aucun vaccin ne protège contre tous les virus.
  - C'est la négation de l'énoncé : $\forall\, v,\ \exists\, e,\ \lnot\alpha(v, e)$.

## EG2.17 — Une rampe d'accès

> Une rampe d'accès rectiligne de $10$ m de long fait un angle de $60°$ avec le sol horizontal.

### (a) — Trigonométrie dans un triangle rectangle (S2 · O4)

> Quelle est l'emprise de la rampe au sol, c'est-à-dire la distance horizontale qu'elle couvre ?

- ( ) $5\sqrt{3}$ m
  - On a échangé $\cos$ et $\sin$ : $10\sin 60° = 5\sqrt{3}$ est la hauteur franchie, pas l'emprise au sol.
- (X) $5$ m
  - La rampe est l'hypoténuse et l'emprise est le côté adjacent à l'angle de $60°$ : $10\cos 60° = 10 \cdot \dfrac{1}{2} = 5$.
- ( ) $20$ m
  - On a divisé $10$ par $\cos 60°$ au lieu de le multiplier : l'emprise ne peut pas dépasser la longueur de la rampe.
- ( ) $5\sqrt{2}$ m
  - On a pris la valeur de $\cos 45°$, qui vaut $\dfrac{\sqrt{2}}{2}$, au lieu de celle de $\cos 60°$.

## EG2.18 — Le saut d'une grenouille

> Une grenouille saute depuis le sol, au pied d'une pente, et retombe sur cette pente. Dans un repère où l'axe des $x$ est horizontal, au niveau du sol, et l'axe des $y$ vertical (unités : dm), la trajectoire suit $y = -x^{2} + 8x - 7$ et la pente suit la droite d'équation $x - y = 1$. Le saut commence en $x = 1$ : le point d'arrivée vérifie donc $x > 1$.

### (a) — Interpréter les solutions (S3 · O3)

> À quelle hauteur au-dessus du sol la grenouille retombe-t-elle ?

- ( ) $0$ dm
  - C'est l'ordonnée du point de départ $(1,\,0)$, que la condition $x > 1$ écarte.
- ( ) $6$ dm
  - $6$ est l'abscisse du point d'arrivée. La solution est un couple, et la hauteur est son ordonnée.
- ( ) $-5$ dm
  - Erreur de signe en isolant $y$ : $x - y = 1$ donne $y = x - 1$, et non $y = 1 - x$.
- (X) $5$ dm
  - La droite donne $y = x - 1$. En remplaçant, $x - 1 = -x^{2} + 8x - 7$, soit $x^{2} - 7x + 6 = 0$ : $x = 1$ ou $x = 6$. La condition $x > 1$ écarte le point de départ $(1,\,0)$, il reste $(6,\,5)$.

## EG2.19 — Produit vectoriel

> Soit $\vec u = (1, 2, 0)$ et $\vec v = (0, 1, 1)$.

### (a) — Produit vectoriel (S4 · O2)

> Que vaut $\vec u \times \vec v$ ?

- ( ) $(-2,\, 1,\, -1)$
  - C'est $\vec v \times \vec u$ : le sens est opposé, car le produit vectoriel change de signe quand on échange les facteurs.
- ( ) $(2,\, 1,\, 1)$
  - Erreur de signe sur la deuxième composante : ce vecteur n'est pas orthogonal à $\vec u$, car $2 + 2 \neq 0$.
- (X) $(2,\, -1,\, 1)$
  - $\vec u \times \vec v = (2 \cdot 1 - 0 \cdot 1,\ 0 \cdot 0 - 1 \cdot 1,\ 1 \cdot 1 - 2 \cdot 0) = (2,\, -1,\, 1)$. Contrôle : ce vecteur est orthogonal à $\vec u$ et à $\vec v$, car $2 - 2 + 0 = 0$ et $0 - 1 + 1 = 0$.
- ( ) $(0,\, 2,\, 0)$
  - On a multiplié les composantes une à une : c'est un produit composante par composante, qui n'est pas le produit vectoriel.

## EG2.20 — Une poche de glucose

> Une poche contient $250$ mL de solution de glucose à $12$ g/L. On y ajoute un volume $V$ d'eau, en litres, sans retirer de solution. La concentration du mélange est $C(V)$, en g/L.

### (a) — Concentration d'un mélange (S5 · O1)

> Que vaut $C(0{,}5)$ ?

- (X) $4$ g/L
  - La poche contient $0{,}25 \cdot 12 = 3$ g de glucose, donc $C(V) = \dfrac{3}{0{,}25 + V}$ et $C(0{,}5) = \dfrac{3}{0{,}75} = 4$.
- ( ) $3$ g/L
  - On a cru que doubler le volume d'eau ajouté, de $0{,}25$ L à $0{,}5$ L, divise encore la concentration par deux à partir de $6$ g/L. C'est le volume total $0{,}25 + V$ qui intervient.
- ( ) $6$ g/L
  - On a divisé la masse $3$ g par le volume ajouté $0{,}5$ L, en oubliant le volume initial $0{,}25$ L.
- ( ) $24$ g/L
  - On a divisé la concentration initiale $12$ g/L par le volume ajouté : c'est la masse de glucose, et non la concentration, qu'il faut diviser par le volume total.

---

# Série G3 — Récap globale, série 3

## EG3.1 — Une concentration qui baisse

> La concentration d'une substance dans le sang vaut $24$ mg/L en $t = 0$ et $18$ mg/L en $t = 2$ h. On note $C(t)$ cette concentration.

### (a) — Variation relative (S7 · O1)

> Que vaut $\Delta^{rel}_{[0,2]}(C)$ ?

- ( ) $-6$ mg/L
  - C'est la variation absolue $\Delta_{[0,2]}(C)$ : elle n'est pas rapportée à la valeur initiale.
- (X) $-25\,\%$
  - $\Delta^{rel}_{[0,2]}(C) = \dfrac{C(2) - C(0)}{C(0)} = \dfrac{18 - 24}{24} = -\dfrac{1}{4}$.
- ( ) $-3$ mg/L par heure
  - C'est le taux de variation moyen $T_{[0,2]}(C)$ : on a divisé la variation absolue par la durée, pas par la valeur initiale.
- ( ) $-\dfrac{1}{3}$
  - On a divisé la variation absolue par la valeur finale $C(2) = 18$ au lieu de la valeur initiale $C(0) = 24$.

## EG3.2 — Une inéquation

### (a) — Inéquation du premier degré (S3 · O2)

> Quelles sont les solutions de $4 - 3x \geq 10$ ?

- (X) $]-\infty,\,-2]$
  - $4 - 3x \geq 10$ équivaut à $-3x \geq 6$. On divise par $-3$, qui est négatif : le sens de l'inégalité s'inverse, donc $x \leq -2$.
- ( ) $[-2,\,+\infty[$
  - On a divisé par $-3$ sans inverser le sens de l'inégalité.
- ( ) $]-\infty,\,-2[$
  - Le $-2$ convient : $4 - 3 \cdot (-2) = 10$, et l'inégalité de départ est large.
- ( ) $]-\infty,\,2]$
  - Erreur de signe : $\dfrac{6}{-3} = -2$, pas $2$.

## EG3.3 — Un enclos contre un mur

> Un éleveur veut clôturer un enclos rectangulaire de $50$ m², adossé à un mur : seuls trois côtés sont à clôturer. On note $x$ la longueur, en m, des deux côtés perpendiculaires au mur.

### (a) — Optimisation (S9 · O5)

> Quelle est la longueur minimale de clôture ?

- ( ) $30$ m
  - On a compté les quatre côtés : $2(5 + 10) = 30$. Or le mur ne se clôture pas.
- ( ) $5$ m
  - C'est la position du minimum, pas sa valeur : la longueur de clôture est $P(5)$.
- (X) $20$ m
  - Le côté parallèle au mur mesure $\dfrac{50}{x}$, donc la clôture mesure $P(x) = 2x + \dfrac{50}{x}$ pour $x > 0$. On a $P'(x) = 2 - \dfrac{50}{x^{2}} = \dfrac{2(x - 5)(x + 5)}{x^{2}}$, négative sur $]0,\,5[$ et positive sur $]5,\,+\infty[$ : le minimum global est atteint en $x = 5$, et $P(5) = 10 + 10 = 20$.
- ( ) $10$ m
  - C'est la longueur du côté parallèle au mur, $\dfrac{50}{5}$, pas la longueur totale de clôture.

## EG3.4 — Un énoncé quantifié

> On considère l'énoncé « $\forall\, x \in \mathbb{R},\ x > 2 \Rightarrow x^{2} > 4$ ».

### (a) — Négation d'une implication (S1 · O2)

> Quelle est sa négation ?

- ( ) « $\forall\, x \in \mathbb{R},\ x > 2 \Rightarrow x^{2} \leq 4$ »
  - On a nié la conclusion sans changer le quantificateur : la négation d'un « pour tout » est un « il existe ».
- ( ) « $\exists\, x \in \mathbb{R},\ x \leq 2 \Rightarrow x^{2} \leq 4$ »
  - On a nié chaque proposition de l'implication : la négation d'une implication n'est pas une implication.
- (X) « $\exists\, x \in \mathbb{R},\ x > 2 \land x^{2} \leq 4$ »
  - On échange $\forall$ et $\exists$, puis on nie l'implication : elle est fausse exactement quand l'hypothèse est vraie et la conclusion fausse. Cette négation est fausse, car l'énoncé de départ est vrai.
- ( ) « $\exists\, x \in \mathbb{R},\ x \leq 2 \land x^{2} > 4$ »
  - On a nié l'hypothèse au lieu de la conclusion. Cette phrase est d'ailleurs vraie ($x = -3$), alors que l'énoncé de départ l'est aussi : elle ne peut pas être sa négation.

## EG3.5 — Une décroissance radioactive

> Un radioélément a une demi-vie de $8$ jours. On note $N_0$ le nombre de ses atomes dans un échantillon à l'instant initial.

### (a) — Demi-vie (S6 · O5)

> Après combien de jours reste-t-il $\dfrac{N_0}{32}$ atomes ?

- (X) $40$ jours
  - $\dfrac{1}{32} = 2^{-5}$ : il faut $5$ demi-vies, soit $5 \cdot 8 = 40$ jours.
- ( ) $5$ jours
  - $5$ est le nombre de demi-vies, pas le nombre de jours.
- ( ) $4$ jours
  - On a divisé $32$ par $8$ : la quantité est divisée par $2$ à chaque demi-vie, pas par $8$.
- ( ) $256$ jours
  - On a multiplié $32$ par $8$ : c'est l'exposant $5$ de $2^{5} = 32$ qu'il faut multiplier par $8$.

## EG3.6 — Un débit mesuré

> On mesure toutes les $4$ minutes le débit $q(t)$ d'un ruisseau, en L/min, où $t$ est le temps en minutes : $q(0) = 9$, $q(4) = 5$, $q(8) = 3$ et $q(12) = 3$.

### (a) — Méthode des trapèzes (S10 · O15)

> Quelle estimation du volume écoulé entre $0$ et $12$ minutes la méthode des trapèzes donne-t-elle ?

- ( ) $68$ L
  - C'est l'estimation par des rectangles mesurés à gauche : $4(9 + 5 + 3)$.
- (X) $56$ L
  - Les trois trapèzes valent $\dfrac{4(9 + 5)}{2} = 28$, $\dfrac{4(5 + 3)}{2} = 16$ et $\dfrac{4(3 + 3)}{2} = 12$, soit $28 + 16 + 12 = 56$.
- ( ) $44$ L
  - C'est l'estimation par des rectangles mesurés à droite : $4(5 + 3 + 3)$.
- ( ) $112$ L
  - On a oublié de diviser par $2$ : l'aire d'un trapèze est $(t_{i+1} - t_i)\dfrac{q_i + q_{i+1}}{2}$.

## EG3.7 — Vecteurs colinéaires

### (a) — Colinéarité (S4 · O2)

> Pour quelle valeur de $k$ les vecteurs $(k,\,6)$ et $(2,\,-3)$ sont-ils colinéaires ?

- ( ) $k = 4$
  - On a oublié le signe du facteur : $(k,\,6) = -2 \cdot (2,\,-3)$, donc $k$ est négatif.
- ( ) $k = 9$
  - C'est la valeur qui rend les vecteurs orthogonaux : $2k + 6 \cdot (-3) = 0$. On a calculé le produit scalaire au lieu de chercher un multiple.
- (X) $k = -4$
  - Deux vecteurs sont colinéaires si l'un est un multiple de l'autre : de $6 = -2 \cdot (-3)$, on tire $k = -2 \cdot 2 = -4$.
- ( ) $k = -1$
  - Les proportions sont inversées : $\dfrac{k}{2} = \dfrac{-3}{6}$ au lieu de $\dfrac{k}{2} = \dfrac{6}{-3}$.

## EG3.8 — Une dérivée composée

> Soit $g(x) = \sqrt{x^{2} + 16}$.

### (a) — Chain rule (S8 · O3)

> Que vaut $g'(3)$ ?

- ( ) $\dfrac{1}{10}$
  - On a oublié le facteur $2x$, dérivée de la fonction intérieure $x^{2} + 16$ : $\dfrac{1}{2\sqrt{25}} = \dfrac{1}{10}$.
- ( ) $\dfrac{6}{5}$
  - On a oublié le facteur $\dfrac{1}{2}$ de la dérivée de la racine : $\dfrac{2 \cdot 3}{\sqrt{25}}$.
- (X) $\dfrac{3}{5}$
  - Par la chain rule, $g'(x) = \dfrac{1}{2\sqrt{x^{2} + 16}} \cdot 2x = \dfrac{x}{\sqrt{x^{2} + 16}}$, donc $g'(3) = \dfrac{3}{\sqrt{25}} = \dfrac{3}{5}$.
- ( ) $5$
  - C'est la valeur $g(3) = \sqrt{25}$, pas celle de la dérivée.

## EG3.9 — Puissances rationnelles

### (a) — Exposant fractionnaire négatif (S2 · O1)

> Que vaut $27^{-2/3}$ ?

- (X) $\dfrac{1}{9}$
  - $27^{-2/3} = \dfrac{1}{27^{2/3}} = \dfrac{1}{\left(\sqrt[3]{27}\right)^{2}} = \dfrac{1}{3^{2}}$.
- ( ) $9$
  - On a ignoré le signe de l'exposant : un exposant négatif donne l'inverse.
- ( ) $-9$
  - Un exposant négatif ne change pas le signe du résultat : il donne l'inverse.
- ( ) $\dfrac{1}{729}$
  - On a oublié la racine cubique : $27^{-2} = \dfrac{1}{729}$. Le dénominateur $3$ de l'exposant $-\dfrac{2}{3}$ est une racine cubique.

## EG3.10 — Un domaine

> Soit $f(x) = \dfrac{1}{\sqrt{x^{2} - 16}}$.

### (a) — Domaine (S5 · O1)

> Quel est le domaine de $f$ ?

- ( ) $\mathbb{R} \setminus \{-4,\,4\}$
  - On a oublié la condition de la racine : sur $]-4,\,4[$, $x^{2} - 16$ est négatif.
- (X) $]-\infty,\,-4[ \ \cup\ ]4,\,+\infty[$
  - La racine impose $x^{2} - 16 \geq 0$ et le dénominateur impose $\sqrt{x^{2} - 16} \neq 0$, donc $x^{2} > 16$, c'est-à-dire $x < -4$ ou $x > 4$.
- ( ) $]-\infty,\,-4] \cup [4,\,+\infty[$
  - On n'a retenu que la condition de la racine : en $-4$ et en $4$, le dénominateur s'annule.
- ( ) $]4,\,+\infty[$
  - Les réels inférieurs à $-4$ conviennent aussi : $(-5)^{2} = 25 > 16$.

## EG3.11 — Une intégrale par parties

### (a) — Intégration par parties (S10 · O12)

> Que vaut $\displaystyle\int_1^{e} x\,\ln(x)\,dx$ ?

- ( ) $\dfrac{e^{2}}{2}$
  - On a oublié le second terme de l'intégration par parties, $-\displaystyle\int_1^{e} \dfrac{x}{2}\,dx$.
- ( ) $\dfrac{3e^{2} - 1}{4}$
  - Erreur de signe : le second terme se soustrait, on a calculé $\dfrac{e^{2}}{2} + \dfrac{e^{2} - 1}{4}$.
- (X) $\dfrac{e^{2} + 1}{4}$
  - On pose $u(x) = \ln(x)$ et $v'(x) = x$, donc $u'(x) = \dfrac{1}{x}$ et $v(x) = \dfrac{x^{2}}{2}$ : $\Big[\dfrac{x^{2}}{2}\ln(x)\Big]_1^{e} - \displaystyle\int_1^{e} \dfrac{x}{2}\,dx = \dfrac{e^{2}}{2} - \dfrac{e^{2} - 1}{4} = \dfrac{e^{2} + 1}{4}$.
- ( ) $\dfrac{e^{2} - 1}{4}$
  - C'est la valeur du second terme, $\displaystyle\int_1^{e} \dfrac{x}{2}\,dx$ : on a oublié le terme entre crochets.

## EG3.12 — Une trajectoire

> Un projectile suit la trajectoire $y = -x^{2} + 8x$, où $y$ est la hauteur et $x$ la distance horizontale, toutes deux en mètres.

### (a) — Équation du second degré (S3 · O5)

> À quelle(s) distance(s) le projectile est-il à la hauteur $12$ m ?

- ( ) $0$ m et $8$ m
  - On a résolu $y = 0$ : ce sont les distances auxquelles le projectile est au sol.
- ( ) $4$ m seulement
  - C'est l'abscisse du sommet, où la hauteur vaut $16$ m, pas $12$ m.
- ( ) $-6$ m et $-2$ m
  - Erreur de signe dans la formule : pour $x^{2} - 8x + 12 = 0$, $-b = +8$. Une distance négative ne convient d'ailleurs pas ici.
- (X) $2$ m et $6$ m
  - $-x^{2} + 8x = 12$ équivaut à $x^{2} - 8x + 12 = 0$, de discriminant $64 - 48 = 16$ : $x = \dfrac{8 \pm 4}{2}$, donc $x = 2$ ou $x = 6$.

## EG3.13 — Limite d'un quotient

> On sait que $\lim\limits_{x \to 2} f(x) = 4$ et $\lim\limits_{x \to 2} g(x) = -3$.

### (a) — Propriétés des limites (S7 · O4)

> Que peut-on dire de $\lim\limits_{x \to 2} \dfrac{g(x)}{f(x) - 4}$ ?

- (X) Les propriétés des limites ne permettent pas de conclure.
  - Le dénominateur $f(x) - 4$ tend vers $0$ : la règle du quotient ne s'applique pas, et les données ne permettent pas de conclure.
- ( ) Elle vaut $0$.
  - On a appliqué la règle du quotient avec un dénominateur nul, en lisant $\dfrac{-3}{0}$ comme $0$. On ne divise jamais par une limite nulle.
- ( ) Elle vaut $-\infty$.
  - Le numérateur tend vers un nombre négatif, mais le signe de $f(x) - 4$ près de $2$ n'est pas connu : on ne peut pas affirmer que la limite est $-\infty$.
- ( ) Elle vaut $-3$.
  - On a ignoré le dénominateur, en ne gardant que la limite du numérateur.

## EG3.14 — Éléments et sous-ensembles

> Soit $A = \{2,\,4,\,6\}$.

### (a) — Appartenance et inclusion (S1 · O2)

> Quelle affirmation est vraie ?

- ( ) $\{4\} \in A$
  - $\{4\}$ est un sous-ensemble de $A$, pas un élément : les éléments de $A$ sont $2$, $4$ et $6$.
- (X) $\{2,\,6\} \subseteq A$
  - Chaque élément de $\{2,\,6\}$ appartient à $A$.
- ( ) $\varnothing \in A$
  - $\varnothing \subseteq A$ est vrai, mais $\varnothing$ n'est pas l'un des éléments listés de $A$.
- ( ) $6 \subseteq A$
  - $6$ est un élément de $A$, pas un ensemble : on écrit $6 \in A$.

## EG3.15 — Extrema globaux

> Soit $f(x) = x^{3} - 3x^{2}$, dont la dérivée vaut $f'(x) = 3x(x - 2)$.

### (a) — Extrema sur un intervalle ouvert (S9 · O3)

> Que peut-on dire des extrema globaux de $f$ sur $]-1,\,4[$ ?

- ( ) $f$ admet un maximum global égal à $16$, atteint en $4$, et un minimum global égal à $-4$, atteint en $2$.
  - L'intervalle est ouvert : $4$ n'en fait pas partie, donc $16$ n'est pas atteint.
- ( ) $f$ admet un maximum global égal à $0$, atteint en $0$, et un minimum global égal à $-4$, atteint en $2$.
  - Le maximum en $0$ est seulement local : $f(3) = 0$, puis $f$ continue de croître, et $f(x)$ s'approche de $16$ près de $4$.
- (X) $f$ admet un minimum global, égal à $-4$ et atteint en $2$, mais pas de maximum global.
  - $f$ est croissante sur $]-1,\,0[$, décroissante sur $]0,\,2[$, puis croissante sur $]2,\,4[$. On a $f(2) = -4$, et $f(x) > -4$ ailleurs. Près de $4$, $f$ s'approche de $f(4) = 16$ sans l'atteindre, car $4$ est exclu : il n'y a pas de maximum global.
- ( ) $f$ n'admet ni maximum global ni minimum global.
  - Le minimum $-4$ est atteint en $2$, à l'intérieur de l'intervalle : c'est un minimum global.

## EG3.16 — Un pH qui change

> Le pH d'une solution se calcule par $\mathrm{pH} = -\log_{10}\left([\mathrm{H}^+]\right)$, où $[\mathrm{H}^+]$ est la concentration en ions hydrogène, en mol/L. Une solution a un pH de $5$.

### (a) — Logarithme décimal (S6 · O4)

> Quel est son pH si l'on multiplie $[\mathrm{H}^+]$ par $1000$ ?

- (X) $2$
  - Un pH de $5$ correspond à $[\mathrm{H}^+] = 10^{-5}$. Multiplié par $1000 = 10^{3}$, cela donne $10^{-2}$, donc $\mathrm{pH} = -\log_{10}\left(10^{-2}\right) = 2$.
- ( ) $8$
  - On a ajouté $3$ au pH : quand la concentration augmente, le pH diminue.
- ( ) $3$
  - C'est $\log_{10}(1000)$, le logarithme du facteur, pas le nouveau pH.
- ( ) $-2$
  - On a oublié le signe $-$ dans la définition : $\log_{10}\left(10^{-2}\right) = -2$, et le pH est son opposé.

## EG3.17 — Une valeur de la tangente

> On sait que $\cos\theta = -\dfrac{3}{5}$ et que $\theta \in \left[\dfrac{\pi}{2},\,\pi\right]$.

### (a) — Tangente (S2 · O4)

> Que vaut $\tan\theta$ ?

- ( ) $\dfrac{4}{3}$
  - On a oublié le signe du cosinus : il est négatif dans le deuxième quadrant, donc la tangente aussi.
- (X) $-\dfrac{4}{3}$
  - $\sin^{2}\theta = 1 - \dfrac{9}{25} = \dfrac{16}{25}$, et $\sin\theta \geq 0$ dans le deuxième quadrant : $\sin\theta = \dfrac{4}{5}$. Donc $\tan\theta = \dfrac{\sin\theta}{\cos\theta} = \dfrac{4/5}{-3/5} = -\dfrac{4}{3}$.
- ( ) $-\dfrac{3}{4}$
  - Le quotient est inversé : c'est $\dfrac{\cos\theta}{\sin\theta}$.
- ( ) $\dfrac{4}{5}$
  - C'est $\sin\theta$, pas $\tan\theta$.

## EG3.18 — Une dérivée suspecte

> Un étudiant affirme que la dérivée de $f(x) = e^{-x^{2}}$ est $f'(x) = 2x\,e^{-x^{2}}$.

### (a) — Détecter une dérivée impossible (S8 · O5)

> Quel contrôle montre, sans refaire le calcul, que sa réponse est fausse ?

- (X) Le signe : $f$ décroît sur $\mathbb{R}^{+}$, alors que sa formule donne $f'(x) > 0$ pour $x > 0$.
  - Pour $x > 0$, $x^{2}$ augmente, donc $e^{-x^{2}}$ diminue : la dérivée doit y être négative. La bonne dérivée est $f'(x) = -2x\,e^{-x^{2}}$.
- ( ) La valeur en $0$ : sa formule donne $f'(0) = 2$.
  - Sa formule donne $f'(0) = 0$, comme la bonne dérivée : ce contrôle ne détecte rien.
- ( ) Le domaine : sa formule n'est pas définie en $0$.
  - Sa formule est définie sur $\mathbb{R}$, comme $f$ : ce contrôle ne détecte rien.
- ( ) Aucun : sa réponse est correcte.
  - Il manque le signe moins de la dérivée de la fonction intérieure $-x^{2}$.

## EG3.19 — Composer deux fonctions

> Les fonctions $f$ et $g$ sont définies sur $\{0,\,1,\,2,\,3\}$ par $f(0) = 1$, $f(1) = 3$, $f(2) = 0$, $f(3) = 2$ et $g(0) = 4$, $g(1) = -2$, $g(2) = 1$, $g(3) = 6$.

### (a) — Composée (S5 · O5)

> Que vaut $(g \circ f)(1)$ ?

- (X) $6$
  - $(g \circ f)(1) = g\big(f(1)\big) = g(3) = 6$.
- ( ) $3$
  - On s'est arrêté à $f(1)$ : il faut encore appliquer $g$.
- ( ) $-6$
  - On a multiplié $f(1) \cdot g(1)$ : la composée n'est pas le produit.
- ( ) Elle n'existe pas.
  - C'est $(f \circ g)(1)$ qui n'existe pas : $g(1) = -2$ n'appartient pas au domaine de $f$. L'ordre est inversé.

## EG3.20 — Traverser une rivière

> Un poisson nage perpendiculairement aux rives à $0{,}6$ m/s par rapport à l'eau, et le courant l'entraîne à $0{,}8$ m/s parallèlement aux rives. La rivière mesure $30$ m de large.

### (a) — Composantes d'une vitesse (S4 · O2)

> Combien de temps met-il pour traverser ?

- ( ) $30$ s
  - On a divisé par la norme de la vitesse résultante, $\sqrt{0{,}6^{2} + 0{,}8^{2}} = 1$ m/s, qui comprend le courant.
- ( ) $37{,}5$ s
  - On a divisé par la composante du courant, $0{,}8$ m/s, qui est parallèle aux rives.
- (X) $50$ s
  - Seule la composante perpendiculaire aux rives le fait avancer vers l'autre rive : $\dfrac{30}{0{,}6} = 50$ s.
- ( ) $18$ s
  - On a multiplié la largeur par la vitesse, au lieu de les diviser.
