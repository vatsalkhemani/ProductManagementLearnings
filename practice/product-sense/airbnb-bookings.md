# How would you increase Airbnb bookings?

## 1. Clarifying Questions

- **What kind of bookings?** Total bookings (volume) or bookings per user (frequency)? I will focus on nights booked per user per year -- growth from existing users, not just acquiring more.
- **Region?** Global, but I will focus on mature markets (US, Europe) where the user base is established but booking frequency has room to grow.
- **Platform?** Mobile and web both. Mobile is where browsing happens; web is where longer research and booking happens.
- **Timeline?** Near-term improvements (0-6 months), not a new product line.

---

## 2. Mission and Goal

Airbnb's mission is to create a world where anyone can belong anywhere. The goal here is to increase booking frequency among existing users -- turning occasional travelers into repeat bookers.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| Business travelers | Recurring trips, employer-driven | Already high intent, booking behavior driven by policies, not inspiration. Less room to grow. |
| High-intent leisure | Planning a trip, comparing options | Close to converting already. Marginal gains. |
| **Low-intent leisure** | **Browsing, dreaming, not committed** | **Chosen: largest base, most elastic demand. If we move these from browsing to booking, the upside is massive.** |

**Why low-intent leisure wins:** Most candidates default to high-intent users. But the bigger unlock is creating demand, not just capturing it. Low-intent users already have Airbnb installed and browse listings -- they just need a stronger pull to commit.

---

## 4. Pain Points

Walking through the low-intent user journey:

| Journey Stage | Pain Point |
|---|---|
| **Discover** | No trigger to start planning. Airbnb only surfaces when you already have a trip in mind. |
| **Evaluate** | Listings feel transactional -- photos and specs, no emotional pull. Hard to picture yourself there. |
| **Decide** | Fear of committing. "What if I find something better?" No urgency or social proof that tips the scale. |
| **Return** | Once a trip ends, Airbnb goes silent. No re-engagement with personalized content. |

---

## 5. Prioritize Pain Points

The **Discover** and **Evaluate** gaps are the biggest blockers. Low-intent users are not failing at checkout -- they never get far enough to reach it. The problem is upstream: Airbnb does not create the initial pull or the emotional connection that moves someone from "that looks nice" to "I want to go there."

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Host stories on listings** | Replace sterile descriptions with host narratives -- "Why I love hosting here," local tips, neighborhood character. Makes the listing feel like a destination, not a hotel room. | Depends on host participation. Quality will vary. Need curation. |
| 2 | **Guest content feed** | Curated guest photos and micro-reviews ("What surprised me about this stay"). Authentic social proof that creates emotional connection. | Cold start problem for newer listings. Need UGC moderation. |
| 3 | **Wishlist-powered re-engagement** | Personalized feed of updates on saved listings (price drops, new reviews, availability). Turns passive interest into an ongoing relationship. | Risk of notification fatigue if not tuned well. |
| 4 | **Inspiration-first browsing** | A "Discover" tab showing curated destinations based on past searches, trending among friends, seasonal picks. Triggers the trip idea before the user has one. | Competes with existing Explore features. Needs differentiation. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Guest content feed (winner)** -- leverages existing UGC, low build cost, high emotional pull | Inspiration-first browsing -- requires new surface and recommendation engine |
| **Low Impact** | Wishlist re-engagement -- useful retention loop but does not create new demand | Host stories -- high quality variance, hard to scale without curation tools |

**Picking guest content feed.** It directly addresses the Evaluate pain point (listings lack emotional pull), is buildable with existing UGC data, and creates social proof that tips low-intent browsers toward booking. Ship this first, then layer wishlist re-engagement as the retention loop.

---

## 8. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Booking conversion from browse (North Star)** | Users who book within 14 days of browsing guest content / Total users who viewed guest content | Whether the emotional pull translates to action |
| Browse-to-save rate | Listings saved after viewing guest content / Total guest content views | Early signal of interest lift |
| Nights booked per user per year | Total nights booked / Active users (trailing 12 months) | Overall goal metric |
| Listing engagement depth | Avg time on listing page (with vs without guest content) | Whether content is actually engaging |
| **Guardrails** | Host inquiry response time, booking cancellation rate, NPS | Ensure quality is not degrading as volume increases |

---

## 9. Risks and Launch Approach

**Risks:**
- **Content quality:** Guest photos and reviews vary. Bad UGC could hurt listings. Mitigation: curation layer with quality scoring.
- **Cold start:** New or low-traffic listings will not have guest content. Mitigation: start with top 20% of listings by traffic, expand as UGC accumulates.

**Launch approach:**
- A/B test on high-traffic listings in 2-3 mature markets (US, UK, France)
- 50/50 split: listings with guest content feed vs current format
- Run 4-6 weeks to capture at least one booking cycle
- Ship if booking conversion lifts significantly without cancellation rate increasing

---

## Wrap-Up

Goal: increase booking frequency among existing Airbnb users. Focused on low-intent leisure travelers -- the biggest unlock because you are creating demand, not just capturing it. Core pain point: listings lack emotional pull, so browsers never become bookers. Solution: curated guest content feed that adds authentic social proof. Key metric: booking conversion from browse within 14 days. Launch via A/B test on high-traffic listings in mature markets.
