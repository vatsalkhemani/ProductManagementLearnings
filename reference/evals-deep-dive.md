# Evals Deep Dive

Reference for AI/LLM evaluation. The theory and language I use when explaining evals end-to-end. For the overlay framework that uses this material in answers, see [frameworks/ai-pm-craft.md](../frameworks/ai-pm-craft.md). For project-applied detail (SEVAL, GroundLeo, LMChecklist, COEP, Voice Notes rubric, WER targets) see [microsoft-pm-m365/evals.md](../../experience/projects/microsoft-pm-m365/evals.md).

> **Don't recite this in an interview.** Steal 2-3 lines and weave them into a Voice Notes / Daily Brief / M365 evals story. The skill is showing where I've done this, not naming the parts. This file is the depth behind the moves I make on the spot.

---

## 1. The mindset shift: bounded → unbounded

Traditional software is bounded. The user clicks buttons, the app responds in predictable ways. QA = unit tests, integration tests, expected output for known input. You can in principle enumerate the space and test every point.

AI products are unbounded. The user types into an empty box. The product reaches into search engines that are themselves stochastic. The model returns different answers to the same prompt. The chain of reasoning branches.

So you stop trying to map every point of the bounded space. You start profiling the distribution you operate in. "Of the billion queries we see, can I sample 1,000 that represent the billion such that if quality goes up on the 1,000, I have a real guarantee it went up on the billion."

That sentence is the whole shift. Everything below is the mechanics.

---

## 2. The four PM skills

When a PM asks how to get better at evals, the answer is four questions you have to be world-class at answering:

1. **Guidelines** — what does good look like? (qualitative)
2. **Metrics** — how do I quantify "good"? (qualitative → numeric)
3. **Eval sets** — over what space do I measure? (sampling the distribution)
4. **Way of working** — how does this run continuously, not once? (process)

Skip any one of these and the system breaks down. Most teams skip step 1 because it's the hardest.

---

## 3. Guidelines — the qualitative foundation

Ask five people on the team "what is a good Copilot answer?" and you get seven answers. Until the team agrees on one answer, no eval is trustworthy because you can always argue "actually a better answer could be…"

**Guidelines are the PRD for an AI product.** They define what the model should and should not do, at the granularity needed to score it.

Two anchors worth knowing:

- **Google's Search Rater Guidelines** — ~150 pages. Defines goodness via ~300 conditions: trustworthy source, relevant to query, no clickbait title, appropriate freshness, useful for the underlying intent, etc.
- **OpenAI's Model Spec** — defines model behavior including hard tradeoffs. Example: "obey user instructions, except when the instruction is to violate copyright."

The move that matters: go from coarse ("a good search result") to granular ("a good search result comes from a trustworthy source, is relevant to the query, is visually clean, is not clickbait, is fresh enough for the intent..."). Coarse guidelines produce coarse evals. The depth of the rubric defines the depth of the product.

---

## 4. Metrics — quantifying goodness

Once the team agrees what good means, you quantify each piece.

### Three useful axes

- **Horizontal vs vertical.** Horizontal metrics apply to every AI feature: helpfulness, instruction adherence, safety, latency. Vertical metrics are feature-specific: "is the trip itinerary realistic," "does the code compile," "is the meeting summary actionable." You need both.
- **Deterministic vs subjective.** Deterministic = does the code compile, is the JSON valid, does the answer cite a source. Subjective = is the code readable, is the tone professional, is the summary engaging. Deterministic is cheap and exact; subjective needs human raters or an LLM judge calibrated against humans.
- **The metric layer cake.** In a system with multiple stages (e.g. retrieval → ranking → generation → display), measure every layer. Query understanding accuracy, document understanding, ranking NDCG, information satisfaction at the page level, then behavior metrics at the top (clicks, views, retries, growth). PMs sometimes ask "do I need lower-layer metrics or just the top?" The answer is all of them — only stack-wide visibility tells you which layer is dragging the rest down.

### Quality correlates with behavior

The reason this all matters commercially: quality metrics correlate with user behavior metrics. As quality climbs, usage climbs, retention climbs, revenue climbs. The eval scorecard is upstream of the business scorecard, which is why PMs own it.

---

## 5. Eval sets — sampling the distribution

A metric without a set is meaningless. The set is what makes the score generalizable.

**Representative sampling** — take live traffic, anonymize, sample a slice that covers the full mix of journeys. If you have a billion queries, 1,000 well-sampled queries can stand in for them. This is your "general health" set.

**Intent slicing** — take one journey (e.g. "summarize an artifact" inside Copilot) and build a set just for that. Now you can hill-climb a specific capability without your signal being diluted by every other use case.

**Regression sets** — easy cases the product *must* do well on. These should score 90%+. If they drop, you're regressing. Every production failure (DSAT) gets added here, so the same bug can never re-ship.

**Aspirational sets** — intentionally hard cases the product fails on today. These should score around 5% on day one. The whole point is to track them climbing over time. The shape of the easy/medium/hard curves is the most honest picture of how the product is actually getting better.

How many sets do you need? As many as give you useful signal. More views of the distribution = higher-fidelity picture.

---

## 6. The tightness ladder — how confidence is built

