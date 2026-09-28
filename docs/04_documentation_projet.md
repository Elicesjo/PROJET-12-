# Documentation finale : détection d'anomalies de prix

> **À retenir** : sur 711 produits, chaque méthode détecte 31 anomalies ; **7 seulement communes aux trois**, **28 anomalies contextuelles** échappent au contrôle univarié. Gardé : Isolation Forest + Tukey/Z-score en production, LOF en comparaison documentée.

## Traçabilité de la démarche IA

- Projet mené avec Claude Code comme assistant IA.
- Au cadrage : 4 axes proposés (anomalies, qualité des données, visualisation, prise en main d'outil), argumentation en faveur des anomalies en prolongement direct de l'étape 4.2 existante. Validation utilisateur avant tout code.
- Comparaison Isolation Forest / LOF appuyée sur la documentation officielle scikit-learn (`Novelty and Outlier Detection`, `Comparing anomaly detection algorithms`) plutôt qu'une affirmation non sourcée.
- Résultat dans [`01_veille_technologique.md`](01_veille_technologique.md) : tableau sur 6 critères, décision de garder Tukey/Z-score, ajouter Isolation Forest, implémenter LOF en comparaison plutôt que l'écarter sans preuve.
- Vérification empirique dans le notebook (étape 6) : Isolation Forest et LOF détectent chacun 31 anomalies, mais seules 7 sont communes aux trois méthodes. Les 28 restantes sont contextuelles, détectées uniquement par le multivarié, ce qui confirme la limite du contrôle univarié.
- Notebook complet (121 cellules) exécuté de bout en bout via `nbclient` avant de considérer l'étape terminée.

**Gardé** : Isolation Forest en complément principal, LOF en comparaison documentée, Tukey/Z-score en référence.
**Écarté** : les 3 autres axes du cadrage, faute de lien direct avec un traitement déjà présent dans le notebook.

**Sur le prompt** : la conversation exacte du 17 juillet n'a pas été conservée. Ce qui suit est une reformulation a posteriori, pas une capture verbatim, mais un résumé fidèle vérifiable dans les livrables.

<details>
<summary><strong>Prompt de départ</strong> (reformulé a posteriori, cliquer pour déplier)</summary>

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

</details>

## Justifications techniques

- `price`, `total_sales` et `taux_marge` sont déjà calculées à ce stade du notebook et couvrent les trois angles métier d'une anomalie de pricing : prix, volume, rentabilité.
- `contamination` est aligné sur la proportion déjà détectée par Tukey plutôt que fixé arbitrairement, pour que les trois méthodes renvoient un nombre comparable d'anomalies : condition nécessaire pour que le recouvrement veuille dire quelque chose.
- Pour LOF, `n_neighbors=20` reste la valeur par défaut de scikit-learn, faute de justification métier pour un autre seuil.
- Une standardisation (`StandardScaler`) est appliquée avant détection, nécessaire pour LOF (méthode basée sur des distances) et étendue à Isolation Forest par cohérence.

## Limites et biais

- `contamination` est calibré sur Tukey, pas appris : le faire varier change le nombre d'anomalies renvoyées par les deux méthodes ML.
- En mode `novelty=False`, LOF n'expose pas de `predict()` réutilisable sur de nouveaux produits.
- Le résultat dépend du choix des trois variables retenues : ajouter `stock_quantity` changerait la notion même d'anomalie, sensibilité non testée dans cette itération.
- Aucune vérité terrain n'existe sur ce dataset : le recouvrement entre méthodes est un indicateur de cohérence, pas une mesure de précision au sens strict.

## Reproductibilité

- `uv`, Python 3.12.13, dépendances pinnées dans `uv.lock` (`scikit-learn==1.9.0`, `pandas==3.0.3`, `numpy==2.5.1`, `openpyxl==3.1.5`, `matplotlib==3.11.0`, `seaborn==0.13.2`, `plotly==6.9.0`).
- `random_state=42` pour l'Isolation Forest, LOF déterministe à `n_neighbors` fixé.
- Pour rejouer : `uv run jupyter execute --inplace notebook.ipynb`, avec `erp.xlsx`, `web.xlsx`, `liaison.xlsx` présents à la racine.

## Synthèse recruteur / client

Le notebook P6 détectait les prix aberrants avec un contrôle univarié. Cette itération teste si Isolation Forest et LOF apportent une détection plus fine, sur la base d'une veille sourcée plutôt qu'une intuition.

- Sur 711 produits, chaque méthode détecte 31 anomalies à nombre comparable.
- Seules 7 sont communes aux trois ; 28 anomalies contextuelles échappent au contrôle univarié.
- `data_clean/audit_vins_final_anomalies.xlsx` donne à l'équipe pricing un outil de tri priorisé plutôt qu'une liste plate de seuils dépassés.

**Prochaines pistes** : tester la sensibilité à d'autres variables (`stock_quantity`), construire une vérité terrain pour mesurer une vraie précision/rappel, basculer LOF en `novelty=True` si un usage récurrent se confirme.
