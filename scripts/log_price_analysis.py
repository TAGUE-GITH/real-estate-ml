import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Création du dossier figures
# ==========================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# ==========================
# Chargement des données
# ==========================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

# ==========================
# Appartements uniquement
# ==========================

df = df[
    df["type_local"] == "Appartement"
]

print("Nombre d'appartements :", len(df))

# ==========================
# Log(prix)
# ==========================

df["log_prix"] = np.log1p(
    df["valeur_fonciere"]
)

# ==========================
# Histogramme log(prix)
# ==========================

plt.figure(figsize=(10, 6))

sns.histplot(
    df["log_prix"],
    bins=40,
    kde=True
)

plt.title(
    "Distribution de log(prix)"
)

plt.xlabel(
    "log(prix)"
)

plt.ylabel(
    "Nombre d'appartements"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/log_prix_distribution.png"
)

plt.close()

# ==========================
# Surface VS log(prix)
# ==========================

plt.figure(figsize=(10, 6))

sns.regplot(
    x="surface_reelle_bati",
    y="log_prix",
    data=df,
    scatter_kws={"alpha": 0.3},
    line_kws={"color": "red"}
)

plt.title(
    "Surface habitable vs log(prix)"
)

plt.xlabel(
    "Surface réelle bâtie (m²)"
)

plt.ylabel(
    "log(prix)"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/surface_vs_log_prix.png"
)

plt.close()

print(
    "Graphiques générés dans reports/figures"
)