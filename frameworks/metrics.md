# Metrics Framework

Quick-reference for "Define metrics for X" or "How would you measure success?" questions.

---

## What Interviewers Are Evaluating

They score in this order:
1. **Strategic thinking** (first 2-3 min): Do you understand the company and connect the product to business goals?
2. **Analytical depth** (bulk of the answer): Can you define precise metrics, decompose them, and explain what they capture?
3. **Judgment** (last 2-3 min): Do you know what to watch out for? Guardrails, gaming, unintended consequences?

---

## The Structure

### 1. Clarify and Understand the Product (1-2 min)
What product? Which part? B2B or B2C? What stage is it in? Briefly restate what it does, who it serves, and how it works. This grounds your answer and shows you're not just reciting a framework.

### 2. Company Goal + Product Goal (1-2 min)
Company-level goal (revenue, growth, market share) and how this product contributes to it. This is where the strategic score comes from.

### 3. Product Stage
Name where the product sits. The stage changes which metrics matter most:

| Stage | Primary focus |
|---|---|
| **Introduction / Launch** | Activation, early retention, product-market fit signals |
| **Growth** | Acquisition, engagement, conversion |
| **Maturity** | Retention, monetization, efficiency |
| **Decline / Renewal** | Churn prevention, reactivation, pivot metrics |

### 4. User Segmentation
Break users into 2-3 meaningful segments. Don't just list them -- explain why the segments matter for metrics. A power user and a new user should not be measured the same way.

### 5. User Journey + Funnel Metrics (this is the bulk, 7-10 min)
Map the key steps a user takes and define metrics at each stage. Use the AARRR funnel as a backbone:

| Stage | What it captures | Example metrics |
|---|---|---|
| **Acquisition** | How users find you | Signups, app downloads, landing page conversion |
| **Activation** | First meaningful experience | Onboarding completion, first action taken, time-to-value |
| **Retention** | Do they come back? | D1/D7/D30 retention, cohort curves, churn rate |
| **Revenue** | Do they pay? | Conversion to paid, ARPU, LTV, purchase frequency |
| **Referral** | Do they bring others? | Invite rate, viral coefficient, NPS |

For each metric you define:
- **Name** it clearly
- **Formula**: numerator / denominator, or calculation
- **What behavior it captures**: what does movement in this metric actually mean?
- **Why it matters for the goal**

### 6. North Star Metric
Pick one metric that best captures the core value the product delivers. A good NSM is:
- Broad enough to reflect overall health
- Specific enough to be actionable
- Tied to the value users actually get (not just business revenue)

Example: Spotify's NSM might be "time spent listening" -- it captures user value, correlates with retention, and predicts subscription renewal.

### 7. Supporting Metrics
3-5 metrics that feed into or act as levers for the North Star. These are what teams actually work on day-to-day.

A good supporting metric is:
- **Directly actionable** -- a team can move it with a specific initiative
- **Causally linked** to the NSM -- not just correlated, but pushing it actually drives the North Star
- **Non-overlapping** -- each supporting metric should capture a different lever, not three ways of saying the same thing

Example: If Spotify's NSM is "time spent listening," supporting metrics might be: songs added to playlists (engagement depth), D7 retention (coming back), % sessions with personalized recommendations played (discovery working), and free-to-paid conversion (monetization).

### 8. Guardrail Metrics
Metrics that should NOT get worse as you optimize the North Star:
- **Performance**: Latency, crash rate, error rate
- **Cannibalization**: Impact on other products or features
- **Quality**: Support tickets, NPS, churn
- **User health**: Notification opt-out rates, uninstalls, reported spam

### 9. Wrap-Up
Summarize: North Star, 3-5 supporting metrics, key guardrails. Tie back to the product goal in one sentence.

---

## Leading vs Lagging Metrics

Know which type you're picking and why:

