import pandas as pd

cleaning_log = pd.DataFrame(
    [
        [
            "Dataset brut Haute-Vienne",
            536545
        ],
        [
            "Filtre Limoges + Appartement",
            32733
        ],
        [
            "Après suppression des valeurs manquantes",
            9828
        ],
        [
            "Après suppression des outliers",
            8271
        ]
    ],
    columns=[
        "Etape",
        "Nombre_lignes"
    ]
)

print(cleaning_log)

cleaning_log.to_csv(
    "reports/cleaning_log.csv",
    index=False
)

print(
    "\nFichier créé : reports/cleaning_log.csv"
)