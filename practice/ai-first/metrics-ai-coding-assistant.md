# Metrics: Measuring Success of an AI Coding Assistant

## Question
How would you measure the success of an AI coding assistant (Copilot, Cursor, Windsurf)?

## Structure
Clarify > Company Goal + Product Goal > Product Stage > User Segmentation > User Journey > Three-Bucket Framework > North Star > Supporting > Guardrails > Wrap-up

---

## Clarify

- **Product in scope**: An in-IDE AI assistant — inline completions + chat + agentic edits across the codebase. Not a standalone playground or a pure code-review tool.
- **Goal of measurement**: Is this a healthy product? Are users getting real productivity lift? Where do we invest next? I'll design metrics for that.
- **User**: Software engineers. I'll segment further inside.
- **Business model**: Paid per-seat SaaS, with a free or trial tier.

The reframe most candidates miss: the obvious metric — "lines of code generated" or "completion acceptance rate" — is a vanity metric. Engineers accept many bad completions out of inertia. The product can have a high acceptance rate and be making code *worse*. So measurement has to anchor on **outcomes the engineer cares about**, not on the immediate AI interaction.

---

## Company Goal + Product Goal

**Company goal**: Be the default AI surface inside every developer's workflow. Sticky enough that switching feels like switching laptops.

**Product goal**: Deliver measurable productivity lift on real work, without degrading code quality, with retention strong enough to defend per-seat pricing.

---

## Product Stage

**Late growth.** AI coding assistants are widely adopted but not universally — many engineers have tried one, fewer use one daily, fewer still pay. The fight is for paid daily use, not for awareness.

---

## User Segmentation

| Segment | What success looks like for them |
|---|---|
| **Senior engineers** | Faster on boilerplate; tab-complete on familiar patterns; agent for refactors and codebase navigation |
| **Mid-level engineers** | Big productivity lift; learning new APIs faster; reduced context-switching to docs |
| **Junior engineers** | Onboarding faster; doing work that previously needed senior help |
| **Non-engineers (PMs, designers, data analysts)** | Spreadsheet formulas, scripts, prototypes |

**Prioritize: Mid-level engineers.** Largest population, biggest productivity delta, strongest retention. Seniors retain on different value (codebase Q&A); juniors retain but pay less and need more guardrails.

---

## User Journey + Funnel Metrics

| Stage | What it captures | Metrics |
|---|---|---|
| **Acquisition** | Engineer discovers product | Trial signups; install rate |
| **Activation** | First useful completion | % of new users who accept ≥10 completions in first session; first agent task completed |
| **Habit** | Returns daily | DAU/WAU; days/week active |
| **Productivity** | Real work delivered with the product | Commits with AI-assist; PR cycle time delta; story points/week delta |
| **Retention** | Sticks past free trial | Trial-to-paid conversion; 90-day retention |

---

## Three-Bucket Framework

### Goal Metrics
Progress toward "engineer's productivity has measurably improved":
- **Time-to-first-PR-merged** for new users (proxy: do they get to real work faster?)
- **Engineering-time-saved estimate** (commit-level analysis: % of merged code authored or substantially edited by AI, weighted by perceived effort)
- **Trial-to-paid conversion**, **net revenue retention**

### Health Metrics
Adoption, depth, habit:
- **DAU / WAU / MAU** and DAU/MAU ratio (target: 60%+ for paid users — coding tools should be a daily habit or they don't survive)
- **Days/week active** distribution
- **Sessions per active day**
- **Completion acceptance rate** (track but don't worship — see guardrails)
- **Agent task completion rate** (% of agent-initiated tasks finished without abandonment)

### Performance / Quality Metrics
Responsiveness and quality:
- **Inline completion latency p50/p95** (under 200ms p95 or the feature is unusable)
- **Code-quality signal**: % of AI-assisted PRs that pass CI on first attempt; reviewer-approval rate delta vs non-assisted
- **Hallucination rate**: invented APIs, non-existent libraries, syntactically broken output
- **Codebase-grounding accuracy**: agent answers about "where is function X defined?" — % correct

---

## North Star Metric

**Active paying users who use the product on at least 4 working days per week.**

The 4-day-per-week floor is what separates "tried it" from "depends on it." Daily-active is a high bar but it's the right bar — coding assistants that aren't daily habits get cancelled at renewal.

This metric is robust against the common pitfalls:
- Doesn't reward shallow use (one completion accepted = nothing)
- Doesn't reward gaming (you can't fake 4 days of real engineering work)
- Ties revenue and habit together (paying *and* using)

---

## Supporting Metrics

1. **PR cycle time delta** (AI-assisted vs control cohort) — productivity proof
2. **Engineering-time-saved per active user per week** (the dollar story)
3. **Agent task completion rate** — the higher-autonomy unlock metric
4. **Repository coverage** — what % of the user's working repo has been indexed and successfully queried (deeper = stickier)
5. **Cross-feature usage** — % of users who use both completion and agent (more features = stickier and harder to switch from)

---

## Guardrail Metrics

The metrics that catch the product being unhealthy beneath good engagement:

- **Code quality regression**: bug-fix-to-feature ratio in AI-assisted code vs non-assisted; production incident rate by AI-assistance share
- **Reviewer churn**: are reviewers spending more time on AI-assisted PRs than before? (signal: AI is writing plausible-but-wrong code that wastes review cycles)
- **Hallucination rate**: invented APIs, fabricated function names — ship-blocker if rising
- **Security regression**: vulnerabilities introduced via AI-assisted code (static analysis on commits)
- **License risk**: AI-generated code matching open-source licenses with viral terms
- **Inline latency p95**: a regression here cascades into abandonment
- **Abandoned agent tasks**: % of agent tasks where the engineer canceled mid-run — signal that the agent is unreliable

---

## The Vanity Metric to Avoid

**Completion acceptance rate** is the metric every coding assistant team starts with and the one that misleads them. Engineers Tab-accept many bad completions and fix them after. High acceptance can hide low quality. Don't make it the North Star. Track it, but pair it with quality signals (CI pass rate, reviewer cycle time).

---

## Wrap-up

The product is healthy if engineers depend on it 4+ days a week, ship faster without shipping worse code, and pay their seat at renewal. North Star is active paying 4-day users. The trap to avoid: completion acceptance rate as the headline metric — it can climb while the product is making code worse. Pair it with PR cycle time and CI pass rate, and watch hallucination and security regression as ship-blockers. The agentic flow (codebase Q&A, multi-file edits) is the depth metric that separates a tool engineers tolerate from one they evangelize.
