import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs(
    "reports/figures",
    exist_ok=True
)

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

# Limoges
df = df[df["nom_commune"] == "Limoges"]

# Appartement
df = df[df["type_local"] == "Appartement"]

# Conversions
df["valeur_fonciere"] = pd.to_numeric(
    df["valeur_fonciere"],
    errors="coerce"
)

df["surface_reelle_bati"] = pd.to_numeric(
    df["surface_reelle_bati"],
    errors="coerce"
)

df["date_mutation"] = pd.to_datetime(
    df["date_mutation"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "valeur_fonciere",
        "surface_reelle_bati",
        "date_mutation"
    ]
)

df = df[
    df["surface_reelle_bati"] > 0
]

df["annee"] = (
    df["date_mutation"]
    .dt.year
)

df["prix_m2"] = (
    df["valeur_fonciere"]
    /
    df["surface_reelle_bati"]
)

plt.figure(figsize=(10,6))

sns.boxplot(
    x="annee",
    y="prix_m2",
    data=df
)

plt.title(
    "Prix au m² par année"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/boxplot_prix_m2_par_annee.png"
)

plt.close()

print(
    "Graphique créé : boxplot_prix_m2_par_annee.png"
)