# Veille technologique : détection des anomalies de prix

## Besoin de veille

Le notebook P6 détecte les outliers de prix (`notebook.ipynb`, étape 4.2) avec deux méthodes statistiques univariées : Z-score (seuil > 3) et intervalle interquartile de Tukey (seuil = Q3 + 1,5 × IQR), toutes deux appliquées à la seule variable `price`.

Limite identifiée : une détection univariée ne peut pas repérer une anomalie contextuelle (un prix normal associé à une quantité vendue ou une marge incohérente, par exemple). Le besoin est de vérifier si des méthodes multivariées apportent une détection plus fine sans sacrifier l'interprétabilité ni la reproductibilité attendues dans un contexte métier (audit vins, décisions de pricing).

## Panel de solutions comparées

| Solution | Type | Statut dans le notebook |
|---|---|---|
| Z-score / IQR (Tukey) | Statistique, univarié | Existant (étape 4.2) |
| Isolation Forest | Machine learning, multivarié | Candidat |
| Local Outlier Factor (LOF) | Machine learning, multivarié, basé densité | Candidat |

## Sources

- [scikit-learn, Novelty and Outlier Detection](https://scikit-learn.org/stable/modules/outlier_detection.html) : documentation officielle (mécanismes, hypothèses, limites de chaque méthode).
- [scikit-learn, Comparing anomaly detection algorithms](https://scikit-learn.org/stable/auto_examples/miscellaneous/plot_anomaly_comparison.html) : comparaison empirique sur jeux de données synthétiques à densités variables.

## Critères de comparaison

Qualité de détection, biais/robustesse, coût temps (implémentation + calcul), reproductibilité, sécurité/conformité, maintenabilité.

## Tableau comparatif

| Critère | Z-score / IQR (existant) | Isolation Forest | Local Outlier Factor |
|---|---|---|---|
| **Qualité de détection** | Univarié : ignore les anomalies contextuelles (prix cohérent isolément mais incohérent avec marge/ventes) | Multivarié, robuste sur données à densité uniforme ; moins nuancé si les groupes de produits ont des densités très différentes | Multivarié, meilleur que Isolation Forest quand les groupes de produits ont des densités différentes (ex. catégories de vins avec des distributions de prix propres) |
| **Biais / robustesse** | Sensible à la distribution : Z-score suppose une normalité approximative, absente ici pour une distribution de prix asymétrique (cf. étape 4.1) | Pas d'hypothèse sur la distribution des données ; performant en haute dimension | Pas d'hypothèse de distribution globale, mais sensible au choix de `n_neighbors` (k) |
| **Coût temps** | Très faible : calcul direct sur une série | Faible à modéré : entraînement d'une forêt, complexité quasi linéaire, `random_state` pour la reproductibilité | Plus coûteux : calcul de k plus proches voisins pour chaque point (complexité proche du quadratique sur gros volumes) |
| **Reproductibilité** | Déterministe (aucun aléa) | Reproductible via `random_state` fixé | Déterministe à `n_neighbors` fixé (pas d'aléa dans l'algorithme lui-même) |
| **Sécurité / conformité** | Aucune donnée personnelle en jeu (prix produit) ; pas d'enjeu RGPD | Idem | Idem |
| **Maintenabilité** | Formule simple, lisible par tout analyste métier sans bagage ML | Nécessite `scikit-learn`, une dépendance supplémentaire, mais API `fit_predict` puis `predict()` sur nouvelles données | Nécessite `scikit-learn` ; en mode détection d'outliers (`novelty=False`), pas de méthode `predict()` sur de nouvelles données (seulement `fit_predict()` sur le jeu d'entraînement), donc peu adapté à un usage en production sur de nouveaux produits sans passer en mode `novelty=True` |

## Décision

**Conserver le Z-score/IQR comme référence de premier niveau (simple, transparent, déjà en place) et ajouter Isolation Forest en complément multivarié**, appliqué sur `price` + `total_sales` (+ `taux_marge` si pertinent), pour capter les anomalies contextuelles que l'approche univariée manque.

Isolation Forest est retenu plutôt que LOF pour trois raisons :
- le jeu de données (catalogue de vins) n'a pas de raison a priori de présenter des groupes à densités très hétérogènes qui justifieraient l'avantage spécifique de LOF ;
- Isolation Forest supporte nativement `predict()` sur de nouveaux produits, ce qui rend la méthode réutilisable si le catalogue évolue (contrainte de maintenabilité jugée prioritaire pour un usage métier récurrent) ;
- le coût de calcul est plus faible, pertinent si le catalogue grossit.

LOF reste documenté comme alternative et sera implémenté à titre de comparaison dans le notebook (étape 6), pour objectiver l'écart de détection plutôt que de l'affirmer sans preuve.
