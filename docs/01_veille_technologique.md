# Veille technologique : détection des anomalies de prix

## Le point de départ

Le notebook P6 détecte les prix aberrants du catalogue vins avec deux méthodes statistiques univariées : le Z-score (seuil > 3) et l'intervalle interquartile de Tukey (Q3 + 1,5 × IQR), toutes deux appliquées à la seule variable `price` (étape 4.2).

Ces méthodes ont une limite structurelle : elles ne voient qu'une dimension à la fois.
Un prix peut être parfaitement normal en lui-même et pourtant incohérent une fois mis en regard du volume vendu ou de la marge dégagée.
C'est une anomalie contextuelle, et un contrôle univarié ne peut simplement pas la voir.
La veille répond à une question concrète : une méthode multivariée détecterait-elle mieux ce qui compte pour un audit pricing, sans sacrifier la lisibilité ni la reproductibilité ?

## Les options considérées

Le Z-score et l'IQR restent le point de comparaison puisqu'ils sont déjà en place.
Deux méthodes multivariées de machine learning sont retenues comme candidates : l'Isolation Forest et le Local Outlier Factor (LOF), toutes deux disponibles nativement dans scikit-learn.

Sources consultées : la documentation officielle de scikit-learn sur la [détection d'anomalies et de nouveautés](https://scikit-learn.org/stable/modules/outlier_detection.html), pour les mécanismes et hypothèses de chaque méthode, et sa page de [comparaison empirique des algorithmes](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_anomaly_comparison.html) sur des jeux de données synthétiques à densités variables.

## Comparaison

Six critères guident l'arbitrage : qualité de détection, biais et robustesse, coût de calcul, reproductibilité, sécurité et conformité, maintenabilité.

| Critère | Z-score / IQR | Isolation Forest | LOF |
|---|---|---|---|
| Qualité de détection | Univarié : aveugle aux anomalies contextuelles | Multivarié, robuste sur densités uniformes | Multivarié, meilleur sur groupes à densités hétérogènes |
| Biais / robustesse | Suppose une distribution proche de la normale, absente ici (prix asymétriques) | Aucune hypothèse de distribution, performant en haute dimension | Aucune hypothèse globale, sensible au choix de `n_neighbors` |
| Coût de calcul | Négligeable | Faible, quasi linéaire | Plus coûteux, proche du quadratique sur gros volumes |
| Reproductibilité | Déterministe | Reproductible via `random_state` | Déterministe à `n_neighbors` fixé |
| Sécurité / conformité | Aucune donnée personnelle en jeu | Idem | Idem |
| Maintenabilité | Formule simple, lisible sans bagage ML | `predict()` réutilisable sur de nouveaux produits | Pas de `predict()` en mode détection (`novelty=False`), recalcul nécessaire |

## Décision

Le Z-score/IQR reste la référence de premier niveau : simple, transparent, déjà en place.
L'Isolation Forest vient en complément multivarié, appliqué sur `price`, `total_sales` et `taux_marge`, pour capter ce que l'approche univariée manque.

Trois raisons ont fait pencher la balance en faveur de l'Isolation Forest plutôt que du LOF.
Le catalogue de vins n'a pas de raison a priori de présenter des groupes à densités très hétérogènes, l'avantage propre au LOF ne s'applique donc pas vraiment ici.
L'Isolation Forest expose nativement une méthode `predict()` sur de nouveaux produits, un atout si le catalogue évolue.
Son coût de calcul, quasi linéaire, reste aussi préférable si le catalogue grossit.

Le LOF n'est pas écarté pour autant : il est implémenté dans le notebook (étape 6) à titre de comparaison, pour objectiver l'écart de détection plutôt que l'affirmer sans preuve.
