import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Création du dossier des figures

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# Chargement

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("\n===== EDA LIMOGES =====")

print(
    "\nNombre d'appartements :",
    len(df)
)

print(
    "\nPrix moyen :",
    round(
        df["valeur_fonciere"].mean(),
        2
    ),
    "€"
)

print(
    "\nSurface moyenne :",
    round(
        df["surface_reelle_bati"].mean(),
        2
    ),
    "m²"
)

print(
    "\nNombre moyen de pièces :",
    round(
        df["nombre_pieces_principales"].mean(),
        2
    )
)

# Distribution des prix

plt.figure(figsize=(10, 6))

sns.histplot(
    df["valeur_fonciere"],
    bins=50
)

plt.title(
    "Distribution des prix"
)

plt.savefig(
    "reports/figures/prix_limoges.png"
)

plt.close()

# Distribution des surfaces

plt.figure(figsize=(10, 6))

sns.histplot(
    df["surface_reelle_bati"],
    bins=50
)

plt.title(
    "Distribution des surfaces"
)

plt.savefig(
    "reports/figures/surface_limoges.png"
)

plt.close()

print(
    "\nGraphiques enregistrés dans reports/figures"
)