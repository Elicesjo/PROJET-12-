# CLAUDE.md — PROJET-13-

## Consigne officielle du projet

Base de travail : le livrable du **PROJET-6-** (notebook Python, audit vins Bottleneck).

### 1) Objectif

Améliorer ce livrable grâce à l'IA, de manière critique et documentée : tester, comparer, justifier les choix.

"Critique et documenté" signifie :

- comparer au moins 2 options (prompts / méthodes / outils) ;
- justifier avec des critères (qualité, biais, temps, reproductibilité, sécurité, conformité) ;
- conserver des traces (prompts, variantes, résultats, décisions).

### 2) Étapes à suivre

1. **Veille métier et technologique** : besoin de veille clair, panel ≥ 2 options (méthodes/outils/approches IA), sources fiables citées, critères de comparaison explicites (qualité, robustesse/biais, coût temps, reproductibilité, sécurité/conformité, maintenabilité). Sous-livrable : page/tableau de veille avec décision.
2. **Cahier des charges fonctionnel** : contexte, parties prenantes, problématique métier reformulée, périmètre, contraintes, critères de réussite/KPI (data, modèle/insights, opérationnel), mini-plan de formation utilisateurs.
3. **Gestion de projet** : découpage en lots, backlog (estimation, dépendances, Definition of Done), planning/jalons, points de contrôle, registre des risques.
4. **Documentation soignée** : traçabilité des essais IA (prompts, variantes, résultats gardés/écartés), justifications techniques, limites/biais, reproductibilité (environnement, versions, seeds), synthèse recruteur/client.

### Livrables finaux attendus

1. Livrable amélioré grâce à l'IA du projet 6 (notebook Python/R).
2. Documentation de la démarche (choix, tests, limites, décisions).
3. Portfolio professionnel de compétences incluant le système de veille.

**Non capturé** : "liste des indicateurs de qualité à respecter" mentionnée dans la consigne. Recherche locale faite (absente de PROJET-13-, absente de PROJET-6-) puis demandé directement à l'utilisateur, qui ne l'a pas et ne sait pas où la trouver. Gap assumé et documenté, non bloquant : la conformité du projet sur ce point précis n'a pas pu être vérifiée. À anticiper comme question possible en soutenance.

**Traçabilité des prompts** : la consigne mentionne littéralement des "prompts" à conserver. Le log réel du 17 juillet n'est plus disponible (logs Claude Code accessibles seulement depuis le 27 juillet, aucune copie gardée par l'utilisateur). L'utilisateur a validé le 30/07 un prompt reconstitué a posteriori — reformulation honnête de la demande initiale, pas une copie du texte exact tapé le 17/07 — à présenter comme tel en soutenance. **C'est ce prompt qu'il faut ressortir chaque fois que l'utilisateur demande "le prompt" pour PROJET-13.**

> Reprends mon notebook du projet 6 (`notebook.ipynb`, audit de données Bottleneck). À l'étape 4.2, je détecte les prix aberrants avec deux méthodes statistiques univariées : Z-score et intervalle interquartile de Tukey, appliquées uniquement à la variable `price`.
>
> Je veux améliorer ce traitement de façon critique et documentée, pas juste ajouter un outil IA par réflexe :
>
> 1. **Fais une veille technologique** : identifie au moins une alternative pertinente à ma détection actuelle (méthodes ML de détection d'anomalies), en t'appuyant sur des sources fiables (documentation officielle, pas des affirmations non sourcées). Compare les options sur des critères explicites : qualité de détection, biais/robustesse, coût de calcul, reproductibilité, sécurité/conformité, maintenabilité. Donne-moi une décision argumentée, pas juste une liste d'options.
> 2. **Implémente ta recommandation dans le notebook**, sur les mêmes variables métier pertinentes (prix, ventes, marge), et vérifie empiriquement si elle détecte des anomalies que ma méthode actuelle ne voit pas — pas juste une affirmation théorique.
> 3. **Rédige un cahier des charges fonctionnel** : contexte métier, parties prenantes, problématique reformulée, périmètre, contraintes (RGPD, volumétrie, délais), critères de réussite mesurables (data, modèle, opérationnel), et un mini-plan de formation pour l'équipe qui utilisera le résultat.
> 4. **Documente la gestion de projet** : découpage en lots, backlog avec estimation et definition of done, planning, registre des risques.
> 5. **Documente la démarche finale** : ce qui a été gardé et écarté et pourquoi, les justifications techniques de chaque choix, les limites et biais assumés, comment reproduire le résultat, et une synthèse orientée recruteur/client.
>
> Ne touche pas au reste du notebook (nettoyage ERP/web/liaison déjà fait) : reste sur la détection d'anomalies uniquement, sauf si je te demande explicitement autre chose.

### Correspondance avec les livrables déjà produits (Partie 1)

| Étape consigne | Livrable produit |
|---|---|
| 1. Veille | `docs/01_veille_technologique.md` |
| 2. Cahier des charges | `docs/02_cahier_des_charges.md` |
| 3. Gestion de projet | `docs/03_gestion_projet.md` |
| 4. Documentation | `docs/04_documentation_projet.md` |
| Livrable notebook amélioré | `notebook.ipynb` (étape 6 ajoutée, copie P6 non modifiée pour le reste) |
| Portfolio + veille | `elicesjo.github.io` (Partie 2, en cours — voir PLAN.md) |

## Contexte : consigne originale du PROJET-2 (référencé dans T7)

Source : README du repo GitHub `Elicesjo/PROJET-2-` (vérifié via `gh api`), utilisé pour enrichir la page portfolio `sql-requetes` (T7, Partie 2). Sans lien avec le PROJET-6 ci-dessus — PROJET-2 est un projet antérieur distinct, référencé uniquement parce que sa page portfolio fait partie du lot T7.

**Contexte** : base de données relationnelle fictive d'un marchand de vin ("Rester dans les Vignes"), schéma entité-relation fourni par la formation.

**Objectif** : à partir de ce schéma, explorer les données de vente et écrire des requêtes SQL progressivement complexes pour répondre à des questions métier précises.

**Livrables attendus** (10+ requêtes SQL réparties en 5 catégories) :

| Catégorie | Exemples |
|---|---|
| Sélection simple | Produits par région, clients par ville |
| Jointures | Commandes avec détail produit et client |
| Agrégations | CA par produit, panier moyen, top 5 clients |
| Sous-requêtes | Produits au-dessus de la moyenne, clients sans commande |
| Filtres avancés | Périodes, seuils, conditions multiples |

**Résultats produits** : identification des 5 produits les plus rentables par région viticole, détection des clients à fort potentiel (RFM simplifié), analyse de la saisonnalité des ventes sur 2 ans.

**Stack** : SQL, SQLite, DBeaver.

**Non vérifié** : le repo contient aussi `04_grille_evaluation.pdf` (grille d'évaluation détaillée), non lu — extraction de texte PDF indisponible sur cette machine (`pdftotext`/poppler-utils absent).
