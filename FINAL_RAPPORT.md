# Projet Machine Learning
# Estimation du prix des appartements à Limoges

---

# 1. Introduction

## Contexte

L’immobilier est un secteur dans lequel l’estimation correcte d’un bien joue un rôle majeur pour les particuliers, les agences immobilières, les investisseurs et les collectivités.

Traditionnellement, cette estimation repose sur l’expérience des professionnels du secteur. Cependant, l’augmentation du volume de données ouvertes permet aujourd’hui d’utiliser des approches de Machine Learning afin de produire des estimations plus rapides et plus objectives.

Dans ce projet, nous utilisons les données DVF (Demandes de Valeurs Foncières) afin de construire un système capable de prédire automatiquement le prix d’un appartement situé à Limoges.

Le projet suit une démarche inspirée de CRISP-DM et applique les concepts étudiés dans le module PDD :

- qualité des données ;
- détection des biais ;
- nettoyage ;
- analyse exploratoire ;
- modélisation ;
- aide à la décision.

---

# 2. Évolution du projet

Au départ, le projet était construit sur un jeu de données beaucoup plus large contenant plusieurs communes et plusieurs types de biens.

Au fil des échanges avec l’enseignante, plusieurs améliorations ont été demandées afin de rendre l’analyse plus pertinente.

## Modifications demandées

### 1. Changement du périmètre géographique

Au départ nous travaillions sur l’ensemble de la Haute-Vienne.

Après vérification du contenu du dataset, nous avons constaté la présence de nombreuses communes :

- Limoges ;
- Panazol ;
- Couzeix ;
- Isle ;
- Feytiat ;
- Saint-Junien ;
- etc.

L’enseignante a demandé de concentrer l’étude uniquement sur :

```text
Limoges
```

Cette modification permet d’éviter un biais géographique important.

---

### 2. Restriction aux appartements

Le dataset contenait :

- maisons ;
- appartements.

L’enseignante a demandé de travailler uniquement sur :

```text
Appartement
```

Le modèle développé est donc spécialisé dans l’estimation du prix des appartements à Limoges.

---

### 3. Ajout d’analyses exploratoires

Afin de mieux comprendre le jeu de données, plusieurs analyses ont été ajoutées :

- histogrammes ;
- boxplots ;
- matrice de corrélation ;
- prix moyen au m² ;
- analyse géographique ;
- transformation logarithmique du prix.

---

### 4. Ajout d’un benchmark complet

Le modèle final ne repose pas sur un seul algorithme.

Plusieurs méthodes ont été comparées :

- Régression Linéaire ;
- Decision Tree ;
- Random Forest ;
- XGBoost ;
- LightGBM.

Cette comparaison permet de retenir objectivement le meilleur modèle.

---

# 3. Objectif métier

Le problème étudié consiste à répondre à la question suivante :

> Peut-on prédire automatiquement le prix d’un appartement à Limoges à partir de ses caractéristiques et de sa localisation ?

Les variables utilisées sont :

- surface habitable ;
- nombre de pièces ;
- surface du terrain ;
- code postal ;
- longitude ;
- latitude.

La variable cible est :

```text
valeur_fonciere
```

qui correspond au prix réel observé lors de la transaction immobilière.

---

# 4. Source des données

## Données utilisées

Source :

```text
DVF
Demandes de Valeurs Foncières
```

Les données DVF recensent les transactions immobilières enregistrées en France.

---

## Périmètre retenu

Suite aux consignes de l’enseignante :

```text
Commune :
Limoges

Type de bien :
Appartement
```

---

## Taille du dataset brut

| Indicateur | Valeur |
|------------|---------|
| Nombre de lignes | 536 545 |
| Nombre de colonnes | 41 |

Ce jeu de données constitue la version brute utilisée avant nettoyage.

---

# 5. Préparation des données

## Objectif

Avant toute modélisation, les données doivent être nettoyées afin de garantir la fiabilité des résultats.

---

## Étape 1 — Filtrage géographique

Conservation uniquement des transactions réalisées sur la commune :

```text
Limoges
```

Cette étape permet d’éviter les biais liés aux autres communes du département.

---

## Étape 2 — Filtrage du type de bien

Conservation uniquement :

```text
Appartement
```

Les maisons sont exclues.

---

## Étape 3 — Suppression des valeurs manquantes

Les lignes contenant des informations critiques manquantes ont été supprimées :

- prix ;
- surface ;
- coordonnées géographiques.

---

