# Should Google enter the grocery market, and how?

## The answer in one breath

Yes, but not as a grocer: grocery is a roughly $1T a year US market that runs on 1 to 3% margins, and Google has no stores, no warehouses and no drivers, plus a scar from Google Express. What Google does have is the moment before the cart: deciding what to cook, building the list, and finding the best price, which is exactly where AI agents are about to take over shopping. My recommendation is an open grocery agent inside Gemini and AI Mode that plans a household's week, builds the basket across any grocer, and checks out with Google Wallet, earning a per-basket fee plus clearly labeled sponsored placements. The north star is weekly baskets checked out through the agent, and the real prize is that grocery is the hardest, most frequent test of agentic commerce: if Google wins it, it owns how the next generation of shopping starts.

---

## 1. Clarifying Questions

- **What does "enter" mean: become a retailer, or play a role in the market?** I will treat it as open and decide where on the chain Google belongs. That is the real question.
- **Geography?** US first. It has the highest online grocery spend, the most fragmented retailer landscape outside Walmart, and Google's Shopping data is deepest here.
- **Timeline?** A launch inside 12 months, a meaningful business in 3 years.
- **Goal for Google: revenue, users, or strategic defense?** I will assume strategic first: protect and extend commercial search as shopping moves to agents. Revenue matters, but grocery will never be a big profit line on its own.
- **Is Waymo in scope?** Yes, for one bold idea, not for the core plan.

---

## 2. Why Google, and Why Now

**Why now.** Three things changed at once:
- **Shopping is becoming a conversation.** AI Mode passed 1B monthly users this year. People already ask Google what to cook this week, and the answer ends in a recipe link and a separate trip to a grocery app.
- **Competitors are moving checkout into chat.** OpenAI signed Walmart for checkout inside ChatGPT in October 2025. If another company's agent plans dinner, the shopping query never reaches Google.
- **Agents can finally act.** Google showed agentic checkout in AI Mode at I/O 2025, launched its Universal Commerce Protocol for agent checkout with retailers in January 2026, and newer models like Gemini 4 Argon (October 2026) are built for long, multi-step tasks like a 30-item basket with substitutions.

**Why Google in particular.** Grocery's value chain has two halves: the decision half (plan, list, choose a store) and the physical half (pick, pack, deliver). Google is the strongest company on earth at the first half: Search intent, a Shopping Graph of tens of billions of product listings, Maps data on every store, Gemini for planning, and Wallet for payment. It is weak on the second half, so the answer to "how" falls out of the chain.

---

## 3. The Market

| Force | Read | Why |
|---|---|---|
| Rivalry | Brutal | Walmart holds roughly a quarter of US grocery. Kroger, Costco, Aldi, Amazon (Whole Foods, Fresh), H-E-B and regional chains fight for every basket. |
| Buyer power | High | Shoppers switch stores for a $5 difference and use 2 to 3 grocers a month. |
| Supplier power | Medium | CPG brands (P&G, PepsiCo, General Mills) need shelf and search visibility, and spend billions on retail media to get it. |
| Substitutes and entrants | High | Instacart, DoorDash, meal kits, restaurants. Anyone can build an app; nobody profitably builds warehouses and fleets. |

**What this says:** the physical side is a terrible business to enter. The profit sits with whoever controls demand: Instacart earns around $1B a year from ads alone, and Walmart Connect is a multi-billion dollar ad business.

---

## 4. Where on the Value Chain

| Stage | Who wins today | Google's edge |
|---|---|---|
| **Plan meals** | Pinterest, recipe sites, YouTube, habit | **Strong.** Gemini plus YouTube cooking content plus Search. |
| **Build the list** | Notes apps, memory, the fridge door | **Strong.** Gemini can turn "tacos Tuesday, kid lunches, we're out of coffee" into a list. |
| **Choose store and price** | Nobody well. Shoppers guess. | **Unique.** Shopping Graph prices plus Maps proximity across every grocer at once. |
| Pick and pack | Grocers, Instacart shoppers | None. Partner. |
| Deliver or pickup | Grocers, Instacart, DoorDash | None today. Waymo is the long-term wild card. |
| **Reorder and replenish** | Amazon Subscribe and Save | **Strong.** Gemini memory of what the household buys. |

