# Experimentation Framework

Quick-reference for metric tradeoff, feature prioritization, and experiment design questions.

These test whether you can make decisions under uncertainty and validate them with data.

---

## Three Question Types

### Type 1: Metric Conflict
"Feature A metric went up, but Feature B metric went down. What do you do?"

Example: Internal shares on a music streaming app are up 15%, but external shares are down 15%.

### Type 2: Feature Prioritization
"You have two options for a product surface. Which do you choose and why?"

Example: TikTok can either show a sponsored post in the For You Page or suggest an account to follow. Which should they do?

### Type 3: Experiment Design
"Design an experiment to achieve a business outcome."

Example: Design an experiment to increase revenue at Target.

---

## The Core Mental Model

Every execution question follows the same logic:

```
Competing options or signals
        |
   Product Goal / NSM
        |
   Data to inform the decision
        |
   A/B test to validate
        |
   Ship / iterate / kill
```

---

## Step-by-Step (Types 1 & 2: Metric Conflict / Feature Prioritization)

| Step | Time | What to do |
|------|------|------------|
| Clarify | 1 min | Restate the problem, confirm assumptions, ask about the product |
| High-level goal / NSM | 1-2 min | Identify the North Star Metric for the product |
| Hypothetical extreme | 1-2 min | Push the metric to 100% and to zero. What breaks? This reveals which direction matters more |
| Define data (Type 1) or Define experiment (Type 2) | 2-4 min | Type 1: what data would you pull to diagnose? Type 2: how would you test which option wins? |
| Decision-making | 2-3 min | Use the data/experiment framework to make a call |
| Next steps | 1-2 min | Recommend follow-ups, monitoring, guardrails |

## Step-by-Step (Type 3: Experiment Design)

| Step | Time | What to do |
|------|------|------------|
| Clarify | 1 min | Restate the problem, confirm assumptions |
| High-level goal / NSM | 1-2 min | Identify the North Star Metric |
| Scope down the problem | 1-2 min | Walk the user journey, narrow to a specific funnel stage or surface |
| Define the experiment | 4-6 min | Hypothesis, control/treatment, audience, metrics to track |
| Decision-making | 2-3 min | Ship / no-ship criteria |
| Next steps | 1-2 min | Follow-ups, iteration plan |

**Key difference between the two tables:** Types 1 and 2 use the "hypothetical extreme" to build intuition about which direction matters. Type 3 skips this because you're designing from scratch, not reacting to a metric shift.

---

## Experiment Design Toolkit

Use this whenever any question type leads to "let's run an experiment."

### Setting Up the Experiment
1. **Hypothesis**: "If we do X, metric Y will change by Z% because [reason]"
2. **Control vs Treatment**: What stays the same? What changes? Change one variable only.
3. **Audience**: Who is in the test? Randomize, stratified by key dimensions (geography, tenure, platform)
4. **Sample size**: Large enough for statistical significance
5. **Duration**: At least 1-2 full behavior cycles. Most products need 2-4 weeks minimum.

### Metric Tiers
- **P0 (primary)**: The one metric your ship/kill decision hinges on
- **P1 (secondary)**: Supporting metrics that add context
- **P2 (guardrails)**: Metrics that must not get worse

### After the Experiment
- Was the result statistically significant?
- Did any guardrail metrics move in a bad direction?
- What did you learn even if the test "failed"?
- Decision: ship, iterate, or kill?

### Common Experiment Traps
- **Novelty effect**: Short-term lift that fades once the new wears off. Run longer to see if it holds.
- **Not running long enough**: Need to capture full retention cycles, not just initial reaction.
- **Multiple variables**: If you changed two things, you can't attribute the result. One variable per test.
- **Ignoring second-order effects**: Your feature might boost one metric but quietly degrade another product's experience.

---

## Worked Example 1: Music Streaming App (Type 1)

**Prompt:** Internal shares are up 15% but external shares are down 15%. What do you do?

**Clarify:** Music streaming app (like Spotify). Internal = sharing within app. External = sharing to Instagram, WhatsApp, etc. Changed after a recent product update.

**NSM:** Paid subscribers. Internal shares drive retention. External shares drive acquisition.

**Hypothetical Extreme:** Internal to zero: app becomes less social, churn rises. External to zero: organic acquisition channel dies, growth slows. Losing external is more dangerous long-term -- acquisition is harder to replace.

**Data to pull:** Signups from external shares (conversion rate), subscription churn rate, net new subscribers, DAU/MAU ratio. Check magnitude -- 15% of a small base might be negligible.

