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
MODE = "MIx" # "GOE", "MIX", "BOTH"

L_VALUES = [2, 3, 4, 7, 10, 80, 200]
R_GOE = 1000

L_MIX = 500
ETA_VALUES = [1e-5, 1e-4, 5e-4, 1e-2]
R_MIX = 200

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


def P_s_GOE(s):
    return (np.pi / 2) * s * np.exp(-np.pi * s**2 / 4)


def P_r_GOE(r):
    return (27 / 4) * (r**2 + r) / (1 + r + r**2)**(5 / 2)


def P_s_Poisson(s):
    return np.exp(-s)


def P_r_Poisson(r):
    return 2 / (1 + r)**2


def rysuj_histogram(tryb, zmienna, bin_width, xlabel, ylabel,
                    opis, funkcja_GOE, funkcja_Poisson,
                    etykieta_GOE, etykieta_Poisson, x_lim):

    fig, ax = plt.subplots(figsize=(10, 6))
    kolory = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    if tryb == "GOE":
        prefix_hist = f"histogram_{zmienna}_GOE"
        R = R_GOE
        values = L_VALUES
    else:
        prefix_hist = f"histogram_{zmienna}_mix"
        R = R_MIX
        values = ETA_VALUES

        pliki = {
            float(p.name.split("_eta")[1].split("_R")[0]): p
            for p in FOLDER.glob(
                f"{prefix_hist}_L{L_MIX}_eta*_R{R}_bin{bin_width}.data"
            )
        }

    for i, value in enumerate(values):

        if tryb == "GOE":
            L = value
            if zmienna == "r" and L < 3:
                continue

            filename = f"{prefix_hist}_L{L}_R{R}_bin{bin_width}.data"
            filepath = FOLDER / filename
            etykieta = f"L = {L}"
        else:
            eta = value
            filepath = pliki[eta]
            etykieta = rf"$\eta = {eta:g}$"

        x, y = np.loadtxt(filepath, ndmin=2).T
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
            label=etykieta,
            zorder=3
        )

    # Rozkłady teoretyczne na gęstej siatce od zera
    x_max = min(x_lim[1], 1) if zmienna == "r" else x_lim[1]
    x_teoria = np.linspace(0, x_max, N_TEORIA)

    ax.plot(
        x_teoria, funkcja_GOE(x_teoria),
        color="black",
        linestyle="-",
        linewidth=2,
        label=etykieta_GOE,
        zorder=10
    )

    if tryb == "MIX":
        ax.plot(
            x_teoria, funkcja_Poisson(x_teoria),
            color="black",
            linestyle="--",
            linewidth=2,
            label=etykieta_Poisson,
            zorder=10
        )

    if tryb == "GOE":
        ax.set_title(f"{opis} GOE, R = {R}, bin = {bin_width}")
        filename_png = f"{prefix_hist}_R{R}_bin{bin_width}.png"
    else:
        ax.set_title(f"{opis}, L = {L_MIX}, R = {R}, bin = {bin_width}")
        filename_png = f"{prefix_hist}_L{L_MIX}_R{R}_bin{bin_width}.png"

    ax.set_xlabel(xlabel, fontsize=13)
    ax.set_ylabel(ylabel, fontsize=13)

    ax.legend()
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)
    ax.set_xlim(*x_lim)
    ax.set_ylim(bottom=0)

    fig.tight_layout()

    # Zapis wykresu do PNG
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)
    filepath = FOLDER_WYKRESY / filename_png
    fig.savefig(filepath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {filepath}")


def main():

    tryby = ["GOE", "MIX"] if MODE == "BOTH" else [MODE]

    for tryb in tryby:

        rysuj_histogram(
            tryb, "s", BIN_S,
            r"$s$", r"$P(s)$",
            "Rozkład odstępów energetycznych",
            P_s_GOE, P_s_Poisson,
            r"Wigner: $P(s)=\frac{\pi}{2}s e^{-\pi s^2/4}$",
            r"Poisson: $P(s)=e^{-s}$",
            X_LIM_S
        )

        rysuj_histogram(
            tryb, "r", BIN_R,
            r"$\tilde{r}$", r"$P(\tilde{r})$",
            "Rozkład gap ratio",
            P_r_GOE, P_r_Poisson,
            r"GOE: $P(\tilde{r})=\frac{27}{4}\frac{\tilde{r}^2+\tilde{r}}{(1+\tilde{r}+\tilde{r}^2)^{5/2}}$",
            r"Poisson: $P(\tilde{r})=\frac{2}{(1+\tilde{r})^2}$",
            X_LIM_R
        )

    plt.show()


if __name__ == "__main__":
    main()