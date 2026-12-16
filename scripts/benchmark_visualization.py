import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Création du dossier
# ==========================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# ==========================
# Lecture benchmark
# ==========================

df = pd.read_csv(
    "reports/benchmark_results.csv"
)

# ==========================
# R² en %
# ==========================

df["R2_percent"] = (
    df["R2"] * 100
)

# ==========================
# Benchmark R²
# ==========================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x="Model",
    y="R2_percent",
    data=df
)

plt.title(
    "Performance des modèles (R²)"
)

plt.ylabel(
    "Performance (%)"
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
    "reports/figures/benchmark_r2.png"
)

plt.close()

# ==========================
# Benchmark MAE
# ==========================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x="Model",
    y="MAE",
    data=df
)

plt.title(
    "Erreur moyenne absolue (MAE)"
)

plt.ylabel(
    "Erreur (€)"
)

for i, value in enumerate(df["MAE"]):
    ax.text(
        i,
        value,
        f"{value:,.0f} €",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "reports/figures/benchmark_mae.png"
)

plt.close()

print(
    "Graphiques créés : benchmark_r2.png et benchmark_mae.png"
)