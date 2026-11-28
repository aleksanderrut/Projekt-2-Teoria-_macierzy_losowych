from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

# Folder z wynikami
FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

# Folder na wykresy
FOLDER_WYKRESY = FOLDER.parent / "plots"

# PARAMETRY
N_VALUES = [100, 1000, 10000, 100000, 1000000]
BIN_S = 0.05
BIN_R = 0.01

# Wygląd histogramów
ROZMIAR_PUNKTOW = 7
ALPHA_SLUPKOW = 0.18
GRUBOSC_RAMKI = 0.8

# Zakresy osi X
X_LIM_S = (0, 5)
X_LIM_R = (0, 1)

# Liczba punktów funkcji analitycznych
N_TEORIA = 2000


# Teoretyczny rozkład odstępów energetycznych
def P_s(s):
    return np.exp(-s)


# Teoretyczny rozkład gap ratio
def P_r(r):
    return 2.0 / (1.0 + r)**2


def rysuj_histogram(prefix_hist, funkcja_teoria, bin_width,
                    xlabel, ylabel, opis, etykieta_teorii, x_lim):

    fig, ax = plt.subplots(figsize=(10, 6))

    kolory = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    # Histogramy empiryczne dla wszystkich N
    for i, N in enumerate(N_VALUES):

        filename = f"{prefix_hist}_N{N}_bin{bin_width}.data"
        x, y = np.loadtxt(FOLDER / filename, ndmin=2).T

        kolor = kolory[i % len(kolory)]

        # Słupki histogramu
        ax.bar(
            x, y,
            width=bin_width,
            align="center",
            facecolor=to_rgba(kolor, ALPHA_SLUPKOW),
            edgecolor=kolor,
            linewidth=GRUBOSC_RAMKI,
            zorder=2
        )

        # Punkty na szczytach słupków
        ax.plot(
            x, y,
            color=kolor,
            linestyle="None",
            marker="o",
            markersize=ROZMIAR_PUNKTOW,
            label=f"N = {N}",
            zorder=3
        )

    # Rozkład teoretyczny generowany bezpośrednio w Pythonie
    x_teoria = np.linspace(0, x_lim[1], N_TEORIA)
    y_teoria = funkcja_teoria(x_teoria)

    ax.plot(
        x_teoria, y_teoria,
        color="black",
        linestyle="-",
        linewidth=2,
        label=etykieta_teorii,
        zorder=10
    )

    # Tytuł i opisy osi
    ax.set_title(f"{opis}, bin = {bin_width}")
    ax.set_xlabel(xlabel, fontsize=13)
    ax.set_ylabel(ylabel, fontsize=13)

    ax.legend()
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)

    # Zakresy osi
    ax.set_xlim(*x_lim)
    ax.set_ylim(bottom=0)

    fig.tight_layout()

    # Zapis wykresu do PNG
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

    filepath = FOLDER_WYKRESY / f"{prefix_hist}_bin{bin_width}.png"

    fig.savefig(filepath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {filepath}")


def main():

    rysuj_histogram(
        "histogram_s_uniform", P_s, BIN_S,
        r"$s$", r"$P(s)$",
        "Rozkład znormalizowanych odstępów energetycznych",
        r"Poisson: $P(s)=e^{-s}$", X_LIM_S
    )

    rysuj_histogram(
        "hist_histogram_uniform", P_r, BIN_R,
        r"$\tilde{r}$", r"$P(\tilde{r})$",
        "Rozkład gap ratio",
        r"Poisson: $P(\tilde{r})=2/(1+\tilde{r})^2$", X_LIM_R
    )

    plt.show()


if __name__ == "__main__":
    main()