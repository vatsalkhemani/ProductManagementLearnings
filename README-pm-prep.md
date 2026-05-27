# PM Prep — The Map

> The base I come back to before any PM interview round. Built May 2026. Cleaned May 12, 2026. Designed to study cold in October-November 2026, before recruiting season.

---

## The shape

Three folders, each doing one job:

- **[frameworks/](frameworks/)** — 8 question-type playbooks. The spine of every answer.
- **[reference/](reference/)** — Cheat sheets, deep dives, and the wow-line bank. What I skim, not what I study.
- **[practice/](practice/)** — 90+ worked answers across 7 categories. Where the structure becomes muscle memory.

That's it. If something belongs in pm-prep, it lives in one of those three.

---

## How to study

**First pass (cold start, late October):** read every framework in [frameworks/](frameworks/). Don't drill yet. Just internalize the spine of each question type. 90 minutes total.

**Second pass (drill weeks):** for each weak category, attempt 3-4 questions from [practice/](practice/) cold. 25-30 min per question. Then compare against the worked answer. Note where my answer diverges from the spine.

**Third pass (week of interview):** skim [reference/wow-lines.md](reference/wow-lines.md) twice. Re-read the framework matching the interviewer's round type. Glance at [reference/evals-deep-dive.md](reference/evals-deep-dive.md) for any AI-touching round.

**Morning of:** wow-lines for the round type only. One framework recap. Walk in.

---

## The three-test bar (applies to every answer)

Every answer in this base is built to clear three tests. Use the same bar when I write new ones:

1. **Explain it end-to-end clearly.** No gaps. No skipped beats.
2. **Two or three depth details that signal practitioner.** Not a textbook line, not a kitchen-sink dump.
3. **Connect to my shipped work where it fits.** "And here's where I actually did a version of this" → Voice Notes, Daily Brief, M365 evals, EC seller AI, partner AI, self-service platform.

If an answer file doesn't clear all three, it's not interview-ready yet. Fix or cut.

---

## Writing rules for pm-prep content

When creating or editing anything in pm-prep/, these rules apply on top of the three-test bar:

### Every kept term must earn it

When writing reference docs that defend my work in interviews (eval methodology, technical concepts, frameworks), the test is: "will an interviewer care about the term or the process?" Default to process. For each term that survives, include a plain-English one-line definition I can speak aloud.

Origin: April 29, 2026 M365 evals doc. First pass kept all internal jargon (StewieLeo / PiLeo / VoiceLeo / TenSim / STMP / CEQE / Mimir / Converged Pipeline / USERP). Pushback: "think from interview pov, will they care for the term or the process?" Second pass cut those, kept only SEVAL / GroundLeo / LMChecklist / COEP / Shadow with one-line definitions, restructured around end-to-end project flow (failure modes → eval plan → dataset build → run → scorecard → iterate → ship → verify → feed back).

### Plain interview-explainable language over framework jargon

Default to plain practitioner phrasing ("loss analysis tells you where the roadmap comes from") rather than named frameworks ("apply the Eval-Driven Development Loop"). Don't invent or borrow framework names if a clear sentence works.

Reach for named frameworks only when the name is genuinely industry-standard and recognizable (HEART, RICE, Kano, North Star — yes; "Eval-Driven Development Loop" — no).

Origin: May 12, 2026 evals reference pass. Vatsal explicit: "I don't want fancy names if not needed, just think of it as something I can easily explain in an interview cross question."

This is narrower than the term-test rule above. The term-test rule is about cutting *internal jargon*. The plain-language rule is about not introducing *external framework names* either.

---

## Frameworks (the spine)

Each is a quick-reference playbook for one question type. Open the one that matches the prompt.

| File | When the interviewer asks | Folder of worked answers |
|---|---|---|
| [product-sense.md](frameworks/product-sense.md) | "Design X" / "Improve Y" | [practice/product-sense/](practice/product-sense/) |
| [metrics.md](frameworks/metrics.md) | "Define metrics for X" / "How would you measure success" | [practice/metrics/](practice/metrics/) |
| [strategy.md](frameworks/strategy.md) | Market entry, growth, GTM, pricing, acquisition | [practice/strategy/](practice/strategy/) |
| [rca.md](frameworks/rca.md) | "Metric X dropped/spiked Y% — what happened" | [practice/rca/](practice/rca/) |
| [guesstimates.md](frameworks/guesstimates.md) | "How many X are there" / market sizing | [practice/guesstimates/](practice/guesstimates/) |
| [experimentation.md](frameworks/experimentation.md) | Metric tradeoffs, feature priority, "design an experiment" | (merged into metrics + strategy practice) |
| [favorite-products.md](frameworks/favorite-products.md) | "What's your favorite product" | [practice/favorite-products/](practice/favorite-products/) |
| [ai-pm-craft.md](frameworks/ai-pm-craft.md) | **Overlay.** Layer this on any question the moment "AI" enters. | [practice/ai-first/](practice/ai-first/) |