## Étape 4 — Suppression des valeurs aberrantes

Les valeurs incohérentes ont été filtrées :

- prix irréalistes ;
- surfaces incohérentes ;
- observations atypiques.

---

## Impact du nettoyage

| Étape | Nombre de lignes |
|---------|---------:|
| Dataset brut | 536 545 |
| Limoges + Appartement | 32 733 |
| Après suppression des valeurs manquantes | 9 828 |
| Après suppression des valeurs aberrantes | 8 271 |

Dataset final :

```text
8271 appartements
```

---

# 6. Audit qualité des données

Dans le cadre du module PDD, une analyse de qualité a été réalisée.

## Résultats

| Indicateur | Valeur |
|-----------|--------:|
| Nombre de lignes | 8 271 |
| Nombre de colonnes | 8 |
| Valeurs manquantes | 0 % |
| Taux de complétude | 100 % |
| Doublons détectés | 6 269 |

---

## Interprétation

Après nettoyage, les variables exploitées par les modèles présentent un taux de complétude de 100 %.

Aucune valeur manquante n’est présente dans les colonnes utilisées.

Le dataset est donc exploitable pour les phases d’analyse et de modélisation.

Les doublons détectés devront être interprétés avec prudence car ils peuvent provenir de la structure même des données DVF.

---

# 7. Statistiques descriptives

## Résultats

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

Les appartements étudiés présentent une surface relativement faible, proche de :

```text
43 m²
```

La différence entre :

```text
Prix moyen
=
380 002 €
```

et

```text
Prix médian
=
309 000 €
```

indique la présence de biens particulièrement coûteux qui augmentent la moyenne générale.

---

# 8. Analyse exploratoire des données

## Distribution des prix

Image :

```text
reports/figures/prix_limoges.png
```

### Description

Ce graphique représente la répartition des prix des appartements à Limoges après nettoyage.

### Observations

La majorité des appartements se situe entre :

- 150 000 €
- 500 000 €

On observe également quelques appartements de très grande valeur.

### Interprétation

La distribution n’est pas symétrique.

Quelques biens particulièrement coûteux influencent fortement les statistiques globales.

### Décision

Pour mieux comprendre cette distribution, une transformation logarithmique a été ajoutée.

# 8. Analyse exploratoire des données (suite)

## Distribution des surfaces

Image :

```text
reports/figures/surface_limoges.png
```

### Description

Ce graphique représente la distribution des surfaces des appartements retenus après nettoyage du dataset.

L'axe horizontal représente la surface réelle bâtie en mètres carrés.

L'axe vertical représente le nombre d'appartements observés.

### Observations

La majorité des appartements possède une surface relativement faible.

La distribution est concentrée principalement entre :

- 20 m² ;
- 60 m².

Quelques logements présentent néanmoins des surfaces beaucoup plus importantes.

### Interprétation

La surface moyenne du dataset est :

```text
42.91 m²
```

Le marché étudié est donc majoritairement composé de :

- studios ;
- T1 ;
- T2 ;
- petits T3.

Cette répartition est cohérente avec le marché des appartements urbains.

### Décision

Les très grandes surfaces restent minoritaires mais peuvent influencer les modèles.

Une analyse spécifique des valeurs extrêmes a donc été réalisée à l'aide des boxplots.

---

## Distribution logarithmique des prix

Image :

```text
reports/figures/log_prix_limoges.png
```

### Description

Une transformation logarithmique a été appliquée à la variable :

```text
valeur_fonciere
```

afin de mieux visualiser la répartition des prix.

Formule utilisée :

```python
log_prix = np.log1p(valeur_fonciere)
```

### Pourquoi cette transformation ?

Les prix immobiliers présentent une très forte dispersion :

- prix minimum : 20 000 €
- prix maximum : 1 850 000 €

La visualisation classique est donc déformée par quelques biens très coûteux.

### Observations

Après transformation logarithmique :

- la distribution devient plus équilibrée ;
- les valeurs extrêmes ont moins d'influence ;
- la structure générale du marché apparaît plus clairement.

### Interprétation

Cette visualisation confirme que la majorité des appartements appartient à une même gamme de prix.

Les biens extrêmement coûteux apparaissent désormais comme des cas particuliers et non comme des éléments dominants.

### Décision

Les analyses de régression ont été complétées par des visualisations utilisant la transformation logarithmique afin d'obtenir une interprétation plus robuste.

---

# 9. Analyse temporelle

## Prix moyen des appartements à Limoges par année

