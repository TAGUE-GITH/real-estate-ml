import os
import numpy as np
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

# Log prix

df["log_prix"] = np.log1p(
    df["valeur_fonciere"]
)

plt.figure(figsize=(10,6))

sns.regplot(
    x="surface_reelle_bati",
    y="log_prix",
    data=df,
    scatter_kws={"alpha":0.3},
    line_kws={"color":"red"}
)

plt.title(
    "Surface habitable vs Log(Prix)"
)

plt.xlabel(
    "Surface réelle bâtie (m²)"
)

plt.ylabel(
    "log(prix)"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/regression_surface_logprix.png"
)

plt.close()

print(
    "Graphique créé : regression_surface_logprix.png"
)
