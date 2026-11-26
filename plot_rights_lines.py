"""Line chart (labels in Brazilian Portuguese): the 4 human rights that worsened
most worldwide since 2005-07.

One line per CIRIGHTS practice indicator, as the average across countries in %
of the scale maximum, smoothed with a trailing 3-year mean and shown as the
change from the 2005-07 average. With a trailing window, 2007 is exactly the
baseline and 2022 is the 2020-22 average. The other rights are drawn in
gray for context. The largest gains are not highlighted: the top one after
torture (occupational safety) rests on a single-year jump in 2020 that
reversed in 2021, so it is not a reliable trend.

Run: uv run --with pandas --with matplotlib python plot_rights_lines.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).parent
CIRIGHTS = ROOT / "cirights.csv"
OUT = ROOT / "vis-rights-lines"

FIRST, LAST = 2005, 2022
EARLY = (2005, 2007)  # baseline period

# CIRIGHTS practice indicators -> scale maximum. Composite indices and law
# indicators are left out, as is Human Trafficking: it has a value for only one
# country after 2020.
RIGHTS = {
    "Disappearances": 2,
    "Extrajudicial Killings": 2,
    "Political Imprisonment": 2,
    "Torture": 2,
    "Freedom of Assembly and Association": 2,
    "Freedom of Foreign Movement": 2,
    "Freedom of Domestic Movement": 2,
    "Freedom of Speech": 2,
    "Electoral Self-determination": 2,
    "Religious Freedom": 2,
    "Judicial Independence": 2,
    "Right to a Fair Trial": 3,
    "Human Rights NGO Freedom": 3,
    "Union Rights": 2,
    "Collective Bargaining": 2,
    "Limitations on Work Hours": 2,
    "Forced Labor": 2,
    "Child Labor": 2,
    "Minimum Wage": 2,
    "Occupational Safety and Health": 2,
    "Women's Economic Rights": 3,
    "Women's Political Rights": 3,
    "Women's Social Rights": 3,
}
N = 4  # lines highlighted

PT = {
    "Disappearances": "Proteção contra desaparecimentos",
    "Extrajudicial Killings": "Proteção contra execuções extrajudiciais",
    "Political Imprisonment": "Proteção contra prisão política",
    "Torture": "Proteção contra tortura",
    "Freedom of Assembly and Association": "Liberdade de reunião e associação",
    "Freedom of Foreign Movement": "Liberdade de circulação internacional",
    "Freedom of Domestic Movement": "Liberdade de circulação interna",
    "Freedom of Speech": "Liberdade de expressão",
    "Electoral Self-determination": "Autodeterminação eleitoral",
    "Religious Freedom": "Liberdade religiosa",
    "Judicial Independence": "Independência judicial",
    "Right to a Fair Trial": "Direito a julgamento justo",
    "Human Rights NGO Freedom": "Liberdade para ONGs de direitos humanos",
    "Union Rights": "Direitos sindicais",
    "Collective Bargaining": "Negociação coletiva",
    "Limitations on Work Hours": "Limites à jornada de trabalho",
    "Forced Labor": "Proteção contra trabalho forçado",
    "Child Labor": "Proteção contra trabalho infantil",
    "Minimum Wage": "Salário mínimo",
    "Occupational Safety and Health": "Saúde e segurança no trabalho",
    "Women's Economic Rights": "Direitos econômicos das mulheres",
    "Women's Political Rights": "Direitos políticos das mulheres",
    "Women's Social Rights": "Direitos sociais das mulheres",
}

# categorical slots 1-4 in their validated order; each panel uses them by rank
COLORS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]
SURFACE, INK, INK_2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
OTHER = "#d6d4cd"


def yearly() -> pd.DataFrame:
    df = pd.read_csv(CIRIGHTS)
    df = df[df["year"].between(FIRST, LAST)]
    levels = pd.DataFrame({r: df.groupby("year")[r].mean() / top * 100 for r, top in RIGHTS.items()})
    smooth = levels.rolling(3).mean().dropna()  # trailing: year Y averages Y-2..Y
    return smooth - levels.loc[EARLY[0]:EARLY[1]].mean()


def signed(v: float) -> str:
    return f"{v:+.0f}".replace("-", "−") if round(v) else "0"


def panel(ax, change: pd.DataFrame, rights: list[str]) -> None:
    ax.set_facecolor(SURFACE)
    for side in ax.spines:
        ax.spines[side].set_visible(False)

    for right in change.columns.difference(rights):
        ax.plot(change.index, change[right], color=OTHER, lw=1, solid_capstyle="round", zorder=2)

    ends = change[rights].iloc[-1]
    order = ends.sort_values().index
    label_y = ends.copy()
    for prev, cur in zip(order, order[1:]):  # keep end labels at least 2.4 points apart
        label_y[cur] = max(label_y[cur], label_y[prev] + 2.4)
    label_y += ends.mean() - label_y.mean()  # center the stack on the line ends instead of drifting up
    for right, color in zip(rights, COLORS):
        ax.plot(change.index, change[right], color=color, lw=2.5, solid_capstyle="round", zorder=3)
        ax.scatter(change.index[-1], ends[right], s=36, color=color, edgecolor=SURFACE, linewidth=1.5, zorder=4)
        # a colored key beside each label ties it to its line where line ends are close
        ax.scatter(change.index[-1] + 0.55, label_y[right], s=36, color=color, clip_on=False, zorder=4)
        ax.text(change.index[-1] + 0.85, label_y[right], f"{PT[right]}  {signed(ends[right])}",
                va="center", fontsize=9, color=INK)

    ax.axhline(0, color=AXIS, lw=1.2, zorder=1)
    ax.set_xlim(change.index[0] - 0.3, LAST + 0.3)
    ax.set_xticks(range(2007, LAST + 1, 3))
    ax.set_ylim(-26, 16)
    ax.grid(axis="y", color=GRID, lw=1, zorder=0)
    ax.tick_params(colors=MUTED, length=0, labelsize=9.5)
    ax.yaxis.set_major_formatter(lambda v, _: signed(v))


def main() -> None:
    change = yearly()
    final = change.iloc[-1].sort_values()
    worst = list(final.index[:N])

    plt.rcParams.update({"font.family": "sans-serif", "text.color": INK})
    fig = plt.figure(figsize=(12, 7.2), facecolor=SURFACE)
    ax = fig.add_axes((0.09, 0.12, 0.6, 0.66))  # room on the right for the end labels
    panel(ax, change, worst)
    ax.set_ylabel(f"Variação desde {EARLY[0]}–{str(EARLY[1])[2:]}, em pontos\n(% da melhor avaliação possível)",
                  color=INK_2, fontsize=9.5)

    fig.text(0.04, 0.95, f"Os {N} direitos humanos que mais pioraram no mundo são trabalhistas",
             fontsize=15, fontweight="bold")
    fig.text(0.04, 0.925, f"Média de ~190 países, como variação em relação a {EARLY[0]}–{str(EARLY[1])[2:]} "
             "(média móvel dos 3 anos anteriores).\nAs linhas cinza são os outros "
             f"{len(change.columns) - N} direitos avaliados, mostrados como contexto.",
             fontsize=10.5, color=INK_2, va="top", linespacing=1.4)
    fig.text(0.04, 0.02, "Fonte: CIRIGHTS v3.12.10.24. Cada direito é pontuado de 0–2 ou 0–3 e convertido em % "
             "do máximo antes da média.\nTráfico de pessoas excluído (sem dados após 2020).",
             fontsize=8, color=MUTED, linespacing=1.5)

    for ext in ("svg", "png"):
        fig.savefig(OUT.with_suffix(f".{ext}"), dpi=200, facecolor=SURFACE)
    print("worst:", final[worst].round(1).to_dict())


if __name__ == "__main__":
    main()
