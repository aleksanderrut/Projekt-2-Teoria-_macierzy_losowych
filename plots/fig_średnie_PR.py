from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Folder z wynikami
FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

# PARAMETRY
ETA = 1.0
LOG_X = True
LOG_Y = True

# Zakresy osi (None - automatyczne)
X_LIM = None
Y_LIM = None

# Folder na wykresy
FOLDER_WYKRESY = FOLDER.parent / "plots"
FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

# Wczytanie danych
filename = FOLDER / "r_PR_mean_mix_GOE.data"
data = np.loadtxt(filename, ndmin=2)

# Wybór danych dla konkretnego eta
data = data[np.isclose(data[:, 1], ETA)]

# Odczyt kolumn
L = data[:, 0]
PR_mean = data[:, 3]
R = int(data[0, 4])

# Przewidywanie analityczne
L_teoria = np.geomspace(min(L), max(L), 1000)
PR_teoria = L_teoria / 3

# Generowanie wykresu
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    L, PR_mean,
    "o",
    color="royalblue",
    markersize=6,
    label="Wyniki numeryczne GOE"
)

ax.plot(
    L_teoria, PR_teoria,
    "--",
    color="black",
    linewidth=1.5,
    label=r"Przewidywanie analityczne: $\langle PR \rangle \simeq \frac{L}{3}$"
)

# Skale logarytmiczne
if LOG_X:
    ax.set_xscale("log")

if LOG_Y:
    ax.set_yscale("log")

# Zakresy osi
if X_LIM is not None:
    ax.set_xlim(X_LIM)

if Y_LIM is not None:
    ax.set_ylim(Y_LIM)

# Opisy wykresu
ax.set_xlabel(r"$L$", fontsize=14)
ax.set_ylabel(r"$\langle PR \rangle$", fontsize=14)

ax.set_title(
    rf"Participation ratio dla zespołu GOE; $\eta={ETA}$; $R={R}$",
    fontsize=15
)

ax.grid(True, which="both", linestyle="--", alpha=0.3)
ax.legend(fontsize=12)

plt.tight_layout()

# Zapis wykresu
plt.savefig(
    FOLDER_WYKRESY / f"PR_GOE_eta{ETA}_loglog.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()