# Wooclap — Séance récapitulative : séries d'entraînement sur l'analyse (séances 5 à 8)

Un événement Wooclap, 24 questions **QCM à réponse unique**, réparties en cinq séries : une série par séance (de la séance 5 à la séance 8), de deux exercices en contexte et cinq questions, puis une série finale de quatre questions sur une seule situation. Budget : 100 minutes utiles (2 h moins la pause et une marge), soit environ 3 min 30 par question (travail sur papier, vote, correction de la bonne réponse et du détail).

**Séance ou site.** Un exercice ou une question marqué `[site]` (en fin de titre) n'est que sur le site : le script le retire de l'import Wooclap et des slides, et renumérote les questions restantes (a), (b)… Sur le site, chaque série reprend la version de la séance, puis les questions `[site]` dans une section « Pour aller plus loin ». Les distracteurs correspondent aux erreurs classiques. Tout se fait sans calculatrice.

**Source unique.** Ce fichier alimente, via `python3 make-wooclap.py` (à lancer dans ce dossier) :

- `wooclap-recap-import.xlsx` : l'import Wooclap complet, et `wooclap-recap-serie-*.xlsx` : un import par série, pour un événement par série en mode autonome (la bonne réponse change de position d'une question à l'autre ; le contexte de l'exercice est repris dans chaque question) ;
- `_corrections.qmd` : les slides, incluses dans `01-recap.qmd` ; pour chaque série, tous les énoncés (pendant le travail), puis, exercice par exercice, les bonnes réponses et le détail ;
- `../../seances/recap/_series.qmd` (page « Récap S5–S8 ») et `_series-s1-s4.qmd` (page « Récap S1–S4 ») : les séries sur le site, en QCM à cocher ; l'analyse de chaque réponse n'y apparaît que si `corrige-exos: true` (dans `seances/recap/_metadata.yml`).

Ne pas éditer ces trois fichiers à la main : corriger ici, puis relancer le script.

**Format.** `# Série k — Thème (séance N)`, suivi de `Durée : X min` (temps de travail de la série, réglé sur le minuteur des slides) ; `## Ek.n — Titre de l'exercice`, suivi éventuellement du contexte commun (lignes `> `) ; `### (x) — Titre court (Sx · Oy)`, suivi de la question (lignes `> `) et des quatre choix (`- (X)` pour la bonne réponse, `- ( )` sinon). Chaque choix est suivi d'une sous-puce : pour la bonne réponse, le détail de la résolution (montré sur les slides et sur le site) ; pour les autres, l'origine de l'erreur (sur le site seulement, après la séance).

Les **séries B1 à B4** (séances 1 à 4) n'existent que sur le site, sur une page à part (« Récap S1–S4 »), publiée en fin de séance : le script ne les met ni dans l'import Wooclap ni dans les slides, qui se contentent de les annoncer à la fin. La version précédente en huit manches est gardée dans `archive-manches-s5-s8.md`.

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

> Sur une journée, la température corporelle d'une personne oscille entre $36{,}5$ °C, atteinte à $4$ h, et $37{,}5$ °C, atteinte à $16$ h (valeurs choisies). On la modélise par $T(t) = M + A\cos\left(\dfrac{2\pi}{P}(t - h)\right)$, où $t$ est l'heure de la journée et $P$ la période.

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

### (b) — Modélisation (S6 · O7)

> Quel modèle convient ?

- (X) $T(t) = 37 + 0{,}5\cos\left(\dfrac{\pi}{12}(t - 16)\right)$
  - La période vaut $24$ h, donc $\dfrac{2\pi}{P} = \dfrac{\pi}{12}$. Le cosinus vaut $1$ quand $t - 16 = 0$ : le maximum est atteint à $16$ h.
- ( ) $T(t) = 37 + 0{,}5\cos\big(24(t - 16)\big)$
  - On a mis la période à la place de $\dfrac{2\pi}{P}$.
- ( ) $T(t) = 37 + 0{,}5\cos\left(\dfrac{\pi}{12}(t - 4)\right)$
  - Avec ce décalage, le maximum serait atteint à $4$ h. Or, à $4$ h, la température est minimale.
- ( ) $T(t) = 37 + 0{,}5\cos\left(\dfrac{\pi}{12}(t + 16)\right)$
  - Erreur de signe sur le décalage : le maximum doit être atteint en $t = 16$.

### (c) — Valeur du modèle (S6 · O7) [site]

> Que prévoit ce modèle à $10$ h ?

