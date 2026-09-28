# Gestion de projet : détection d'anomalies de prix

> **À retenir** : 5 lots, tous terminés. Pas de deadline externe : séquencement par dépendance logique (cadrage → implémentation → pilotage → documentation → portfolio).

## Découpage en lots

| Lot | Contenu | Statut |
|---|---|---|
| L1. Cadrage | Veille technologique + cahier des charges | Terminé |
| L2. Implémentation | Isolation Forest + LOF dans le notebook, comparaison avec l'existant | Terminé |
| L3. Gestion de projet | Backlog, planning, registre des risques (ce document) | Terminé |
| L4. Documentation | Traçabilité IA, justifications, limites, synthèse recruteur | Terminé |
| L5. Valorisation portfolio | Page veille + enrichissement narratif du portfolio public | Terminé |

## Backlog

| # | Tâche | Estimation | Dépendances | Definition of Done |
|---|---|---|---|---|
| T1 | Veille technologique | S | Aucune | Panel ≥ 2 options, sources citées, tableau comparatif, décision argumentée |
| T2 | Implémentation Isolation Forest + LOF | M | T1 | Code exécuté sans erreur, comparaison quantifiée, export enrichi produit |
| T3 | Cahier des charges | S | T1 | Parties prenantes, périmètre, contraintes et KPI définis et mesurés |
| T4 | Gestion de projet | S | Aucune | Backlog, planning et registre des risques documentés |
| T5 | Documentation finale | M | T1, T2, T3, T4 | Traçabilité, limites et biais explicités, synthèse recruteur rédigée |
| T6 | Page veille du portfolio | S | T1 | `projets/veille/index.qmd` créé, nav ajoutée, contenu alimenté par T1 |
| T7 | Enrichissement narratif des 9 pages projet | L | Aucune | Sections Données et Limites/prochaines pistes ajoutées sur chaque page |
| T8 | Ajout de PROJET-13 comme 10ᵉ preuve | S | T1-T5 | Nouvelle page projet créée, cohérente avec le format existant |

S = quelques cellules (< 1h) · M = section complète avec vérification (1 à 3h) · L = travail réparti sur plusieurs unités (> 3h)

## Planning et jalons

- Pas de deadline externe → séquencement par dépendance logique.
- Ordre : cadrage validé avant tout code → implémentation technique validée → livrables de pilotage (cahier des charges, gestion de projet) → documentation finale → valorisation portfolio (dépendante de la fin de la partie technique pour T6 et T8).

## Points de contrôle

- Validation avant chaque changement de portée : axe technique confirmé avant implémentation, cible du portfolio confirmée avant découpage de la partie 2.
- Chaque lot est relu avant de passer au suivant.
- Versioning entièrement côté utilisateur (`git`), aucun commit automatique.

## Registre des risques

| Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|
| Fuite de donnée sensible (`purchase_price`) | Faible | Moyen | Fichier diffusé uniquement à l'équipe pricing, pas de donnée personnelle (pas de risque RGPD) |
| Biais du seuil `contamination` (calibré, pas appris) | Élevée | Moyen | Documenté comme limite, pas comme vérité absolue |
| Dérive du modèle si le catalogue évolue | Moyenne | Faible | Isolation Forest réutilisable via `predict()` ; LOF à recalculer (limite documentée) |
| Instabilité de LOF selon `n_neighbors` | Moyenne | Faible | Comparé explicitement à Isolation Forest sur ce critère dans la veille |
| Temps de calcul si le catalogue grossit | Faible | Faible | Isolation Forest choisi en partie pour sa scalabilité |
| Valeurs manquantes sur les variables retenues | Faible | Moyen | `dropna()` explicite, décompte affiché (0/711 supprimées sur le run actuel) |
