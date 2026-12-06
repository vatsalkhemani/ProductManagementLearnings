# Improve Google Maps for grandparents.

## The answer in one breath

Google Maps exists to help people navigate and explore the real world, and its north star is trips that get people where they meant to go. For grandparents, I would focus on the ones who have stopped driving and now get around by walking and transit, because Maps does all its math for an average walker and they are not one, so every timing downstream quietly breaks. My pick is My Pace with a Gentle Route profile: Maps learns how fast you actually walk, re-times every trip and transfer to that pace, and routes for fewer transfers, no stairs, and benches along the way. The north star is on-time arrivals for gentle-route trips, because independence for this group starts with being able to trust the ETA.

---

## 1. Clarifying Questions

- **Which grandparents? It is a huge group.** I will assume US first, people roughly 65 and up (about 61 million Americans, per the 2024 Census estimate), and narrow inside that in segmentation.
- **What does "improve" mean?** I will assume satisfaction and trust for a group Maps serves less well, not revenue.
- **Driving, transit, or walking?** Open for now. I will let the segment choose it.
- **Platform?** Mobile, Android and iOS. Many grandparents carry a phone their kids set up for them.
- **Can I use Gemini and Google's broader stack?** I will assume yes, including Street View, Local Guides data, and transit partnerships.

---

## 2. Mission and Goal

Maps' job is to get people where they meant to go, reliably. The goal I am choosing: **help grandparents who no longer drive keep getting out on their own,** to the doctor, the pharmacy, and the granddaughter's school play.

**Why Google in particular:** Maps has 2B+ users and the deepest transit, Street View, and place data in the world. The pieces this group needs (elevation, step-free entrances, live transit, accessibility attributes) mostly exist inside Google already; they are just tuned for the average user. And the stakes are real: an often-cited estimate is that around 600,000 older Americans stop driving every year, and losing mobility is one of the strongest predictors of isolation. This is a mission problem, and Maps is the only product with the data to fix it.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Grandparents who still drive | Familiar routes, some avoid night or highway driving | Maps works for them. Larger text and "avoid highways" mostly cover it. |
| **Grandparents who stopped driving** | **Walk, take buses, get rides. Often stopped after a health event or a scare.** | **Chosen. Highest pain, every trip is harder than Maps assumes, and the cost of a bad trip is giving up going out.** |
| Grandparent caregivers | Do school runs and activities for grandkids | Normal driving use. Well served. |
| Visiting grandparents | Fly to see family in an unfamiliar city | Real but infrequent. Mostly airport and pickup logistics. |
| Grandparents with memory loss | Families worry about wandering | Important, but closer to a medical and safety product. Different design ethics. |

**Why the non-drivers:** most pain times easiest to reach times most likely to spread the word. They depend on Maps more than anyone (a driver can improvise, a person waiting for a bus cannot), they are reachable through transit and accessibility settings they already touch, and their kids and grandkids, the people who install apps for them, are the ones who will spread it.

---

## 4. Persona

**Margaret, 76, a retired school librarian in suburban Pittsburgh.** She stopped driving last winter after cataract surgery and a near miss at an intersection. She has a bad knee, a good phone her son set up, and a fierce streak of independence.

**The moment it breaks:** her granddaughter's school play is at 2pm across town, two buses. Maps says "walk 0.4 miles, 8 minutes" to the transfer stop. It takes Margaret 18, because of the knee and a hill Maps never mentioned. She misses the connection by two minutes. The next bus is in 40 minutes, there is no bench, and it is 34 degrees. She thinks about calling her son, but he already thinks she should not go out alone, and calling him proves his point. She arrives after the first act.

**The need underneath:** dignity and independence. Margaret is not asking Maps to take care of her. She is asking it to tell her the truth about her own trip so she can keep doing it herself.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Plan** | Looks up the route the night before | Small text. Transit preferences ("less walking," "wheelchair accessible") are buried in an options menu and reset every trip. |
| **Leave** | Decides when to head out | "Leave by" assumes an average walking pace, so she leaves too late without knowing it. |
| **Walk** | Walks to the stop | Hills, stairs, and long blocks are invisible. No benches or restrooms shown along the way. |
| **Transfer** | Changes buses | A 4-minute transfer is fine for most people and impossible for her. Which side of the street is the stop? |
| **Get lost or late** | Something goes wrong | Rerouting is fast and confusing. Fear and embarrassment, and a pull to call family she would rather not call. |
| **Arrive** | Reaches the building | Is the main entrance step-free, or is the ramp around the back? |

---

## 6. Prioritize Pain Points

