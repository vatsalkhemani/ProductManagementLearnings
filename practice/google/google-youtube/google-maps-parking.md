# How would you design parking features in Google Maps?

## The answer in one breath

Google Maps exists to help people navigate and explore the real world, and its north star is getting people where they meant to go, on time. Today a Maps trip ends at the address, but a driver's trip ends at a parked car plus a walk, so for anyone driving into a dense area with a hard start time the ETA is a polite fiction. My pick is Parking-Aware Arrival: Maps plans the parking before you leave, folds parking and walking time into the leave-by time, navigates you to the garage entrance instead of the venue, and lets you reserve and pay in one tap. The north star is on-time parked arrivals, with circling time as the input I would watch most.

---

## 1. Clarifying Questions

- **What is the goal: engagement, revenue, or user trust?** I will assume trust in the arrival time first, with a revenue line (reservations and garage ads) as a second-order benefit.
- **Which geography?** US first. US cities have fragmented parking (dozens of payment apps, confusing signs), and Maps already supports paying for street parking through Google Pay in many of them.
- **Platform?** Mobile and Android Auto, since the decision happens before and during the drive. Cars with Google built in come along for free.
- **Street parking, garages, or both?** Both, because drivers do not care which, they care about the outcome.
- **Is Waymo data in scope?** I will assume it is fair game for one bold idea, with privacy handled carefully.

---

## 2. Mission and Goal

Maps' mission is to help people navigate the real world. The goal I am choosing: **make the arrival time true all the way to the door,** including the 10 to 20 minutes of parking that Maps currently ignores.

**Why Google in particular:** Maps already holds the pieces nobody else has together: a parking difficulty model per destination, garage locations and hours, popular-times style crowd data, Street View imagery of nearly every parking sign in America, payment through Google Wallet, and now Waymo cars driving city streets all day. Parking is also a public problem. Donald Shoup's often-quoted (and debated) estimate is that around a third of downtown traffic can be cars cruising for a spot. Fixing it is good for drivers, good for cities, and a natural place for Maps to earn transaction revenue.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Daily commuters | Same garage or permit every day | Solved by habit. Little upside. |
| **Time-critical drivers to dense places** | **Driving into a city for an appointment, event, flight, or dinner reservation with a fixed start time** | **Chosen. The cost of a bad parking experience is missing the thing they drove for. Large, frequent, and Maps already knows the start time and destination.** |
| Gig and delivery drivers | Need to *stop*, legally, for 4 minutes, 20 times a day | Strong runner-up and underserved. The curb-rules data I build later helps them most. |
| Drivers with disability placards | Need accessible spots near the entrance | Important, poorly served by data today. A phase 2 filter on the same system. |
| EV drivers | Parking is charging | Partly served: Maps shows charger availability. |

**Why time-critical drivers:** most pain times easiest to reach times most likely to spread the word. Parking only becomes a crisis when you are on a clock, Maps can detect these trips (dense destination, calendar event, or a "be there by" search), and "I got to the show early and parking was already paid" is the kind of story people tell.

---

## 4. Persona

**Marcus, 44, a sales manager in King of Prussia.** He is driving his 11-year-old, Aaliyah, into Center City Philadelphia for her violin recital at the Kimmel Center. Call time is 6:00pm.

**The moment it breaks:** Maps says he will arrive at 5:52. He does, at the front door, which is not where you put a car. The garage across the street has a "FULL" sign. He circles Spruce Street for 15 minutes reading a pole with three stacked signs ("2 HR PARKING 8AM TO 6PM EXCEPT ZONE 3 PERMIT"), cannot tell if 5:58 counts, gives up, finds a garage at $28, and walks 8 minutes in the rain. Aaliyah walks in at 6:17, flustered, and plays with her shoulders up around her ears.

**The need underneath:** control, and being the reliable parent. Marcus did everything right. He left when Maps told him to. The tool let him down at the exact moment he needed it, and what he feels is not annoyance but that he failed his kid.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Before leaving** | Checks the leave-by time | Leave-by ignores parking and the walk. No idea whether parking will cost $8 or $40. |
| **Approaching** | Navigation ends at the venue | Maps drives him to the front door, not to a place he can leave the car. |
| **Searching** | Circles the block | Full garages, unclear signs, no sense of which block is likely to have a spot. |
| **Paying** | Finds a spot or garage | A different app per city (or per garage). Meter time limits he does not know. |
| **Walking** | From car to entrance | Walk time is a surprise, and in rain or with kids it matters. |
| **Returning** | After the event | Where did I park, is the meter running out, will I get a ticket. |

---

## 6. Prioritize Pain Points

**Top pain: the ETA stops at the address.** It is the root cause of Approaching and Searching. If Maps does not plan the parking, every downstream stage becomes improvisation under time pressure. **Second: Searching,** because circling is where the minutes and the stress pile up, and where the confusing signs live. Paying and Returning are real but partly solved already (Google Pay for meters, saved parking location), so I would fold them in rather than lead with them.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Parking-Aware Arrival** | When the destination is hard to park at (Maps already scores parking difficulty) or there is a calendar event, Maps asks "Plan parking?" It recommends 2 to 3 options (garage, lot, likely street blocks), each with price, walk time, and odds of a space. ETA becomes drive + park + walk; leave-by moves earlier to match. Navigation ends at the garage entrance, then hands straight off to walking directions to the door. | Garage fullness data is patchy. Price data goes stale. |
| 2 | **Reserve and pay in Maps** | One tap reserves a garage spot through partners (SpotHero, ParkWhiz, venue lots) and pays with Google Wallet, with plate or QR entry. Street meters already payable through Google Pay get a "meter ends in 15 minutes, extend?" alert. | Partner coverage. A booking fee could feel like Maps is selling the first result. |
| 3 | **Can I park here?** | Point the camera at a sign pole. Gemini reads all the stacked signs and answers for *right now and for how long*: "Yes, until 6pm. After 6 it's permit only, so you're fine." Built on Lens in Maps. | Liability if wrong. Must say "check the sign" and show its reading so the driver can verify. |
| 4 | **Wild card: Waymo and Street View as curb sensors** | Two Google-only data sources build a live curb map. First, Waymo cars drive the streets of 15 US cities all day with lidar and cameras, so they see which blocks have open spaces right now; aggregate that into "odds of a spot, by block, this minute." Second, Gemini reads every parking sign in Street View imagery and turns it into a machine-readable curb-rules layer (what is legal where, at what hour). Together, Maps can route Marcus to the block where a legal spot is most likely to be open at 5:50pm, and a delivery driver to the loading zone 40 feet away. | Privacy (never store plates or faces, show block-level odds, not individual spots). Data rights between Waymo and Maps. Spots turn over in minutes, so freshness is everything. |

