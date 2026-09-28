# Détection d'anomalies de prix : audit Bottleneck

> Comparer un contrôle statistique univarié (Z-score, Tukey) à des méthodes de machine learning multivariées (Isolation Forest, LOF) pour repérer des anomalies de prix qu'un simple seuil ne voit pas.

**Stack** · Python · pandas · scikit-learn · Matplotlib · Jupyter · uv

---

## Contexte

Bottleneck est une boutique de vins en ligne. Le notebook d'audit de ses données (repo [PROJET-5-](https://github.com/Elicesjo/PROJET-5-)) détectait les prix aberrants avec deux méthodes univariées, Z-score et intervalle interquartile de Tukey, appliquées à la seule variable `price`.

Ce projet reprend ce notebook et teste, de façon critique et documentée, si des méthodes multivariées apportent une détection plus fine.
Il a été mené avec Claude Code comme assistant IA ; la traçabilité complète est dans `docs/04_documentation_projet.md`.

## Méthodologie

1. **Veille technologique** : comparaison Z-score/IQR, Isolation Forest et Local Outlier Factor sur 6 critères (qualité, biais, coût temps, reproductibilité, sécurité, maintenabilité), appuyée sur la documentation officielle scikit-learn
2. **Implémentation** : détection sur `price`, `total_sales` et `taux_marge`, après standardisation
3. **Vérification empirique** : quantification du recouvrement entre les trois méthodes plutôt qu'une affirmation théorique
4. **Décision argumentée** : Tukey/Z-score conservé comme référence, Isolation Forest ajouté en complément, LOF documenté en comparaison
5. **Documentation** : cahier des charges, gestion de projet, limites et biais

## Résultats clés

- **711 produits** analysés, **31 anomalies** détectées par chacune des trois méthodes
- **7 anomalies seulement** sont communes aux trois méthodes
- **28 anomalies contextuelles** (prix, ventes et marge incohérents entre eux) échappent au contrôle univarié existant
- Le notebook exporte un fichier enrichi (non versionné) qui permet de prioriser le traitement : un accord entre les trois méthodes signale une priorité haute

## Limites

- Le paramètre `contamination` est calé sur le seuil de Tukey, pas appris : le modifier change le nombre d'anomalies renvoyées
- Aucune vérité terrain n'existe sur ce jeu de données : le recouvrement mesure une cohérence entre méthodes, pas une précision
- LOF en mode `novelty=False` n'expose pas de `predict()` réutilisable sur de nouveaux produits
- Le résultat dépend du choix des trois variables ; l'ajout du stock n'a pas été testé

## Contenu du repo

| Fichier | Description |
|---------|-------------|
| `notebook.ipynb` | Notebook d'audit complet, avec l'étape 6 : détection d'anomalies multivariée |
| `docs/01_veille_technologique.md` | Veille : options comparées, sources, décision |
| `docs/02_cahier_des_charges.md` | Cahier des charges fonctionnel : périmètre, KPI, plan de formation |
| `docs/03_gestion_projet.md` | Lots, backlog, planning, registre des risques |
| `docs/04_documentation_projet.md` | Traçabilité IA, justifications, limites, reproductibilité, synthèse |
| `figures/anomalies_scatter.png` | Anomalies par catégorie de détection (prix contre ventes) |
| `figures/build_scatter_anomalies.py` | Script qui régénère ce graphique |
| `Elices-Diez_Josy_13_presentation_082026.pptx` | Support de soutenance |
| `build_pptx.py` | Script qui génère le support de soutenance |
| `pyproject.toml`, `uv.lock` | Environnement figé |

## Reproduire

Les fichiers de données sources (`erp.xlsx`, `web.xlsx`, `liaison.xlsx`) ne sont pas inclus pour des raisons de confidentialité.
Avec ces trois fichiers à la racine du projet :

```bash
uv sync
uv run jupyter execute --inplace notebook.ipynb
```

Python 3.12, dépendances figées dans `uv.lock`, `random_state=42` pour l'Isolation Forest.

---

*Formation Data Analyst OpenClassrooms × ENSAE*
