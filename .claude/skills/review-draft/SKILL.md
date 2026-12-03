---
name: review-draft
description: How the user reviews a draft of a post before it is promoted to the home page. By default the review happens on the site itself, at https://scuenat.github.io/drafts/<name>/, after each push to main: give the URL and a short summary, and send no PDF. Only when the user asks to see, read or preview a draft here (or a published post being revised in place, which has no draft URL), render the page with the site's own theme and send it as ONE PDF at phone width. Use after every draft push (new-post, write-essay, write-analysis, write-note, write-position-paper, write-overview, translate-fr), and whenever the user asks to see, read, review or preview a draft.
---

# Review a draft

Drafts are pushed to `main` and published only in the review area, with a "Draft" banner and `noindex` (see **new-post**, step 7a). That page *is* the review copy: the real theme, figures, equations and citations, on the user's own phone. So, by default:

1. Push the draft (new-post step 7a).
2. Give the user, in the reply, what is listed under "What to send" (section 3), with the draft's URL.
3. Stop and wait.

No PDF by default: it duplicates the page the user can already open, and costs a long render. Send one only

- when the user asks for a PDF, or to see the draft here;
- for a **published post revised in place** (under `posts/`), which has no draft URL, before pushing a change that matters to readers.

When a PDF is wanted, these rules apply. What not to send:
- an HTML file, which does not load in the user's app;
- a series of screenshots, because the user wants one document;
- a separate doc, which does not look like the site (use one only if the user asks for a doc to comment on).

## 1. Render and print

```bash
.claude/skills/review-draft/preview.sh drafts/<name> [path/to/quarto] [width]
# French: .claude/skills/review-draft/preview.sh fr/drafts/<name> [path/to/quarto]
# A published post under revision: posts/<YYYY-MM-DD-slug> or fr/posts/<YYYY-MM-DD-slug>
```

- The script renders only this page inside the site project, so it gets the real theme, navbar, badges, callouts, citations and footer.
- It then serves `_site` locally and prints the page with `pdf.js` to `_preview/<slug>.pdf`, which is git-ignored. The PDF uses the on-screen look, not the print stylesheet.
- Pages are 430 px wide by default, one phone screen each, so the text stays large on a phone.
- Page breaks never fall inside a figure, a table, a callout or an equation, nor right after a heading. Wide tables wrap to the page instead of being cut off.
- The site loads KaTeX from a CDN that the sandbox may block. The script then fetches KaTeX once with `npm pack` and serves it locally, so equations render as they will online.
- If Quarto is missing, download it as in **new-post** (step 6) into the scratchpad and pass the binary as the second argument.
- Fix every warning it prints and run it again.

## 2. Check before sending

Read the PDF yourself with the Read tool (`pages`, at most 20 per call) and look at every page. Check that:
- every figure appears whole and no label overlaps a line or runs off the edge (on phones the site shows figures edge to edge, so keep `savefig.pad_inches` at 0.35 or more in `figs.py`);
- equations are typeset, with no raw `\pi` or `$…$` showing;
- tables show every column, and citations show as names and years, not `?@key`.

Fix what you find in the post, in `figs.py` or in `pdf.js`, then rerun step 1.

## 3. What to send

1. Only when a PDF is wanted: make one **SendUserFile** call with it, `display: "render"` and `status: "normal"`. The caption names the post and says it is the full draft as it will render on a phone.
2. In the reply, always give only:
   - kind, title, topic tile(s) and word count of the body;
   - the thesis or main point in two or three sentences;
   - the few points that need the author's judgement, such as unverified sources, strong wording, or a place where a personal example would help;
   - the draft's version (v<N>) and what changed since the previous one;
   - the draft's address, https://scuenat.github.io/drafts/<name>/ (French: /fr/drafts/<name>/), and the list of all drafts, https://scuenat.github.io/drafts/, once it has been pushed (new-post step 7a);
   - the question: what to change, or approve to publish it on the home page.

Do not paste the text into the chat as well: the draft page (or the PDF, when one was asked for) is the review copy.

## 4. Revise in the drafts area, promote only on approval

- New posts are drafts under `drafts/<name>/` and `fr/drafts/<name>/` (see **new-post**, step 2). They are pushed to `main` from the first version on (new-post step 7a): pushing a draft publishes it only at https://scuenat.github.io/drafts/<name>/, listed on https://scuenat.github.io/drafts/, with a "Draft" banner and `noindex`, and nowhere else on the site.
- Apply every change the user asks for in the draft, raise `draft-version` by one and set `draft-revised` to today (English and French alike; see **new-post**, step 2), push it to `main` again, then give the URL and what changed (section 3); a PDF only if asked. Each revision goes through the same loop. Never commit `_preview/` or `_site/`.
- Only when the user approves, promote the draft with `promote-draft.py` (new-post step 7b): that is the step that puts it on the home page, the archive and the feed. The French version is written after the English is approved (see **new-post**, step 5) and reviewed the same way, at /fr/drafts/<name>/, unless the user said the English approval covers it.
