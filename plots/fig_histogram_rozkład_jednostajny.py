from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

# Folder z wynikami
FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)
FOLDER_WYKRESY = FOLDER.parent / "plots"

# PARAMETRY
N_VALUES = [100, 1000, 10000, 100000, 1000000]
BIN_E = 1.0
ROZMIAR_PUNKTOW = 5
ALPHA_SLUPKOW = 0.18
GRUBOSC_RAMKI = 0.8

# Przedział losowania
E_MIN = 0.0
E_MAX = 100.0

# Zakresy osi
X_LIM = (-5, 105)
Y_LIM = None           # np. (0, 0.05)


# Rysowanie histogramów dla kolejnych N
def main():
    fig, ax = plt.subplots(figsize=(10, 6))

    kolory = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    for i, N in enumerate(N_VALUES):
        filename = f"histogram_E_N{N}_bin{BIN_E}.data"
        x, y = np.loadtxt(FOLDER / filename, ndmin=2).T

        kolor = kolory[i % len(kolory)]

        # Słupki z półprzezroczystym wypełnieniem i pełnym obramowaniem
        ax.bar(
            x, y,
            width=BIN_E,
            align="center",
            facecolor=to_rgba(kolor, ALPHA_SLUPKOW),
            edgecolor=kolor,
            linewidth=GRUBOSC_RAMKI,
            zorder=2
        )

        # Punkty na środku górnej krawędzi słupków
        ax.plot(
            x, y,
            color=kolor,
            zorder=3,
            linestyle="None",
            marker="o",
            markersize=ROZMIAR_PUNKTOW,
            label=f"N = {N}"
        )

    # Rozkład jednostajny - linia analityczna jako funkcja odcinkowa
    P0 = 1.0 / (E_MAX - E_MIN)

    E_theory = np.array([
        X_LIM[0], E_MIN, E_MIN, E_MAX, E_MAX, X_LIM[1]
    ])
    P_theory = np.array([
        0.0, 0.0, P0, P0, 0.0, 0.0
    ])

    ax.plot(
        E_theory, P_theory,
        color="black",
        linestyle="-",
        linewidth=2,
        label=r"Rozkład jednostajny: $P(E)$",
        zorder=10
    )

    # Opisy wykresu
    ax.set_title(rf"Rozkład jednostajny; bin = {BIN_E}")
    ax.set_xlabel(r"$E$", fontsize=13)
    ax.set_ylabel(r"$P(E)$", fontsize=13)

    # Zakresy osi
    ax.set_xlim(*X_LIM)

    if Y_LIM is not None:
        ax.set_ylim(*Y_LIM)
    else:
        ax.set_ylim(bottom=0)

    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()

    # Zapis wykresu do PNG
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)
    filepath = FOLDER_WYKRESY / f"histogram_E_uniform_bin{BIN_E}.png"

    fig.savefig(filepath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {filepath}")

    plt.show()


if __name__ == "__main__":
    main()