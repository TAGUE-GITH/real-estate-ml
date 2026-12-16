import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("\n===== DATASET FINAL =====")

print("Nombre de lignes :")
print(len(df))

print("\nPrix moyen :")
print(
    round(
        df["valeur_fonciere"].mean(),
        2
    )
)

print("\nSurface moyenne :")
print(
    round(
        df["surface_reelle_bati"].mean(),
        2
    )
)

print("\nNombre moyen de pièces :")
print(
    round(
        df["nombre_pieces_principales"].mean(),
        2
    )
)

print("\nCodes postaux présents :")

print(
    df["code_postal"]
    .value_counts()
)