Image :

```text
reports/figures/prix_moyen_par_annee_limoges.png
```

### Description

Ce graphique représente l'évolution du prix moyen des appartements à Limoges en fonction de l'année de transaction.

### Résultats

| Année | Prix moyen |
|---------|---------:|
| 2021 | 201 065 € |
| 2022 | 212 754 € |
| 2023 | 167 487 € |
| 2024 | 642 241 € |
| 2025 | 1 209 141 € |
| 2026 | 150 374 € |

### Observations

Les années :

```text
2024
2025
```

présentent des prix moyens exceptionnellement élevés.

### Interprétation

Une première lecture pourrait laisser penser que le marché immobilier de Limoges a fortement augmenté.

Cependant cette conclusion serait erronée.

Les analyses suivantes montrent que quelques transactions très atypiques influencent fortement ces moyennes.

### Décision

Afin d'éviter toute mauvaise interprétation, l'étude a été complétée par :

- l'analyse du prix au m² ;
- des boxplots ;
- une analyse des valeurs aberrantes.

---

## Prix au m² par année

Image :

```text
reports/figures/boxplot_prix_m2_par_annee.png
```

### Description

Le graphique représente la distribution du prix au m² pour chaque année.

Chaque boîte représente :

- le premier quartile ;
- la médiane ;
- le troisième quartile.

Les points situés à l'extérieur correspondent à des valeurs atypiques.

### Observations

Les années :

```text
2024
2025
```

présentent un nombre important de valeurs extrêmes.

On observe plusieurs transactions dépassant largement les valeurs observées les autres années.

### Interprétation

Les prix moyens très élevés observés précédemment ne traduisent pas une évolution générale du marché.

Ils sont principalement dus à quelques transactions exceptionnelles.

### Décision

Les boxplots ont permis de justifier l'analyse des valeurs extrêmes et la prudence nécessaire lors de l'interprétation des prix moyens annuels.

---

# 10. Analyse géographique

## Prix moyen par code postal

Image :

```text
reports/figures/prix_par_code_postal.png
```

### Description

Ce graphique compare le prix moyen des appartements entre les différents codes postaux de Limoges.

### Répartition du dataset

| Code postal | Pourcentage |
|------------|------------:|
| 87000 | 57.49 % |
| 87100 | 40.62 % |
| 87280 | 1.89 % |

### Observations

Le code postal :

```text
87280
```

présente un prix moyen très supérieur aux autres zones.

Le code postal :

```text
87100
```

présente les prix moyens les plus faibles.

### Interprétation

La localisation influence fortement les prix.

Cependant le code postal 87280 représente moins de 2 % des observations.

Les conclusions associées à cette zone doivent donc être interprétées avec prudence.

### Décision

Cette différence de représentation est identifiée comme un biais d'échantillonnage et devra être mentionnée dans les limites du modèle.

# 10. Corrélation et relations entre les variables

## Matrice de corrélation

Image :

```text
reports/figures/correlation_matrix.png
```

### Description

La matrice de corrélation permet de mesurer l’intensité des relations linéaires entre les différentes variables du jeu de données.

Les coefficients varient entre :

- -1 : corrélation négative forte ;
- 0 : absence de corrélation ;
- +1 : corrélation positive forte.

### Résultats

| Variable | Corrélation avec le prix |
|-----------|--------:|
| surface_terrain | 0.211 |
| longitude | 0.104 |
| surface_reelle_bati | 0.078 |
| nombre_pieces_principales | 0.049 |
| latitude | 0.038 |

### Observations

Les corrélations observées restent relativement faibles.

La corrélation la plus forte obtenue concerne :

```text
surface_terrain
```

avec une valeur proche de :

```text
0.21
```

On observe également une corrélation très importante entre :

```text
surface_reelle_bati
```

et

```text
nombre_pieces_principales
```

avec une valeur proche de :

```text
0.84
```

### Interprétation

Aucune variable isolée n'explique correctement le prix d’un appartement.

Cette observation explique les performances relativement faibles du modèle de Régression Linéaire.

Les modèles non linéaires tels que :

- Decision Tree ;
- Random Forest ;
- XGBoost ;

sont capables de combiner plusieurs variables simultanément et obtiennent donc de meilleurs résultats.

### Décision

La corrélation confirme la pertinence d’utiliser des modèles basés sur les arbres plutôt qu’une simple régression linéaire.

---

# 11. Relation entre la surface et le prix

## Nuage de points avec droite de régression

Image :

