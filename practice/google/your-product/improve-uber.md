# How would you improve Uber?

## The answer in one breath

Uber has mostly solved "get me a car" in big cities, so the problem I'd pick is "get me there on time," for riders on trips with a hard deadline: a flight, a job interview, a hospital appointment. Their pain is uncertainty: the driver accepts, sits three minutes away, then cancels, and the rider can't tell whether they'll make it until it's too late. I'd build Arrive-by: you tell Uber when you must arrive, it plans backward, matches a driver with a strong on-time record, shows a live on-time confidence, dispatches a backup the moment that confidence drops, and credits you if Uber is the reason you're late. The north star is the on-time arrival rate for Arrive-by trips, with driver earnings per hour and cancellation rate as guardrails.

---

## 1. Clarifying Questions

- **Riders, drivers, or Uber Eats?** I'll focus on riders in Uber's rides business, and keep drivers whole as a constraint.
- **Goal: growth, engagement, revenue or satisfaction?** Satisfaction and trust on high-value trips, which shows up as retention and share of trips. Riders can switch to Lyft or a taxi in seconds, so trust is the moat.
- **Market?** US cities first, where Uber competes with Lyft and, in some cities, Waymo.
- **Timeline?** A v1 in two quarters.

---

## 2. Mission and Goal

Uber's mission is to reimagine the way the world moves for the better. The goal I'm choosing: make Uber the app you trust when being late isn't an option.

**Why Uber in particular, and why it matters now:** Uber moves over 30 million trips a day (2025), so it has the best data anyone has on how long a pickup *really* takes, which drivers cancel, and how airport traffic behaves at 5 am. That data is wasted if the rider only sees one ETA number. And the competitive set is shifting: Waymo runs fully driverless in about 15 US cities (late 2026) and also runs on Uber's network in Austin and Atlanta. Autonomous cars don't cancel. If human-driver trips feel unreliable next to them, riders will notice. Reliability on the trips that matter is how Uber keeps its edge in that transition.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Commuters | Same trip, same time, most weekdays | Frequent, but low stakes and price-sensitive. Often served by Uber One and transit. |
| Night-out riders | Groups, late hours, surge | Safety and price are their pains, already the focus of many features. |
| **Deadline riders** | **Airport trips, interviews, medical appointments, a court date. A fixed time they cannot miss.** | **Chosen. Highest cost of failure, high fares, and one bad trip sends them to a taxi or their own car for good.** |
| Riders booking for others | Parents for teens, adults for aging parents | Real need, already partly served by family profiles. |

**Why deadline riders win:** they combine the highest pain with the highest value. Airport trips are among the longest and most expensive, and they're exactly the trips people remember and tell friends about when they go wrong.

---

## 4. Persona

**Daniel, 41, a sales director in Chicago with a 7:05 am flight from O'Hare to a customer meeting in Dallas.** He books at 5:10 am, expecting a 35-minute ride.

**The moment it breaks:** the app shows a driver 4 minutes away. The car sits still on the map for 3 minutes, then the driver cancels. The next match is 11 minutes away, and the price has gone up. Daniel stands on the sidewalk refreshing the app, doing math: 11 plus 35 plus security. He misses the bag drop cutoff by 4 minutes.

**The need underneath:** control. Daniel could have handled bad news at 5:10: left earlier, taken a taxi. What he couldn't handle was not knowing. Uber gave him a hopeful number instead of an honest one.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Plan** | Decides when to book | Has to guess how early. Uber knows traffic and supply at 5 am; Daniel doesn't. |
| **Match** | Driver accepts | The driver can see the trip and cancel later, or sit still. Accepting isn't committing. |
| **Wait** | Car on the way | One ETA number, no sense of risk. "4 minutes" can mean 4 or 14. |
| **Recover** | Driver cancels | Back to the start of the queue, often at a higher price, with less time. |
| **Ride and arrive** | In the car | Mostly fine. Route choice rarely knows his deadline. |

---

## 6. Prioritize Pain Points

**Top pain: Match and Recover.** A cancel after accept is the moment the deadline trip fails, and the rider has no way to protect against it. **Second: Plan.** Most deadline failures are set up by booking a little too late, and Uber knows more than the rider about how much buffer the trip needs. Wait folds into both: an honest confidence number fixes it.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Arrive-by** | Next to "Where to?", a toggle: "I must arrive by 6:15." Uber plans backward from the deadline: tells Daniel when to book, matches a driver with a strong record of not cancelling, and pays that driver a small commitment bonus that they lose if they cancel. The screen shows on-time confidence ("94% on time") instead of only an ETA. If confidence drops below a threshold (driver not moving, traffic spike), Uber quietly dispatches a backup car before the first one cancels. If Uber is the reason he's late, he gets a credit. | Pricing the guarantee. Backup dispatch costs supply. Drivers may see it as more rules. |
| 2 | **Leave-by nudges** | Daniel adds the flight time (or Uber reads it from a trip he already booked in the app). The night before, Uber says "for a 7:05 flight from O'Hare at this hour, book by 4:55," based on real trip times and airport waits, and a reminder fires at 4:50. | Needs flight data. Only useful if the estimate is trusted. |
| 3 | **Cancellation shield** | For any trip, if a driver cancels after 2+ minutes, the rider automatically keeps their place in the queue at the original price. | Treats the symptom. Doesn't stop the cancel. |
| 4 | **Wild card: the trip that books itself** | With Daniel's consent, Uber's assistant (on Android, with Gemini reading his calendar and the boarding pass in Gmail or Wallet) knows he has a 7:05 flight and that he's at home. At 4:52 his phone says: "Car for O'Hare in 3 minutes. Tap to confirm." Uber pre-positioned a car nearby before he asked. In cities where Waymo runs on Uber's network, the backup for a deadline trip can be an autonomous car, which never cancels. How it would actually work: on-device context keeps calendar and email data on the phone, only "trip to ORD, arrive by 6:15" is shared with Uber; Uber's demand forecasting already pre-positions supply at the city level, and this does it for one trip. | Creepy if done without clear consent. Pre-positioning a car that isn't confirmed wastes driver time. |

