# Design a Theme Park App

---

## 1. Clarifying Questions

1. **What kind of theme park?** I will assume a Dubai-style premium park -- large, hot, expensive, with a mix of rides, shows, dining, and retail. Think Motiongate or IMG Worlds, not a local amusement park.
2. **Who is the client?** I will assume we are building this for the park operator, not a third-party aggregator. That means we have access to real-time park data (wait times, capacity, maps).
3. **What platforms?** Mobile app (iOS + Android). Visitors need it on their phone while walking the park.
4. **Is this a new app or improving an existing one?** I will assume new -- designing from scratch for the park.
5. **What is the primary business objective?** I will assume dual: improve guest experience (UX) and increase in-park revenue (monetization). These two reinforce each other -- happy guests spend more.

---

## 2. Mission and Goal

**Mission:** Make a day at the theme park feel effortless, magical, and worth every dirham -- so guests stay longer, spend more, and come back.

**Goal:** Increase guest satisfaction (measured by NPS) and average revenue per visit (ARPV) by giving families a companion app that removes friction and surfaces the right opportunities at the right moments.

---

## 3. User Segments

| # | Segment | Description | Size | Underserved? | Priority |
|---|---------|-------------|------|-------------|----------|
| 1 | **Parents with young kids** | Pay for everything, manage logistics, want everyone happy | ~40% of visitors | Yes -- highest friction | **Chosen** |
| 2 | Teenagers / young adults | Semi-independent, want thrill rides and social content | ~25% | Moderate | Secondary |
| 3 | Kids (under 10) | The reason for the visit, but not the decision-maker | ~20% | Low (parents proxy) | Not directly targeted |
| 4 | Grandparents / elderly | Along for the ride, need comfort and accessibility | ~15% | Yes, but smaller | Tertiary |

**Why parents?** They sit at the intersection of UX and monetization. Every parent pain point is also a revenue opportunity. A parent who can easily find the nearest bathroom, skip a long line, or discover a shaded show nearby is a parent who stays longer and spends more. They control the wallet, the itinerary, and the mood of the group.

---

## 4. Pain Points

User journey for a parent at a theme park:

| Stage | Pain Point | What happens today |
|-------|-----------|-------------------|
| **Arrive** | Disoriented at entry -- park is massive, no clear starting point | Grab a paper map, wander, argue about which direction to go |
| **Navigate** | "Where are we? Where's the next ride? How do we get there?" | Get lost, waste time backtracking, kids get cranky in the heat |
| **Choose activities** | Overwhelmed by options, don't know what's worth the wait | Pick whatever is closest, miss the best stuff, regret it later |
| **Eat / rest** | "Where's the nearest bathroom? Where can we eat something the kids will like?" | Urgent needs become emergencies with small children -- scrambling, stress |
| **Spend** | Upsell fatigue from vendors. Want to spend wisely, not feel nickel-and-dimed | Either overspend impulsively or avoid spending out of distrust |
| **Leave** | Exhausted, not sure they saw everything, kids melting down | Leave earlier than planned because energy management failed |

---

## 5. Prioritize Pain Points

The highest-impact pain points are **Navigate**, **Eat/rest**, and **Choose activities**. Here is why:

- **Navigate** is the foundation. If parents cannot find things, nothing else matters. Every minute lost to navigation is a minute of frustration and a minute not spending.
- **Eat/rest** is urgent and emotional. The "nearest bathroom" problem with a 4-year-old is not a nice-to-have -- it is a crisis. Solving the small, urgent needs builds deep trust in the app.
- **Choose activities** is the discovery problem. Parents who pick the wrong ride at the wrong time end up in a 60-minute line with a tired kid. Smart recommendations prevent this.

**Spend** pain points are real but downstream -- if we solve navigation, discovery, and basic needs, monetization opportunities emerge naturally.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **GPS Smart Navigator** | Real-time indoor/outdoor map with walking directions, "Nearest bathroom" and "Nearest restaurant" one-tap buttons, wait times overlaid on map, stroller-friendly routes, temperature-aware suggestions ("It's 42C outside -- here are indoor attractions nearby") | Requires strong indoor positioning (BLE beacons), battery drain from continuous GPS, initial setup cost for beacon infrastructure |
| 2 | **AI Day Planner** | Input your group profile (kid ages, energy levels, available hours) and get a full-day itinerary. Adapts in real-time: "You've been walking for 2 hours, here's a shaded show nearby." Suggests ride order that minimizes total wait time across the day. Surfaces hidden gems, not just popular rides. | Cold start problem (needs preference data), recommendations might feel generic early on, risk of over-optimizing fun into a schedule |
| 3 | **Smart Spend Moments** | Contextual, tasteful monetization: fast-pass upsells when wait times are long ("Skip the 45-min line for $X"), meal bundle suggestions near lunchtime, photo packages at ride exits. Haptic notification for time-sensitive deals. Key framing: monetization as service, not squeeze. | Could feel pushy if frequency is wrong, requires tight integration with POS and ticketing systems, risk of notification fatigue |
| 4 | **AR Ride Previews** | Preview rides in AR/360 before committing. See what the roller coaster looks like from the front seat. Especially useful for nervous kids (or parents) deciding whether a ride is age-appropriate. | Requires 3D content creation for each ride, AR experience quality varies by phone, marginal utility after first visit |

