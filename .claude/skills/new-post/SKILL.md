---
name: new-post
description: Create and publish a new post on this Quarto site (AI, Honestly). Always asks first whether the post is an essay, an analysis, a note, a position paper or an overview, then follows the matching skill (write-essay, write-analysis, write-note, write-position-paper, write-overview) and the shared steps here. Every new post is first published to main as a draft in the review area (/drafts/), revised there, and promoted to the home page only on the user's approval. Use whenever the user asks to write, draft, create or publish a new post, article, essay, analysis, paper or note for the site.
---

# Create a new post

Every post on the site is one of five kinds. The kind sets the post's shape and the coloured badge on its card (home strip, theme tiles, archive):

| Kind | Badge | What it is | Typical length |
|---|---|---|---|
| `essay` | amber **ESSAY** / ESSAI | An argument or a reflection in the first person: one idea, carried through. Personal or speculative is fine. | 1 000–4 000 words |
| `analysis` | blue **ANALYSIS** / ANALYSE | A close reading of a source (paper, post, system), or a working paper that tests an idea with a model, a simulation or data. | 2 000–6 000 words |
| `note` | green **NOTE** / NOTE | Short and practical: assembles existing ideas into something you could ship, with a recipe and a way to test it. | 1 000–3 000 words |
| `position` | plum **POSITION PAPER** / ARTICLE DE POSITION | A deliberately provocative claim, stated precisely (often formally), defended with arguments and a model, with predictions that could prove it wrong. | 2 000–3 500 words |
| `overview` | teal **OVERVIEW** / PANORAMA | A map of a research area from many openly accessible sources: the main lines of work, how they relate, what is established and what is open. | 2 500–6 000 words |

## 1. Ask the kind — always

Before writing anything, ask with the AskUserQuestion tool, even if the request seems to imply a kind (then mark that kind as "(Recommended)" and put it first):

- Question: "Which kind of post should this be: an essay, an analysis, a note, a position paper or an overview?"
- Header: "Post kind"
- Options:
  - **Essay** — an argument or reflection in the first person, one idea carried through.
  - **Analysis** — a close reading of a source, or a working paper that tests an idea with a model or data.
  - **Note** — short and practical: a recipe you could ship, and a way to test it.
  - **Position paper** — a provocative claim, stated precisely and defended, with predictions that could prove it wrong.
  - **Overview** — a map of a research area from many accessible sources: main lines, what is settled, what is open.

AskUserQuestion takes at most four options: offer the four most plausible kinds for the request (recommended first) and drop the least likely one; the user can still type it under "Other", and the question text names all five.

In the same call, if they are not already clear, also ask for the topic tile(s) (`agentic-coding`, `fast-ai`, `human`, `dashboards`, `physics`, or none) and when to translate into French: after the English draft is approved (recommended: one translation instead of one per revision) or in the same commit as v1.

Then load and follow the matching skill: **write-essay**, **write-analysis**, **write-note**, **write-position-paper** or **write-overview**. It gives the structure; the steps below are shared.

## 2. Files: start in the drafts area

Every new post starts as a **draft**, published on `main` but only in the review area, and becomes a post when the user approves it (step 7).

| | Draft (review) | Post (published) |
|---|---|---|
| English | `drafts/<name>/` | `posts/YYYY-MM-DD-<name>/` |
| French | `fr/drafts/<name>/` | `fr/posts/YYYY-MM-DD-<name>/` |
| Listed on | https://scuenat.github.io/drafts/ (and `/fr/drafts/`) only | home page, archive, RSS feed, search, sitemap |

- **Version.** Every draft carries two extra front matter fields, right after `date:`, in both languages:

  ```yaml
  draft-version: 1        # +1 on every revision pushed to the drafts area (1, 2, 3 ...)
  draft-revised: YYYY-MM-DD   # the day of that revision
  ```

  The banner shows "Draft v<N>, not yet published. Revised <date>." and the drafts list shows "Draft v<N> · <date>". Raise the version, and set the date, on every push that changes the text, in English and French together (the French version always has the same number as the English one it translates). A push that changes only the site's machinery, not the text, keeps the number. `promote-draft.py` removes both fields when the draft is published.
