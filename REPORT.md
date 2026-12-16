# Projet Machine Learning
# Estimation du prix des appartements à Limoges

---

# 1. Introduction

## Contexte

Le marché immobilier dépend de nombreux critères :

- localisation ;
- surface habitable ;
- nombre de pièces ;
- caractéristiques du logement.

L'objectif de ce projet est de développer un système capable d'estimer automatiquement le prix d'un appartement situé à Limoges à partir des données DVF.

---

# 2. Objectif

Construire un modèle de Machine Learning permettant de prédire la valeur d'un appartement à Limoges.

Variables utilisées :

- surface habitable ;
- nombre de pièces ;
- surface du terrain ;
- code postal ;
- latitude ;
- longitude.

Variable cible :

- valeur_fonciere

---

# 3. Compréhension des données

## Source

DVF (Demandes de Valeurs Foncières)

Périmètre retenu :

- Commune : Limoges
- Type de bien : Appartement

---

## Taille du dataset

Dataset brut :

- 536 545 lignes
- 41 colonnes

---

# 4. Nettoyage des données

## Processus

Étapes réalisées :

1. Filtrage Limoges
2. Filtrage Appartement
3. Suppression des valeurs manquantes
4. Suppression des valeurs aberrantes

---

## Impact du nettoyage

| Étape | Nombre de lignes |
|---------|---------:|
| Dataset brut | 536 545 |
| Limoges + Appartement | 32 733 |
| Après suppression des valeurs manquantes | 9 828 |
| Après suppression des outliers | 8 271 |

Dataset final :

- 8 271 appartements

---

# 5. Audit qualité

## Résultats

| Indicateur | Valeur |
|-----------|---------|
| Nombre de lignes | 8 271 |
| Nombre de colonnes | 8 |
| Taux de complétude | 100 % |
| Valeurs manquantes | 0 % |
| Doublons détectés | 6 269 |

## Interprétation

Les colonnes utilisées pour la modélisation ne présentent aucune valeur manquante.

Le jeu de données final est entièrement exploitable pour le Machine Learning.

---

# 6. Analyse Exploratoire des Données

## Statistiques descriptives

| Indicateur | Valeur |
|-----------|---------|
| Prix moyen | 380 002 € |
| Prix médian | 309 000 € |
| Prix minimum | 20 000 € |
| Prix maximum | 1 850 000 € |
| Surface moyenne | 42,91 m² |
| Nombre moyen de pièces | 1,87 |

---

## Distribution des prix

![Distribution des prix](reports/figures/prix_limoges.png)

### Interprétation

La distribution des prix présente une forte dispersion. Quelques biens très coûteux augmentent significativement la moyenne.

---

## Distribution des surfaces

![Distribution des surfaces](reports/figures/surface_limoges.png)

### Interprétation

La majorité des appartements possède une surface relativement faible, proche de 43 m².

---

## Distribution logarithmique des prix

![Distribution logarithmique](reports/figures/log_prix_limoges.png)

### Interprétation

Une transformation logarithmique a été appliquée afin de réduire l'effet des valeurs extrêmes et de mieux visualiser la répartition générale des prix.

---

# 7. Analyse temporelle

## Prix moyen des appartements par année

![Prix moyen annuel](reports/figures/prix_moyen_par_annee_limoges.png)

### Résultats

| Année | Prix moyen |
|---------|---------:|
| 2021 | 201 065 € |
| 2022 | 212 754 € |
| 2023 | 167 487 € |
| 2024 | 642 241 € |
| 2025 | 1 209 141 € |
| 2026 | 150 374 € |

### Interprétation

Les années 2024 et 2025 présentent des valeurs moyennes particulièrement élevées.

L'analyse détaillée montre que ces résultats sont influencés par plusieurs ventes atypiques.

---

## Prix au m² par année

![Boxplot prix m²](reports/figures/boxplot_prix_m2_par_annee.png)

### Interprétation

Le boxplot met en évidence la présence de nombreuses valeurs extrêmes, notamment en 2024 et 2025.

---

# 8. Analyse géographique

## Prix moyen par code postal

![Prix par code postal](reports/figures/prix_par_code_postal.png)

