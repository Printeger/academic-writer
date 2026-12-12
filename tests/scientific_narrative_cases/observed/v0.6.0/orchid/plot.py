"""Plot the paired synthetic replay counts. Run beside paired.csv with Python 3."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WIDTH_MM = 88
HEIGHT_MM = 67
DPI = 508  # Exactly 20 pixels per mm
GROUPS = {"early": "5–90 s", "late": "110–240 s"}  # Onset ranges from lab.md
FIELDS = ("gated_only", "fixed_only", "both", "neither")
COLORS = {"gated": "#006B75", "fixed": "#A7481C"}
INK, MUTED, GRID = "#172F42", "#415668", "#C7D2DC"


def read_counts():
    counts = {}
    with Path("paired.csv").open(newline="", encoding="utf8") as source:
        for row in csv.DictReader(source):
            group = row["onset"]
            values = {name: int(row[name]) for name in FIELDS}
            if group in counts or min(values.values()) < 0 or not sum(values.values()):
                raise ValueError(f"Check paired outcome counts for {group}")
            counts[group] = values
    if counts.keys() != GROUPS.keys():
        raise ValueError("Expected one early row and one late row")
    return counts


def plot(counts):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                         "savefig.bbox": None, "savefig.pad_inches": 0})
    fig = plt.figure(figsize=(WIDTH_MM/25.4, HEIGHT_MM/25.4), dpi=DPI)
    # Position labels in print points. Bars share a linear 0–100% scale.
    w, h = fig.get_size_inches() * 72
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, w), ylim=(h, 0))
    ax.set_axis_off()

    def label(x, y, s, align="left", size=8, color=INK, bold=False):
        ax.text(x, y, s, va="center", ha=align, fontsize=size, color=color,
                weight="bold" if bold else "normal")

    label(4, 10, "Pulse detection in synthetic pond records", size=9.4, bold=True)
    x0, x1 = 80, w - 37
    for p in range(0, 101, 25):
        x = x0 + (x1 - x0) * p / 100
        ax.vlines(x, 27, 87, lw=0.55, colors=GRID, zorder=0)
        label(x, 96, f"{p}%", "center", 7.4, MUTED)

    for name, y in zip(GROUPS, (40, 74)):
        row = counts[name]
        total = sum(row.values())
        label(4, y-6, name.title(), bold=True)
        label(4, y+5, GROUPS[name], size=7.3, color=MUTED)
        for schedule, yy in (("gated", y-6.5), ("fixed", y+6.5)):
            n = row["both"] + row[schedule + "_only"]
            label(x0-5, yy, schedule.title(), "right", 7.7, COLORS[schedule])
            ax.barh(yy, (x1-x0)*n/total, height=8.6, left=x0,
                    color=COLORS[schedule], linewidth=0)
            label(w-4, yy, f"{n}/{total}", "right", 7.9, bold=True)

    # The marginal rates alone hide the three incompatible pairs.
    centers = (85, 139, 184, 225)
    ax.hlines([106, 124, 158], 4, w-4, color=GRID, lw=0.55)
    label(4, 115, "Onset", size=7.7, bold=True)
    for key, x in zip(FIELDS, centers):
        label(x, 115, key.replace("_", " ").capitalize(), "center", 7.6, bold=True)
    flag = counts["early"]["fixed_only"] > 0
    for name, y in zip(GROUPS, (133, 148)):
        label(4, y, name.title())
        for key, x in zip(FIELDS, centers):
            mark = flag and name == "early" and key == "fixed_only"
            label(x, y, str(counts[name][key]) + ("†" if mark else ""),
                  "center", bold=mark)
    if flag:
        label(4, 168, "† Both schedules sample at 60 s, the only fixed", size=7.6,
              color=MUTED)
        label(4, 179, "   reading that could capture an early pulse.", size=7.6,
              color=MUTED)
    fig.savefig("figure.png", dpi=DPI, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    plot(read_counts())