- `<name>` is a short slug from the title (lowercase, hyphens), with **no date**: the date is added on promotion, so the draft's URL stays the same while it is revised.
- `drafts/_metadata.yml` (and `fr/drafts/_metadata.yml`) give drafts the posts' author and license, plus `search: false` and `draft-preview: true`. `draft-banner.lua` then adds a "Draft, not yet published" banner and a `noindex` tag; `sitemap-lastmod.py` drops drafts from the sitemap; the home, archive and feed listings only read `posts/`. Do not add `draft: true` (the site's `draft-mode: gone` would remove the page altogether).
- **Links from a draft** to published posts go through the root: `../../posts/<slug>/index.qmd` (French draft: `../../posts/<slug>/` for French posts, `../../../posts/<slug>/` for English ones). The French draft points at the English draft's files with `../../../drafts/<name>/<file>`. The promotion script rewrites all of these.
- The list pages are `drafts/index.qmd` and `fr/drafts/index.qmd` (template `drafts-list.ejs`). Their `placeholder.yml` keeps the listing non-empty, because Quarto warns on an empty listing; the template never shows it and prints "No drafts at the moment" instead. Never delete these files.
- Do **not** add the draft to series pages (`agentic-coding.qmd`), `about.qmd` or other posts' read-next boxes yet: those links go in at promotion.
- `index.qmd`, plus `figs.py` and `figures/` when there are figures (copy the palette and helpers from the newest post's `figs.py`; write each figure as SVG for the page and 400 dpi PNG for the share image; every `figs.py` switches on the site's house figure style right after `import matplotlib.pyplot as plt`, with the three lines that load `_figstyle/house.py`, and takes its colours from `house` (`NAVY`, `AMBER`, …); give each figure one to three handwritten notes for the remarks that carry the point: italic remarks, `house.NOTES`, `house.note()` or `ax.annotate` with an arrow, see **site-design** §7).
- **Order of work.** Write the text first (claims, sections, the argument), then the figures that serve it, so the figures do not shape the argument. Push v1 as soon as the text renders cleanly, rather than polishing everything first: the user reads the draft online and redirects early. Tell the user in a line what you are working on when a step takes long (research, simulation, figures).
- Read the newest post of the same kind first and match its tone and structure:
  `grep -l '^kind: <kind>' posts/*/index.qmd | tail -1`

## 3. Front matter

```yaml
---
title: "Title in Title Case"
subtitle: "One line that says what the post claims"
description: "Under ~155 characters where possible: the Google snippet and the listing summary."
date: YYYY-MM-DD   # the drafting date; promote-draft.py sets the publication date
citation: true
toc-depth: 2
categories: [<kind>, ai, ...]   # first category = the kind (essay | analysis | note | overview); working papers: paper; position papers: paper, position
kind: <kind>   # card marker: essay | analysis | note | position | overview
topics: [<tile-id>]   # ONE home-page theme tile (index.qmd); [] lands in "Also on the site"
image: figures/fig01.png   # or ../../social-card.jpg when there is no figure
resources:
  - figs.py
  - figures/*.png
---
```

- `topics:` names exactly one tile, the one that fits best. A post is listed in one tile only (`topic-tiles.ejs` keeps the first id), so a second id is ignored.
- `image:` is the post's card on the home page and in the archive: pick the figure that explains the post in one look, and check its top half reads alone (tall figures are cropped to their top). See **site-design**.
- `kind:` is required: without it the card shows no badge. Only `essay`, `analysis`, `note`, `position` and `overview` are valid.
- Categories are lowercase; reuse existing ones (`grep -h '^categories' posts/*/index.qmd | sort -u`).
- Author, license and the "Questions or objections?" footer come from `posts/_metadata.yml` and `discuss.lua`; do not add them.

## 4. House style (all kinds)

- Plain, short sentences, first person, no hype. Say what is claimed and what is not.
- **Follow the tighten-draft skill** before the wording pass: each idea in one place, the word budget for the kind, and `python3 .claude/skills/tighten-draft/repeats.py <file>` before each push.
- **Follow the write-plainly skill** for the wording, on every draft version: Stéphane's own voice (`.claude/skills/write-plainly/voice-sample.md`), everyday words, the plain sentence before any formula, and `python3 .claude/skills/write-plainly/readability.py <file>` before each push.
- **Follow the write-for-listening skill** too: the post must sound right through the Listen button (no "see Figure 1", no file names, symbols or abbreviations in the read text). Run `node .claude/skills/write-for-listening/listen-check.js drafts/<name> fr/drafts/<name>` after rendering, before each push, and fix every ✗.
- Open with a `::: {.callout-note appearance="simple"}` that starts with the kind and month in bold (**Essay, November 2026.** / **Analysis, …** / **Note …** / **Position paper, …** / **Overview, …**), says what the post is and where figures come from.
- Then `**In short.**` — one paragraph a busy reader can stop after.
- Numbered `##` sections (`## 1. …`) for essays and notes; plain headings are fine for analyses.
- Figures: `![**Figure N.** Caption. Schematic, my own.](figures/figNN.svg){fig-alt="…"}` — always a full `fig-alt`.
- Series: link both ways ("A follow-up to …" / "Continued in …"); for a post in a series (Agentic Coding, Fast and Local AI, Evenings with Physics; see `series.qmd`), add the `::: {.series-note}` line and add the post to the series page (`agentic-coding.qmd` and `fr/agentic-coding.qmd`) as a `::: {.series-step}` block (or `.series-step .is-followup` after the series) with its figure, as the existing steps show (see **site-design**). A new series gets its own page at the root and an entry in `contents:` of `series.qmd` and `fr/series.qmd`; ask the user before starting one.
- End with `::: {.read-next}` when there is a natural next post, then the disclaimer in `::: {.small}`:
  `*The views in this <essay|analysis|note|paper|overview> are my own and do not describe any product or plan of my employer.*`