**Does this exist today?** Some of it. Maps shows a parking difficulty icon, a "Find parking" list of nearby garages with walking directions, saved parking location, and paying for street parking through Google Pay in many US cities. Maps and Search also have a "Book online" button for garages through SpotHero (since 2024, 8,000+ US and Canada locations), but it hands you off to SpotHero to finish the booking. What it does not do is change the ETA itself, end navigation at a garage, or fold reserving and paying into the trip plan, as far as I know. And no one has a curb-rules map built from reading signs at national scale.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Parking-Aware Arrival (winner)**: mostly re-plumbing data Maps already has into the ETA and the route | Reserve and pay: big win, but needs partner deals city by city. Waymo curb sensors: transformative, needs data rights and freshness at scale |
| **Low Impact** | Can I park here?: a fast quick win on Lens and Gemini, narrower moment | |

**Picking Parking-Aware Arrival, with Reserve and Pay as the P1 that follows.** It fixes the root cause (the ETA lies), it touches every driving trip into a dense area, and it is buildable on the parking difficulty model and garage data Maps already has. Reservations come second because they need partners, but once the plan exists, booking is a natural one-tap extension, and it is the revenue line.

**From the wild card, I would ship the sign-reading curb layer first.** Street View imagery already exists and does not raise the live-tracking privacy questions that Waymo data does. Reading signs at scale powers "Can I park here?" anywhere, and it is the layer that eventually lets the Waymo odds be filtered to legal spots only.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **On-time parked arrivals (North Star)** | Trips with a parking plan where the user reaches the destination on foot by the planned arrival time / Trips with a parking plan | Whether the arrival time is now true all the way to the door. |
| Circling time | Minutes between first coming within 300 meters of the destination and the car stopping, for planned vs unplanned trips | The core pain, measured from the drive itself. |
| Parking plan adoption | Trips where the user accepts a parking plan / Eligible dense-destination trips | Whether the prompt is useful, not nagging. |
| Reservation conversion | Garage reservations / Parking plans shown | The revenue path and the strength of the plan. |
| Leave-by accuracy | Actual door arrival minus predicted door arrival, in minutes | Calibration of the new ETA. |
| **Guardrails** | | |
| "Full on arrival" rate | Planned garages or blocks with no space on arrival / Planned arrivals | One bad recommendation and they stop trusting the plan. |
| Core ETA accuracy | Arrival error on non-parking trips | Nothing here should touch the main routing. |
| Ranking trust | Share of plans where a paid partner outranks a cheaper or closer option | Paid placement must be labeled and never quietly beat the better choice. |

---

## 10. Risks and Launch

**Risks:**
- **Stale garage and price data.** Mitigate: start with partner garages that send live availability, and show odds instead of guarantees for everything else.
- **Wrong legal advice from sign reading.** Mitigate: always show the sign text it read and its interpretation side by side, and phrase answers as "the signs say." Never say "you won't get a ticket."
- **Feels like an ad.** Mitigate: the default ranking is by walk time and price; partner garages are labeled; an organic option always appears.

**Launch:**
- **Phase 1:** 10 US metros where Google Pay parking and garage partners already have coverage, plus 20 large event venues (stadiums, concert halls) where demand spikes and lots publish availability.
- **Phase 2:** A/B test for 6 to 8 weeks on dense-destination trips. Ship decision: on-time parked arrivals up, circling time down, full-on-arrival rate under an agreed bar.
- **Phase 3:** reservations nationally, then the curb-rules layer, then accessible-spot and delivery-stop filters for placard holders and gig drivers, then Waymo odds in the 15 Waymo cities.

---

## Wrap-Up

I would design parking in Maps for time-critical drivers heading into dense places, where a Maps trip ends at the address but their real trip ends at a parked car plus a walk. The root problem is an ETA that ignores parking, which turns the last mile into circling and sign-reading under pressure. Parking-Aware Arrival plans parking before you leave, folds it into the leave-by time, and navigates to the garage, with reserve and pay as the next step and the revenue line. North star: on-time parked arrivals, with circling time as the key input. The long-term moat is a curb map built from Street View signs and, later, Waymo's view of open spots.

---

## Likely follow-ups

- **"How does Google make money here?"** A booking fee or take rate on reservations, plus clearly labeled garage ads in the parking plan. Meter payments through Google Wallet also deepen Wallet use.
- **"How do you know where someone actually parked?"** Maps can already detect a parked car on Android from the drive ending and the walk starting, and saves the location. That same signal measures circling time and arrival accuracy.
- **"Why not lead with gig drivers? They have more trips."** They are the best phase 2 audience, but their need is legal stopping, not parking, and it depends on the curb-rules layer, which takes longer. Time-critical drivers can be served with data Maps has today.
