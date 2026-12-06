# Design a Product for People Moving Cities

---

## 1. Clarifying Questions

1. **Who is the user?** Are we focusing on a specific demographic (students, professionals, families), or all people who move cities?
2. **What geography?** Are we designing for within a single country (e.g., the US) or international moves as well?
3. **Is there an existing company context?** Are we building this as a standalone product, or as a feature within an existing platform (e.g., Google, Zillow, Airbnb)?
4. **What phase of the move?** Are we solving for pre-move planning, the move itself, or post-move settling in?
5. **What does success look like?** Are we optimizing for reducing stress, saving money, or accelerating how quickly someone feels "at home"?

I will assume: standalone product, US-focused, all phases of the move, and the goal is to reduce the time it takes to feel settled. I will focus on young professionals (22-35) as the primary user.

---

## 2. Mission and Goal

**Company mission:** Help people feel at home in a new city, faster.

**Product goal:** Reduce the emotional and logistical friction of moving cities -- from finding a neighborhood to making your first friends -- so that movers feel settled in weeks, not months.

---

## 3. User Segments

| # | Segment | Age | Frequency of Moves | Pain Intensity | Digital Comfort | Priority |
|---|---------|-----|-------------------|----------------|-----------------|----------|
| 1 | **Young professionals** | 22-35 | High (new jobs, grad school, relationships) | Very high -- leaving entire social networks behind | Very high | **Primary** |
| 2 | Families with kids | 30-45 | Medium | High -- schools, routines, dual logistics | Medium | Secondary |
| 3 | Retirees/downsizers | 55+ | Low | Medium -- less time pressure, more resources | Lower | Deprioritized |
| 4 | International transplants | All ages | Low-Medium | Very high -- but adds visa/cultural complexity | Varies | Deprioritized (scope too broad) |

**Why young professionals?** They move most frequently, are digitally native and willing to adopt new products, and the emotional stakes are uniquely high -- they are often leaving their entire social network behind with no built-in replacement.

---

## 4. Pain Points

| # | Stage of Journey | Pain Point | What Happens Today | Emotional Impact |
|---|-----------------|------------|-------------------|-----------------|
| 1 | Pre-move: Housing | Finding an apartment remotely is a nightmare -- can't visit, don't know neighborhoods, scam risk | Scrolling Zillow/Apartments.com with no neighborhood context. "I signed a lease sight unseen and regretted it." | Anxiety, regret |
| 2 | Week 1-4: Social life | Making friends as an adult in a new city is genuinely difficult | Bumble BFF and Meetup feel awkward -- you are the outsider joining an established group | Loneliness, isolation |
| 3 | Week 1-2: Logistics | Every small task requires research in an unfamiliar place -- doctor, grocery, haircut, utilities | Google Maps gives ratings but no "people like me" context. Endless research for basic needs. | Overwhelm, decision fatigue |

---

## 5. Prioritize Pain Points

