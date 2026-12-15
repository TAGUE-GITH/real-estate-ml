import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================
# Création du dossier des graphiques
# =====================================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# =====================================
# Chargement DVF brut
# =====================================

df = pd.read_csv(
    "data/raw/dvf.csv",
    low_memory=False
)

# =====================================
# Conversion date
# =====================================

df["date_mutation"] = pd.to_datetime(
    df["date_mutation"],
    errors="coerce"
)

# =====================================
# Extraction de l'année
# =====================================

df["annee"] = df["date_mutation"].dt.year

# =====================================
# Conversion prix
# =====================================

df["valeur_fonciere"] = pd.to_numeric(
    df["valeur_fonciere"],
    errors="coerce"
)

# =====================================
# Suppression des lignes sans année ou prix
# =====================================

df = df.dropna(
    subset=[
        "annee",
        "valeur_fonciere"
    ]
)

# =====================================
# Nombre de transactions par année
# =====================================

transactions = (
    df.groupby("annee")
      .size()
)

print("\n===== Transactions par année =====")
print(transactions)

# =====================================
# Prix moyen par année
# =====================================

prix_moyen = (
    df.groupby("annee")
      ["valeur_fonciere"]
      .mean()
)

print("\n===== Prix moyen par année =====")
print(prix_moyen)

# =====================================
# Graphique transactions
# =====================================

plt.figure(figsize=(10, 5))

sns.barplot(
    x=transactions.index,
    y=transactions.values
)

plt.title("Nombre de transactions par année")

plt.savefig(
    "reports/figures/transactions_par_annee.png"
)

plt.close()

# =====================================
# Graphique prix moyen
# =====================================

plt.figure(figsize=(10, 5))

sns.lineplot(
    x=prix_moyen.index,
    y=prix_moyen.values,
    marker="o"
)

plt.title("Prix moyen par année")

plt.savefig(
    "reports/figures/prix_moyen_par_annee.png"
)

plt.close()

print("\nGraphiques sauvegardés dans reports/figures")