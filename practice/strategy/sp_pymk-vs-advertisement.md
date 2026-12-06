# Strategy (Trade-off): PYMK vs. Advertisement on Facebook News Feed

*Source: StellarPeers (Medium)*

## Question
How do you decide between displaying Facebook's "People You May Know" (PYMK) feature or an advertisement in a News Feed slot? What trade-offs exist?

## Structure
Clarify > Define Individual Goals > Find Common Metric > Segment > A/B Test > Decision Logic

---

## Clarify

This is a resource allocation / trade-off question. A single News Feed slot can show either PYMK or an ad. Both create value, but through different mechanisms. The question is: which creates more value for a given user at a given moment?

---

## Define Individual Goals

### PYMK
**Product goal**: Help users expand their social network to increase platform enjoyment and engagement.

**Business goal**: More connections = more content in feed = more time on platform = more ad impressions over time. PYMK is a long-term engagement investment.

**North Star**: Time spent engaging with new connections and their content.

### Advertisement
**Product goal**: Help users discover relevant products/content. Help advertisers reach interested audiences.

**Business goal**: Direct ad revenue. Each ad impression generates immediate, measurable revenue.

**North Star**: Views and clicks per ad.

---

## The Core Trade-off

PYMK generates **indirect, long-term value** (more connections > more engagement > more future ad revenue). Ads generate **direct, immediate value** (revenue right now).

Comparing these directly is like comparing investing vs. spending. You need a common metric.

---

## Find a Common Metric

**Step 1**: Both ultimately drive ad revenue through different pathways.
- PYMK: connection > engagement > time on platform > ad impressions > revenue
- Ad: impression > click > revenue

**Step 2**: Convert both to the same unit: **total ad revenue ($)** or **$/slot**.

For PYMK, this means estimating: if a user accepts a PYMK suggestion, how much incremental time-on-platform (and therefore ad revenue) does that generate over 30/90/365 days?

For ads, the calculation is straightforward: expected CPM or CPC for this slot.

---

## Segment Users

Do not test this globally. The optimal choice varies by user segment:

| Segment | PYMK Value | Ad Value |
|---|---|---|
| **New users (few friends)** | Very high -- every connection dramatically increases their feed quality and retention | Lower -- new users have less targeting data, ads are less relevant |
| **Semi-new users (moderate network)** | Moderate -- still building their network | Moderate -- decent targeting data |
| **Established users (large network)** | Low -- one more connection is marginal | High -- deep targeting data, high-value ad impressions |

**Segmentation attributes**: days since registration, friend count, engagement frequency.

---

## A/B Test Design

**Setup**:
- Control: standard News Feed experience
- Test A: PYMK displayed in the slot
- Test B: Advertisement displayed in the slot

**Primary metric**: Total ad revenue per user over 30 days (captures both immediate ad revenue and PYMK's downstream engagement effect on ad impressions).

**Duration**: 2-8 weeks minimum (need enough time for PYMK's indirect effects to materialize; consult data science team for power analysis).

**Critical**: Test each segment separately. Averaging across all users will mask the true signal -- PYMK might win decisively for new users while ads win for established users.

---

## Decision Logic

After testing across all segments:

1. For each segment, compare: Did PYMK or Ad generate more total revenue per user over the measurement period?
2. Select the winning feature for each segment.
3. Build an algorithmic decision system that classifies each user into a segment and serves the optimal feature.

**Handling marginal differences**: When revenue differences are small (say, within 5%), introduce a stricter threshold. Does PYMK generate at least $X more than the ad? If not, default to ads (they generate immediate, certain revenue vs. speculative future engagement).

---

## Nuances

**Time horizon matters**: If you measure over 7 days, ads almost always win (immediate revenue). If you measure over 90 days, PYMK might win for early-lifecycle users (the connections compound). Choose the measurement window based on the company's planning horizon.

**This is not a one-time decision**: User segments change. A new user becomes an established user over time. The system should re-evaluate periodically.

**Second-order effects**: If you show too many PYMK suggestions, users may feel the feed is pushy. If you show too many ads, users feel the feed is commercial. Both have engagement ceilings. Monitor feed sentiment alongside revenue.

---

## Key Takeaway

Transform subjective trade-off questions into empirical decisions by: (1) finding a common metric, (2) segmenting users, (3) running controlled experiments, and (4) building segment-specific decision logic. The answer is almost never "always A" or "always B" -- it depends on the user.
