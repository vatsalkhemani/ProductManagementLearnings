# Why would a car have a mirror mounted on its bonnet?

## The answer in one breath

A mirror on the bonnet (the hood) exists to show the driver something they can't see without taking their eyes off the road ahead, and there are two real answers: Japanese taxis keep fender mirrors because the driver sees the rear and the curb corner with a tiny eye movement, and tall vehicles carry small front mirrors because a child standing in front of the hood is invisible. The user I'd design for is the driver of a tall SUV or pickup pulling forward from a stop, where the danger is a small person in the blind zone right in front of the car. My pick is a **Front Zone Guard**: a low-speed view of that zone shown where the bonnet mirror sits (in the forward line of sight), plus a creep stop if something small is there. The metric is front-zone detections that end in a stop, with false alarms and driver disable rate as guardrails.

---

## 1. Clarifying Questions

- **Is this "why does it exist" or "design one"?** I'll answer why first, by reasoning from who needs it, then design the modern version. The reasoning is the point of the question.
- **"Bonnet" means hood?** Yes. A mirror on the front of the car, ahead of the windshield, either on the front fenders or the hood itself.
- **Which market?** I'll start global, since the real examples come from Japan and US school buses, then design for the US, where tall vehicles dominate sales.
- **Who's building?** I'll assume an automaker working with Google built-in (Android Automotive) for the software side.

---

## 2. Reasoning From Users: Who Would Want a Mirror There?

A mirror is a cheap answer to one job: **"let me see what I can't see, without looking away from where I'm going."** So the question becomes: who has a blind spot that matters, and why would the front of the car be the best place to show it? Four groups, and they all exist.

| User | Blind spot | Why the bonnet, not the door |
|---|---|---|
| **Japanese taxi drivers** | The rear sides and the left-front corner where passengers get in and out (Japan drives on the left) | Fender mirrors were the legal standard in Japan until door mirrors were allowed in 1983, and taxis kept them. The mirror sits in the forward field of view, so checking it is a flick of the eyes, not a head turn. In narrow streets with cyclists and passengers at the curb, that matters. Toyota's current JPN Taxi still ships with them. |
| **Drivers of tall SUVs and pickups** | The zone right in front of and beside the hood, low to the ground | Japan's safety rules require the driver to see a child-height pole (about 1 meter tall) close to the front and the passenger side. Tall SUVs that can't meet that directly add a small convex mirror on the front fender, or now a camera. That's the odd little mirror you see on a Japanese-market Land Cruiser. |
| **School bus drivers** | The area in front of the bus, where kids cross | US federal rules require "crossview" mirrors on school buses so the driver can see children in front of the bumper. Those big mirrors on the bus nose are the most familiar bonnet mirror in America. |
| **Off-road, farm and construction drivers** | The ground just ahead of the front wheels | Same job: rocks, ditches, and people near a machine that can't see over its own nose. |

**The pattern:** the mirror goes on the bonnet when the thing you need to see is near the front of the car, or when you need to check it constantly while also looking forward. It's a design for frequent, fast glances in the forward line of sight.

**The tradeoffs that explain why most cars don't have one:** the image is small because it's far from your eye, you can't adjust it from the seat, it adds drag and wind noise, and it's a hard object at pedestrian height in a crash. Door mirrors won the mainstream because they're bigger, adjustable, and good enough for the rear view. They never solved the front.

---

## 3. User Segments for a Design Answer

| Segment | Need | Prioritization |
|---|---|---|
| Taxi and ride-hail drivers | Constant curb and rear checks in dense streets | Real, but door mirrors plus cameras cover most of it. Niche outside Japan. |
| **Drivers of tall SUVs and pickups pulling forward from a stop** | **See a small child, pet, or person directly in front of the hood** | **Chosen. Largest and growing, highest stakes, and the gap is real: backup cameras are mandatory in the US since 2018, but nothing requires a view of the front.** |
| School bus and delivery van drivers | Front and curb zones at every stop | Already served by regulation (bus mirrors) or fleet cameras. |
| Off-road drivers | Terrain under the nose | Served by premium "transparent hood" camera systems. Enthusiast niche. |

