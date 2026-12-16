import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split

# ==========================
# Dossier figures
# ==========================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# ==========================
# Chargement
# ==========================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

# ==========================
# Variables
# ==========================

X = df[
    [
        "surface_reelle_bati",
        "nombre_pieces_principales",
        "surface_terrain",
        "longitude",
        "latitude"
    ]
]

y = df["valeur_fonciere"]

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
# Modèle
# ==========================

model = DecisionTreeRegressor(
    random_state=42
)

model.fit(
    X_train,
    y_train
)

# ==========================
# Importance des variables
# ==========================

importance_df = pd.DataFrame(
    {
        "Variable": X.columns,
        "Importance": model.feature_importances_
    }
)

importance_df = (
    importance_df
    .sort_values(
        by="Importance",
        ascending=False
    )
)

print(
    "\n===== IMPORTANCE DES VARIABLES =====\n"
)

print(
    importance_df
)

# ==========================
# Graphique
# ==========================

plt.figure(figsize=(8,5))

plt.barh(
    importance_df["Variable"],
    importance_df["Importance"]
)

plt.title(
    "Importance des variables"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/feature_importance.png"
)

plt.close()

print(
    "\nGraphique créé : feature_importance.png"
)