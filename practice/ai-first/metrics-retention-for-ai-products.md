# Metrics: The Right Retention Metric for AI Products

## Question
What's the right way to measure retention for an AI product?

## Structure
Why AI Retention is Different > Three Retention Lenses > Building the Retention Stack > Worked Examples > Pitfalls > Wrap-up

---

## Why AI retention is different

Standard retention math (D1, D7, D30 active users; cohort curves) was built for products where engagement and habit map linearly to value. AI products break that mapping in two specific ways:

**1. The novelty problem.** Most AI products have a *honeymoon* curve. Users sign up, try the model, are wowed for a week, and don't come back. The D30 curve looks like a cliff. This isn't necessarily a product problem — it can be a use-case problem (the user tried it once for a thing it does, then had nothing else to do with it).

**2. Outcome-driven, not session-driven.** For a search engine, "session" is the unit. For an AI agent that books your travel once a year, the user is *retained* if they come back for next year's trip. Standard MAU measures call that "churned." Wrong.

So AI retention needs to be measured differently depending on what the product *is*. A coding assistant should be DAU-shaped. A travel agent should be event-shaped. A consumer chatbot is somewhere in between.

---

## Three Retention Lenses

Pick the right lens for the product, or compute all three and let the shape tell you which matters.

### Lens 1: Habit retention (session-based)

Used for: products meant to be a daily tool (coding assistants, email, Copilot in M365)

Metrics:
- DAU / WAU / MAU
- DAU/MAU ratio (target 50%+ for daily tools)
- Days/week active
- Sessions per active day
- Cohort curves at D1, D7, D30, D90

Health signal: curve plateaus rather than declines after D30.

### Lens 2: Task retention (event-based)

Used for: products meant to be invoked when a need arises (travel agent, contract reviewer, customer-service agent)

Metrics:
- Returning task rate at 30 / 60 / 90 days
- Average tasks per user per quarter
- Time between tasks (and whether it's compressing — good signal)
- Cross-task variety per user (depth)

Health signal: returning task rate grows over time as the product earns the habit on the second use.

### Lens 3: Trust retention (the AI-specific lens)

Used for: every AI product

Trust is harder to lose than to earn and slower to measure. Three proxies:

- **Days since last bad interaction** — distribution across user base. If a user had a hallucination or bad action 30 days ago, are they still around?
- **Override / correction rate over time** — declining means the user is trusting the output more
- **Recovery after a bad event** — when a user reports a bad output, do they keep using the product? At what rate?

Health signal: the override rate trends down per cohort; users who had a bad event come back at >70% of the no-event cohort.

---

## Building the Retention Stack

For most AI products, the right retention story is multiple metrics stacked:

1. **Daily / weekly active** — the headline (with the right cadence for the product)
2. **Cohort curves** — shape of decay
3. **Depth of use** — how many features, how many distinct tasks (depth correlates with retention)
4. **Trust signals** — override rate, recovery after bad events
5. **Quality-conditioned retention** — retention split by *whether the user had a good experience this week*

The fifth one is the AI-specific unlock. Group users by their experience quality (high-quality outputs vs degraded experience) and look at retention separately. This decouples *product retention* from *quality retention* and tells you where to invest.

---

## Worked Examples

### Example 1: M365 Copilot Chat (productivity tool)

- Lens: Habit retention primary; trust retention secondary
- North Star retention metric: **WAU with 2+ interactions per week**, by tenant
- Why: filters out the novelty user; isolates real-use behavior at the org level (since the customer is the org, not the seat)

### Example 2: An AI legal contract reviewer (B2B SaaS)

- Lens: Task retention primary; habit retention noisy
- North Star retention metric: **Contracts reviewed per active org per month**, with cohort decay
- Why: legal teams use it when contracts arrive, not on a schedule. Volume per month is the real health signal.

### Example 3: ChatGPT (consumer assistant)

- Lens: Habit retention primary, but volatile from novelty
- North Star retention metric: **D90 returning users with 3+ session days/month**
- Why: standard MAU is misleading because the honeymoon cliff is large. The D90 floor isolates the long-term audience.

### Example 4: An AI travel agent

- Lens: Task retention primary; habit retention misleads
- North Star retention metric: **% of users who book a second trip within 18 months**
- Why: travel is annual. D30 MAU is meaningless. The second-trip metric is the real loyalty signal.

### Example 5: An AI customer-service agent (enterprise, B2B)

- Lens: All three lenses
- North Star retention metric: **Net Revenue Retention** at the org level (the customer keeps and expands)
- Why: the org buys the seat. Retention is contract renewal + seat expansion. End-user behavior matters but rolls up to org NRR.

---

## Pitfalls

1. **Measuring DAU on an event-based product.** A travel agent doesn't need to be daily. Holding it to DAU forces the wrong roadmap.
2. **Ignoring the novelty cliff.** If you don't look past D30, every AI product looks like it's dying. Look at D90 and the plateau.
3. **Engagement ≠ retention.** A user who fights the model 20 times a day isn't a happy retained user.
4. **No quality-conditioned retention.** If you don't split retention by whether the user had a good week, you can't tell whether retention is a product problem or a quality problem.
5. **Survivorship bias on testimonials.** The users you talk to are the retained ones. Run cohort analysis on the lost ones to learn what broke.

---

## Wrap-up

AI retention has to be measured against the product's *natural use cadence*, not a generic DAU template. Three lenses — habit, task, trust — and you pick the right one per product (or compute all three and pick the truthful curve). The single AI-specific move worth knowing: **quality-conditioned retention.** Split retention by whether the user had a good experience this week, and you learn whether you have a product problem or a quality problem. Most teams skip this and end up debugging the wrong thing for months.

---

## Connect to my shipped work

The retention pattern from M365 Copilot mobile that validates the answer: custom-built agent retention sits at 31.2% (highest across all tiers in our inventory) because those agents are fit-to-task — task-cadence retention shows up cleanly when the agent has a real job. Mobile actives ran +15.2% WoW in April, but I track quality-conditioned retention against eval scorecard movement to know whether growth is novelty or value. The three lenses (habit / task / trust) in this answer is how I think about the M365 mobile scorecard week to week. See [microsoft-pm-m365/metrics.md](../../../experience/projects/microsoft-pm-m365/metrics.md) and [microsoft-pm-m365/agents-on-mobile.md](../../../experience/projects/microsoft-pm-m365/agents-on-mobile.md).
