# What metrics would you track for the performance of your ML pipeline?

## The answer in one breath

An ML pipeline is a factory whose product is a fresh, correct model serving real users, quickly and cheaply, so I'd measure it stage by stage (data, training, evaluation, serving, cost), but I'd steer it by one number: **validated online wins per quarter**, meaning model changes that shipped and held their gain in a live A/B test. The three inputs that move it are data freshness, the share of offline wins that hold up online, and how long it takes to go from an idea to an A/B readout. The guardrails are serving latency at the tail, cost per 1,000 predictions, and quality on the slices that averages hide. The PM's most important number is the gap between offline and online, because that's where pipelines quietly lie.

---

## 1. Clarifying Questions

- **What kind of model?** I'll assume a ranking or recommendation model in a consumer product, say the model ranking suggestions on the Google Play home page, retrained daily and served on every page load. I'll note where an LLM feature differs.
- **Whose view?** The PM for the ML platform or the feature team that owns this model, working with ML engineers and SRE.
- **What's "performance"?** All of it: is the data good, does training work, is the model good offline, is it good for users online, is it fast and cheap to serve.
- **Infrastructure?** Something like TFX or Vertex AI Pipelines on TPUs. The metrics are the same regardless of the tooling.

---

## 2. Goal

**Product goal:** the model makes users' experience better, measurably, and keeps doing so as the world changes.

**Pipeline goal:** **turn ideas and new data into validated improvements in production, fast, without breaking anything, at a cost the business can carry.** A pipeline that's technically healthy but never produces an online win is a very expensive cron job.

---

## 3. North Star: Validated Online Wins per Quarter

**Definition:** model or feature changes that shipped to production after passing offline gates, showed a statistically significant improvement on the product's primary online metric in an A/B test (for Play, something like installs that are kept after 7 days per user), and still held that gain against a long-running holdback a few weeks later.

