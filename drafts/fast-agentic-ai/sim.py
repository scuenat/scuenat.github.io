"""Simulation for "Fast Agentic AI" (position paper).

A toy stream of agent tasks, run three ways:

  agent      a language model chooses every step (one model call per tool call, plus one to finish);
  habits     a habit memory in front of the agent: after k identical successful traces of the same
             kind of task, the sequence is compiled into a habit and replayed without the model;
             every step of a habit has a guard (a cheap check of its precondition and result);
  no-guards  the same habit memory without guards: a wrong habit runs to the end.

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
DRIFT_AT = 50_000   # at this task, some interfaces change ...
DRIFT_SHARE = 0.25  # ... for this share of the most used kinds of task (top 100)
WINDOW = 2000


def make_world(rng, zipf=ZIPF):
    w = np.arange(1, M + 1, dtype=float) ** -zipf
    w /= w.sum()
    n = rng.integers(STEPS[0], STEPS[1] + 1, size=M)
    return w, n


def run(policy, rng, w, n, k=K, drift=True):
    """Return per-task arrays: latency, model calls, success, served-by-habit."""
    kinds = rng.choice(M, size=T, p=w)
    novel = rng.random(T) < NOVEL
    version = np.zeros(M, dtype=int)          # current version of each kind's correct sequence
    streak = np.zeros(M, dtype=int)           # identical successful traces seen for this version
    habit = np.full(M, -1)                    # version the stored habit was compiled from (-1: none)
    drifted = set()
    if drift:
        top = np.arange(100)
        drifted = set(rng.choice(top, size=int(DRIFT_SHARE * len(top)), replace=False).tolist())

    lat = np.zeros(T); calls = np.zeros(T); ok = np.zeros(T, dtype=bool); byh = np.zeros(T, dtype=bool)

    def agent(i):
        steps = n[i]
        t = steps * (T_LLM + T_TOOL) + T_LLM
        success = rng.random() < P_STEP ** steps
        return t, steps + 1, success

    for j, i in enumerate(kinds):
        if drift and j == DRIFT_AT:
            for d in drifted:
                version[d] += 1
                streak[d] = 0
        if policy == "agent" or novel[j] or habit[i] < 0:
            t, c, s = agent(i)
            if policy != "agent" and novel[j]:
                t += T_MATCH                   # looked for a habit; a one-off never has one
            elif policy != "agent":
                t += T_MATCH                   # looked for a habit, found none
                if s:
                    streak[i] += 1
                    if streak[i] >= k:
                        habit[i] = version[i]
                else:
                    streak[i] = 0
            lat[j], calls[j], ok[j] = t, c, s
            continue

        # a habit exists: replay it
        stale = habit[i] != version[i]                # the world changed under it
        wrong = stale or (rng.random() < MISMATCH)    # or the matcher picked the wrong one
        steps = n[i]
        if not wrong:
            lat[j] = T_MATCH + T_SLOT + steps * T_TOOL
            ok[j] = True; byh[j] = True
            continue
        if policy == "habits" and rng.random() < GUARD:
            # caught at a random step: stop, hand the task to the agent
            done = rng.integers(1, steps + 1)
            t, c, s = agent(i)
            lat[j] = T_MATCH + T_SLOT + done * T_TOOL + t
            calls[j], ok[j] = c, s
            if stale:                                  # the habit no longer fits: drop it, relearn
                habit[i] = -1
                streak[i] = 1 if s else 0
            continue
        # not caught: the habit runs to the end and the result is wrong
        lat[j] = T_MATCH + T_SLOT + steps * T_TOOL
        ok[j] = False; byh[j] = True
    return lat, calls, ok, byh, kinds


def windows(x):
    return [float(v) for v in x.reshape(-1, WINDOW).mean(axis=1)]


def main():
    out = {"assumptions": {k: v for k, v in globals().items() if k.isupper()}}
    rng = np.random.default_rng(SEED)
    w, n = make_world(rng)
    out["steps_mean"] = float((w * n).sum())

    stream = {}
    for policy in ("agent", "habits", "no-guards"):
        lat, calls, ok, byh, _ = run(policy, np.random.default_rng(SEED + 1), w, n)
        stream[policy] = {
            "latency": windows(lat), "calls": windows(calls),
            "success": windows(ok.astype(float)), "habit_share": windows(byh.astype(float)),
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
                        "habit_share": float(byh[-10_000:].mean()), "calls_mean": float(calls[-10_000:].mean())},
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
            lat, calls, ok, byh, kd = run("habits", r, wz, nz, k=k, drift=False)
            base = nz[kd[-10_000:]] * (T_LLM + T_TOOL) + T_LLM      # the agent alone, same tasks
            row.append({"zipf": z, "habit_share_end": float(byh[-10_000:].mean()),
                        "speedup_end": float(base.mean() / lat[-10_000:].mean()),
                        "calls_end": float(calls[-10_000:].mean()),
                        "curve": windows(byh.astype(float))})
        cov[str(k)] = row
    out["coverage"] = {"zipfs": zipfs, "ks": ks, "by_k": cov}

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


if __name__ == "__main__":
    main()
