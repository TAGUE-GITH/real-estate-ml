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

## 4. Modelling

### Régression Linéaire V1

- MAE : 871 071 €
- RMSE : 2 935 026 €
- R² : 0.1571

### Régression Linéaire V2

- MAE : 861 450 €
- RMSE : 2 563 481 €
- R² : 0.3570

### Random Forest

- MAE : 31 201 €
- RMSE : 325 107 €
- R² : 0.9897

---

## 5. Evaluation

Le modèle Random Forest présente les meilleures performances.

Résultats :

- MAE faible
- RMSE faible
- R² proche de 1

Le modèle retenu pour le projet est donc le Random Forest.