import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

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

predictions = model.predict(
    X_test
)

# ==========================
# Résidus
# ==========================

residuals = (
    y_test
    -
    predictions
)

plt.figure(figsize=(10, 6))

plt.scatter(
    predictions,
    residuals,
    alpha=0.4
)

plt.axhline(
    y=0,
    color="red"
)

plt.title(
    "Analyse des résidus"
)

plt.xlabel(
    "Prix prédit"
)

plt.ylabel(
    "Erreur"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/residuals_plot.png"
)

plt.close()

print(
    "Graphique créé : residuals_plot.png"
)