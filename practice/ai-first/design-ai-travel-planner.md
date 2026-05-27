# Product Design: Design an AI Travel Planner

## Question
Design an AI travel planner.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Failure Modes > Metrics > Risks > Launch

---

## Clarify

- **Scope**: Leisure travel, not business travel. Business has different buyer (T&E policy), different planner (executive assistant or TripActions), different success metric.
- **Geography**: Global, but launch in the US for the first version. Currency, taxes, and visa logic are simpler here.
- **What "planner" means**: I'll define this as end-to-end — from "I want to go somewhere" to a booked, day-by-day itinerary. Not a chatbot that returns Google links.
- **Business model**: Take rate on bookings (hotels, activities, restaurants) plus an optional premium tier for power planners.

The interesting reframe: most travel "planners" are search engines with a wrapper. The AI unlock is **planning under constraints** — budget, dates, kids in tow, dietary needs, accessibility, mileage status — held coherently across hundreds of micro-decisions. Humans burn out doing this in 40 browser tabs. The AI is patient.

---

## Mission and Goal

**Mission**: Make planning a trip feel like having a friend who travels for a living.

**Product goal**: From "I want to go somewhere warm in March" to a booked itinerary in under 30 minutes, with the user feeling like every choice was theirs.

**Business goal**: Capture a take rate across bookings; build a defensible position by owning the planning surface, not the inventory.

---

## User Segments

| Segment | What planning looks like for them |
|---|---|
| **Couples** | Mid-budget, 1-2 trips/year, decision fatigue is the main enemy |
| **Families with kids** | Hard constraints (kid-friendly, naps, food), high stakes if it goes wrong |
| **Solo travelers / digital nomads** | Long stays, flexible dates, want safety + community |
| **Group / friends trips** | Coordination cost dominates; planning is everyone's least favorite chore |

**Prioritize: Families with kids.** Hardest constraints to hold mentally, highest willingness to pay for "make this not stressful," strong word of mouth among parents.

---

## Pain Points (Families)

1. **The constraint juggle.** Two kids' nap schedules, one kid's nut allergy, dad's bad back, hotel needs a pool, no flights before 8am. Holding all of this in 40 tabs.
2. **The reviews paradox.** Hotel A has 4.5 stars from 2,000 reviews. Are they relevant to a family with toddlers? Unknown.
3. **Sequencing.** What order to do things in, transit time between, where to eat near where you'll be. Almost no tool does this.
4. **Budget reality.** People search aspirationally; budget gets exceeded after booking. Hidden fees, resort fees, currency surprises.
5. **The "what if we got there and..." dread.** New parents especially worry about edge cases.

**Top two:** the constraint juggle and review-relevance. Sequencing is third. Budget surfaces inside the planning loop.

---

## Solution Design

### Three primitives

**1. Constraint canvas.** The user enters dates, budget, who's coming (with kid ages, dietary, accessibility), and 3-5 "must-haves" and "no-gos" in plain language. The AI restates the constraints in structured form for confirmation. **This is the contract.** Every recommendation is checked against it.

**2. Itinerary generation with reasoning.** Three end-to-end itinerary options, not 100 hotel options. Each has:
- Day-by-day plan with transit times computed
- Total budget rollup including taxes and resort fees
- The 2-3 tradeoffs ("Option A has the better hotel but a 45-min drive to the beach")
- Constraint check (✓ pool, ✓ near nut-free restaurants, ✓ no early flights)

**3. Live booking with watch + drop.** User picks an option, edits in chat ("swap dinner Tuesday for somewhere quieter"), confirms. Product books in one flow across providers. Watches prices and surfaces drops for the trip dates the user is considering.

### Three differentiators

1. **Review synthesis filtered by user segment.** "Reviews from families with kids under 5" — pulled from review corpus, summarized in context. The user reads three paragraphs, not 200 reviews.
2. **The "what if" assistant.** During the trip, the user can ask "the kid is sick, can we cancel today's activity?" The product handles refunds, alternative bookings, hotel notification.
3. **Visa / passport / vaccine checks woven into the plan.** Surfaced before the booking step, not as a footnote at the end.

---

## AI-Specific Failure Modes

| Failure mode | Why it matters here | Mitigation |
|---|---|---|
| **Hallucinated availability or pricing** | Booking-stage failure destroys trust | All bookings hit real provider APIs; AI never invents inventory; prices re-fetched at confirmation |
| **Outdated info** (visa rules, hotel renovations, restaurant closures) | High-stakes mistakes at point of travel | Freshness signal on every fact; recent-data RAG; user-flagged corrections feed back |
| **Wrong constraint interpretation** | "Kid-friendly" misread as "has a kids' menu" when user meant "stroller-accessible" | Constraint canvas + restate; ambiguous constraints elicit a clarifying question |
| **Hidden fees in budget rollup** | Resort fees, taxes, foreign transaction — model misses, user blames product | Fee schema explicit; rollup itemized; "total to your card" headline number |
| **Affiliate bias** | Model preferentially recommends partners with higher commission | Independent ranking signal; commission visible to user on hover; periodic third-party audits |

---

## Success Metrics

**North Star**: Booked trips per user per year (validated bookings via partner reconciliation).

Engagement-only metrics (planning sessions, time-in-app) reward shallow use. The product needs to *complete trips*, or it's a search engine.

**Supporting metrics**:
- % of planning sessions that end in a booking
- Edits per itinerary (signal: are we getting close on the first pass?)
- Average constraint count per plan (depth of personalization)
- Repeat-plan rate within 12 months
- NPS post-trip (separate survey from booking)

**Quality / guardrails**:
- Constraint compliance rate (every recommended item meets every must-have)
- Budget accuracy (booked total within 5% of quoted total)
- Provider booking success rate (no failed bookings due to stale inventory)
- Hallucinated-fact rate on travel info (visa, restaurant hours, transit)
- "What if" support resolution rate during active trips

---

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Stale data causes a real-trip failure (visa wrong, hotel closed) | Freshness-tiered RAG; flagged uncertainty surfaces to user; partnerships with authoritative sources |
| User blames product when a hotel underdelivers | Clear "your decision" framing on each pick; review filter shows we surfaced concerns |
| Partner ecosystem fights back (booking platforms, OTAs) | Multi-partner; own the planning surface, not inventory; sell partners on incremental customers |
| Hallucinated information lands on social media | Source-cited recommendations; "report inaccuracy" one-tap; rapid correction pipeline |
| Liability when a trip goes wrong | Clear T&Cs; product is a planning tool; bookings flow through licensed partners |

---

## Launch Approach

1. **Phase 1 — US domestic family trips, 5,000 design-partner families, no take rate yet.** Validate the constraint canvas + itinerary quality. Heavy ops team handles "what if" cases manually to learn the patterns.
2. **Phase 2 — International (1-2 popular family destinations: Mexico, Caribbean). Take rate live.** Partner integrations with major hotel chains and activity providers.
3. **Phase 3 — Adjacent segments (couples, then groups). Premium tier ($99/yr) for unlimited "what if" support and price-watch.**

---

## Wrap-up

The travel question rewards specificity. Most candidates design a chatbot wrapped around Google flights. I'd design around the *constraint juggle* — capture once, recheck on every recommendation, restate in plain English, book through real APIs to kill hallucinated availability. Families first because their constraints are hardest. North Star is booked trips, not sessions. The moat is review synthesis filtered by user segment and the during-trip "what if" support — both are things a 40-tab planning workflow simply cannot do.
