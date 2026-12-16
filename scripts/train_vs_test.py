import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

from sklearn.pipeline import Pipeline

from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

# ==========================
# Chargement
# ==========================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

y = df["valeur_fonciere"]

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

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
            ["code_postal"]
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

# ==========================
# Modèles
# ==========================

models = {
    "Decision Tree":
        DecisionTreeRegressor(
            random_state=42
        ),

    "XGBoost":
        XGBRegressor(
            random_state=42
        )
}

# ==========================
# Analyse
# ==========================

for name, model in models.items():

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

    train_score = pipeline.score(
        X_train,
        y_train
    )

    test_score = pipeline.score(
        X_test,
        y_test
    )

    print("\n================")
    print(name)
    print("================")

    print(
        "R² Train :",
        round(train_score, 4)
    )

    print(
        "R² Test  :",
        round(test_score, 4)
    )