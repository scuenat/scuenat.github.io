"""Simulation for "Fast Agentic AI" (position paper).

A toy stream of agent tasks, run five ways:

  agent      a large language model chooses every step (one call per tool call, plus one to finish);
  habits     a habit memory in front of the agent: after k identical successful traces of the same
             kind of task, the sequence is compiled into a habit and replayed without the model;
             every step of a habit has a guard (a cheap check of its precondition and result);
  no-guards  the same habit memory without guards: a wrong habit runs to the end;
  tiny       a tiny model chooses the steps of familiar kinds of task (seen solved before, on the
             current interface); when it is unsure it hands over to the large model;
  tiers      all three: a habit if one fits, else the tiny model if the kind is familiar, else the
             large model. A guard that fails hands the task to the tiny model, then the large one.

Everything here is an assumption, chosen to be plausible, not measured. Change them below.
Run: python3 sim.py   (needs numpy). Writes results.json, read by figs.py.
"""
import json
import numpy as np

SEED = 7

# ---------------- assumptions (seconds, probabilities) ----------------
M = 20_000          # kinds of task (intents) that can repeat
T = 100_000         # tasks in the stream
NOVEL = 0.10        # share of tasks that are one-offs: they never repeat, so never become habits
ZIPF = 1.0          # how concentrated demand is: weight of kind i is i**-ZIPF
STEPS = (3, 10)     # tool calls per task, uniform in this range (inclusive)
T_LLM = 1.5         # one model call that chooses the next step
T_TOOL = 0.3        # one tool call
T_MATCH = 0.02      # recognise the task and look the habit up
T_SLOT = 0.10       # small model fills the habit's parameters from the request
P_STEP = 0.985      # chance the model chooses a step correctly (errors compound)
K = 3               # identical successful traces needed before a habit is compiled
MISMATCH = 0.01     # chance the matcher picks a habit that does not fit this request
GUARD = 0.97        # chance a guard catches a step that does not fit
T_TINY = 0.15       # one call to a tiny model (under a billion parameters, on the same machine)
P_TINY = 0.98       # chance the tiny model chooses a step right, on a familiar kind of task
CONF = 0.80         # chance the tiny model notices its own wrong step and hands over
DRIFT_AT = 50_000   # at this task, some interfaces change ...
DRIFT_SHARE = 0.25  # ... for this share of the most used kinds of task (top 100)
WINDOW = 2000


def make_world(rng, zipf=ZIPF):
    w = np.arange(1, M + 1, dtype=float) ** -zipf
    w /= w.sum()
    n = rng.integers(STEPS[0], STEPS[1] + 1, size=M)
    return w, n


