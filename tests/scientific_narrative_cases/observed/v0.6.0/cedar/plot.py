"""Plot the paired synthetic replay counts. Run in the directory with paired.csv."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# Design constants from lab.md. The group totals and all outcomes come from CSV.
GROUPS = {"early": "5–90 s", "late": "110–240 s"}
COLUMNS = ("both", "gated_only", "fixed_only", "neither")
DPI = 635  # 25 pixels/mm
INK = "#172B3B"
SLATE = "#405569"
RULE = "#C5D0D9"
TEAL = "#006966"
RUST = "#A4400A"


def read_counts(path):
    result = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            name = row["onset"]
            if name not in GROUPS or name in result:
                raise ValueError(f"Unexpected or duplicate onset group: {name}")
            counts = {column: int(row[column]) for column in COLUMNS}
            if min(counts.values()) < 0 or sum(counts.values()) == 0:
                raise ValueError(f"Invalid counts for {name}")
            result[name] = counts
    if result.keys() != GROUPS.keys():
        raise ValueError("Both onset groups are required.")
    return result


def plot(rows):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                         "text.color": INK, "xtick.color": SLATE})
    fig = plt.figure(figsize=(88 / 25.4, 76 / 25.4), dpi=DPI, facecolor="white")

    def label(x, y, s, **options):
        options.setdefault("ha", "center")
        fig.text(x, y, s, va="center", **options)

    def line(y, color=RULE):
        fig.add_artist(Line2D([.025, .975], [y, y], transform=fig.transFigure,
                              color=color, linewidth=.68))

    label(.025, .949, "Synthetic replay", weight="bold", ha="left", size=9)
    ax = fig.add_axes([.251, .512, .705, .35])
    ax.set(xlim=(0, 100), ylim=(-.5, 1.65), yticks=[], xticks=[0, 25, 50, 75, 100])
    ax.tick_params(axis="x", length=0, pad=3.3, labelsize=7.5)
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color(RULE)
    ax.spines["bottom"].set_linewidth(.7)
    ax.grid(axis="x", color="#DFE5EA", linewidth=.58)
    ax.set_axisbelow(True)
    ax.set_xlabel("Pulses detected within each group (%)", labelpad=3.8,
                  fontsize=8, color=INK)

    styles = {"Gated": dict(marker="o", mec=TEAL, mfc=TEAL, ms=5.9),
              "Fixed": dict(marker="s", mec=RUST, mfc="white", ms=5.2)}
    keys = [Line2D([], [], linestyle="none", mew=1.2, label=name, **style)
            for name, style in styles.items()]
    fig.legend(handles=keys, loc="center right", bbox_to_anchor=(.976, .949),
               ncol=2, frameon=False, fontsize=8, columnspacing=1,
               handlelength=.95, handletextpad=.4, borderaxespad=0)
    line(.896, SLATE)

    # Within each group, a record in "both" contributes to both marginals.
    for i, (group, time_range) in enumerate(GROUPS.items()):
        row = rows[group]
        n = sum(row.values())
        y = 1 - i
        ax.text(-.316, y + .115, group.title(), transform=ax.get_yaxis_transform(),
                va="center", fontsize=8.4, weight="bold")
        ax.text(-.316, y - .209, time_range, transform=ax.get_yaxis_transform(),
                va="center", color=SLATE, fontsize=7.4)
        hits = {name: row["both"] + row[name.lower() + "_only"] for name in styles}
        rates = [100 * count / n for count in hits.values()]
        ax.plot(rates, [y, y], color="#869BAA", lw=1.45, zorder=2)
        for (name, count), rate in zip(hits.items(), rates):
            ax.plot(rate, y, mew=1.2, clip_on=False, zorder=3, **styles[name])
            ax.annotate(f"{count}/{n}", xy=(rate, y), xytext=(0, 6.3),
                        textcoords="offset points", ha="center", va="bottom",
                        size=7.9, weight="bold", color=styles[name]["mec"])

    # Preserve all four paired cells, including the inconsistency with lab.md.
    conflict = rows["early"]["fixed_only"] > 0
    line(.374, SLATE)
    label(.025, .321, "Onset", weight="bold", ha="left")
    xs = [.268, .455, .677, .891]
    for x, heading in zip(xs, ["Both", "Gated only", "Fixed only", "Neither"]):
        label(x, .321, heading, size=7.55, weight="bold")
    line(.273)
    for i, name in enumerate(GROUPS):
        y = .223 - i * .091
        label(.025, y, name.title(), ha="left")
        for x, key in zip(xs, COLUMNS):
            flagged = conflict and name == "early" and key == "fixed_only"
            label(x, y, str(rows[name][key]) + ("†" if flagged else ""),
                  weight="bold" if flagged else "normal", size=8.25)
    line(.083)
    if conflict:
        label(.025, .039, "† Inconsistent with the shared sample at 60 s.",
              ha="left", size=7.55, color=SLATE)
    fig.savefig("figure.png", dpi=DPI, facecolor="white", bbox_inches=None)
    plt.close(fig)


if __name__ == "__main__":
    plot(read_counts(Path("paired.csv")))
