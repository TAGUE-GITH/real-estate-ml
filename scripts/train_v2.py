import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# =====================================
# Chargement des données
# =====================================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("Dataset :", df.shape)

# =====================================
# Variable cible
# =====================================

y = df["valeur_fonciere"]

# =====================================
# Features
# =====================================

X = df[
    [
        "type_local",
        "code_postal",
        "surface_reelle_bati",
        "nombre_pieces_principales",
        "surface_terrain",
        "longitude",
        "latitude"
    ]
]

print("\nFeatures utilisées :")
print(X.head())

# =====================================
# Colonnes catégorielles
# =====================================

categorical_features = [
    "type_local",
    "code_postal"
]

# =====================================
# Colonnes numériques
# =====================================

numerical_features = [
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "surface_terrain",
    "longitude",
    "latitude"
]

# =====================================
# Prétraitement
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# =====================================
# Pipeline
# =====================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regression", LinearRegression())
    ]
)

# =====================================
# Split Train Test
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTaille train :", X_train.shape)
print("Taille test :", X_test.shape)

# =====================================
# Entraînement
# =====================================

model.fit(
    X_train,
    y_train
)

# =====================================
# Prédictions
# =====================================

predictions = model.predict(
    X_test
)

# =====================================
# Évaluation
# =====================================

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = mean_squared_error(
    y_test,
    predictions
) ** 0.5

r2 = r2_score(
    y_test,
    predictions
)

print("\n===== RÉSULTATS V2 =====")

print(f"MAE : {mae:,.2f} €")
print(f"RMSE : {rmse:,.2f} €")
print(f"R² : {r2:.4f}")