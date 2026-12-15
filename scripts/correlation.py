import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Dossier des graphiques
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
# Colonnes numériques
# ==========================

df_numeric = df[
    [
        "valeur_fonciere",
        "surface_reelle_bati",
        "nombre_pieces_principales",
        "surface_terrain",
        "longitude",
        "latitude"
    ]
]

# ==========================
# Matrice de corrélation
# ==========================

corr_matrix = df_numeric.corr()

print("\n===== MATRICE DE CORRELATION =====\n")

print(corr_matrix)

# ==========================
# Heatmap
# ==========================

plt.figure(figsize=(10,8))

sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title(
    "Matrice de corrélation"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/correlation_matrix.png"
)

plt.close()

print(
    "\nGraphique sauvegardé : reports/figures/correlation_matrix.png"
)