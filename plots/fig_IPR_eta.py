from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# ŚCIEŻKI
# =============================================================================

FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

FILENAME = "r_PR_IPR_mean_mix_GOE.data"

FOLDER_WYKRESY = FOLDER.parent / "plots"
FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

# =============================================================================
# PARAMETRY
# =============================================================================

FRACTION = 0.8

LOG_X = True
LOG_Y = True

X_LIM = (1e-6, 1.0)
Y_LIM = None

# =============================================================================
# WCZYTYWANIE DANYCH
# =============================================================================

data = np.loadtxt(FOLDER / FILENAME, ndmin=2)

# Kolumny:
# 0 - L
# 1 - eta
# 2 - ln(eta)
# 3 - średnie IPR
# 4 - liczba realizacji R

L_all = data[:, 0].astype(int)
eta_all = data[:, 1]
IPR_all = data[:, 3]
R_all = data[:, 4].astype(int)

L_values = np.unique(L_all)
R = int(np.unique(R_all)[0])

# =============================================================================
# WYKRES
# =============================================================================

fig, ax = plt.subplots(figsize=(11, 7))

for L in L_values:

    mask = L_all == L

    eta = eta_all[mask]
    IPR = IPR_all[mask]

    indeksy = np.argsort(eta)
    eta = eta[indeksy]
    IPR = IPR[indeksy]

    # Wyniki numeryczne
    line, = ax.plot(
        eta,
        IPR,
        marker="o",
        linestyle="-",
        linewidth=1.5,
        markersize=5,
        label=fr"$L={L}$"
    )

    color = line.get_color()

    # Granica teoretyczna IPR = 3/L
    IPR_theory = 3.0 / L

    ax.hlines(
        y=IPR_theory,
        xmin=eta.min(),
        xmax=eta.max(),
        color=color,
        linestyle="--",
        linewidth=1.5,
        label=fr"Granica: $3/L={IPR_theory:.4g}$"
    )

# Granica Poissona
ax.axhline(
    y=1.0,
    color="black",
    linestyle="-",
    linewidth=1.6,
    label=r"Poisson: $IPR=1$"
)

# =============================================================================
# SKALE
# =============================================================================

if LOG_X:
    ax.set_xscale("log")

if LOG_Y:
    ax.set_yscale("log")

if X_LIM is not None:
    ax.set_xlim(X_LIM)

if Y_LIM is not None:
    ax.set_ylim(Y_LIM)

# =============================================================================
# OPISY
# =============================================================================

ax.set_xlabel(r"$\eta$", fontsize=14)
ax.set_ylabel(r"$\langle IPR\rangle$", fontsize=14)

ax.set_title(
    rf"$\langle IPR\rangle$ od $\eta$"
    rf"; $R={R}$; Środkowe {FRACTION*100:.0f}% widma",
    fontsize=14
)

ax.grid(
    True,
    which="both",
    linestyle=":",
    alpha=0.35
)

ax.legend(
    fontsize=9,
    loc="best"
)

plt.tight_layout()

# =============================================================================
# ZAPIS
# =============================================================================

output_path = FOLDER_WYKRESY / "IPR_mean_mix_GOE_loglog.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print(f"Zapisano wykres: {output_path}")

plt.show()