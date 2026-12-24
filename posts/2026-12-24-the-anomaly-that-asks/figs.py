"""Figures for "The Anomaly That Asks". All are schematics, our own.
Figure 3 follows an image from Nicholas of Cusa, On Learned Ignorance (1440), I.3.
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
from matplotlib.patches import Circle, FancyBboxPatch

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
    """Two minds, one far greater, both inside; past each horizon, a question."""
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    ax.set_xlim(0, 10.5); ax.set_ylim(-0.1, 5.1); ax.set_aspect("equal"); ax.axis("off")
    ax.text(0.05, 4.8, "A wider horizon is still a horizon", fontsize=14, weight="bold", color=INK)
    ax.add_patch(FancyBboxPatch((0.1, 0.1), 10.3, 4.3, boxstyle="round,pad=0,rounding_size=0.3", fc=NAVY_T, ec="none"))
    ax.text(0.4, 4.05, "the universe", fontsize=11, color=MUTED, va="center")
    for cx, cy, r, label in ((2.3, 2.1, 0.8, "a mind"), (6.4, 2.25, 1.8, "a far greater mind")):
        ax.add_patch(Circle((cx, cy), r, fc="white", ec=AMBER, lw=2.2))
        ax.plot([cx], [cy], "o", ms=9, color=INK)
        ax.text(cx, cy - 0.3, label, ha="center", va="center", fontsize=11, color=INK)
        for deg in (150, 30, 270):
            a = np.deg2rad(deg)
            ax.text(cx + (r + 0.2) * np.cos(a), cy + (r + 0.2) * np.sin(a), "?", ha="center", va="center",
                    fontsize=13, weight="bold", color=NAVY)
    house.note(ax, 9.3, 0.75, "wider,\nand still inside", xy=(7.88, 1.3), ha="center")
    save(fig, "fig02")


def fig03():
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
    save(fig, "fig03")


def fig04():
    """Two ways to use an answer: stop there, or let it open further questions."""
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.6); ax.axis("off")
    ax.text(0.05, 4.3, "Two ways to use an answer", fontsize=14, weight="bold", color=INK)
    ax.text(0.05, 3.55, "To end the question", fontsize=11, color=MUTED)
    ax.plot([0.3, 4.4], [2.95, 2.95], color=NAVY, lw=2.4)
    ax.plot([4.4, 4.4], [2.7, 3.2], color=NAVY, lw=3.2)
    ax.plot([0.3], [2.95], "o", ms=10, color=NAVY)
    ax.text(4.65, 2.95, "answered", fontsize=11, color=INK, va="center")
    ax.text(0.05, 2.05, "To carry the question further", fontsize=11, color=MUTED)
    ax.plot([0.3, 4.4], [1.15, 1.15], color=AMBER, lw=2.4)
    ax.plot([0.3], [1.15], "o", ms=10, color=AMBER)
    t = np.linspace(0, 1, 100); ease = t * t * (3 - 2 * t)
    for dy in (0.85, 0.28, -0.28, -0.85):
        ax.plot(4.4 + 3.2 * t, 1.15 + dy * ease, color=AMBER, lw=2.0)
        ax.text(7.8, 1.15 + dy, "?", fontsize=14, weight="bold", color=AMBER, va="center", ha="center")
    house.note(ax, 9.35, 2.75, "better questions\nthan before", xy=(8.05, 1.95), ha="center")
    save(fig, "fig04")


if __name__ == "__main__":
    fig01(); fig02(); fig03(); fig04()
