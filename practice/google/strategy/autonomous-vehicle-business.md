# How would you create a business around autonomous vehicles?

## The answer in one breath

The business is not the car, it is the autonomous mile: a human driver is the largest cost in every ride and every delivery, and Waymo is the one company that has already removed it at scale, across 15 US cities and 300M+ autonomous miles. Robotaxi ride-hailing is the engine that drives cost per mile down, but it is a knife fight with Uber pricing and Tesla. My bold pick for the next business is Waymo Access: guaranteed rides for the roughly 25 million Americans who cannot drive, paid for by transit agencies, Medicaid ride brokers and families, who already spend heavily on worse service. The north star is paid autonomous miles per week, with on-time pickups for Access riders as the input I would watch most.

---

## 1. Clarifying Questions

- **Is this Waymo specifically, or a new business from scratch?** I will assume Google is the company, so Waymo's technology, safety record and fleet are the starting assets.
- **Goal: revenue, scale, or proof of profitability?** I will assume a path to a profitable, defensible business inside 5 years, not just more cities.
- **People, goods, or both?** Open. I will compare them.
- **Geography?** US first. Regulation is state by state, which is slow but lets us pick friendly states.
- **Does the business have to own vehicles?** No. Owning, partnering and licensing are all options.

---

## 2. Why Google, and Why Now

**Why now.** The technology question is mostly answered in good-weather cities. Waymo runs fully driverless service in 15 US cities, drives freeways, and has logged 300M+ autonomous miles, with published peer-reviewed safety data showing far fewer injury crashes than human drivers over the same miles. The open question has moved from "can it drive" to "can it make money," and that is a product and business question.

**Why Google.** Three advantages no one else has together:
- **The safety record.** Cruise lost its California permit after one pedestrian incident in 2023, and GM shut its robotaxi business in 2024. Trust is the scarcest asset in this industry, and Waymo has the longest public track record.
- **The stack.** Gemini for the in-car assistant and remote help, Maps for routing and demand prediction, TPUs and Google's simulation work for training, and Android for the rider app.
- **Patient capital.** Alphabet can fund a business that loses money per mile for years while the cost curve bends. Very few companies can.

---

## 3. The Economics That Decide Everything

| Cost per mile (rough, US) | Today |
|---|---|
| Ride-hail to the rider | About $2 to 3 a mile in most cities, and more than half of that pays the driver |
| Owning a car | About $0.80 a mile, by AAA's annual estimate |
| Robotaxi | Vehicle and sensors, compute, charging, cleaning, insurance, depots, and remote assistance. Well above ownership today, falling with every hardware generation |

**What this says:** robotaxis win on price against ride-hail first, and only beat car ownership once cost per mile drops below about $1. Every business I pick has to do one of two things: fill the car more hours of the day (utilization), or serve a customer who already pays far more than $3 a mile.

---

## 4. Options

| # | Business | How it makes money | Verdict |
|---|---|---|---|
| 1 | **Robotaxi network (Waymo One)** | Per-ride fares, own app plus Uber as a demand partner in some cities | Keep scaling. It is the engine, the data source and the brand. But price competition with Uber, Lyft and Tesla keeps margins thin. |
| 2 | **License the Waymo Driver to automakers** | Per-vehicle or per-mile license for personal cars, as in the Toyota partnership announced in 2025 | Big long-term prize, slow. Car programs take years and the brand risk sits with someone else's car. |
| 3 | **Goods and logistics** | Per-delivery fees for food and parcels, idle-hour deliveries | Good utilization filler (Waymo already ran Uber Eats deliveries in Phoenix), but per-delivery prices are low. |
| 4 | **Waymo Access: rides for people who cannot drive** | Contracts with transit agencies, Medicaid ride brokers, health systems and families | **Pick.** Customers already pay far more than $3 a mile for worse service, and the job matches Waymo's strengths: patient, predictable, never tired. |
| 5 | **Wild card: the Sleeper Car** | Overnight intercity rides, priced against a short flight plus a hotel | See below. |

**Wild card: the Sleeper Car.** A lie-flat autonomous vehicle that picks you up at 11pm in San Francisco and drops you at your Los Angeles meeting at 7am. About 380 miles, which is roughly a 90 minute scheduled flight but about four hours door to door once you add airports, plus a hotel night. The car replaces both, and it runs on freeways at night, the easiest driving there is, when city ride demand has collapsed anyway. It is not my pick because it needs a new vehicle interior and multi-state approval. **What I would ship first:** overnight freeway rides between two metros Waymo already serves, in the current vehicles, to learn whether people will sleep in a driverless car.

---

## 5. Why Waymo Access Is the Pick

**The customer.** About 25 million Americans have a disability that limits their travel, by Department of Transportation survey data, and millions more are seniors who have given up their license. Transportation is one of the most cited reasons people miss medical appointments.

**What they use today.** Public paratransit, which agencies must provide under the ADA. Riders book a day ahead, get a 30 minute pickup window, and share long routes. It often costs agencies $40 to 60 a trip once you count the vehicle, the driver and scheduling. Medicaid also pays brokers for millions of non-emergency medical rides a year, with well-documented late and no-show problems.

**Persona: Harold, 79, a retired machinist in Phoenix.** Macular degeneration took his license two years ago. He has dialysis three mornings a week. Paratransit picks him up in a 30 minute window, so he leaves the house at 5:30am for a 7:00 appointment. Afterward he is exhausted and nauseous, and waits up to 90 minutes for the ride home in a plastic chair by the clinic door. His daughter in Denver calls every Monday, Wednesday and Friday to check that he got home.

