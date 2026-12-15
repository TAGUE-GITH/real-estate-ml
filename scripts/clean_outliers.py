print("Avant suppression des outliers :", df.shape)

# Prix
df = df[
    (df["valeur_fonciere"] > 10000)
    &
    (df["valeur_fonciere"] < 2000000)
]

# Surface
df = df[
    (df["surface_reelle_bati"] > 10)
    &
    (df["surface_reelle_bati"] < 500)
]

print("Après suppression des outliers :", df.shape)