# Veille technologique : détection des anomalies de prix

## Le point de départ

Dans le notebook P6, je détecte les prix aberrants avec deux méthodes univariées : Z-score (seuil > 3) et intervalle interquartile de Tukey (Q3 + 1,5 × IQR), appliquées à la seule variable `price` (étape 4.2).

Le problème : elles ne regardent qu'une dimension.
Un prix peut être normal en lui-même et pourtant incohérent avec le volume vendu ou la marge dégagée, une anomalie contextuelle qu'un contrôle univarié ne peut pas voir.
D'où la question de cette veille : une méthode multivariée détecterait-elle mieux ce qui compte pour un audit pricing, sans perdre en lisibilité ni en reproductibilité ?

## Les options considérées

Je garde le Z-score/IQR comme point de comparaison, déjà en place, et je retiens deux candidats multivariés disponibles nativement dans scikit-learn : Isolation Forest et Local Outlier Factor (LOF).

Sources : la documentation officielle scikit-learn sur la [détection d'anomalies](https://scikit-learn.org/stable/modules/outlier_detection.html) pour les mécanismes de chaque méthode, et sa [comparaison empirique des algorithmes](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_anomaly_comparison.html) sur données synthétiques à densités variables.

## Comparaison

Six critères : qualité de détection, biais/robustesse, coût de calcul, reproductibilité, sécurité/conformité, maintenabilité.

| Critère | Z-score / IQR | Isolation Forest | LOF |
|---|---|---|---|
| Qualité de détection | Univarié : aveugle aux anomalies contextuelles | Multivarié, robuste sur densités uniformes | Multivarié, meilleur sur groupes à densités hétérogènes |
| Biais / robustesse | Suppose une distribution proche de la normale, absente ici (prix asymétriques) | Aucune hypothèse de distribution, performant en haute dimension | Aucune hypothèse globale, sensible au choix de `n_neighbors` |
| Coût de calcul | Négligeable | Faible, quasi linéaire | Plus coûteux, proche du quadratique sur gros volumes |
| Reproductibilité | Déterministe | Reproductible via `random_state` | Déterministe à `n_neighbors` fixé |
| Sécurité / conformité | Aucune donnée personnelle en jeu | Idem | Idem |
| Maintenabilité | Formule simple, lisible sans bagage ML | `predict()` réutilisable sur de nouveaux produits | Pas de `predict()` en mode détection (`novelty=False`), recalcul nécessaire |

## Décision

Je garde le Z-score/IQR comme référence de premier niveau et j'ajoute l'Isolation Forest en complément multivarié, appliqué sur `price`, `total_sales` et `taux_marge`.

Trois raisons m'ont fait préférer l'Isolation Forest au LOF : le catalogue n'a pas de groupes à densités très hétérogènes a priori, donc l'avantage propre au LOF ne joue pas vraiment ici ; l'Isolation Forest expose un `predict()` réutilisable sur de nouveaux produits, utile si le catalogue évolue ; et son coût de calcul, quasi linéaire, reste préférable si le catalogue grossit.

Je n'écarte pas le LOF pour autant : je l'implémente dans le notebook (étape 6) à titre de comparaison, pour objectiver l'écart plutôt que l'affirmer sans preuve.