- Never invent quotations, numbers or sources. Every external claim gets a link or a `[@key]` citation with a `references.bib`.

### Revising a published post

When a change matters to readers (a new section, a corrected result, a changed conclusion), add an entry to the post's front matter, newest first:

```yaml
updates:
  - date: YYYY-MM-DD
    note: "Added section 4 on what the model cannot see."
```

`updates.lua` shows it as an "Updated on …" note after the opening callout and sets the title block's modified date; the archive's "Recent changes" lists it. Typo fixes and small edits get no entry. When unsure, ask the user whether the change deserves one. Add the same entry, translated, to the French version (see **translate-fr**).

## 5. French version

By default the English draft is revised alone, and the French version is written once, when the user approves the English (before or together with the promotion in step 7b). Translate with v1 only if the user asked for it. Follow the **translate-fr** skill (it carries `kind:` over unchanged; the French badge labels come from `fr/index.qmd` and `fr/archive.qmd`).

## 6. Verify

```bash
quarto render 2>&1 | grep -iE "warn|error"   # must print nothing
grep -c '<name>' _site/index.html _site/archive.html _site/index.xml _site/search.json _site/sitemap.xml   # all 0 while it is a draft
grep -o 'href="[^"]*<name>[^"]*"' _site/drafts/index.html   # listed on the drafts page
```

If Quarto is missing, download `https://github.com/quarto-dev/quarto-cli/releases/download/v1.6.42/quarto-1.6.42-linux-amd64.tar.gz` into the scratchpad and run `quarto-1.6.42/bin/quarto`. Also check the page for unresolved citations (`grep -c '?@' _site/drafts/<name>/index.html` → 0) and that every figure file exists.

Before pushing, run the **review-post** skill: always the checks; the review agents only where its table says (v1, a rewrite, new sources, promotion), because they cost many tokens. Apply what is clearly right and keep the rest for the user. Look at every figure yourself too (a contact sheet of the PNGs is quickest). The review happens on the site: after each push (step 7a), give the user the draft's URL, `https://scuenat.github.io/drafts/<name>/`, with a short summary (see **review-draft**, "What to send"). Do not send a PDF unless the user asks for one.

## 7. Publish: the draft first, then the post

Commit only sources (never `_site/` or `_preview/`), and push straight to `main`; no pull request. If the session started on a detached HEAD or another branch, carry the commit onto `main` (`git checkout -B main origin/main && git cherry-pick <sha>`). Retry a push that fails on a network error up to 4 times (2 s, 4 s, 8 s, 16 s). Pushing to `main` publishes through `.github/workflows/publish.yml`; after it succeeds, check the follow-up "pages build and deployment" run, and re-run it once if it fails on an upload error such as ECONNRESET.

**7a. Publish the draft** as soon as the first version renders cleanly, so the user can read it at https://scuenat.github.io/drafts/<name>/ and on the list at https://scuenat.github.io/drafts/:

```bash
git checkout main 2>/dev/null || git checkout -B main origin/main
git pull --rebase origin main
git add drafts/<name> fr/drafts/<name>
git commit -m "Draft v1: <Title> (<kind>)"
git push -u origin main
```

Each revision goes the same way: raise `draft-version` by one and set `draft-revised` to today in both languages, then `git commit -m "Draft v<N>: <Title> (<what changed>)"`, and give the user the URL and what changed. Drafts are not announced: no newsletter, no series page, no `updates:` entries.

**7b. Promote it**, only when the user says the draft is approved (for example "publish it", "promote it", "approved"):

```bash
python3 .claude/skills/new-post/promote-draft.py <name> [YYYY-MM-DD]   # default date: today
```

The script moves `drafts/<name>/` to `posts/<date>-<name>/` and `fr/drafts/<name>/` to `fr/posts/<date>-<name>/` with `git mv`, sets `date:` to the publication date, rewrites the links listed in step 2, and points any page that linked the draft at the new folder. Then:

- add the post where it belongs: series page (`agentic-coding.qmd` and `fr/agentic-coding.qmd`), the `::: {.series-note}`, read-next boxes of earlier posts if the series calls for it;
- before promoting, run **review-post** on the final version: a full source check is not optional at this step; the post-reviewer only if the text changed much since its last review;
- render and check that the post now appears first on the home strip, in the archive and in the feed (`grep -o 'kind-badge kind-[a-z]*' _site/index.html | head -3`), that `_site/drafts/` no longer lists it, and that `grep -rn 'drafts/<name>' --include=*.qmd .` prints nothing;
- commit and push:

```bash
git add -A drafts fr/drafts posts/<date>-<name> fr/posts/<date>-<name> <series or other pages you touched>
git commit -m "New <kind>: <Title> (English and French)"
git push -u origin main
```

The old draft URL stops working after promotion; that is expected, since drafts are never linked from outside the review area.

A post that is already published is revised in place under `posts/` (see "Revising a published post"), not moved back to the drafts.
