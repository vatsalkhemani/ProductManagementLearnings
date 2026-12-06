# What are z-tests and t-tests? And how would you design an A/B testing system?

## The answer in one breath

Both tests answer the same question: is the difference between my two groups real, or could random noise have produced it? You divide the difference by how noisy it is; a z-test assumes you know the noise well (big samples, which at Google is almost always), and a t-test is the careful version for small samples where you have to estimate the noise. For the system, I'd design it around one north star, **trustworthy decisions per week**: deterministic bucketing so the same user always gets the same experience, a single catalog of metric definitions, a stats engine that catches the common mistakes automatically (peeking, mismatched sample sizes, testing twenty metrics), and guardrails that auto-stop a bad experiment. The bold part: build in an offline-eval stage for AI features and a reviewer that flags broken experiments before a human reads the scorecard.

---

## Part 1: z-tests and t-tests

### 1. The plain-language version

Say I show a new YouTube home page to half of users, and watch time goes up 1%. Is that real? Every day watch time wobbles on its own. The test asks: **how big is my difference compared to the normal wobble?**

**Test statistic = (difference between groups) / (standard error of that difference)**

- If the difference is about the size of the normal wobble (a ratio near 1), it could easily be luck.
- If it's about 2x the wobble or more, it's unlikely to be luck. A ratio of ~1.96 is the usual cutoff, which corresponds to a **p-value of 0.05**: if there were truly no difference, I'd see a gap this big less than 5% of the time.

### 2. z-test vs t-test

| | z-test | t-test |
|---|---|---|
| **When** | Large samples (rule of thumb: thousands per group), or the true variance is known | Small samples, variance estimated from the data |
| **What's different** | Uses the normal (bell) curve | Uses the t curve, which has fatter tails, so it demands a bigger gap before calling something real |
| **Typical metric** | Conversion rates and other proportions (clicked or not, subscribed or not) | Means of a continuous metric on a small sample (average task time in a 40-person usability study) |
| **At large n** | | Becomes identical to the z-test. With 10,000 users per arm the choice doesn't matter |

**The formulas, once:**
- **z-test for two proportions:** z = (p₁ − p₂) / √[ p(1 − p)(1/n₁ + 1/n₂) ], where p is the pooled rate.
- **t-test for two means (unequal variances):** t = (x̄₁ − x̄₂) / √( s₁²/n₁ + s₂²/n₂ ).

### 3. Worked example

Premium sign-up page. Control: 100,000 visitors, 10.0% convert. Treatment: 100,000 visitors, 10.4% convert.

- Difference: 0.4 percentage points.
- Standard error: √[0.102 × 0.898 × (2 / 100,000)] ≈ 0.00135, or 0.135 points.
- z ≈ 0.4 / 0.135 ≈ **3.0**, comfortably above 1.96. **p ≈ 0.003. Real.**

Same rates with only 10,000 per arm: standard error rises ~3x, z ≈ 0.94, **not significant.** Same effect, not enough data to see it.

### 4. Sample size: the question a PM actually asks first

Before running anything: "How many users do I need?" Rule of thumb for 80% power at p < 0.05:

**n per group ≈ 16 × variance / (smallest effect I care about)²**

For a 10% conversion rate (variance = 0.1 × 0.9 = 0.09) and a 0.5-point lift I want to detect: 16 × 0.09 / 0.005² ≈ **58,000 users per group.** Halve the effect and you need 4x the users. That's the single most useful intuition: **small effects are expensive to detect.**

### 5. When a PM uses this

