# Metrics Snapshots

Real-product NSM + supporting + guardrail patterns. Skim before any metrics round so you can anchor your answer in a defensible example instead of inventing one cold.

Each row: a defensible answer to "why this NSM, not the obvious one." That second column is what separates a candidate who memorized a table from one who understands metric design.

For the framework underneath this, see [frameworks/metrics.md](../frameworks/metrics.md). For the AI overlay, see [frameworks/ai-pm-craft.md](../frameworks/ai-pm-craft.md) and [evals-deep-dive.md](evals-deep-dive.md).

---

## Airbnb

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Nights Booked | Monthly | Captures the value moment (transaction completed). Not "bookings" — a booking can cancel. Not "searches" — search without book is intent, not value. |
| Supporting | Guest Repeat Rate | Quarterly | Loyalty proxy. Quarterly cadence matches travel-planning timeline. |
| Supporting | Host Churn Rate | Monthly | Supply stability. Lose hosts and the marketplace thins. |
| Guardrail | Cancellation Rate | Monthly | Trust signal. Spikes mean something broke in matching or expectations. |
| Guardrail | Avg Host Response Time | Weekly | UX signal. Slow hosts kill booking conversion. |

**Anti-pattern to avoid:** "DAU" for Airbnb. Wrong cadence — booking is monthly behavior, not daily. Daily for Airbnb measures noise.

---

## Instagram

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Time Spent per DAU | Weekly | Captures the core verb (consume + create) normalized per user. "Total time spent" rises with user base; per-DAU shows real engagement. |
| Supporting | Follower Growth Rate | Monthly | Network effects health. |
| Supporting | Content Creation Rate | Monthly | Posts per active user. Without creators, there's nothing to consume. |
| Guardrail | App Crash Rate | Weekly | Stability. |
| Guardrail | Reported Content Rate | Monthly | Safety. Critical for retention long-term. |

**Anti-pattern:** "Photos uploaded" alone — most users consume, not create. Optimizing for upload misses what the product does for the 90%.

---

## YouTube

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Total Watch Time | Weekly | The value moment is watching, not visiting. Watch time = attention captured = ad inventory created. |
| Supporting | Sessions per User | Weekly | Returning behavior. |
| Supporting | Creator Retention | Monthly | Supply health. No creators, no content. |
| Guardrail | Buffer / Playback Failure Rate | Weekly | Stability. |
| Guardrail | Bad Recommendation Rate | Weekly | Recommender quality (rabbit-hole / misinformation guardrails). |

---

## Google Maps (the non-obvious NSM)

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Search → Navigation Start Rate | Weekly | Captures the conversion to the *core verb* (navigate). Searches alone include idle browsing. DAU alone includes app opens that didn't deliver value. |
| Supporting | DAU/MAU Ratio | Monthly | Stickiness. |
| Supporting | Saved Places per User | Monthly | Personalization depth, predicts return. |
| Guardrail | ETA Accuracy | Weekly | Trust. Wrong ETAs erode the product fast. |
| Guardrail | App Crash Rate | Weekly | Stability. |

**This is the textbook example of "pick the metric that captures the core verb, not the surface interaction."** Use it as a model when designing NSMs for utility products.

---

## Uber

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Completed Trips per Day | Daily | Core revenue event. Cancelled trips don't count. Daily cadence matches the marketplace dynamic. |
| Supporting | Active Riders / Active Drivers | Daily | Marketplace balance — the supply-side number is half the story. |
| Supporting | Matching Rate | Daily | Fulfillment. Searches with no driver = empty marketplace. |
| Guardrail | Cancellation Rate | Daily | Problem signal — long ETAs, bad pricing, supply gaps. |
| Guardrail | Safety Incident Rate | Monthly | Different cadence — incidents are rare, monthly is the right view. |

**The cadence choice is itself the insight.** Cancellation daily because it's a diagnostic loop. Safety monthly because it's a rare-event metric. Different cadence per metric type is a senior signal.

---

## Duolingo

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | DAU | Daily | Learning is a habit product. Daily use = the moat. |
| Supporting | Lessons Completed | Daily | Depth of session. |
| Supporting | Streak Length | Weekly | Loss-aversion mechanic captured as a metric. |
| Guardrail | Session Abandonment | Weekly | Friction signal. |
| Guardrail | Technical Error Rate | Weekly | Stability. |

**Anti-pattern:** "Time spent" for Duolingo — longer time per lesson might mean confusion, not engagement. Lessons-completed is cleaner.

---

## M365 / Copilot (enterprise B2B)

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Active Users per Account | Monthly | B2B-shaped — total DAU obscures the seat-utilization story. A 1000-seat customer with 50 actives is at risk of churn even if total DAU rises. |
| Supporting | License Utilization | Monthly | What % of paid seats are actually used? Drives renewal. |
| Supporting | Feature Adoption Rate | Monthly | Which Copilot capabilities are landing. |
| Guardrail | Support Ticket Volume per Account | Monthly | UX signal. |
| Guardrail | SLA Compliance Rate | Monthly | Quality. Enterprise contracts have SLAs in them. |

**B2B trap to avoid:** defaulting to consumer funnels. "Conversion to paid" doesn't apply when the buyer is procurement, not the user. Measure seat utilization, not signup conversion.

---

## ChatGPT (consumer AI — emerging pattern)

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Weekly Active Users completing ≥1 successful task | Weekly | The verb is "task completed," not "message sent." Captures the value moment for an AI product without rewarding vanity engagement. |
| Supporting | Task Completion Rate | Daily | What fraction of conversations end with the user accepting the output? |
| Supporting | Retry Rate | Daily | Inversely correlated with quality — users retry when output didn't land. |
| Guardrail | Hallucination Rate (sampled) | Weekly | Quality-side metric. Eval-driven. |
| Guardrail | Refusal Rate | Weekly | Over-refusal kills value as much as under-refusal kills trust. |

**The AI-specific point:** behavior metrics (DAU, messages sent) are necessary but not sufficient. You need quality-side metrics or you can't tell engagement from frustration. See [evals-deep-dive.md](evals-deep-dive.md).

---

## GitHub Copilot (AI dev tool)

| Type | Metric | Cadence | Defensible "why this NSM" |
|---|---|---|---|
| **North Star** | Lines Accepted per Active Developer per Week | Weekly | Acceptance = quality landed in code. Per-developer normalizes for team size. Weekly matches dev sprint cadence. |
| Supporting | Suggestion Acceptance Rate | Daily | Quality proxy — acceptance rises with usefulness. |
| Supporting | Active Developer Retention | Monthly | Are devs still using it after the novelty? |
| Guardrail | Acceptance-and-Revert Rate | Weekly | The vanity trap — accept then immediately revert means quality is bad and acceptance is hollow. |
| Guardrail | Latency (p95 suggestion) | Daily | Sub-200ms or devs disable. |

**The vanity-acceptance trap is the textbook example to drop in an AI metrics interview.** Shows you understand that surface-level acceptance can hide deeper quality issues.

---

## How to use this file

- Before a metrics round, read 2-3 rows that match the product family you're likely to be asked about (consumer, enterprise, marketplace, AI).
- During the round, anchor your answer in one of these as the canonical example. "Like Google Maps, where the NSM isn't DAU but the conversion to the core verb..." sounds 10x better than inventing a generic NSM cold.
- The "anti-pattern" notes are conversation fuel for the back half of the answer — when the interviewer asks "what would you watch out for."
