# Root Cause Analysis (RCA) Framework

Quick-reference for "Metric X dropped/spiked by Y%, what happened?" questions.

This works for drops AND spikes. A sudden 40% increase in signups is just as suspicious as a drop -- was it a real win, a bot attack, a tracking bug, or a competitor going down? Same diagnostic process applies.

---

## First Move: Decompose the Metric

Before investigating causes, break the metric into its components. This narrows your search immediately.

Example: DAU dropped 15%.
- DAU = New users + Returning users
- Is it new users dropping (acquisition problem) or returning users dropping (retention problem)?
- If returning users: is it across all cohorts or just recent signups?

**This one step cuts your search space in half.** Always do it before jumping to causes.

---

## RCA Tree (Quick Mental Model)

When you need a fast starting point, run through these five branches:

```
Metric changed
  |-- Technical: Bugs, infra outage, logging errors, pipeline issues
  |-- Product: Feature/UI change, A/B test gone wrong, OS update broke something
  |-- User: Segment shift, behavioral change, fatigue, seasonal pattern
  |-- Business: Competitor move, pricing change, marketing spend change
  |-- External: Regulation, news event, economic shift, partner outage
```

Most changes have one root cause. The tree helps you find it fast.

---

## The Structure

### Step 1: Sanity Check the Data
Before investigating, make sure the signal is real:
- Is the metric calculation correct? Any recent definition changes?
- Is the data pipeline working? Logging issues, missing events?
- Sudden drop or gradual decline? (sudden = likely a specific event; gradual = trend or systemic)
- How long has it been happening?
- Is it across all platforms or just one (iOS / Android / Web)?
- Is it specific to a geography, demographic, or user segment?
- Is this seasonal? (holidays, school year, weather, end of quarter)
- Is the change statistically significant or just noise?

### Step 2: External Factors
Things outside your control:
- **Industry trend**: Is the whole market declining, or just you?
- **New competitor**: Did someone launch a competing product or run an aggressive campaign?
- **Existing competitor moves**: Price cuts, new features, viral moment?
- **Entry points down**: Referral sources, app store rankings, SEO changes, paid channel performance?
- **Regulatory / macro**: New laws, policy changes, economic downturn, geopolitical events?
- **Indirect competition**: Is a different product stealing the same time/attention? (e.g., TikTok pulling time from YouTube)

### Step 3: Internal Factors
Things within your control:
- **Recent release**: Did a deploy introduce a bug, break a flow, or change a key interaction?
- **Other metrics moved too?** If multiple metrics shifted simultaneously, it's likely systemic (outage, bad release, infra issue)
- **Error signals**: Spike in crash reports, error logs, support tickets?
- **Cannibalization**: Did a new feature pull users away from an existing one?
- **UX funnel breakdown**: Check conversion at each step. Where exactly do users drop off?
- **Pricing or policy change**: Even small changes (a paywall, a new permission prompt) can tank metrics
- **Behavioral shift**: Users moving from one platform to another (desktop to mobile), changing usage patterns
- **Capacity / performance**: Did you hit a technical ceiling? Increased latency, timeouts?
- **Segment-level analysis**: Is the change uniform or concentrated? New vs power users, free vs paid, mobile vs desktop?

### Step 4: Synthesize
- State the most likely root cause and explain why you believe it over others
- If you can't pinpoint one cause, rank the top 2-3 by likelihood
- Identify what data you'd need to confirm

### Step 5: Fix and Prevent
Don't stop at diagnosis. Propose action:
- **Quick fix** (this week): Revert a release, patch a bug, adjust a threshold
- **Investigation** (this sprint): A/B test, user research, deeper funnel analysis, competitive intel
- **Monitoring**: What metrics do you watch to confirm the fix worked? Set alerts.
- **Prevention**: What process change prevents this from recurring? (Better testing, staged rollouts, anomaly detection)

---

## Worked Example: Uber Rides Dropped 50%

**Setup**: Uber ride-hailing in India. "Rides" = driver presses complete. 50% drop over 15 days, gradual decline. No seasonality expected.

**Decompose**: Rides = Riders requesting x Drivers available x Completion rate. Which component moved?

**Sanity check**: Metric definition unchanged. Data pipeline confirmed working. Drop is real, gradual, India-specific.

**Internal**: No app glitches, no tech migration, no pricing changes, no major feature releases.

**External**: COVID. As news of the pandemic spread, people stopped traveling even before formal lockdowns. Fear preceded policy.

**Root cause**: COVID lockdown + pre-lockdown behavioral shift. External, not fixable with product changes.

**Next steps**: Monitor recovery as restrictions ease. Consider pivoting supply to delivery (Uber Eats). Track city-level reopening to stage driver incentives.

---

## Tips

- **Don't jump to solutions.** The interviewer wants to see your diagnostic process, not a quick fix. Walk through the tree methodically.
- **Segment early.** "It dropped everywhere" is almost never true. Find the segment where it changed most, then investigate there.
- **Time correlation is not causation.** A release went out the same day the metric dropped? Maybe. But also check if something else happened that day (competitor launch, holiday, outage at a partner).
- **Always end with action.** Diagnosis without a recommendation is incomplete. Even if it's "I'd need X data to confirm," that's a next step.

---

## AI-specific RCA: the relevance × groundedness 2×2

When the metric that dropped is AI quality (thumbs-down, task completion, hallucination flags), don't reach for the general tree first. Apply this 2×2 instead — it tells you which layer of the system to investigate.

| Relevance | Groundedness | Diagnosis | Where to look first |
|---|---|---|---|
| High | Low | **Hallucination** — answer addresses the question but isn't supported by retrieved context | Generation layer (prompt, decoding, model version) |
| Low | High | **Retrieval problem** — answer cites what it retrieved, but it retrieved the wrong thing | Retrieval (search recall, index freshness, chunking) |
| Low | Low | Both layers broken | Stack-wide regression, often a config or pipeline bug |
| High | High | Working as intended; investigate the metric definition | Metric / scorer drift, not the product |

This single 2×2 is one of the most reusable AI-PM frames. For deeper eval methodology, see [../reference/evals-deep-dive.md](../reference/evals-deep-dive.md) and [ai-pm-craft.md](ai-pm-craft.md).