Behavioral / STAR is covered separately by stories in [areas/career/experience/stories/](../experience/stories/), not in this folder. PM prep is craft. Stories are mine.

---

## Reference (the cheat sheets)

What I skim, not what I read deeply. Each one supports the frameworks.

| File | Purpose |
|---|---|
| [reference/metrics-snapshots.md](reference/metrics-snapshots.md) | NSM + supporting + guardrail metrics for 8-10 well-known products. Use to anchor my answers in real examples. |
| [reference/strategy-toolbox.md](reference/strategy-toolbox.md) | Porter's, 5C, 4P, SWOT, Ansoff, etc. Each with one real-company example. The toolkit `frameworks/strategy.md` points at. |
| [reference/product-aerm-patterns.md](reference/product-aerm-patterns.md) | Acquisition / Engagement / Retention / Monetization patterns, organized pattern-first not product-first. |
| [reference/evals-deep-dive.md](reference/evals-deep-dive.md) | AI eval methodology — guidelines, metrics, eval sets, tightness ladder, RAG diagnostics. The depth behind ai-pm-craft. |
| [reference/wow-lines.md](reference/wow-lines.md) | Curated quote bank. The night-before file. |
| [reference/interviewer-questions.md](reference/interviewer-questions.md) | Questions I ask the interviewer, tiered by who they are. |
| [reference/tech-fluency.md](reference/tech-fluency.md) | 15-term technical cheat sheet + pointers to my own shipped tech work for the "explain it" questions. |

---

## Practice (where structure becomes muscle memory)

Seven category folders. Each file is a worked answer following the corresponding framework. Sources tagged in filename prefix where applicable:

- No prefix → my own answer
- `sp_` → Stellar Peers
- `igoa_` → I Got an Offer
- `external_` → Medium / other
- `aiwritten_` → AI-generated reps

| Folder | Count | Notes |
|---|---|---|
| [practice/product-sense/](practice/product-sense/) | ~32 | The largest folder. Design + improve questions. |
| [practice/metrics/](practice/metrics/) | ~8 | NSM + funnel definition questions. |
| [practice/rca/](practice/rca/) | ~8 | Metric drop / spike diagnosis. |
| [practice/strategy/](practice/strategy/) | ~13 | Market entry, growth, pricing, GTM, prioritization. |
| [practice/guesstimates/](practice/guesstimates/) | 6 | Market sizing + estimation. |
| [practice/favorite-products/](practice/favorite-products/) | ~10 | Prepared favorites for the "what do you love" question. |
| [practice/ai-first/](practice/ai-first/) | ~20 + README | AI/agentic worked answers. Layer this on top of any category. |

---

## What's NOT in this folder (and why)

- **Behavioral / STAR stories** → [areas/career/experience/stories/](../experience/stories/). PM prep is craft. Stories are personal.
- **Resume / project files** → [areas/career/experience/projects/](../experience/projects/). The work, not the prep.
- **Company-specific prep** → built closer to interviews when the target company list is real. Adding it now would go stale.
- **The pm-hub.html study site** → lives at [areas/career/pm-hub-site/](../pm-hub-site/), the mirror of this folder. Use it as polish, not as primary prep.

---

## Maintenance rules (for future me)

- **Don't add a framework file just because a new question type appears.** First, check if it's a sub-type of an existing framework. The "don't overdo frameworks" rule applies.
- **Every wow line discovered in a practice answer goes into the relevant framework OR into [reference/wow-lines.md](reference/wow-lines.md).** Cross-cutting → wow-lines. Domain-specific → into the framework's examples.
- **No new file passes the three-test bar? Cut it or fix it.** Don't accumulate half-baked content here.
- **AI changes fastest.** The ai-first/ folder and ai-pm-craft.md will need a refresh in October before recruiting. Pencil it in.
- **Practice answers can be terse.** Worked answers exist to demonstrate structure, not to be re-read every time. Quality over length.

---

## Status

- **Reviewed end-to-end:** May 12, 2026
- **Next refresh:** October 2026 (pre-recruiting study pass + AI section refresh)
- **AI overlay coverage:** strong (ai-first folder + ai-pm-craft framework + evals-deep-dive reference)
- **Weakest area:** company-specific prep — deliberately deferred until target list is known
