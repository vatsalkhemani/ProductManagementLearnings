# How would you measure success for Google Maps?

## The answer in one breath

Google Maps does two jobs for 2B+ people: it gets you somewhere, and it helps you decide where to go. So success is real-world outcomes, not time in the app. My north star is **trips completed with Maps per user per week**: arrivals where Maps either chose the place, got you there, or both. Three inputs feed it (navigation people trust, local discovery that turns into visits, and the live data that makes both work), with guardrails on safety, privacy, and fake listings. The practitioner detail: you can't A/B test routing the normal way, because sending everyone down the same shortcut creates the traffic jam you were avoiding.

---

## 1. Clarifying Questions

- **Which part of Maps?** The whole consumer app on phone, plus in-car (Android Auto, CarPlay, and cars with Google built-in). I'll set aside the Maps Platform APIs that developers pay for, since that's a B2B business with its own metrics.
- **Which goal: users or business?** Both, but Maps makes money mostly through local ads and promoted pins, which only work if people trust Maps to pick places. So user value comes first and the business follows.
- **Stage?** Mature for driving navigation in most markets. Still growing for local discovery, transit, and AI-powered features (Gemini in Maps, Immersive View).

---

## 2. Goal

**Google's mission** is to organize the world's information. Maps organizes the physical world: 250M+ places, live traffic, Street View, transit schedules.

**Product goal:** Help people get around and decide where to go, in the real world, with confidence.

**Why Maps matters to Google beyond itself:**
- It's the backbone of **local search**. "Coffee near me" on Google Search is a Maps answer.
- Its live traffic comes from its own users. The more people navigate with Maps, the better the data, the better Maps gets. That loop is the moat over Apple Maps and Waze-alone.
- It's how Google earns from offline commerce: a restaurant pays for an ad because Maps sends people through its door.

---

## 3. Segments

| Segment | What success means for them |
|---|---|
| **Daily commuters** | An accurate ETA and a heads-up about delays on a route they already know |
| **Navigators to new places** | Getting there without a wrong turn, parking included |
| **Local explorers** | Finding a good place to eat, shop, or visit, and actually going |
| **Travelers** | Planning a day in a city they don't know: transit, walking, saved lists |
| **Businesses** | Being found, getting visits, managing a Business Profile |
| **Contributors (Local Guides)** | Their reviews and photos being seen and useful |

I'd steer by **navigators and explorers** together, since they map to the two jobs. Commuters are the biggest group by volume, but they're also the most likely to drive a known route without opening navigation at all.

---

## 4. North Star

**Trips completed with Maps per user per week**

Formula: (navigation sessions that arrive at the destination + place visits that followed a Maps search or place view within 24 hours) / weekly active users, with each trip counted once

Notes on the definition:
- **Arrived**, not started. A navigation start that ends with someone closing the app 2 minutes in may be a failure.
- **Place visits** are only measurable for users who've opted in to location history, so I'd use that panel to estimate the rate and apply it carefully, never pretending it covers everyone.
- **Per user per week**, so the number moves when Maps becomes more useful, not just when it gets more users.

**Why not the obvious ones:**

| Candidate | Problem |
|---|---|
| DAU / time in app | Time in Maps is not value. A confusing search that takes 4 minutes looks like engagement. |
| Navigation starts | Counts trips that failed or were abandoned. Misses discovery entirely. |
| Searches | A search that ends in nothing counts the same as one that ends in dinner. |

---

## 5. Inputs

| Input | Formula | Lever |
|---|---|---|
| **1. Navigation people trust: ETA accuracy** | Share of arrivals within ±10% of the ETA shown at start | Routing, traffic models. People keep navigating with an app whose ETA they believe. |
| **2. Discovery that turns into visits** | Place views followed by directions, a call, a booking, or a visit / place views | Search ranking, reviews, photos, Gemini answers ("good quiet cafe to work from") |
| **3. Freshness of the world** | Share of places with hours, status, and details confirmed in the last 90 days; share of road closures reflected within 15 minutes | Contributor tools, business owners, data from navigating users |

These cover the two jobs plus the data that powers both. If freshness slips, both trust and discovery slip later. Freshness is the leading indicator for the whole product.

---

## 6. Guardrails

| Guardrail | Why |
|---|---|
| **Driving safety** | Interactions per minute while driving, and reports of routes through unsafe roads (closed roads, unpaved shortcuts). Maps must never win by distracting drivers. |
| **Fake or spam listings and reviews** | Share of places reported or removed as fake. One fake locksmith listing is a real-world harm. |
| **Ad trust** | Promoted pin click-through vs organic, and "not relevant" feedback. Ads must not push out the right answer. |
| **Privacy** | Location history opt-out rate. If tracking feels creepy, the data loop breaks. |
| **Battery and data use** | Navigation battery drain per hour, especially on low-end Android in India and Indonesia. |
| **Neighborhood impact** | Rerouted traffic through residential streets. A routing win for drivers can be a real cost to a neighborhood. |

---

## 7. The practitioner detail: testing routing is not a normal A/B test

If I test a new routing model by giving it to 50% of users, those users might all be sent down the same faster side street. That side street then gets congested, which slows down both groups. The two groups aren't independent, so the test result is wrong.

What I'd do instead:
- **Randomize by region and time** for routing changes: whole cities or zones get the new model for set periods, switching back and forth, so traffic effects stay inside a group.
- **Use simulation first:** replay real traffic data through the new routing to estimate congestion before any live test.
- Keep normal user-level A/B tests for UI changes, like a new search results card, where one user's choice doesn't affect another's.

---

## 8. Bold angle: measure decisions, not just directions

AI is changing what people ask Maps. With Gemini in Maps, people can ask "where can I take my parents for dinner that's quiet, has parking, and is open after 9?" That's a decision, not a search.

So I'd add a forward-looking measure: **decision share**, meaning the share of a user's real-world visits to new places where Maps was part of the choice (a search, a saved list, a Gemini answer, or a recommendation before the visit). It's measured on the opted-in location panel.

Why it matters: the long-term threat to Maps isn't another navigation app. It's people asking ChatGPT, TikTok, or Instagram where to go and only using Maps for the last step. If decision share falls while navigation holds steady, Maps is turning into a utility that gets people places other apps chose, and the local ads business goes with it. That trend would show up in this metric years before it shows up in revenue.

---

## 9. Wrap-Up

North star: trips completed with Maps per user per week, which counts both jobs: getting there and deciding where. Inputs: ETA accuracy, discovery that turns into visits, and data freshness. Guardrails on safety, fake listings, ad trust, privacy, battery, and neighborhood impact. Routing changes get tested by region and time, not user-level splits. And I'd watch decision share, because the real competition for Maps is whoever decides where people go.

---

## Likely follow-ups

- **"How do you measure arrivals for people who turn off location history?"** For navigation, arrival is measured inside the session, so it covers everyone. For place visits I use the opted-in panel to estimate rates and correct for the panel being different from the average user, and I report it as an estimate.
- **"Commuters often don't navigate. Are they a failure?"** No. For them the value is a delay alert or a quick ETA check. I'd count a commute-time ETA check followed by the user arriving at work as a trip with Maps' help, even without turn-by-turn.
- **"What would you cut if the team could only work on one input?"** Freshness. Wrong hours or a closed road cost trust immediately, and trust is what keeps people navigating, which feeds the traffic data everything else depends on.
