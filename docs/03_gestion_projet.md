# Gestion de projet : détection d'anomalies de prix

## Découpage en lots

| Lot | Contenu | Statut |
|---|---|---|
| L1. Cadrage | Veille technologique + cahier des charges | Terminé |
| L2. Implémentation | Isolation Forest + LOF dans le notebook, comparaison avec l'existant | Terminé |
| L3. Gestion de projet | Backlog, planning, registre des risques (ce document) | En cours |
| L4. Documentation | Traçabilité IA, justifications, limites, synthèse recruteur | À faire |
| L5. Valorisation portfolio | Page veille + enrichissement narratif du portfolio public | À faire |

## Backlog

| # | Tâche | Estimation | Dépendances | Definition of Done |
|---|---|---|---|---|
| T1 | Veille technologique | S | Aucune | Panel ≥ 2 options, sources citées, tableau comparatif sur critères explicites, décision argumentée |
| T2 | Implémentation Isolation Forest + LOF | M | T1 | Code exécuté de bout en bout sans erreur, comparaison quantifiée avec l'existant, export enrichi produit |
| T3 | Cahier des charges | S | T1 | Parties prenantes, périmètre, contraintes et KPI définis et mesurés |
| T4 | Gestion de projet | S | Aucune | Backlog, planning et registre des risques documentés |
| T5 | Documentation finale | M | T1, T2, T3, T4 | Traçabilité des prompts/décisions, limites et biais explicités, synthèse recruteur rédigée |
| T6 | Page veille du portfolio | S | T1 | `projets/veille/index.qmd` créé, entrée nav ajoutée, contenu alimenté par T1 |
| T7 | Enrichissement narratif des 9 pages projet du portfolio | L | Aucune | Sections Données et Limites/prochaines pistes ajoutées sur chaque page |
| T8 | Ajout de PROJET-13 comme 10ᵉ preuve au portfolio | S | T1-T5 | Nouvelle page projet créée, cohérente avec le format des 9 existantes |

Estimation : S = quelques cellules/paragraphes (< 1h), M = section complète avec vérification (1-3h), L = travail répété sur plusieurs unités (> 3h).

## Planning et jalons

Projet à session unique sans deadline externe imposée ; séquencement logique plutôt que calendaire :

1. **Jalon 1 (atteint)** : cadrage validé (axe technique choisi, décomposition Partie 1 / Partie 2 validée par l'utilisateur avant tout code).
2. **Jalon 2 (atteint)** : implémentation technique validée (notebook exécuté sans erreur, résultats quantifiés).
3. **Jalon 3 (en cours)** : livrables de pilotage projet (cahier des charges, gestion de projet).
4. **Jalon 4** : documentation finale de la Partie 1.
5. **Jalon 5** : valorisation dans le portfolio (Partie 2), bloquée par la fin de la Partie 1 pour la page veille (T6) et l'ajout du 10ᵉ projet (T8).

## Points de contrôle

- Validation utilisateur avant chaque changement de portée (déjà pratiqué : confirmation de l'axe technique avant implémentation, confirmation du portfolio cible avant décomposition de la Partie 2).
- Revue à la fin de chaque lot (L1 à L5) avant de passer au suivant.
- Versioning géré par l'utilisateur (`git`), aucun commit automatique.

## Registre des risques

| Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|
| Fuite de donnée commercialement sensible (`purchase_price`) | Faible | Moyen | Fichier enrichi diffusé uniquement à l'équipe pricing, pas de donnée personnelle en jeu (pas de risque RGPD) |
| Biais du seuil `contamination` (calibré, pas appris) | Élevée | Moyen | Documenté explicitement dans le notebook et le cahier des charges comme limite, pas présenté comme une vérité absolue |
| Dérive du modèle si le catalogue évolue fortement | Moyenne | Faible | Isolation Forest réutilisable via `predict()` sur de nouveaux produits ; LOF doit être recalculé (documenté comme limite) |
| Instabilité de LOF selon `n_neighbors` | Moyenne | Faible | Paramètre documenté dans la veille technologique, comparé explicitement à Isolation Forest sur ce critère |
| Temps de calcul si le catalogue grossit significativement | Faible | Faible | Isolation Forest choisi en partie pour sa scalabilité (complexité quasi linéaire) par rapport à LOF |
| Données insuffisantes (valeurs manquantes sur les variables retenues) | Faible | Moyen | `dropna()` explicite avec décompte affiché avant détection (0/711 lignes supprimées sur le run actuel) |
