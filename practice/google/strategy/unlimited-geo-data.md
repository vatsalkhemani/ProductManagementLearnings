# If you had all the geo-data in the world and no privacy limits, what would you build?

## The answer in one breath

First, I would put privacy back in, not because the question requires it but as a product choice: almost everything worth building with geo-data needs to know where everyone is, not who everyone is, and the products that last are the ones people trust enough to keep sharing with. With that settled, I would go big: a live, predictive model of the physical world, a twin of the planet that knows where people, vehicles, water, fire and heat are right now and simulates where they will be in the next hour. Its first job is the one where a better answer saves lives the same day: evacuations, where Maps today routes each driver alone and sends a whole town down the same road. The north star is people out of the danger zone before the hazard arrives.

---

## 1. Clarifying Questions

- **What does "all the geo-data" include?** I will assume every phone's location, every vehicle's telemetry, satellite and aerial imagery, street-level imagery, sensor feeds (weather stations, river gauges, traffic signals) and Waymo's live sensor view of the roads.
- **Build for whom: consumers, governments, or businesses?** Open. I will pick based on where the value is largest.
- **Is Google the builder?** Yes. That shapes the answer, because Google already holds a large share of these assets.
- **Timeline?** A first product in 18 months, the full vision in 10 years.

**The privacy reframe, said up front.** I would design the system so individual identity never leaves the device: aggregate flows, on-device processing, short retention, and identity only when a person explicitly asks for help ("I am trapped, here is my location"). This costs almost nothing in value. A model of how 40,000 people are leaving a town does not need to know any of their names.

---

## 2. Why Google, and Why Now

**Why Google.** Maps (2B+ users) is the largest live map of human movement on earth. Android (about 3B devices) is the largest sensor network. Google already runs Flood Hub, which forecasts riverine floods for about 100 countries; FireSat, a satellite constellation built with the Earth Fire Alliance to spot small wildfires from orbit; Project Green Light, which retimes traffic signals with Maps data and reported up to 30% fewer stops at pilot intersections; Earth Engine for planetary imagery; and Waymo cars that see city streets in 3D every second.

**Why now.** Two things changed. Climate hazards are getting more frequent and faster: the 2018 Camp Fire killed 85 people and the 2023 Lahaina fire about 100, and in both, the roads out jammed. And world models have arrived: Genie 4 shows that a model can learn how a world behaves and simulate it forward. Pair that with real geo-data and you can simulate a real city, not a game.

---

## 3. Going Wide First

| # | Idea | Value | Why not first |
|---|---|---|---|
| 1 | **Predictive evacuation (system-wide routing)** | Lives, same day | **Pick** |
| 2 | Crash prediction: warn drivers about near-miss hotspots and tell cities which intersections to fix | About 1.2M road deaths a year worldwide | Slower feedback loop, harder to prove a prevented crash |
| 3 | Heat refuge routing: map the coolest walking routes and nearest cooling centers block by block | Heat is the deadliest US weather hazard | Smaller, and a natural feature of the pick |
| 4 | Pandemic early warning from aggregate movement and clinic visits | Huge | Politically fraught, rare events |
| 5 | City planning simulator: test a new bus line or bike lane before building it | Billions in public spend | A business, not urgent, a later product of the same twin |
| 6 | Supply chain twin: where every container and truck is | Big enterprise market | Others (Flexport, Project44) are close already |
| 7 | Search and rescue: find missing hikers from last-known signals | Lives, but small scale | A feature of the pick |
| 8 | Wild card: rehearse the next disaster before it happens (below) | Prevention, not response | The long-term form of the pick |

**Converge:** evacuation wins on three tests: the value is life or death, the feedback loop is measurable (did people get out in time), and it uses data that only exists when you combine Maps, Android, satellites and sensors.

---

## 4. The Insight

Maps today optimizes for each driver separately. Ask for the fastest way out of town and everybody gets the same answer, which means everyone takes the same road and the fastest road becomes the slowest. In an evacuation, the right answer is not the best route for you, it is the best set of routes for everyone. Traffic engineers call this system-optimal routing, and with every driver's position and the fire's predicted spread, Google is the only company that could compute and deliver it at scale.

---

## 5. Persona

**Linda, 67, a retired schoolteacher in a hillside town in Northern California.** Lives alone, drives a 2014 Camry, has a dog and uses Google Maps for everything. One October afternoon the wind shifts. She gets a county alert at 2:10pm. She opens Maps and it sends her to the main road down the hill, like it sends everyone. By 2:40 she has moved half a mile. Smoke is coming over the ridge, and there is a narrow back road to the east that is empty because nobody has been routed there.

**The need underneath:** safety, and confidence that someone sees the whole picture when she cannot. She does not need more information. She needs to be told, simply, which way to go.

---

## 6. What I Would Build: Earth Twin, Starting With Evacuation

