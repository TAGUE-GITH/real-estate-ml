import pandas as pd

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

# Limoges

df = df[
    df["nom_commune"] == "Limoges"
]

# Appartements

df = df[
    df["type_local"] == "Appartement"
]

# Conversions

df["valeur_fonciere"] = pd.to_numeric(
    df["valeur_fonciere"],
    errors="coerce"
)

df["surface_reelle_bati"] = pd.to_numeric(
    df["surface_reelle_bati"],
    errors="coerce"
)

# Suppression manquants

df = df.dropna(
    subset=[
        "valeur_fonciere",
        "surface_reelle_bati"
    ]
)

# Dates

df["date_mutation"] = pd.to_datetime(
    df["date_mutation"],
    errors="coerce"
)

df["annee"] = (
    df["date_mutation"]
    .dt.year
)

# Prix au m²

df["prix_m2"] = (
    df["valeur_fonciere"]
    /
    df["surface_reelle_bati"]
)

results = (
    df.groupby("annee")
    .agg(
        transactions=("valeur_fonciere", "count"),
        prix_moyen=("valeur_fonciere", "mean"),
        prix_m2=("prix_m2", "mean")
    )
    .round(2)
)

print(results)

results.to_csv(
    "reports/prix_m2_par_annee.csv"
)

print(
    "\nFichier créé : reports/prix_m2_par_annee.csv"
)
