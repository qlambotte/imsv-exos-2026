# Wooclap — QCM de remédiation : intégrales (séance 10)

Deux QCM **à réponse unique**, un par cours théorique, à placer comme deux thèmes du même événement : « Intégrale : accumulation (IMSV-10) » (9 questions, objectifs O1 à O9, AAV d'IMSV-10) et « Intégrale : calcul et applications (IMSV-11) » (7 questions, objectifs O10 à O15, AAV d'IMSV-11). Questions nouvelles, rédigées pour cette remédiation : elles ne reprennent ni les exercices de la séance, ni les exemples des slides IMSV-10 et IMSV-11. Les distracteurs correspondent aux erreurs classiques ; tous les résultats ont été vérifiés par script. En fin de fichier : 3 questions de réserve, corrigées dans le deck « Annexe ».

Code Wooclap : **OBMKFUU** (version en autonomie : un seul événement pour tous les thèmes ; ajouter ces deux thèmes à l'événement). Imports : wooclap-integrales-A-import.xlsx et wooclap-integrales-B-import.xlsx.

Aucune question ne comporte de figure.

---

# QCM A — Intégrale : accumulation (IMSV-10)

## A1 — Une somme d'effets locaux (O1)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> On mesure toutes les $2$ minutes le débit $q(t)$ d'une source, en L/min. Que représente la somme $q(0) \cdot 2 + q(2) \cdot 2 + q(4) \cdot 2$ ?

**Choix :**
- (X) Une estimation du volume d'eau écoulé entre $0$ et $6$ minutes.
- ( ) Le débit moyen entre $0$ et $6$ minutes.
- ( ) Une estimation du volume écoulé entre $0$ et $4$ minutes.
- ( ) Le volume exact écoulé entre $0$ et $6$ minutes.

**Justification (à dire à voix haute après le vote) :** Chaque terme $q(t_i) \cdot 2$ estime le volume écoulé pendant $2$ minutes, à partir du début de l'intervalle : les trois termes couvrent $[0,\,6]$. Distracteurs — « Le débit moyen entre $0$ et $6$ minutes. » : La somme est en L/min $\cdot$ min, donc en litres : c'est un volume, pas un débit. « Une estimation du volume écoulé entre $0$ et $4$ minutes. » : Le dernier rectangle commence en $t = 4$ et couvre $[4,\,6]$ : l'estimation porte sur $[0,\,6]$. « Le volume exact écoulé entre $0$ et $6$ minutes. » : Le débit varie pendant chaque intervalle de $2$ minutes : la somme n'est qu'une estimation.

**Exercices associés :** S.5 (a), R.1.

---

## A2 — Sous-estimation ou surestimation (O2)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> La vitesse $v(t)$ d'un cycliste est croissante sur $[0,\,4]$. On estime la distance parcourue par des rectangles mesurés à gauche. Cette estimation est :

**Choix :**
- (X) une sous-estimation.
- ( ) une surestimation.
- ( ) exacte, car les rectangles recouvrent tout l'intervalle.
- ( ) impossible à situer sans l'expression de $v$.

**Justification (à dire à voix haute après le vote) :** $v$ étant croissante, la valeur au début de chaque intervalle est la plus petite de l'intervalle : chaque rectangle reste sous la courbe. Distracteurs — « une surestimation. » : C'est le cas d'une fonction décroissante : ici, $v$ croît, et les rectangles à gauche restent sous la courbe. « exacte, car les rectangles recouvrent tout l'intervalle. » : Recouvrir l'intervalle ne suffit pas : sur chaque rectangle, $v$ n'est pas constante. « impossible à situer sans l'expression de $v$. » : Le sens de variation de $v$ suffit pour situer l'estimation.

**Exercices associés :** S.5 (a), R.2.

---

## A3 — Aire signée (O3)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Que vaut $\displaystyle\int_0^3 (x - 2)\,dx$ ?

**Choix :**
- (X) $-\dfrac{3}{2}$
- ( ) $\dfrac{5}{2}$
- ( ) $\dfrac{3}{2}$
- ( ) $-2$

**Justification (à dire à voix haute après le vote) :** La droite délimite un triangle sous l'axe sur $[0,\,2]$, d'aire $2$, et un triangle au-dessus sur $[2,\,3]$, d'aire $\dfrac{1}{2}$ : $-2 + \dfrac{1}{2} = -\dfrac{3}{2}$. Distracteurs — « $\dfrac{5}{2}$ » : Les deux aires ont été additionnées sans signe : la partie sous l'axe compte négativement. « $\dfrac{3}{2}$ » : Le signe a été inversé : la plus grande des deux aires est sous l'axe. « $-2$ » : Seul le triangle sur $[0,\,2]$ a été compté.

**Exercices associés :** S.1 (b), R.3.

---

## A4 — Bilan signé et unités (O4)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Une population de bactéries varie à la vitesse $r(t)$, en bactéries par heure. On sait que $\displaystyle\int_0^5 r(t)\,dt = -200$. Que peut-on affirmer ?

**Choix :**
- (X) Entre $0$ et $5$ heures, la population a diminué de $200$ bactéries.
- ( ) Après $5$ heures, il reste $200$ bactéries.
- ( ) La population a diminué de $200$ bactéries par heure.
- ( ) Exactement $200$ bactéries sont mortes entre $0$ et $5$ heures.

**Justification (à dire à voix haute après le vote) :** L'intégrale d'une vitesse de variation donne la variation de la population : un bilan signé, en bactéries. Distracteurs — « Après $5$ heures, il reste $200$ bactéries. » : L'intégrale donne une variation, pas une valeur : on ne connaît pas l'effectif de départ. « La population a diminué de $200$ bactéries par heure. » : Des bactéries par heure multipliées par des heures donnent des bactéries : $-200$ n'est pas une vitesse. « Exactement $200$ bactéries sont mortes entre $0$ et $5$ heures. » : Le bilan est signé : des naissances et des morts peuvent se compenser. Il donne la variation nette, pas le nombre de morts.

**Exercices associés :** S.1 (c), R.3, T.2 (b).

---

## A5 — Orientation, additivité, linéarité (O5)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> On sait que $\displaystyle\int_1^4 f(x)\,dx = 6$ et $\displaystyle\int_1^2 f(x)\,dx = 2$. Que vaut $\displaystyle\int_4^2 3f(x)\,dx$ ?

**Choix :**
- (X) $-12$
- ( ) $12$
- ( ) $-4$
- ( ) $24$

**Justification (à dire à voix haute après le vote) :** Par additivité, $\displaystyle\int_2^4 f(x)\,dx = 6 - 2 = 4$. Inverser les bornes change le signe, et la linéarité sort le $3$ : $-3 \cdot 4 = -12$. Distracteurs — « $12$ » : Les bornes vont de $4$ à $2$ : l'inversion change le signe. « $-4$ » : Le facteur $3$ a été oublié. « $24$ » : On a additionné $6$ et $2$ au lieu de soustraire, et oublié l'inversion des bornes.

**Exercices associés :** S.8, R.4.

---

## A6 — Signe du taux et variations de l'accumulation (O6)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> La masse d'une culture varie à la vitesse $m'(t) = (t - 1)(t - 4)$, en g par jour, pour $t \in [0,\,5]$. Sur quel intervalle la masse diminue-t-elle ?

**Choix :**
- (X) Sur $[1,\,4]$.
- ( ) Sur $[0,\,1]$ et sur $[4,\,5]$.
- ( ) Sur $\left[0,\,\dfrac{5}{2}\right]$.
- ( ) Sur $[4,\,5]$.

**Justification (à dire à voix haute après le vote) :** $m'(t) < 0$ entre les racines $1$ et $4$ : la masse y diminue. Distracteurs — « Sur $[0,\,1]$ et sur $[4,\,5]$. » : C'est là que $m'(t) > 0$ : la masse y augmente. « Sur $\left[0,\,\dfrac{5}{2}\right]$. » : C'est là que $m'$ décroît. La masse diminue là où $m'$ est négative, pas là où $m'$ décroît. « Sur $[4,\,5]$. » : Après $4$, $m'(t) > 0$ : la masse y augmente.

**Exercices associés :** S.3 (a), R.5, T.1 (a).

---

## A7 — Dériver une accumulation (O7)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Soit $A(x) = \displaystyle\int_1^x (t^2 + 1)\,dt$. Que vaut $A'(2)$ ?

**Choix :**
- (X) $5$
- ( ) $\dfrac{10}{3}$
- ( ) $4$
- ( ) $0$

**Justification (à dire à voix haute après le vote) :** Par le théorème fondamental, $A'(x) = x^2 + 1$, donc $A'(2) = 5$. Distracteurs — « $\dfrac{10}{3}$ » : C'est la valeur $A(2)$, pas celle de $A'(2)$. « $4$ » : On a dérivé l'intégrande $t^2 + 1$ : $A'$ est l'intégrande lui-même, évalué en $x$. « $0$ » : $A$ n'est pas un nombre fixé : elle dépend de sa borne supérieure $x$.

**Exercices associés :** S.3 (a), S.9 (b), R.5.

---

## A8 — Condition initiale (O8)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Une fonction $F$ vérifie $F'(x) = 3x^2 - 2$ et $F(1) = 4$. Que vaut $F(x)$ ?

**Choix :**
- (X) $x^3 - 2x + 5$
- ( ) $x^3 - 2x + 4$
- ( ) $x^3 - 2x$
- ( ) $6x + 4$

**Justification (à dire à voix haute après le vote) :** Les primitives de $3x^2 - 2$ sont $x^3 - 2x + c$, et $F(1) = 1 - 2 + c = 4$ donne $c = 5$. Distracteurs — « $x^3 - 2x + 4$ » : On a pris $c = F(1)$ : il faut résoudre $F(1) = 4$. « $x^3 - 2x$ » : La constante a été oubliée : sans elle, $F(1) = -1$. « $6x + 4$ » : On a dérivé $F'$ au lieu de chercher une primitive.

**Exercices associés :** S.6 (a), S.9 (a), R.6.

---

## A9 — Associer une fonction à son intégrale (O9)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Une fonction $f$ est positive et décroissante sur $[0,\,4]$. Comment se comporte $A(x) = \displaystyle\int_0^x f(t)\,dt$ sur $[0,\,4]$ ?

**Choix :**
- (X) $A$ est croissante, de plus en plus lentement.
- ( ) $A$ est décroissante.
- ( ) $A$ est croissante, de plus en plus vite.
- ( ) $A$ est constante.

**Justification (à dire à voix haute après le vote) :** $A' = f > 0$ : $A$ croît. Comme $f$ décroît, la pente de $A$ diminue. Distracteurs — « $A$ est décroissante. » : On a lu le sens de variation de $f$ : $A$ croît tant que $f$ est positive. « $A$ est croissante, de plus en plus vite. » : La pente de $A$ est $f$, qui diminue : $A$ croît de moins en moins vite. « $A$ est constante. » : $A$ serait constante si $f$ était nulle.

**Exercices associés :** S.3 (b), R.5.

---

# QCM B — Intégrale : calcul et applications (IMSV-11)

## B1 — Vérifier une primitive (O10)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Laquelle de ces fonctions est une primitive de $f(x) = x^2\,e^{x^3}$ sur $\mathbb{R}$ ?

**Choix :**
- (X) $\dfrac{1}{3}e^{x^3}$
- ( ) $e^{x^3}$
- ( ) $\dfrac{x^3}{3}\,e^{x^3}$
- ( ) $\dfrac{x^3}{3}\,e^{\frac{x^4}{4}}$

**Justification (à dire à voix haute après le vote) :** Par la chain rule, $\left(\dfrac{1}{3}e^{x^3}\right)' = \dfrac{1}{3} \cdot 3x^2\,e^{x^3} = x^2\,e^{x^3}$. Distracteurs — « $e^{x^3}$ » : Sa dérivée vaut $3x^2\,e^{x^3}$ : il manque le facteur de compensation $\dfrac{1}{3}$. « $\dfrac{x^3}{3}\,e^{x^3}$ » : On a intégré le facteur $x^2$ et gardé $e^{x^3}$ tel quel ; en dérivant ce produit, on ne retrouve pas $f$. « $\dfrac{x^3}{3}\,e^{\frac{x^4}{4}}$ » : On a intégré chaque facteur et l'exposant : une primitive ne se calcule pas morceau par morceau.

**Exercices associés :** S.6 (c), R.7.

---

## B2 — Choisir une stratégie (O10)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Quelle stratégie convient pour calculer $\displaystyle\int \cos(x)\,e^{\sin(x)}\,dx$ ?

**Choix :**
- (X) Un changement de variable, avec $u = \sin(x)$.
- ( ) Une intégration par parties.
- ( ) La table et la linéarité, directement.
- ( ) Simplifier l'expression, puis la table.

**Justification (à dire à voix haute après le vote) :** La dérivée de l'expression intérieure $\sin(x)$ apparaît en facteur : $du = \cos(x)\,dx$ et l'intégrale devient $\displaystyle\int e^u\,du$. Distracteurs — « Une intégration par parties. » : Le produit contient la dérivée de l'expression intérieure : c'est le signe d'un changement de variable. « La table et la linéarité, directement. » : $\cos(x)\,e^{\sin(x)}$ n'est pas dans la table. « Simplifier l'expression, puis la table. » : Aucune simplification algébrique ne fait disparaître la composée.

**Exercices associés :** S.2, R.7.

---

## B3 — Changement de variable et bornes (O11)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Avec le changement de variable $u = x^4 + 1$, que devient $\displaystyle\int_0^1 4x^3\,(x^4 + 1)^2\,dx$ ?

**Choix :**
- (X) $\displaystyle\int_1^2 u^2\,du$
- ( ) $\displaystyle\int_0^1 u^2\,du$
- ( ) $\displaystyle\int_1^2 4x^3\,u^2\,du$
- ( ) $\displaystyle\int_0^2 u^2\,du$

**Justification (à dire à voix haute après le vote) :** $du = 4x^3\,dx$, et les bornes deviennent $u(0) = 1$ et $u(1) = 2$. Distracteurs — « $\displaystyle\int_0^1 u^2\,du$ » : Les bornes sont restées en $x$ : on ne mélange pas $u$ et $x$. « $\displaystyle\int_1^2 4x^3\,u^2\,du$ » : Le facteur $4x^3\,dx$ est déjà remplacé par $du$ : il ne reste pas de $x$. « $\displaystyle\int_0^2 u^2\,du$ » : Seule la borne supérieure a été transformée : $u(0) = 1$.

**Exercices associés :** S.7 (a), R.8, T.3 (a).

---

## B4 — Intégration par parties : le choix (O12)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Pour calculer $\displaystyle\int x\,e^{3x}\,dx$ par parties, quel choix rend l'intégrale plus simple ?

**Choix :**
- (X) $u(x) = x$ et $v'(x) = e^{3x}$.
- ( ) $u(x) = e^{3x}$ et $v'(x) = x$.
- ( ) $u(x) = x\,e^{3x}$ et $v'(x) = 1$.
- ( ) Aucun : le changement de variable $u = 3x$ suffit.

**Justification (à dire à voix haute après le vote) :** $u'(x) = 1$ et $v(x) = \dfrac{1}{3}e^{3x}$ : il reste $\displaystyle\int \dfrac{1}{3}e^{3x}\,dx$, qui est simple. Distracteurs — « $u(x) = e^{3x}$ et $v'(x) = x$. » : $v(x) = \dfrac{x^2}{2}$ : il reste $\displaystyle\int \dfrac{3x^2}{2}e^{3x}\,dx$, plus difficile que l'intégrale de départ. « $u(x) = x\,e^{3x}$ et $v'(x) = 1$. » : Il faudrait dériver tout le produit : l'intégrale restante n'est pas plus simple. « Aucun : le changement de variable $u = 3x$ suffit. » : Il reste un facteur $x$ qui ne s'écrit pas avec $du$ seul : il faut une intégration par parties.

**Exercices associés :** S.2 (d), S.7 (b), R.9.

---

## B5 — Valeur moyenne (O13)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Une perfusion délivre un médicament au débit $q(t) = 4t$, en mg/h, pendant $3$ heures. Quel est le débit moyen sur ces $3$ heures ?

**Choix :**
- (X) $6$ mg/h
- ( ) $18$ mg/h
- ( ) $6$ mg
- ( ) $12$ mg/h

**Justification (à dire à voix haute après le vote) :** $\displaystyle\int_0^3 4t\,dt = 18$ mg, et $\dfrac{18}{3 - 0} = 6$ mg/h. Distracteurs — « $18$ mg/h » : C'est l'intégrale : il faut encore diviser par la durée. « $6$ mg » : La valeur moyenne a l'unité de la fonction, le mg/h, pas celle de l'intégrale. « $12$ mg/h » : C'est le débit final $q(3)$.

**Exercices associés :** S.4 (a), R.10, T.3 (b).

---

## B6 — Aire entre deux courbes qui se croisent (O14)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Quelle est l'aire comprise entre les courbes de $f(x) = x$ et de $g(x) = 2 - x$ sur $[0,\,2]$ ?

**Choix :**
- (X) $2$
- ( ) $0$
- ( ) $1$
- ( ) $4$

**Justification (à dire à voix haute après le vote) :** Les courbes se croisent en $1$. Sur $[0,\,1]$, $g$ est au-dessus : $\displaystyle\int_0^1 (2 - 2x)\,dx = 1$. Sur $[1,\,2]$, $f$ est au-dessus : $\displaystyle\int_1^2 (2x - 2)\,dx = 1$. Distracteurs — « $0$ » : L'ordre n'a pas été changé au croisement : on obtient un bilan, pas une aire. « $1$ » : Un seul des deux morceaux a été compté. « $4$ » : On a additionné les aires sous chacune des courbes, au lieu d'intégrer « haut − bas ».

**Exercices associés :** S.4 (b), R.10, T.1 (d).

---

## B7 — Méthode des trapèzes (O15)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> On mesure une concentration $C$, en mg/L : $C(0) = 6$, $C(2) = 4$ et $C(4) = 1$, pour $t$ en heures. Quelle estimation de $\displaystyle\int_0^4 C(t)\,dt$ donne la méthode des trapèzes ?

**Choix :**
- (X) $15$ mg·h/L
- ( ) $7{,}5$ mg·h/L
- ( ) $20$ mg·h/L
- ( ) $10$ mg·h/L

**Justification (à dire à voix haute après le vote) :** $2 \cdot \dfrac{6 + 4}{2} + 2 \cdot \dfrac{4 + 1}{2} = 10 + 5 = 15$ mg·h/L. Distracteurs — « $7{,}5$ mg·h/L » : La largeur $2$ des trapèzes a été oubliée. « $20$ mg·h/L » : C'est l'estimation par des rectangles mesurés à gauche. « $10$ mg·h/L » : C'est l'estimation par des rectangles mesurés à droite.

**Exercices associés :** S.5 (b), R.2.

---

# Questions de réserve

## Réserve A1 — Distance ou déplacement (O4)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Un mobile a pour vitesse $v(t) = 2t - 4$, en m/s, pour $t \in [0,\,4]$ en secondes. Quelle distance parcourt-il entre $0$ et $4$ secondes ?

**Choix :**
- (X) $8$ m
- ( ) $0$ m
- ( ) $4$ m
- ( ) $16$ m

**Justification (à dire à voix haute après le vote) :** $v$ change de signe en $2$ : $\displaystyle\int_0^4 |v(t)|\,dt = 4 + 4 = 8$ m. Distracteurs — « $0$ m » : C'est le déplacement net, $\displaystyle\int_0^4 v(t)\,dt$ : les deux phases se compensent. « $4$ m » : Une seule des deux phases a été comptée. « $16$ m » : On a multiplié la vitesse finale $v(4) = 4$ m/s par la durée.

**Exercices associés :** S.1 (d), R.3.

---

## Réserve B1 — Un logarithme par changement de variable (O11)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Que vaut $\displaystyle\int_0^1 \dfrac{2x}{x^2 + 1}\,dx$ ?

**Choix :**
- (X) $\ln(2)$
- ( ) $\dfrac{1}{2}\ln(2)$
- ( ) $2\ln(2)$
- ( ) $\dfrac{1}{2}$

**Justification (à dire à voix haute après le vote) :** Avec $u = x^2 + 1$, $du = 2x\,dx$ et les bornes deviennent $1$ et $2$ : $\left[\ln(u)\right]_1^2 = \ln(2)$. Distracteurs — « $\dfrac{1}{2}\ln(2)$ » : Un facteur de compensation a été ajouté à tort : $2x\,dx$ vaut exactement $du$. « $2\ln(2)$ » : Le facteur $2$ a été compté deux fois. « $\dfrac{1}{2}$ » : On a pris $-\dfrac{1}{u}$ comme primitive de $\dfrac{1}{u}$ : c'est une primitive de $\dfrac{1}{u^2}$. La table donne $\ln(|u|)$.

**Exercices associés :** S.7 (a), R.8.

---

## Réserve B2 — Intégration par parties : le calcul (O12)

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Que vaut $\displaystyle\int_0^1 (2x + 1)\,e^{x}\,dx$ ?

**Choix :**
- (X) $e + 1$
- ( ) $5e - 3$
- ( ) $3e - 1$
- ( ) $2e$

**Justification (à dire à voix haute après le vote) :** Avec $u(x) = 2x + 1$ et $v'(x) = e^{x}$ : $\left[(2x + 1)\,e^{x}\right]_0^1 - \displaystyle\int_0^1 2e^{x}\,dx = (3e - 1) - 2(e - 1) = e + 1$. Distracteurs — « $5e - 3$ » : Le signe moins de l'intégration par parties a été oublié. « $3e - 1$ » : Seul le terme $\left[(2x + 1)\,e^{x}\right]_0^1$ a été calculé, sans l'intégrale restante. « $2e$ » : On a pris $u'(x) = 1$ au lieu de $2$.

**Exercices associés :** S.7 (b), R.9.

---

## Réglages Wooclap suggérés

- Version en autonomie : afficher la bonne réponse et la justification après chaque question.
- Pas de chronomètre : les étudiants avancent à leur rythme.