- **Leading (input)**: Metrics you can directly influence. Actions taken, features used, content created. These are your levers.
- **Lagging (output)**: Metrics that reflect outcomes. Revenue, churn, NPS. These are what you're optimizing for, but you can't push them directly.

A good metrics framework has both. Leading metrics tell you what to do. Lagging metrics tell you if it worked.

---

## Quick Recall Checklist

When you blank in an interview, walk through this:

1. **COMPANY**: State the mission. Fit the product to the vision.
2. **PRODUCT STAGE**: Where is it? (Launch / Growth / Maturity / Decline)
3. **USERS**: Who uses it? User types. What value do they get?
4. **NORTH STAR**: Pick one metric that captures core value delivery.
5. **GUARDRAILS**: What counter-metrics must not get worse?
6. **SUPPORTING**: Rank supporting metrics by actionability and impact.

---

## Common Pitfalls

- **Unstructured listing**: Rattling off metrics with no framework. Always tie metrics to a funnel or journey stage.
- **Too generic**: "DAU" and "revenue" could apply to any product. Be specific to this product's value.
- **Ignoring the other side**: In a marketplace, only measuring buyers and forgetting sellers (or vice versa).
- **Numbers without meaning**: Saying "track conversion rate" without explaining what it captures or why it matters here.
- **No guardrails**: Optimizing one metric always risks breaking another. Always name what you're protecting.
- **Vanity metrics**: Total downloads, total signups, page views -- big numbers that don't reflect real engagement or value. Prefer ratios and active measures.
- **Rising ratio, shrinking base**: Conversion rate goes from 30% to 50%, looks great. But total users went from 100 to 50. You're celebrating while the business shrinks. Always check absolute numbers alongside ratios.
- **B2B vs B2C blind spot**: B2B metrics look different. Activation might be "team invited 3+ members," retention is contract renewal, and the buyer is often not the user. Don't default to consumer funnels when the question is enterprise.

---

## Worked Examples

### Target App
- **User funnel**: Download -> Find items -> Purchase -> Pick up
- **Business metrics**: Retention (repeat purchases per month), basket size, CSAT
- **Guardrails**: Online vs. in-store cannibalization, notification opt-outs, return rates

### WhatsApp (Picking the right NSM formulation)
Goal: measure adoption of richer messaging features (emojis, stickers, voice notes).
- Option A: "Total emojis sent" -- grows with user base, doesn't tell you if the feature is actually resonating
- Option B: "Emojis per active user per day" -- captures real behavior change per user
- **Option B wins.** It's normalized, actionable, and reflects whether users are actually adopting the feature, not just whether there are more users.

### Netflix (Acquisition stage)
- Key funnel: Download app -> Sign up / Subscribe -> Watch first content
- NSM at this stage: Subscribers who watch at least one title in their first week
- Why: It captures both acquisition and early activation. A signup who never watches is worthless.

### Google Maps (the non-obvious NSM)
- Obvious answer: DAU, total searches. Both are vanity for Google Maps.
- Real NSM: **Search → Navigation Start Rate.** Did the user search a destination *and* then actually start navigating? That's the moment Google Maps delivered its value.
- Why it works: filters out idle browsing, captures the conversion to the core verb (navigate), is normalized per user, and is actionable (you can move it via better search, faster nav start, fewer modal taps).
- The pattern: pick the metric that captures the *core verb* of the product, not the surface interaction.

---

## AI overlay

For AI-flavored metrics questions, layer the overlay from [ai-pm-craft.md](ai-pm-craft.md):
- Distinguish **quality metrics** (groundedness, task completion, hallucination rate, refusal rate) from **behavior metrics** (DAU, sessions, retries). For AI products, you need both. Behavior alone is the trap.
- Watch the **completion-acceptance-rate vanity metric**: acceptance can rise just because users gave up filtering low-quality output. Always pair with retry rate and explicit feedback.
- Quality metrics are upstream of business metrics. Quality climbs → usage → retention → revenue. The eval scorecard is upstream of the business scorecard, which is why PMs own it.
