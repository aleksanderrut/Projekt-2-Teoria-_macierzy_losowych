from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# ŚCIEŻKI
# =============================================================================

FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

FILENAME = "entropie_participacyjne_GOE.data"

FOLDER_WYKRESY = FOLDER.parent / "plots"
FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

# =============================================================================
# PARAMETRY WYKRESU
# =============================================================================

# Zakres osi
X_LIM = (10, 5000)
Y_LIM = None           # np. (1, 10), None = automatyczny

# Dodatkowe ticki na osi X
X_TICKS_EXTRA = [50, 500]

# =============================================================================
# WCZYTYWANIE DANYCH
# =============================================================================

data = np.loadtxt(FOLDER / FILENAME, ndmin=2)

# Kolumny:
# 0 - L
# 1 - średnia entropia Shannona S1
# 2 - średnia entropia Renyiego S2
# 3 - liczba realizacji R

L = data[:, 0]
S1_mean = data[:, 1]
S2_mean = data[:, 2]

R = int(data[0, 3])

# Sortowanie względem L
idx = np.argsort(L)

L = L[idx]
S1_mean = S1_mean[idx]
S2_mean = S2_mean[idx]

# =============================================================================
# PRZEWIDYWANIA ANALITYCZNE
# =============================================================================

# Gęsta siatka punktów
L_theory = np.geomspace(X_LIM[0], X_LIM[1], 500)

# Shannon
S1_theory = np.log(0.48 * L_theory)

# Renyi rzędu 2
S2_theory = np.log(L_theory / 3)

# =============================================================================
# WYKRES
# =============================================================================

fig, ax = plt.subplots(figsize=(10, 7))

# Shannon - wyniki numeryczne
ax.plot(
    L,
    S1_mean,
    "o-",
    markersize=5,
    linewidth=1.5,
    label=r"GOE: $S_1$"
)

# Renyi - wyniki numeryczne
ax.plot(
    L,
    S2_mean,
    "s-",
    markersize=5,
    linewidth=1.5,
    label=r"GOE: $S_2$"
)

# Shannon - przybliżenie analityczne
ax.plot(
    L_theory,
    S1_theory,
    color="black",
    linestyle=(0, (10, 5)),
    linewidth=1.8,
    label=r"$S_1 \simeq \log(0.48L)$"
)

# Renyi - przybliżenie analityczne
ax.plot(
    L_theory,
    S2_theory,
    color="black",
    linestyle=(0, (3, 3)),
    linewidth=1.8,
    label=r"$S_2 \simeq \log(L/3)$"
)

# =============================================================================
# SKALA LOG-LOG
# =============================================================================

ax.set_xscale("log")
ax.set_yscale("log")

# Zakresy osi
ax.set_xlim(X_LIM)

if Y_LIM is not None:
    ax.set_ylim(Y_LIM)

# Dodatkowe ticki na osi X
X_TICKS = [10, 50, 100, 500, 1000, 5000]

# Ticki na osi X
X_TICKS = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000]

ax.set_xticks(X_TICKS)
ax.set_xticklabels([
    r"$10^1$",
    r"$2\cdot10^1$",
    r"$5\cdot10^1$",
    r"$10^2$",
    r"$2\cdot10^2$",
    r"$5\cdot10^2$",
    r"$10^3$",
    r"$2\cdot10^3$",
    r"$5\cdot10^3$"
])
ax.set_xlim(X_LIM)

# =============================================================================
# OPISY
# =============================================================================

ax.set_xlabel(r"$L$", fontsize=14)
ax.set_ylabel(r"Entropia $\langle S_1\rangle$ oraz $\langle S_2\rangle$", fontsize=14)

ax.set_title(
    rf"Entropie $S_1$ i $S_2$; $R={R}$",
    fontsize=15
)

ax.grid(
    True,
    which="both",
    linestyle=":",
    alpha=0.35
)

ax.legend(fontsize=11)

# =============================================================================
# ZAPIS
# =============================================================================

plt.tight_layout()

output_path = FOLDER_WYKRESY / "entropie_GOE_loglog.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print(f"Zapisano wykres: {output_path}")

plt.show()