```text
reports/figures/regression_surface_logprix.png
```

### Description

Le graphique représente :

- en abscisse : la surface habitable des appartements ;
- en ordonnée : le logarithme du prix.

La droite rouge correspond à une régression linéaire.

### Observations

Une tendance positive est visible :

plus la surface augmente, plus le prix augmente.

Cependant une forte dispersion des points est observée.

Des appartements de même surface possèdent parfois des prix très différents.

### Interprétation

La surface influence le prix mais ne suffit pas à l’expliquer seule.

La dispersion observée met en évidence l’importance :

- de la localisation ;
- du quartier ;
- du code postal ;
- d’autres variables absentes du dataset.

### Décision

Cette observation justifie l’utilisation de modèles plus complexes capables de capturer les interactions entre plusieurs variables.

---

# 12. Analyse des valeurs aberrantes

## Boxplot des prix

Image :

```text
reports/figures/boxplot_prix.png
```

### Description

Le boxplot des prix permet d’identifier :

- la médiane ;
- les quartiles ;
- les valeurs extrêmes.

### Observations

La majorité des appartements se concentre dans une zone relativement compacte.

On observe cependant plusieurs biens dont le prix dépasse largement le reste du marché.

Certaines transactions s’approchent de :

```text
1 850 000 €
```

### Interprétation

Ces valeurs atypiques influencent fortement la moyenne.

Sans traitement des outliers, les analyses statistiques seraient biaisées.

### Décision

Des règles métier ont été appliquées afin de limiter l'influence des valeurs les plus extrêmes.

---

## Boxplot des surfaces

Image :

```text
reports/figures/boxplot_surface.png
```

### Description

Le boxplot représente la distribution des surfaces habitables.

### Observations

La majorité des appartements possède des surfaces modérées.

Quelques appartements présentent néanmoins des surfaces très élevées.

### Interprétation

Ces observations atypiques sont cohérentes avec la présence de logements de standing ou exceptionnels.

### Décision

Les surfaces extrêmes ont été prises en compte dans le processus de nettoyage afin de limiter leur influence.

---

## Prix au m² par année

Image :

```text
reports/figures/boxplot_prix_m2_par_annee.png
```

### Description

Le boxplot présente la distribution annuelle du prix au mètre carré.

### Observations

Les années :

- 2024
- 2025

présentent un nombre important de valeurs extrêmes.

On observe plusieurs transactions largement supérieures aux années précédentes.

### Interprétation

Les prix moyens observés sur ces années sont fortement influencés par quelques biens atypiques.

L'analyse du prix moyen seule pourrait conduire à des conclusions erronées.

### Décision

L'interprétation des évolutions temporelles est systématiquement accompagnée d'une analyse de dispersion.

---

# 13. Analyse des biais

## Biais géographique

L’étude porte exclusivement sur :

```text
Limoges
```

### Conséquence

Le modèle ne peut pas être appliqué directement à :

- Paris ;
- Lyon ;
- Bordeaux ;
- ou d’autres villes.

Les conclusions restent spécifiques au marché immobilier de Limoges.

---

## Biais de sélection

Le projet est limité :

```text
Appartement uniquement
```

Les maisons sont exclues.

### Conséquence

Le modèle ne peut pas être utilisé pour estimer le prix des maisons.

---

## Biais d’échantillonnage

Répartition observée :

| Code postal | Pourcentage |
|------------|------------:|
| 87000 | 57.49 % |
| 87100 | 40.62 % |
| 87280 | 1.89 % |

### Interprétation

Le code postal :

```text
87280
```

est fortement sous-représenté.

Les prédictions réalisées sur cette zone sont donc potentiellement moins fiables.

---

## Biais résiduels

Certaines variables importantes sont absentes du dataset :

- étage ;
- ascenseur ;
- état du logement ;
- proximité des commerces ;
- proximité des transports ;
- performance énergétique.

### Conséquence

Une partie de la variation des prix ne peut pas être expliquée par le modèle.

---

# 14. Importance des variables

Image :

```text
reports/figures/feature_importance.png
```

### Description

Ce graphique représente l’importance de chaque variable dans le modèle Decision Tree.

### Résultats

| Variable | Importance |
|-----------|---------:|
| Latitude | 47.82 % |
| Surface terrain | 33.60 % |
| Longitude | 17.60 % |
| Surface bâtie | 0.78 % |
| Nombre de pièces | 0.20 % |

### Observations

La latitude représente près de la moitié de l’information utilisée par le modèle.

