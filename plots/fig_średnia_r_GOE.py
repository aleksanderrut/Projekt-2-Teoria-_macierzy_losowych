from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Folder z wynikami
FOLDER = Path(
    r"C:\Users\aleks\Desktop\PWR\Kwantowe układy wielu cząstek z elementami kwantowej fizyki statystycznej\Projekt 2 Teoria macierzy losowych\data"
)

# Folder na wykresy
FOLDER_WYKRESY = FOLDER.parent / "plots"

# Nazwa pliku z danymi
PLIK = "r_mean_GOE.data"

# Ustawienia wykresu
LOG_X = True          # True -> oś X logarytmiczna
POKAZ_R = True        # czy dopisać w legendzie liczbę realizacji
X_LABEL = r"$L$"
Y_LABEL = r"$\langle \tilde{r} \rangle$"

# Zakres osi
X_LIM = None          # np. (3, 1000)
Y_LIM = (0.35, 0.60)

# Wygląd danych numerycznych
MARKER = "o"
MARKERSIZE = 6
LINEWIDTH = 1.8

# Wygląd linii analitycznej
LINEWIDTH_ANALITYCZNA = 2.2

# Wartość analityczna dla GOE
R_GOE_ANALITYCZNE = 4 - 2 * np.sqrt(3)

def main():
    filepath = FOLDER / PLIK

    # Wczytanie danych
    data = np.loadtxt(filepath, ndmin=2)

    L = data[:, 0]
    lnL = data[:, 1]
    r_mean = data[:, 2]
    R = data[:, 3]

    fig, ax = plt.subplots(figsize=(10, 6))

    # Etykieta danych numerycznych
    if POKAZ_R:
        R_unique = np.unique(R.astype(int))
        if len(R_unique) == 1:
            etykieta_num = f"Dane numeryczne, R = {R_unique[0]}"
        else:
            etykieta_num = "Dane numeryczne"
    else:
        etykieta_num = "Dane numeryczne"

    # Dane numeryczne: linia z punktami
    ax.plot(
        L,
        r_mean,
        marker=MARKER,
        markersize=MARKERSIZE,
        linewidth=LINEWIDTH,
        label=etykieta_num
    )

    # Linia analityczna
    ax.axhline(
        R_GOE_ANALITYCZNE,
        color="black",
        linestyle="-",
        linewidth=LINEWIDTH_ANALITYCZNA,
        label=rf"Analityczne: $\langle \tilde{{r}} \rangle_{{\mathrm{{GOE}}}} = 4 - 2\sqrt{{3}} \approx {R_GOE_ANALITYCZNE:.3f}$"
    )

    # Oś X logarytmiczna
    if LOG_X:
        ax.set_xscale("log")

    # Opisy osi i tytuł
    ax.set_xlabel(X_LABEL, fontsize=13)
    ax.set_ylabel(Y_LABEL, fontsize=13)
    ax.set_title(r"Średnie gap ratio dla GOE, $R=1000$ dla $L\leq500$, $R=500$ dla $L>500$")

    # Zakresy osi
    if X_LIM is not None:
        ax.set_xlim(*X_LIM)
    if Y_LIM is not None:
        ax.set_ylim(*Y_LIM)

    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()

    # Zapis wykresu
    FOLDER_WYKRESY.mkdir(parents=True, exist_ok=True)

    suffix = "_logx" if LOG_X else "_linx"
    outpath = FOLDER_WYKRESY / f"r_mean_GOE{suffix}.png"

    fig.savefig(outpath, dpi=300, bbox_inches="tight")
    print(f"Zapisano wykres: {outpath}")

    plt.show()

if __name__ == "__main__":
    main()