**The need underneath:** independence and dignity. Harold does not want a better bus. He wants to go when he is ready, like he did for 60 years.

**Why this is a business, not charity:**
- **Price headroom.** If an agency pays $50 for a paratransit trip and Waymo delivers it for $25 on demand, the agency halves its cost and the rider gets a better ride. That is $25 for a trip that, at a 5 mile average, is about $5 a mile, well above robotaxi fares.
- **Predictable, daytime demand.** Dialysis, physical therapy and grocery runs happen mid-morning and mid-day, the exact hours when commuter demand dips. Access fills the trough in the robotaxi fleet's day without new cars.
- **Sticky contracts.** Agency and health system contracts run for years, which smooths revenue in a business that otherwise lives on daily fares.

---

## 6. Recommendation

**Build Waymo as a per-mile mobility network with three customers, in this order:**
1. **Riders (now):** keep scaling Waymo One in dense, good-weather metros. This drives the cost curve and the safety record.
2. **Institutions (next 12 to 24 months):** launch Waymo Access in Phoenix, where Waymo has its longest history, with one transit agency and one dialysis provider. Then sell the same contract to every agency in the 15 cities.
3. **Automakers (3 to 5 years):** license the Driver for personal cars once hardware cost allows it.

**What Access needs that robotaxi does not:**
- **Booking by others.** A daughter in Denver books, tracks and gets a "Dad is home" notification. Waymo already lets parents set up teen accounts in Phoenix, and this is the same pattern.
- **A voice-first rider assistant on Gemini** for riders with low vision: "Your car is the white one, about 20 feet to your right, the door is unlocking now."
- **Curb choice and longer dwell.** The car waits 3 minutes, not 1, and pulls to the clinic's covered entrance.
- **Clear limits.** v1 serves riders who can get in and out of a car on their own. Wheelchair-accessible vehicles are phase 2, with an automaker partner, because a robot cannot help someone into a seat.

**How it makes money:** per-trip contract pricing for agencies and brokers, a monthly family plan ("unlimited medical rides for Dad, $149 a month"), and the same cars earning normal fares at rush hour.

---

## 7. Metrics

| Metric | Formula | Why |
|---|---|---|
| **Paid autonomous miles per week (North Star)** | Revenue miles across all customers per week | The business is selling miles. Grows only if riders, institutions and cost all work. |
| Cost per mile | Total fleet operating cost / revenue miles | The number that decides when each business is profitable |
| Fleet utilization | Revenue hours / available vehicle hours | Access should lift mid-day utilization |
| Access on-time pickup rate | Pickups within 5 minutes of request / Access trips | The promise paratransit cannot keep |
| Cost per trip vs agency baseline | Contract price per trip / agency's previous paratransit cost | The reason an agency signs and renews |
| **Guardrails** | | |
| Injury crashes per million miles | Versus a human-driven benchmark in the same city | Safety is the license to operate |
| Remote assistance events per 1,000 miles | Times a remote operator had to help | Hidden cost and a reliability signal |
| Rider help incidents | Access trips where the rider could not find, enter or exit the car | The failure mode unique to this segment |

---

## 8. Risks

| Risk | Mitigation |
|---|---|
| **One serious incident with a vulnerable rider** sets the whole industry back, as Cruise showed. | Start with ambulatory riders, routes near clinics, live remote support on every Access trip, and publish safety data quarterly. |
| **Agencies are slow buyers.** | Begin with one agency's overflow trips (the ones they already subcontract to taxis), so the contract is small and fast. |
| **Tesla's lower hardware cost** undercuts robotaxi fares. | Compete where trust and reliability matter more than price. Access riders, families and health systems pay for the record, not the cheapest ride. |
| **Labor and political backlash** from replacing drivers. | Access adds service where none existed on time. Paratransit drivers can move into rider-support roles. |
| **Vehicle supply and tariffs.** | Diversify vehicle partners and favor US-built platforms. |

---

## 9. Roadmap

- **Now (0 to 6 months):** pilot Access in Phoenix with one dialysis provider. 200 riders. Measure on-time pickups and rider help incidents.
- **Next (6 to 18 months):** first transit agency contract for overflow paratransit trips, family plan launch, voice-first rider assistant in all cities.
- **Later (18 to 60 months):** Access in all 15 cities, wheelchair-accessible vehicles with an automaker partner, the Sleeper Car pilot on one corridor, and Driver licensing for personal cars.

---

## Wrap-Up

I would build the business around the autonomous mile, not the car. Robotaxi rides remain the engine that cuts cost per mile, but the bold next business is Waymo Access, rides on demand for people who cannot drive, paid for by agencies, Medicaid brokers and families who already spend $40 to 60 a trip on worse service. It fills the fleet's mid-day trough, earns well above robotaxi rates per mile, and plays to Waymo's real moat, trust. The north star is paid autonomous miles per week, with on-time Access pickups as the input I would watch.

---

## Likely follow-ups

- **"Isn't Access too small to matter?"** It is a wedge, not the ceiling. It earns several times robotaxi revenue per mile, fills the hours the fleet sits idle, and builds the trust record that every later business (personal cars, licensing) depends on.
- **"What if the rider needs physical help?"** Then v1 is not for them, and I would say so clearly at signup. Phase 2 brings a wheelchair-accessible vehicle and, for some trips, a partner attendant, priced into the contract.
- **"Why not just license the Driver now and let automakers carry the cost?"** Licensing hands the brand risk to someone else's car and takes years. The network proves the cost curve first, which is what makes the license valuable.
