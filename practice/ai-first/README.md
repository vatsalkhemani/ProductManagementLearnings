# AI-First PM Interview Prep

> Worked answers for AI/agentic PM interviews. **The other practice folders still apply** — this folder layers on the AI-specific moves an interviewer expects on top.

For the overlay framework (the moves to make in any AI-flavored answer), see [frameworks/ai-pm-craft.md](../../frameworks/ai-pm-craft.md). For the deep eval methodology, see [reference/evals-deep-dive.md](../../reference/evals-deep-dive.md).

---

## Why AI questions are different

Three things change when the interviewer puts "AI" in the question:

1. **The output is stochastic.** Same input, different output. So success is a distribution, not a pass/fail. Talk about quality distributions, not "does it work."
2. **Failure modes are new and often invisible.** Hallucinations, jailbreaks, drift, prompt injection, tool misuse. If you don't name at least 2-3 of these, you don't sound AI-fluent.
3. **The system has more moving parts.** Model + prompt + retrieval + tools + memory + harness + evals. Most candidates collapse this into "we'll use ChatGPT." Show you can reason about each layer.

The candidates who do well aren't the ones who name-drop transformers. They're the ones who design for the failure modes, gate decisions on evals, and have an opinion on autonomy.

---

## Six frameworks to keep loaded

These come up across answers in this folder. Internalize them once, reuse everywhere. *(The three highest-leverage ones — latency-accuracy-cost, autonomy spectrum, three-layer guardrails — are also promoted to [frameworks/ai-pm-craft.md](../../frameworks/ai-pm-craft.md) so the overlay travels with my framework muscle memory.)*

### 1. The latency-accuracy-cost triangle

Every AI product trades these three off. You can usually pick two:

- **Low latency + high accuracy** → high cost (bigger models, more compute)
- **Low latency + low cost** → lower accuracy (smaller model, simpler prompt)
- **High accuracy + low cost** → high latency (slow model, more reasoning, more retrieval)

When you propose an AI feature, name your point on this triangle and why. "This is a chat surface, so I'd take the latency hit for accuracy because users wait for the answer." Or: "Inline autocomplete needs sub-200ms; I'd accept a smaller model and recover accuracy with better grounding."

### 2. AI vs rules — when to choose which

AI is not the answer to every question. Use this decision tree:

| Condition | Use |
|---|---|
| Inputs are bounded, rules are clear, stakes are high (compliance, financial) | **Rules** |
| Inputs are unbounded (natural language, images, long context), no closed-form spec | **AI** |
| Inputs are bounded but rules would be 1000+ if-statements | **AI (but consider a small classifier first)** |
| The cost of being wrong is catastrophic and you can't measure quality reliably | **Rules or HITL** |
| You don't have eval data and can't get it | **Rules** |

Default to the simplest thing that works. "AI" for a problem rules can solve is bad engineering — slower, more expensive, less reliable.

### 3. Three-layer guardrails

When asked about safety, structure your answer in layers:

- **Pre-generation** — input filtering, prompt injection detection, intent classification, blocked-topic routing
- **In-generation** — system prompt rules, constrained decoding, tool-call permissions, claim-level grounding
- **Post-generation** — output classifiers (PII, toxicity, IP), citation verification, human review gates, refusal injection

No single layer is enough. The good answer names all three and gives an example of each for the product in question.

### 4. The autonomy spectrum

For any agent question, place it on this ladder and justify:

| Level | What the agent does | Example |
|---|---|---|
| L1 — Suggest | Proposes; human executes | Gmail Smart Compose |
| L2 — Confirm | Drafts; human approves before action | Copilot reply suggestions |
| L3 — Act with audit | Acts; human can review and undo | Auto-categorize emails |
| L4 — Act with escalation | Acts on simple cases; escalates the rest | Customer support resolution |
| L5 — Full autonomous | Acts without human in the loop | Trading bots, AdWords bidding |

Start at L2 or L3, ramp toward L4 as evals improve. Never start at L5 for a high-stakes domain. The right answer almost always involves a phased ramp.

### 5. Eval-first roadmap

The AI roadmap comes out of the loss distribution, not from feature ideation. The shape of the answer:

> "Define guidelines (what good looks like) → pick metrics → build eval sets (regression to protect what works, aspirational to hill-climb on) → run baseline → loss analysis → identify patterns (retrieval gaps, prompt ambiguity, tool errors, compaction issues) → each pattern is a roadmap item → fix, re-baseline, repeat."