**Does this exist today?** Partly. Uber Reserve lets you book a ride in advance, and Priority pickup lets you pay for a faster match in some markets. Neither is built around *the time you must arrive*, neither shows risk, and neither backs up a driver who's about to cancel. Most deadline trips are booked 15 to 40 minutes before, not the day before, which is where Reserve doesn't help (my assumption, to be checked against booking data).

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Leave-by nudges | **Arrive-by (winner)** |
| **Low Impact** | Cancellation shield | Wild card (horizon) |

**Picking Arrive-by, with leave-by nudges folded in as its first screen.**
- **It fixes the moment that fails.** The backup dispatch and commitment bonus attack the cancel-after-accept problem at the root.
- **Honesty builds trust.** "88% on time" at 5:10 am lets Daniel choose to take a taxi. That's a better outcome for Uber than a missed flight and a one-star review.
- **It's a premium Uber can charge for.** Deadline riders will pay a few dollars for a guarantee, which funds the driver bonus. It also fits Uber One as a perk.

From the wild card, I'd ship the calendar-based leave-by nudge first, since it needs no new supply behavior, only consent and a good estimate.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **On-time arrival rate for Arrive-by trips (North Star)** | Arrive-by trips arriving by the deadline / All Arrive-by trips | The promise, kept |
| Confidence calibration | Actual on-time rate within each confidence band (e.g. trips shown 90% should arrive ~90%) | Whether the number is honest. If "94%" means 80%, trust dies. |
| Cancel after accept rate | Driver cancels after 2+ minutes / Arrive-by matches | The root cause |
| Arrive-by adoption | Arrive-by trips / Eligible airport and appointment trips | Whether riders see value |
| Deadline rider retention | Riders taking another Arrive-by trip within 90 days / Arrive-by riders | The business outcome: trust on high-value trips |
| **Guardrails** | | |
| Driver earnings per hour | Earnings per online hour, Arrive-by drivers vs others | Drivers mustn't lose. Backups need to be paid. |
| Overall cancel and ETA for non-Arrive-by riders | Same metrics for everyone else | Backup dispatch can't starve the rest of the market |
| Credit cost per trip | Guarantee credits paid / Arrive-by trips | The guarantee has to be affordable |

---

## 10. Risks and Launch

**Risks:**
- **Supply drain.** Backups and commitment bonuses pull drivers from other riders at 5 am, when supply is thin. Mitigate by capping backup dispatch, using it only when confidence drops, and pricing the guarantee.
- **A dishonest number.** If confidence is optimistic, it's worse than no number. Mitigate by launching only after the model is calibrated on historical airport trips, and showing bands ("high," "medium") until it is.
- **Driver backlash.** Mitigate by making the commitment bonus pure upside (no penalty beyond losing the bonus), and offering Arrive-by trips first to drivers who opt in.

**Launch:**
- **Pilot:** airport trips in 2 cities with big airports and early-morning surge (Chicago, Atlanta), 8 weeks, with a holdout group of riders.
- **Read:** on-time rate, calibration, driver earnings, cancels for everyone else.
- **Scale:** add appointments (interviews, medical, with a simple "arrive by" from the calendar), then more cities, then autonomous backup where Uber has AV partners.

---

## Wrap-Up

Uber has solved getting a car; it hasn't solved getting there on time when it matters. For deadline riders like Daniel, the failure is the cancel after accept and a hopeful ETA instead of an honest one. Arrive-by plans backward from the deadline, matches a reliable driver with a commitment bonus, shows on-time confidence, dispatches a backup before a cancel, and credits riders when Uber makes them late. The wild card is a trip that books itself from your calendar and boarding pass, with an autonomous car as the backup. North star: on-time arrival rate for Arrive-by trips, with driver earnings and everyone else's wait times as guardrails.

---

## Likely Follow-ups

- **"How do you price the guarantee?"** Start with a flat fee of a few dollars on airport trips, set so fees cover bonuses plus credits, then test price points in the pilot. Uber One members get a few a month included.
- **"What if the driver cancels for a good reason, like a flat tire?"** That's exactly why backup dispatch exists. The rider shouldn't care why; the system should already have a second car moving.
- **"Isn't Waymo a competitor? Why mention it?"** Both. Waymo has its own app in some cities and runs on Uber in others. Either way, autonomous cars raise the bar on reliability, and Arrive-by is how Uber's human-driver trips meet it.
