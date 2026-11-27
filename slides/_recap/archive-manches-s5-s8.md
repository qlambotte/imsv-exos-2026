# Archive — version en huit manches sur les séances 5 à 8 (remplacée)

Première version de la séance récapitulative sur l'analyse : huit manches de quatre questions isolées et une manche finale mélangée. Remplacée par la version en séries (exercices en contexte). Réponses vérifiées par script. Ce fichier n'est pas lu par `make-wooclap.py` ; son format (questions isolées `## Mk.n`) est l'ancien.

---

# Archive · Manche 1 — Fonctions et représentations (séance 5)

## M1.1 — Domaine (S5 · O1)

> Quel est le domaine de $f(x) = \dfrac{\sqrt{x - 2}}{x - 5}$ ?

- (X) $[2,\,+\infty[ \setminus \{5\}$
  - La racine impose $x - 2 \geq 0$, et le dénominateur impose $x \neq 5$.
- ( ) $]2,\,+\infty[ \setminus \{5\}$
  - La racine de $0$ existe : $2$ appartient au domaine.
- ( ) $[2,\,+\infty[$
  - On a oublié que le dénominateur s'annule en $5$.
- ( ) $\mathbb{R} \setminus \{5\}$
  - On a oublié la condition imposée par la racine.

## M1.2 — Composée (S5 · O5)

> Soit $f(x) = x^{2}$ et $g(x) = x + 3$. Que vaut $(g \circ f)(x)$ ?

- (X) $x^{2} + 3$
  - $(g \circ f)(x) = g\big(f(x)\big) = g(x^{2})$ : on applique d'abord $f$.
- ( ) $(x + 3)^{2}$
  - C'est $(f \circ g)(x)$ : l'ordre est inversé.
- ( ) $x^{2}(x + 3)$
  - La composée n'est pas le produit $f(x) \cdot g(x)$.
- ( ) $x^{2} + x + 3$
  - La composée n'est pas la somme $f(x) + g(x)$.

## M1.3 — Réciproque (S5 · O6)

> Quelle est la réciproque de $f(x) = 2x - 6$ ?

- (X) $f^{-1}(x) = \dfrac{x + 6}{2}$
  - De $y = 2x - 6$, on tire $x = \dfrac{y + 6}{2}$, puis on renomme la variable.
- ( ) $f^{-1}(x) = \dfrac{1}{2x - 6}$
  - C'est l'inverse $\dfrac{1}{f(x)}$, pas la réciproque.
- ( ) $f^{-1}(x) = \dfrac{x - 6}{2}$
  - Erreur de signe en isolant $x$ : il faut ajouter $6$.
- ( ) $f^{-1}(x) = 2x + 6$
  - On a changé les signes au lieu d'isoler $x$. Contrôle : $f(1) = -4$, mais $2 \cdot (-4) + 6 = -2 \neq 1$.

## M1.4 — Étude de signe (S5 · O2)

> Sur quel ensemble $f(x) = (x - 1)(3 - x)$ est-elle strictement positive ?

- (X) $]1,\,3[$
  - Les racines sont $1$ et $3$. Le coefficient de $x^{2}$ vaut $-1$, donc $f$ est positive entre les racines.
- ( ) $]-\infty,\,1[ \cup ]3,\,+\infty[$
  - C'est le signe de $(x - 1)(x - 3)$ : le facteur $3 - x$ inverse le signe.
- ( ) $[1,\,3]$
  - En $1$ et en $3$, $f$ s'annule : elle n'y est pas strictement positive.
- ( ) $]-3,\,1[$
  - Le facteur $3 - x$ s'annule en $3$, pas en $-3$.

---

# Archive · Manche 2 — Fonctions et représentations (séance 5)

## M2.1 — Préimages (S5 · O1)

> Soit $f(x) = x^{2} - 4$. Quelles sont les préimages de $5$ par $f$ ?

- (X) $-3$ et $3$
  - On résout $x^{2} - 4 = 5$, c'est-à-dire $x^{2} = 9$.
- ( ) $21$
  - C'est l'image de $5$, pas ses préimages.
- ( ) $3$ seulement
  - L'équation $x^{2} = 9$ a deux solutions.
- ( ) $-\sqrt{5}$ et $\sqrt{5}$
  - On a résolu $x^{2} = 5$ en oubliant le $-4$.

## M2.2 — Injectivité (S5 · O3)

> Laquelle de ces fonctions, définies sur $\mathbb{R}$, est injective ?

- (X) $f(x) = 2x + 1$
  - Deux réels différents ont des images différentes : $2a + 1 = 2b + 1$ entraîne $a = b$.
- ( ) $f(x) = x^{2}$
  - $f(-1) = f(1) = 1$ : deux réels différents ont la même image.
- ( ) $f(x) = \cos(x)$
  - La fonction est périodique : $f(0) = f(2\pi) = 1$.
- ( ) $f(x) = x^{2} - 4x$
  - $f(0) = f(4) = 0$ : deux réels différents ont la même image.

## M2.3 — Réciproque en un point (S5 · O6)

> Soit $f(x) = x^{3} + 1$. Que vaut $f^{-1}(9)$ ?

- (X) $2$
  - $f^{-1}(9)$ est le réel $x$ tel que $x^{3} + 1 = 9$, c'est-à-dire $x^{3} = 8$.
- ( ) $730$
  - C'est $f(9)$ : on a calculé l'image au lieu de la préimage.
- ( ) $\dfrac{1}{730}$
  - C'est $\dfrac{1}{f(9)}$ : la réciproque n'est pas l'inverse.
- ( ) $3$
  - On a pris la racine carrée de $9$ sans tenir compte de $f$.

## M2.4 — Modèle affine (S5 · O1)

> Une grandeur varie de façon affine avec le temps $t$. Elle vaut $20$ en $t = 0$ et $35$ en $t = 3$. Quelle est son expression ?

- (X) $f(t) = 20 + 5t$
  - La pente vaut $\dfrac{35 - 20}{3 - 0} = 5$, et la valeur en $0$ est $20$.
- ( ) $f(t) = 20 + 15t$
  - On a oublié de diviser la variation $15$ par la durée $3$.
- ( ) $f(t) = 20t + 5$
  - La pente et la valeur initiale sont échangées : $f(0)$ vaudrait $5$.
- ( ) $f(t) = 35 - 5t$
  - Cette fonction décroît : elle vaut $35$ en $0$ et $20$ en $3$.

---

# Archive · Manche 3 — Modèles polynomiaux, exponentiels, logarithmiques et périodiques (séance 6)

## M3.1 — Équation exponentielle (S6 · O4)

> Quelle est la solution de $e^{2x} = 5$ ?

- (X) $x = \dfrac{\ln(5)}{2}$
  - On applique $\ln$ aux deux membres : $2x = \ln(5)$.
- ( ) $x = \ln\left(\dfrac{5}{2}\right)$
  - On a divisé $5$ par $2$ avant d'appliquer $\ln$. Le $2$ est dans l'exposant, pas en facteur de l'exponentielle.
- ( ) $x = \ln(5) - 2$
  - On a soustrait $2$ au lieu de diviser par $2$.
- ( ) $x = 2\ln(5)$
  - On a multiplié par $2$ au lieu de diviser.

## M3.2 — Exponentielle et logarithme (S6 · O3)

> Que vaut $e^{2\ln(3)}$ ?

- (X) $9$
  - $2\ln(3) = \ln(3^{2}) = \ln(9)$, et $e^{\ln(9)} = 9$.
- ( ) $6$
  - On a calculé $2 \cdot 3$ : le $2$ devient un exposant, pas un facteur.
- ( ) $3$
  - On a oublié le facteur $2$.
- ( ) $e^{6}$
  - On a remplacé $\ln(3)$ par $3$.

## M3.3 — Temps de doublement (S6 · O5)

> Une population de $500$ bactéries double toutes les $3$ heures. Combien en compte-t-on après $12$ heures ?

- (X) $8000$
  - $12$ heures font $4$ doublements : $500 \cdot 2^{4} = 8000$.
- ( ) $2000$
  - On a multiplié par le nombre de doublements, $4$, au lieu de $2^{4}$.
- ( ) $4000$
  - On a compté $3$ doublements au lieu de $4$.
- ( ) $6000$
  - On a multiplié par $12$ : la croissance n'est pas proportionnelle au temps.

## M3.4 — Période (S6 · O7)

> Quelle est la période de $t \mapsto 5 + 2\cos\left(\dfrac{\pi}{6}\,t\right)$ ?

- (X) $12$
  - $\dfrac{2\pi}{T} = \dfrac{\pi}{6}$ donne $T = 12$.
- ( ) $6$
  - On a lu le dénominateur de $\dfrac{\pi}{6}$. Il faut l'identifier à $\dfrac{2\pi}{T}$.
- ( ) $\dfrac{\pi}{6}$
  - C'est le coefficient de $t$, pas la période.
- ( ) $2$
  - C'est l'amplitude.

---

# Archive · Manche 4 — Modèles polynomiaux, exponentiels, logarithmiques et périodiques (séance 6)

## M4.1 — Sens d'un paramètre (S6 · O2)

> Dans le modèle $N(t) = 300\,e^{0{,}2t}$, que représente $300$ ?

- (X) L'effectif en $t = 0$
  - $N(0) = 300\,e^{0} = 300$.
- ( ) L'effectif maximal
  - Le modèle est croissant et non borné : il n'a pas de maximum.
- ( ) Le taux de croissance
  - C'est le coefficient $0{,}2$ dans l'exposant qui règle la vitesse de croissance.
- ( ) L'effectif après une unité de temps
  - $N(1) = 300\,e^{0{,}2}$, qui est différent de $300$.

## M4.2 — Demi-vie (S6 · O5)

> Une substance a une demi-vie de $5$ heures. Quelle fraction de la quantité initiale reste-t-il après $20$ heures ?

- (X) $\dfrac{1}{16}$
  - $20$ heures font $4$ demi-vies : il reste $\left(\dfrac{1}{2}\right)^{4}$.
- ( ) $\dfrac{1}{4}$
  - On a divisé par le nombre de demi-vies au lieu de diviser $4$ fois par $2$.
- ( ) $\dfrac{1}{8}$
  - On a compté $3$ demi-vies au lieu de $4$.
- ( ) $\dfrac{1}{2}$
  - C'est la fraction restante après une seule demi-vie.

## M4.3 — Logarithmes (S6 · O3)

> Que vaut $\log_{2}(32) - \log_{10}(0{,}01)$ ?

- (X) $7$
  - $\log_{2}(32) = 5$ car $2^{5} = 32$, et $\log_{10}(0{,}01) = -2$ car $10^{-2} = 0{,}01$.
- ( ) $3$
  - Erreur de signe : $\log_{10}(0{,}01) = -2$, pas $2$.
- ( ) $16$
  - On a divisé $32$ par $2$ : $\log_{2}(32)$ est l'exposant $x$ tel que $2^{x} = 32$.
- ( ) $5$
  - On a oublié le second terme.

## M4.4 — Croissances comparées (S6 · O6)

> Pour $x$ très grand, laquelle de ces fonctions prend les plus grandes valeurs ?

- (X) $2^{x}$
  - Une exponentielle de base supérieure à $1$ finit par dépasser toute puissance de $x$.
- ( ) $x^{10}$
  - Elle est plus grande pour des $x$ modérés, mais $2^{x}$ finit par la dépasser.
- ( ) $1000\,x$
  - Une fonction affine croît moins vite qu'une puissance ou une exponentielle.
- ( ) $1000\ln(x)$
  - Le logarithme croît moins vite que toutes les autres.

---

# Archive · Manche 5 — Variations, limites et dérivées (séance 7)

## M5.1 — Taux de variation moyen (S7 · O1)

> Soit $f(t) = t^{2} + 1$. Que vaut $T_{[1,3]}(f)$ ?

- (X) $4$
  - $T_{[1,3]}(f) = \dfrac{f(3) - f(1)}{3 - 1} = \dfrac{10 - 2}{2} = 4$.
- ( ) $8$
  - C'est la variation absolue $\Delta_{[1,3]}(f)$ : il faut encore diviser par la longueur de l'intervalle.
- ( ) $6$
  - C'est $f'(3)$, le taux instantané en $3$, pas le taux moyen sur $[1,3]$.
- ( ) $\dfrac{1}{4}$
  - Le quotient est inversé.

## M5.2 — Limite à l'infini (S7 · O4)

> Que vaut $\lim\limits_{x \to +\infty} \dfrac{3x^{2} + 1}{x^{2} - 5}$ ?

- (X) $3$
  - On met $x^{2}$ en évidence : $\dfrac{3 + \frac{1}{x^{2}}}{1 - \frac{5}{x^{2}}}$ tend vers $\dfrac{3}{1}$.
- ( ) $+\infty$
  - Le numérateur et le dénominateur tendent tous deux vers $+\infty$ : c'est une indétermination, qu'il faut lever.
- ( ) $1$
  - Une indétermination « $\dfrac{\infty}{\infty}$ » ne vaut pas $1$ : il faut comparer les termes dominants.
- ( ) $-\dfrac{1}{5}$
  - C'est la valeur en $x = 0$, pas la limite en $+\infty$.

## M5.3 — Asymptote verticale (S7 · O5)

> Le graphe de $f(x) = \dfrac{x + 1}{x - 2}$ admet une asymptote verticale. Laquelle ?

- (X) $x = 2$
  - Le dénominateur s'annule en $2$ alors que le numérateur vaut $3$ : $f(x)$ tend vers $+\infty$ ou $-\infty$.
- ( ) $x = -1$
  - En $-1$, c'est le numérateur qui s'annule : $f(-1) = 0$.
- ( ) $y = 1$
  - C'est l'asymptote horizontale.
- ( ) $y = 2$
  - Une asymptote verticale a une équation de la forme $x = \ldots$

## M5.4 — Tangente (S7 · O7)

> Soit $f(x) = x^{2}$, avec $f'(3) = 6$. Quelle est l'équation de la tangente au graphe de $f$ au point d'abscisse $3$ ?

- (X) $y = 6x - 9$
  - La tangente passe par $(3, 9)$ avec la pente $6$ : $y = 9 + 6(x - 3)$.
- ( ) $y = 6x$
  - La pente est bonne, mais cette droite ne passe pas par $(3, 9)$.
- ( ) $y = 6x + 9$
  - Erreur de signe en développant $6(x - 3)$.
- ( ) $y = 9x - 18$
  - On a pris $f(3) = 9$ comme pente : la pente est $f'(3)$.

---

# Archive · Manche 6 — Variations, limites et dérivées (séance 7)

## M6.1 — Variation relative (S7 · O1)

> Une population passe de $200$ à $250$ individus. Que vaut sa variation relative ?

- (X) $+25\,\%$
  - $\dfrac{250 - 200}{200} = 0{,}25$.
- ( ) $+50$
  - C'est la variation absolue, en individus.
- ( ) $+20\,\%$
  - On a divisé par la valeur finale au lieu de la valeur initiale.
- ( ) $1{,}25$
  - C'est le facteur multiplicatif $\dfrac{250}{200}$, pas la variation relative.

## M6.2 — Limite en un point exclu (S7 · O4)

> Soit $f(x) = \dfrac{x^{2} - 1}{x - 1}$, pour $x \neq 1$. Que vaut $\lim\limits_{x \to 1} f(x)$ ?

- (X) $2$
  - Pour $x \neq 1$, $f(x) = \dfrac{(x - 1)(x + 1)}{x - 1} = x + 1$, qui tend vers $2$.
- ( ) $0$
  - Le numérateur tend vers $0$, mais le dénominateur aussi : c'est une indétermination.
- ( ) $+\infty$
  - Le dénominateur tend vers $0$, mais le numérateur aussi : il faut simplifier.
- ( ) La limite n'existe pas
  - $f$ n'est pas définie en $1$, mais sa limite en $1$ existe.

## M6.3 — Dérivée par le quotient différentiel (S7 · O7)

> Soit $f(x) = x^{2} - 3x$. Que vaut $f'(2)$ ?

- (X) $1$
  - $\dfrac{f(2 + h) - f(2)}{h} = \dfrac{h^{2} + h}{h} = h + 1$, qui tend vers $1$.
- ( ) $-2$
  - C'est $f(2)$, pas $f'(2)$.
- ( ) $4$
  - On n'a tenu compte que du terme $x^{2}$.
- ( ) $-1$
  - Erreur de signe dans le développement de $f(2 + h)$.

## M6.4 — Dérivée seconde (S7 · O9)

> La position d'un objet est $s(t) = 3t^{2} + 2t$, en mètres, où $t$ est en secondes. Que vaut son accélération $s''(t)$ ?

- (X) $6$ m/s²
  - $s'(t) = 6t + 2$ est la vitesse, et $s''(t) = 6$.
- ( ) $6t + 2$ m/s
  - C'est la vitesse $s'(t)$ : il faut dériver une seconde fois.
- ( ) $3$ m/s²
  - On a oublié de multiplier par l'exposant $2$.
- ( ) $0$ m/s²
  - On a dérivé trois fois.

---

# Archive · Manche 7 — Calcul différentiel (séance 8)

## M7.1 — Dérivée d'un polynôme (S8 · O1)

> Que vaut la dérivée de $f(x) = 5x^{4} - 3x + 2$ ?

- (X) $20x^{3} - 3$
  - $(5x^{4})' = 20x^{3}$, $(-3x)' = -3$ et la dérivée d'une constante vaut $0$.
- ( ) $20x^{3} - 1$
  - On a dérivé la constante $2$ en $2$ : sa dérivée vaut $0$.
- ( ) $4x^{3} - 3$
  - On a oublié le coefficient $5$.
- ( ) $20x^{5} - 3$
  - L'exposant a augmenté au lieu de diminuer de $1$.

## M7.2 — Chain rule et exponentielle (S8 · O3)

> Que vaut la dérivée de $f(x) = e^{-2x}$ ?

- (X) $-2e^{-2x}$
  - La fonction intérieure $-2x$ a pour dérivée $-2$, qui multiplie $e^{-2x}$.
- ( ) $e^{-2x}$
  - Il manque la dérivée de la fonction intérieure.
- ( ) $-2x\,e^{-2x - 1}$
  - On a appliqué la règle des puissances, alors que la variable est dans l'exposant.
- ( ) $2e^{-2x}$
  - Erreur de signe : la dérivée de $-2x$ vaut $-2$.

## M7.3 — Chain rule et racine (S8 · O3)

> Soit $f(x) = \sqrt{x^{2} + 9}$. Que vaut $f'(4)$ ?

- (X) $\dfrac{4}{5}$
  - $f'(x) = \dfrac{2x}{2\sqrt{x^{2} + 9}} = \dfrac{x}{\sqrt{x^{2} + 9}}$, et $\sqrt{16 + 9} = 5$.
- ( ) $\dfrac{1}{10}$
  - Il manque la dérivée de la fonction intérieure : on a calculé $\dfrac{1}{2\sqrt{25}}$.
- ( ) $\dfrac{8}{5}$
  - On a oublié le facteur $\dfrac{1}{2}$ de la dérivée de la racine.
- ( ) $5$
  - C'est $f(4)$, pas $f'(4)$.

## M7.4 — Règle de Leibniz (S8 · O2)

> Soit $f(x) = x^{2}\,e^{x - 1}$. Que vaut $f'(1)$ ?

- (X) $3$
  - $f'(x) = 2x\,e^{x - 1} + x^{2}\,e^{x - 1}$, et $e^{1 - 1} = 1$ : $f'(1) = 2 + 1$.
- ( ) $2$
  - On n'a dérivé que le facteur $x^{2}$.
- ( ) $1$
  - On n'a dérivé que le facteur $e^{x - 1}$.
- ( ) $3e$
  - On a remplacé $e^{x - 1}$ par $e^{x}$. En $1$, $e^{1 - 1} = e^{0} = 1$.

---

# Archive · Manche 8 — Calcul différentiel (séance 8)

## M8.1 — Règle du quotient (S8 · O2)

> Que vaut la dérivée de $f(x) = \dfrac{x}{x^{2} + 1}$ ?

- (X) $\dfrac{1 - x^{2}}{(x^{2} + 1)^{2}}$
  - $\dfrac{1 \cdot (x^{2} + 1) - x \cdot 2x}{(x^{2} + 1)^{2}}$.
- ( ) $\dfrac{1}{2x}$
  - On a dérivé le numérateur et le dénominateur séparément.
- ( ) $\dfrac{3x^{2} + 1}{(x^{2} + 1)^{2}}$
  - Erreur de signe au numérateur : on soustrait $x \cdot 2x$.
- ( ) $\dfrac{1 - x^{2}}{x^{2} + 1}$
  - Le dénominateur doit être élevé au carré.

## M8.2 — Chain rule et logarithme (S8 · O3)

> Que vaut la dérivée de $f(x) = \ln(3x^{2})$, pour $x \neq 0$ ?

- (X) $\dfrac{2}{x}$
  - $\dfrac{6x}{3x^{2}} = \dfrac{2}{x}$ : la dérivée de la fonction intérieure divisée par la fonction intérieure.
- ( ) $\dfrac{1}{3x^{2}}$
  - Il manque la dérivée de la fonction intérieure, $6x$.
- ( ) $6x$
  - On n'a gardé que la dérivée de la fonction intérieure.
- ( ) $\dfrac{1}{6x}$
  - C'est l'inverse de $6x$ : il faut diviser $6x$ par $3x^{2}$.

## M8.3 — Taux composé (S8 · O6)

> Le rayon $r$ d'une cellule sphérique augmente de $0{,}1$ µm par minute. À quelle vitesse augmente son volume $V = \dfrac{4}{3}\pi r^{3}$ quand $r = 5$ µm ?

- (X) $10\pi$ µm³/min
  - $V' = 4\pi r^{2} \cdot r' = 4\pi \cdot 25 \cdot 0{,}1$.
- ( ) $100\pi$ µm³/min
  - On a oublié de multiplier par la vitesse $r' = 0{,}1$ µm/min.
- ( ) $10\pi$ µm/min
  - La valeur est bonne, mais l'unité est fausse : un volume par minute s'exprime en µm³/min.
- ( ) $\dfrac{50}{3}\pi$ µm³/min
  - On a multiplié $V$ par $0{,}1$ sans dériver.

## M8.4 — Domaine d'une dérivée (S8 · O1)

> Quel est le domaine de la dérivée de $f(x) = \sqrt{x}$ ?

- (X) $\mathbb{R}^{+}_0$
  - $f'(x) = \dfrac{1}{2\sqrt{x}}$ n'est pas définie en $0$.
- ( ) $\mathbb{R}^{+}$
  - C'est le domaine de $f$. En $0$, on diviserait par $0$.
- ( ) $\mathbb{R}$
  - La racine n'est pas définie pour $x < 0$.
- ( ) $\mathbb{R}_0$
  - Les réels négatifs restent exclus.

---

# Archive · Manche finale — Tout mélangé

## MF.1 — Équation logarithmique (S6 · O4)

> Quelle est la solution de $\ln(x) = 2$ ?

- (X) $x = e^{2}$
  - On applique l'exponentielle aux deux membres : $x = e^{\ln(x)} = e^{2}$.
- ( ) $x = \ln(2)$
  - On a appliqué $\ln$ au lieu de l'exponentielle.
- ( ) $x = 2e$
  - On a multiplié par $e$ au lieu d'élever $e$ à la puissance $2$.
- ( ) $x = 100$
  - C'est la solution de $\log_{10}(x) = 2$ : on a confondu les bases.

## MF.2 — Chain rule et cosinus (S8 · O3)

> Que vaut la dérivée de $f(x) = \cos(x^{2})$ ?

- (X) $-2x\sin(x^{2})$
  - La dérivée de $\cos$ est $-\sin$, multipliée par la dérivée de $x^{2}$.
- ( ) $-\sin(x^{2})$
  - Il manque la dérivée de la fonction intérieure.
- ( ) $-\sin(2x)$
  - On a dérivé la fonction intérieure à la place de la variable : le sinus reçoit $x^{2}$.
- ( ) $2x\sin(x^{2})$
  - Erreur de signe : la dérivée de $\cos$ est $-\sin$.

## MF.3 — Image d'une fonction du second degré (S5 · O1)

> Soit $f(x) = x^{2} - 2x + 3$, définie sur $\mathbb{R}$. Quelle est l'image de $f$ ?

- (X) $[2,\,+\infty[$
  - $f(x) = (x - 1)^{2} + 2$ : la plus petite valeur est $2$, atteinte en $1$.
- ( ) $\mathbb{R}$
  - $(x - 1)^{2} + 2 \geq 2$ : $f$ ne prend aucune valeur inférieure à $2$.
- ( ) $[3,\,+\infty[$
  - $3$ est $f(0)$, mais $f(1) = 2$ est plus petit.
- ( ) $]2,\,+\infty[$
  - La valeur $2$ est atteinte en $x = 1$.

## MF.4 — Tangente horizontale (S7 · O7)

> Soit $f(x) = x^{3} - 3x$. En quelles abscisses la tangente au graphe de $f$ est-elle horizontale ?

- (X) $-1$ et $1$
  - Une tangente horizontale a une pente nulle : $f'(x) = 3x^{2} - 3 = 0$ donne $x^{2} = 1$.
- ( ) $-\sqrt{3}$, $0$ et $\sqrt{3}$
  - Ce sont les racines de $f$, pas celles de $f'$.
- ( ) $1$ seulement
  - L'équation $x^{2} = 1$ a deux solutions.
- ( ) $0$
  - $f'(0) = -3$ : la tangente en $0$ n'est pas horizontale.

## MF.5 — Taux moyen d'un modèle exponentiel (S7 · O1)

> Soit $N(t) = 100 \cdot 2^{t}$. Que vaut $T_{[0,2]}(N)$ ?

- (X) $150$
  - $\dfrac{N(2) - N(0)}{2 - 0} = \dfrac{400 - 100}{2}$.
- ( ) $300$
  - C'est la variation absolue $\Delta_{[0,2]}(N)$ : il faut encore diviser par $2$.
- ( ) $250$
  - C'est la moyenne des valeurs $N(0)$ et $N(2)$, pas un taux.
- ( ) $3$
  - C'est la variation relative $\Delta^{rel}_{[0,2]}(N)$, soit $+300\,\%$.

## MF.6 — Composée en un point (S5 · O5)

> Soit $f(x) = 2x + 1$. Que vaut $(f \circ f)(1)$ ?

- (X) $7$
  - $f(1) = 3$, puis $f(3) = 7$.
- ( ) $9$
  - On a calculé $f(1)^{2}$ : la composée n'est pas un carré.
- ( ) $6$
  - On a calculé $2 \cdot f(1)$ en oubliant le $+1$.
- ( ) $5$
  - On a calculé $f(2)$ au lieu de $f\big(f(1)\big)$.
