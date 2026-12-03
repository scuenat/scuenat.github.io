---
name: tighten-draft
description: Condense a post on this site and remove repetition, so each idea is said once, in one place, and every paragraph earns its place. Gives the role of each part (opening note, summary, claims, sections, conclusion), word budgets per kind, the cuts that work, and a script that finds repeated ideas and long sections. Use on every draft before it is pushed (new-post, write-essay, write-analysis, write-note, write-position-paper, write-overview), and whenever the user asks to shorten, condense, tighten, smooth, "be to the point", or "avoid repeating".
---

# Tighten a draft

A first draft says its thesis five times and its main argument three times. Readers notice,
and listeners notice more. This skill comes after the argument is right and before the
wording pass of **write-plainly**: cut first, then polish what is left.

## 1. One place per idea

Each part of a post has one job. Restating the thesis is allowed only where the job asks for it.

| Part | Its job | Says the thesis? |
|---|---|---|
| Opening note (callout) | What kind of piece, what it follows, how to read the figures. 3 to 5 sentences. | No |
| Abstract / In short | The whole argument for a reader who stops here. | Yes, once |
| Claims / Key takeaways | One line per claim, no reasons. | Yes, as claim 1 |
| Introduction | The moment or the problem, and why now. Not a second abstract. | Once, as the quoted provocation (position papers) or the last sentence |
| Body sections | Each argument once, where it is developed in full. | No |
| Objections | Only objections not already answered in the body; one or two sentences each. | No |
| Conclusion | The image or sentence the reader keeps. Not a summary. | One line |

If two sections make the same argument, keep it where the evidence or the model is, and
replace the other with nothing (or a five-word pointer).

## 2. Budgets

Words read aloud, without front matter, figures, tables, code, fold-out boxes or references
(the script measures this):

| Kind | Whole post | One section | Abstract / In short |
|---|---|---|---|
| Essay | 3,000 | 600 | 150 |
| Note | 2,500 | 500 | 120 |
| Position paper | 3,500 | 650 | 140 |
| Analysis | 5,000 | 900 | 160 |
| Overview | 5,500 | 900 | 160 |

These are ceilings, not targets. A post under budget is not a problem.

## 3. Cuts that work

- **Literature as a list of verbs.** One sentence per work: what it did, its headline number,
  the citation. Group related works in one paragraph with a bold lead ("**Plan once.**").
  Drop the method details a reader can follow in the paper.
- **Captions say what to see, not the whole story.** Two or three sentences; the method lives
  in the text or the code, the description lives in `fig-alt`.
- **No signposts that announce.** Cut "So here is the provocation:", "This section argues",
  "As we saw above". Say the thing.
- **Merge the plain sentence and its restatement.** "In words: … More precisely: …" keeps one.
- **Objections that repeat the body** become one line or go.
- **Numbers once.** A result appears in the simulation section; elsewhere refer to it in words
  ("the simulation") without the number.
- **Keep every number, caveat and citation that carries the argument** (write-plainly rule 10).
  Tightening removes repetition, not precision.

## 4. Check

```bash
python3 .claude/skills/tighten-draft/repeats.py drafts/<name>/index.qmd
```

It prints the words per section against the budget, the length of the opening summary,
pairs of paragraphs in different sections that share word sequences, and phrases used three
times or more. Expected overlaps: claim 1 with the quoted provocation, a claim with the
section that defines it. Anything else is a candidate to cut. Then run the **write-plainly**
and **write-for-listening** checks again, because cutting changes sentences.

For a second opinion, the **review-post** skill runs the `post-reviewer` agent, which reads
the whole draft cold and lists repetitions and cuts with exact quotes.