- (X) $37$ °C
  - $T(10) = 37 + 0{,}5\cos\left(\dfrac{\pi}{12} \cdot (-6)\right) = 37 + 0{,}5\cos\left(-\dfrac{\pi}{2}\right) = 37$.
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

## EB.1 — Langage et raisonnement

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

### (c) — Exemple ou preuve (S1 · O3)

> Pour l'affirmation « pour tout naturel $n$, $n^{2} + n$ est pair », on vérifie qu'elle est vraie pour $n = 1$, $n = 2$ et $n = 3$. Qu'a-t-on fait ?

- (X) On a donné des exemples, pas une preuve.
  - Trois cas vérifiés ne disent rien des autres naturels. Une preuve traite un $n$ quelconque, par exemple en écrivant $n^{2} + n = n(n + 1)$, produit de deux naturels consécutifs.
- ( ) On a démontré l'affirmation.
  - Une affirmation « pour tout » ne se démontre pas par des exemples, aussi nombreux soient-ils.
- ( ) On a réfuté l'affirmation.
  - Réfuter demande un contre-exemple : une valeur de $n$ pour laquelle $n^{2} + n$ est impair. On n'en a trouvé aucune.
- ( ) On n'a rien appris sur l'affirmation.
  - Les exemples ne prouvent rien, mais ils rendent l'affirmation plausible et peuvent suggérer une preuve.

### (d) — Trouver un contre-exemple (S1 · O2)

> L'affirmation $\forall\, x \in \mathbb{R},\ x^{2} > x$ est fausse. Quelle valeur de $x$ est un contre-exemple ?

- (X) $x = \dfrac{1}{2}$
  - $\left(\dfrac{1}{2}\right)^{2} = \dfrac{1}{4}$, qui n'est pas strictement supérieur à $\dfrac{1}{2}$.
- ( ) $x = -\dfrac{1}{2}$
  - $\left(-\dfrac{1}{2}\right)^{2} = \dfrac{1}{4} > -\dfrac{1}{2}$ : l'affirmation est vraie pour cette valeur.
- ( ) $x = 2$
  - $2^{2} = 4 > 2$ : l'affirmation est vraie pour cette valeur.
- ( ) $x = -1$
  - $(-1)^{2} = 1 > -1$ : l'affirmation est vraie pour cette valeur.

---

# Série B2 — Calcul fiable et trigonométrie (séance 2)

## EB.2 — Calcul fiable et trigonométrie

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

### (b) — Pourcentage (S2 · O2)

> Que vaut $0{,}4\,\%$ de $250$ ?

- (X) $1$
  - $0{,}4\,\% = \dfrac{0{,}4}{100} = 0{,}004$, et $0{,}004 \cdot 250 = 1$.
- ( ) $100$
  - On a calculé $0{,}4 \cdot 250$, c'est-à-dire $40\,\%$ de $250$.
- ( ) $10$
  - C'est $4\,\%$ de $250$ : un facteur $10$ de trop.
- ( ) $0{,}1$
  - C'est $0{,}04\,\%$ de $250$ : un facteur $10$ de moins.

### (c) — Ordre de grandeur (S2 · O3)

> Une cellule mesure environ $10$ µm de diamètre. Combien de cellules faut-il aligner pour couvrir $1$ cm ?

- (X) $1000$
  - $1$ cm $= 10$ mm $= 10^{4}$ µm, et $\dfrac{10^{4}}{10} = 10^{3}$.
- ( ) $100$
  - On a pris $1$ cm $= 10^{3}$ µm. Or $1$ mm $= 1000$ µm, et $1$ cm $= 10$ mm.
- ( ) $10\,000$
  - C'est le nombre de micromètres dans $1$ cm : il faut encore diviser par le diamètre d'une cellule.
- ( ) $100\,000$
  - On a converti $1$ m $= 10^{6}$ µm au lieu de $1$ cm.

### (d) — Cercle trigonométrique (S2 · O4)

> Que vaut $\cos\left(\dfrac{2\pi}{3}\right)$ ?

- (X) $-\dfrac{1}{2}$
  - $\dfrac{2\pi}{3}$ est dans le deuxième quadrant, où le cosinus est négatif. L'angle associé est $\dfrac{\pi}{3}$, de cosinus $\dfrac{1}{2}$.
- ( ) $\dfrac{1}{2}$
  - La valeur absolue est bonne, mais le cosinus est négatif dans le deuxième quadrant.