- **z-test:** almost every consumer A/B test at Google scale. Click-through, sign-up, retention day 7: all proportions on huge samples.
- **t-test:** small samples. Enterprise pilots with 30 customers, dogfood with a few hundred employees, comparing average quality scores on a 200-query eval set.
- **Neither, directly:** ratio metrics like clicks per session (users contribute many sessions, so sessions aren't independent; use the delta method or bootstrapping), and heavy-tailed metrics like revenue per user, where a few whales dominate (cap extreme values first).

### 6. The mistakes that matter more than z vs t

- **Peeking.** Checking every day and stopping the first time p < 0.05 makes false wins far more likely than 5%. Either fix the duration up front or use sequential tests designed for continuous monitoring.
- **Many metrics.** Test 20 metrics and one will "win" at p < 0.05 by luck. Name one primary metric before the test.
- **Statistically significant isn't the same as worth shipping.** At YouTube's scale a 0.01% change can be significant. Decide the smallest effect that matters to the business, before the test.

---

## Part 2: Designing an A/B testing system

### 1. Clarify

- **For whom?** Every product team at a Google-sized company: hundreds of experiments running at once on the same users.
- **Goal?** Teams make faster, correct ship decisions. The failure I'm designing against isn't "too few tests," it's **confident wrong answers**.
- **Scope?** Assignment, logging, analysis, decisions. Not the feature-building itself.

### 2. North star for the system

**Trustworthy decisions per week:** experiments that reach a ship, iterate or kill decision, pass automated health checks, and agree with longer-term holdbacks. Speed without trust just ships noise faster.

### 3. The components, in the order a user flows through them

| # | Component | What it does | Design choice that matters |
|---|---|---|---|
| 1 | **Experiment config** | PM defines hypothesis, primary metric, guardrails, minimum effect, traffic share | The primary metric and minimum effect are required fields. The sample-size calculator runs here, so nobody starts an underpowered test |
| 2 | **Assignment service** | Puts each user in control or treatment | Hash of user ID plus an experiment-specific salt into ~1,000 buckets. Deterministic and sticky: same user, same experience, every device |
| 3 | **Layers** | Lets many experiments share the same users | Experiments that touch different parts of the product (ranking vs UI color) run in different layers and overlap freely; ones that could interfere go in the same layer and split traffic. Google published this approach years ago and it's what lets it run thousands of tests at once |
| 4 | **Exposure logging** | Records when a user actually saw the change | Analyze only users who reached the changed surface. Otherwise the effect gets diluted by people who never saw it |
| 5 | **Metric catalog** | One definition of "daily active user" or "watch time" for the whole company | Defined once, owned by a team, versioned. Two teams computing "retention" differently is how organizations argue instead of decide |
| 6 | **Stats engine** | Computes effects, confidence intervals, p-values | z-tests for proportions, delta method for ratios, variance reduction using each user's pre-experiment behavior (cuts required sample size substantially), sequential testing so peeking is safe, correction when many metrics are tested |
| 7 | **Health checks** | Catches broken experiments | **Sample ratio mismatch:** if a 50/50 split comes back 50.6/49.4 on millions of users, assignment or logging is broken and the results are void. Plus regular A/A tests (both arms identical) to confirm the false-positive rate really is ~5% |
| 8 | **Guardrails and auto-stop** | Protects users and revenue | Latency, crash rate, revenue, and spam reports are checked on every experiment automatically. A big regression kills the experiment without waiting for a human |
| 9 | **Scorecard and review** | Shows the result and records the decision | Primary metric first, guardrails second, the rest collapsed. Every decision is logged with its reason, so the company builds a memory of what worked |
| 10 | **Long-term holdbacks** | Checks that wins last | Keep ~1% of users off a quarter's launches. Compare at the end, to catch novelty effects and wins that don't add up |

### 4. Hard cases the system has to handle

- **Network effects.** If treatment users in YouTube comments reply to control users, the groups contaminate each other. Randomize by cluster (communities, regions) instead of user.
- **Marketplaces and Maps traffic.** Routing half of drivers differently changes traffic for the other half. Use switchback tests (alternate the whole city between versions by time window) or geo splits.
- **Logged-out users.** Assign by device or cookie and accept some noise from people on multiple devices.
- **AI features.** Behavior metrics move just from novelty, and the model can change under you. So AI changes go through **offline evals first** (score outputs on a fixed test set), then **shadow mode** (run on real traffic, show nothing, score offline), and only then a live A/B with the model version pinned for the whole test window. Quality metrics like thumbs-up rate and task success sit next to engagement on the scorecard.

### 5. Bold angle: an AI reviewer on every experiment

Most bad experiment decisions aren't stats errors, they're process errors: someone changed the primary metric halfway, ignored a guardrail, or shipped on a novelty bump. I'd add a Gemini reviewer that reads each experiment's config, history and scorecard before the human review, and writes a short note: "Primary metric changed on day 9," "Effect is shrinking each week, likely novelty," "Sample ratio mismatch on iOS only." It doesn't make the decision; it makes sure the person deciding sees the problems. I'd measure it by how often its flags change a decision and how often a holdback later confirms the flag was right.

### 6. Metrics for the system itself

| Metric | Formula |
|---|---|
| **Trustworthy decisions per week (north star)** | Experiments reaching a decision that passed all health checks / week |
| Time to decision | Median days from launch to recorded decision |
| False-positive rate | Share of A/A tests showing p < 0.05 (should be ~5%) |
| Broken experiment rate | Experiments failing sample ratio checks / all experiments |
| Holdback agreement | Share of shipped wins still positive in the long-term holdback |
| **Guardrail:** coverage | Share of launches that went through an experiment at all |

---

## Likely follow-ups

- **"Your test shows +2% on the primary metric but a guardrail dropped. What do you do?"** Guardrails are there to be respected, so I don't ship as is. I'd check whether the drop is real (significant, not one segment), size the trade in a common unit like revenue or long-term retention, and usually iterate rather than ship.
- **"When would you not A/B test?"** When the sample is too small to detect anything meaningful (most enterprise features), when the change is a one-way door that needs judgment (a pricing policy), or when it's clearly broken. Then I'd use staged rollouts, qualitative research and offline evals.
- **"How long should a test run?"** At least one full weekly cycle, usually two, and long enough to reach the sample size from the calculator. Longer for anything where novelty is likely.

---

## Connect to my shipped work

I've worked on both halves. On Record in M365 Copilot, ship decisions were gated on statistically significant deltas against the production baseline on an eval set, and we sized datasets up front because with ~50 queries a 2-point win can easily be noise, while with ~1,000 it's much more likely real. And on proactive assistance (Daily Brief and nudges), the in-app discovery pill for proactive scenarios was server-side configurable and A/B testable without app updates, and I won over a skeptical channel team by running a personalized vs generic experiment measured on opt-out rate instead of arguing. Personalized nudges reached 85%+ positive feedback against the 40 to 50% norm for enterprise push.
