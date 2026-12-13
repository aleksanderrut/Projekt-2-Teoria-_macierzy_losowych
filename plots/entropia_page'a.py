
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# ŚCIEŻKI
# =============================================================================

FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

FOLDER_WYKRESY = FOLDER.parent / "plots"
FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

# =============================================================================
# PARAMETRY WYKRESU
# =============================================================================

# Wybór przypadku
# MODE = "symmetric"     # N_A = N_B = sqrt(L)
MODE = "constant"       # N_A = const, N_B zmienne

N_A_CONST = 10

# Zakres osi
X_LIM = (80, 2000)
Y_LIM = None           # np. (1.5, 2.5), None = automatyczny

# Liczba punktów krzywej analitycznej
N_THEORY = 1000

# =============================================================================
# WYBÓR PLIKU
# =============================================================================

if MODE == "symmetric":
    FILENAME = "entropia_splatania_GOE.data"

elif MODE == "constant":
    FILENAME = f"entropia_splatania_GOE_N_A{N_A_CONST}_const.data"

else:
    raise ValueError("Nieznany MODE")

# =============================================================================
# WCZYTYWANIE DANYCH
# =============================================================================

data = np.loadtxt(FOLDER / FILENAME, ndmin=2)

# Kolumny:
# 0 - L
# 1 - średnia entropia splątania
# 2 - liczba realizacji R
# 3 - liczba wektorów własnych na realizację

L = data[:, 0]
S_ent_mean = data[:, 1]

R = int(data[0, 2])
N_wektorow = int(data[0, 3])

# Sortowanie względem L
idx = np.argsort(L)

L = L[idx]
S_ent_mean = S_ent_mean[idx]

# =============================================================================
# PRZEWIDYWANIA ANALITYCZNE
# =============================================================================

# Gęsta siatka punktów
L_theory = np.geomspace(X_LIM[0], X_LIM[1], N_THEORY)

if MODE == "symmetric":

    # Jednakowe wymiary obu podukładów
    N_A = np.sqrt(L_theory)
    N_B = np.sqrt(L_theory)

elif MODE == "constant":

    # Stały wymiar podukładu A
    N_A = N_A_CONST
    N_B = L_theory / N_A_CONST

# Przybliżenie Page'a
S_ent_theory = np.log(N_A) - N_A / (2 * N_B)

# =============================================================================
# WYKRES
# =============================================================================

fig, ax = plt.subplots(figsize=(10, 7))

# Entropia splątania - wyniki numeryczne
ax.plot(
    L,
    S_ent_mean,
    "o-",
    markersize=5,
    linewidth=1.5,
    label=r"GOE: $\langle S_{\mathrm{ent}}\rangle$"
)

# Entropia splątania - przybliżenie Page'a
ax.plot(
    L_theory,
    S_ent_theory,
    color="#444444",
    linestyle=(0, (10, 5)),
    linewidth=1.8,
    label=r"$\langle S_{\mathrm{ent}}\rangle"
          r"\simeq \log(N_A)-\frac{N_A}{2N_B}$"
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

ax.set_ylabel(
    r"$\langle S_{\mathrm{ent}}\rangle$ - Entropia splątania",
    fontsize=14
)

if MODE == "symmetric":

    ax.set_title(
        rf"$R={R}$; "
        rf"$N_A=N_B=\sqrt{{L}}$; "
        rf"Uśrednianie po ${N_wektorow}$ stanach własnych",
        fontsize=15
    )

elif MODE == "constant":

    ax.set_title(
        rf"$R={R}$; "
        rf"$N_A={N_A_CONST}=\mathrm{{const}}$; $N_B$ zmienne; "
        rf"Uśrednianie po ${N_wektorow}$ stanach własnych",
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

if MODE == "symmetric":
    output_path = FOLDER_WYKRESY / "entropia_splatania_GOE_loglog.png"

elif MODE == "constant":
    output_path = FOLDER_WYKRESY / f"entropia_splatania_GOE_N_A{N_A_CONST}_const_loglog.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print(f"Zapisano wykres: {output_path}")

plt.show()