def run(policy, rng, w, n, k=K, drift=True):
    """Return per-task arrays: latency, large-model calls, success, tier, kinds, tiny-model calls.

    tier: 0 large model, 1 tiny model, 2 habit (the tier that finished the task)."""
    kinds = rng.choice(M, size=T, p=w)
    novel = rng.random(T) < NOVEL
    version = np.zeros(M, dtype=int)          # current version of each kind's correct sequence
    streak = np.zeros(M, dtype=int)           # identical successful traces seen for this version
    habit = np.full(M, -1)                    # version the stored habit was compiled from (-1: none)
    known = np.full(M, -1)                    # version on which this kind was last solved (-1: never)
    drifted = set()
    if drift:
        top = np.arange(100)
        drifted = set(rng.choice(top, size=int(DRIFT_SHARE * len(top)), replace=False).tolist())
    use_habits = policy in ("habits", "no-guards", "tiers")
    use_tiny = policy in ("tiny", "tiers")

    lat = np.zeros(T); calls = np.zeros(T); tcalls = np.zeros(T)
    ok = np.zeros(T, dtype=bool); tier = np.zeros(T, dtype=int)

    def large(i):
        steps = n[i]
        return steps * (T_LLM + T_TOOL) + T_LLM, steps + 1, rng.random() < P_STEP ** steps

    def tiny(i):
        """Tiny model drives; returns (time, tiny calls, large calls, success, finished by tiny)."""
        steps = n[i]
        for s_ in range(1, steps + 1):
            if rng.random() >= P_TINY:                        # a wrong step
                if rng.random() < CONF:                       # it notices, and hands over
                    t, c, s = large(i)
                    return s_ * (T_TINY + T_TOOL) + t, s_, c, s, False
                return steps * (T_TINY + T_TOOL) + T_TINY, steps + 1, 0, False, True
        return steps * (T_TINY + T_TOOL) + T_TINY, steps + 1, 0, True, True

    def learn(i, s):
        known[i] = version[i] if s else known[i]
        if not use_habits:
            return
        if s:
            streak[i] += 1
            if streak[i] >= k and habit[i] < 0:
                habit[i] = version[i]
        else:
            streak[i] = 0

    def fallback(j, i, t0):
        """No habit (or a failed guard): the tiny model if the kind is familiar, else the large model."""
        if use_tiny and not novel[j] and known[i] == version[i]:
            t, tc, c, s, by_tiny = tiny(i)
            lat[j], tcalls[j], calls[j], ok[j], tier[j] = t0 + t, tc, c, s, 1 if by_tiny else 0
        else:
            t, c, s = large(i)
            lat[j], calls[j], ok[j], tier[j] = t0 + t, c, s, 0
        learn(i, ok[j])

    for j, i in enumerate(kinds):
        if drift and j == DRIFT_AT:
            for d in drifted:
                version[d] += 1
                streak[d] = 0
        t0 = T_MATCH if policy != "agent" else 0.0
        if novel[j] or not use_habits or habit[i] < 0:
            fallback(j, i, t0)
            continue

        # a habit exists: replay it
        stale = habit[i] != version[i]                # the world changed under it
        wrong = stale or (rng.random() < MISMATCH)    # or the matcher picked the wrong one
        steps = n[i]
        if not wrong:
            lat[j] = T_MATCH + T_SLOT + steps * T_TOOL
            ok[j] = True; tier[j] = 2
            continue
        if policy != "no-guards" and rng.random() < GUARD:
            # caught at a random step: stop, hand the task over
            done = rng.integers(1, steps + 1)
            if stale:                                  # the habit no longer fits: drop it, relearn
                habit[i] = -1; streak[i] = 0
            fallback(j, i, T_MATCH + T_SLOT + done * T_TOOL)
            continue
        # not caught: the habit runs to the end and the result is wrong
        lat[j] = T_MATCH + T_SLOT + steps * T_TOOL
        ok[j] = False; tier[j] = 2
    return lat, calls, ok, tier, kinds, tcalls


def windows(x):
    return [float(v) for v in x.reshape(-1, WINDOW).mean(axis=1)]