**Why tall-vehicle drivers:** most pain times easiest to reach times most likely to spread. Pickups and SUVs are the bulk of US new-vehicle sales, IIHS found in 2023 that vehicles with hoods over about 40 inches tall were roughly 45% more likely to kill a pedestrian in a crash than vehicles with low hoods, and the scariest version (a "front-over," a car creeping forward over a small child in a driveway) happens at walking speed, which is exactly where a better view can help.

---

## 4. Persona

**Jessica, 38, a dental hygienist in Plano, Texas, who drives a full-size SUV.** She has two kids, 6 and 9, and lives on a cul-de-sac full of families.

**The moment it breaks:** 7:45am, she's pulling out of the school drop-off line. The car ahead moves, she lifts off the brake. Her eyes are on the car ahead and the crossing guard. A first grader who dropped a mitten darts back between the cars to grab it and crouches right in front of her bumper. From her seat, the first several feet ahead of the hood are hidden by the hood itself. The backup camera is no help; she's going forward. She only stops because another parent bangs on her window.

**The need underneath:** certainty, and the ability to live with herself. Jessica is a careful driver. What terrifies her is not a dent, it's the one moment where doing everything right still isn't enough. She doesn't want another beep; she wants to know the space in front of her is clear.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Stopped** | Waiting in a line, at a crosswalk, in the driveway | Can't see the zone in front of the hood. People walk into it while she's stopped. |
| **Pulling away** | Lifts off the brake, creeps forward | Attention is on traffic ahead, not on the ground. This is when front-overs happen. |
| **Low-speed maneuvering** | Parking lots, garages, school zones | Front camera (if any) is on a center screen she has to look down at, buried in a menu. |
| **After a near-miss** | Shaken | No record, no learning, no change in the car's behavior. |

---

## 6. Prioritize Pain Points