**My call:** Google owns plan, list, choose and replenish. It partners for everything physical. It is the same logic as any aggregator entering a physical industry: own discovery, never own the hotel.

---

## 5. Who It Is For

| Segment | Description | Prioritization |
|---|---|---|
| Singles in dense cities | Small baskets, order from delivery apps on impulse | Served by DoorDash and Uber Eats. Low basket value. |
| **Busy families doing a weekly shop** | **Two working parents, kids, one big basket a week, $150 to $250, already order pickup or delivery** | **Chosen. Highest basket value, highest frequency, and the planning burden is the real pain, not the delivery.** |
| Budget-stretched households | SNAP users, price-first | Huge need, and price comparison helps them most. Phase 2, with EBT support. |

**Persona: Dana, 38, an ICU nurse in Columbus, Ohio.** Two kids, a husband on rotating shifts. Every Sunday at 9pm she sits on the couch with three apps open: Kroger for pickup, Aldi's site to check whether eggs are cheaper there, and a notes app with a half-finished list. Her 9-year-old just announced she is vegetarian now. Forty-five minutes later Dana places a $212 order, forgets the coffee, and on Wednesday realizes the chicken she planned Thursday around never made it into the cart.

**The need underneath:** relief from being the household's default brain. The groceries are not the hard part. Remembering everything, for everyone, every week, is.

---

## 6. Options

| # | Option | How it works | Verdict |
|---|---|---|---|
| 1 | **Become a grocer (buy or build)** | Acquire a chain or build dark stores, like Amazon with Whole Foods | No. Thin margins, huge capex, and every other grocer becomes an enemy instead of a partner. |
| 2 | **Open grocery agent (Gemini Groceries)** | Gemini plans the week, builds the basket at the best grocer or split across two, handles substitutions by rule, checks out with Wallet. Grocers fulfill. | **Pick.** Plays only to Google's strengths and makes every grocer a supplier of inventory. |
| 3 | **Grocery ads and price data for retailers** | Sell Google's shopping intent as retail media to grocers and CPG brands, plus a pricing intelligence product through Cloud | Good, and part of the pick's revenue, but not a consumer entry on its own. |
| 4 | **Wild card: the Overnight Restock** | Robotaxi demand collapses between midnight and 6am, so idle Waymo vehicles carry sealed grocery totes from partner stores to the curb or a home locker overnight. Gemini knows what you run out of, places the order at 10pm, and the coffee is on your porch before you wake up. | Not the pick for year one. Waymo is in 15 cities and the fleet's job is riders. But the economics are real: a car that earns nothing at 3am is the cheapest delivery vehicle in the world. **What I would ship first:** a single-grocer overnight pilot in Phoenix, where Waymo already delivered Uber Eats orders in 2024. |

---

## 7. Recommendation

**Enter as the agent, not the store.** Launch Gemini Groceries in AI Mode, the Gemini app and Android in 2027, in two metros with three anchor grocers. Kroger, Target and a regional chain like H-E-B are the natural partners: none wants Walmart or Amazon to own the AI shopping layer. Walmart is a channel partner, not an anchor: it already sells inside Gemini through Google's Universal Commerce Protocol (announced January 2026) and inside ChatGPT, but it runs its own shopping experience in each and won't let any one agent own the weekly plan.

**What v1 does, end to end:**
1. **Plan.** "Plan dinners for this week, one vegetarian, under $180 total." Gemini proposes five meals, pulling from YouTube recipes the family has watched.
2. **List.** It merges meals with staples it has learned the household rebuys, and asks one question: "Coffee is usually every 10 days, add it?"
3. **Choose.** It prices the basket across nearby partner grocers in real time and shows the trade: "$184 at Kroger pickup at 5pm, or $171 split with Target, one extra stop."
4. **Substitution rules, set once.** "Never swap the brand of peanut butter, any brand of canned tomatoes is fine." The user stays in control of the choices that matter to them.
5. **Check out** in one tap with Google Wallet. The grocer picks and fulfills.
6. **Replenish.** The list for next week starts itself.