**Social life (Pain Point #2) is the highest priority.** Housing is painful but it is a one-time event with existing solutions (Zillow, Apartments.com). Logistics is annoying but solvable with effort. Loneliness, on the other hand, is the most persistent and emotionally damaging problem -- and it is what makes people regret a move or leave a city entirely. Existing solutions (Bumble BFF, Meetup) don't work well because they put new movers in an awkward position of joining established groups. The insight is: everyone moving to a new city is equally lonely. Matching movers with each other removes the power imbalance.

I will focus solutions on the social onboarding problem while incorporating lightweight logistics support.

---

## 6. Solutions

| # | Solution | How It Works | Potential Issues |
|---|----------|-------------|-----------------|
| 1 | **CitySwitch: Social Onboarding for Recent Movers** | Match users who moved to the same city within the past 3 months. Small-group events ("New to Austin? Coffee this Saturday"), interest-based groups (runners, foodies, dog owners), and 1:1 mover matching. Everyone is in the same boat -- lower barrier than Bumble BFF. Also includes a Neighborhood Explorer with personality profiles ("Arts district, median age 28, dog-friendly") and a day-one essentials map curated by recent movers. | Cold start problem in smaller cities. Need critical mass of movers in the same city at the same time. Event coordination is operationally heavy. |
| 2 | **Furnished Landing Pads (Furniture Rental + Temporary Housing)** | Partner with apartment complexes to offer furnished move-in units with rental furniture (tiered: basic, comfort, premium). Pre-clustered themes ("Minimalist Studio," "Home Office Setup"). Swap or upgrade pieces anytime. Eliminates the "empty apartment depression" of week one. | Capital-intensive inventory model. Logistics of delivery/pickup. Works best in high-density cities with lots of apartment turnover. |
| 3 | **City Buddy: Local Mentor Matching** | Match new movers with a volunteer or paid "City Buddy" who has lived there 1-3 years. The buddy gives a neighborhood tour, shares their favorite spots, and answers the "where do I get a haircut" questions. Think of it as onboarding for a city, the way companies onboard new hires. | Quality control is hard -- bad buddies ruin the experience. Incentive design is tricky (why would someone volunteer?). Doesn't scale as easily as a digital product. |

---

## 7. Prioritize and Pick

|  | Low Complexity | High Complexity |
|--|---------------|-----------------|
| **High Impact** | **CitySwitch: Social Onboarding** | Furnished Landing Pads |
| **Low Impact** | City Buddy | -- |

**Winner: CitySwitch (Social Onboarding for Recent Movers)**

CitySwitch is highest impact because it solves the most persistent and emotionally damaging pain point -- loneliness -- and it does so with a novel insight (match movers with movers, not movers with locals). It is lower complexity than the furniture rental model because it is a software product without physical inventory. The Neighborhood Explorer and essentials map add practical value on top of the core social layer, making the app useful from day one even before the user attends an event.

The furniture rental angle is a strong standalone business but higher complexity (inventory, logistics, partnerships). City Buddy is charming but hard to scale and quality-control.

---

## 8. Success Metrics

| Metric | Formula | What It Captures |
|--------|---------|-----------------|
| **North Star: Time to First Meaningful Connection** | Median days from signup to first in-person meetup or 1:1 chat exchange (>5 messages) | Whether we are actually accelerating the "feeling settled" timeline |
| Weekly Active Users (WAU) | Unique users who open the app and take an action (RSVP, message, explore) per week | Ongoing engagement and habit formation |
| Event Attendance Rate | Attendees / RSVPs per event | Whether the social events are actually converting interest into real-world connection |
| Mover-to-Mover Match Rate | Users who accept a 1:1 match / users shown a match | Quality of the matching algorithm |
| 30-Day Retention | Users active at Day 30 / users who signed up | Whether the product has lasting value beyond the initial move |
| **Guardrail: Safety Incidents** | Reports of harassment, scams, or unsafe meetups per 1,000 events | Ensuring social features don't create harm |
| **Guardrail: Neighborhood Explorer Accuracy** | % of users rating neighborhood profiles as "accurate" or "very accurate" | Preventing misleading information that leads to bad housing decisions |

---

## 9. Risks and Launch Approach

**Key risks:**
- **Cold start problem.** Social features need critical mass. If there are only 3 movers in Boise this month, the app feels dead.
- **Safety.** Connecting strangers in person carries inherent risk -- especially for solo movers in unfamiliar cities.
- **Retention cliff.** Once someone feels settled (2-3 months), they may churn. The product needs to evolve with the user or accept high natural churn.

**Launch approach:**
- **Start with 3-5 high-inflow cities** (Austin, Denver, Nashville, Raleigh, Seattle) where young professional migration is highest. This concentrates the user base and solves the cold start problem.
- **Seed with relocation-adjacent partners** -- corporate relocation programs, university grad school orientations, and real estate platforms -- to get a burst of users who are all moving at the same time.
- **Launch social onboarding first** (events + mover matching). Layer on Neighborhood Explorer and essentials map in V2 once the core social loop is validated.
- **A/B test event formats** -- small groups (4-6) vs. larger meetups (15-20), interest-based vs. geography-based -- to find what drives the highest "meaningful connection" rate.

---

## Wrap-Up

The core insight here is that loneliness is the real problem of moving cities, not logistics or housing. And the reason existing solutions fail is that they put new movers in an asymmetric position -- the newcomer joining an established group. CitySwitch flips this by matching people who are all equally new, all equally looking for connection. That shared vulnerability is the product's unfair advantage.
