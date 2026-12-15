# 🏠 Guide du Projet - Estimation Immobilière Automatisée

## Contexte du projet

Ce projet a pour objectif de construire un système capable d'estimer automatiquement le prix d'un bien immobilier à partir des données publiques DVF (Demandes de Valeurs Foncières).

Le projet ne consiste pas uniquement à entraîner un modèle de Machine Learning.

L'enseignant demande de suivre la méthodologie CRISP-DM et de mettre en place un pipeline automatisé permettant de réentraîner et redéployer le modèle lorsqu'un nouveau lot de données est ajouté.

---

# Objectif métier

Construire une application capable de prédire le prix de vente d'un logement en utilisant :

- la surface du bien ;
- le nombre de pièces ;
- le type du bien ;
- la localisation ;
- les caractéristiques du terrain.

Entrée :

```text
Maison
120 m²
5 pièces
77000
Terrain 500 m²
```

Sortie :

```text
Prix estimé : 350 000 €
```

---

# Zone géographique retenue

Département 77 (Seine-et-Marne)

Justification :

- volume de données raisonnable ;
- nombreuses maisons ;
- entraînement plus rapide ;
- projet plus facile à maintenir.

---

# Méthodologie CRISP-DM

Le projet doit être développé selon les étapes suivantes.

## 1. Business Understanding

Comprendre le besoin métier.

### Questions

- Quel problème cherche-t-on à résoudre ?
- Pourquoi ce problème est-il important ?
- Quels sont les critères de réussite ?

### Livrables

- Présentation du projet
- Objectifs métier
- Critères de succès

---

## 2. Data Understanding

Comprendre les données DVF.

### Tâches

- Télécharger les données DVF
- Charger les données
- Identifier les colonnes
- Identifier la variable cible
- Vérifier la qualité des données

### Analyses prévues

- Nombre de lignes
- Nombre de colonnes
- Valeurs manquantes
- Statistiques descriptives
- Distribution des prix
- Distribution des surfaces

### Livrables

- Rapport d'analyse exploratoire (EDA)
- Graphiques
- Diagnostic qualité

---

## 3. Data Preparation

Préparer les données pour l'apprentissage.

### Tâches

- Filtrer uniquement les ventes
- Conserver Maison et Appartement
- Supprimer les colonnes inutiles
- Corriger les valeurs manquantes
- Supprimer les doublons
- Gérer les valeurs aberrantes

### Features principales

- surface_reelle_bati
- nombre_pieces_principales
- surface_terrain
- code_postal
- latitude
- longitude
- type_local

### Variable cible

- valeur_fonciere

### Livrables

- dataset nettoyé
- documentation du nettoyage

---

## 4. Modeling

Construction des modèles de Machine Learning.

### Baseline

Régression Linéaire

### Modèle principal

Random Forest Regressor

### Évaluation

- MAE
- RMSE
- R²

### Livrables

- modèles entraînés
- métriques

---

## 5. Evaluation

Analyse des résultats.

### Questions

- Le modèle est-il suffisamment précis ?
- Le Random Forest est-il meilleur que la baseline ?
- Les résultats répondent-ils au besoin métier ?

### Livrables

- tableau comparatif
- analyse des performances

---

# Partie MLOps (Demandée par l'enseignant)

Après le premier déploiement :

```text
Nouvelles données
        ↓
Ingestion
        ↓
Contrôles qualité
        ↓
Réentraînement
        ↓
Évaluation
        ↓
Packaging
        ↓
Redéploiement
```

Le processus doit fonctionner automatiquement.

---

# Architecture prévisionnelle

```text
DVF.csv
    ↓
EDA
    ↓
Prétraitement
    ↓
Machine Learning
    ↓
Sauvegarde modèle
    ↓
Application Flask
    ↓
Pipeline automatique
```

---

# Répartition des tâches

## Membre 1 - Data Understanding

Responsabilités :

- chargement DVF ;
- analyse exploratoire (EDA) ;
- statistiques descriptives ;
- visualisations.

Livrables :

- notebooks ;
- graphiques ;
- rapport EDA.

---

## Membre 2 - Data Preparation

Responsabilités :

- nettoyage ;
- gestion des valeurs manquantes ;
- traitement des outliers ;
- sélection des variables.

Livrables :

- dataset nettoyé ;
- documentation.

---

## Membre 3 - Modeling

Responsabilités :

- création des modèles ;
- entraînement ;
- optimisation ;
- comparaison des résultats.

Livrables :

- modèles sauvegardés ;
- métriques.

---

## Membre 4 - Déploiement & MLOps

Responsabilités :

- Flask ;
- API ;
- GitHub Actions ;
- automatisation ;
- redéploiement.

Livrables :

- application web ;
- pipeline automatique.

---

# Workflow Git conseillé

Chaque membre travaille sur sa branche.

Exemple :

```text
feature/eda
feature/preprocessing
feature/modeling
feature/deployment
```

Les modifications sont intégrées via Pull Request.

---

# Critères de réussite

Le projet est réussi si :

- le modèle prédit correctement les prix ;
- l'application Flask fonctionne ;
- le pipeline automatique fonctionne ;
- une nouvelle version du modèle est générée après ajout de nouvelles données ;
- les étapes CRISP-DM sont documentées.

---

# Prochaine étape

Nous sommes actuellement dans :

CRISP-DM → Data Understanding

Les prochaines actions seront :

1. Analyse des colonnes DVF ;
2. Analyse des types de données ;
3. Analyse des valeurs manquantes ;
4. Analyse statistique ;
5. Visualisations.