La localisation apparaît donc comme le facteur dominant.

### Interprétation

L'emplacement influence davantage le prix qu’une simple augmentation de surface.

Cette observation est cohérente avec le fonctionnement réel du marché immobilier.

### Décision

Les variables géographiques doivent être conservées dans tous les modèles futurs.

# 15. Benchmark des modèles

L’une des demandes principales de l’enseignante était de ne pas se limiter à un seul modèle mais de comparer plusieurs algorithmes afin de sélectionner objectivement le plus performant.

Pour répondre à cette exigence, cinq modèles ont été entraînés et évalués sur le même jeu de données :

- Régression Linéaire
- Decision Tree
- Random Forest
- XGBoost
- LightGBM

L’évaluation a été réalisée sur les mêmes données de test afin de garantir une comparaison équitable.

---

## Résultats du benchmark

| Modèle | MAE | RMSE | R² |
|---------|---------:|---------:|---------:|
| Linear Regression | 163 469 € | 238 037 € | 21.92 % |
| Decision Tree | 10 292 € | 35 018 € | 98.31 % |
| Random Forest | 12 367 € | 35 835 € | 98.23 % |
| XGBoost | 16 515 € | 34 463 € | 98.36 % |
| LightGBM | 36 438 € | 52 677 € | 96.18 % |

---

# 16. Analyse de la performance (R²)

Image :

```text
reports/figures/benchmark_r2.png
```

## Description

Le graphique compare les performances globales de chaque modèle à l’aide du coefficient de détermination :

```text
R²
```

Cette métrique mesure la capacité du modèle à expliquer la variation des prix immobiliers.

Valeurs possibles :

- 0 % → modèle très faible ;
- 100 % → modèle parfait.

---

## Observations

La régression linéaire obtient :

```text
21.92 %
```

ce qui constitue un résultat relativement faible.

Les modèles basés sur les arbres obtiennent tous des performances supérieures à :

```text
96 %
```

Les meilleurs résultats sont :

```text
XGBoost : 98.36 %

Decision Tree : 98.31 %

Random Forest : 98.23 %
```

---

## Interprétation

Ces résultats montrent que la relation entre les variables et le prix des appartements à Limoges est fortement non linéaire.

La régression linéaire est incapable de capturer correctement cette complexité.

À l’inverse, les modèles basés sur les arbres de décision sont beaucoup plus performants.

---

## Décision

Les modèles utilisant des arbres sont retenus pour la suite de l’étude.

La régression linéaire est conservée uniquement comme modèle de référence.

---

# 17. Analyse de l'erreur moyenne (MAE)

Image :

```text
reports/figures/benchmark_mae.png
```

## Description

Le MAE (Mean Absolute Error) représente l'erreur moyenne commise par le modèle.

Il s'agit de la différence moyenne entre :

- le prix réel ;
- le prix prédit.

---

## Observations

Les résultats obtenus sont :

| Modèle | MAE |
|---------|---------:|
| Linear Regression | 163 469 € |
| Decision Tree | 10 292 € |
| Random Forest | 12 367 € |
| XGBoost | 16 515 € |
| LightGBM | 36 438 € |

---

## Interprétation

La régression linéaire commet une erreur moyenne extrêmement importante.

À l'inverse :

```text
Decision Tree
```

présente l’erreur moyenne la plus faible.

Cela signifie que, sur un appartement typique de Limoges, le modèle se trompe en moyenne d’environ :

```text
10 292 €
```

ce qui reste relativement faible par rapport au prix moyen du marché.

---

## Décision

Les modèles Decision Tree, Random Forest et XGBoost présentent tous des performances suffisantes pour être envisagés comme modèles finaux.

---

# 18. Benchmark final

Image :

```text
reports/figures/final_benchmark.png
```

## Description

Ce graphique synthétise l’ensemble des résultats obtenus.

Il permet de comparer rapidement les modèles selon leur capacité à prédire correctement le prix des appartements.

---

## Observations

Trois modèles présentent des performances très proches :

- Decision Tree ;
- Random Forest ;
- XGBoost.

Cependant :

```text
XGBoost
```

obtient le meilleur coefficient de détermination.

---

## Interprétation

Le benchmark montre que plusieurs modèles sont capables de produire d’excellents résultats.

Toutefois :

```text
XGBoost
```

offre le meilleur compromis entre précision et capacité de généralisation.

---

## Décision

Le modèle retenu pour le projet est :

```text
XGBoost
```

