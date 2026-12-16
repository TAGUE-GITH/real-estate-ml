import pandas as pd

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

# Limoges uniquement

df = df[
    df["nom_commune"] == "Limoges"
]

# Appartements uniquement

df = df[
    df["type_local"] == "Appartement"
]

# Dates

df["date_mutation"] = pd.to_datetime(
    df["date_mutation"],
    errors="coerce"
)

df["annee"] = (
    df["date_mutation"]
    .dt.year
)

# Prix

df["valeur_fonciere"] = pd.to_numeric(
    df["valeur_fonciere"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "annee",
        "valeur_fonciere"
    ]
)

# Transactions

transactions = (
    df.groupby("annee")
      .size()
)

print("\n===== TRANSACTIONS =====")
print(transactions)

# Prix moyen

prix_moyen = (
    df.groupby("annee")
      ["valeur_fonciere"]
      .mean()
)

print("\n===== PRIX MOYEN =====")
print(prix_moyen)