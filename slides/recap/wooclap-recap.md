# Wooclap — Séance récapitulative : séries d'entraînement sur l'analyse (séances 5 à 8)

Un événement Wooclap, 24 questions **QCM à réponse unique**, réparties en cinq séries : une série par séance (de la séance 5 à la séance 8), de deux exercices en contexte et cinq questions, puis une série finale de quatre questions sur une seule situation. Budget : 100 minutes utiles (2 h moins la pause et une marge), soit environ 3 min 30 par question (travail sur papier, vote, correction de la bonne réponse et du détail).

**Séance ou site.** Un exercice ou une question marqué `[site]` (en fin de titre) n'est que sur le site : le script le retire de l'import Wooclap et des slides, et renumérote les questions restantes (a), (b)… Sur le site, chaque série reprend la version de la séance, puis, en fin de page, les questions `[site]` dans la section « Exercices supplémentaires ». Les distracteurs correspondent aux erreurs classiques. Tout se fait sans calculatrice.

**Source unique.** Ce fichier alimente, via `python3 make-wooclap.py` (à lancer dans ce dossier) :

- `wooclap-recap-import.xlsx` : l'import Wooclap complet, et `wooclap-recap-serie-*.xlsx` : un import par série, pour un événement par série en mode autonome (la bonne réponse change de position d'une question à l'autre ; le contexte de l'exercice est repris dans chaque question) ;
- `_corrections.qmd` : les slides, incluses dans `01-recap.qmd` ; pour chaque série, tous les énoncés (pendant le travail), puis, exercice par exercice, les bonnes réponses et le détail ;
- `../../seances/recap/_series.qmd` (page « Récap S5–S8 ») et `_series-s1-s4.qmd` (page « Récap S1–S4 ») : les séries sur le site, en QCM à cocher ; l'analyse de chaque réponse n'y apparaît que si `corrige-exos: true` (dans `seances/recap/_metadata.yml`).

Ne pas éditer ces trois fichiers à la main : corriger ici, puis relancer le script.

**Format.** `# Série k — Thème (séance N)`, suivi de `Durée : X min` (temps de travail de la série, réglé sur le minuteur des slides) ; `## Ek.n — Titre de l'exercice`, suivi éventuellement du contexte commun (lignes `> `) ; `### (x) — Titre court (Sx · Oy)`, suivi de la question (lignes `> `) et des quatre choix (`- (X)` pour la bonne réponse, `- ( )` sinon). Chaque choix est suivi d'une sous-puce : pour la bonne réponse, le détail de la résolution (montré sur les slides et sur le site) ; pour les autres, l'origine de l'erreur (sur le site seulement, après la séance).

Les **séries B1 à B4 et BF** (séances 1 à 4) n'existent que sur le site, sur une page à part (« Récap S1–S4 »), publiée en fin de séance : le script ne les met ni dans l'import Wooclap ni dans les slides, qui se contentent de les annoncer à la fin. La version précédente en huit manches est gardée dans `archive-manches-s5-s8.md`.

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
