# PM Zero to One

PM craft is scattered. Frameworks live in a hundred Medium posts.
Interview prep is locked behind $300 courses. AI-first PM is mostly
LinkedIn takes.

This is my attempt at putting the resources in one place and writing
them in plain language. Frameworks for design, prioritization, metrics,
GTM, and the AI-first overlay that's actually changing the job.

The public site does not include practice cases. Those live in
`pm-hub.html` and `practice/` in this repo, for interview prep.

**Live at [pmzerotoone.netlify.app](https://pmzerotoone.netlify.app)**

## What's in it

- 8 frameworks: design, root-cause, prioritization, metrics, GTM,
  estimation, behavioral, AI-first
- 7 reference docs (metrics, frameworks, AI-first overlay)
- Searchable, keyboard-navigable, mobile-friendly

## Files

- `pm-hub-public.html`: the deployed public site
- `frameworks/`: framework deep dives
- `reference/`: cheat sheets and overlay docs
- `pm-hub.html`: the full hub with every practice answer (not deployed)
- `practice/`: worked answers; `practice/tags.txt` tags each one by type and product
- `_build_private.py`: builds the Practice area of `pm-hub.html` from `practice/`
- `_make_public.py`: builds `pm-hub-public.html` from `pm-hub.html`, stripping the practice area

Only `pm-hub-public.html` is deployed to the site.

## Local

Open `pm-hub-public.html` in any browser.

## Maintenance

Build, sync, and re-publish steps are in [README-pm-prep.md](README-pm-prep.md).
