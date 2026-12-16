import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

from sklearn.pipeline import Pipeline

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from xgboost import XGBRegressor
from lightgbm import LGBMRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================
# Chargement
# ==========================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("Dataset :", df.shape)

# ==========================
# Target
# ==========================

y = df["valeur_fonciere"]

# ==========================
# Features
# ==========================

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

# ==========================
# Encodage
# ==========================

categorical_features = [
    "code_postal"
]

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

# ==========================
# Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Train :", X_train.shape)
print("Test :", X_test.shape)

# ==========================
# Modèles
# ==========================

models = {
    "Linear Regression":
        LinearRegression(),

    "Decision Tree":
        DecisionTreeRegressor(
            random_state=42
        ),

    "Random Forest":
        RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        ),

    "XGBoost":
        XGBRegressor(
            n_estimators=100,
            random_state=42
        ),

    "LightGBM":
        LGBMRegressor(
            n_estimators=100,
            random_state=42
        )
}

results = []

# ==========================
# Benchmark
# ==========================

for name, model in models.items():

    print(f"\nEntraînement : {name}")

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor
            ),
            (
                "model",
                model
            )
        ]
    )

    pipeline.fit(
        X_train,
        y_train
    )

    predictions = pipeline.predict(
        X_test
    )

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = (
        mean_squared_error(
            y_test,
            predictions
        ) ** 0.5
    )

    r2 = r2_score(
        y_test,
        predictions
    )

    results.append([
        name,
        round(mae, 2),
        round(rmse, 2),
        round(r2, 4)
    ])

# ==========================
# Résultats
# ==========================

results_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "MAE",
        "RMSE",
        "R2"
    ]
)

print("\n===== BENCHMARK FINAL =====")
print(results_df)

results_df.to_csv(
    "reports/benchmark_results.csv",
    index=False
)

print(
    "\nFichier créé : reports/benchmark_results.csv"
)