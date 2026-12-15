import pandas as pd

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

print(df.head())
print(df.shape)
print(df.info())