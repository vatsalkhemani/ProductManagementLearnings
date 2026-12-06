# Strategy: How to Price an AI Feature

## Question
How would you price an AI feature?

## Structure
Frame > Pricing Models > Decision Criteria > Worked Examples > Pricing Anti-Patterns > Wrap-up

---

## Frame

AI features have a property no traditional feature has: **the marginal cost per use is real and non-trivial.** A normal feature costs nothing to serve once built; an AI feature costs $0.01-$1.00+ per invocation in inference. This single fact is why AI pricing is harder than SaaS pricing and why most teams get it wrong.

The frame: pricing has to satisfy three constraints simultaneously.

- **Cover cost.** Inference + serving + overhead.
- **Reflect value.** What the user gets in dollar terms.
- **Encourage adoption.** Especially in the early phase, when habit formation matters more than per-user margin.

Pricing models are how you negotiate among these three.

---

## Pricing Models

### A. Bundled into a flat subscription

The feature comes with the plan the user already pays for. M365 Copilot ($30/user/month on top of M365) is roughly this — flat-fee add-on, unlimited use.

- **Pro**: Predictable revenue, simple sales motion, removes friction on use
- **Con**: Heavy users subsidize light users (and may not be profitable individually); cost exposure if usage grows faster than price increases

### B. Usage-based (per token, per call, per task)

User pays for what they consume. OpenAI API pricing is the canonical example.

- **Pro**: Margin scales with cost; honest signal of value
- **Con**: Adoption friction (users worry about the meter); harder to budget; misaligned with how enterprises buy

### C. Tiered with caps

Flat fee per tier; each tier has a usage cap; over-cap is metered or rate-limited. Most consumer AI products are here (ChatGPT Plus, Claude Pro).

- **Pro**: Predictability of A with the cost-control of B
- **Con**: Tier design is hard; users at the cap feel punished; tier boundaries become political

### D. Outcome-based

Pay per result delivered. Intercom's AI agent charges per successful resolution ($0.99/resolution for Fin). Cresta charges based on revenue lifted by AI coaching.

- **Pro**: Value-aligned; defensible against "is it worth it"
- **Con**: Hard to define "outcome"; risk-bearing for the vendor; works only when value is measurable

### E. Free-with-upgrade (freemium AI)

Limited free tier, paid for full access. Most consumer AI products use this for top-of-funnel.

- **Pro**: Adoption flywheel; free users help train and test
- **Con**: Free tier cost is real; conversion math has to work

---

## Decision Criteria

Six questions to answer:

### 1. Is the buyer the same as the user?

- B2C: usually the same → simpler pricing, freemium often wins
- B2B: different (buyer is IT or a CFO, user is an employee) → flat per-seat or per-org is what gets approved

### 2. Is value measurable per-use?

- Yes (per-resolution, per-document, per-meeting) → outcome or usage-based becomes viable
- No (general assistant, "ask anything") → flat subscription is the only honest answer

### 3. What's the cost-per-use, and how predictable is it?

- Low and predictable (< $0.10) → flat or freemium absorbs it
- High and variable ($1-10) → tier with caps, or outcome-based
- Very high (> $10, e.g., long agent runs) → outcome or per-task, plus volume contracts

### 4. What's the elasticity of use against price?

- High elasticity (consumer products, exploratory use) → flat removes friction; meters kill adoption
- Low elasticity (mission-critical workflow, regulated industry) → usage-based or per-seat both work

### 5. What's the competitive baseline?

- Free competitor (consumer chat) → freemium is necessary; paid tier has to deliver meaningfully more
- Premium enterprise market → priced anchored to value (often 10-30% of the work hour it replaces)

### 6. What stage is the product in?

- Early (acquisition matters more than margin) → flat or freemium, eat the margin loss to build habit
- Scale (margin matters more than acquisition) → tier with caps, push heavy users to higher tiers
- Mature → can sustain outcome-based or premium per-seat

