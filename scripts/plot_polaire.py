"""Trace la courbe CL(alpha) issue des simulations STAR-CCM+ et la compare
à la théorie des profils minces (CL = 2*pi*alpha) sur la zone linéaire.

Usage : python scripts/plot_polaire.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = np.genfromtxt(ROOT / "data" / "cl_vs_incidence.csv", delimiter=",", names=True)
alpha, cl = data["incidence_deg"], data["cl"]

# Pente de portance sur la zone linéaire (0° à 10°)
lin = alpha <= 10
pente, ordonnee = np.polyfit(alpha[lin], cl[lin], 1)
i_max = np.argmax(cl)

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(alpha, cl, "o-", color="#1f5fa8", label="STAR-CCM+ (k-ε)")
ax.plot(alpha[lin], pente * alpha[lin] + ordonnee, "--", color="#e07b00",
        label=f"Régression linéaire 0–10° : {pente * 180 / np.pi:.2f} /rad")
ax.annotate(f"CL max = {cl[i_max]:.2f} à {alpha[i_max]:.0f}°",
            xy=(alpha[i_max], cl[i_max]), xytext=(alpha[i_max] - 25, cl[i_max] - 0.02),
            arrowprops=dict(arrowstyle="->", color="gray"))
ax.set_xlabel("Angle d'incidence α (°)")
ax.set_ylabel("Coefficient de portance CL")
ax.set_ylim(-0.05, 0.92)
ax.set_title("NACA0015 – CL en fonction de l'incidence (V = 10 m/s)")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
out = ROOT / "figures" / "cl_vs_incidence.png"
fig.savefig(out, dpi=150)
print(f"Pente dCL/dα (0–10°) : {pente:.4f} /° = {pente * 180 / np.pi:.3f} /rad")
print(f"CL max = {cl[i_max]:.3f} à α = {alpha[i_max]:.0f}°")
print(f"Figure enregistrée : {out}")
