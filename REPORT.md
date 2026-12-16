# Projet Machine Learning
# Estimation des prix des appartements à Limoges

---

# 1. Contexte

## Présentation

L'objectif de ce projet est de développer un système de prédiction capable d'estimer le prix des appartements situés à Limoges à partir des données DVF (Demandes de Valeurs Foncières).

Le projet suit une démarche de type CRISP-DM et intègre également les notions de qualité des données, biais et nettoyage étudiées dans le module PDD.

---

# 2. Objectif métier

Le marché immobilier dépend de nombreux paramètres :

- surface habitable ;
- nombre de pièces ;
- localisation ;
- caractéristiques du logement.

Nous souhaitons construire un modèle capable d'estimer automatiquement le prix d'un appartement à partir de ces informations.

---

# 3. Compréhension des données

## Source

Données DVF (Demandes de Valeurs Foncières).

Périmètre retenu :

- Commune de Limoges ;
- Appartements uniquement.

---

## Jeu de données brut

Dataset initial :

- 536 545 lignes ;
- 41 colonnes.

---

# 4. Préparation des données

Les opérations suivantes ont été réalisées :

- filtrage sur la commune de Limoges ;
- conservation des appartements uniquement ;
- conversion des types ;
- suppression des valeurs manquantes ;
- suppression des valeurs aberrantes.

---

## Impact du nettoyage

| Étape | Nombre de lignes |
|---------|---------:|
| Dataset brut | 536 545 |
| Limoges + Appartement | 32 733 |
| Après suppression des valeurs manquantes | 9 828 |
| Après suppression des outliers | 8 271 |

Dataset final :

- 8 271 appartements.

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

Les colonnes utilisées pour le Machine Learning ne contiennent plus de valeurs manquantes.

Le dataset final présente une complétude de 100 %.

---

# 6. Analyse exploratoire des données (EDA)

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

La distribution montre une forte dispersion des prix immobiliers.

On observe quelques biens de très grande valeur qui influencent la moyenne générale.

---

## Distribution des surfaces

![Distribution des surfaces](reports/figures/surface_limoges.png)

### Interprétation

La majorité des appartements possède une surface relativement faible, ce qui explique la moyenne proche de 43 m².

---

# Distribution logarithmique des prix

![Distribution logarithmique des prix](reports/figures/log_prix_limoges.png)

## Pourquoi utiliser log(prix) ?

Les prix immobiliers présentent une forte dispersion.

Par exemple :

- Appartement à 20 000 €
- Appartement à 200 000 €
- Appartement à 1 850 000 €

Les très grandes valeurs rendent la visualisation difficile.

Une transformation logarithmique a donc été appliquée :

```python
log_prix = np.log1p(valeur_fonciere)
```

## Interprétation

La distribution logarithmique permet de réduire l'influence des valeurs extrêmes.

Elle facilite l'observation de la répartition des prix des appartements à Limoges et améliore l'interprétation des analyses exploratoires.


# 7. Analyse temporelle

## Nombre de transactions par année

![Transactions](reports/figures/transactions_par_annee.png)

---

## Prix moyen par année

![Prix par année](reports/figures/prix_moyen_par_annee.png)

---

## Prix moyen au m²

| Année | Transactions | Prix moyen | Prix moyen/m² |
|---------|---------:|---------:|---------:|
| 2021 | 4155 | 201 065 € | 5 529 €/m² |
| 2022 | 7272 | 212 754 € | 5 801 €/m² |
| 2023 | 5871 | 167 487 € | 4 113 €/m² |
| 2024 | 5919 | 642 241 € | 30 384 €/m² |
| 2025 | 7233 | 1 209 141 € | 23 206 €/m² |
| 2026 | 2610 | 150 374 € | 3 783 €/m² |

---

# 8. Analyse géographique

## Prix moyen par code postal

![Prix par code postal](reports/figures/prix_par_code_postal.png)

### Répartition

| Code postal | Pourcentage |
|------------|------------:|
| 87000 | 57.49 % |
| 87100 | 40.62 % |
| 87280 | 1.89 % |

### Interprétation

Le code postal 87280 est fortement sous-représenté.

