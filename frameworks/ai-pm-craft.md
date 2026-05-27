# AI-PM Craft (Overlay Framework)

This is not a question type. It is an overlay you apply when any question turns AI-flavored. The seven question-type frameworks (product-sense, metrics, strategy, rca, guesstimates, experimentation, favorite-products) still own the spine. This file adds the moves an interviewer expects on top.

For the deep eval methodology underneath this, see [reference/evals-deep-dive.md](../reference/evals-deep-dive.md). For worked answers, see [practice/ai-first/](../practice/ai-first/).

---

## Why AI questions feel different in the room

Three things change the moment the interviewer says "AI":

1. **The output is stochastic.** Same input, different output. Success is a distribution, not a pass/fail. Talk in distributions, not "does it work."
2. **Failure modes are new and mostly invisible.** Hallucinations, jailbreaks, drift, prompt injection, tool misuse. Name at least two of these in any answer or you don't sound AI-fluent.
3. **The system has more moving parts.** Model + prompt + retrieval + tools + memory + harness + evals. Don't collapse this into "we'll use ChatGPT." Show you can reason about each layer.

The candidates who do well aren't the ones who name-drop transformers. They're the ones who design for the failure modes, gate decisions on evals, and have an opinion on autonomy.

---

## The three frames to keep loaded

### Frame 1: Latency × Accuracy × Cost (pick two)

Every AI product trades these three off. Name your point on the triangle and why.

- **Low latency + high accuracy** → high cost (bigger model, more compute)
- **Low latency + low cost** → lower accuracy (smaller model, simpler prompt)
- **High accuracy + low cost** → high latency (more reasoning, more retrieval)

Say it out loud in the room: *"This is a chat surface, so I'd take the latency hit for accuracy because users wait for the answer."* Or: *"Inline autocomplete needs sub-200ms — I'd accept a smaller model and recover accuracy with better grounding."*

That single sentence is what differentiates a generic AI answer from a senior one.

### Frame 2: Autonomy spectrum (L1 → L5)

For any agent question, place it on the ladder and justify. The autonomy level is the design.

| Level | What the agent does | Example |
|---|---|---|
| L1 — Suggest | Proposes; human executes | Gmail Smart Compose |
| L2 — Confirm | Drafts; human approves before action | Copilot reply suggestions |
| L3 — Act with audit | Acts; human can review and undo | Auto-categorize emails |
| L4 — Act with escalation | Acts on simple cases, escalates the rest | Tier-1 support resolution |
| L5 — Fully autonomous | Acts without human in the loop | Trading bots, AdWords bidding |

Default opening: start at L2 or L3, ramp toward L4 as evals improve. Never start at L5 for a high-stakes domain. The right answer almost always involves a phased ramp gated on evals.

### Frame 3: Three-layer guardrails (pre / in / post)

When asked about safety or trust, structure your answer in three layers. No single layer is enough. The good answer names all three with one example each for the product in question.

- **Pre-generation** — input filtering, prompt injection detection, intent classification, blocked-topic routing
- **In-generation** — system prompt rules, constrained decoding, tool-call permissions, claim-level grounding
- **Post-generation** — output classifiers (PII, toxicity, IP), citation verification, human review gates, refusal injection

---

## AI vs rules — when to choose which

AI is not the answer to every question. Default to the simplest thing that works.

| Situation | Use |
|---|---|
| Inputs are bounded, rules are clear, stakes are high (compliance, financial calc) | **Rules** |
| Inputs are unbounded (natural language, images, long context), no closed-form spec | **AI** |
| Inputs are bounded but rules would be 1000+ if-statements | **AI (consider a small classifier first)** |
| Cost of being wrong is catastrophic and you can't measure quality reliably | **Rules or HITL** |
| You don't have eval data and can't get it | **Rules** |

"AI" for a problem rules can solve is bad engineering — slower, more expensive, less reliable. Saying this out loud in an interview is a hire signal.

---

## The eval-first roadmap (the move that wins senior rounds)

The AI roadmap doesn't come from feature ideation. It comes from the loss distribution. Shape of the answer:

> *Define guidelines (what good looks like) → pick metrics → build eval sets (regression sets to protect what works, aspirational sets to hill-climb on) → run baseline → loss analysis → identify patterns (retrieval gaps, prompt ambiguity, tool errors, compaction issues) → each pattern is a roadmap item → fix, re-baseline, repeat.*

