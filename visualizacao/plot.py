"""Paradoxo de Simpson nos pinguins de Palmer.

Relação entre comprimento e profundidade do bico: negativa quando todos os
pinguins são analisados juntos, mas positiva dentro de cada espécie.

Uso:  python visualizacao/plot.py
Saída: visualizacao/vis-pinguins.svg e visualizacao/vis-pinguins.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "dados" / "penguins.csv"
# Fonte: https://github.com/allisonhorst/palmerpenguins
URL = "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"

CORES = {"Adelie": "#E08214", "Chinstrap": "#8E44AD", "Gentoo": "#1B8A8A"}
NOMES = {"Adelie": "Adélie", "Chinstrap": "Barbicha", "Gentoo": "Gentoo"}
CINZA = "#4D4D4D"


def carregar() -> pd.DataFrame:
    if DADOS.exists():
        df = pd.read_csv(DADOS)
    else:
        df = pd.read_csv(URL)
        DADOS.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(DADOS, index=False)
    return df.dropna(subset=["bill_length_mm", "bill_depth_mm", "species"])


def ajuste(x: pd.Series, y: pd.Series):
    """Retorna (inclinação, intercepto, correlação de Pearson)."""
    a, b = np.polyfit(x, y, 1)
    return a, b, np.corrcoef(x, y)[0, 1]


def main() -> None:
    df = carregar()
    x_col, y_col = "bill_length_mm", "bill_depth_mm"

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#999999",
        "axes.labelcolor": "#333333",
        "xtick.color": "#555555",
        "ytick.color": "#555555",
        "svg.fonttype": "none",
    })

    fig, ax = plt.subplots(figsize=(10, 6.4))
    ax.grid(color="#E6E6E6", linewidth=0.8)
    ax.set_axisbelow(True)

    # Pontos por espécie
    for esp, grupo in df.groupby("species"):
        ax.scatter(grupo[x_col], grupo[y_col], s=26, color=CORES[esp],
                   alpha=0.55, edgecolor="white", linewidth=0.4, zorder=2)

    # Tendência geral (ignorando a espécie)
    a, b, r_total = ajuste(df[x_col], df[y_col])
    xs = np.array([df[x_col].min() - 0.5, df[x_col].max() + 0.5])
    ax.plot(xs, a * xs + b, color=CINZA, linestyle=(0, (6, 4)), linewidth=2.2, zorder=3)
    ax.annotate(
        f"Todos juntos: r = {r_total:+.2f}\n(tendência negativa)",
        xy=(57.0, a * 57.0 + b), xytext=(53.6, 13.4),
        fontsize=11.5, color=CINZA, fontweight="bold", ha="left",
        arrowprops=dict(arrowstyle="->", color=CINZA, lw=1.3),
    )

    # Tendência dentro de cada espécie + rótulo direto (sem legenda separada)
    rotulos = {  # posição do texto (x, y) escolhida para não sobrepor pontos
        "Adelie": (32.3, 21.0),
        "Chinstrap": (56.0, 21.3),
        "Gentoo": (33.0, 14.2),
    }
    for esp, grupo in df.groupby("species"):
        a_g, b_g, r_g = ajuste(grupo[x_col], grupo[y_col])
        xg = np.array([grupo[x_col].min(), grupo[x_col].max()])
        ax.plot(xg, a_g * xg + b_g, color=CORES[esp], linewidth=3, zorder=4,
                solid_capstyle="round")
        tx, ty = rotulos[esp]
        ax.text(tx, ty, f"{NOMES[esp]} (n={len(grupo)})\nr = {r_g:+.2f}",
                color=CORES[esp], fontsize=11.5, fontweight="bold", va="center")

    ax.set_xlabel("Comprimento do bico (mm)")
    ax.set_ylabel("Profundidade do bico (mm)")
    ax.set_xlim(31, 61)
    ax.set_ylim(12.5, 22)

    fig.suptitle(
        "Bico mais longo, bico mais raso? Só se você misturar as espécies",
        x=0.07, ha="left", fontsize=16, fontweight="bold", color="#222222",
    )
    ax.set_title(
        "Entre todos os pinguins de Palmer a correlação é negativa (linha tracejada); "
        "dentro de cada espécie ela é positiva\n(linhas coloridas) — um exemplo de paradoxo "
        "de Simpson.",
        loc="left", fontsize=11, color="#555555", pad=12,
    )
    fig.text(0.07, 0.015,
             "Dados: palmerpenguins (Gorman, Williams & Fraser, 2014), "
             f"{len(df)} pinguins, Arquipélago Palmer, Antártida, 2007–2009.",
             fontsize=9, color="#777777")

    fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.12)
    for ext in ("svg", "png"):
        fig.savefig(AQUI / f"vis-pinguins.{ext}", dpi=200)
    print(f"r geral = {r_total:+.3f}")


if __name__ == "__main__":
    main()
