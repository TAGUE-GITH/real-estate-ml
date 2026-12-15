import pandas as pd

# Chargement
df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

# Conserver uniquement les ventes
df = df[df["nature_mutation"] == "Vente"]

# Conserver Maison et Appartement
df = df[df["type_local"].isin([
    "Maison",
    "Appartement"
])]

# Colonnes utiles
columns_to_keep = [
    "valeur_fonciere",
    "type_local",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "surface_terrain",
    "code_postal",
    "longitude",
    "latitude"
]

df = df[columns_to_keep]

# Conversion des colonnes numériques
numeric_columns = [
    "valeur_fonciere",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "surface_terrain",
    "longitude",
    "latitude"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Vérification des types
print(df.info())

# Suppression des lignes avec valeurs manquantes
df = df.dropna()

print("Après suppression des valeurs manquantes :")
print(df.shape)

# Sauvegarde du dataset propre
df.to_csv(
    "data/processed/cleaned_data.csv",
    index=False
)

print("Dataset sauvegardé")