# RCA (Diagnostic): Zoom's Average Meeting Size Is Greater Than 30

*Source: StellarPeers*

## Question
The average size of Zoom meetings is above 30 people. Is this good or bad?

## Structure
Decompose > Sanity Check > Generate Hypotheses > Analyze > Synthesize > Fix/Prevent

---

## Clarify

This is a diagnostic question, not a simple trade-off. The interviewer wants to see whether I can understand WHY the metric looks this way and connect causes to business impact.

Key clarification: "average" can be misleading. Mean is easily skewed by outliers. A few 500-person webinars could pull the average above 30 even if most meetings have 5 people.

---

## Decompose

Meeting size distribution matters more than the average:
- **Scenario A**: Average is 30, but median is 8. A small number of large webinars/town halls are skewing the mean. Most meetings are still small.
- **Scenario B**: Average is 30, and median is also near 30. Most meetings genuinely have 30+ participants. Small meetings have declined.
- **Scenario C**: Data artifact. Tracking bug, definition change ("meeting" now includes webinars that it previously excluded), or external factor.

These scenarios have completely different implications.

---

## Sanity Check

Before declaring good or bad, I need data:
- **Distribution**: What is the median? What does the histogram look like? Is it bimodal (lots of small meetings + lots of large ones)?
- **Trend**: Is this new, or has the average been above 30 for a while? If new, what changed?
- **Segment**: Is this driven by enterprise customers (expected -- large companies have large meetings) or consumer/SMB (unexpected)?
- **Plan tier**: Are large meetings coming from Enterprise/Business plans (good -- high-value customers) or free tier (potentially problematic)?
- **Geography**: Is this global or concentrated in specific regions?
- **Product type**: Are these Zoom Meetings or Zoom Webinars? If webinars are being counted as "meetings," the metric is misleading.

---

## Generate Hypotheses

### Hypothesis A: Enterprise Adoption Is Driving Large Meetings (GOOD)

Large enterprise customers are using Zoom for company-wide meetings, town halls, and cross-team syncs. This means:
- Zoom is winning in the enterprise segment (high ARPU, sticky contracts)
- Large meeting sizes indicate deep organizational adoption (many employees on the platform)
- Revenue impact is positive: enterprise plans are premium-priced

**Signal**: Average meeting size is high, driven by Enterprise tier accounts. SMB/consumer meetings are still 3-8 people.

### Hypothesis B: Small Meetings Are Declining (BAD)

The average is high not because large meetings grew, but because small meetings (1-on-1s, team standups) are disappearing. Users are migrating small meetings to:
- Slack Huddles (quick, low-friction audio)
- Microsoft Teams (bundled with Office 365)
- Google Meet (integrated with Calendar/Gmail)
- In-person meetings (post-pandemic office return)

**Signal**: Total meeting count is flat or declining. Small meeting frequency dropped. Large meeting count is stable. The average went up by subtraction, not addition.

### Hypothesis C: Data or Product Artifact

- Zoom changed how "meetings" are counted (now includes webinars or breakout rooms)
- A popular integration (e.g., LMS platforms auto-creating Zoom meetings for classes) inflated the number
- Seasonal effect (back-to-school, conference season)

---

## Analyze

**To determine which scenario is true, I would look at:**

| Data Point | Scenario A (Good) | Scenario B (Bad) |
|---|---|---|
| Median meeting size | Low (5-10) | High (25-30) |
| Total meeting count trend | Growing | Flat or declining |
| Small meeting (< 10 people) count | Stable or growing | Declining |
| Enterprise vs. SMB split | Enterprise driving the average | Broad-based shift |
| Revenue trend by segment | Enterprise revenue growing | SMB/consumer revenue declining |
| DAU for meetings < 10 people | Stable | Declining |
| Competitive product adoption | Stable | Competitors gaining share in small meetings |

---

## Synthesize

**If Scenario A (Enterprise adoption)**:
- This is GOOD. Lean into it.
- Invest in large-meeting features: better moderation tools, AI summaries for large meetings, breakout room improvements, webinar-to-meeting bridges.
- Track enterprise ARPU and contract renewal rates. This is the growth engine.

**If Scenario B (Small meeting decline)**:
- This is BAD. The core use case is eroding.
- Small meetings are the daily habit (standup, 1-on-1, quick sync). If competitors are winning this, Zoom loses daily engagement, which eventually threatens large meetings too (organizations standardize on one tool).
- Invest urgently in small-meeting experience: faster join times, lighter-weight UI, better calendar integration, spontaneous meetings (Slack Huddle competitor).

---

## Execution Strategy (Dual-Track)

Regardless of which scenario dominates, the smart move is dual-track:

**Track 1: Capture enterprise upside**
- Double down on features for 30+ person meetings
- AI meeting summaries, automated action items, participant analytics
- Premium pricing for large-meeting features

**Track 2: Protect the small-meeting core**
- Reduce friction for 2-5 person meetings (instant meetings, no scheduling required)
- Better integrations with calendars and messaging tools
- Compete with Slack Huddles and Teams on spontaneity

---

## Success Metrics

- **DAU for meetings under 10 people** -- core engagement health
- **SMB retention rate** -- early warning if small-meeting users are leaving
- **Enterprise ARPU growth** -- capturing the large-meeting opportunity
- **Meeting frequency per user** -- are users having more meetings (good) or fewer (bad)?
- **Time-to-join** -- friction metric for small meetings

---

## A/B Test (If Validating Small-Meeting UX Improvements)

**Setup**: Randomize users into treatment (improved small-meeting UX) and control (current experience).

**Primary metric**: DAU increase for meetings under 10 people (target: 3%+ lift).

**Secondary metrics**: Meeting frequency per user, time-to-join, meeting duration.

**Duration**: 4-6 weeks for statistical significance.

---

## Key Takeaway

Never answer "is this good or bad?" with a single answer. The same metric can be great news or terrible news depending on what is driving it. Always decompose, hypothesize, and ask for the data that distinguishes scenarios. The quality of your diagnostic is measured by how well you identify WHICH scenario is true, not by whether you declare the metric good or bad.
