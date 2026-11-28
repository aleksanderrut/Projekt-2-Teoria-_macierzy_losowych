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
BIN_Z = 0.05
ROZMIAR_PUNKTOW = 5
ALPHA_SLUPKOW = 0.18
GRUBOSC_RAMKI = 0.8

# Zakresy osi X
X_LIM_Z1 = (-5, 5)
X_LIM_Z2 = (-5, 5)


# Standardowy rozkład Gaussa
def P_Gauss(z):
    return np.exp(-z**2 / 2) / np.sqrt(2 * np.pi)


# Rysowanie histogramów dla kolejnych N
def rysuj_histogram(nr_z, x_lim):
    fig, ax = plt.subplots(figsize=(10, 6))

    kolory = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    for i, N in enumerate(N_VALUES):
        filename = f"histogram_z_{nr_z}_N{N}_bin{BIN_Z}.data"
        x, y = np.loadtxt(FOLDER / filename, ndmin=2).T

        kolor = kolory[i % len(kolory)]

        # Słupki z półprzezroczystym wypełnieniem i pełnym obramowaniem
        ax.bar(
            x, y,
            width=BIN_Z,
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

    # Standardowy rozkład Gaussa - linia analityczna
    z = np.linspace(*x_lim, 1000)
    ax.plot(
        z, P_Gauss(z),
        color="black",
        linestyle="-",
        linewidth=2,
        label=r"Gauss: $P(z)=\frac{1}{\sqrt{2\pi}}e^{-z^2/2}$",
        zorder=10
    )

    ax.set_title(rf"Transformacja Boxa–Mullera – $z_{nr_z}$, bin = {BIN_Z}")
    ax.set_xlabel(rf"$z_{nr_z}$", fontsize=13)
    ax.set_ylabel(rf"$P(z_{nr_z})$", fontsize=13)
    ax.set_xlim(*x_lim)
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()

    # Zapis wykresu do PNG
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)
    filepath = FOLDER_WYKRESY / f"histogram_z_{nr_z}_bin{BIN_Z}.png"
    fig.savefig(filepath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {filepath}")


def main():
    rysuj_histogram(1, X_LIM_Z1)
    rysuj_histogram(2, X_LIM_Z2)
    plt.show()


if __name__ == "__main__":
    main()
