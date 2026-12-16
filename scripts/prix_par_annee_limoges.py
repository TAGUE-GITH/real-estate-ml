import os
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
    "data/raw/dvf.csv",
    low_memory=False
)

# ==========================
# Limoges
# ==========================

df = df[
    df["nom_commune"] == "Limoges"
]

# ==========================
# Appartement
# ==========================

df = df[
    df["type_local"] == "Appartement"
]

# ==========================
# Prix
# ==========================

df["valeur_fonciere"] = pd.to_numeric(
    df["valeur_fonciere"],
    errors="coerce"
)

# ==========================
# Date
# ==========================

df["date_mutation"] = pd.to_datetime(
    df["date_mutation"],
    errors="coerce"
)

df["annee"] = (
    df["date_mutation"]
    .dt.year
)

# ==========================
# Nettoyage
# ==========================

df = df.dropna(
    subset=[
        "annee",
        "valeur_fonciere"
    ]
)

# ==========================
# Agrégation
# ==========================

prix_annuel = (
    df.groupby("annee")
      ["valeur_fonciere"]
      .mean()
      .reset_index()
)

print(prix_annuel)

# ==========================
# Graphique
# ==========================

plt.figure(figsize=(10,6))

sns.lineplot(
    x="annee",
    y="valeur_fonciere",
    data=prix_annuel,
    marker="o"
)

plt.title(
    "Prix moyen des appartements à Limoges par année"
)

plt.xlabel(
    "Année"
)

plt.ylabel(
    "Prix moyen (€)"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/prix_moyen_par_annee_limoges.png"
)

plt.close()

print(
    "Graphique créé : prix_moyen_par_annee_limoges.png"
)