---

## Worked Examples

### Example 1: A consumer AI chat product (ChatGPT-like)

- Buyer = user (B2C)
- Value not per-use measurable
- Cost-per-use moderate
- Free competition exists
- **Pricing**: Freemium with a paid tier (~$20/mo). Cap on advanced models in free tier; unlimited on paid. Power users may hit a soft daily cap on the very-newest model.

### Example 2: An enterprise AI customer-support agent (Fin / Decagon-like)

- Buyer = company; user = employee or customer
- Value measurable per resolution
- Cost-per-use variable
- Outcome is well-defined
- **Pricing**: Outcome-based, ~$0.99 per successful resolution, with floor and ceiling. Sales motion is "we save you N tickets a month at X cost; agree on the rate."

### Example 3: An AI feature inside an existing SaaS (e.g., Notion AI)

- Buyer = the SaaS subscriber (already paying)
- Value per-use moderate
- Cost-per-use low
- Adoption is the goal (turn it from "tried once" to "habit")
- **Pricing**: $10/seat/month add-on, with a generous in-plan allowance. Avoid metering visible to the user; meter on the back-end.

### Example 4: An AI coding assistant (Cursor / Copilot-like)

- Buyer = developer (B2C) or company (B2B); both common
- Value high per-use (saves expensive hours)
- Cost-per-use moderate
- High adoption in early phase
- **Pricing**: Flat per-seat ($10-20/mo individual; $30-50/seat business with admin features). No metering visible; backend rate limits on the heaviest models.

### Example 5: A long-running AI agent that does $100-1,000 of work per run

- Buyer = business
- Value clearly per-run
- Cost-per-use high
- **Pricing**: Per-task, with optional volume contracts. Likely outcome-linked SLA for high-stakes customers.

---

## Pricing Anti-Patterns

What gets you a no-hire:

1. **"Charge per token."** Users hate visible meters. Almost no successful AI consumer product uses raw token pricing.
2. **"$20/month, unlimited."** Heavy users will bleed you. Always design at least a back-end rate limit, even if the front-end says unlimited.
3. **Pricing AI features the same as non-AI features.** A flat $5/mo feature add-on may not cover inference cost. Run the math.
4. **No free tier in a competitive consumer space.** You'll lose top-of-funnel to whoever does have one.
5. **Pricing without a thesis on what the user is willing to pay.** "I'll match competitor pricing" is not a thesis. The seniority signal is having a price *anchor*: the hour you replace, the headcount you defer, the revenue you lift.

---

## Wrap-up

The pricing question is really three questions: how do I cover cost, how do I reflect value, and how do I avoid killing adoption? The answer depends on whether buyer = user, whether value is measurable per-use, and where the product is in its lifecycle. Default for consumer AI: **freemium with a paid tier and a hidden back-end limit.** Default for enterprise AI: **per-seat flat with an in-plan allowance**, or **outcome-based if the unit of work is well-defined and high-value.** Avoid raw usage pricing in user-facing products; the cognitive cost of the meter beats the margin gain. The interview signal is naming the *unit of value* you're pricing against — saved hours, resolved tickets, drafted documents — not just citing a model.

---

## Connect to my shipped work

M365 Copilot is the textbook enterprise AI add-on case: $30/seat/month on top of E3/E5 base subscriptions, per-seat flat with effective in-plan allowance via tenant-level rate limits. The pricing was deliberately separated from the base SKU rather than absorbed — buyers self-select for value, the cost story is transparent to procurement, and the upgrade motion is clean. Seat-based also matches how enterprises buy software. The Enterprise Commerce work I did on the underlying deal authoring + quote automation infrastructure (see [microsoft-pm-ec/seller-ai-assistant.md](../../../experience/projects/microsoft-pm-ec/seller-ai-assistant.md)) is the supply-side machinery that makes pricing changes like the Copilot add-on shippable at scale.
