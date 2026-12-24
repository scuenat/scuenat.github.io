"""Figures for "The Anomaly That Asks". Both are schematics, our own.
Figure 2 follows an image from Nicholas of Cusa, On Learned Ignorance (1440), I.3.
Run: python figs.py
Written twice: a vector SVG (used in the page) and a 400 dpi PNG (card image)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys, pathlib  # house figure style: _figstyle/house.py at the site root
sys.path.insert(0, str(next(p / "_figstyle" for p in pathlib.Path(__file__).resolve().parents if (p / "_figstyle").is_dir())))
import house; house.apply()
from house import NAVY, NAVY_T, AMBER, INK, MUTED
import numpy as np

plt.rcParams.update({"savefig.dpi": 400, "savefig.bbox": "tight", "savefig.pad_inches": 0.35,
                     "svg.fonttype": "path"})


def save(fig, name):
    for ext in ("svg", "png"):
        fig.savefig(f"figures/{name}.{ext}")
    plt.close(fig)


def fig01():
    """An even line, a tremor, and a point on it that asks."""
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.set_xlim(0, 10.5); ax.set_ylim(-1.5, 2.9); ax.axis("off")
    x = np.linspace(0.05, 10.45, 4000)
    env = np.exp(-((x - 6.9) / 0.85) ** 2)
    y = 1.15 * env * np.cos(2 * np.pi * (x - 6.9) / 0.62)
    ax.plot(x, y, color=NAVY, lw=2.2, solid_capstyle="round")
    m = env > 0.03
    ax.plot(x[m], y[m], color=AMBER, lw=2.8, solid_capstyle="round")
    ax.plot([6.9], [1.15], "o", ms=11, color=INK, zorder=5)
    ax.text(0.05, 2.6, "The anomaly", fontsize=14, weight="bold", color=INK)
    ax.text(0.05, 0.22, "the void: even, everywhere the same", fontsize=11, color=MUTED)
    ax.text(6.9, -1.42, "a small unevenness", fontsize=11, color=MUTED, ha="center")
    house.note(ax, 8.9, 2.2, "here, someone asks why", xy=(7.05, 1.24), ha="center")
    save(fig, "fig01")


def fig02():
    """Inscribed polygons: closer to the circle with every side, never the circle."""
    fig, ax = plt.subplots(figsize=(10.5, 4.9))
    ax.set_xlim(0, 10.5); ax.set_ylim(-0.4, 4.5); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0.05, 4.2, "More sides, never the circle", fontsize=14, weight="bold", color=INK)
    r, cy, t = 1.3, 2.2, np.linspace(0, 2 * np.pi, 720)
    for cx, n in ((1.5, 6), (5.0, 12), (8.5, 48)):
        a = np.pi / 2 + 2 * np.pi * np.arange(n + 1) / n
        ax.fill(cx + r * np.cos(a), cy + r * np.sin(a), fc=NAVY_T, ec=NAVY, lw=1.4)
        ax.plot(cx + r * np.cos(t), cy + r * np.sin(t), color=AMBER, lw=1.6)
        share = 100 * n / (2 * np.pi) * np.sin(2 * np.pi / n)
        ax.text(cx, cy + 0.15, f"{n} sides", ha="center", va="center", fontsize=12, weight="bold", color=INK)
        ax.text(cx, cy - 0.2, f"{share:.{1 if share > 99 else 0}f}% covered", ha="center", va="center", fontsize=10.5, color=MUTED)
    house.note(ax, 6.2, 0.0, "so close, and still made of straight lines", xy=(8.0, 0.93), ha="center")
    save(fig, "fig02")


if __name__ == "__main__":
    fig01(); fig02()
