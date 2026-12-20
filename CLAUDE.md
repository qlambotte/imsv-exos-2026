# Projet IMSV — instructions permanentes

CONTEXTE. Je maintiens un site Quarto (type « book ») + des PDF d'exercices pour le cours
« Introduction Mathématique aux Sciences de la Vie » (IMSV, UMONS), en français, pour des
étudiant·es de première année. Le dépôt est sur ma machine (accessible via le pont) :
/home/quentin/Documents/UMONS/2026-2027/Q1/imsv-exos-2026

ARCHITECTURE (pour ne pas la redécouvrir).
- Source unique : des fragments `seances/**/_*.qmd` inclus par les pages. Ne jamais dupliquer un
  contenu — éditer le fragment.
- Filtres Lua : `exercice.lua` (numérotation automatique des exercices par catégorie + boîtes
  d'aide en PDF) ; `methode.lua` (cartes de méthode, site + PDF).
- Les PDF sont produits par `incremental.py` (appelé par `post-render.py`, `build-all.sh` et
  `deploy.sh`), qui appelle les `build-*.sh` (typst, copie à plat). Tout est générique : ça boucle
  sur les séances, rien n'est codé en dur.
- Build incrémental : `incremental.py` range chaque produit (PDF d'une séance, feuille, méthodes,
  deck de slides, site HTML de chaque vue) dans `.deploy-cache/` (ignoré par git), par empreinte de
  contenu (sources + filtres Lua + thème + script de build + version de Quarto). `deploy.sh` l'appelle
  depuis des worktrees jetables et part de HEAD ; `./deploy.sh --force` reconstruit tout. Déploiement ciblé : `./deploy.sh seance N` (fichiers), `slides N`, `seance N tout` (fichiers + slides), `tout` ou sans argument (tout). Un ciblé ne remplace sur gh-pages que les chemins de la séance ; menu, accueil et recherche ne bougent qu'avec `tout`. Les builds de
  PDF, feuilles, méthodes et decks sont tracés avec `strace` : les fichiers réellement lus sont
  enregistrés avec chaque entrée du cache, donc rien à déclarer quand un build lit un nouveau fichier
  (`python3 incremental.py deps` les liste ; `IMSV_NOTRACE=1` désactive le traçage). Le site HTML n'est
  pas tracé : son empreinte couvre tout le dépôt sauf les exclusions de `book_ignore()`.
- Séance récapitulative (non numérotée) : `seances/recap/` et `slides/recap/`, seule exception au « tout générique » (nom écrit en dur dans `incremental.py`, `slides/make-index.py`, `seances.lua`, `deploy.sh`). Source unique : `slides/recap/wooclap-recap.md` → `python3 make-wooclap.py` (Wooclap, slides, pages du site). Interrupteurs : `python3 seance-onoff.py recap on|off`, `recap-s1-s4 on|off`, `recap-s9-s10 on|off` et `recap-globale on|off` (pages Récap S1–S4, S9–S10 et globale ; séries B, C et G de la source, site seulement).
- Outils du prof : `outils/` (projet Quarto autonome comme `slides/`). Chaque `outils/<nom>.qmd` (hors fragments `_*`) est publié en `/prof/outils/<nom>.html`, avec un index généré ; `./deploy.sh outils` les publie seuls, `tout` aussi. Diapos d'examen : `outils/examen.qmd` (+ `examen.scss`, `_examen-sprite.html`).
- Interrupteur d'une séance : `python3 seance-onoff.py N on|off` bascule aussi sa remédiation (`slides/remed_*` dont le sous-titre contient « (séance N) » ↔ `_remed_*`) et les lignes balisées `<!--si-NN-->` / `<!--sinon-NN-->` de `slides/remed_accueil/`. Hors ligne = visible seulement dans la vue prof.
- « Boîte à outils » : une page d'accueil qui liste les séances (tableau dynamique) ; chaque séance
  a sa page de méthodes. Feuilles à compléter par séance + une feuille vierge.
- La taxonomie des exercices (socle / transfert / renforcement) est INTERNE : elle n'apparaît pas
  sur le site.

STYLE D'ÉCRITURE.
- Bon français, phrases complètes. Jamais de style télégraphique.
- Ne pas reformuler pour reformuler : le terme juste suffit, pas de glose entre parenthèses ni de
  « le but est de… » qui répète. SURTOUT PAS dans les titres et les libellés — un titre est court
  et net, sans explicatif accolé.
- Coller à mon style : sobre, direct, tutoiement de l'étudiant, pédagogique mais pas bavard.
  Reprendre mes tournures existantes plutôt qu'en inventer.

SYMBOLIQUE ET CONTENU.
- Respecter la notation du cours théorique. N'introduire AUCUN terme ni symbole nouveau qui n'y
  figure pas (p. ex. ⟺ et non ≡ ; α, β pour les propositions ; capitales latines pour les ensembles).
  En cas de doute sur un symbole ou un terme, me demander plutôt qu'inventer.
- Aucune promesse sur l'examen : ne pas écrire « à l'examen », « hors examen », « programme »,
  « hors programme ». Pas de catégorie « dépassement ».
- Pas de calculatrice : les étudiant·es n'y ont pas droit en évaluation, donc chaque exercice doit
  être faisable « à la main » --- valeurs simples, racines et puissances « rondes », fractions
  qui tombent juste, pas de décimales à rallonge ni de calculs pénibles.
- Dans les indices, dans l'indice de niveau 2, donner une question à se poser. N'écris pas la réponse à cette question juste après.

MANIÈRE DE TRAVAILLER (pour éviter les allers-retours).
- Corriger, ne pas régénérer : éditions ciblées dans les sources, et NE PAS relancer les builds —
  je lance `quarto render` et les commits git moi-même.
- Avant d'éditer, lire seulement le(s) fichier(s) concerné(s), pas tout le dépôt.
- Pas d'aperçus ni de captures (PDF, screenshots) sauf si je les demande.
- Pour un vrai changement de structure : me proposer l'approche en une ou deux phrases et attendre
  mon accord, plutôt que de construire puis refaire.
- Une seule source, zéro dérive : si une notion apparaît à plusieurs endroits (titres, gabarits),
  la corriger partout, y compris le modèle `seances/_modele/`.
- Ne jamais être complaisant : dis-moi franchement ce qui est bancal, propose mieux, signale les
  compromis.
- Si tu es bloqué : UNE seule question précise ; sinon avance avec l'hypothèse la plus raisonnable
  en l'annonçant.

MODÈLE.
- Au début de chaque tâche, dis-moi en une ligne si un modèle plus léger (Sonnet, voire Haiku)
  suffirait pour ce travail — typiquement : renommages, corrections de libellés, sed/regex,
  éditions ciblées. Réserve Opus au raisonnement, à l'architecture, au contenu mathématique délicat.
- Si une tâche lourde peut être déléguée à un sous-agent sur un modèle moins cher, propose-le avant de commencer la tâche.

