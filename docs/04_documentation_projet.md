# Documentation finale : détection d'anomalies de prix

## Traçabilité de la démarche IA

Ce projet a été mené avec Claude Code comme assistant IA, sur les étapes suivantes :

1. **Cadrage** : proposition de 4 axes techniques possibles (détection d'anomalies, qualité des données, visualisation, prise en main d'outil), avec recommandation argumentée sur l'axe détection d'anomalies (prolongement direct de l'étape 4.2 existante). Décision validée par l'utilisateur avant tout code.
2. **Recherche de sources** : consultation de la documentation officielle scikit-learn (`Novelty and Outlier Detection`, `Comparing anomaly detection algorithms`) pour fonder la comparaison Isolation Forest / LOF sur des mécanismes documentés (pas d'affirmation non sourcée sur leurs différences de comportement).
3. **Rédaction de la veille** (`docs/01_veille_technologique.md`) : tableau comparatif sur 6 critères (qualité, biais, coût temps, reproductibilité, sécurité, maintenabilité), décision de conserver Tukey/Z-score en référence et d'ajouter Isolation Forest, avec LOF implémenté à titre comparatif plutôt qu'écarté sans preuve.
4. **Implémentation** (`notebook.ipynb`, étape 6) : le choix a été vérifié empiriquement dans le notebook lui-même (pas seulement affirmé dans la veille) : Isolation Forest et LOF détectent chacun 31 anomalies (calibrées sur la même proportion que Tukey), mais seules 7 sont communes aux trois méthodes, 28 sont contextuelles (détectées uniquement par une méthode multivariée). Ce résultat confirme la limite du contrôle univarié identifiée en amont.
5. **Vérification d'exécution** : le notebook complet (121 cellules) a été exécuté de bout en bout via `nbclient` après ajout des nouvelles cellules, pour confirmer l'absence d'erreur avant de considérer l'étape terminée.

**Ce qui a été gardé** : Isolation Forest en complément principal, LOF en comparaison documentée, Tukey/Z-score conservé comme référence simple.
**Ce qui a été écarté** : les 3 autres axes proposés en cadrage (qualité des données, visualisation, formation) n'ont pas été retenus pour cette itération, faute de lien aussi direct avec un traitement déjà présent dans le notebook.

**Note sur le niveau de traçabilité** : la copie exacte de la conversation du 17 juillet n'a pas été conservée. Le prompt ci-dessous est une reformulation a posteriori de la demande initiale, pas une capture verbatim des échanges. Présenté comme tel, il reste un résumé fidèle de ce qui a été demandé, vérifiable point par point dans les livrables produits.

**Prompt de départ** :

> Reprends mon notebook du projet 6 (`notebook.ipynb`, audit de données Bottleneck). À l'étape 4.2, je détecte les prix aberrants avec deux méthodes statistiques univariées : Z-score et intervalle interquartile de Tukey, appliquées uniquement à la variable `price`.
>
> Je veux améliorer ce traitement de façon critique et documentée, pas juste ajouter un outil IA par réflexe :
>
> 1. **Fais une veille technologique** : identifie au moins une alternative pertinente à ma détection actuelle (méthodes ML de détection d'anomalies), en t'appuyant sur des sources fiables (documentation officielle, pas des affirmations non sourcées). Compare les options sur des critères explicites : qualité de détection, biais/robustesse, coût de calcul, reproductibilité, sécurité/conformité, maintenabilité. Donne-moi une décision argumentée, pas juste une liste d'options.
> 2. **Implémente ta recommandation dans le notebook**, sur les mêmes variables métier pertinentes (prix, ventes, marge), et vérifie empiriquement si elle détecte des anomalies que ma méthode actuelle ne voit pas, pas juste une affirmation théorique.
> 3. **Rédige un cahier des charges fonctionnel** : contexte métier, parties prenantes, problématique reformulée, périmètre, contraintes (RGPD, volumétrie, délais), critères de réussite mesurables (data, modèle, opérationnel), et un mini-plan de formation pour l'équipe qui utilisera le résultat.
> 4. **Documente la gestion de projet** : découpage en lots, backlog avec estimation et definition of done, planning, registre des risques.
> 5. **Documente la démarche finale** : ce qui a été gardé et écarté et pourquoi, les justifications techniques de chaque choix, les limites et biais assumés, comment reproduire le résultat, et une synthèse orientée recruteur/client.
>
> Ne touche pas au reste du notebook (nettoyage ERP/web/liaison déjà fait) : reste sur la détection d'anomalies uniquement, sauf si je te demande explicitement autre chose.

## Justifications techniques

- **Variables retenues** (`price`, `total_sales`, `taux_marge`) : choisies parce qu'elles sont déjà calculées dans le notebook à ce stade (pas de nouvelle feature engineering ajoutée hors périmètre) et parce qu'elles couvrent les trois angles métier pertinents pour une anomalie de pricing (prix, volume, rentabilité).
- **Paramètre `contamination`** aligné sur la proportion d'anomalies déjà détectée par Tukey (`proportion_outliers / 100`) plutôt qu'une valeur arbitraire : permet une comparaison à nombre d'anomalies comparable entre méthodes, condition nécessaire pour interpréter le taux de recouvrement.
- **`n_neighbors=20`** pour LOF : valeur par défaut de scikit-learn, non retunée faute de justification métier pour un seuil différent (limite explicitée ci-dessous plutôt que réglée arbitrairement).
- **Standardisation (`StandardScaler`)** appliquée avant détection : nécessaire pour LOF (méthode basée sur des distances, sensible à l'échelle des variables), appliquée aux deux méthodes par cohérence de comparaison.

## Limites et biais

- Le paramètre `contamination` est calibré sur le seuil Tukey existant, pas appris ; changer sa valeur change directement le nombre d'anomalies retournées par les deux méthodes ML.
- LOF, en mode détection d'outliers (`novelty=False`), n'expose pas de méthode `predict()` réutilisable sur de nouveaux produits sans repasser en mode `novelty=True` (limite de maintenabilité documentée dans la veille).
- Le résultat dépend du choix des trois variables retenues : ajouter ou retirer une variable (ex. `stock_quantity`) changerait la notion même d'anomalie détectée. Cette sensibilité n'a pas été testée dans cette itération.
- Aucune vérité terrain (label "anomalie confirmée") n'existe sur ce dataset : le recouvrement entre méthodes est un indicateur de cohérence, pas une mesure de précision au sens strict.

## Reproductibilité

- **Environnement** : `uv`, Python 3.12.13, dépendances pinnées dans `uv.lock` (`scikit-learn==1.9.0`, `pandas==3.0.3`, `numpy==2.5.1`, `openpyxl==3.1.5`, `matplotlib==3.11.0`, `seaborn==0.13.2`, `plotly==6.9.0`).
- **Seeds** : `random_state=42` fixé pour `IsolationForest` (résultat identique à chaque exécution). LOF est déterministe (aucun aléa) à `n_neighbors` fixé.
- **Exécution** : `uv run jupyter execute --inplace notebook.ipynb` depuis la racine du projet (les fichiers `erp.xlsx`, `web.xlsx`, `liaison.xlsx` doivent être présents à la racine, chemins relatifs utilisés par le notebook d'origine).
- **Structure du dépôt** : voir `docs/01_veille_technologique.md` pour le détail de l'arborescence.

## Synthèse recruteur / client

**Contexte** : le notebook d'audit de données Bottleneck (P6) détectait les prix aberrants du catalogue vins avec un contrôle univarié (Z-score, IQR). Cette itération teste si une approche multivariée (Isolation Forest, Local Outlier Factor) apporte une détection plus fine, en s'appuyant sur une veille technologique sourcée plutôt qu'une intuition.

**Résultat** : sur 711 produits, 31 anomalies sont détectées par chaque méthode (comparaison calibrée à nombre égal). Seules 7 sont communes aux trois approches : 28 anomalies contextuelles (incohérence prix/ventes/marge) échappent au contrôle univarié existant. La démarche confirme empiriquement, dans le notebook lui-même, la limite identifiée en amont dans la veille.

**Impact** : le fichier `data_clean/audit_vins_final_anomalies.xlsx` fournit à l'équipe pricing un outil de tri priorisé (accord des trois méthodes = priorité haute) plutôt qu'une liste plate de seuils dépassés.

**Prochaines pistes** :
- Tester la sensibilité du résultat à l'ajout d'autres variables (ex. `stock_quantity`).
- Construire une vérité terrain (échantillon d'anomalies confirmées manuellement) pour mesurer une vraie précision/rappel plutôt qu'un simple recouvrement entre méthodes.
- Basculer LOF en mode `novelty=True` si un usage récurrent sur de nouveaux produits est confirmé par l'équipe pricing.
