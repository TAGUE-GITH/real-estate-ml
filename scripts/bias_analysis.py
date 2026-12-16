import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("\n===== ANALYSE DES BIAIS =====")

print(
    "\nNombre d'observations :",
    len(df)
)

print(
    "\nCode postal :"
)

print(
    df["code_postal"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(
    "\nPrix moyen par code postal :"
)

print(
    df.groupby("code_postal")
      ["valeur_fonciere"]
      .mean()
      .round(2)
)

print(
    "\nSurface moyenne par code postal :"
)

print(
    df.groupby("code_postal")
      ["surface_reelle_bati"]
      .mean()
      .round(2)
)

print(
    "\nNombre moyen de pièces :"
)

print(
    round(
        df["nombre_pieces_principales"]
        .mean(),
        2
    )
)