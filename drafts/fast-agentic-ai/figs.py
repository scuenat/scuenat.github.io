"""Figures for "Fast Agentic AI" (position paper).
Run: python3 sim.py && python3 figs.py   (needs matplotlib, numpy)
Each figure is written twice: a vector SVG (used in the page) and a 400 dpi PNG (card image).

Figure numbers follow the order in the paper (the functions keep their drafting names).
fig01: one task timed two ways, from the cost model in the paper (assumed latencies).
fig02 (made by fig07()): a map of recent work, placed by my own reading of each paper.
fig03, fig04 (fig02(), fig03()): schematics, my own.
fig05 (fig06()): the cost model, computed here, with the simulation's point marked.
fig06, fig07 (fig04(), fig05()): the simulation in sim.py (results.json).
"""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import sys, pathlib  # house figure style: _figstyle/house.py at the site root
sys.path.insert(0, str(next(p / "_figstyle" for p in pathlib.Path(__file__).resolve().parents if (p / "_figstyle").is_dir())))
import house; house.apply()
house.NOTES = ["the model thinks before every step", "the bottleneck",
               "only the tools are left", "one-offs never become habits",
               "guards catch the change", "without guards, errors stay"]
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
    """One task, six tool calls: the model at the wheel, or a habit."""
    n, tl, tt, tm, ts = 6, A["T_LLM"], A["T_TOOL"], A["T_MATCH"], A["T_SLOT"]
    agent_total = n * (tl + tt) + tl
    habit_total = tm + ts + n * tt
    fig, ax = plt.subplots(figsize=(10.5, 4.9))
    ax.set_xlim(-2.9, 13.6); ax.set_ylim(-1.15, 3.6); ax.axis("off")
    ax.text(-2.9, 3.35, "Who drives the loop?", fontsize=15.5, weight="bold")
    ax.text(-2.9, 2.98, f"One task with six tool calls. Assumed: {tl} s per model call, {tt} s per tool call.",
            fontsize=10, color=MUTED)

    # agent row
    y1, h = 1.9, 0.5
    ax.text(-2.9, y1 + h / 2, "A model at\nthe wheel", fontsize=11.5, weight="bold", color=AMBER, va="center")
    t = 0.0
    for i in range(n):
        ax.add_patch(plt.Rectangle((t, y1), tl, h, fc=AMBER_T, ec=AMBER, lw=1.0))
        t += tl
        ax.add_patch(plt.Rectangle((t, y1), tt, h, fc=NAVY, ec=NAVY, lw=1.0))
        t += tt
    ax.add_patch(plt.Rectangle((t, y1), tl, h, fc=AMBER_T, ec=AMBER, lw=1.0)); t += tl
    ax.text(t + 0.2, y1 + h / 2, f"{agent_total:.1f} s", fontsize=12, weight="bold", va="center", color=INK)
    ax.text(0.05, y1 + h + 0.16, "the model thinks before every step", fontsize=10.5, color=AMBER)

    # habit row
    y2 = 0.55
    ax.text(-2.9, y2 + h / 2, "A habit", fontsize=11.5, weight="bold", color=GREEN, va="center")
    t = 0.0
    ax.add_patch(plt.Rectangle((t, y2), tm + ts, h, fc=GREEN_T, ec=GREEN, lw=1.0)); t += tm + ts
    for i in range(n):
        ax.add_patch(plt.Rectangle((t, y2), tt, h, fc=NAVY, ec="white", lw=0.8)); t += tt
    ax.text(t + 0.2, y2 + h / 2, f"{habit_total:.1f} s", fontsize=12, weight="bold", va="center", color=INK)
    house.note(ax, 3.9, y2 - 0.55, "only the tools are left", xy=(1.3, y2 - 0.02))

    # legend
    lx, ly = 8.2, 0.05
    for k, (fc, ec, lab) in enumerate([(AMBER_T, AMBER, "a model call that chooses the next step"),
                                       (NAVY, NAVY, "a tool call"),
                                       (GREEN_T, GREEN, "recognise the task, fill its details")]):
        yy = ly + 0.95 - k * 0.42
        ax.add_patch(plt.Rectangle((lx, yy), 0.35, 0.25, fc=fc, ec=ec, lw=1.0))
        ax.text(lx + 0.5, yy + 0.125, lab, fontsize=9.5, color=MUTED, va="center")
    ax.plot([0, 12.6], [-0.2, -0.2], color=RULE, lw=0.8)
    for s in range(0, 13, 2):
        ax.plot([s, s], [-0.2, -0.28], color=RULE, lw=0.8)
        ax.text(s, -0.45, f"{s} s", fontsize=8.5, color=MUTED, ha="center")
    _save(fig, 1)


