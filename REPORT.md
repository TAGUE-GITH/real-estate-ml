# Projet Machine Learning - Estimation Immobilière

## 1. Business Understanding

Objectif :

Développer un modèle capable d'estimer le prix d'un bien immobilier à partir des données DVF.

Zone étudiée :

- Seine-et-Marne (77)

Type de biens :

- Appartement
- Maison

---

## 2. Data Understanding

Dataset DVF :

- 1 086 096 lignes
- 41 colonnes

Transactions par année :

| Année | Nombre de transactions |
|---------|---------|
| 2021 | 154 536 |
| 2022 | 253 848 |
| 2023 | 201 525 |
| 2024 | 188 094 |
| 2025 | 193 218 |
| 2026 | 86 697 |

Prix moyen par année :

| Année | Prix moyen |
|---------|---------|
| 2021 | 796 214 € |
| 2022 | 869 711 € |
| 2023 | 1 111 876 € |
| 2024 | 1 241 597 € |
| 2025 | 896 305 € |
| 2026 | 691 947 € |

---

## 3. Data Preparation

Actions réalisées :

- Filtrage des ventes
- Conservation des maisons et appartements
- Suppression des valeurs manquantes
- Suppression des valeurs aberrantes
- Conversion des données numériques

Dataset final :

- 213 663 lignes
- 8 colonnes

---

# 4. Modelling

## Régression Linéaire V1

Résultats :

- MAE : 871 071 €
- RMSE : 2 935 026 €
- R² : 0.1571

### Interprétation

Ce premier modèle utilise uniquement les variables numériques.

Le MAE de 871 071 € indique que le modèle se trompe en moyenne de plus de 870 000 € sur l'estimation d'un bien immobilier.

Le coefficient R² de 0.1571 signifie que le modèle n'explique qu'environ 15,71 % de la variation des prix immobiliers.

Les performances sont insuffisantes pour une utilisation réaliste.

---

## Régression Linéaire V2

Résultats :

- MAE : 861 450 €
- RMSE : 2 563 481 €
- R² : 0.3570

### Interprétation

Cette seconde version intègre les variables :

- type_local
- code_postal

Les résultats sont meilleurs.

Le R² passe de 0.1571 à 0.3570.

Cette amélioration montre que le type du bien et sa localisation ont une influence importante sur le prix immobilier.

Cependant, les performances restent limitées.

---

## Random Forest

Résultats :

- MAE : 31 201 €
- RMSE : 325 107 €
- R² : 0.9897

### Interprétation

Le Random Forest produit des résultats très supérieurs à ceux de la régression linéaire.

Le MAE de 31 201 € signifie que le modèle se trompe en moyenne d'environ 31 201 €.

Le coefficient R² de 0.9897 indique que le modèle explique près de 99 % de la variation des prix immobiliers.

Ce résultat montre que la relation entre les caractéristiques d'un bien immobilier et son prix est fortement non linéaire.

Le modèle Random Forest est donc retenu comme modèle final du projet.

---

# 5. Signification des métriques

## MAE (Mean Absolute Error)

Le MAE représente l'erreur moyenne absolue entre le prix réel et le prix prédit.

Exemple :

Prix réel :

300 000 €

Prix prédit :

330 000 €

Erreur :

30 000 €

Plus le MAE est faible, plus le modèle est précis.

---

## RMSE (Root Mean Squared Error)

Le RMSE mesure également l'erreur de prédiction mais pénalise davantage les grosses erreurs.

Cette métrique est utile pour détecter les situations où le modèle commet parfois des erreurs très importantes.

Plus le RMSE est faible, meilleur est le modèle.

---

## R² (Coefficient de détermination)

Le coefficient R² mesure la qualité globale du modèle.

Valeurs possibles :

- 0 : très mauvais modèle
- 1 : modèle parfait

Interprétation :

- R² = 0.15 → modèle faible
- R² = 0.35 → modèle moyen
- R² = 0.99 → excellent modèle

Dans notre projet :

R² = 0.9897

Le modèle explique donc environ 98,97 % de la variation observée des prix immobiliers.

## Benchmark des modèles

Trois modèles ont été comparés :

- Régression Linéaire
- Decision Tree
- Random Forest

Les résultats montrent que la Régression Linéaire obtient des performances nettement inférieures aux méthodes basées sur les arbres.

Le meilleur score est obtenu par le Decision Tree :

- MAE : 16 861 €
- RMSE : 305 534 €
- R² : 0.9909

Le Random Forest présente également d'excellentes performances :

- MAE : 31 201 €
- RMSE : 325 107 €
- R² : 0.9897

Les graphiques de benchmark permettent de visualiser clairement cette différence de performance.

## Taux de performance des modèles

Le coefficient R² a été converti en pourcentage afin de faciliter l'interprétation.

| Modèle | Pourcentage de performance |
|----------|----------|
| Linear Regression | 35.70 % |
| Decision Tree | 99.09 % |
| Random Forest | 98.97 % |