**Quality is the unit of work. Don't list features. List quality gains.**

Deep dive (rubric design, set design, scoring calibration, RAG diagnostics): [reference/evals-deep-dive.md](../reference/evals-deep-dive.md).

---

## The four risks an interviewer can probe

Every AI product is exposed to these. Have one mitigation in your back pocket for each.

| Risk | What goes wrong | Mitigation |
|---|---|---|
| **Model risk** | New model version ships; product behaves differently overnight | Pin versions, run evals on every upgrade |
| **Data risk** | What users put in is unpredictable; retrieval surface drifts | Frozen synthetic test sets + production sampling |
| **Distribution risk** | Real world doesn't look like your eval set | Online quality metrics, not just engagement |
| **Trust risk** | One bad output costs more than 1,000 good ones | Guardrails, refusal paths, transparency, user reporting |

---

## Lines worth memorizing (and saying)

These transfer across every AI question. Steal them.

- **"Trust is earned in drops and lost in buckets."** — One bad incident outweighs 1,000 good interactions. Justifies why evals are infra, not a launch checklist.
- **"AI generates edge cases. It does not handle them."** — Cuts dead the "AI handles edge cases" non-answer.
- **"Quality is the unit of work — don't list features, list quality gains."** — Reframes a roadmap question.
- **"Evals are product infrastructure. Identity, networking, observability — same tier."** — Senior signal. Mirrors how security shifted from postmortems to secure-by-design.
- **"Loss analysis is where the AI roadmap comes from. The bottom of the scorecard is the top of the backlog."** — Connects measurement to prioritization in one breath.
- **"Of the billion queries we see, can I sample 1,000 that represent the billion such that if quality goes up on the 1,000, I have a real guarantee it went up on the billion."** — The whole eval mindset shift in one sentence. Worth memorizing verbatim.

---

## Anti-patterns (what "no-hire" sounds like)

Catch yourself if you find any of these in your draft answer:

1. **"We'd just use ChatGPT for that."** → Names a vendor, not a design. Reach into the layers.
2. **"AI handles edge cases."** → It generates them. It doesn't handle them.
3. **No failure mode named.** → Every AI feature has one. If you don't name yours, you don't know your product.
4. **No eval plan.** → If you can't measure quality, you can't ship.
5. **Latency / cost not discussed.** → AI features feel different from rule-based features. Always show you understand the tradeoff.
6. **No autonomy decision.** → For agentic products, the autonomy level *is* the design.
7. **Hallucination dismissed in one line.** → Layered answer, not a hand-wave.
8. **Metric is "engagement."** → For AI quality, you need quality-side metrics (groundedness, task completion, retry rate), not just clicks.

---

## How to plug this overlay into a normal answer

Use the question-type framework as the spine. Layer AI moves on top at the right beats:

| Where you are in the answer | AI move to add |
|---|---|
| After clarifying questions | One line: "And since this is an AI feature, I'll think about it as an unbounded problem — quality is a distribution." |
| When proposing solutions | Pick your point on the latency/accuracy/cost triangle. State it. |
| In the risks section | Name 2-3 specific failure modes (hallucination, prompt injection, drift, tool misuse). |
| In the metrics section | Add quality-side metrics (groundedness, task completion, retry rate) alongside behavior metrics. |
| Near guardrails | Three layers — pre / in / post generation. One example of each. |
| For agentic questions | State your autonomy level (L1-L5) and the ramp condition. |
| At wrap-up | Name the eval plan. One sentence. |

That's it. Apply this overlay against your existing spine and you sound AI-fluent without losing the human shape of a PM answer.

---

## Connect to your shipped work

When the answer earns it, end with "and here's where I actually did a version of this." Specific assets:

- **Voice Notes eval infra** — golden set design, 7-attribute rubric, WER targets, ≥85% LLM-judge calibration → [voice-notes-eval-infra.md](../../experience/stories/m365/voice-notes-eval-infra.md)
- **Daily Brief AI evals** — same methodology, different surface → [daily-brief-ai-evals.md](../../experience/stories/m365/daily-brief-ai-evals.md)
- **M365 Copilot project file** — full SEVAL / GroundLeo / LMChecklist methodology end-to-end → [microsoft-pm-m365/evals.md](../../experience/projects/microsoft-pm-m365/evals.md)

The pattern that wins: theory → "and here's the artifact" → one specific decision the artifact gated.
