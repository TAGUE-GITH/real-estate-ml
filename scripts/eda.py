import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================
# Création du dossier des graphiques
# =====================================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# =====================================
# Chargement des données nettoyées
# =====================================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("Dataset :", df.shape)

# =====================================
# Statistiques générales
# =====================================

print("\n===== STATISTIQUES =====")

print("Prix moyen :")
print(df["valeur_fonciere"].mean())

print("\nSurface moyenne :")
print(df["surface_reelle_bati"].mean())

print("\nNombre d'appartements :")
print(
    (df["type_local"] == "Appartement").sum()
)

print("\nNombre de maisons :")
print(
    (df["type_local"] == "Maison").sum()
)

# =====================================
# Prix au m²
# =====================================

df["prix_m2"] = (
    df["valeur_fonciere"]
    /
    df["surface_reelle_bati"]
)

print("\nPrix moyen au m² :")
print(df["prix_m2"].mean())

# =====================================
# Histogramme des prix
# =====================================

plt.figure(figsize=(10,5))

sns.histplot(
    df["valeur_fonciere"],
    bins=50
)

plt.title("Distribution des prix")

plt.savefig(
    "reports/figures/prix_distribution.png"
)

plt.close()

# =====================================
# Histogramme des surfaces
# =====================================

plt.figure(figsize=(10,5))

sns.histplot(
    df["surface_reelle_bati"],
    bins=50
)

plt.title("Distribution des surfaces")

plt.savefig(
    "reports/figures/surface_distribution.png"
)

plt.close()

# =====================================
# Répartition des biens
# =====================================

plt.figure(figsize=(6,4))

sns.countplot(
    x="type_local",
    data=df
)

plt.title("Maison vs Appartement")

plt.savefig(
    "reports/figures/type_local.png"
)

plt.close()

print("\nGraphiques générés dans reports/figures")