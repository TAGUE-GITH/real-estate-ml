import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs(
    "reports/figures",
    exist_ok=True
)

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

prix_postal = (
    df.groupby("code_postal")
      ["valeur_fonciere"]
      .mean()
      .reset_index()
)

print(prix_postal)

plt.figure(figsize=(8,5))

sns.barplot(
    x="code_postal",
    y="valeur_fonciere",
    data=prix_postal
)

plt.title(
    "Prix moyen par code postal"
)

plt.ylabel(
    "Prix moyen (€)"
)

plt.xlabel(
    "Code postal"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/prix_par_code_postal.png"
)

plt.close()

print(
    "Graphique créé : prix_par_code_postal.png"
)