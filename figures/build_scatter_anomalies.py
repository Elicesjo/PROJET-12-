"""Génère le scatter price/total_sales par catégorie d'anomalie pour la présentation."""

import pandas as pd
import matplotlib.pyplot as plt

BLUE_DARK = "#1A5276"
BLUE_MED = "#2E86C1"
GRAY_TEXT = "#888888"
GRAY_LIGHT = "#DDDDDD"
RED = "#C0392B"

df = pd.read_excel("data_clean/audit_vins_final_anomalies.xlsx")
t = df["anomalie_tukey"]
i = df["anomalie_iforest"]
lo = df["anomalie_lof"]

accord_3 = t & i & lo
contextuelle = ~t & (i | lo)
autre = t & ~accord_3
normal = ~t & ~i & ~lo

categories = [
    (normal, "Normal (652)", GRAY_LIGHT, 12, 1),
    (autre, "Autre combinaison (24)", GRAY_TEXT, 28, 2),
    (contextuelle, "Contextuelle : ML seul, pas Tukey (28)", BLUE_MED, 40, 3),
    (accord_3, "Accord des 3 méthodes (7)", RED, 55, 4),
]

fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
for mask, label, color, size, zorder in categories:
    ax.scatter(
        df.loc[mask, "price"],
        df.loc[mask, "total_sales"],
        s=size,
        c=color,
        label=label,
        zorder=zorder,
        edgecolors="white" if zorder > 1 else "none",
        linewidths=0.5,
    )

ax.set_xlabel("Prix (€)", fontsize=12, color="#1C1C1C")
ax.set_ylabel("Ventes totales", fontsize=12, color="#1C1C1C")
ax.legend(loc="upper right", fontsize=9, frameon=False)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
fig.tight_layout()
fig.savefig("figures/anomalies_scatter.png", transparent=True)
print("OK — figures/anomalies_scatter.png")