# ------------------------------------------------------------------ Figure 2
def fig02():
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
             (2.6, GREEN, "Guards", "A cheap check per step. If one\nfails, stop and call the model."),
             (1.2, PLUM, "Provenance", "Where it came from, how often\nit worked, when it was checked.")]
    for y, c, head, body in notes:
        ax.text(8.1, y, head, fontsize=11.5, weight="bold", color=c, va="center")
        ax.text(8.1, y - 0.5, body, fontsize=9.6, color=MUTED, va="center", linespacing=1.3)
    _save(fig, 3)


# ------------------------------------------------------------------ Figure 3
def fig03():
    """Fast path, slow path, and how habits are made."""
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 6.3); ax.axis("off")
    ax.text(0.05, 6.05, "A habit memory in front of the agent", fontsize=15.5, weight="bold")
    ax.text(0.05, 5.68, "The model leaves the loop for familiar work. It stays for the new, and teaches the memory.",
            fontsize=10, color=MUTED)

    def card(x, y, w, h, fc, ec, head, body, hc=None):
        _box(ax, x, y, w, h, fc, ec=ec, lw=1.4)
        ax.text(x + 0.2, y + h - 0.3, head, fontsize=11.5, weight="bold", color=hc or ec, va="center")
        ax.text(x + 0.2, y + h - 0.68, body, fontsize=9.2, color=MUTED, va="top", linespacing=1.3)

    card(0.1, 3.6, 1.9, 1.5, PANEL, RULE, "Request", "\"Pay invoice\n4471, as usual\"", hc=INK)
    card(2.6, 3.6, 2.2, 1.5, "white", NAVY, "Recognise", "match the intent\nand state; fill the\ndetails (small model)")
    card(5.5, 3.6, 2.5, 1.5, GREEN_T, GREEN, "Run the habit", "fixed tool calls,\na guard after each;\nno model calls")
    card(8.6, 3.6, 1.8, 1.5, PANEL, RULE, "Done", "fast, the same\nevery time,\nexplained", hc=INK)
    card(5.5, 0.35, 2.5, 1.75, AMBER_T, AMBER, "The agent", "a model chooses each\nstep: for new work,\nand when a guard fails")
    card(2.6, 0.35, 2.2, 1.75, PLUM_T, PLUM, "Habit memory", "compile after k\nidentical successes;\nversioned, reviewed")

    _arrow(ax, (2.0, 4.35), (2.6, 4.35), color=INK)
    _arrow(ax, (4.8, 4.35), (5.5, 4.35), color=GREEN, lw=2.2)
    ax.text(5.15, 4.55, "hit", fontsize=9, color=GREEN, ha="center")
    _arrow(ax, (8.0, 4.35), (8.6, 4.35), color=GREEN, lw=2.2)
    _arrow(ax, (4.2, 3.6), (5.6, 2.1), color=AMBER, ls="--")
    ax.text(4.35, 2.85, "no habit", fontsize=9, color=AMBER, ha="left")
    _arrow(ax, (6.75, 3.6), (6.75, 2.1), color=RED, ls="--")
    ax.text(6.85, 2.85, "a guard fails", fontsize=9, color=RED, ha="left")
    _arrow(ax, (8.0, 1.6), (9.5, 3.6), color=AMBER)
    _arrow(ax, (5.5, 1.0), (4.8, 1.0), color=PLUM)
    ax.text(5.15, 0.72, "trace", fontsize=9, color=PLUM, ha="center")
    _arrow(ax, (3.7, 2.1), (3.7, 3.6), color=PLUM, ls="--")
    ax.text(3.6, 2.85, "habits", fontsize=9, color=PLUM, ha="right")
    ax.text(5.5 + 1.25, 5.35, "FAST PATH", fontsize=8.5, color=GREEN, ha="center", weight="bold")
    ax.text(6.75, 0.08, "SLOW PATH", fontsize=8.5, color=AMBER, ha="center", weight="bold")
    _save(fig, 4)