**How it makes money:**
- **Per-basket fee from grocers**, around 1 to 2% of the basket, deliberately below what delivery marketplaces charge, because Google brings the demand and leaves fulfillment and the customer relationship with the grocer.
- **Sponsored placements**, clearly labeled and only inside choices the user left open ("any brand of pasta"). Never inside a rule the user set.
- **Subscription pull.** Advanced planning and multi-store optimization become a Google AI Pro benefit.

**The math, sized to be honest:** at 5M households by year 3, around 30 baskets a year at $150, that is about $22B of grocery flowing through the agent. A 1.5% fee plus about 2% in ad revenue is close to $800M a year. Small next to Search, and that is the point: the revenue is the receipt, not the reason. The reason is that the household that lets Gemini run its groceries will let it run every repeat purchase, and commercial queries are Search's profit pool.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **Weekly checked-out baskets (North Star)** | Baskets paid through the agent in a week | Proves the agent finishes the job, not just plans it |
| Plan to checkout rate | Baskets checked out / meal plans or lists started | Where the funnel leaks |
| Household 8-week retention | Households with 6+ baskets in their first 8 weeks / households with a first basket | Habit, the only thing that matters in grocery |
| Basket edit rate | Items the user changed / items the agent proposed | Agent quality. Should fall over time. |
| **Guardrails** | | |
| Substitution complaints | Orders with a complaint about a swap / orders | Trust in the agent's choices |
| Sponsored share of basket | Sponsored items / total items | Keeps ads from eating the agent's credibility. Cap it. |
| Grocer partner NPS | Quarterly survey of partner grocers | If grocers feel disintermediated, the supply side walks |

---

## 9. Risks

| Risk | Mitigation |
|---|---|
| **Antitrust.** Google was ruled a search monopolist in 2024. Routing commerce through its own agent invites a self-preferencing case. | Open by design: any grocer can join through a standard feed and the same fee, ranking by price, distance and the user's rules, with sponsored items always labeled. |
| **Grocers fear becoming a commodity**, as many did with Instacart. | Grocers keep the customer, the loyalty account and fulfillment. Google takes a smaller fee than any marketplace and shares demand data back. |
| **Trust in AI choices.** One wrong swap (gluten in a celiac kid's lunch) breaks a household. | Hard rules the user sets, allergen checks that block a swap, and every proposed basket reviewed before checkout in v1. |
| **Google's history of killing products** (Google Express). | Make it a Gemini capability, not a standalone app, so it lives as long as Gemini does. |

---

## 10. Launch Plan

- **Now (0 to 6 months):** list-building and price comparison in AI Mode for any grocer with a product feed. No checkout yet. Learn which plans turn into lists.
- **Next (6 to 12 months):** checkout with three anchor grocers in Columbus and Dallas. 10,000 waitlist households. Gate scale on basket edit rate and substitution complaints.
- **Later (12 to 36 months):** national with 20+ grocers, SNAP and EBT support, the Overnight Restock pilot in Phoenix, and the same agent extended to pharmacy and household goods.

---

## Wrap-Up

Google should enter grocery as the household's food agent, not as a grocer: own plan, list, choose and replenish, partner for everything physical, and earn a per-basket fee plus labeled sponsored placements. The persona is the parent who is the family's default brain, and the north star is weekly checked-out baskets. The revenue is modest; the prize is proving agentic commerce on the hardest, most frequent purchase there is.

---

## Likely follow-ups

- **"Why would Kroger give Google its customers?"** Because the alternative is Walmart and Amazon owning AI shopping. Kroger keeps fulfillment, loyalty and the customer account, and pays a smaller fee than a delivery marketplace for demand it would not otherwise see.
- **"Why not just buy Instacart?"** It adds a shopper workforce and a fee structure grocers already resent, and it would make every non-Instacart grocer a competitor. The agent works with Instacart as one fulfillment option instead.
- **"Isn't $800M a rounding error for Alphabet?"** Yes, as a P&L line. I would fund it as a defense of commercial search: if agents become where shopping starts, the agent that owns the weekly shop owns the highest-frequency commercial intent there is.

## Connect to my shipped work

The substitution rules come straight from Seller AI. When we shipped AI-generated quotes that did the whole job for sellers, adoption sat under 10%, because a quote was their negotiation and we had taken away their control. When sellers drove and the AI assisted, it reached 65%. A grocery agent that decides for a parent will hit the same wall, so v1 lets the household set the rules and the agent works inside them.
