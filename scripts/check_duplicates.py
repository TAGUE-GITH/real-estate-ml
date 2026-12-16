import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

print("Avant :", len(df))

duplicates = df.duplicated().sum()

print(
    "Nombre de doublons :",
    duplicates
)

df_unique = df.drop_duplicates()

print(
    "Après suppression :",
    len(df_unique)
)