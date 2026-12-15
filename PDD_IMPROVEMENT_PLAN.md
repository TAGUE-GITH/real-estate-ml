# Plan d'amélioration du projet
## Alignement avec le cours PDD (Processus Décisionnels et Données)

## Contexte

Après avoir étudié le support de cours RNCP39765 - Qualité, biais et nettoyage, nous avons comparé les exigences du cours avec l'état actuel de notre projet d'estimation immobilière.

Le projet est déjà avancé sur les aspects Machine Learning, mais plusieurs éléments du cours PDD doivent être ajoutés afin de renforcer la qualité de l'analyse et la justification des décisions prises.

---

# État actuel du projet

## Réalisé

### Business Understanding

Objectif :

Prévoir automatiquement le prix d'un appartement à partir des données DVF.

---

### Data Understanding

Réalisé :

- chargement du dataset DVF ;
- analyse des colonnes ;
- analyse des années ;
- statistiques descriptives ;
- visualisations ;
- matrice de corrélation.

---

### Data Preparation

Réalisé :

- filtrage des appartements ;
- conversion des types ;
- suppression des valeurs manquantes ;
- suppression des valeurs aberrantes ;
- création du dataset nettoyé.

Dataset final :

- 213 663 observations ;
- 8 variables principales.

---

### Modelling

Modèles testés :

- Régression Linéaire
- Decision Tree
- Random Forest

---

### Benchmark

Résultats :

| Modèle | MAE | RMSE | R² |
|----------|----------:|----------:|----------:|
| Linear Regression | 861 450 € | 2 563 481 € | 35.70 % |
| Decision Tree | 16 861 € | 305 534 € | 99.09 % |
| Random Forest | 31 201 € | 325 107 € | 98.97 % |

Le modèle retenu actuellement est le Decision Tree.

---

# Écart entre le projet et le cours PDD

Le support de cours insiste sur trois axes :

1. Qualité
2. Biais
3. Nettoyage

Notre projet couvre déjà largement le nettoyage mais les deux premiers axes doivent être renforcés.

---

# Plan d'amélioration proposé

## Étape 1 – Audit qualité des données

Objectif :

Mesurer explicitement la qualité des données.

### Contrôles à produire

- taux de valeurs manquantes par colonne ;
- taux de doublons ;
- cohérence des types ;
- couverture temporelle ;
- répartition des appartements ;
- vérification des valeurs anormales.

### Livrable attendu

```text
reports/data_quality_report.csv
```

---

## Étape 2 – Rapport de qualité

Objectif :

Relier les problèmes observés à leur impact métier.

### Exemple

| Défaut | Impact métier | Action |
|----------|----------|----------|
| Prix manquant | Impossible d'entraîner le modèle | Suppression |
| Surface manquante | Estimation impossible | Suppression |
| Valeurs extrêmes | Modèle instable | Filtrage |

### Livrable

```text
Quality_Report.md
```

---

## Étape 3 – Analyse des biais

Le cours insiste fortement sur cette partie.

### Biais géographique

Le modèle est entraîné uniquement sur :

```text
Seine-et-Marne (77)
```

Le modèle ne peut donc pas être appliqué à toute la France.

---

### Biais de sélection

Le modèle travaille uniquement sur :

```text
Appartement
```

Les résultats ne sont pas généralisables aux maisons.

---

### Biais temporel

La couverture des années n'est pas homogène.

Exemple :

| Année | Transactions |
|----------|----------:|
| 2021 | 154 536 |
| 2022 | 253 848 |
| 2023 | 201 525 |
| 2024 | 188 094 |
| 2025 | 193 218 |
| 2026 | 86 697 |

L'année 2026 étant incomplète, certaines analyses peuvent être biaisées.

---

### Livrable

```text
Bias_Analysis.md
```

---

## Étape 4 – Analyse logarithmique

Objectif :

Améliorer la visualisation des prix.

### Actions

Création :

- Distribution de log(prix)
- Surface vs log(prix)

### Justification

Les prix immobiliers présentent de fortes valeurs extrêmes.

La transformation logarithmique rend les analyses plus lisibles.

---

## Étape 5 – Documentation du nettoyage

Objectif :

Respecter la traçabilité demandée dans le cours.

### À documenter

Pour chaque transformation :

- pourquoi elle a été faite ;
- combien de lignes ont été impactées ;
- quel risque elle réduit.

### Exemple

| Transformation | Lignes impactées |
|----------|----------:|
| Suppression des valeurs manquantes | X |
| Suppression des outliers | Y |

---

## Étape 6 – Amélioration du rapport final

Ajouter :

- interprétation des métriques ;
- justification des choix ;
- limites du modèle ;
- biais résiduels ;
- recommandations.

---

# Conclusion

Le projet est actuellement très avancé sur la partie Machine Learning.

Les principales améliorations restantes concernent :

- la qualité des données ;
- les biais ;
- la traçabilité du nettoyage ;
- la documentation des décisions.

Ces améliorations permettront d'aligner complètement le projet avec les attentes du module PDD.