**Decision:** If subscriber growth is slowing because external shares dropped, restore external. If growth is stable (internal sharing converts free to paid), the tradeoff may be acceptable.

**Next steps:** A/B test reverting the change for 50% of users over 2-4 weeks. If net positive on NSM, ship but invest in alternative acquisition channels.

---

## Worked Example 2: TikTok Sponsored Posts (Type 2)

**Prompt:** TikTok can show a sponsored post in the For You Page or suggest an account to follow. Which should they do?

**Clarify:** Mutually exclusive for one ad slot. All users. Goal is TikTok revenue.

**NSM:** ARPU. Sponsored posts = direct ad revenue (CPM/CPC). Follow suggestions = indirect revenue (grow creator audiences -> more content -> more engagement -> more future ad inventory).

**Hypothetical Extreme:** All sponsored posts: ad fatigue, DAU drops, revenue ironically falls. All follow suggestions: no direct revenue, but high engagement.

**Experiment:** Control (50%) sees sponsored post, treatment (50%) sees follow suggestion. Stratified by geography, tenure, usage. Run 4-6 weeks. P0: ARPU (7-day, 30-day). P1: CTR, follow-through, D7/D30 retention. P2: satisfaction, report rates, session length.

**Decision:** ARPU higher + retention flat? Ship ads. ARPU similar + retention better? Ship follows (retention compounds). ARPU higher + retention drops? Calculate breakeven.

**Next steps:** Consider hybrid -- ads for high-engagement users, follow suggestions for new/low-engagement users. Set a kill switch on retention.

---

## Worked Example 3: Target Revenue Experiment (Type 3)

**Prompt:** Design an experiment to increase revenue at Target.

**Clarify:** US retailer, in-store, incremental revenue from existing customers, standard test budget, 3-month runway.

**NSM:** Revenue per customer visit (basket size). Secondary: purchase frequency, customer LTV.

**Scope Down:** In-store journey: Enter -> Browse -> Pick up items -> Checkout -> Pay -> Leave. Narrowing to **checkout** -- high-intent customers, small changes have outsized basket impact, measurable with existing POS data. Specific idea: personalized loyalty coupons at checkout incentivizing return within 7 days.

**Experiment:**
- **Hypothesis:** "$5 off your next visit of $30+ within 7 days" increases purchase frequency and revenue per customer over 30 days.
- **Control:** 50 stores, no coupon. **Treatment:** 50 stores, personalized coupon.
- **Store-level randomization** to avoid contamination (friends sharing coupons).
- **Duration:** 8-12 weeks for multiple purchase cycles.
- **P0:** Revenue per customer (30-day), basket size, purchase frequency
- **P1:** Redemption rate, coupon ROI, 90-day LTV, category extension
- **P2:** Margin impact, CSAT, employee checkout burden

**Decision:** Ship if revenue per customer up significantly AND coupon ROI positive. Don't ship if redemption high but incremental revenue flat (cannibalization -- they were coming back anyway, now at a discount). Watch for margin erosion.

**Next steps:** If positive, expand to all stores and test coupon values ($3/$5/$10). Explore category-specific and time-limited offers. Feed into Target Circle loyalty program.

---

## General Advice

1. **No right or wrong NSM.** Pick one, justify it, build your analysis around it. The interviewer wants structured thinking, not the "correct" answer.
2. **Think in 1-pagers.** Your answer should sound like a real experiment brief: hypothesis, setup, audience, metrics, decision criteria, timeline. If an engineer could run it from your description, you nailed it.

---

## AI overlay

For AI features, experiments are different in three ways. Surface them in any AI-flavored experiment design answer (see [ai-pm-craft.md](ai-pm-craft.md) for the full overlay):

- **Measure quality, not just behavior.** Behavior metrics (CTR, engagement, time spent) will move from novelty alone. Add quality-side metrics: groundedness, task completion, retry rate, explicit thumbs feedback. If quality drops while behavior rises, you're shipping novelty, not value.
- **Watch for the model drifting under you.** If the underlying foundation model gets updated mid-experiment, your treatment changed without you changing it. Pin model versions for the test window. Re-baseline if the vendor updates.
- **Two-stage rollouts beat single A/B for high-stakes AI.** Phase 1: shadow mode — model runs, output isn't shown, you score it offline. Phase 2: live A/B only after offline evals clear a quality bar. Skipping Phase 1 is how you ship a regression to real users.
