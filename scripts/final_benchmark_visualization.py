import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Création dossier figures
# ==========================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# ==========================
# Chargement benchmark
# ==========================

df = pd.read_csv(
    "reports/benchmark_results.csv"
)

# ==========================
# Conversion en %
# ==========================

df["R2_percent"] = (
    df["R2"] * 100
)

# ==========================
# Graphique principal
# ==========================

plt.figure(
    figsize=(10,6)
)

ax = sns.barplot(
    x="Model",
    y="R2_percent",
    data=df
)

plt.title(
    "Comparaison finale des modèles"
)

plt.ylabel(
    "Performance (%)"
)

plt.xlabel(
    "Modèle"
)

plt.ylim(
    0,
    110
)

for i, value in enumerate(
    df["R2_percent"]
):
    ax.text(
        i,
        value + 1,
        f"{value:.2f} %",
        ha="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    "reports/figures/final_benchmark.png"
)

plt.close()

print(
    "Graphique créé : reports/figures/final_benchmark.png"
)