# ------------------------------------------------------------------ Figure 4
def fig04():
    """How many tasks habits take over, depending on how much work repeats."""
    cov = R["coverage"]; W = R["window"]
    rows = cov["by_k"]["3"]
    fig, ax = plt.subplots(figsize=(9.6, 5.4))
    colors = {0.6: RED, 0.8: AMBER, 1.0: NAVY, 1.2: GREEN, 1.4: TEAL}
    for r in rows:
        y = np.array(r["curve"]) * 100
        x = (np.arange(len(y)) + 1) * W / 1000
        ax.plot(x, y, color=colors[r["zipf"]], lw=2.2 if r["zipf"] == 1.0 else 1.6)
        ax.text(x[-1] + 1.5, y[-1], f"{r['zipf']:.1f}", fontsize=9.5, color=colors[r["zipf"]], va="center")
    ax.text(103.5, 98, "repetition", fontsize=9, color=MUTED, ha="center")
    ax.axhline(90, color=MUTED, lw=1, ls=(0, (3, 3)))
    ax.text(2, 92, "one-offs never become habits", fontsize=10, color=MUTED)
    ax.set_xlim(0, 108); ax.set_ylim(0, 100)
    ax.set_xlabel("tasks seen (thousands)")
    ax.set_ylabel("tasks served by a habit (%)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.suptitle("Habits take over the work that repeats", x=0.125, ha="left", fontsize=15.5, weight="bold", y=1.0)
    fig.text(0.125, 0.925, "Simulation: 20,000 kinds of task, 10% one-offs, a habit after 3 identical successes. "
             "Numbers on the right: how concentrated demand is.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 6)


# ------------------------------------------------------------------ Figure 5
def fig05():
    """Calls, time and success over the stream, with an interface change half way."""
    S = R["stream"]; W = R["window"]; drift = A["DRIFT_AT"] / 1000
    fig, axes = plt.subplots(3, 1, figsize=(9.6, 8.4), sharex=True)
    pol = [("agent", "model at every step", AMBER, "-"), ("habits", "habits with guards", GREEN, "-"),
           ("no-guards", "habits without guards", RED, (0, (4, 2)))]
    keys = [("calls", "model calls per task"), ("latency", "seconds per task"), ("success", "tasks done right (%)")]
    for ax, (key, lab) in zip(axes, keys):
        for p, name, c, ls in pol:
            y = np.array(S[p][key]) * (100 if key == "success" else 1)
            x = (np.arange(len(y)) + 1) * W / 1000
            ax.plot(x, y, color=c, lw=2.0, ls=ls, label=name)
        ax.axvline(drift, color=MUTED, lw=1, ls=(0, (3, 3)))
        ax.set_ylabel(lab)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].legend(loc="upper right", frameon=False, fontsize=9.5)
    axes[0].text(drift + 1, axes[0].get_ylim()[1] * 0.55, "a quarter of the busiest\ninterfaces change",
                 fontsize=9.5, color=MUTED)
    axes[2].set_ylim(60, 101)
    house.note(axes[2], 66, 75, "without guards, errors stay", xy=(70, 85))
    house.note(axes[2], 13, 72, "guards catch the change", xy=(52, 96.5))
    axes[2].set_xlabel("tasks seen (thousands)")
    fig.subplots_adjust(top=0.88)
    fig.suptitle("Fewer calls, less time, no loss of success", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.975)
    fig.text(0.125, 0.925, "Simulation, demand concentration 1.0. Averages over windows of 2,000 tasks.",
             fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 7)


# ------------------------------------------------------------------ Figure 6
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
    ax.text(e["habit_share"] * 100 - 2, sp + 0.8, "the simulation", fontsize=9.5, color=NAVY, ha="right")
    house.note(ax, 102, 4.3, "the tools are now\nthe bottleneck", xy=(99, 2.9))
    house.note(ax, 20, 12.0, "the speed is in the last tenth", xy=(93, 9.6))
    ax.set_xlim(0, 120); ax.set_ylim(0.8, 16)
    ax.set_xlabel("tasks served by a habit (%)")
    ax.set_ylabel("speed-up over the agent alone")
    for sd in ("top", "right"):
        ax.spines[sd].set_visible(False)
    fig.suptitle("A law of the slowest part", x=0.125, ha="left", fontsize=15.5, weight="bold", y=1.0)
    fig.text(0.125, 0.925, f"Cost model: six tool calls, {tl} s per model call. "
             "Every task the model still drives keeps its full cost.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 5)


# ------------------------------------------------------------------ Figure 7
def fig07():
    """Where recent work sits: who writes the sequence, and how often a model chooses a step."""
    fig, ax = plt.subplots(figsize=(10.5, 6.6))
    ax.set_xlim(-0.2, 4.2); ax.set_ylim(-0.25, 3.35)
    cols = ["every step", "once per task", "only on a miss", "never"]
    rows = ["written by people", "planned by the model", "learned from traces"]
    for i, c in enumerate(cols):
        ax.text(i + 0.5, -0.12, c, ha="center", va="top", fontsize=10, color=INK)
    for j, r in enumerate(rows):
        ax.text(-0.15, j + 0.5, r, ha="right", va="center", fontsize=10, color=INK)
        for i in range(4):
            ax.add_patch(plt.Rectangle((i + 0.04, j + 0.04), 0.92, 0.92, fc=PANEL, ec="white", lw=2))
    # target cell
    ax.add_patch(plt.Rectangle((2.04, 2.04), 0.92, 0.92, fc=GREEN_T, ec=GREEN, lw=1.8))
    items = {
        (0, 1): [("ReAct, 2023", AMBER), ("Toolformer, 2023", AMBER)],
        (1, 1): [("ReWOO, 2023", NAVY), ("LLMCompiler, 2024", NAVY), ("Plan-then-execute,", NAVY), ("CaMeL, 2025", NAVY)],
        (3, 0): [("RPA scripts", MUTED), ("Arazzo workflows, 2024", MUTED), ("Agent workflows", MUTED)],
        (2, 0): [("Workflows with", MUTED), ("an agent fallback", MUTED)],
        (0, 2): [("Workflow memory,", PLUM), ("ExpeL, 2024", PLUM)],
        (1, 2): [("Plan caching, 2025", PLUM), ("Voyager skills, 2023", PLUM)],
        (2, 2): [("Skill induction,", GREEN), ("2025 and 2026", GREEN), ("SPACE chunks, 2026", GREEN),
                 ("This paper: habits", GREEN)],
        (3, 2): [("Process mining", MUTED), ("to fixed scripts", MUTED)],
        (2, 1): [("Speculative actions,", TEAL), ("2025 and 2026", TEAL), ("Decision models, 2026", TEAL)],
    }
    for (i, j), labs in items.items():
        top = j + 0.5 + (len(labs) - 1) * 0.11
        for k, (t, c) in enumerate(labs):
            ax.text(i + 0.5, top - k * 0.22, t, ha="center", va="center", fontsize=8.8, color=c,
                    weight="bold" if t.startswith("This paper") else "normal")
    ax.annotate("", xy=(3.9, -0.55), xytext=(0.1, -0.55), xycoords="data",
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.2), annotation_clip=False)
    ax.text(2.0, -0.7, "how often a model chooses the next step  (fewer: faster, more repeatable)",
            ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.axis("off")
    house.note(ax, 3.35, 3.2, "the agent writes its own workflows", xy=(2.9, 2.85))
    house.NOTES.append("the agent writes its own workflows")
    fig.subplots_adjust(top=0.82)
    fig.suptitle("A map of recent work", x=0.125, ha="left", fontsize=15.5, weight="bold", y=0.99)
    fig.text(0.125, 0.905, "Placed by my own reading of each paper. Columns: when a model picks the next tool. "
             "Rows: where the sequence comes from.", fontsize=9.5, color=MUTED, ha="left")
    _save(fig, 2)


if __name__ == "__main__":
    pathlib.Path("figures").mkdir(exist_ok=True)
    fig01(); fig02(); fig03(); fig04(); fig05(); fig06(); fig07()
