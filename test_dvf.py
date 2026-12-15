import pandas as pd

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

print("===== SHAPE =====")
print(df.shape)

print("\n===== INFO =====")
df.info()

print("\n===== COLONNES =====")
print(df.columns)

print("\n===== DESCRIPTION =====")
print(df.describe())