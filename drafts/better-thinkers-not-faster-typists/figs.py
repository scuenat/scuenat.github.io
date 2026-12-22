"""Figure for "Better Thinkers, Not Faster Typists". A schematic, our own: it shows no data.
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
        fig.savefig(f"figures/fig01.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    fig01()