Les conclusions concernant cette zone doivent être interprétées avec prudence.

---

# 9. Corrélation

## Matrice de corrélation

![Matrice de corrélation](reports/figures/correlation_matrix.png)

### Résultats

| Variable | Corrélation avec le prix |
|-----------|---------:|
| Surface terrain | 0.211 |
| Longitude | 0.104 |
| Surface bâtie | 0.078 |
| Nombre de pièces | 0.049 |
| Latitude | 0.038 |

### Interprétation

La corrélation linéaire est faible.

Aucune variable isolée ne permet d'expliquer correctement le prix.

Cette observation explique les faibles résultats de la régression linéaire.

---

# 10. Nuage de points et droite de régression

## Surface vs Log(Prix)

![Régression](reports/figures/regression_surface_logprix.png)

### Interprétation

Une tendance générale à l'augmentation du prix avec la surface est observable.

Cependant, une forte dispersion reste présente, preuve que d'autres variables influencent fortement les prix.

---

# 11. Analyse des valeurs aberrantes

## Boxplot des prix

![Boxplot prix](reports/figures/boxplot_prix.png)

## Boxplot des surfaces

![Boxplot surface](reports/figures/boxplot_surface.png)

### Interprétation

Des observations extrêmes sont visibles dans les deux variables.

Leur étude a permis de définir les seuils de nettoyage utilisés dans le projet.

---

# 12. Analyse des biais

## Biais géographique

Le modèle est limité à Limoges.

Il ne peut pas être directement utilisé dans d'autres villes.

---

## Biais de sélection

L'étude porte uniquement sur les appartements.

Les maisons sont exclues.

---

## Biais d'échantillonnage

Le code postal 87280 est peu représenté.

Les performances peuvent être moins fiables sur cette zone.

---

## Biais résiduels

Certaines variables importantes sont absentes :

- étage ;
- ascenseur ;
- état du logement ;
- proximité des commerces ;
- proximité des transports.

---

# 13. Benchmark des modèles

## Modèles testés

- Linear Regression
- Decision Tree
- Random Forest
- XGBoost
- LightGBM

---

## Résultats

| Modèle | MAE | RMSE | R² |
|---------|---------:|---------:|---------:|
| Linear Regression | 163 469 € | 238 037 € | 21.92 % |
| Decision Tree | 10 292 € | 35 018 € | 98.31 % |
| Random Forest | 12 367 € | 35 835 € | 98.23 % |
| XGBoost | 16 515 € | 34 463 € | 98.36 % |
| LightGBM | 36 438 € | 52 677 € | 96.18 % |

---

## Comparaison visuelle

![Benchmark Final](reports/figures/final_benchmark.png)

![Benchmark R²](reports/figures/benchmark_r2.png)

![Benchmark MAE](reports/figures/benchmark_mae.png)

---

# 14. Importance des variables

![Importance](reports/figures/feature_importance.png)

| Variable | Importance |
|-----------|---------:|
| Latitude | 47.82 % |
| Surface terrain | 33.60 % |
| Longitude | 17.60 % |
| Surface bâtie | 0.78 % |
| Nombre de pièces | 0.20 % |

### Interprétation

La localisation représente le principal facteur expliquant le prix des appartements à Limoges.

---

# 15. Explication des métriques

## MAE

Erreur absolue moyenne.

Représente l'erreur moyenne commise par le modèle.

---

## RMSE

Racine de l'erreur quadratique moyenne.

Pénalise davantage les grosses erreurs.

---

## R²

Coefficient de détermination.

- 0 : très mauvais modèle
- 1 : modèle parfait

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

Le projet a permis de développer un système de prédiction des prix des appartements à Limoges à partir des données DVF.

Après nettoyage, analyse, benchmark et interprétation, le modèle XGBoost a obtenu les meilleures performances.

Le système est capable d'expliquer plus de 98 % de la variation observée des prix immobiliers.

---

# 18. Perspectives

Améliorations possibles :

- ajout des données INSEE ;
- ajout des transports ;
- ajout des commerces ;
- ajout de l'énergie du logement ;
- ajout des informations de quartier ;
- extension du modèle à d'autres communes.