**Top pain: the pace mismatch behind Walk and Transfer.** It is the root cause: once Maps has the wrong walking speed, the leave time is wrong, the transfer window is wrong, and the arrival time is wrong. It hits every single trip, and it is the thing that makes Margaret stop trusting Maps. **Second: the lost or late moment,** because that is when she decides whether to keep going out alone. Plan-stage friction gets solved as a side effect of fixing pace with a saved profile.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **My Pace + Gentle Route** | Maps learns her real walking speed from past walks (on device, opt in) or she picks "I walk slower" in one tap. Every ETA, leave-by time, and transfer is re-timed to her pace. A saved Gentle profile prefers fewer transfers, step-free paths, gentler slopes (Maps already has elevation for cycling), and benches, shelters, and restrooms along the route. Transfers too tight for her pace get flagged "tight for you, next one is safer." | Bench and restroom data is patchy. Learned pace can be noisy (walking with a friend, carrying groceries). |
| 2 | **Talk Me There** | A patient voice companion for walking and transit, built on Gemini. "Is my stop on this side of the street?" "Which bus is mine?" It answers from Maps, Street View, and live transit, repeats as often as she asks, and confirms with a big-text card. Camera optional through Lens and Live View. | Latency outdoors on weak signal. Has to be warm without being condescending. |
| 3 | **Trip Buddy, on her terms** | She chooses, per trip, to share with her son. He does not see a dot moving; he sees events: "Bus is 10 minutes late, Mom arrives 2:20." If she taps "I'm not sure where I am," he gets a one-tap call with her route on screen. | Families may push for always-on tracking. It must stay her switch. |
| 4 | **Wild card: Gap Rides with a family ride pass** | When Gentle Route sees a long walk or a missed connection, it offers a ride for just that gap. In Waymo cities, that is an autonomous car that waits patiently at the curb, never rushes her, and needs no conversation with a stranger. Her family funds a monthly "ride pass" through Google Wallet; she spends it. How it would really work: the routing engine treats a ride as one more transit leg, priced and timed like a bus, so the trip becomes "bus, then a 4-minute Waymo, then walk 100 feet." | Waymo is in 15 US cities, not everywhere. Cost. Must not feel like a babysitter. |

**Does this exist today?** Pieces do. Maps has transit options for fewer transfers, less walking, and wheelchair-accessible routes, plus Accessible Places, Live View, location sharing, and Gemini for hands-free driving. What it does not do, as far as I know, is learn *your* walking pace and re-time the whole trip around it, or keep those preferences as a profile instead of a toggle you reset every time. Location sharing exists, but it shares a live dot, which feels like surveillance; Trip Buddy shares events and only when she chooses.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **My Pace + Gentle Route (winner)**: pace and preferences reuse existing routing, elevation, and accessibility data | Talk Me There: big trust win, but conversational outdoor AI needs work on latency and tone |
| **Low Impact** | Trip Buddy: easy on top of location sharing, but helps the family more than her | Gap Rides: powerful in 15 cities, narrow everywhere else today |

**Picking My Pace + Gentle Route.** It fixes the root cause instead of the symptoms: every timing in the trip becomes true for her. It is mostly a routing change on data Google already holds, so it ships fast. And it serves dignity, because it makes her more capable on her own rather than more watched.

**From the wild card, I would ship gap rides with any ride service first.** Maps already shows ride options. Offering one only for the gap ("missed your bus, a 6-minute ride gets you there on time") tests the behavior before any Waymo or ride-pass work.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **On-time arrivals on gentle trips (North Star)** | Gentle-route trips arriving within 5 minutes of the ETA shown at departure / All gentle-route trips | Whether Maps now tells the truth about her trip. Trust is the product. |
| Profile adoption | Users who turn on My Pace or Gentle / Users who toggled "less walking" or accessible routes in the past 90 days | Reaching the people who were already asking for this, without age targeting. |
| Missed transfer rate | Transfers missed / Transfers planned, for gentle users vs before | The core pain, measured directly. |
| Trips per user per week | Completed transit and walking trips / Gentle users / Weeks | Independence: are people going out more, not just navigating better. |
| **Guardrails** | | |
| Route time increase | Average gentle route duration / Fastest route duration | Gentle should not mean an extra 30 minutes. |
| ETA accuracy for everyone else | Arrival error for non-gentle users | Pace learning must not touch default routing. |
| Pace opt-out rate | Users turning off learned pace / Users who turned it on | Is the on-device learning feeling creepy or wrong. |

---

## 10. Risks and Launch

**Risks:**
- **Nobody wants a "senior mode."** Mitigate: design for grandparents, name it for everyone. "My Pace" also helps someone on crutches, a parent with a stroller, or a pregnant commuter. No age labels anywhere in the product.
- **Bad bench and restroom data breaks trust.** Mitigate: start where data is good, run a Local Guides campaign, and use Gemini to extract benches and shelters from Street View imagery. Never promise a bench we have not confirmed.
- **Privacy.** Learning walking pace from movement data must stay on device and be easy to reset.

**Launch:**
- **Phase 1:** 5 metros with strong live transit feeds (for example Chicago, Seattle, Pittsburgh, Philadelphia, New York), recruiting beta users through AARP and local senior centers, plus everyone who already uses accessible routing.
- **Phase 2:** A/B test for 8 weeks. Ship decision: on-time arrivals and missed transfers improve without route time climbing more than 10%.
- **Phase 3:** national rollout, then Talk Me There for walking and transit, then gap rides.

---

## Wrap-Up

I would improve Maps for grandparents who stopped driving and now walk and ride transit. Their core pain is that Maps times every trip for an average walker, so leave times, transfers, and arrivals are all quietly wrong, and one missed connection on a cold corner is enough to make someone stop going out. My Pace with a Gentle Route profile re-times the whole trip to their real speed and routes for fewer transfers, no stairs, and places to rest. It serves independence and dignity, not supervision. North star: on-time arrivals on gentle trips. Next comes Talk Me There, then gap rides that use Waymo where it exists.

---

## Likely follow-ups

- **"Why not just make the text bigger and simplify the UI?"** Text size is already an OS setting, and simplifying the UI does not fix a wrong ETA. The trip fails because the math is wrong, not because the screen is busy.
- **"How do you know someone is a grandparent without targeting by age?"** I don't need to. I target the behavior (people who already toggle less walking or accessible routes) and let the feature find everyone with the same need.
- **"Isn't Trip Buddy what families actually want?"** Probably, and that is why it is not the pick. A product that makes the family feel better while making Margaret feel watched fails the person it is supposed to serve.