**How it works, end to end:**
1. **Sense.** FireSat and weather data detect the fire and its wind. Android phones report aggregate density and movement by road segment, never by name.
2. **Predict.** A fire spread model plus a traffic model simulates the next 60 to 120 minutes: where the fire will be, and where every road will jam under different routing plans.
3. **Plan as a system.** The twin assigns zones to exits so no road exceeds capacity, staggers departures by risk (closest to the fire leaves first), and holds back routes for fire engines heading in.
4. **Deliver.** Maps shows Linda one instruction: "Take Ridge Road east. Leave now." Android sends a full-screen alert to people in the highest-risk zone first. Traffic signals on exit routes switch to evacuation timing through Green Light.
5. **Adapt.** As the fire jumps or a road closes, every route updates within a minute.
6. **Hand to responders.** Incident commanders see a live map of who has not moved yet in the danger zone, at block level, so crews go where people are still home.

**Moonshot: rehearse the disaster before it happens.** Train a world model, Genie-style but grounded in real geo-data, on how this specific town moves on a normal Tuesday and a holiday weekend. Then run a thousand fires through it before fire season: which exits fail, where a single stalled car traps 2,000 people, which roads need widening or a second outlet. Counties get a ranked list of fixes, and the twin's evacuation plan is already tested before the first spark. This is where geo-data plus world models becomes something new: a flight simulator for cities. **What I would ship first:** the rehearsal for the ten highest-risk towns in California, as a planning report for county emergency managers, months before the live product.

---

## 7. How It Makes Money

Evacuation alerts themselves should be free, because a life-safety product behind a paywall is wrong and bad for trust. The twin makes money everywhere else:
- **Government contracts through Google Cloud:** disaster rehearsal, planning and live command dashboards for counties, states and national agencies.
- **Insurance:** risk models for property and parametric policies that pay out automatically when a verified event hits, priced on the twin's simulations.
- **Maps Platform and enterprise:** the same twin powers logistics rerouting, utility outage planning and city planning simulators.
- **Brand and Search trust:** being the company that got people out matters more than any line item.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **People out before hazard arrival (North Star)** | Residents who left the danger zone before the fire or flood reached it / residents in the zone at alert time | The whole point, measured per event |
| Clearance time | Minutes from first alert until 95% of the zone has left | The evacuation planner's own number |
| Route compliance | Drivers who followed their assigned route / drivers routed | If people ignore it, the system plan fails |
| Exit road load | Peak flow on each exit / its capacity | Proves load balancing works |
| Prediction accuracy | Predicted vs actual hazard front and road congestion at 30 and 60 minutes | Trust in the model |
| **Guardrails** | | |
| Misrouting incidents | People routed toward the hazard or onto a closed road | One case is a stop-and-fix |
| Location data retention | Individual traces stored past the event | Must be zero |
| False alarm rate | Alerts for zones that never needed to leave | Alert fatigue kills compliance next time |

---

## 9. Risks

| Risk | Mitigation |
|---|---|
| **Wrong route in a live disaster** | Launch with human incident commanders approving the plan, and conservative routing that never sends anyone toward a predicted front |
| **People don't follow assigned routes** | One clear instruction, not a choice of three. Use local emergency agencies as the voice of the alert. |
| **Surveillance concerns** | Aggregate only, on-device processing, no individual traces stored, and published audits |
| **Liability** | Partner with agencies so the plan is theirs, with Google as the system that computes and delivers it |
| **Network down during the disaster** | Pre-loaded offline evacuation plans on phones in high-risk zones before fire season |

---

## 10. Roadmap

- **0 to 12 months:** rehearsal reports for the ten highest-risk California towns. Zone-based evacuation routing in Maps for county partners.
- **12 to 36 months:** live system-wide routing for wildfire and hurricane evacuations in the US and Australia, signal timing on exit routes, responder dashboard.
- **3 to 10 years:** the full Earth Twin for floods, heat and urban planning, sold through Cloud and insurers worldwide.

---

## Wrap-Up

With all the geo-data in the world, I would still choose privacy, because the valuable thing is where everyone is, not who they are. Then I would build a live, predictive twin of the planet, and start with evacuation, where Maps today routes each driver alone and jams the only road out. The twin routes everyone as a system, staggers departures by risk and adapts every minute, with a moonshot that rehearses a thousand disasters before fire season. The persona is the person alone on a hillside who needs to be told which way to go. The north star is people out before the hazard arrives.

---

## Likely follow-ups

- **"Why not just use the full data if there are no limits?"** Because the trust is the data source. If people believe their location will be used against them, they turn it off, and the twin goes blind on the day it matters.
- **"How would you know the system plan beats individual routing?"** The rehearsal model gives the first answer before launch. Live, I would compare clearance time and exit road load against past evacuations in similar towns.
- **"What if some drivers are sent on a slower route than they could have taken?"** Some will be, and that is the trade. I would say it plainly in the alert ("this route keeps everyone moving") and prioritize the highest-risk zones for the fastest exits.

## Connect to my shipped work

I made a similar call on Partner AI at Microsoft. Leaders wanted to ground the assistant on internal documents to ship about two months sooner, and I pushed back because no prompt could guarantee it would not leak pricing and partner policies. We built a partner-safe corpus in under two weeks and the assistant deflected 35% of tickets with no incidents. The lesson carries over: the safe design is usually cheaper than it looks, and it is what keeps people willing to use the product.