---

# 19. Analyse des résidus

Image :

```text
reports/figures/residuals_plot.png
```

## Description

Le graphique des résidus représente les erreurs commises lors de la prédiction.

Un résidu correspond à :

```text
Prix réel
-
Prix prédit
```

---

## Observations

La majorité des erreurs se concentre autour de :

```text
0 €
```

Quelques erreurs importantes subsistent néanmoins sur certains biens atypiques.

---

## Interprétation

Le modèle ne présente pas de biais systématique de surévaluation ou de sous-évaluation.

Les erreurs observées sont réparties de manière relativement équilibrée autour de zéro.

Cette distribution indique un comportement globalement stable du modèle.

---

## Décision

Les performances observées confirment la fiabilité du modèle retenu pour l'estimation des appartements à Limoges.

---

# 20. Explication des métriques

## MAE

### Définition

Mean Absolute Error.

Mesure l'erreur moyenne absolue commise par le modèle.

### Exemple

Prix réel :

```text
250 000 €
```

Prix prédit :

```text
260 000 €
```

Erreur :

```text
10 000 €
```

Le MAE représente la moyenne de ces erreurs.

Plus il est faible, meilleur est le modèle.

---

## RMSE

### Définition

Root Mean Squared Error.

Mesure l'erreur moyenne en pénalisant davantage les grosses erreurs.

### Intérêt

Cette métrique détecte les situations dans lesquelles le modèle réalise parfois des erreurs très importantes.

Plus le RMSE est faible, meilleur est le modèle.

---

## R²

### Définition

Coefficient de détermination.

Mesure la proportion de la variation des prix expliquée par le modèle.

### Valeurs

- 0 % → très mauvais modèle ;
- 100 % → modèle parfait.

Le modèle XGBoost obtient :

```text
98.36 %
```

ce qui signifie qu'il explique près de 98 % des variations observées dans les prix des appartements.

---

# 21. Modèle retenu

À l’issue du benchmark, le modèle retenu est :

# XGBoost

Résultats :

- MAE : 16 515 €
- RMSE : 34 463 €
- R² : 98.36 %

### Pourquoi ce choix ?

Le modèle obtient :

- le meilleur R² ;
- un RMSE très faible ;
- une excellente capacité à modéliser les relations complexes entre les variables.

---

# 22. Conclusion générale

L'objectif de ce projet était de construire un système de prédiction capable d'estimer automatiquement le prix des appartements à Limoges.

Le projet a suivi l'ensemble des étapes classiques d'un projet de Data Science :

- compréhension du besoin ;
- préparation des données ;
- audit qualité ;
- analyse exploratoire ;
- étude des biais ;
- modélisation ;
- benchmark.

Le nettoyage des données a permis de construire un dataset final fiable composé de :

```text
8271 appartements
```

Les analyses exploratoires ont mis en évidence :

- l'importance de la localisation ;
- la présence de valeurs extrêmes ;
- la forte influence de certains secteurs géographiques.

Le benchmark a démontré la supériorité des modèles basés sur les arbres par rapport à la régression linéaire.

Le modèle final retenu est :

```text
XGBoost
```

avec :

```text
R² = 98.36 %
```

Le système est donc capable de prédire le prix des appartements à Limoges avec un très haut niveau de précision.

---

# 23. Perspectives

Plusieurs axes d'amélioration sont possibles :

- ajout de données INSEE ;
- ajout des transports ;
- ajout des commerces ;
- ajout des établissements scolaires ;
- ajout des données énergétiques ;
- extension à d'autres communes ;
- déploiement sous forme d'application web ;
- mise en place d'un système de réentraînement automatique du modèle.

Ces améliorations permettront de renforcer la précision et la robustesse du système de prédiction.

# Vérification du surapprentissage

reports/figures/train_vs_test.png

## Interprétation

Les performances obtenues sur les jeux d'entraînement et de test sont très proches.

| Modèle | R² Train | R² Test |
|---------|---------:|---------:|
| Decision Tree | 99.11 % | 98.31 % |
| XGBoost | 98.99 % | 98.36 % |

L'écart observé reste inférieur à 1 %.

Ces résultats montrent que les modèles généralisent correctement et ne présentent pas de surapprentissage significatif.

Important :

Le prix au m² a été utilisé uniquement comme indicateur d'analyse.

Les modèles de Machine Learning ont été entraînés pour prédire la variable :

valeur_fonciere

c'est-à-dire le prix réel de vente du bien immobilier.