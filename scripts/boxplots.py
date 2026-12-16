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

# ==========================
# Boxplot Prix
# ==========================

plt.figure(figsize=(10,5))

sns.boxplot(
    x=df["valeur_fonciere"]
)

plt.title(
    "Boxplot des prix"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/boxplot_prix.png"
)

plt.close()

# ==========================
# Boxplot Surface
# ==========================

plt.figure(figsize=(10,5))

sns.boxplot(
    x=df["surface_reelle_bati"]
)

plt.title(
    "Boxplot des surfaces"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/boxplot_surface.png"
)

plt.close()

print(
    "Graphiques créés : boxplot_prix.png et boxplot_surface.png"
)