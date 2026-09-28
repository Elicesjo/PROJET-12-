# Cahier des charges fonctionnel : détection d'anomalies de prix

> **À retenir** : extension de la détection d'outliers de prix (univariée, P6) vers une détection multivariée (Isolation Forest, LOF), sur 711 références, sans donnée personnelle ni action corrective automatique. Le modèle signale, il ne corrige pas.

## Contexte

- Bottleneck, boutique de vins en ligne, dispose depuis le P6 d'un dataset consolidé (`audit_vins_final.xlsx`, 711 références) et d'une détection d'outliers de prix univariée (Z-score, seuil Tukey).
- Ce cahier des charges couvre l'extension de cette détection à des méthodes multivariées (Isolation Forest, LOF), dans le prolongement direct de l'étape 4.2 du notebook.

## Parties prenantes

| Rôle | Usage de l'analyse |
|---|---|
| Équipe pricing / merchandising | Trie et priorise les produits à vérifier avant une décision de prix ou de promotion |
| Direction commerciale | Arbitre sur les cas ambigus (produit haut de gamme légitime vs erreur de saisie) |
| Équipe data | Maintient le notebook, actualise le seuil de contamination si le catalogue évolue |

## Problématique

La détection actuelle (Z-score/IQR sur le seul prix) ne repère pas une anomalie contextuelle : un prix isolément normal mais incohérent avec le volume de ventes ou la marge.

**Comment fiabiliser la détection de prix aberrants sans passer par un audit manuel ligne à ligne du catalogue ?**

## Périmètre

- Catalogue consolidé de 711 références (`df_final`), sur trois variables : `price`, `total_sales`, `taux_marge`.
- Sortie : un fichier enrichi de colonnes d'anomalie (`data_clean/audit_vins_final_anomalies.xlsx`), pensé pour trier les priorités de vérification, pas pour décider à la place de l'équipe pricing.
- **Hors périmètre** : le nettoyage ERP/web/liaison (déjà traité, non modifié), toute prévision de ventes ou de stock, toute action corrective automatique.

## Contraintes

- Aucune donnée personnelle dans le dataset, uniquement du catalogue produit : pas d'enjeu RGPD strict.
- Le prix d'achat (`purchase_price`) reste commercialement sensible, réservé à l'équipe pricing.
- 711 lignes tiennent dans un calcul local, `scikit-learn` déjà présent dans l'environnement `uv`.
- Livrable de formation/démonstration, pas de mise en production immédiate.

## Critères de réussite

| Volet | Critère |
|---|---|
| Données | 0 valeur manquante sur les 3 variables retenues, ~4,4 % d'anomalies (31/711) alignées sur le seuil Tukey existant |
| Modèle | Recouvrement entre les 3 méthodes = métrique clé : sur 31 anomalies par méthode, **7 seulement communes aux trois**, soit **28 anomalies contextuelles** détectées uniquement par le multivarié |
| Reproductibilité | `random_state=42` pour l'Isolation Forest, LOF déterministe à `n_neighbors` fixé |
| Opérationnel | Détection en une seconde sur 711 lignes ; notebook structuré en sous-étapes numérotées (6.1 à 6.6), lisible par un profil non-data-scientist |

## Mini-plan de formation

Public cible : l'équipe pricing/merchandising, utilisatrice du fichier `audit_vins_final_anomalies.xlsx`. Pas de formation exhaustive au ML, seulement le nécessaire :

1. Lire les trois colonnes d'anomalie : un produit signalé par une seule méthode mérite une vérification, pas une correction automatique.
2. Prioriser les produits signalés par les trois méthodes à la fois.
3. Comprendre que le seuil `contamination` est calibré, pas appris : c'est un outil de tri, pas une vérité absolue.
4. Ne pas confondre `anomalie_iforest` (généralisable via `predict()`) et `anomalie_lof` (à recalculer si le catalogue change).

**Format** : une session de 30 minutes avec le fichier ouvert en direct, sans support théorique séparé.