**Why this one:** it combines velocity (how many tries), quality (offline evaluation that predicts online reality), and durability (wins that don't decay). It's what the business actually gets from the pipeline. Every stage metric below either feeds it or protects it.

---

## 4. The Stage Metrics (what I'd track on the dashboard)

| Stage | Metric | Formula or definition | What it tells me |
|---|---|---|---|
| **Data** | Freshness | Time from a user event happening to that event being available for training | Stale data means a model trained on last week's world. |
| | Completeness and validity | Rows passing schema and range checks / Rows expected, per source | A silently dropped feature or a broken upstream log. |
| | Label delay | Time until a training label is final (e.g., "kept the app 7 days" needs 7 days) | Sets the floor on how fresh the model can be. |
| | Training-serving skew | Difference between a feature's distribution at training time and at serving time | The most common silent bug: the model sees a different world in production than it learned on. |
| **Training** | Run success rate | Training runs that complete and produce a valid model / Runs started | Pipeline reliability. |
| | Time to train | Wall-clock from start to model ready | Velocity and cost. |
| | Reproducibility | Same data and code giving the same metrics within a small tolerance | Without it, you can't trust any comparison. |
| **Offline eval** | Core quality | For ranking: NDCG or recall at top 10 on a held-out set. For classification: precision and recall, plus calibration | Is the new model better in the lab? |
| | Slice quality | The same metrics broken out by new vs returning users, country, device tier, language | Averages hide regressions on smaller groups. |
| **Deploy** | Commit to production | Time from a model passing gates to serving 100% of traffic | Velocity. |
| | Rollback time | Time to revert to the last good model | How bad a bad day gets. |
| **Serving** | Latency | P50 and P99 time per prediction, against a budget (e.g., P99 under 50 ms for this model inside a 200 ms page) | Users feel the tail, not the average. |
| | Availability and error rate | Successful predictions / Requests; fallback rate to a default ranking | A model that times out is a model that isn't used. |
| **Online quality** | A/B lift | Primary metric in treatment vs control | The only proof that matters. |
| | Drift | Change over time in input feature distributions and in the model's predictions, against a baseline | Early warning that the world moved and the model hasn't. |
| **Cost** | Training cost | Accelerator hours (TPU) and dollars per training run | The bill for velocity. |
| | Serving cost | Cost per 1,000 predictions | Whether the model scales with traffic. |

---

## 5. Inputs (the three levers that move the north star)

| Input | Formula | Why it's a lever |
|---|---|---|
| **1. Data freshness** | Hours from event to available-for-training, at P90 | Fresher models catch trends (a new app going viral) and decay less. Teams move it with streaming pipelines and shorter label windows. |
| **2. Offline-to-online agreement** | Offline wins that also win online / Offline wins that went to A/B | If offline gains don't hold online, every A/B slot is wasted on a false positive. Teams move it with better offline test sets, slice gates, and fixing skew. |
| **3. Idea to A/B readout time** | Median days from an experiment being proposed to its A/B result | The number of shots on goal per quarter. Moved by faster training, automated gates, and A/B capacity. |

They're non-overlapping: one is about the raw material, one about the quality of the test, one about speed.

---

## 6. Guardrails

| Guardrail | Bar (example) | Why |
|---|---|---|
| P99 serving latency | Under budget on every launch | A better model that's slower can lose users overall. |
| Cost per 1,000 predictions | No launch increases it more than an agreed amount without a business case | Bigger models are easy to justify one at a time and painful in total. |
| Worst-slice regression | No slice (country, new users, low-end Android) drops more than a set threshold, even if the average improves | Prevents "better on average, worse for the people we most need." |
| Fallback rate | Share of requests served by the default ranking stays flat | Silent timeouts make the model look better than it is, because it only runs on easy traffic. |
| Long-term holdback | The cumulative effect of all launches vs a small group frozen on an old model | Catches wins that each look good but add up to something users don't like. |

---

## 7. What I'd Watch in Week One

1. **Does the offline test set still look like production?** If it was built a year ago, it's grading the model on a world that's gone.
2. **Label leakage.** Any feature that's only known after the outcome (e.g., "user opened the app again") sitting in the training data. It makes offline numbers look amazing and online numbers flat.
3. **P99, not P50.** Most dashboards default to the average. Users experience the tail.
4. **The last five offline wins.** How many held online? If it's one or two, fixing evaluation beats shipping anything new.
5. **Who gets paged and for what.** The alert log shows which stage is actually fragile.

---

## 8. Bold Angle: Measure the Pipeline Like a Factory

I'd treat the pipeline as a factory where the unit of output is a validated improvement, and the bottleneck moves. Early on it's data quality; once that's fixed, it's training time; then it's A/B capacity, because you can only run so many tests on the same users. I'd put the whole flow on one page, with the time and drop-off at each step (ideas, offline wins, A/B starts, online wins, durable wins), and every quarter ask: where did the most ideas die, and was it the right place for them to die?

For an LLM feature, the same spine holds with two changes. Offline quality is scored by a rubric with an LLM judge, which must be checked against human raters before you trust it. And cost moves to the center: tokens per request and time to first token become the latency and cost lines, and on Google's side, inference chips like the TPU 8i exist because serving cost, not training, dominates at scale.

---

## 9. Wrap-Up

I'd track the pipeline stage by stage: data freshness, validity and skew; training success and time; offline quality including slices; deploy and rollback time; serving latency, availability and drift; and training and serving cost. I'd steer by one north star, validated online wins per quarter, moved by data freshness, offline-to-online agreement, and idea-to-readout time, with tail latency, cost per prediction, worst-slice quality and a long-term holdback as guardrails. The number I'd watch hardest is how often offline wins hold up online, because that's where a pipeline lies to you.

---

## Likely follow-ups

- **"Offline metrics went up, online went flat. What do you check?"** Training-serving skew first, then label leakage, then whether the offline test set matches today's traffic, then whether the online metric is too noisy for the test's size. In that order, because skew is the most common and cheapest to check.
- **"How often should you retrain?"** As often as freshness actually buys online quality. I'd test it: run daily vs weekly retraining in an A/B and see if the gap is worth the cost. For fast-moving catalogs it usually is; for stable ones it often isn't.
- **"Which one metric would you put in front of a VP?"** Validated online wins per quarter, with the cost per 1,000 predictions next to it. It says what the pipeline delivers and what it costs, in one glance.

---

## Connect to my shipped work

On Record in M365 Copilot, offline evaluation was the ship gate: every model, prompt or stack change had to pass a golden dataset before release, and I pinned a frozen synthetic tenant so re-runs compared the change against itself, not a drifting world. That eval is where I learned the slice lesson: the aggregate scores came back green while human raters said summaries were wrong, because averaging hid hallucinations. I reset the bar with accuracy weighted 2x, hallucination as a hard blocker, and an AI judge calibrated to at least 85% agreement with humans, then held the launch two weeks. Online evaluation was designed but deferred by design, so I'm honest that my depth is on the offline side.