Quality is the unit of work. Don't list features. List quality gains.

### 6. The model-risk frame

Every AI product is exposed to four risks an interviewer can probe:

- **Model risk** — the model gets a new version and your product behaves differently overnight. Mitigate: pin versions, run evals on upgrade.
- **Data risk** — what users put in is unpredictable; what your retrieval surfaces drifts. Mitigate: frozen synthetic test sets + production sampling.
- **Distribution risk** — the real world doesn't look like your eval set. Mitigate: online quality metrics, not just engagement.
- **Trust risk** — one bad output costs more than 1,000 good ones. Mitigate: guardrails, refusal paths, transparency, user reporting.

---

## Anti-patterns to avoid

What "no-hire" sounds like in an AI PM interview:

1. **"We'd just use ChatGPT for that."** → Names a vendor, not a design. Reach into the layers.
2. **"AI handles edge cases."** → AI generates edge cases. It does not handle them.
3. **No failure mode in your design.** → Every AI feature has a failure mode. If you don't name yours, you don't know your product.
4. **No eval plan.** → If you can't measure quality, you can't ship.
5. **Latency / cost not discussed.** → AI features feel different from rule-based features. Always show you understand the tradeoff.
6. **No autonomy decision.** → For agentic products, the autonomy level *is* the design.
7. **Hallucination dismissed in one line.** → Show you have a layered answer, not a hand-wave.
8. **Metric is "engagement."** → For AI quality, you need quality-side metrics (groundedness, task completion, retry rate), not just clicks.

---

## The AI-PM mental model

When you walk into an AI interview, hold these in working memory:

- **Stochastic, not deterministic.** Quality is a distribution.
- **Distribution profiling, not enumeration.** You sample, you don't cover.
- **Evals are infrastructure.** Not a launch checklist. Identity-level importance.
- **Trust earned in drops, lost in buckets.** One bad incident outweighs 1,000 good interactions.
- **Loss analysis = roadmap.** The bottom of the scorecard is the top of the backlog.
- **Layer the system.** Model + prompt + retrieval + tools + memory + harness + evals. Each is a design surface.
- **Autonomy is a dial, not a switch.** Start conservative; ramp on evidence.

---

## How to use this folder

Each file is one worked answer. Read 3-4 in your weakest category. For the rest, use the **question bank** below — try the answer cold, time-box yourself to 25-30 minutes, then check against the structure in the worked files.

Don't memorize answers. Memorize the *moves*: clarify → segment → pain → solutions with AI-specific failure modes → metrics with quality + behavior → guardrails → autonomy decision → eval plan → launch ramp.

---

## Worked answers (in this folder)

### Product design
- [design-ai-tutor-for-high-schoolers.md](design-ai-tutor-for-high-schoolers.md)
- [design-ai-first-email-client.md](design-ai-first-email-client.md)
- [design-ai-for-doctors-patient-visits.md](design-ai-for-doctors-patient-visits.md)
- [design-ai-travel-planner.md](design-ai-travel-planner.md)
- [design-ai-for-elderly-users.md](design-ai-for-elderly-users.md)

### Improve an existing AI product
- [improve-copilot-chat.md](improve-copilot-chat.md)
- [improve-google-ai-overviews.md](improve-google-ai-overviews.md)

### Strategy and tradeoffs
- [strategy-ai-vs-rules.md](strategy-ai-vs-rules.md)
- [strategy-build-vs-buy-foundation-model.md](strategy-build-vs-buy-foundation-model.md)
- [strategy-pricing-ai-feature.md](strategy-pricing-ai-feature.md)

### Metrics
- [metrics-ai-coding-assistant.md](metrics-ai-coding-assistant.md)
- [metrics-ai-agent-success.md](metrics-ai-agent-success.md)
- [metrics-retention-for-ai-products.md](metrics-retention-for-ai-products.md)

### Trust, safety, evals
- [trust-hallucination-rate-spike.md](trust-hallucination-rate-spike.md)
- [trust-eval-strategy-for-legal-ai.md](trust-eval-strategy-for-legal-ai.md)

### Agentic
- [agentic-design-personal-finance-agent.md](agentic-design-personal-finance-agent.md)
- [agentic-tool-failures-and-hitl.md](agentic-tool-failures-and-hitl.md)

