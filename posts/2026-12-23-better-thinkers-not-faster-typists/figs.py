"""Figures for "Better Thinkers, Not Faster Typists". Figures 1 and 3 are schematics, our own.
Figure 2 plots the three averages reported by Becker et al. (2025), arXiv:2507.09089.
Run: python figs.py
Written twice: a vector SVG (used in the page) and a 400 dpi PNG (card image)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys, pathlib  # house figure style: _figstyle/house.py at the site root
sys.path.insert(0, str(next(p / "_figstyle" for p in pathlib.Path(__file__).resolve().parents if (p / "_figstyle").is_dir())))
import house; house.apply()
from house import NAVY, NAVY_T, AMBER, AMBER_T, INK, MUTED, FAINT, PANEL
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"savefig.dpi": 400, "savefig.bbox": "tight", "savefig.pad_inches": 0.35,
                     "svg.fonttype": "path"})


def fig01():
    """The pin factory then (eighteen operations, people) and now (one operation left)."""
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.6); ax.axis("off")
    ax.text(0.05, 4.3, "A finer pin factory", fontsize=14, weight="bold", color=INK)
    step, w = 10.4 / 18, 0.44

    def row(y, label, person):
        ax.text(0.05, y + 0.82, label, fontsize=10.5, color=MUTED, va="center")
        for i in range(18):
            c, tint = (AMBER, AMBER_T) if person(i) else (NAVY, NAVY_T)
            ax.add_patch(FancyBboxPatch((0.05 + i * step, y), w, 0.5, boxstyle="round,pad=0,rounding_size=0.07",
                                        fc=tint, ec=c, lw=1.6))

    row(2.65, "1776, making a pin: about eighteen operations, done by people", lambda i: True)
    row(1.15, "Today, making software with AI agents: the machines do the rest", lambda i: i == 17)
    house.note(ax, 7.6, 0.3, "the last one left: approve", xy=(0.05 + 17 * step + w / 2, 1.08), ha="center")
    for ext in ("svg", "png"):
        fig.savefig(f"figures/fig01.{ext}")
    plt.close(fig)


def fig02():
    """Expected, felt and measured change in task time with AI (Becker et al. 2025, abstract)."""
    fig, ax = plt.subplots(figsize=(9.5, 4.0))
    names = ["Expected, before", "Felt, afterwards", "Measured"]
    vals = [-24, -20, 19]
    ax.barh([2, 1, 0], vals, height=0.52, color=[NAVY, NAVY, AMBER])
    ax.axvline(0, color=INK, lw=1)
    for y, v in zip([2, 1, 0], vals):
        ax.text(v + (0.8 if v > 0 else -0.8), y, f"{abs(v)}% {'more time' if v > 0 else 'less time'}",
                ha="left" if v > 0 else "right", va="center", fontsize=11, weight="bold", color=INK)
    ax.set_yticks([2, 1, 0]); ax.set_yticklabels(names, fontsize=11)
    ax.set_xlim(-36, 32); ax.set_ylim(-0.5, 2.6)
    ax.set_xticks([]); ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_title("Time to finish a task, with AI", fontsize=14, weight="bold", loc="left", color=INK)
    house.note(ax, 12, 1.45, "it felt fast", xy=(0.6, 1.0), ha="center")
    for ext in ("svg", "png"):
        fig.savefig(f"figures/fig02.{ext}")
    plt.close(fig)


def fig03():
    """Two gaps: need to promise (understanding), promise to code (proof)."""
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.4); ax.axis("off")
    ax.text(0.05, 4.1, "Two gaps, two kinds of work", fontsize=14, weight="bold", color=INK)
    w, y, h = 2.3, 1.45, 1.6
    boxes = [
        (0.05, "What people\nneed", "partly unsaid,\nalways moving", AMBER, AMBER_T),
        (4.1, "What we\npromise", "the contract,\nwritten down", FAINT, PANEL),
        (8.15, "What the\ncode does", "written and run\nby machines", NAVY, NAVY_T),
    ]
    for x, title, sub, ec, fc in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.18", fc=fc, ec=ec, lw=1.6))
        ax.text(x + w / 2, y + 1.08, title, ha="center", va="center", fontsize=12, weight="bold", color=INK)
        ax.text(x + w / 2, y + 0.4, sub, ha="center", va="center", fontsize=9.5, color=MUTED)
    mid = y + h / 2
    ax.plot([2.45, 4.0], [mid, mid], color=AMBER, lw=2.6, ls=(0, (3, 2)))
    ax.plot([6.5, 8.05], [mid, mid], color=NAVY, lw=2.6)
    ax.text(3.225, mid + 0.18, "closed by\nunderstanding", ha="center", va="bottom", fontsize=9.5, weight="bold", color=AMBER)
    ax.text(7.275, mid + 0.18, "closed by\na proof", ha="center", va="bottom", fontsize=9.5, weight="bold", color=NAVY)
    house.note(ax, 3.225, 0.55, "the engineer moves here", xy=(3.225, mid - 0.12), ha="center")
    for ext in ("svg", "png"):
        fig.savefig(f"figures/fig03.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    fig01(); fig02(); fig03()
