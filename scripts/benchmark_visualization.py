import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Dossier figures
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
# Conversion R² en %
# ==========================

df["R2_percent"] = df["R2"] * 100

print(df)

# ==========================
# Graphique R²
# ==========================

plt.figure(figsize=(9, 5))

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

plt.ylim(0, 110)

# Affichage des pourcentages

for i, value in enumerate(df["R2_percent"]):
    ax.text(
        i,
        value + 1,
        f"{value:.2f}%",
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    "reports/figures/benchmark_r2.png"
)

plt.close()

# ==========================
# Graphique MAE
# ==========================

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x="Model",
    y="MAE",
    data=df
)

plt.title(
    "Erreur moyenne (MAE)"
)

plt.ylabel(
    "Erreur (€)"
)

for i, value in enumerate(df["MAE"]):
    ax.text(
        i,
        value,
        f"{value:,.0f} €",
        ha="center",
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "reports/figures/benchmark_mae.png"
)

plt.close()

print(
    "\nGraphiques enregistrés dans reports/figures"
)