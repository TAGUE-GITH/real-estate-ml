# 🏠 Projet Machine Learning - Estimation Immobilière Automatisée

## Description

Projet de Machine Learning permettant d'estimer le prix d'un bien immobilier à partir des données DVF (Demandes de Valeurs Foncières).

Le projet comprend :

- Analyse exploratoire des données (EDA)
- Prétraitement des données
- Entraînement des modèles ML
- Déploiement avec Flask
- Pipeline automatisé de réentraînement
- Redéploiement automatique après ajout de nouvelles données

---

## Membres du groupe

- Nom 1
- Nom 2
- Nom 3
- Nom 4

---

## Technologies utilisées

- Python 3.12+
- Pandas
- NumPy
- Scikit-Learn
- Flask
- Matplotlib
- Seaborn
- Joblib
- Git / GitHub

---

## Structure du projet

```text
real-estate-ml/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── incoming/
│
├── app/
├── models/
├── notebooks/
├── scripts/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Cloner le projet

```bash
git clone https://github.com/VOTRE-GROUPE/real-estate-ml.git
```

Entrer dans le projet :

```bash
cd real-estate-ml
```

---

## Création de l'environnement virtuel

### Windows

```bash
python -m venv venv
```

Activation :

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
```

Activation :

```bash
source venv/bin/activate
```

---

## Installation des dépendances

```bash
pip install -r requirements.txt
```

---

## Dépendances principales

Si nécessaire :

```bash
pip install pandas numpy scikit-learn matplotlib seaborn flask joblib
```

---

## Données DVF

Télécharger les données DVF depuis :

https://www.data.gouv.fr/

Placer le fichier dans :

```text
data/raw/dvf.csv
```

⚠️ Le fichier DVF ne doit pas être envoyé sur GitHub.

---

## Lancement du projet

Exemple :

```bash
python test_dvf.py
```

---

## Étapes du projet

### Phase 1

- Chargement DVF
- EDA
- Nettoyage
- Feature Engineering
- Modélisation
- Évaluation
- Déploiement Flask

### Phase 2

- Ajout de nouvelles données
- Détection automatique
- Réentraînement
- Évaluation
- Sauvegarde du nouveau modèle
- Redéploiement automatique

---

## Modèles prévus

- Régression Linéaire (Baseline)
- Random Forest Regressor

---

## Dataset utilisé

DVF (Demandes de Valeurs Foncières)

Variables principales :

- valeur_fonciere
- type_local
- surface_reelle_bati
- nombre_pieces_principales
- surface_terrain
- code_postal
- longitude
- latitude

---

## Objectif final

À partir des caractéristiques d'un bien immobilier :

- surface
- nombre de pièces
- localisation
- type de bien

le système doit être capable d'estimer automatiquement son prix de vente.