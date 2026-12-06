# Design a next-generation elevator.

## The answer in one breath

Most answers make the elevator faster at morning rush, and destination dispatch from Otis, KONE and Schindler already does that. I would design for residents who cannot take the stairs, wheelchair users, older adults, and parents with strollers in apartment towers, because for them a broken elevator is not a delay, it is being stuck at home or locked out of it. The core pain is that elevators fail without warning and nobody can tell you when they will be back. My pick is a reliability layer: a retrofit sensor kit that predicts failures so repairs happen at 2 a.m., plus live status and a "hold a car for me" feature for residents who depend on it. North star: stranded minutes per mobility-dependent resident per month, which should go down.

---

## 1. Clarifying Questions

- **Who is building this?** Google, with an elevator maker or a building management company. Google is not going to build steel and cables; it builds the prediction, the software, and the resident experience.
- **New buildings or existing ones?** Existing. Most elevators in service will still be running in 20 years, so a retrofit reaches far more people than a new design.
- **Which buildings?** I will compare offices, apartments and hospitals and pick one.
- **What does "next generation" mean here?** I will treat it as "what should the elevator do that it cannot today," not just speed.
- **Region?** US cities first, where many apartment towers are decades old.

---

## 2. Mission and Goal

Mission: vertical travel should be as dependable as a light switch. Goal: nobody who depends on an elevator gets stranded, and when one fails, the people affected know what is happening and what to do.

**Why Google specifically:** predicting when a machine is about to fail from sensor data is a classic Google Cloud and Gemini problem, Google Home and Matter already connect apartments to building systems, and accessibility is core to Google's mission, so this is a way to make millions of existing buildings more accessible without rebuilding them.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Office workers at peak | Long waits 8:30 to 9:15 a.m. Annoying. | Largely solved by destination dispatch in modern towers. Pain is minutes. |
| **Mobility-dependent apartment residents** | Wheelchair users, older adults, parents with strollers, people recovering from surgery. Stairs are not an option. | **Chosen. A failure means stranded at home or unable to get back, often for days.** |
| Hospital patients and staff | Beds, emergencies, critical timing. | Very high stakes, but hospitals already pay for dedicated maintenance. |
| Building owners and managers | Pay for maintenance, take the complaints. | Buyer. A reliability product saves them emergency repair costs and angry tenants. |

**Why mobility-dependent residents:** most pain (trapped, missing work and medical appointments), easiest to reach (through building managers who buy for the whole building), most likely to spread (disability advocates and tenant groups talk to each other and to city councils).

---

## 4. Persona

**Dee, 33, UX designer, lives on the 14th floor of a 1970s apartment tower in Philadelphia.** She has used a wheelchair since a cycling accident at 26. The building has two elevators. She chose it for the light and the view.

**The moment it breaks:** Tuesday, 8:05 a.m. She has an in-person final-round job interview across town at 9. Elevator A has a paper sign taped to it: "Out of order." Elevator B stops on every floor and arrives full twice. No one can say when A will be fixed. The building manager's voicemail is full. She calls the interviewer from the hallway at 8:50 and asks to do it by video. She does not get the job, and she will never know if that was why.

**What she needs underneath:** reliability is her freedom. She needs to trust that she can leave home and come back. When the elevator is out, it is not an inconvenience, it is the building deciding whether she gets to go to work.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Plan** | Planning her day the night before. | No idea if the elevator will work tomorrow. No advance notice of maintenance. |
| **Call** | Presses the button. | Waits with no ETA. Cars arrive full. Nobody gives her priority. |
| **Ride** | Gets in. | Doors close too fast on a wheelchair. Rough leveling with the floor. |
| **Failure** | An elevator is out. | No status, no repair estimate, nobody to call. In the worst case, someone is trapped inside. |
| **Return home** | Comes back late. | The fear of arriving to find it broken, with nowhere to go. |

---

## 6. Prioritize Pain Points