Le Decision Tree et le Random Forest expliquent presque 99 % de la variation des prix immobiliers alors que la régression linéaire n'explique qu'environ 36 % de cette variation.

# 1.1 Solution proposée

## Problème

L'estimation du prix d'un bien immobilier est complexe car elle dépend de plusieurs facteurs :

- surface habitable ;
- nombre de pièces ;
- surface du terrain ;
- localisation géographique ;
- type de bien.

Une estimation manuelle peut être imprécise et nécessite souvent l'intervention d'experts.

## Solution

La solution proposée consiste à développer un système de prédiction du prix immobilier basé sur les données DVF (Demandes de Valeurs Foncières).

Le système suit les étapes suivantes :

```text
DVF
 ↓
Prétraitement
 ↓
Nettoyage des données
 ↓
Analyse exploratoire (EDA)
 ↓
Entraînement des modèles
 ↓
Benchmark
 ↓
Sélection du meilleur modèle
 ↓
Prédiction du prix immobilier
```

## Modèles étudiés

Trois modèles ont été comparés :

- Régression Linéaire
- Decision Tree Regressor
- Random Forest Regressor

## Modèle retenu

À l'issue du benchmark, le modèle retenu est :

```text
Decision Tree Regressor
```

Résultats obtenus :

- MAE : 16 861 €
- RMSE : 305 535 €
- R² : 99.09 %

## Apport de la solution

Cette solution permet :

- d'estimer automatiquement le prix d'un bien immobilier ;
- d'exploiter les données DVF des cinq dernières années ;
- d'obtenir une précision élevée ;
- d'aider à la prise de décision dans le domaine immobilier.

## Conclusion

La solution développée répond à l'objectif du projet en proposant un moteur de prédiction capable d'estimer le prix d'un bien immobilier avec un très haut niveau de précision.

![Nom du graphique](reports/figures/correlation_matrix.png)

## Matrice de corrélation

La matrice de corrélation permet d'identifier les variables les plus liées au prix immobilier.

![Matrice de corrélation](reports/figures/correlation_matrix.png)

## Distribution des prix

![Distribution des prix](reports/figures/prix_distribution.png)

## Distribution des surfaces

![Distribution des surfaces](reports/figures/surface_distribution.png)

## Transactions par année

![Transactions par année](reports/figures/transactions_par_annee.png)

## Prix moyen par année

![Prix moyen par année](reports/figures/prix_moyen_par_annee.png)

## Benchmark des modèles

![Benchmark R2](reports/figures/benchmark_r2.png)

## Benchmark MAE

![Benchmark MAE](reports/figures/benchmark_mae.png)

## Relation entre la surface et le prix

Le nuage de points met en évidence la relation entre la surface réelle bâtie et la valeur foncière.

La droite de régression montre une tendance générale à l’augmentation du prix lorsque la surface augmente.

Toutefois, la dispersion importante des points indique que d’autres variables influencent fortement le prix immobilier, notamment la localisation et le type de bien.

![Régression Surface Prix](reports/figures/regression_surface_prix.png)

Analyse :

Le nuage de points montre que la relation entre la surface habitable et le prix n'est pas purement linéaire.

La présence de valeurs extrêmes influence fortement la droite de régression.

Cette observation explique en partie les faibles performances de la régression linéaire et justifie l'utilisation de modèles plus complexes tels que Decision Tree et Random Forest.

# Analyse logarithmique des prix

## Pourquoi utiliser log(prix) ?

Les prix immobiliers présentent souvent une forte dispersion.

Par exemple :

- Appartement à 80 000 €
- Appartement à 250 000 €
- Appartement à 1 500 000 €

La présence de biens très chers rend les graphiques difficiles à interpréter.

Pour réduire l'influence de ces valeurs extrêmes, une transformation logarithmique a été appliquée :

```python
log_prix = np.log1p(valeur_fonciere)
```

---

## Distribution de log(prix)

![Distribution du log(prix)](reports/figures/log_prix_distribution.png)

### Interprétation

La distribution des prix transformés est plus équilibrée et plus facilement exploitable que la distribution des prix bruts.

Cette transformation permet de mieux observer la répartition générale des appartements et réduit l'effet des valeurs extrêmes.

---

## Relation entre la surface et le log(prix)

![Surface vs log(prix)](reports/figures/surface_vs_log_prix.png)

### Interprétation

Le nuage de points met en évidence la relation entre la surface habitable des appartements et leur prix transformé.

La droite de régression montre une tendance générale à l'augmentation du prix lorsque la surface augmente.

Toutefois, la dispersion des points indique que d'autres variables influencent également la valeur d'un appartement, notamment :

- le code postal ;
- la localisation géographique ;
- l'environnement du bien.

Cette observation explique pourquoi les modèles basés sur les arbres de décision obtiennent de meilleures performances que la régression linéaire.