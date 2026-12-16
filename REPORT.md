# Estimation Immobilière des Appartements à Limoges

## 1. Contexte du projet

### Problématique

L'estimation du prix d'un appartement est un problème complexe car la valeur d'un bien dépend de nombreux facteurs :

- surface habitable ;
- nombre de pièces ;
- emplacement ;
- environnement géographique ;
- caractéristiques du logement.

L'objectif est de construire un système capable d'estimer automatiquement le prix d'un appartement à partir des données DVF.

---

## 2. Objectif

Développer un modèle de Machine Learning permettant de prédire le prix d'un appartement situé à Limoges.

Entrées :

- surface réelle bâtie ;
- nombre de pièces ;
- surface du terrain ;
- longitude ;
- latitude ;
- code postal.

Sortie :

- prix estimé.

---

# 3. Compréhension des données

## Source

Données DVF (Demandes de Valeurs Foncières).

Périmètre retenu :

- Commune de Limoges
- Appartements uniquement

---

## Taille du dataset brut

Dataset initial :

- 536 545 lignes
- 41 colonnes

---

# 4. Préparation des données

## Étapes réalisées

### 1. Filtrage géographique

Conservation uniquement :

- Commune = Limoges

---

### 2. Filtrage du type de bien

Conservation uniquement :

- Appartement

---

### 3. Gestion des valeurs manquantes

Suppression des lignes contenant :

- prix manquant ;
- surface manquante ;
- coordonnées manquantes.

---

### 4. Gestion des valeurs aberrantes

Suppression des :

- prix trop faibles ;
- prix anormalement élevés ;
- surfaces incohérentes.

---

## Impact du nettoyage

| Étape | Nombre de lignes |
|---------|---------:|
| Dataset brut | 536 545 |
| Limoges + Appartement | 32 733 |
| Après suppression des valeurs manquantes | 9 828 |
| Après suppression des valeurs aberrantes | 8 271 |

Dataset final :

- 8 271 appartements.

---

# 5. Audit qualité des données

## Résultats

| Indicateur | Valeur |
|------------|---------|
| Nombre de lignes | 8 271 |
| Nombre de colonnes | 8 |
| Valeurs manquantes | 0 % |
| Complétude | 100 % |
| Doublons détectés | 6 269 |

---

## Interprétation

Le dataset final présente une complétude de 100 %.

Aucune valeur manquante n'est présente dans les colonnes exploitées par les modèles.

---

# 6. Analyse Exploratoire (EDA)

## Population étudiée

Nombre d'appartements :

- 8 271

---

## Statistiques descriptives

| Indicateur | Valeur |
|------------|---------|
| Prix moyen | 380 002 € |
| Prix médian | 309 000 € |
| Prix minimum | 20 000 € |
| Prix maximum | 1 850 000 € |
| Surface moyenne | 42,91 m² |
| Nombre moyen de pièces | 1,87 |

---

## Interprétation

Le prix moyen est supérieur au prix médian.

Cela indique que certains biens très coûteux tirent la moyenne vers le haut.

La surface moyenne observée est relativement modeste, ce qui suggère une forte présence de petits appartements.

---

# 7. Prix au mètre carré

## Résultats

| Année | Transactions | Prix moyen | Prix moyen/m² |
|---------|---------:|---------:|---------:|
| 2021 | 4155 | 201 065 € | 5 529 €/m² |
| 2022 | 7272 | 212 754 € | 5 801 €/m² |
| 2023 | 5871 | 167 487 € | 4 113 €/m² |
| 2024 | 5919 | 642 241 € | 30 384 €/m² |
| 2025 | 7233 | 1 209 141 € | 23 206 €/m² |
| 2026 | 2610 | 150 374 € | 3 783 €/m² |

---

## Interprétation

Des variations importantes sont observées entre les années.

Certaines années présentent des prix au mètre carré particulièrement élevés, ce qui justifie l'analyse des valeurs extrêmes.

---

# 8. Analyse des biais

## Biais géographique

Le modèle est limité à Limoges.

Il ne peut pas être directement utilisé pour d'autres villes.

---

## Biais de sélection

L'étude porte uniquement sur les appartements.

Les maisons sont exclues.

---

## Biais d'échantillonnage

Répartition observée :

| Code postal | Pourcentage |
|------------|------------:|
| 87000 | 57,49 % |
| 87100 | 40,62 % |
| 87280 | 1,89 % |

Le code postal 87280 est fortement sous-représenté.

---

## Biais résiduels

Certaines variables importantes ne sont pas présentes :

- étage ;
- ascenseur ;
- état du logement ;
- proximité des transports ;
- proximité des commerces.

---

# 9. Corrélation

## Matrice de corrélation

Voir :

```text
reports/figures/correlation_matrix.png
```

### Résultats principaux

| Variable | Corrélation avec le prix |
|-----------|--------:|
| Surface terrain | 0.211 |
| Longitude | 0.104 |
| Surface bâtie | 0.078 |
| Nombre de pièces | 0.049 |
| Latitude | 0.038 |

---

## Interprétation

Aucune variable seule ne permet d'expliquer correctement le prix.

Cela justifie l'utilisation de modèles non linéaires.

---

# 10. Importance des variables

## Résultats

| Variable | Importance |
|-----------|---------:|
| Latitude | 47.82 % |
| Surface terrain | 33.60 % |
| Longitude | 17.60 % |
| Surface bâtie | 0.78 % |
| Nombre de pièces | 0.20 % |

---

## Interprétation

La localisation constitue le facteur le plus important pour prédire le prix des appartements à Limoges.

---

# 11. Benchmark des modèles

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

# 12. Explication des métriques

## MAE

Erreur absolue moyenne.

Elle représente l'erreur moyenne réalisée par le modèle.

---

## RMSE

Racine de l'erreur quadratique moyenne.

Cette métrique pénalise davantage les grosses erreurs.

---

## R²

Coefficient de détermination.

- 0 = très mauvais
- 1 = parfait

---

# 13. Modèle retenu

Le modèle retenu est :

## XGBoost

Résultats :

- MAE : 16 515 €
- RMSE : 34 463 €
- R² : 98.36 %

Le modèle explique plus de 98 % de la variation des prix des appartements à Limoges.

---

## Nuage de points avec droite de régression

Le nuage de points met en évidence la relation entre la surface habitable et le prix des appartements à Limoges.

Afin de limiter l'influence des valeurs extrêmes, une transformation logarithmique a été appliquée au prix.

La droite de régression montre une tendance générale à l'augmentation du prix lorsque la surface augmente.

# 14. Conclusion

Le projet a permis de construire un système d'estimation du prix des appartements à Limoges.

Après analyse, nettoyage et comparaison de plusieurs modèles de Machine Learning, XGBoost a été retenu comme meilleur modèle.

Les résultats obtenus démontrent qu'un modèle basé sur les arbres de décision permet de prédire efficacement le prix des appartements à partir des variables disponibles.

---

# 15. Perspectives

Améliorations possibles :

- ajout des données INSEE ;
- ajout des transports ;
- ajout de l'étage ;
- ajout de l'état du logement ;
- ajout d'indicateurs socio-économiques ;
- amélioration du périmètre géographique.