---

## 7. Prioritize and Pick

**Impact / Complexity Matrix:**

|  | Low Complexity | High Complexity |
|--|---------------|-----------------|
| **High Impact** | **GPS Smart Navigator** | AI Day Planner |
| **Low Impact** | Smart Spend Moments | AR Ride Previews |

**Winner: GPS Smart Navigator.**

The navigator solves the most fundamental and frequent pain point (navigation + basic needs) for the most visitors. It is the foundation everything else builds on -- you cannot recommend activities or serve contextual upsells if the user does not trust the app to get them from A to B. The "nearest bathroom" button sounds trivial but is a killer feature. In a theme park with small children, this is the most searched-for thing. Solving the small, urgent needs builds trust in the app -- and trust is what unlocks monetization later.

The AI Day Planner is the natural Phase 2 build once the navigator has adoption and location data.

---

## 8. Success Metrics

| Metric | Formula | What it captures |
|--------|---------|-----------------|
| **North Star: App-Guided Visit Satisfaction** | % of app users rating visit 4+ stars (out of 5) in post-visit survey | Whether the app is actually making the visit better -- not just downloaded but valued |
| App Adoption Rate | (Unique app sessions on park day / Total park visitors) x 100 | Are guests actually using the app? Foundation metric for everything else |
| Navigation Task Completion | % of "navigate to X" requests where user arrives within 2 min of ETA | Is the core feature working? |
| Average Time in Park | Mean hours from entry scan to exit scan for app users vs. non-users | Are app users staying longer (proxy for satisfaction and spend opportunity)? |
| **Guardrail: Notification Opt-Out Rate** | % of users who disable push/haptic notifications within first visit | Are we annoying people? If this spikes, we are over-notifying |
| **Guardrail: Battery Drain Complaints** | # of app store reviews or support tickets mentioning battery | Is continuous GPS killing phones? Hard blocker for sustained usage |
| Average Revenue Per Visit (ARPV) | Total in-park revenue / Total visitors (segmented by app user vs. non-user) | Is the app driving incremental spend? (Lagging indicator, Phase 2 focus) |

---

## 9. Risks and Launch Approach

**Risks:**

- **App adoption at parks is hard.** Guests are there to have fun, not download apps. Mitigation: pre-visit onboarding (send app link with ticket confirmation), offer a small incentive (skip-the-line voucher for first-time app users), make the QR code for download prominent at park entry.
- **Battery drain from continuous GPS.** A dead phone ruins the experience worse than no app at all. Mitigation: optimize location polling frequency, offer a "battery saver" mode that reduces background updates, partner with charging station vendors inside the park.
- **Competing with established Disney/Universal apps.** If this is a newer park, guests might compare unfavorably. Mitigation: focus on what big parks do poorly -- personalization for families, real-time adaptation, and the bathroom/basic-needs layer that Disney still gets wrong.
- **Indoor positioning accuracy.** GPS alone is unreliable inside large structures. Mitigation: invest in BLE beacon infrastructure from day one, budget for calibration testing before launch.

**Launch Approach:**

- **Phase 1 (Soft launch):** Deploy to 10% of visitors via QR codes at entry. Core features only: map, navigation, nearest bathroom/restaurant, wait times. Measure adoption, navigation accuracy, and satisfaction.
- **Phase 2 (Expand):** Add AI Day Planner and contextual recommendations based on Phase 1 location data. Roll out to all visitors.
- **Phase 3 (Monetize):** Layer in Smart Spend Moments once trust and adoption are established. A/B test notification frequency to find the line between helpful and annoying.

---

## Wrap-Up

Parents are the right user because they sit at the intersection of UX and monetization -- happy parents spend more, stay longer, and come back. The GPS Smart Navigator wins because navigation is the foundation: you cannot build discovery, recommendations, or monetization on top of an app that cannot reliably get a family from the splash zone to the nearest bathroom. Monetization as service, not squeeze, is the philosophy that makes the spending features feel helpful instead of predatory. Start with the map. Earn trust. Then layer intelligence and revenue on top.
