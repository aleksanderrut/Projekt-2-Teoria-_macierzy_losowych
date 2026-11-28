from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Folder z wynikami
FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)
FOLDER_WYKRESY = FOLDER.parent / "plots"

# PARAMETRY
L_VALUES = [20, 50, 100, 500, 1000]
R = 200

# Skala logarytmiczna osi X
LOG_X = True

# Zakresy osi
X_LIM = (1e-6, 1.0)
Y_LIM = (0.35, 0.56)

# Wygląd wykresu
ROZMIAR_PUNKTOW = 7
GRUBOSC_LINII = 1.5


def main():
    filename = "r_mean_mix_GOE.data"
    L, eta, ln_eta, r_mean, R_values = np.loadtxt(FOLDER / filename, ndmin=2).T

    fig, ax = plt.subplots(figsize=(10, 6))

    for L_wybrane in L_VALUES:
        mask = L == L_wybrane
        if not np.any(mask):
            print(f"Brak danych dla L = {L_wybrane}")
            continue

        x = eta[mask]
        y = r_mean[mask]
        kolejnosc = np.argsort(x)

        ax.plot(
            x[kolejnosc], y[kolejnosc],
            linestyle="-",
            marker="o",
            markersize=ROZMIAR_PUNKTOW,
            linewidth=GRUBOSC_LINII,
            label=f"L = {L_wybrane}"
        )

    # Wartości teoretyczne
    r_goe = 4 - 2 * np.sqrt(3)
    r_poisson = 2 * np.log(2) - 1

    ax.axhline(
        r_goe,
        color="black",
        linestyle="-",
        linewidth=2,
        label=rf"GOE: $\langle\tilde{{r}}\rangle=4-2\sqrt{{3}}\approx {r_goe:.6f}$"
    )

    ax.axhline(
        r_poisson,
        color="black",
        linestyle="--",
        linewidth=2,
        label=rf"Poisson: $\langle\tilde{{r}}\rangle=2\ln 2-1\approx {r_poisson:.6f}$"
    )

    if LOG_X:
        ax.set_xscale("log")

    ax.set_title(rf"Średnie gap ratio w funkcji $\eta$, R = {R}")
    ax.set_xlabel(r"$\eta$", fontsize=13)
    ax.set_ylabel(r"$\langle\tilde{r}\rangle$", fontsize=13)

    ax.set_xlim(*X_LIM)
    ax.set_ylim(*Y_LIM)

    ax.legend()
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)

    fig.tight_layout()

    # Zapis wykresu do PNG
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)
    suffix = "logx" if LOG_X else "linx"
    filepath = FOLDER_WYKRESY / f"r_mean_Poisson_GOE_R{R}_{suffix}.png"

    fig.savefig(filepath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {filepath}")

    plt.show()


if __name__ == "__main__":
    main()