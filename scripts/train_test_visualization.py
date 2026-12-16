import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs(
    "reports/figures",
    exist_ok=True
)

results = pd.DataFrame(
    {
        "Model": [
            "Decision Tree",
            "XGBoost"
        ],
        "Train_R2": [
            99.11,
            98.99
        ],
        "Test_R2": [
            98.31,
            98.36
        ]
    }
)

# ==========================
# Graphique
# ==========================

x = range(
    len(results)
)

width = 0.35

plt.figure(figsize=(8,5))

plt.bar(
    [i - width/2 for i in x],
    results["Train_R2"],
    width,
    label="Train"
)

plt.bar(
    [i + width/2 for i in x],
    results["Test_R2"],
    width,
    label="Test"
)

plt.xticks(
    x,
    results["Model"]
)

plt.ylabel(
    "R² (%)"
)

plt.title(
    "Comparaison Train / Test"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    "reports/figures/train_vs_test.png"
)

plt.close()

print(
    "Graphique créé : train_vs_test.png"
)