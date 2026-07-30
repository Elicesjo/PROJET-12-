# Cahier des charges fonctionnel : détection d'anomalies de prix

## Contexte

Bottleneck, boutique de vins en ligne, dispose depuis le P6 d'un dataset consolidé (`audit_vins_final.xlsx`, 711 références après nettoyage ERP/web/liaison) et d'une première détection d'outliers de prix univariée (Z-score, seuil Tukey). Ce cahier des charges couvre l'extension de cette détection à des méthodes multivariées (Isolation Forest, Local Outlier Factor), dans le prolongement direct de l'étape 4.2 du notebook.

## Parties prenantes

| Rôle | Usage de l'analyse |
|---|---|
| Équipe pricing / merchandising | Trie et priorise les produits à vérifier avant une décision de prix ou de promotion |
| Direction commerciale | Arbitre sur les cas ambigus remontés par l'analyse (produit haut de gamme légitime vs erreur de saisie) |
| Équipe data | Maintient le notebook, actualise le seuil de contamination si le catalogue évolue significativement |

## Problématique métier reformulée

La détection actuelle (Z-score/IQR sur le seul prix) ne peut pas repérer une anomalie contextuelle : un prix isolément normal mais incohérent avec le volume de ventes ou la marge du produit. Comment fiabiliser la détection de prix aberrants pour sécuriser les décisions de pricing, sans passer par un audit manuel ligne à ligne du catalogue ?

## Périmètre

**Dans le périmètre** : le catalogue consolidé de 711 références (`df_final`), les variables `price`, `total_sales`, `taux_marge`. Sortie : un fichier enrichi de colonnes d'anomalie (`data_clean/audit_vins_final_anomalies.xlsx`) destiné à trier les priorités de vérification.

**Hors périmètre** : le nettoyage ERP/web/liaison (déjà traité en amont, non modifié), toute prévision de ventes ou de stock, toute action corrective automatique (le modèle signale, il ne corrige pas).

## Contraintes

- **RGPD** : le dataset ne contient aucune donnée personnelle (catalogue produit uniquement : prix, ventes, stock), donc hors périmètre RGPD strict. Le prix d'achat (`purchase_price`) reste une donnée commercialement sensible à ne pas diffuser hors de l'équipe pricing.
- **Volumétrie** : 711 lignes après nettoyage, largement dans la capacité d'un calcul local (pas de besoin d'infrastructure dédiée).
- **Délais** : livrable de formation/démonstration, pas de contrainte de mise en production immédiate.
- **Outillage** : `scikit-learn`, déjà présent dans l'environnement `uv` du projet ; aucune dépendance externe supplémentaire.

## Critères de réussite / KPI

**Data**

- Taux de valeurs manquantes sur les 3 variables retenues avant détection : mesuré à 0/711 lignes sur le run actuel (0 %).
- Proportion d'anomalies détectées par méthode : alignée sur le seuil Tukey existant (~4,4 %, 31 produits sur 711), pour rester comparable au contrôle déjà en place.

**Modèle / insights**

- Taux de recouvrement entre les 3 méthodes : mesuré à 7 produits sur 31 signalés par les trois à la fois, soit 28 anomalies contextuelles détectées uniquement par une méthode multivariée. C'est la métrique clé : elle objective l'apport du multivarié par rapport au seul contrôle de prix.
- Reproductibilité : Isolation Forest fixé avec `random_state=42` (résultat identique à chaque exécution) ; LOF est déterministe à `n_neighbors` fixé.

**Opérationnel**

- Temps d'exécution de la détection : de l'ordre de la seconde sur 711 lignes (négligeable face au reste du notebook).
- Clarté du rendu : notebook structuré en sous-étapes numérotées (6.1 à 6.6), lisible par un profil non-data-scientist grâce aux commentaires et à la sortie du tableau comparatif.

## Mini-plan de formation

**Public cible** : équipe pricing / merchandising, utilisatrice finale du fichier `audit_vins_final_anomalies.xlsx`.

**Aspects essentiels à couvrir** (arbitrage sur le strict nécessaire, pas de formation exhaustive au ML) :

1. Lire les trois colonnes d'anomalie (`anomalie_tukey`, `anomalie_iforest`, `anomalie_lof`) : un produit signalé par une seule méthode n'est pas nécessairement une erreur, il mérite une vérification, pas une correction automatique.
2. Prioriser : les produits signalés par les trois méthodes à la fois sont les cas les plus consensuels, à traiter en premier.
3. Comprendre la limite du seuil `contamination` : le nombre d'anomalies retournées est calibré, pas appris ; ce n'est pas une vérité absolue, c'est un outil de tri.
4. Ne pas confondre `anomalie_iforest` (généralisable à de nouveaux produits via `predict()`) et `anomalie_lof` (calculé uniquement sur le jeu actuel, à recalculer si le catalogue change).

Format recommandé : une session de 30 minutes avec le fichier enrichi ouvert en direct, pas de support théorique séparé sur le ML.
