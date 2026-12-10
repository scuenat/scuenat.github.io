"""Figures for "The Interpreter Fits on a Page" (essay).
Run: python3 figs.py   (needs matplotlib, numpy)
Each figure is written twice: a vector SVG (used in the page) and a 400 dpi PNG (card image).

fig01: Lisp (1960) and MCP (2026) side by side. Schematic, my own.
fig02: where the competence lives, one big brain versus a small conductor. Schematic, my own.
fig03: the chance that a chain of n steps succeeds when each step succeeds with probability p,
       that is p to the power n. Plain arithmetic; it assumes independent errors. Two levers:
       compose (fewer choices, move left) and remember (surer choices, move up; 99% is an illustration).
fig04: three ways to wire a workflow: improvise, remember, compile. Schematic, my own.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys, pathlib  # house figure style: _figstyle/house.py at the site root
sys.path.insert(0, str(next(p / "_figstyle" for p in pathlib.Path(__file__).resolve().parents if (p / "_figstyle").is_dir())))
import house; house.apply()
house.NOTES = ["the interpreter stays small", "most of the knowledge moved here",
               "the big model becomes one more function", "the long chain fails",
               "fewer, checked steps", "compose and check", "compose", "remember",
               "30 steps at 99%", "the small mind lives here"]
from house import NAVY, NAVY_T, AMBER, AMBER_T, GREEN, GREEN_T, PLUM, PLUM_T, TEAL, TEAL_T, INK, MUTED, RULE, PANEL
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams.update({
    "font.size": 10, "savefig.dpi": 400, "savefig.bbox": "tight", "savefig.pad_inches": 0.35,
})
plt.rcParams["svg.fonttype"] = "path"


def _box(ax, x, y, w, h, fc, ec=RULE, r=0.12, lw=1.2, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, zorder=z))


def _arrow(ax, a, b, color=MUTED, lw=1.4, ls="-", rad=0.0, head=10):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=head, color=color, lw=lw,
                                 linestyle=ls, connectionstyle=f"arc3,rad={rad}", zorder=3))


def _save(fig, n):
    for ext in ("svg", "png"):
        fig.savefig(f"figures/fig{n:02d}.{ext}")
    plt.close(fig)


def fig01():
    """Lisp and MCP, row by row."""
    fig, ax = plt.subplots(figsize=(12.0, 6.2))
    ax.set_xlim(0, 12.0); ax.set_ylim(0, 6.4); ax.axis("off")
    ax.text(0.05, 6.1, "The same shape, sixty years apart", fontsize=15.5, weight="bold")
    ax.text(0.05, 5.72, "A small interpreter, a large library, and programs that are data.",
            fontsize=10.5, color=MUTED)

    rows = [
        ("a function", "a tool: name, description, schema"),
        ("a program is a list:\ncode is data", "a tool call is structured data"),
        ("eval and apply:\nhalf a page", "the orchestrator loop"),
        ("a library of functions", "MCP servers"),
        ("functions composed into\nnew functions", "code that calls tools,\nkept as a new tool"),
    ]
    lx, rx, w, h = 0.05, 6.0, 4.45, 0.72
    ax.text(lx + 0.15, 5.15, "Lisp, 1960", fontsize=13, weight="bold", color=NAVY)
    ax.text(rx + 0.15, 5.15, "MCP, 2026", fontsize=13, weight="bold", color=AMBER)
    for i, (l, r) in enumerate(rows):
        y = 4.2 - i * 0.92
        hi = i == 2
        _box(ax, lx, y, w, h, NAVY_T, ec=NAVY if hi else RULE, lw=2.0 if hi else 1.2)
        _box(ax, rx, y, w, h, AMBER_T, ec=AMBER if hi else RULE, lw=2.0 if hi else 1.2)
        ax.text(lx + 0.2, y + h / 2, l, fontsize=10.5, va="center", color=INK, linespacing=1.15)
        ax.text(rx + 0.2, y + h / 2, r, fontsize=10.5, va="center", color=INK, linespacing=1.15)
        _arrow(ax, (lx + w + 0.08, y + h / 2), (rx - 0.08, y + h / 2), color=MUTED, lw=1.1, head=9)
    ax.annotate("the interpreter\nstays small", xy=(rx + w + 0.05, 4.2 - 2 * 0.92 + h / 2),
                xytext=(rx + w + 0.35, 4.2 - 0.92 + 0.2), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0, connectionstyle="arc3,rad=0.3"))
    _save(fig, 1)


def fig02():
    """Where the competence lives: one big brain, or a small conductor and many functions."""
    fig, ax = plt.subplots(figsize=(10.5, 6.8))
    ax.set_xlim(0, 10.5); ax.set_ylim(-0.8, 6.2); ax.axis("off")
    ax.text(0.05, 5.9, "Where the competence lives", fontsize=15.5, weight="bold")
    ax.text(0.05, 5.52, "Move the knowledge into functions, and the mind that calls them can be small.",
            fontsize=10.5, color=MUTED)

    # Left panel: one big brain
    _box(ax, 0.05, -0.65, 4.4, 5.75, PANEL, ec=RULE)
    ax.text(0.3, 4.72, "One big brain", fontsize=13, weight="bold", color=NAVY)
    _box(ax, 0.45, 2.05, 3.6, 2.3, NAVY_T, ec=NAVY, lw=1.8, z=2)
    ax.text(2.25, 3.7, "a large model", fontsize=11.5, ha="center", weight="bold", color=NAVY, zorder=3)
    for k, t in enumerate(["knowledge", "skills", "choices"]):
        ax.text(2.25, 3.2 - k * 0.38, t, fontsize=10.5, ha="center", color=INK, zorder=3)
    for k, t in enumerate(["tool", "tool", "tool"]):
        x = 0.75 + k * 1.15
        _box(ax, x, 0.55, 0.85, 0.5, "white", ec=RULE, z=2)
        ax.text(x + 0.425, 0.8, t, fontsize=9.5, ha="center", va="center", color=MUTED, zorder=3)
        _arrow(ax, (x + 0.425, 2.0), (x + 0.425, 1.1), color=MUTED, lw=1.0, head=8)

    # Right panel: a small conductor
    _box(ax, 4.75, -0.65, 5.7, 5.75, PANEL, ec=RULE)
    ax.text(5.0, 4.72, "A small conductor", fontsize=13, weight="bold", color=AMBER)
    _box(ax, 6.55, 3.55, 2.1, 0.8, AMBER_T, ec=AMBER, lw=1.8, z=2)
    ax.text(7.6, 4.08, "orchestrator", fontsize=11, ha="center", weight="bold", color=INK, zorder=3)
    ax.text(7.6, 3.75, "choices only", fontsize=9.5, ha="center", color=MUTED, zorder=3)
    funcs = ["invoices", "calendar", "database", "payments", "search", "a large\nmodel"]
    fw, gap, x0, fy = 0.82, 0.08, 4.95, 1.25
    for k, t in enumerate(funcs):
        x = x0 + k * (fw + gap)
        big = k == len(funcs) - 1
        _box(ax, x, fy, fw, 0.95, NAVY_T if big else TEAL_T, ec=NAVY if big else TEAL, lw=1.6 if big else 1.2, z=2)
        ax.text(x + fw / 2, fy + 0.475, t, fontsize=9.2, ha="center", va="center", color=INK, zorder=3,
                linespacing=1.1)
        _arrow(ax, (7.6, 3.5), (x + fw / 2, fy + 1.0), color=MUTED, lw=0.9, head=7,
               ls="--" if big else "-")
    ax.annotate("most of the knowledge\nmoved here, behind MCP", xy=(x0 + 2.2, fy - 0.05), xytext=(x0 + 0.1, -0.5),
                fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0, connectionstyle="arc3,rad=-0.2"))
    ax.annotate("the big model becomes\none more function", xy=(x0 + 5 * (fw + gap) + fw / 2, fy - 0.05),
                xytext=(x0 + 2.9, -0.5), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0, connectionstyle="arc3,rad=0.25"))
    _save(fig, 2)


def fig03():
    """Chance that a chain of n steps all succeed, p ** n, and the two levers."""
    n = np.arange(1, 41)
    fig, ax = plt.subplots(figsize=(9.6, 5.6))
    for p, c in [(0.99, GREEN), (0.95, AMBER), (0.90, PLUM)]:
        ax.plot(n, 100 * p ** n, color=c, lw=2.4)
        ax.text(40.6, 100 * p ** 40, f"{int(round(p * 100))}% per step", color=c, fontsize=10.5, va="center")
    a, b, c = (30, 100 * 0.95 ** 30), (5, 100 * 0.95 ** 5), (30, 100 * 0.99 ** 30)
    ax.plot(*a, "o", color=AMBER, ms=8, zorder=4)
    ax.plot(*b, "o", color=AMBER, ms=8, zorder=4)
    ax.plot(*c, "o", color=GREEN, ms=8, zorder=4)
    ax.annotate("", xy=(b[0] + 0.6, b[1] - 1.5), xytext=(a[0] - 0.6, a[1] + 1.5),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4, connectionstyle="arc3,rad=0.25"))
    ax.text(22.5, 62, "compose", fontsize=11.5, color=INK)
    ax.annotate("", xy=(c[0], c[1] - 2.5), xytext=(a[0], a[1] + 2.5),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
    ax.text(26.0, 47, "remember", fontsize=11.5, color=INK)
    ax.annotate(f"the long chain fails\n30 steps: {a[1]:.0f}%", xy=a, xytext=(32.0, 34), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0))
    ax.annotate(f"fewer, checked steps\n5 steps: {b[1]:.0f}%", xy=b, xytext=(1.2, 10), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0))
    ax.annotate(f"30 steps at 99%: {c[1]:.0f}%", xy=c, xytext=(27.5, 88), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0))
    ax.set_xlim(0, 40); ax.set_ylim(0, 102)
    ax.set_xlabel("steps the orchestrator must get right")
    ax.set_ylabel("chance the whole task succeeds (%)")
    ax.set_title("Two ways to beat the compounding", loc="left", fontsize=14, weight="bold", pad=14)
    _save(fig, 3)


def fig04():
    """Three ways to wire a workflow: improvise, remember, compile."""
    fig, ax = plt.subplots(figsize=(11.0, 5.4))
    ax.set_xlim(0, 11.0); ax.set_ylim(-0.6, 5.6); ax.axis("off")
    ax.text(0.05, 5.3, "Three ways to wire a workflow", fontsize=15.5, weight="bold")
    ax.text(0.05, 4.92, "Memory sits between improvising every step and running a frozen program.",
            fontsize=10.5, color=MUTED)
    cards = [
        ("Improvise", PLUM, PLUM_T, ["choose every step, live", "", "flexible", "slow; errors compound", "",
                                     "the large model, when needed"]),
        ("Remember", GREEN, GREEN_T, ["recall a past wiring,", "and adapt it", "", "flexible, faster, surer",
                                      "memory must be checked"]),
        ("Compile", NAVY, NAVY_T, ["a fixed function", "", "fast and reliable", "brittle when the world changes"]),
    ]
    w, h, y0, gap = 3.3, 2.9, 0.75, 0.33
    for k, (head, ec, fc, lines) in enumerate(cards):
        x = 0.05 + k * (w + gap)
        _box(ax, x, y0, w, h, fc, ec=ec, lw=2.2 if head == "Remember" else 1.4)
        ax.text(x + 0.25, y0 + h - 0.42, head, fontsize=13.5, weight="bold", color=ec)
        for m, t in enumerate(lines):
            ax.text(x + 0.25, y0 + h - 0.95 - m * 0.33, t, fontsize=10.3, color=INK)
    ytop, ybot = y0 + h + 0.32, y0 - 0.3
    _arrow(ax, (0.6, ytop), (3 * w + 2 * gap - 0.5, ytop), color=GREEN, lw=1.6, head=12)
    ax.text(0.6, ytop + 0.14, "what works moves right", fontsize=10.5, color=GREEN)
    _arrow(ax, (3 * w + 2 * gap - 0.5, ybot), (0.6, ybot), color=MUTED, lw=1.4, head=12, ls="--")
    ax.text(3 * w + 2 * gap - 0.5, ybot - 0.38, "what breaks falls back", fontsize=10.5, color=MUTED, ha="right")
    xm = 0.05 + w + gap
    ax.annotate("the small mind lives here", xy=(xm + w * 0.62, y0 + 0.08), xytext=(xm - 0.1, -0.55),
                fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.0, connectionstyle="arc3,rad=-0.25"))
    _save(fig, 4)


if __name__ == "__main__":
    fig01(); fig02(); fig03(); fig04()
