"""Figures for "Fast Agentic AI" (position paper).
Run: python3 sim.py && python3 figs.py   (needs matplotlib, numpy)
Each figure is written twice: a vector SVG (used in the page) and a 400 dpi PNG (card image).

Figure numbers follow the order in the paper.
fig01: one task timed three ways, from the cost model in the paper (assumed latencies).
fig02: a map of today's answers, placed by my own reading of each paper or post.
fig03, fig04, fig05: schematics, my own.
fig06: the cost model, computed here, with the simulation's point marked.
fig07, fig08: the simulation in sim.py (results.json).
"""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys, pathlib  # house figure style: _figstyle/house.py at the site root
sys.path.insert(0, str(next(p / "_figstyle" for p in pathlib.Path(__file__).resolve().parents if (p / "_figstyle").is_dir())))
import house; house.apply()
house.NOTES = ["the large model thinks before every step", "a tiny model thinks too, but fast",
               "only the tools are left", "the bottleneck", "the gain comes late",
               "guards catch the change", "without guards, errors stay",
               "the same few tools, a habit or a tiny model", "nobody knows every tool",
               "the tiny model fills the gap"]
from house import NAVY, NAVY_T, AMBER, AMBER_T, GREEN, GREEN_T, PLUM, PLUM_T, RED, RED_T, TEAL, TEAL_T, INK, MUTED, RULE, PANEL
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams.update({
    "font.size": 10, "savefig.dpi": 400, "savefig.bbox": "tight", "savefig.pad_inches": 0.35,
})
plt.rcParams["svg.fonttype"] = "path"

R = json.load(open("results.json"))
A = R["assumptions"]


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


# ------------------------------------------------------------------ Figure 1
def fig01():
    """One task, six tool calls: a large model, a tiny model or a habit at the wheel."""
    n, tl, tt, tm, ts, ty = 6, A["T_LLM"], A["T_TOOL"], A["T_MATCH"], A["T_SLOT"], A["T_TINY"]
    large_total = n * (tl + tt) + tl
    tiny_total = n * (ty + tt) + ty
    habit_total = tm + ts + n * tt
    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.set_xlim(-2.9, 13.6); ax.set_ylim(-1.15, 4.95); ax.axis("off")
    ax.text(-2.9, 4.7, "Who drives the loop?", fontsize=15.5, weight="bold")
    ax.text(-2.9, 4.33, f"One task with six tool calls. Assumed: {tl} s per large-model call, {ty} s per tiny-model call, "
            f"{tt} s per tool call.", fontsize=9.6, color=MUTED)
    h = 0.5

    def row(y, label, color):
        ax.text(-2.9, y + h / 2, label, fontsize=11.5, weight="bold", color=color, va="center")

    # large model
    y1 = 3.25
    row(y1, "A large model\nat the wheel", AMBER)
    t = 0.0
    for i in range(n):
        ax.add_patch(plt.Rectangle((t, y1), tl, h, fc=AMBER_T, ec=AMBER, lw=1.0)); t += tl
        ax.add_patch(plt.Rectangle((t, y1), tt, h, fc=NAVY, ec=NAVY, lw=1.0)); t += tt
    ax.add_patch(plt.Rectangle((t, y1), tl, h, fc=AMBER_T, ec=AMBER, lw=1.0)); t += tl
    ax.text(t + 0.2, y1 + h / 2, f"{large_total:.1f} s", fontsize=12, weight="bold", va="center", color=INK)
    ax.text(0.05, y1 + h + 0.16, "the large model thinks before every step", fontsize=10.5, color=AMBER)

    # tiny model
    y2 = 1.9
    row(y2, "A tiny model\nat the wheel", TEAL)
    t = 0.0
    for i in range(n):
        ax.add_patch(plt.Rectangle((t, y2), ty, h, fc=TEAL_T, ec=TEAL, lw=1.0)); t += ty
        ax.add_patch(plt.Rectangle((t, y2), tt, h, fc=NAVY, ec="white", lw=0.8)); t += tt
    ax.add_patch(plt.Rectangle((t, y2), ty, h, fc=TEAL_T, ec=TEAL, lw=1.0)); t += ty
    ax.text(t + 0.2, y2 + h / 2, f"{tiny_total:.1f} s", fontsize=12, weight="bold", va="center", color=INK)
    house.note(ax, 5.0, y2 + 0.95, "a tiny model thinks too, but fast", xy=(2.9, y2 + h + 0.03))

    # habit
    y3 = 0.55
    row(y3, "A habit", GREEN)
    t = 0.0
    ax.add_patch(plt.Rectangle((t, y3), tm + ts, h, fc=GREEN_T, ec=GREEN, lw=1.0)); t += tm + ts
    for i in range(n):
        ax.add_patch(plt.Rectangle((t, y3), tt, h, fc=NAVY, ec="white", lw=0.8)); t += tt
    ax.text(t + 0.2, y3 + h / 2, f"{habit_total:.1f} s", fontsize=12, weight="bold", va="center", color=INK)
    house.note(ax, 3.9, y3 - 0.55, "only the tools are left", xy=(1.3, y3 - 0.02))

    # legend
    lx, ly = 7.6, -0.1
    for k, (fc, ec, lab) in enumerate([(AMBER_T, AMBER, "a large-model call that chooses the next step"),
                                       (TEAL_T, TEAL, "a tiny-model call that chooses the next step"),
                                       (NAVY, NAVY, "a tool call"),
                                       (GREEN_T, GREEN, "recognise the task, fill its details")]):
        yy = ly + 1.6 - k * 0.4
        ax.add_patch(plt.Rectangle((lx, yy), 0.35, 0.25, fc=fc, ec=ec, lw=1.0))
        ax.text(lx + 0.5, yy + 0.125, lab, fontsize=9.2, color=MUTED, va="center")
    ax.plot([0, 12.6], [-0.35, -0.35], color=RULE, lw=0.8)
    for s_ in range(0, 13, 2):
        ax.plot([s_, s_], [-0.35, -0.43], color=RULE, lw=0.8)
        ax.text(s_, -0.6, f"{s_} s", fontsize=8.5, color=MUTED, ha="center")
    _save(fig, 1)


