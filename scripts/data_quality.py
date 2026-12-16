import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("\n===== AUDIT QUALITE =====")

print(
    "\nNombre de lignes :",
    len(df)
)

print(
    "Nombre de colonnes :",
    len(df.columns)
)

print(
    "\nDoublons :",
    df.duplicated().sum()
)

print("\nValeurs manquantes (%)")

missing = (
    df.isnull()
      .mean()
      .mul(100)
      .round(2)
)

print(missing)

print("\nTypes de données")

print(df.dtypes)

print("\n===== TAUX DE COMPLETUDE =====")

completeness = (
    100
    -
    missing.mean()
)

print(
    round(
        completeness,
        2
    ),
    "%"
)