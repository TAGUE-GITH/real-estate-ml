import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# =====================================
# Chargement
# =====================================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

# =====================================
# GARDER UNIQUEMENT LES MAISONS
# =====================================

df = df[
    df["type_local"] == "Maison"
]

print("Dataset Maison :", df.shape)

# =====================================
# Variable cible
# =====================================

y = df["valeur_fonciere"]

# =====================================
# Features
# =====================================

X = df[
    [
        "code_postal",
        "surface_reelle_bati",
        "nombre_pieces_principales",
        "surface_terrain",
        "longitude",
        "latitude"
    ]
]

# =====================================
# Catégorielles
# =====================================

categorical_features = [
    "code_postal"
]

# =====================================
# Prétraitement
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# =====================================
# Modèle
# =====================================

model = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "random_forest",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42,
                n_jobs=-1
            )
        )
    ]
)

# =====================================
# Split
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Train :", X_train.shape)
print("Test :", X_test.shape)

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
# Métriques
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

print("\n===== RANDOM FOREST MAISON =====")
print(f"MAE : {mae:,.2f} €")
print(f"RMSE : {rmse:,.2f} €")
print(f"R² : {r2:.4f}")