# ------------------------------------------------------------------ Figure 2
def fig02():
    """Where today's answers sit: who chooses the next tool, and where the sequence comes from."""
    fig, ax = plt.subplots(figsize=(10.8, 6.9))
    ax.set_xlim(-0.2, 4.2); ax.set_ylim(-0.25, 3.02)
    cols = ["a large model,\nevery step", "a large model,\nonce per task", "a small model", "no model"]
    rows = ["written by people", "written by the\nmodel for this task", "kept from\nearlier runs"]
    for i, c in enumerate(cols):
        ax.text(i + 0.5, -0.08, c, ha="center", va="top", fontsize=10, color=INK, linespacing=1.15)
    for j, r in enumerate(rows):
        ax.text(-0.15, j + 0.5, r, ha="right", va="center", fontsize=10, color=INK, linespacing=1.15)
        for i in range(4):
            ax.add_patch(plt.Rectangle((i + 0.04, j + 0.04), 0.92, 0.92, fc=PANEL, ec="white", lw=2))
    ax.add_patch(plt.Rectangle((2.04, 2.04), 1.92, 0.92, fc=GREEN_T, ec=GREEN, lw=1.8))
    items = {
        (0, 0): [("Agent Skills, 2025", PLUM), ("(procedures in files,", PLUM), ("read by the model)", PLUM)],
        (0, 1): [("ReAct, 2023", AMBER), ("tool calls over MCP", AMBER)],
        (1, 1): [("ReWOO, 2023", NAVY), ("LLMCompiler, 2024", NAVY), ("Code Mode, 2025", NAVY),
                 ("CaMeL, 2025", NAVY)],
        (2, 1): [("Tiny tool callers:", TEAL), ("TinyAgent, xLAM, 2024", TEAL), ("FunctionGemma, 2025", TEAL),
                 ("Speculative actions,", TEAL), ("2025 and 2026", TEAL)],
        (3, 0): [("RPA scripts", MUTED), ("Arazzo workflows, 2024", MUTED), ("Agent workflows", MUTED)],
        (0, 2): [("Workflow memory,", PLUM), ("ExpeL, 2024", PLUM), ("Skill induction, 2025", PLUM)],
        (1, 2): [("Plan caching, 2025", PLUM), ("Voyager skills, 2023", PLUM)],
    }
    for (i, j), labs in items.items():
        top = j + 0.5 + (len(labs) - 1) * 0.11
        for k, (t, c) in enumerate(labs):
            ax.text(i + 0.5, top - k * 0.22, t, ha="center", va="center", fontsize=8.8, color=c)
    # the target cell spans "a small model" and "no model" on the "kept" row
    for k, (t, c, wgt) in enumerate([("Decision models, 2026", TEAL, "normal"),
                                     ("Process mining to fixed scripts", MUTED, "normal"),
                                     ("This paper: habits, then tiny specialists,", GREEN, "bold"),
                                     ("then the large model", GREEN, "bold")]):
        ax.text(3.0, 2.83 - k * 0.22, t, ha="center", va="center", fontsize=8.8, color=c, weight=wgt)
    ax.annotate("", xy=(3.9, -0.62), xytext=(0.1, -0.62), xycoords="data",
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.2), annotation_clip=False)
    ax.text(2.0, -0.77, "who chooses the next tool  (to the right: faster, cheaper, more repeatable)",
            ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.text(2.0, -1.02, "MCP describes the tools in every cell. It does not say who drives the loop.",
            ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.axis("off")
    fig.subplots_adjust(top=0.82)
    fig.suptitle("A map of today's answers", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.99)
    fig.text(0.125, 0.905, "Placed by my own reading of each paper or post. Columns: who chooses the next tool. "
             "Rows: where the sequence comes from.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 2)


def fig03():
    """Anatomy of a habit."""
    fig, ax = plt.subplots(figsize=(11.2, 6.9))
    ax.set_xlim(0, 11.2); ax.set_ylim(0, 7.05); ax.axis("off")
    ax.text(0.05, 6.8, "What a habit is", fontsize=15.5, weight="bold")
    ax.text(0.05, 6.43, "A small program the agent wrote for itself, from what worked. An example of mine.",
            fontsize=10, color=MUTED)

    # card
    _box(ax, 0.05, 0.1, 7.75, 6.05, "white", ec=GREEN, lw=1.6, r=0.18)
    ax.text(0.35, 5.75, "HABIT", fontsize=8.5, color=GREEN, weight="bold")
    ax.text(0.35, 5.38, "Pay a supplier invoice, as last month", fontsize=13, weight="bold", color=INK)
    ax.text(0.35, 4.98, "when:  intent = pay_invoice  and  supplier paid before",
            fontsize=9, color=MUTED, family="monospace")
    ax.text(0.35, 4.66, "fill:  invoice_id, amount, currency  (small model)",
            fontsize=9, color=MUTED, family="monospace")

    steps = [("find_invoice(invoice_id)", "invoice exists and is approved"),
             ("get_supplier(invoice.supplier)", "bank details unchanged"),
             ("convert(amount, currency)", "rate under one hour old"),
             ("pay(supplier, amount)", "over the limit: ask a person"),
             ("post_ledger(payment)", "entry balances"),
             ("send_message(supplier, receipt)", "message delivered")]
    y0 = 4.15
    for i, (call, guard) in enumerate(steps):
        y = y0 - i * 0.6
        ax.add_patch(plt.Circle((0.55, y), 0.17, fc=NAVY, ec=NAVY))
        ax.text(0.55, y, str(i + 1), color="white", fontsize=9, ha="center", va="center", weight="bold")
        ax.text(0.9, y, call, fontsize=9.2, family="monospace", va="center", color=INK)
        gate = i == 3
        _box(ax, 4.55, y - 0.2, 3.05, 0.4, RED_T if gate else GREEN_T, ec=RED if gate else GREEN, r=0.08, lw=1.0)
        ax.text(4.68, y, ("gate: " if gate else "guard: ") + guard, fontsize=8.8, va="center",
                color=RED if gate else GREEN)
        if i < len(steps) - 1:
            ax.plot([0.55, 0.55], [y - 0.17, y - 0.43], color=NAVY, lw=1.2)
    ax.plot([0.35, 7.5], [0.72, 0.72], color=RULE, lw=0.8)
    ax.text(0.35, 0.42, "learned from 14 successful runs  ·  last checked 2 days ago  ·  version 3",
            fontsize=9, color=MUTED, va="center")

    # side notes
    notes = [(5.35, GREEN, "Trigger", "When does it apply? A cheap\nmatch on the intent and the state."),
             (4.0, NAVY, "Steps", "Fixed tool calls. No model\nchooses them at run time."),
             (2.6, GREEN, "Guards", "A cheap check per step. If one\nfails, stop and hand over."),
             (1.2, PLUM, "Provenance", "Where it came from, how often\nit worked, when it was checked.")]
    for y, c, head, body in notes:
        ax.text(8.1, y, head, fontsize=11.5, weight="bold", color=c, va="center")
        ax.text(8.1, y - 0.5, body, fontsize=9.6, color=MUTED, va="center", linespacing=1.3)
    _save(fig, 3)



# ------------------------------------------------------------------ Figure 4
def fig04():
    """Three ways to drive the loop, tried in order of cost."""
    fig, ax = plt.subplots(figsize=(10.8, 6.6))
    ax.set_xlim(0, 10.8); ax.set_ylim(0, 6.7); ax.axis("off")
    ax.text(0.05, 6.45, "Three drivers, tried in order of cost", fontsize=15.5, weight="bold")
    ax.text(0.05, 6.08, "Each hands over to the next when it does not fit. The large model also teaches the two others.",
            fontsize=10, color=MUTED)

    def card(x, y, w, h, fc, ec, head, body, hc=None):
        _box(ax, x, y, w, h, fc, ec=ec, lw=1.4)
        ax.text(x + 0.2, y + h - 0.3, head, fontsize=11.5, weight="bold", color=hc or ec, va="center")
        ax.text(x + 0.2, y + h - 0.66, body, fontsize=9.2, color=MUTED, va="top", linespacing=1.3)

    card(0.1, 2.45, 1.85, 1.5, PANEL, RULE, "Request", "\"Pay invoice\n4471, as usual\"", hc=INK)
    card(2.45, 2.45, 1.95, 1.5, "white", NAVY, "Recognise", "the kind of task;\nfill its details")
    lanes = [(4.25, GREEN_T, GREEN, "1  A habit", "fixed tool calls, a guard after each;\nno model   ·   about 2 s"),
             (2.45, TEAL_T, TEAL, "2  A tiny specialist", "a small model that knows a few tools;\nfamiliar work   ·   about 3 s"),
             (0.65, AMBER_T, AMBER, "3  The large model", "chooses every step: new work, and\nwhat the others hand over   ·   about 12 s")]
    for y, fc, ec, head, body in lanes:
        card(5.0, y, 3.55, 1.5, fc, ec, head, body)
    card(9.1, 2.45, 1.6, 1.5, PANEL, RULE, "Done", "checked,\nand traced", hc=INK)
    _arrow(ax, (1.95, 3.2), (2.45, 3.2), color=INK)
    _arrow(ax, (4.4, 3.55), (5.0, 5.0), color=GREEN, lw=2.0)
    ax.text(4.45, 4.55, "fits", fontsize=9, color=GREEN, ha="right")
    _arrow(ax, (4.4, 3.2), (5.0, 3.2), color=TEAL, lw=2.0)
    ax.text(4.7, 3.42, "familiar", fontsize=8.6, color=TEAL, ha="center")
    _arrow(ax, (4.4, 2.85), (5.0, 1.4), color=AMBER, lw=2.0)
    ax.text(4.45, 1.85, "new", fontsize=9, color=AMBER, ha="right")
    _arrow(ax, (6.0, 4.25), (6.0, 3.95), color=RED, ls="--")
    ax.text(5.6, 4.1, "a guard fails", fontsize=8.8, color=RED, ha="right", va="center")
    _arrow(ax, (6.0, 2.45), (6.0, 2.15), color=RED, ls="--")
    ax.text(5.6, 2.3, "unsure", fontsize=8.8, color=RED, ha="right", va="center")
    for y in (5.0, 3.2, 1.4):
        _arrow(ax, (8.55, y), (9.1, 3.2 + (y - 3.2) * 0.25), color=MUTED, lw=1.2)
    # teaching
    _arrow(ax, (7.9, 2.15), (7.9, 2.45), color=PLUM, ls="--")
    _arrow(ax, (8.25, 2.15), (8.25, 4.25), color=PLUM, ls="--", rad=0.0)
    ax.text(5.0, 0.38, "dashed, purple: the large model teaches. It writes habits and trains the specialists.",
            fontsize=9, color=PLUM, va="center")
    _save(fig, 4)


# ------------------------------------------------------------------ Figure 5
def fig05():
    """One oracle that knows every tool, or a swarm where nobody knows every tool."""
    rng = np.random.default_rng(3)
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 6.0))
    nt = 12
    ang = np.linspace(0, 2 * np.pi, nt, endpoint=False) + np.pi / nt
    tools = np.c_[np.cos(ang), np.sin(ang)] * 2.3
    for ax in axes:
        ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.75, 3.0); ax.set_aspect("equal"); ax.axis("off")
        for (x, y) in tools:
            ax.add_patch(plt.Rectangle((x - 0.2, y - 0.2), 0.4, 0.4, fc=NAVY, ec=NAVY))
    # left: oracle
    a = axes[0]
    for (x, y) in tools:
        a.plot([0, x], [0, y], color=AMBER, lw=1.0, alpha=0.7, zorder=1)
    a.add_patch(plt.Circle((0, 0), 0.75, fc=AMBER_T, ec=AMBER, lw=1.6, zorder=2))
    a.text(0, 0, "large\nmodel", ha="center", va="center", fontsize=10, color=AMBER, weight="bold", zorder=3)
    a.text(-3.1, 2.75, "One oracle", fontsize=13, weight="bold", color=INK)
    a.text(0, -3.4, "every step goes through one model\nthat must know every tool", ha="center",
           fontsize=9.5, color=MUTED, va="center")
    # right: swarm
    b = axes[1]
    b.add_patch(FancyBboxPatch((-0.75, -0.42), 1.5, 0.84, boxstyle="round,pad=0,rounding_size=0.15",
                               fc=PLUM_T, ec=PLUM, lw=1.4, zorder=2))
    b.text(0, 0.08, "shared memory", ha="center", va="center", fontsize=9, color=PLUM, weight="bold", zorder=3)
    b.text(0, -0.2, "habits, traces", ha="center", va="center", fontsize=8.2, color=PLUM, zorder=3)
    for k in range(6):
        a0 = ang[2 * k] + (ang[1] - ang[0]) / 2
        sx, sy = np.cos(a0) * 1.45, np.sin(a0) * 1.45
        for t in (2 * k, 2 * k + 1, (2 * k + 2) % nt if k % 2 == 0 else 2 * k):
            b.plot([sx, tools[t, 0]], [sy, tools[t, 1]], color=TEAL, lw=1.1, zorder=1)
        b.plot([sx * 0.62, sx], [sy * 0.62, sy], color=PLUM, lw=1.0, ls=(0, (2, 2)), zorder=1)
        b.add_patch(plt.Circle((sx, sy), 0.27, fc=TEAL_T, ec=TEAL, lw=1.3, zorder=2))
    b.add_patch(plt.Circle((2.72, -2.62), 0.42, fc=AMBER_T, ec=AMBER, lw=1.4, zorder=2))
    b.text(2.72, -2.62, "large", ha="center", va="center", fontsize=8.5, color=AMBER, weight="bold", zorder=3)
    b.plot([1.4, 2.45], [-0.95, -2.3], color=AMBER, lw=1.0, ls=(0, (3, 2)), zorder=1)
    b.text(-3.1, 2.75, "A swarm", fontsize=13, weight="bold", color=INK)
    b.text(0, -3.4, "each tiny specialist knows two or three tools;\nthey share what worked, not what they know",
           ha="center", fontsize=9.5, color=MUTED, va="center")
    house.note(b, 1.2, 2.75, "nobody knows every tool", xy=(0.3, 1.5))
    house.note(b, 0.75, -2.95, "called on a miss", xy=(2.28, -2.75), fontsize=8.5)
    # legend
    fig.text(0.13, 0.06, "■ a tool (an MCP server)", color=NAVY, fontsize=9)
    fig.text(0.34, 0.06, "● a tiny specialist", color=TEAL, fontsize=9)
    fig.text(0.50, 0.06, "● the large model", color=AMBER, fontsize=9)
    fig.subplots_adjust(top=0.84, bottom=0.1, wspace=0.05)
    fig.suptitle("One oracle, or a swarm", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.985)
    fig.text(0.125, 0.915, "Twelve tools. Left: one model at the centre of every loop. Right: specialists that each "
             "know a few tools and leave traces in a shared memory.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 5)


def fig06():
    """A law of the slowest part: speed-up against the share of tasks served by a habit."""
    tl, tm, ts, n = A["T_LLM"], A["T_MATCH"], A["T_SLOT"], 6
    h = np.linspace(0, 1, 400)
    fig, ax = plt.subplots(figsize=(9.6, 5.5))
    for tt, c, lab in [(0.1, TEAL, "fast tools, 0.1 s"), (0.3, NAVY, "0.3 s"), (1.0, PLUM, "slow tools, 1 s")]:
        ta = n * (tl + tt) + tl
        th = tm + ts + n * tt
        S = ta / (h * th + (1 - h) * (ta + tm))
        ax.plot(h * 100, S, color=c, lw=2.2)
        ax.text(101, S[-1], lab, color=c, fontsize=9.5, va="center")
    ax.axvline(50, color=RULE, lw=1)
    ax.text(51, 15.2, "half the tasks:\nunder twice as fast", fontsize=9.5, color=MUTED, va="top")
    e = R["stream"]["habits"]["total"]["end"]; a = R["stream"]["agent"]["total"]["end"]
    sp = a["latency_mean"] / e["latency_mean"]
    ax.plot([e["habit_share"] * 100], [sp], "o", color=NAVY, ms=8)
    house.note(ax, 60, 1.15, "the tools are now the bottleneck", xy=(98.5, 2.55))
    house.note(ax, 62, 9.5, "the gain comes late", xy=(89, 4.0))
    ax.set_xlim(0, 100); ax.set_ylim(0.8, 16)
    ax.set_xlabel("tasks served by a habit (%)")
    ax.set_ylabel("speed-up over the agent alone")
    for sd in ("top", "right"):
        ax.spines[sd].set_visible(False)
    fig.suptitle("A law of the slowest part", x=0.125, ha="left", fontsize=15.5, weight="bold", y=1.0)
    fig.text(0.125, 0.925, f"Cost model: six tool calls, {tl} s per model call. "
             "Every task the model still drives keeps its full cost.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 6)



# ------------------------------------------------------------------ Figure 7
def fig07():
    """Calls, time and success over the stream, with an interface change half way."""
    S = R["stream"]; W = R["window"]; drift = A["DRIFT_AT"] / 1000
    fig, axes = plt.subplots(3, 1, figsize=(9.6, 8.6), sharex=True)
    pol = [("agent", "large model at every step", AMBER, "-"),
           ("habits", "habits with guards", GREEN, "-"),
           ("no-guards", "habits without guards", RED, (0, (4, 2))),
           ("tiers", "habits, then a tiny model, then the large one", TEAL, "-")]
    keys = [("calls", "large-model calls per task"), ("latency", "seconds per task"), ("success", "tasks done right (%)")]
    for ax, (key, lab) in zip(axes, keys):
        for p, name, c, ls in pol:
            y = np.array(S[p][key]) * (100 if key == "success" else 1)
            x = (np.arange(len(y)) + 1) * W / 1000
            ax.plot(x, y, color=c, lw=2.0, ls=ls, label=name)
        ax.axvline(drift, color=MUTED, lw=1, ls=(0, (3, 3)), ymax=0.68 if key == "calls" else 1)
        ax.set_ylabel(lab)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].set_yticks(range(0, 11, 2))
    axes[0].legend(loc="upper center", frameon=False, fontsize=9.2, ncol=2, bbox_to_anchor=(0.5, 1.04))
    axes[0].set_ylim(0, 15)
    axes[0].text(drift + 1, 4.4, "a quarter of the busiest\ninterfaces change", fontsize=9.5, color=MUTED)
    axes[2].set_ylim(60, 101)
    house.note(axes[2], 66, 72, "without guards, errors stay", xy=(70, 85))
    house.note(axes[2], 13, 72, "guards catch the change", xy=(55, 97.3))
    axes[2].set_xlabel("tasks seen (thousands)")
    fig.subplots_adjust(top=0.88)
    fig.suptitle("Fewer calls, less time; with guards, no loss of success", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.975)
    fig.text(0.125, 0.925, "Simulation, demand concentration 1.0. Averages over windows of 2,000 tasks.",
             fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 7)


# ------------------------------------------------------------------ Figure 8
def fig08():
    """Who serves the work at the end of the stream, by how much work repeats."""
    T_ = R["by_tier"]
    titles = [("habits", "Habits, then\nthe large model"), ("tiny", "A tiny model, then\nthe large model"),
              ("tiers", "Habits, a tiny model,\nthen the large model")]
    fig, axes = plt.subplots(1, 3, figsize=(10.8, 5.6), sharey=True)
    for ax, (p, ttl) in zip(axes, titles):
        rows = T_[p]
        x = np.arange(len(rows))
        hb = np.array([r["habit"] for r in rows]) * 100
        tn = np.array([r["tiny"] for r in rows]) * 100
        lg = np.array([r["large"] for r in rows]) * 100
        ax.bar(x, hb, color=GREEN, width=0.7, label="a habit")
        ax.bar(x, tn, bottom=hb, color=TEAL_T, ec=TEAL, lw=0.8, width=0.7, label="a tiny model")
        ax.bar(x, lg, bottom=hb + tn, color=AMBER_T, ec=AMBER, lw=0.8, width=0.7, label="the large model")
        for xi, l in zip(x, lg):
            ax.text(xi, 101.5, f"{l:.0f}", ha="center", fontsize=9, color=AMBER)
        ax.set_xticks(x, [f"{r['zipf']:.1f}" for r in rows])
        ax.set_xlabel("how concentrated demand is")
        ax.set_title(ttl, fontsize=10.5, loc="left", color=INK, weight="normal")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].set_ylabel("tasks served at the end of the stream (%)")
    h_, l_ = axes[2].get_legend_handles_labels()
    fig.legend(h_, l_, loc="lower center", frameon=False, fontsize=9.5, ncol=3, bbox_to_anchor=(0.5, -0.01))
    for ax in axes:
        ax.set_ylim(0, 128)
        ax.set_yticks(range(0, 101, 20))
    house.note(axes[2], -0.4, 114, "the tiny model fills the gap (pale teal)")
    fig.subplots_adjust(top=0.8, bottom=0.2, wspace=0.12)
    fig.suptitle("Who does the work", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.985)
    fig.text(0.125, 0.915, "Simulation, last 10,000 tasks, no interface change. Amber numbers: share left to the "
             "large model (%).", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 8)


if __name__ == "__main__":
    pathlib.Path("figures").mkdir(exist_ok=True)
    fig01(); fig02(); fig03(); fig04(); fig05(); fig06(); fig07(); fig08()