- ( ) $-\dfrac{\sqrt{3}}{2}$
  - C'est $\cos\left(\dfrac{5\pi}{6}\right)$ : on a confondu $\dfrac{\pi}{3}$ et $\dfrac{\pi}{6}$.
- ( ) $\dfrac{\sqrt{3}}{2}$
  - C'est $\sin\left(\dfrac{2\pi}{3}\right)$ : on a lu l'ordonnée au lieu de l'abscisse.

### (e) — Valeurs remarquables (S2 · O4)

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

## EB.3 — Équations, proportions et géométrie analytique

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

### (c) — Droite par deux points (S3 · O4)

> Quelle est l'équation de la droite passant par $(1, 2)$ et $(3, 8)$ ?

- (X) $y = 3x - 1$
  - La pente vaut $\dfrac{8 - 2}{3 - 1} = 3$. La droite passe par $(1, 2)$, donc l'ordonnée à l'origine vaut $2 - 3 \cdot 1 = -1$.
- ( ) $y = 3x + 2$
  - On a pris l'ordonnée du premier point comme ordonnée à l'origine. Or $(1, 2)$ n'est pas sur l'axe vertical.
- ( ) $y = \dfrac{1}{3}x + \dfrac{5}{3}$
  - Le quotient est inversé : la pente est la variation de $y$ divisée par la variation de $x$.
- ( ) $y = 6x - 4$
  - On a oublié de diviser par la variation de $x$, qui vaut $2$.

### (d) — Second degré (S3 · O5)

> Quelles sont les solutions de $2x^{2} - 3x + 1 = 0$ ?

- (X) $\dfrac{1}{2}$ et $1$
  - $\Delta = (-3)^{2} - 4 \cdot 2 \cdot 1 = 1$, donc $x = \dfrac{3 \pm 1}{4}$.
- ( ) $-\dfrac{1}{2}$ et $-1$
  - Erreur sur le signe de $b$ : $b = -3$, donc $-b = 3$.
- ( ) $1$ et $2$
  - On a divisé par $a$ au lieu de $2a$ : $\dfrac{3 \pm 1}{2}$.
- ( ) Aucune solution réelle
  - $\Delta = 1 > 0$. On a sans doute calculé $-3^{2} = -9$ au lieu de $(-3)^{2} = 9$.

### (e) — Système (S3 · O2)

> Quelle est la solution du système formé par $x + y = 7$ et $x - y = 1$ ?

- (X) $x = 4$ et $y = 3$
  - En additionnant les équations, $2x = 8$. Puis $y = 7 - 4$.
- ( ) $x = 3$ et $y = 4$
  - Les valeurs sont échangées : $3 - 4 = -1$, pas $1$.
- ( ) $x = 8$ et $y = -1$
  - On s'est arrêté à $2x = 8$ sans diviser par $2$.
- ( ) $x = 4$ et $y = -3$
  - Erreur de signe sur $y$ : $4 + (-3) = 1$, pas $7$.

---

# Série B4 — Vecteurs et systèmes de coordonnées (séance 4)

## EB.4 — Vecteurs et systèmes de coordonnées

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

### (d) — Produit vectoriel (S4 · O2)

> Que vaut $(1, 0, 0) \times (0, 1, 0)$ ?

- (X) $(0, 0, 1)$
  - Les composantes valent $0 \cdot 0 - 0 \cdot 1 = 0$, $0 \cdot 0 - 1 \cdot 0 = 0$ et $1 \cdot 1 - 0 \cdot 0 = 1$. Le résultat est orthogonal aux deux vecteurs.
- ( ) $0$
  - C'est le produit scalaire de ces deux vecteurs. Le produit vectoriel est un vecteur.
- ( ) $(0, 0, -1)$
  - C'est $(0, 1, 0) \times (1, 0, 0)$ : échanger les facteurs change le sens du résultat.
- ( ) $(1, 1, 0)$
  - On a additionné les deux vecteurs.

### (e) — Vecteurs orthogonaux (S4 · O2)

> Pour quelle valeur de $k$ les vecteurs $(2, k)$ et $(3, -6)$ sont-ils orthogonaux ?

- (X) $k = 1$
  - Le produit scalaire doit être nul : $2 \cdot 3 + k \cdot (-6) = 6 - 6k = 0$.
- ( ) $k = -4$
  - C'est la valeur pour laquelle les vecteurs sont colinéaires, pas orthogonaux.
- ( ) $k = -1$
  - Erreur de signe : $k \cdot (-6) = -6k$.
- ( ) $k = 0$
  - $(2, 0) \cdot (3, -6) = 6 \neq 0$.
