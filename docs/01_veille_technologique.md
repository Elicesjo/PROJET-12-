# Veille technologique : détection des anomalies de prix

> **À retenir** : le contrôle univarié (Z-score/IQR) est aveugle aux anomalies contextuelles (prix normal isolément, incohérent avec ventes ou marge). Décision : garder Tukey/Z-score en référence, ajouter Isolation Forest, implémenter LOF en comparaison.

## Point de départ

- P6 détecte les prix aberrants avec deux méthodes univariées : Z-score (seuil > 3) et IQR de Tukey (Q3 + 1,5 × IQR), sur la seule variable `price` (étape 4.2).
- Limite : un prix peut être normal en lui-même et pourtant incohérent avec le volume vendu ou la marge dégagée. Un contrôle univarié ne voit pas ce type d'anomalie contextuelle.
- Question de la veille : une méthode multivariée détecterait-elle mieux ce qui compte pour un audit pricing, sans perdre en lisibilité ni en reproductibilité ?

## Options considérées

- Z-score/IQR : conservé comme point de comparaison, déjà en place.
- Isolation Forest et Local Outlier Factor (LOF) : deux candidats multivariés natifs scikit-learn.
- Sources : documentation officielle scikit-learn sur la [détection d'anomalies](https://scikit-learn.org/stable/modules/outlier_detection.html) et sa [comparaison empirique des algorithmes](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_anomaly_comparison.html) sur données synthétiques à densités variables.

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

**Garder** Z-score/IQR en référence de premier niveau, **ajouter** Isolation Forest en complément multivarié sur `price`, `total_sales` et `taux_marge`.

Pourquoi Isolation Forest plutôt que LOF :

- Pas de groupes à densités très hétérogènes dans le catalogue a priori, donc l'avantage propre au LOF ne joue pas vraiment ici.
- Isolation Forest expose un `predict()` réutilisable sur de nouveaux produits, utile si le catalogue évolue.
- Coût de calcul quasi linéaire, préférable si le catalogue grossit.

LOF n'est pas écarté pour autant : implémenté dans le notebook (étape 6) à titre de comparaison, pour objectiver l'écart plutôt que l'affirmer sans preuve.
