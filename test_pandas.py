import pandas as pd

data = {
    "surface": [100, 120, 80],
    "pieces": [5, 6, 4],
    "prix": [250000, 320000, 180000]
}

df = pd.DataFrame(data)

print(df)
print(df["prix"])
print(df["surface"].mean())
print(df.describe())