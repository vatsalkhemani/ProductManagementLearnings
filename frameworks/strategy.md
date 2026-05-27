# Strategy Framework

Quick-reference for strategy questions. Five sub-types, each with its own structure. Identify the sub-type first, then follow the relevant flow.

For analytical lenses (Porter's, 5C, 4P, SWOT, etc.), see [strategy-toolbox.md](../reference/strategy-toolbox.md).

---

## High-Level Mental Model (applies to all sub-types)

1. **Company**: Mission, investments, strengths, current goal
2. **Ecosystem**: Users, trends, competition, opportunities
3. **Execution**: Narrative, roadmap, what to start today, risks

Every strategy answer should touch all three. If you skip Company, your answer is disconnected from the business. If you skip Ecosystem, you're building in a vacuum. If you skip Execution, you're a consultant with no plan.

---

## Sub-Type 1: Market Entry

*"Should Company X enter Market Y?"*

### Structure
1. **Clarify**: Which market exactly? Geography? Timeline? Budget constraints?
2. **Company**: Mission, vision, current strengths, existing products. Why would they even consider this?
3. **Goal**: Revenue diversification, user growth, strategic positioning, defensive move?
4. **Market Analysis**

   **External:**
   - Competition: Who is there? How strong? What is their moat?
   - Partnerships: Potential allies or distribution channels?
   - Regulation: Legal barriers, compliance requirements?

   **Internal:**
   - Customers: Who are the target users? What are their needs?
   - Product: What would we build? Build vs. buy vs. partner?
   - Monetization: How does this make money?

   Use **Porter's 5 Forces** or **5C** to structure this (see toolbox).

5. **Value Chain Analysis**: Map the customer journey in this market. Where does the company have a natural edge? Don't try to own the whole chain -- find the stage where your strengths create unfair advantage.

   Example: Facebook evaluating travel. Journey = Discovery > Book > Fly > Stay. Facebook has an edge in Discovery + Book (social graph, ads, reviews) but not Fly/Stay (physical operations). Enter as an aggregator for discovery, not a full-stack travel company.

6. **Recommendation**: Enter or not? If yes, how? (Build/buy/partner, phase 1/phase 2.) If no, what would need to change?

---

## Sub-Type 2: Growth

*"How would you grow Product X?"*

### Structure
1. **Clarify**: Which metric defines growth? Users, revenue, engagement? Geography? Timeline?
2. **Vision / Goal**: Where is the product today vs. where it wants to be?
3. **Landscape / Competition**: Who else is competing for the same growth? What are they doing?
4. **Growth Levers** (use the Ansoff Matrix):

   |  | Existing Product | New Product |
   |---|---|---|
   | **Existing Market** | Market Penetration | Product Development |
   | **New Market** | Market Expansion | Diversification |

   - **Market Penetration**: Increase usage among current users (engagement, retention, monetization)
   - **Market Expansion**: Enter new geographies, demographics, or platforms
   - **Product Development**: Build new features or adjacent products for current users
   - **Diversification**: New products for new markets (highest risk)

5. **Prioritization**: Phase the levers. What first? What later? Why? Use impact vs. effort.
6. **Risks**: Cannibalization, brand dilution, execution complexity, competitor response

---

## Sub-Type 3: Go-To-Market (GTM)

*"How would you launch Product X?"*

### Structure
1. **Clarify**: New product or new feature? B2B or B2C? Geography? Budget?
2. **Goal**: Awareness? Adoption? Revenue target? User acquisition number?
3. **Target Segment**: Who is the ideal early adopter? Why them first? The answer is usually: most pain + easiest to reach + most likely to spread the word.
4. **How to Reach Them**: Distribution channels, marketing mix, partnerships, virality. Think about where these users already are, not where you wish they were.
5. **Competitors**: Who else is solving this? How do we differentiate in the first impression?
6. **How to Convince and Retain**:
   - Convince: Value proposition, messaging, pricing, trials/freemium
   - Retain: Onboarding, engagement loops, switching costs, community
7. **Launch Approach**: Big bang vs. limited rollout. Beta with target segment first, then expand? Phased by geography?

---

## Sub-Type 4: Pricing

*"How would you price Product X?"*

### Structure
1. **Clarify**: New product or repricing? B2B or B2C? What is the current model?
2. **Value Delivered**: What problem does it solve? How much is that worth to the user? Anchor pricing to value, not cost.
3. **Target Segment**: Who is paying? What is their willingness to pay? Price sensitivity?
4. **Competitors**: What do alternatives cost? Free options available?
5. **Pricing Strategy Options**:
   - **Skimming**: Launch high, lower over time (works for novel/premium products with low competition)
   - **Penetration**: Launch low to grab market share, raise later (works in competitive markets with network effects)
   - **Premium**: Price high, stay high (luxury/status positioning, or when product is clearly best-in-class)
   - **Bundled**: Package with other products for perceived value (works when you have a product ecosystem)
   - **Freemium**: Free base tier, paid upgrades (works for products with viral potential or network effects)
   - **Usage-based**: Pay for what you use (works for infra, APIs, tools with variable consumption)

6. **Recommendation**: Which strategy and why? Tie back to goal, segment, and competitive landscape. Name the price point if you can justify it.

---

## Sub-Type 5: Acquisition

*"Should Company X acquire Company Y?"*

### Structure
1. **Clarify**: What is the strategic context? Is this offensive (entering a new market) or defensive (neutralizing a competitor)?
2. **Company Value**:
   - What is the target's growth trajectory?
   - What is the competitive threat if we don't acquire? Would a competitor buy them instead?
   - What market, technology, or talent do we gain access to?
3. **Fit and Cost**:
   - Integration complexity? (Culture, tech stack, org structure)
   - Acquisition price vs. cost to build it ourselves?
   - Ongoing operational cost?
4. **Strategic Impact**:
   - Does this strengthen our moat?
   - Network effects: does adding their users/data make our product better?
   - Customer overlap vs. expansion: are we buying existing customers or new ones?
5. **Recommendation**: Acquire, build internally, partner, or pass? If acquire, what are the integration priorities?

---

## MVP Design Flow

When a strategy question asks "how would you build this":

1. **Concept**: What is the core value proposition? One sentence.
2. **Platform**: Where does it live? (mobile, web, API, hardware)
3. **Function**: What does it do at the most basic level?
4. **Feature**: What specific features enable the function? Minimum set only.
5. **Measure**: How do you know it's working? (metrics)
6. **Iterate**: What do you learn and change?

### Roadmap Template

For any "lay out a roadmap" question:

- **Vision**: Where are we going? (1 sentence)
- **Goals**: What measurable outcomes define success?
- **Themes**: 3-4 strategic bets that organize the work
- **Phases**: Now (0-3 months) / Next (3-12 months) / Later (12+ months)

---

## Quick Checklists

### Market/Impact Factors to Consider
- Seasonality (holiday patterns, school year, weather)
- Regulatory environment (new laws, compliance)
- Our current position (leader, challenger, new entrant)
- Geographic reach (where can we actually operate)
- Red flags (signals the market is turning against us)

### Stakeholder Prioritization
- Who are the key stakeholders? (customers, partners, internal teams, regulators)
- What does each stakeholder care about?
- Where do their goals conflict?

---

## Marketplace cold start — memorize the trio

For any chicken-and-egg or two-sided platform question, drop the matching example:

- **Tinder threw college parties to seed both sides at once.** Localized density problem solved by a localized event.
- **Uber subsidized drivers so supply existed before demand could complain.** Subsidize the harder side.
- **Airbnb scraped Craigslist to bootstrap supply.** Tap an existing pool, then pull it onto your platform with a better experience.

The pattern behind all three: **pick one side, subsidize or import it, until the other side has a reason to show up.** Two-sided launches never start two-sided.

**Multi-homing kills lock-in.** When users can be on Uber and Lyft simultaneously, you don't win on switching costs. You win on density (always cheaper / faster) or experience (Uber Eats integration, ride memory). Say this out loud in any marketplace question.

---

## AI overlay

When a strategy question turns AI-flavored, layer in the moves from [ai-pm-craft.md](ai-pm-craft.md):
- For market entry: ask whether AI is a feature, a moat, or a delivery mechanism for the same product. Different answer depending.
- For pricing: anchor to value (not cost) and consider usage-based, given variable inference cost. Foundation-model pricing trends down ~10x every 18 months — don't price as if today's cost is permanent.
- For build-vs-buy on a foundation model: cost vs control vs data leverage. Build only when you have proprietary data or fine-tuning advantage no third party can replicate.
- For competitive response: assume a competitor's AI quality will reach parity in 12-18 months. Your moat has to be the distribution, the data, or the workflow integration — not the model.
