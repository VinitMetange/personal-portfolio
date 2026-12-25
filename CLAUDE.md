# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

A personal portfolio site for Vinit Metange — a static site with no build step, no framework, and no dependencies beyond two Google Fonts. Everything published lives in `docs/`: a tabbed main page, plus standalone newsletter and guide pages.

## Deployment

The site is published via **GitHub Pages** from the `docs/` folder on the `main` branch. To preview locally, open `docs/index.html` directly in a browser or run any static file server:

```bash
cd docs && python3 -m http.server 8080
```

There is no build, compile, or bundler step.

## File structure

```
docs/
  index.html    — main page (all tabs inline)
  styles.css    — design system + component styles for the main page
  script.js     — all client-side behaviour (IIFE, no modules)
  newsletter/   — index.html plus one page per edition
  guides/       — long-form guides
  assets/       — profile and project images
```

## Architecture decisions

**Tabbed main page.** `docs/index.html` holds six tab panels (Home, Services, Work, Experience, Content, Contact) with ids like `tab-home`. Services and Content also have sub-tabs (`subtab-*`). `script.js` handles the switching.

**Standalone newsletter and guide pages.** These don't load `styles.css` or `script.js`. Each has its own inline `<style>`, so a change to the main design system does not reach them.

**CSS custom properties for theming.** `styles.css` uses `:root` for the light theme tokens and `[data-theme="dark"]` overrides the same token names. Light/dark toggle is driven by `data-theme` on `<html>` and persisted to `localStorage` under key `vm-theme`.

**Reveal on tab open.** Elements with class `.reveal` get `.visible` when their tab or sub-tab is opened, through `triggerReveal` in `script.js`. It is not based on scroll position.

**Fonts.** `Instrument Serif` (display/headings) and `Inter` (body) are loaded from Google Fonts. CSS tokens `--font-display` and `--font-body` are used throughout.

**Contact form.** There is no backend. The handler in `script.js` opens the visitor's email app with a pre-filled `mailto:` message.

## Newsletter editions

The skills are not in this repo. They are installed for all folders in `~/.claude/skills` and kept in the private `ai-content-skills` repo.

| Skill | Produces |
|---|---|
| `ai-telecom-pm-newsletter` | AI-Telecom Brief edition + LinkedIn post |
| `ai-security-newsletter` | The Agentic PM Brief edition + LinkedIn post |
| `ai-daily-signal` | The AI Signal daily edition + LinkedIn post |
| `ai-consultant` | Consulting posts for LinkedIn, client assessments and proposals |
| `newsletter-edition` | Builds, links, checks and corrects edition pages; holds the shared fact, voice and post rules |

Drafts and claim ledgers go in `drafts/`, which is gitignored because this repo is public. Each edition is also listed in `docs/newsletter/index.html` and `docs/index.html`, including an edition count. To check the wiring:

```bash
python3 ~/.claude/skills/newsletter-edition/scripts/check_editions.py
```

## Accent colour

`--accent: #6d28d9` (violet) in the light theme, with `--cyan: #0891b2` as the secondary colour. `--accent-hi` is the hover/active shade; `--accent-lo` is the pale background tint.
