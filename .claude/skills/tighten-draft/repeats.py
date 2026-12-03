#!/usr/bin/env python3
"""Find repetition and length problems in a post (index.qmd).

Usage: python3 .claude/skills/tighten-draft/repeats.py drafts/<name>/index.qmd [--kind position]

Reports, for the text a reader actually reads (front matter, figures, code, maths, tables,
fold-out boxes and the reference list are left out):
  1. words per section, against the budget for the post's kind;
  2. pairs of paragraphs in different sections that say the same thing (shared word sequences);
  3. phrases of three or more content words used three times or more;
  4. the opening summary (abstract or "In short") against the longest allowed.
It finds candidates; you decide. The abstract, the claims box and the conclusion restate the
thesis on purpose, once each; anything beyond that is a repetition to cut.
"""
import re
import sys
from collections import Counter, defaultdict

STOP = set("""a an the and or but if then so of to in on at by for with from as is are was were be been
being it its this that these those there their they them we our you your i my me he she his her not no
do does did can could would should will may might must than too very just also only into over under
about after before when while what which who whom how why all any each every some such more most other
own same both few one two three per via up out off again once here""".split())

# Words per section that start to feel long, by kind (body only, excluding References).
BUDGET = {
    "essay": {"total": 3000, "section": 600, "summary": 150},
    "note": {"total": 2500, "section": 500, "summary": 120},
    "position": {"total": 3500, "section": 650, "summary": 140},
    "analysis": {"total": 5000, "section": 900, "summary": 160},
    "overview": {"total": 5500, "section": 900, "summary": 160},
}


def body_of(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    front, body = (m.group(1), text[m.end():]) if m else ("", text)
    kind = re.search(r"^kind:\s*(\w+)", front, re.M)
    body = body.split("\n## References")[0].split("\n## Références")[0]
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    body = re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)
    # drop fold-out boxes (collapse="true"), which are optional reading
    body = re.sub(r":::\s*\{[^}]*collapse=\"true\"[^}]*\}.*?\n:::\s*\n", "", body, flags=re.S)
    return (kind.group(1) if kind else "essay"), body


def paragraphs(body):
    section, out = "(opening)", []
    for block in re.split(r"\n\s*\n", body):
        b = block.strip()
        if not b:
            continue
        if b.startswith("## "):
            section = b[3:].strip()
            continue
        if b.startswith(("![", "|", ":::", ": **Table", "```")):
            continue
        b = re.sub(r"^:::.*$", "", b, flags=re.M).strip()
        b = re.sub(r"\[@[^\]]*\]", "", b)
        b = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", b)
        b = re.sub(r"\$[^$]*\$", "", b)
        b = re.sub(r"[*_>`]", "", b)
        if b:
            out.append((section, b))
    return out


def tokens(t):
    return re.findall(r"[a-zà-ÿ0-9']+", t.lower())


def content(t):
    return [w for w in tokens(t) if w not in STOP and len(w) > 2]


def grams(ws, n):
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    path = sys.argv[1]
    kind, body = body_of(open(path, encoding="utf-8").read())
    if "--kind" in sys.argv:
        kind = sys.argv[sys.argv.index("--kind") + 1]
    budget = BUDGET.get(kind, BUDGET["essay"])
    paras = paragraphs(body)

    # 1. words per section
    per = defaultdict(int)
    for sec, p in paras:
        per[sec] += len(tokens(p))
    total = sum(per.values())
    flag = "FIX" if total > budget["total"] else "ok "
    print(f"[{flag}] {total} words read (budget for a {kind}: {budget['total']})")
    for sec, n in per.items():
        mark = "  <- long" if n > budget["section"] and sec != "(opening)" else ""
        print(f"       {n:5d}  {sec}{mark}")

    # summary length
    for sec, p in paras:
        if p.startswith(("Abstract.", "In short.", "En bref.", "Résumé.")):
            n = len(tokens(p))
            print(f"[{'FIX' if n > budget['summary'] else 'ok '}] opening summary: {n} words (at most {budget['summary']})")
            break

    # 2. paragraphs that say the same thing, in different sections
    print("\nParagraphs that overlap (shared 3-word content sequences, different sections):")
    cg = [(s, p, grams(content(p), 3)) for s, p in paras]
    pairs = []
    for i in range(len(cg)):
        for j in range(i + 1, len(cg)):
            si, pi, gi = cg[i]; sj, pj, gj = cg[j]
            if si == sj or not gi or not gj:
                continue
            shared = gi & gj
            if len(shared) >= 2:
                pairs.append((len(shared), si, pi, sj, pj, shared))
    pairs.sort(key=lambda x: -x[0])
    for n, si, pi, sj, pj, shared in pairs[:12]:
        ex = "; ".join(" ".join(g) for g in list(shared)[:3])
        print(f"  {n:2d} shared  [{si}] \"{pi[:60]}…\"\n            [{sj}] \"{pj[:60]}…\"\n            e.g. {ex}")
    if not pairs:
        print("  none")

    # 3. phrases used three times or more
    print("\nPhrases of three content words used 3 times or more:")
    cnt = Counter()
    for s, p in paras:
        ws = content(p)
        cnt.update(tuple(ws[i:i + 3]) for i in range(len(ws) - 2))
    rep = [(c, g) for g, c in cnt.items() if c >= 3]
    for c, g in sorted(rep, reverse=True)[:15]:
        print(f"  {c}x  {' '.join(g)}")
    if not rep:
        print("  none")


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    main()
