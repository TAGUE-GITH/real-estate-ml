import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

print(
    "Nombre d'appartements :",
    len(df)
)

# ==========================
# Transformation logarithmique
# ==========================

df["log_prix"] = np.log1p(
    df["valeur_fonciere"]
)

# ==========================
# Histogramme
# ==========================

plt.figure(figsize=(10,6))

sns.histplot(
    df["log_prix"],
    bins=40,
    kde=True
)

plt.title(
    "Distribution logarithmique des prix - Limoges"
)

plt.xlabel(
    "log(prix)"
)

plt.ylabel(
    "Nombre d'appartements"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/log_prix_limoges.png"
)

plt.close()

print(
    "Graphique créé : log_prix_limoges.png"
)