You don't go from idea to production in one jump. You climb a ladder where each rung trades cost for statistical confidence.

| Rung | What it is | Confidence | When to use |
|---|---|---|---|
| **Debugging** | Inspect one or a few traces in the playground | Low | Day-one development. Lots of things broken, easy to find by eye. |
| **Offline eval** | Run metrics across a 1,000-query set | Medium-high | Once individual debugging stops yielding new bugs. |
| **A/B experiment** | Online, real users, candidate vs baseline | High | Once offline says the candidate is a win. Also: measure quality metrics here, not just clicks. |
| **Online reinforcement learning** | Use real-time signals to update the model | State-of-the-art | When you have a stable eval + telemetry loop. |

Don't over-engineer day one. Start with debugging. Graduate when manual inspection stops uncovering new failure modes.

One non-obvious point: in A/B, you measure quality metrics, not just engagement. Users will ask things you never sampled in your offline set; the only way to catch quality regressions on those is to score them online.

---

## 7. The continuous workflow

Evals aren't a one-shot. They're the loop the team operates in.

```
baseline → loss analysis → roadmap → fix → re-baseline → repeat
```

**Loss analysis is where the AI roadmap comes from.** You sit with the bottom-scoring queries and ask why they failed. Patterns emerge:

- Search recall is missing the right document → fix retrieval
- Context is clogged, the model gets confused → fix compaction / harness
- Tool definitions are wrong → fix tool schemas
- Prompts are ambiguous → fix instruction layer

This is what AI roadmaps actually look like. Not "build feature X." They're "raise groundedness on the hard set from 35% to 50% by fixing recall and compaction." Quality is the unit of work.

---

## 8. RAG-specific eval metrics

For retrieval-augmented generation, the standard four:

- **Answer Correctness** — the answer matches ground truth
- **Answer Relevance** — the answer addresses the question asked
- **Faithfulness / Groundedness** — every claim in the answer is supported by what was retrieved
- **Contextual Relevance / Recall / Precision** — the retrieved context was the right context

### The diagnostic 2×2

When something goes wrong, this tells you which layer to investigate first:

| Relevance | Groundedness | Diagnosis |
|---|---|---|
| High | Low | Hallucination — generation problem |
| Low | High | Retrieval problem — couldn't find the right context |
| Low | Low | Both layers broken |
| High | High | Working as intended |

---

## 9. Improving LLM accuracy — the ladder

When loss analysis says the model itself is the bottleneck, four levers in increasing cost:

1. **Prompt engineering** — cheapest, fastest, surprising headroom
2. **In-context learning** — few-shot examples in the prompt
3. **Grounding (RAG)** — retrieve real context so the model isn't guessing
4. **Fine-tuning** — last resort; expensive, makes the model less general

Try in this order. Fine-tuning is rarely the right first move.

---

## 10. Common pitfalls

What an interviewer wants to hear when they ask "what would you watch out for":

1. **No baseline.** A candidate score is meaningless without prod to compare against.
2. **Tiny dataset.** Under ~200 queries you don't have statistical power. Plan size up front.
3. **Drifting test data.** If your tenant/corpus changes between runs, deltas are noise. Use frozen synthetic tenants.
4. **Auto-scorers without calibration.** LLM judges are biased. Calibrate against humans (≥85% agreement) before trusting.
5. **Skipping relevance.** Groundedness is easy to automate so teams over-index on it. Grounded but irrelevant = bad answer.
6. **No regression set.** Every prod failure should land in the dataset forever.
7. **Confusing eval with adoption.** Evals measure output quality. Adoption measures user behavior. Both matter, neither substitutes for the other.
8. **Telemetry theater.** If the eval scorecard doesn't gate launches, route traffic, or trigger fallbacks, it's just a dashboard.

---

## 11. Two lines worth remembering

> **Trust is earned in drops and lost in buckets.** One bad incident, one unsafe output, one enterprise customer losing confidence is a bucket moment. Evals are the design choice that prevents bucket moments.

> **Evals are product infrastructure.** Treat them like identity, networking, observability — foundational, in from day one, owned by the platform. Not a launch checklist.

The shift mirrors what we did with security a decade ago. We didn't get more secure by writing better postmortems. We got more secure by making things secure by design. Quality, trust, and safety in AI are the same shift.

---

## 12. Showing this through projects

The way I demonstrate this skill in interviews is by pointing at where I've done it, not by reciting frameworks.

- **End-to-end methodology applied** — [microsoft-pm-m365/evals.md](../../experience/projects/microsoft-pm-m365/evals.md): SEVAL platform, GroundLeo + LMChecklist scorers, 7-attribute rubric, golden set design, calibration target.
- **Voice Notes eval infrastructure** — [voice-notes-eval-infra.md](../../experience/stories/m365/voice-notes-eval-infra.md): how the rubric, query set, and WER targets came together.
- **Daily Brief AI evals** — [daily-brief-ai-evals.md](../../experience/stories/m365/daily-brief-ai-evals.md): same methodology, different feature shape.

Knowing the theory is table stakes. Showing the artifact — a real rubric, a real scorecard, a real shipped decision gated on a real delta — is what an AI-era PM interview actually tests for.
