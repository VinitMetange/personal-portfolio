---
name: newsletter-edition
description: Write, publish or correct a newsletter edition on this site (AI-Telecom Brief, The Agentic PM Brief, The AI Signal). Use when asked for a new edition, issue or brief, to turn a draft into an edition page, or to fix a claim, date or headline in a published one.
---

# Newsletter edition

Every edition is a self-contained HTML page in `docs/newsletter/` with its own inline CSS. It is listed in two other places, and those are easy to forget.

| Series | File | Edition label |
|---|---|---|
| AI-Telecom Brief | `telecom-edition-N.html` | Edition #N, Month YYYY |
| The Agentic PM Brief | `ai-pm-edition-N.html` | Edition #N, Month YYYY |
| The AI Signal | `ai-signal-YYYY-MM-DD.html` | Edition #N, full date |

If the series or topic isn't clear from the request, ask. Everything else can be worked out from the existing editions.

## New edition

### 1. Research before drafting

These pages make checkable claims about specs, laws, launches and numbers. Edition 7 of the AI-Telecom Brief was published with the wrong EU AI Act date, scope, assessment route and registration rule. Fixing it changed the headline and four files. So:

- Open the primary source for every date, number, quote, legal claim and spec clause: the regulation, the 3GPP document, the company's own release, the paper. Don't rely on memory or a search snippet.
- For laws and standards, look for later amendments, and record the version and clause you read.
- Keep three things apart: announced, in force, and applies from. The same goes for lab trial, beta and commercial launch.
- State scope exactly. "May be high-risk if it is a safety component" and "is high-risk" are different claims.
- If only a secondary source is available, say so in the text, as Edition 9 does. If a claim can't be sourced, cut it.
- Never invent a source, quote, figure or first-hand experience for Vinit. If the piece needs their own experience or opinion and they haven't given it, ask, or mark it clearly for them to confirm.

### 2. Build the page

Copy the newest edition in the same series and replace its content. Start from the newest because the markup has changed over time. For telecom that is currently Edition 9.

Update all of these, since leftovers from the copied page are the usual mistake:

- `<title>` and meta description
- breadcrumb title, masthead edition number and date
- eyebrow, `<h1>`, read time, spec tags
- summary callout (no "TL;DR" label)
- diagrams and their `aria-label`, tables, source list
- footer text and the link to the previous edition

Sections by series:

- **AI-Telecom Brief:** The Lead, Deep Dive, Standards Watch (table), One Thing to Know, Vinit's Take, Sources
- **The Agentic PM Brief:** The Lead, Deep Dive, a spotlight or framework section, One Thing to Know, take, Sources
- **The AI Signal:** Today's Signal, Lab and Company Updates, then short sections for builders, deals and papers, take, Sources

Style:

- Plain, specific and first person where it is opinion. Say what is not known.
- No em-dashes and no ` -- ` as a substitute. Vinit removed them from the site on purpose.
- A diagram of something a company hasn't disclosed must say it is an illustration.
- External links use `target="_blank" rel="noopener"`.

### 3. Link it from the rest of the site

1. `docs/newsletter/index.html`: add a card at the top of that series' `article-list`.
2. `docs/index.html`, `<!-- Newsletters -->` panel: add a card at the top of that series' group. Move the `Latest` tag if it applies.
3. `docs/index.html`: update the count in "Browse all N editions".
4. Previous edition in the series: add a link to the new one, matching how that page already does its navigation.

### 4. Check

```bash
python3 .claude/skills/newsletter-edition/scripts/check_editions.py telecom-edition-10.html
```

Fix every `ERROR`. Warnings about other, older pages can be mentioned but shouldn't be fixed as a side effect. The script checks wiring only, not whether anything is true.

Then reread the finished page against its sources, claim by claim, including the headline, both card summaries and the meta description. Short summaries are where qualifiers get lost.

Preview with `cd docs && python3 -m http.server 8080`, and look at the page at phone width too.

## Correcting a published edition

1. Confirm the right answer in the primary source, then look for related errors in the same passage. Edition 7 needed a second round because the first only fixed the date.
2. Search all of `docs/` for the claim and for the old headline. It can appear in the title, meta description, breadcrumb, `<h1>`, body, tables, take, sources, both index pages and neighbouring editions' links.
3. Add a visible correction note below the header saying what was wrong, what is right, the date and the source. `telecom-edition-7.html` has the markup (`Correction, December 21, 2026`). Typos don't need one.
4. Keep the file name, so existing links still work.
5. Run the checker.

## Publishing

Pushing to `main` puts the page live through GitHub Pages. Show Vinit the result and wait for a clear go-ahead before committing or pushing. Commit messages follow the existing pattern, for example `Add AI-Telecom Brief Edition 9: <headline>`.

When you report back, list any claim that rests on a secondary source or that you couldn't confirm.
