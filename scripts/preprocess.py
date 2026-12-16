import os
import pandas as pd

# =====================================
# Chargement du dataset DVF
# =====================================

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

print("Dataset initial :", df.shape)

# =====================================
# Garder uniquement les ventes
# =====================================

df = df[
    df["nature_mutation"] == "Vente"
]

# =====================================
# Garder uniquement
# Maison et Appartement
# =====================================

# Limoges uniquement

df = df[
    df["nom_commune"] == "Limoges"
]

# Appartements uniquement

df = df[
    df["type_local"] == "Appartement"
]

print(
    "Après filtre Limoges + Appartement :",
    df.shape
)
# =====================================
# Colonnes utiles
# =====================================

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

print("Après filtrage :", df.shape)

# =====================================
# Conversion des colonnes numériques
# =====================================

numeric_columns = [
    "valeur_fonciere",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "surface_terrain",
    "longitude",
    "latitude"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

print("\n===== INFO =====")
df.info()

# =====================================
# Suppression des valeurs manquantes
# =====================================

df = df.dropna()

print("\nAprès suppression des valeurs manquantes :")
print(df.shape)

# =====================================
# Suppression des outliers
# =====================================

df = df[
    (df["valeur_fonciere"] > 10000)
    &
    (df["valeur_fonciere"] < 2000000)
]

df = df[
    (df["surface_reelle_bati"] > 10)
    &
    (df["surface_reelle_bati"] < 500)
]

print("\nAprès suppression des outliers :")
print(df.shape)

# =====================================
# Création automatique du dossier
# =====================================

os.makedirs(
    "data/processed",
    exist_ok=True
)

# =====================================
# Sauvegarde
# =====================================

df.to_csv(
    "data/processed/cleaned_data.csv",
    index=False
)

print("\nDataset sauvegardé")
print("Fichier : data/processed/cleaned_data.csv")