# Guesstimates Framework

Quick-reference for estimation and market-sizing questions.

---

## The Structure

### 1. Clarifying Questions
Agree on scope before doing any math.
- Geography: US? Global? A specific city?
- Time period: Per day? Per year?
- Definition: What exactly counts? (e.g., "revenue" = gross or net?)
- Constraints: Physical limits, operating hours, capacity?

### 2. Choose Your Approach
Name it before you start calculating.
- **Top-Down**: Start from a large known number (population, total market), filter down through percentages and segments. Best for market sizing, "how many people do X" questions.
- **Bottom-Up**: Start from a single unit (one store, one user, one hour), then scale up. Best for physical constraints, capacity questions, revenue from operations.
- **Cross-check**: If time allows, do both. If they land in the same ballpark, you're solid. If they're 10x apart, one of your assumptions is wrong.

### 3. State the Top-Line Equation
Write out the high-level formula before breaking anything down.
- Example: "Revenue = Number of users x Transactions per user x Average transaction value"
- Example: "Flights per day = Number of runways x Flights per runway per hour x Operating hours"

### 4. Build the Estimation Tree
Break each component of the equation into sub-components. For each:
- **Label** what you are estimating
- **State the arithmetic**: multiplication, addition, subtraction between sub-components
- **Explain your logic**: Why this number? What is the reasoning?
- **State assumptions clearly**: Use common knowledge, round numbers, and explain where you are approximating

**Segmentation trick**: When a number feels too big to estimate directly, break it into segments. Age brackets, urban vs rural, weekday vs weekend, power users vs casual. Smaller buckets are easier to reason about, and it shows the interviewer structured thinking.

### 5. Calculate
Work through the math step by step. Keep it clean. Round generously.

### 6. Sanity Check
- Compare your answer to a known benchmark or intuitive sense
- If it feels off, identify which assumption is most likely wrong and adjust
- State your confidence level

---

## Useful Reference Numbers

Keep these in your back pocket for quick estimation:

| Reference | Approximate Value |
|---|---|
| US population | 330 million |
| World population | 8 billion |
| US households | 130 million |
| Average US household size | 2.5 people |
| US smartphone penetration | ~85% |
| Android : iPhone ratio (global) | ~10 : 1 |
| Android : iPhone ratio (US) | ~1 : 1 |
| US median household income | ~$75K |
| US GDP | ~$27 trillion |
| Global GDP | ~$105 trillion |
| US number of cars | ~280 million |
| Global internet users | ~5.5 billion |
| Average US life expectancy | ~78 years |
| Number of US restaurants | ~1 million |
| US college students | ~20 million |
| Hours in a year | ~8,760 |
| Working days in a year | ~250 |
| Seconds in a day | 86,400 |

---

## Worked Example: Pricing a Meal Delivery Service

*Note: This is a business model / unit economics estimation, not a pure "how many X" guesstimate. Same structure applies, but the sanity check is about whether the business works.*

**Question**: How would you price a meal delivery subscription in a mid-size city?

**Setup**:
- Apartments in target area: ~15K
- Delivery radius: ~130 blocks
- Meals served/day (capacity): ~90
- Cost per meal (food + delivery): ~$6.50
- Fundraising target: ~$70K/month operating budget

**Equation**: Revenue = Subscribers x Meals/month x Price per meal

**Estimation**:
- 15K apartments, ~30% awareness, ~10% trial = 450 trial users
- ~40% convert to regular = ~180 subscribers
- Avg 12 meals/month per subscriber
- Price per meal: $12-15 (need to cover $6.50 cost + margin)
- Monthly revenue: 180 x 12 x $13.50 = ~$29K

**Sanity check**: At $29K/month revenue vs $70K operating cost, this doesn't break even. Need either higher subscriber count (marketing push), higher price point, or lower delivery cost. This is a classic "unit economics don't work yet" scenario -- common in food delivery.

**Digital/tech margin benchmark**: ~13% is typical for delivery platforms.

---

## Common Mistakes to Avoid
- Jumping into math without stating the equation first
- Not clarifying scope (this changes your answer by 10x)
- Being too precise with fake numbers (round aggressively, it is an estimate)
- Forgetting the sanity check at the end
- Not explaining your reasoning out loud (the interviewer cares about your thinking, not the exact number)
