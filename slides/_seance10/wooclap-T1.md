# Wooclap — Correction de T.3 (QCM)

Un événement Wooclap, trois questions **QCM à réponse unique**, posées juste après le temps consacré
au transfert. L'énoncé de T.3 est projeté pendant le vote (slide « Quelles réponses as-tu trouvées ? »).
Les résultats disent par où commencer la correction.

---

## Q1 — L'exposition cumulée

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Avec $C(t) = \dfrac{4t}{(t^{2} + 1)^{2}}$, que vaut $\displaystyle\int_0^3 C(t)\,dt$ ?

**Choix :**
- (X) $\dfrac{9}{5}$ mg·h/L
- ( ) $\dfrac{9}{10}$ mg·h/L
- ( ) $-\dfrac{9}{5}$ mg·h/L
- ( ) $\dfrac{18}{5}$ mg·h/L

**Justification :** avec $u = t^{2} + 1$, on a $4t\,dt = 2\,du$ et les bornes deviennent $1$ et $10$ : $\displaystyle\int_1^{10} \dfrac{2}{u^{2}}\,du = \left[-\dfrac{2}{u}\right]_1^{10} = -\dfrac{1}{5} + 2 = \dfrac{9}{5}$. Le deuxième choix oublie le facteur $2$ ; le troisième évalue la primitive à l'envers, borne inférieure moins borne supérieure ; le dernier compte $4$ au lieu de $2$ comme facteur.

---

## Q2 — La concentration moyenne

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> Que vaut la concentration moyenne $C_{\mathrm{m}}$ sur $[0,\,3]$, sachant que $\displaystyle\int_0^3 C(t)\,dt = \dfrac{9}{5}$ mg·h/L ?

**Choix :**
- (X) $\dfrac{3}{5}$ mg/L
- ( ) $\dfrac{9}{5}$ mg/L
- ( ) $\dfrac{3}{5}$ mg·h/L
- ( ) $\dfrac{9}{20}$ mg/L

**Justification :** $C_{\mathrm{m}} = \dfrac{1}{3 - 0}\cdot\dfrac{9}{5} = \dfrac{3}{5}$ mg/L, qui a l'unité de $C$. Le deuxième choix oublie de diviser par $3 - 0$ ; le troisième garde l'unité de l'intégrale ; le dernier divise par $4$.

---

## Q3 — Comparer $C_{\mathrm{m}}$ et $C(1)$

**Type Wooclap :** QCM · réponse unique

**Énoncé à coller :**
> On a $C(1) = 1$ mg/L et $C_{\mathrm{m}} = \dfrac{3}{5}$ mg/L. Comment expliquer l'écart ?

**Choix :**
- (X) La concentration monte puis redescend : ses valeurs faibles au début et à la fin tirent la moyenne vers le bas.
- ( ) La concentration est décroissante sur $[0,\,3]$, donc la moyenne est plus petite que la valeur en $1$.
- ( ) La concentration est croissante sur $[0,\,3]$, donc la moyenne est plus petite que la valeur en $1$.
- ( ) Une valeur moyenne est toujours égale à la valeur de la fonction au milieu de l'intervalle.

**Justification :** $C(0) = 0$, $C(1) = 1$ et $C(3) = \dfrac{3}{25}$ : la concentration monte puis redescend. Les deuxième et troisième choix décrivent un sens de variation faux ; le dernier est faux en général, et le milieu de $[0,\,3]$ est d'ailleurs $\dfrac{3}{2}$, pas $1$.

---

## Réglages Wooclap suggérés

- Affichage des résultats : après clôture du vote, pas en direct.
- Chronomètre : 45 secondes par question.