### Répartition

| Code postal | Part du dataset |
|------------|------------:|
| 87000 | 57.49 % |
| 87100 | 40.62 % |
| 87280 | 1.89 % |

### Interprétation

Le code postal 87280 est sous-représenté et présente un prix moyen très supérieur aux autres zones.

Les résultats doivent donc être interprétés avec prudence.

---

# 9. Corrélation

## Matrice de corrélation

![Corrélation](reports/figures/correlation_matrix.png)

### Interprétation

Les corrélations linéaires observées sont faibles.

Aucune variable seule ne permet d'expliquer correctement le prix des appartements.

Cette observation justifie l'utilisation de modèles plus complexes que la régression linéaire.

---

# 10. Nuage de points et droite de régression

## Surface habitable VS Log(Prix)

![Régression](reports/figures/regression_surface_logprix.png)

### Interprétation

La tendance générale montre que le prix augmente avec la surface.

Cependant, la dispersion observée confirme que d'autres facteurs influencent fortement la valeur des appartements.

---

# 11. Analyse des valeurs aberrantes

## Boxplot des prix

![Boxplot prix](reports/figures/boxplot_prix.png)

## Boxplot des surfaces

![Boxplot surface](reports/figures/boxplot_surface.png)

### Interprétation

Des observations extrêmes sont visibles dans les deux distributions.

Le filtrage des outliers a permis de réduire leur impact sur les modèles.

---

# 12. Analyse des biais

## Biais géographique

Le modèle est limité à la commune de Limoges.

Il ne peut pas être généralisé à l'ensemble de la France.

---

## Biais de sélection

L'étude concerne uniquement les appartements.

Les maisons sont exclues.

---

## Biais d'échantillonnage

Le code postal 87280 représente moins de 2 % des observations.

Les prédictions sur cette zone sont donc potentiellement moins fiables.

---

# 13. Importance des variables

![Importance des variables](reports/figures/feature_importance.png)

| Variable | Importance |
|-----------|---------:|
| Latitude | 47.82 % |
| Surface terrain | 33.60 % |
| Longitude | 17.60 % |
| Surface bâtie | 0.78 % |
| Nombre de pièces | 0.20 % |

### Interprétation

La localisation constitue le facteur principal dans la détermination des prix immobiliers à Limoges.

---

# 14. Benchmark des modèles

## Comparaison des modèles

| Modèle | MAE | RMSE | R² |
|---------|---------:|---------:|---------:|
| Linear Regression | 163 469 € | 238 037 € | 21.92 % |
| Decision Tree | 10 292 € | 35 018 € | 98.31 % |
| Random Forest | 12 367 € | 35 835 € | 98.23 % |
| XGBoost | 16 515 € | 34 463 € | 98.36 % |
| LightGBM | 36 438 € | 52 677 € | 96.18 % |

---

## Visualisation du benchmark

![Benchmark final](reports/figures/final_benchmark.png)

![Benchmark R²](reports/figures/benchmark_r2.png)

![Benchmark MAE](reports/figures/benchmark_mae.png)

---

# 15. Explication des métriques

## MAE

Erreur absolue moyenne.

Mesure l'erreur moyenne commise par le modèle.

---

## RMSE

Racine de l'erreur quadratique moyenne.

Pénalise davantage les grosses erreurs.

---

## R²

Coefficient de détermination.

- 0 = très mauvais modèle
- 1 = modèle parfait

---

# 16. Modèle retenu

Le modèle retenu est :

## XGBoost

Résultats :

- MAE : 16 515 €
- RMSE : 34 463 €
- R² : 98.36 %

---

# 17. Conclusion

Le projet a permis de construire un système de prédiction du prix des appartements à Limoges à partir des données DVF.

Après nettoyage, analyse exploratoire, benchmark et interprétation, le modèle XGBoost a obtenu les meilleures performances.

Le système est capable d'expliquer plus de 98 % de la variation observée des prix immobiliers.

---

# 18. Perspectives

Améliorations envisageables :

- intégration des données INSEE ;
- ajout d'indicateurs de quartier ;
- ajout des transports ;
- ajout de l'énergie du logement ;
- extension à d'autres communes.