import pandas as pd

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

print(
    df["nom_commune"]
    .value_counts()
    .head(30)
)