**Top pain: unplanned failures with no information.** Industry data commonly points to doors as the most frequent cause of elevator breakdowns, and many failures show warning signs (slower door cycles, unusual vibration, motor current changes) days before they stop. That means much of it is predictable. **Second: no priority when capacity is reduced**, because when one of two cars is out, everyone competes for the other.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Predictive maintenance retrofit kit** | A small sensor kit clips onto any existing elevator: door motor current, door cycle timing, vibration, and car leveling. Data goes to Google Cloud, where a model trained across thousands of elevators spots the patterns that come before a failure. The service company gets "Car A door operator likely to fail in 5 to 10 days," and books the fix at 2 a.m. Tuesday instead of at 8 a.m. during rush. | Needs data from many elevators to learn. Maintenance companies may resist outside data. Older controllers vary a lot. |
| 2 | **Live status and "hold a car for me"** | Residents see real status for each car in a simple app, on Google Home, or by asking Gemini. Planned maintenance is announced days ahead. Dee sets "I leave at 8:10 on weekdays" and a car is waiting at 14 when she arrives at the door, with doors held longer for a wheelchair. Registered mobility-dependent residents get priority when only one car is working. If a car fails, everyone affected gets an alert and a repair estimate. | Priority could create resentment. Needs building manager setup. Fake priority registrations. |
| 3 | **Moonshot: a shaft that never strands anyone** | Today a building with two shafts has two single points of failure. Ropeless elevators, like the multi-car system ThyssenKrupp tested in its test tower in Germany, run cars on linear motors, the same idea as maglev trains, so several cars share one shaft and can even move sideways between shafts. A failed car is pulled into a siding and the others keep running, like a train line rerouting around a stuck train. Google's part is the dispatch brain that routes every car in real time. | Hugely expensive, new buildings only, safety approval will take years. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Live status and hold-a-car (software, built on the kit's data) | **Predictive maintenance kit (winner, bundled with live status)** |
| **Low impact** | | Ropeless multi-car shafts (moonshot) |

**Picking the predictive maintenance kit bundled with live status and hold-a-car.** Why:

- **It fixes the cause, not just the communication.** Live status alone tells Dee the elevator is broken. Prediction means it was fixed last night.
- **One kit powers both.** The same sensors that predict failure also give live status, so the resident feature is nearly free once the kit is in.
- **It works on the buildings people actually live in,** not just the next glass tower.
- **The business case is real:** building owners pay for emergency repair calls, tenant complaints, and in some cities fines. Planned 2 a.m. repairs are cheaper than 8 a.m. emergencies.

**What I would ship first from the moonshot:** the dispatch software. Even in a normal two-car building, smarter dispatch (knowing Dee leaves at 8:10, holding a car) is the same brain in miniature.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Stranded minutes per mobility-dependent resident per month (North Star, lower is better)** | Minutes when a registered resident requested a car and none was available within 5 minutes, summed / Registered residents / Months | What actually matters to Dee: being stuck. |
| Unplanned downtime | Hours a car was out without a planned window / Cars / Months | Reliability of the machine. |
| Predicted failure share | Failures flagged at least 48 hours ahead / All failures | Model quality. The main input to the north star. |
| Hold-a-car fulfillment | Holds where a car was waiting within 60 seconds of the resident arriving / All holds | Whether the resident feature delivers. |
| Repair time | Median hours from failure to back in service | When prediction misses, how fast recovery is. |
| **Guardrails** | | |
| Wait time for everyone else | Median wait for non-priority riders, before vs after | Priority cannot make the building unusable for others. |
| False alarm visits | Maintenance visits triggered by a prediction where nothing was wrong / All predicted visits | Cost and trust with the service company. |
| Entrapments | People stuck in a car per 1,000 car-months | Safety. Must never rise. |

---

## 10. Risks and Launch

**Risks:**
- **Maintenance companies push back.** They may see outside sensors as a threat. Mitigate: partner with one large service company and position it as making their crews more efficient, not checking their work.
- **Privacy.** A system that knows when Dee leaves every day. Mitigate: schedules stored only in the building system, priority status visible only to the manager, and holds are opt-in.
- **Priority resentment.** Mitigate: priority only applies when capacity is reduced, and it is framed the way accessible parking is.

**Launch:**
- **Pilot:** 50 older residential towers in 2 cities through one building management company and one service company, 6 months. Compare unplanned downtime and stranded minutes against similar buildings without the kit.
- **Partners:** disability advocacy groups to recruit residents and shape the hold-a-car experience.
- **Then:** sell to building managers as a subscription; make the anonymized data a city-level accessibility map.

---

## Wrap-Up

I skipped the morning rush, which destination dispatch already solves, and designed for residents who cannot take the stairs, like Dee, for whom a broken elevator means being stranded. The insight: most failures give warning signs days in advance, so stranding is largely predictable. The pick is a retrofit sensor kit that predicts failures and schedules 2 a.m. repairs, bundled with live status and hold-a-car for residents who depend on it. The moonshot is ropeless multi-car shafts where one failure never strands a floor, and I would ship the dispatch brain first. North star: stranded minutes per mobility-dependent resident per month.

---

## Likely follow-ups

- **"How do you train the model with no failure history?"** Start with the service company's repair records matched to the first months of sensor data across many buildings, and begin with door failures because they are the most common and the signal is clearest.
- **"Why would a building owner pay?"** Emergency repairs cost more than planned ones, and tenant complaints, turnover, and in some cities fines for long outages cost more still. The pilot has to prove the savings in dollars.
- **"What about offices?"** The same kit works there and catches failures before rush hour. I would expand to offices once residential proves the prediction works.
