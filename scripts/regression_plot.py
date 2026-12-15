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
# Chargement
# ==========================

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

# ==========================
# Nuage de points
# ==========================

plt.figure(figsize=(10, 6))

sns.regplot(
    x="surface_reelle_bati",
    y="valeur_fonciere",
    data=df,
    scatter_kws={"alpha": 0.3},
    line_kws={"color": "red"}
)

plt.title(
    "Prix immobilier en fonction de la surface"
)

plt.xlabel(
    "Surface réelle bâtie (m²)"
)

plt.ylabel(
    "Valeur foncière (€)"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/regression_surface_prix.png"
)

plt.close()

print(
    "Graphique sauvegardé : reports/figures/regression_surface_prix.png"
)