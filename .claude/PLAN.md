# PLAN — PROJET-13

Mission en 2 parties : (1) améliorer le livrable notebook du P6, (2) valoriser la démarche dans le portfolio public.

## Partie 1 — amélioration du livrable P6

## Objectif

Reprendre le notebook Bottleneck du P6 (`notebook.ipynb`) et l'améliorer via l'IA de façon critique et documentée : comparer, justifier, tracer.

## Axe technique retenu

**Détection d'anomalies de prix : méthodes statistiques (Z-score / IQR, déjà présentes en étape 4.2) vs méthodes ML (Isolation Forest, Local Outlier Factor).**

Choisi car c'est le prolongement direct d'un traitement déjà présent dans le notebook (comparaison sur un existant réel plutôt qu'un ajout hors-sol).

## Critères de comparaison à appliquer

Qualité, biais/robustesse, coût temps, reproductibilité, sécurité/conformité, maintenabilité.

## Périmètre

- **Dans le périmètre** : étape 4.2 du notebook (détection d'outliers de prix), les 4 livrables documentaires (veille, cahier des charges, gestion de projet, documentation).
- **Hors périmètre** (sauf demande explicite) : présentation PowerPoint P6, refonte des étapes 1-3 et 5 (nettoyage ERP/web/liaison, analyses CA/marge/stock).

## Contrainte

Le code d'analyse métier existant est à préserver ; toute modification hors de l'axe détection d'anomalies nécessite une demande explicite.

## Structure du projet

```
PROJET-13-/
  notebook.ipynb        # copie P6 + nouvelle section détection d'anomalies
  data_raw/              # erp.xlsx, web.xlsx, liaison.xlsx (copiés du P6)
  data_clean/            # audit_vins_final.xlsx (copié du P6)
  figures/               # exports de graphiques
  docs/
    01_veille_technologique.md
    02_cahier_des_charges.md
    03_gestion_projet.md
    04_documentation_projet.md
```

## Plan numéroté

1. **Veille technologique** (`docs/01_veille_technologique.md`)
   - Besoin de veille : fiabiliser la détection d'outliers de prix au-delà du seuillage manuel Z-score/IQR.
   - Panel : Z-score/IQR (existant) vs Isolation Forest vs Local Outlier Factor (scikit-learn).
   - Sources fiables identifiées et citées (doc scikit-learn, littérature de référence sur la détection d'anomalies).
   - Tableau comparatif sur les critères ci-dessus, décision argumentée.

2. **Implémentation notebook** (`notebook.ipynb`, nouvelle étape 6)
   - Isolation Forest et LOF sur les mêmes variables que l'analyse actuelle (prix, éventuellement quantité vendue).
   - Comparaison des ensembles d'outliers détectés (recouvrement avec Z-score/IQR, cas divergents).
   - Choix final justifié + limites documentées dans le notebook.

3. **Cahier des charges fonctionnel** (`docs/02_cahier_des_charges.md`)
   - Contexte, parties prenantes, problématique métier reformulée.
   - Périmètre, contraintes (RGPD, volumétrie, délais).
   - KPI data / modèle / opérationnel.
   - Mini-plan de formation pour les utilisateurs métier.

4. **Gestion de projet** (`docs/03_gestion_projet.md`)
   - Découpage en lots, backlog (estimation, dépendances, Definition of Done).
   - Planning/jalons, points de contrôle.
   - Registre des risques (fuite de données, biais, dérive, temps de calcul).

5. **Documentation finale** (`docs/04_documentation_projet.md`)
   - Traçabilité des essais IA (prompts, variantes, résultats gardés/écartés).
   - Justifications techniques, limites/biais, reproductibilité (environnement, versions, seeds).
   - Synthèse recruteur/client (résultats, impact, prochaines étapes).

## État d'avancement — Partie 1

- [x] Copie du notebook P6 et des données brutes dans PROJET-13-
- [x] Étape 1 — Veille technologique (`docs/01_veille_technologique.md`, décision : Z-score/IQR conservé + Isolation Forest ajouté, LOF documenté en comparaison)
- [x] Étape 2 — Implémentation notebook (étape 6 ajoutée : Isolation Forest + LOF, comparaison avec Tukey, export enrichi `data_clean/audit_vins_final_anomalies.xlsx` ; exécuté de bout en bout sans erreur)
- [x] Étape 3 — Cahier des charges (`docs/02_cahier_des_charges.md`, KPI mesurés : 0 % valeurs manquantes, 31/711 anomalies détectées, 7/31 recouvrement 3 méthodes)
- [x] Étape 4 — Gestion de projet (`docs/03_gestion_projet.md`, backlog 8 tâches, registre des risques)
- [x] Étape 5 — Documentation finale (`docs/04_documentation_projet.md` : traçabilité, justifications, limites, reproductibilité, synthèse recruteur)

**Partie 1 terminée.**

**Une réserve documentée (non bloquante)** :
- Liste des indicateurs de qualité de la consigne : jamais localisée ni fournie (recherche locale + demande directe à l'utilisateur, sans résultat). Conformité non vérifiable sur ce point. Documenté dans `.claude/CLAUDE.md`.

**Traçabilité des prompts — résolue le 30/07** : un prompt reconstitué a posteriori (validé par l'utilisateur, présenté comme reformulation et non comme capture exacte) est intégré dans `docs/04_documentation_projet.md` et `.claude/CLAUDE.md`.

## Partie 2 — valorisation dans le portfolio

**Cible retenue** : GitHub Pages Quarto (`/home/elicesjo/Formation/elicesjo.github.io/`), pas Streamlit.

**Constat de départ** : le seuil "≥10 projets" est déjà atteint (9 projets, ordre 1-9, curaté). Nav actuel : Présentation / Projets Data / LinkedIn / GitHub — pas de page Veille.

**Écarts par rapport à l'attendu** :
- Narration par projet incomplète : Contexte / Outils / Méthodologie / Résultats clés existent, mais il manque **Données** (source, qualité, limites) et **Limites + prochaines pistes** ; "Résultats clés" doit devenir **Résultats + impact/recommandations**.
- Pas de page Veille intégrant les résultats de la Partie 1 (outils/méthodes identifiés, sources, critères de choix).

**Ordre des étapes** (2 dépend du contenu produit en Partie 1 étape 1) :

1. Terminer Partie 1 étape 1 (veille technologique) — prérequis
2. Créer `projets/veille/index.qmd` + entrée nav "Veille" dans `_quarto.yml`, alimentée par l'étape 1
3. Enrichir les 9 pages projet existantes (`elicesjo.github.io/projets/*/index.qmd`) : ajouter Données + Limites/prochaines pistes, reformuler Résultats clés
4. Une fois PROJET-13- terminé (notebook + 4 docs de Partie 1), l'ajouter comme 10ᵉ preuve au portfolio

### État d'avancement — Partie 2

- [x] Étape 1 — Page Veille (`veille.qmd` + entrée nav "Veille" créées dans `elicesjo.github.io`)
- [x] Étape 2 — Enrichissement narratif des 9 pages projet (T7) — **terminé**. Méthode : faits vérifiés via `gh api` sur le repo GitHub source (README, notebook, CSV, xlsx), jamais inventés.
  - [x] sql-requetes (PROJET-2, marchand de vin) — source : README
  - [x] sante-publique (PROJET-3, FAO) — source : README + notebook.html (4 datasets, 535,7M personnes/7,10 %, 82,5 % végétal)
  - [x] immo-sql (PROJET-4, DVF) — source : README + dictionnaire_de_donnees.xlsx (500 000 transactions, schéma 5 tables, ~976 communes)
  - [x] ecommerce-python (PROJET-5, Bottleneck — même base que PROJET-13) — source : notebook réel (712 lignes finales, CA 143 424 €, 4 lignes perdues en fusion signalées)
  - [x] powerbi-dashboard (PROJET-6, Sanitoral) — source : README uniquement (fichier .pbix non inspectable)
  - [x] socio-demo-dbt (PROJET-7, dbt/DuckDB) — source : dbt_project.yml, scripts, mart CSV (4 647 lignes)
  - [x] ecommerce-lapage (PROJET-8, Lapage) — source : notebook réel + CSV (632 477 transactions, corrélations Spearman, Gini 0,446)
  - [x] poulet-international (PROJET-10, export volailles) — source : notebooks + CSV (141 pays, 92,6 % population mondiale, 3 clusters)
  - [x] faux-billets (PROJET-11, ONCFM) — source : notebook réel (modèle retenu : régression logistique, 99,39 % accuracy)
- [x] Étape 3 — Ajout de PROJET-13- comme 10ᵉ preuve (`projets/detection-anomalies-prix/index.qmd` créé, format enrichi)

**Partie 2 terminée.** Rendu complet du site (`quarto render`) sans erreur.

**Note méthodologique** : dossiers locaux `PROJET-N-` ne correspondent PAS au numéro du repo GitHub cité dans chaque page portfolio (ex. `sante-publique` renvoie vers `PROJET-3-` sur GitHub, mais le dossier local `PROJET-3-` contient un projet SQL différent). Toujours vérifier via `gh repo view`/`gh api`, ne jamais se fier au dossier local du même numéro.

**Corrections factuelles apportées lors de T7** (les pages contenaient des chiffres non vérifiables dans le code source réel) :
1. `faux-billets` : la page affirmait "modèle final KNN, 99,2 % accuracy / 98,4 % recall". Le notebook réel et le script de déploiement (`model_final.pkl`) montrent que le modèle retenu est la **régression logistique** (99,39 % accuracy / 98,79 % recall). Corrigé.
2. `ecommerce-lapage` : la page affirmait "segmentation RFM en 5 profils", "20 % des produits → 80 % du CA (Pareto)", et "différence H/F significative sur le panier moyen (Mann-Whitney)". Aucune de ces trois affirmations n'a été retrouvée dans le code source (notebook, `analyse.py`, `dashboard.py`) malgré recherche. Remplacées par des chiffres vérifiés (Gini 0,446, corrélations Spearman âge/fréquence/panier).
3. `poulet-international` : la page affirmait "4 groupes de pays" et "plus de 60 % de la population mondiale". Le notebook réel montre **3 clusters** (48/35/58 pays) et **92,6 %** de la population mondiale (141 pays). Corrigé.

**Contrainte de temps** : présentation la semaine prochaine (pas urgent).

**Reste à faire (hors scope T7)** : rien de bloquant. Vérifié le 03/08 : le portfolio (`elicesjo.github.io`) est commité et poussé (`main` = `origin/main`), la note précédente sur du travail non commité était obsolète.

## Ajout du 03/08 — Justification renforcée dans le notebook

Ajout de deux éléments dans l'étape 6 du notebook (à la demande de l'utilisateur, pour la soutenance) :
- une cellule markdown avec le tableau comparatif complet des 3 méthodes (avant réservé à `docs/01_veille_technologique.md`) ;
- la justification explicite (3 raisons) du choix d'Isolation Forest plutôt que LOF, ajoutée à la cellule "Choix retenu".

Objectif : rendre le notebook auto-suffisant pour la défense orale, sans devoir renvoyer vers les docs externes.

**Non committé** : `notebook.ipynb` modifié en local, pas encore commité (git gère les commits, jamais Claude).

## Ajout du 03/08 — Support de soutenance (PowerPoint)

Format validé avec l'utilisateur : 10-15 min, diaporama PowerPoint obligatoire, jury ayant déjà accès au notebook et aux 4 documents (donc deck de synthèse/défense, pas de relecture ligne à ligne).

Produit : `build_pptx.py` (racine, suit la convention PROJET-11 : boilerplate `python-pptx` de la mémoire `presentation`), génère `Elices-Diez_Josy_13_presentation_082026.pptx` (10 slides). Chiffres du deck vérifiés directement dans le notebook exécuté et `data_clean/audit_vins_final_anomalies.xlsx` (pas repris de mémoire sans recontrôle).

Ajout associé : `figures/build_scatter_anomalies.py` — génère `figures/anomalies_scatter.png` (scatter price/total_sales par catégorie d'anomalie) à partir de `data_clean/audit_vins_final_anomalies.xlsx`. Conservé pour la reproductibilité du visuel (cohérent avec l'exigence de reproductibilité du projet), pas un fichier jetable.

Dépendances ajoutées au projet (`pyproject.toml`/`uv.lock`) : `python-pptx`, `lxml`, `pillow` — pour la génération du support uniquement, sans impact sur les versions pinnées documentées dans `docs/04_documentation_projet.md` pour la reproductibilité de l'analyse (scikit-learn, pandas, numpy, openpyxl, matplotlib, seaborn, plotly).

**Non committé** : `build_pptx.py`, `figures/`, le `.pptx` généré, `pyproject.toml`/`uv.lock` mis à jour.

## Ajout du 24/08 — Modernisation visuelle du deck

À la demande de l'utilisateur ("plus moderne"), raffinement visuel de `build_pptx.py` sans toucher à la charte obligatoire (palette, police, dimensions, mise en page) : coins arrondis + ombre légère sur KPI boxes et cards, icônes circulaires (chip flottante sur KPI, bullet sur cards) remplaçant les barres plates, accents géométriques semi-transparents sur page de garde et séparateurs de section, tableau comparatif (slide 5) sans grille dure (style "No Style, No Grid" + filet bleu sous l'en-tête).

Vérifié : `ruff check`/`ruff format` propres, régénération du `.pptx` sans erreur (10 slides), XML re-parsé sans erreur par python-pptx et `lxml` (bonne formation + ordre des éléments conforme au schéma OOXML pour les bordures de cellule et l'effet d'ombre). Pas de rendu visuel possible sur cette machine (LibreOffice/`soffice` absent) — à valider à l'ouverture par l'utilisateur.

**Non committé** : `build_pptx.py`, le `.pptx` régénéré.

**Correctif du 24/08 (suite)** : l'utilisateur a signalé un texte mal aligné dans les carrés gris (KPI boxes / cards). Cause racine identifiée : positionnement par fractions de hauteur codées en dur (ne s'adapte pas à des hauteurs de boîte variables selon les slides) + marges internes par défaut de python-pptx (0,1"/0,05") jamais mises à zéro, qui s'additionnaient au padding calculé à la main. Corrigé : chaque boîte utilise désormais un seul cadre de texte (au lieu de plusieurs textbox positionnées séparément), marges internes mises à zéro, ancrage vertical centré via l'attribut XML `anchor="ctr"` (`_v_center()`), titre et description empilés dans un seul texte pour supprimer tout risque de collision si le titre passe sur deux lignes. Même traitement appliqué aux cellules du tableau comparatif (anchor centré). Vérifié : gate ruff propre, régénération sans erreur, XML valide et re-parsable. Rendu visuel toujours non vérifiable sur cette machine (pas de LibreOffice).

**Correctif du 24/08 (suite 2)** : l'utilisateur a jugé le tableau de la slide 5 daté et les cercles décoratifs ajoutés inutiles/non professionnels. Retiré tous les `_circle()` (chip KPI, bullet card, fonds page de garde et séparateurs de section) ainsi que les helpers `_circle`/`_set_alpha` devenus morts. KPI boxes et cards repassent à un style minimal (carte arrondie + ombre, sans accent décoratif superflu). Tableau comparatif reconstruit sans tableau natif pptx (source du rendu "ancien" : grille PowerPoint par défaut) : bandeau d'en-tête BLUE_DARK arrondi séparé, carte corps blanche arrondie avec ombre, lignes de séparation fines insérées entre les rangées (pas de grille complète), tout construit à partir des primitives `_rect`/`_textbox` déjà utilisées ailleurs dans le deck pour la cohérence visuelle. Vérifié : gate ruff propre, régénération sans erreur (10 slides), XML valide et re-parsable.

**Points à anticiper en Q&A** (déjà documentés, pas mis sur slide faute de place) :
- Liste des indicateurs de qualité de la consigne : jamais localisée (cf. `.claude/CLAUDE.md`).
- Traçabilité du prompt : reconstitué a posteriori le 30/07, validé par l'utilisateur, à présenter comme tel.
- Paramètre `contamination` calibré sur Tukey, pas appris : limite assumée si le jury demande comment le seuil a été choisi.
- LOF en mode `novelty=False` : pas de `predict()` réutilisable, limite de maintenabilité si le jury demande pourquoi Isolation Forest plutôt que LOF en production.