**Top pain: pulling away from a stop.** It's the most frequent moment (every stop in a school zone or driveway), and the one where a hidden person and a moving car meet. **Second: the view is in the wrong place.** Many cars now have a front camera, but it lives on the center screen, below the line of sight. The bonnet mirror's real insight is *placement*: the safety view belongs where your eyes already are.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Front Zone Guard** | A wide front camera in the grille, an on-device model (running on the car's Android Automotive compute) that detects small people and animals in the zone the driver can't see, and a strip display at the base of the windshield, right where a fender mirror would sit in your view. It turns on automatically below about 10 km/h and when moving from a stop. If something small is in the zone as she lifts off the brake, the car holds the brake for a beat and shows where. | False alarms (a bag, a cone) teach drivers to ignore it. Camera dirt and rain. Must never fight a driver who needs to move. |
| 2 | **Retrofit front mirror kit** | A $30 to $50 convex mirror that clips to the front fender or hood edge, aimed at a child-height zone, sold through dealers and schools, with a simple aiming guide (put a 1 meter object here, adjust until you see it). | Looks odd to Americans. Small image. No help in the dark. But it works on the 100 million+ tall vehicles already on US roads, today. |
| 3 | **Wild card: the see-through hood, powered by Waymo's eyes** | Make the hood disappear. Two outward cameras record the ground as the car moves, so when it's stopped, the car can stitch the last few seconds of video into a live picture of what's *under and in front of* the nose, and project it onto the windshield as if the hood were glass. Land Rover has a version for off-road on a center screen. The Google part: use perception models trained on Waymo's 270M+ rider-only autonomous miles (through mid-2026), which are built to spot small, partly hidden pedestrians in exactly these low-speed, cluttered scenes, shrunk to run on the car's chip. Add a step further: if a pedestrian's Android phone or Wear OS watch is nearby and they opted into a "visible to cars" safety setting (think school-age kids with a family watch), the car gets a ping that someone is in the zone even if the camera is blocked. | Projection on a windshield is expensive and hard to calibrate. Phone pings raise real privacy questions and must be opt-in, anonymous, and short-range only. Liability if drivers over-trust it. |

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Retrofit mirror kit: cheap, today, existing fleet | **Front Zone Guard (winner)**: new hardware plus software, but cameras and compute are already in most new cars |
| **Low Impact** | | See-through hood windshield projection: impressive, costly |

**Picking Front Zone Guard for new vehicles, with the retrofit kit as the program for the existing fleet.** Front Zone Guard keeps the two things the bonnet mirror got right (the view is in the forward line of sight, and it's always there at low speed) and fixes what it got wrong (small image, no help in the dark, no action). The creep-stop is what makes it more than a picture: Jessica can't watch a strip and the crossing guard at once, so the car does the watching for the one second that matters.

**From the wild card, I'd ship the Waymo-derived small-pedestrian detection first.** It's the hardest part of Front Zone Guard to get right (spotting a crouching child behind a bumper without crying wolf at every trash bag), and it's a capability Google has that most automakers don't. The see-through projection and phone pings can wait.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Front-zone stops (North Star)** | Pull-aways where a person or animal was detected in the hidden zone and the car stopped or the driver braked within 1 second / Pull-aways with a detection in the hidden zone | Whether it actually prevents the dangerous moment. |
| Coverage | Starts from stop with the system active / All starts from stop under 10 km/h | It only protects people if it's on. |
| Detection recall on test track | Child-size targets detected / Child-size targets placed, across light, rain and partial cover | The safety floor, measured before launch and after every model update. |
| **Guardrails** | | |
| False alarm rate | Brake holds with no person or animal present / All brake holds | The make-or-break. Too many and drivers learn to ignore or disable it. |
| Disable rate | Drivers who turn it off within 30 days / Drivers with the feature | Trust and annoyance in one number. |
| Rear-end incidents during holds | Collisions from behind during a brake hold / Brake holds | The hold must never cause a crash of its own. |

Long-term, the lagging outcome is reported front-over and low-speed pedestrian injuries in equipped vehicles versus matched unequipped ones, which takes insurer and NHTSA data and years to read.

---

## 10. Risks and Launch

**Risks:**
- **Over-trust.** Drivers stop looking because "the car will see it." Mitigate: it never claims "all clear," it only flags; the display says "check front" rather than a green light.
- **False alarms.** Mitigate: hold the brake only for high-confidence small-human or animal detections, otherwise show a cue without a hold. Ship conservative, tune with data.
- **Regulation and liability.** Mitigate: frame it as driver assistance, like automatic emergency braking, and validate with NHTSA and IIHS test protocols.

**Launch:**
- **Phase 1:** one full-size SUV and one pickup model year, with an IIHS-style track test of detection and false alarms in day, night and rain.
- **Phase 2:** over-the-air model updates across equipped vehicles, measuring disable rate and false alarms by region and season.
- **Phase 3:** retrofit mirror kit through dealers and school safety programs in parallel, because the existing fleet is where most of the risk lives for the next decade.

---

## Wrap-Up

A bonnet mirror exists because some drivers need to see a blind spot near the front of the car with a quick glance while looking forward: Japanese taxi drivers checking the curb and the rear, and drivers of tall vehicles who can't see a child in front of the hood. Reasoning from that, the modern user is Jessica pulling away from a school drop-off in a tall SUV. Front Zone Guard keeps the mirror's best idea, the view sits in the forward line of sight, and adds detection and a short brake hold, with a cheap retrofit mirror for the cars already on the road. The north star is hidden-zone detections that end in a stop, protected by false alarm and disable rate guardrails.

---

## Likely follow-ups

- **"Why did door mirrors win if fender mirrors are easier to check?"** Bigger image, adjustable from the seat, less wind noise, and less harmful to pedestrians in a crash. They were good enough for the rear, which was the main job. Nobody went back and solved the front.
- **"Why not just require front cameras like backup cameras?"** I'd support that, but a camera on a center screen fails the placement test. Rules should require a view of the front zone in the driver's forward line of sight, which is the bonnet mirror's lesson.
- **"How would you get false alarms low enough?"** Only hold the brake for a narrow set of confident classes (small human, animal) inside a tight zone, test against a fixed set of tricky scenes after every model update, and treat a rising disable rate as a release blocker.