def main():
    out = {"assumptions": {k: v for k, v in globals().items() if k.isupper() and not k.startswith("_")}}
    rng = np.random.default_rng(SEED)
    w, n = make_world(rng)
    out["steps_mean"] = float((w * n).sum())

    stream = {}
    for policy in ("agent", "habits", "no-guards", "tiny", "tiers"):
        lat, calls, ok, tier, _, tcalls = run(policy, np.random.default_rng(SEED + 1), w, n)
        byh = tier == 2
        stream[policy] = {
            "latency": windows(lat), "calls": windows(calls),
            "success": windows(ok.astype(float)), "habit_share": windows(byh.astype(float)),
            "tiny_share": windows((tier == 1).astype(float)), "large_share": windows((tier == 0).astype(float)),
            "total": {
                "latency_mean": float(lat.mean()), "latency_median": float(np.median(lat)),
                "calls_mean": float(calls.mean()), "success": float(ok.mean()),
                "habit_share": float(byh.mean()),
                "before_drift": {"latency_mean": float(lat[DRIFT_AT - 10_000:DRIFT_AT].mean()),
                                 "calls_mean": float(calls[DRIFT_AT - 10_000:DRIFT_AT].mean()),
                                 "success": float(ok[DRIFT_AT - 10_000:DRIFT_AT].mean()),
                                 "habit_share": float(byh[DRIFT_AT - 10_000:DRIFT_AT].mean())},
                "after_drift_2k": {"success": float(ok[DRIFT_AT:DRIFT_AT + 2000].mean())},
                "end": {"latency_mean": float(lat[-10_000:].mean()), "success": float(ok[-10_000:].mean()),
                        "habit_share": float(byh[-10_000:].mean()), "calls_mean": float(calls[-10_000:].mean()),
                        "tiny_share": float((tier[-10_000:] == 1).mean()),
                        "large_share": float((tier[-10_000:] == 0).mean()),
                        "tiny_calls_mean": float(tcalls[-10_000:].mean()),
                        "latency_median": float(np.median(lat[-10_000:]))},
            },
        }
    out["stream"] = stream
    out["window"] = WINDOW

    # how coverage depends on how concentrated demand is, and on k (no drift)
    zipfs = [0.6, 0.8, 1.0, 1.2, 1.4]
    ks = [1, 3, 10]
    cov = {}
    for k in ks:
        row = []
        for z in zipfs:
            r = np.random.default_rng(SEED + 2)
            wz, nz = make_world(r, z)
            lat, calls, ok, tier, kd, _ = run("habits", r, wz, nz, k=k, drift=False)
            byh = tier == 2
            base = nz[kd[-10_000:]] * (T_LLM + T_TOOL) + T_LLM      # the agent alone, same tasks
            row.append({"zipf": z, "habit_share_end": float(byh[-10_000:].mean()),
                        "speedup_end": float(base.mean() / lat[-10_000:].mean()),
                        "calls_end": float(calls[-10_000:].mean()),
                        "curve": windows(byh.astype(float))})
        cov[str(k)] = row
    out["coverage"] = {"zipfs": zipfs, "ks": ks, "by_k": cov}

    # who serves the work at the end, by tier, for each level of repetition (k = 3, no drift)
    tiers = {}
    for p in ("habits", "tiny", "tiers"):
        row = []
        for z in zipfs:
            r = np.random.default_rng(SEED + 3)
            wz, nz = make_world(r, z)
            lat, calls, ok, tier, kd, tc = run(p, r, wz, nz, drift=False)
            e = slice(-10_000, None)
            row.append({"zipf": z, "habit": float((tier[e] == 2).mean()), "tiny": float((tier[e] == 1).mean()),
                        "large": float((tier[e] == 0).mean()), "calls": float(calls[e].mean()),
                        "latency": float(lat[e].mean()), "success": float(ok[e].mean())})
        tiers[p] = row
    out["by_tier"] = tiers

    # how much the tiny tier depends on how good the tiny model is (all three drivers, last 10,000 tasks)
    global P_TINY, CONF
    keep = (P_TINY, CONF)
    sens = []
    for pt, cf in [(0.98, 0.8), (0.97, 0.8), (0.95, 0.8), (0.97, 0.6), (0.95, 0.5)]:
        P_TINY, CONF = pt, cf
        lat, calls, ok, tier, _, _ = run("tiers", np.random.default_rng(SEED + 1), w, n)
        e = slice(-10_000, None)
        sens.append({"p_tiny": pt, "conf": cf, "calls": float(calls[e].mean()),
                     "latency": float(lat[e].mean()), "success": float(ok[e].mean())})
    P_TINY, CONF = keep
    out["tiny_sensitivity"] = sens

    # share of demand held by the top kinds, for the text
    for z in zipfs:
        wz = np.arange(1, M + 1, dtype=float) ** -z; wz /= wz.sum()
        out.setdefault("head_share", {})[str(z)] = {"top10": float(wz[:10].sum()),
                                                     "top100": float(wz[:100].sum())}

    with open("results.json", "w") as f:
        json.dump(out, f, indent=1)
    s = stream
    for p in s:
        print(p, json.dumps(s[p]["total"]))
    for k in ks:
        print("k", k, [(c["zipf"], round(c["habit_share_end"], 3), round(c["speedup_end"], 2)) for c in cov[str(k)]])
    print("head", out["head_share"])
    print("sens", [(c["p_tiny"], c["conf"], round(c["calls"], 2), round(c["latency"], 2), round(c["success"], 3))
                   for c in out["tiny_sensitivity"]])
    for p, row in out["by_tier"].items():
        print(p, [(c["zipf"], round(c["habit"], 2), round(c["tiny"], 2), round(c["large"], 2),
                   round(c["calls"], 2), round(c["latency"], 2), round(c["success"], 3)) for c in row])


if __name__ == "__main__":
    main()