### RCA
- [rca-copilot-summarize-quality-drop.md](rca-copilot-summarize-quality-drop.md)

---

## Question bank — drill on your own

Not all worked here. Pull one, set a 25-minute timer, structure an answer, then compare to the closest worked file.

### Product design (AI / agentic)
1. Design an AI assistant for first-year college students.
2. Design an AI feature inside LinkedIn for job seekers.
3. Design an AI tool for a small-business owner who is not technical.
4. Design ChatGPT for users in low-bandwidth regions.
5. Design an AI cooking assistant for someone learning to cook.
6. Design an AI feature for Instagram that helps creators.
7. Design an AI-first onboarding for a SaaS product.
8. Design an AI assistant for nurses on the hospital floor.

### Improve
9. Improve M365 Copilot's writing experience.
10. Improve ChatGPT's voice mode for daily commute use.
11. Improve Cursor for non-developers (PMs, designers).
12. Improve Notion AI for note-takers.
13. Improve Perplexity for academic research.

### Strategy and tradeoffs
14. Should we build a domain-specific small model or use GPT-4 with retrieval? Walk me through the decision.
15. How would you respond if OpenAI released a new model tomorrow that made your product 30% better and 10x cheaper?
16. Where should we draw the latency line for an enterprise AI feature, and what do we trade?
17. Open-source vs proprietary models — when do you choose which?
18. How would you decide what *not* to add AI to in an existing product?
19. Compete strategy: how would you respond to a free competitor with comparable AI quality?

### Metrics
20. What's the North Star for ChatGPT (the consumer product)?
21. Measure success for Copilot Voice in M365.
22. Measure success of an AI agent for SDR (sales development) automation.
23. Measure success of GitHub Copilot.
24. How would you measure "trust" in an AI product?

### Trust, safety, evals
25. Design the eval strategy for an AI medical-coding assistant.
26. A jailbreak goes viral on Twitter. What's your response in the first 24 hours?
27. How do you decide what guardrails to put on an AI product?
28. PII leak through an AI agent — RCA and response.
29. Your AI product gets a public hallucination that makes the news. What do you do?

### Agentic
30. Design an agent that books travel end-to-end.
31. How do you handle long-running agent tasks that span days?
32. What's the right memory architecture for a personal AI assistant?
33. Should an agent ever ask the user for help mid-task? When?
34. How do you debug an agent that took the wrong action?

### RCA / debugging
35. Quality on an AI assistant dropped 8pp after the model was upgraded. What do you do?
36. Latency p95 on an AI feature spiked 2x overnight. Diagnose.
37. AI agent completion rate dropped 15% week-over-week. Investigate.
38. Thumbs-down rate on Copilot Summarize is climbing — find the cause.

---

## Connect to my shipped work

Every worked answer in this folder closes with a "Connect to my shipped work" section where the connection is real. The interviewer move is to end the answer with "and here's where I actually did a version of this."

The recurring assets I anchor in:

- **Voice Notes eval infra** — golden set design, 7-attribute rubric, WER targets, ≥85% LLM-judge calibration → [voice-notes-eval-infra.md](../../../experience/stories/m365/voice-notes-eval-infra.md)
- **Daily Brief AI evals** — same methodology, different surface → [daily-brief-ai-evals.md](../../../experience/stories/m365/daily-brief-ai-evals.md)
- **M365 Copilot evals stack** — full SEVAL / GroundLeo / LMChecklist methodology end-to-end → [microsoft-pm-m365/evals.md](../../../experience/projects/microsoft-pm-m365/evals.md)
- **Agents-on-Mobile** — agent metrics, retention by tier, weekly business update DRI → [microsoft-pm-m365/agents-on-mobile.md](../../../experience/projects/microsoft-pm-m365/agents-on-mobile.md)
- **EC Seller AI Phase 4** — agentic non-standard quote automation, Decision Agent + Platform Admin governance, per-action-class autonomy → [microsoft-pm-ec/seller-ai-assistant.md](../../../experience/projects/microsoft-pm-ec/seller-ai-assistant.md)
- **EC Rule Engine** — the canonical "AI vs rules" case for me → [microsoft-pm-ec/rule-engine-first-pass-yield.md](../../../experience/projects/microsoft-pm-ec/rule-engine-first-pass-yield.md)
