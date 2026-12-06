# Design a microwave for children.

## The answer in one breath

I would design for kids 9 to 12 who make their own food after school while a parent is still at work, because that is when a child is alone with a hot appliance and nobody to ask. The core pain is not pressing buttons, it is the judgment call: how long, what power, when to stir, and whether the bowl is too hot to grab, which is where frozen centers and burns come from. My pick is "show it the food": the microwave reads the package or recognizes the dish, runs the whole multi-step program itself, and uses a thermal camera to stop when the food is actually hot inside and warn when the bowl is too hot to touch, wrapped in a parent-controlled "learner's permit." North star: successful solo cooks per kid per week.

---

## 1. Clarifying Questions

- **Who is building this?** Google, with an appliance partner making the hardware. Google's part is the vision model, the voice, and the parent controls through Family Link.
- **What age is "children"?** I will lay out bands and pick one. Under 7, I would argue kids should not be using a microwave alone at all.
- **Countertop or built in?** Countertop. Over-the-range microwaves are mounted at adult head height, and kids reaching up to pull out hot liquid is a classic scald injury. Part of my answer is simply putting it at kid height.
- **Region and price?** US first, around $250, roughly double a basic microwave, in the range of a "smart" one.
- **Goal?** Show what Gemini can do in the home, and give parents a reason to trust Google with their kids' independence.

---

## 2. Mission and Goal

Mission: help kids build real independence safely. Goal: a 10-year-old can heat their own snack, alone, correctly, without getting burned, and the parent at work does not have to worry.

**Why Google specifically:** Gemini can read any package or recognize a plate of leftovers from a photo, and Family Link already gives millions of parents the controls they trust for their kids' phones, so Google can extend that same trust to the kitchen instead of starting from zero.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Young kids (4 to 8) | Need an adult present anyway. Short, simple tasks. | Should not be solo cooking. Design for "can't start it alone," not for use. |
| **After-school solo kids (9 to 12)** | Home alone or with a younger sibling for 1 to 3 hours. Hungry, impatient, capable but no judgment yet. | **Chosen. Alone with heat, highest risk, and old enough to really use it.** |
| Teens (13 to 17) | Basically adults in the kitchen. | Lowest need. They can use a regular microwave. |
| Parents | Buyers. Want peace of mind and fewer frantic texts. | The buyer I sell to, but the kid is the user I design for. |

**Why 9 to 12:** the gap between ability and judgment is biggest here. They can press "5:00, start" perfectly. They cannot predict that a burrito needs 2 minutes, a flip, 1 more minute, and a rest.

---

## 4. Persona

**Theo, 10, Chicago apartment.** His mom Dana is an ER nurse whose shift ends at 7 p.m. Theo gets home from the bus at 3:20 and lets himself in with a key on a lanyard. He is proud of it.

**The moment it breaks:** 3:45 p.m., Theo puts a frozen burrito on a ceramic plate. The box says "2 minutes, flip, 1 minute, let stand 2 minutes," in small print on the back. He sets 5 minutes because more is better. One end splits open and the filling is like lava, the middle is still icy. He grabs the plate, it is scorching, he drops it, it breaks, and he burns two fingers. He texts his mom a photo. Dana is in the middle of a trauma case and sees it 40 minutes later.

**What he needs underneath:** competence. He wants to prove he can take care of himself. **What Dana needs:** peace of mind, so that saying yes to his independence does not feel like gambling.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Decide** | Picks food: frozen meal, leftovers, popcorn, a mug of milk. | No idea what time or power. Instructions are small, multi-step, and sometimes missing (leftovers). |
| **Prepare** | Puts it in the microwave. | Wrong container (foil, metal-trim bowl, sealed lids). |
| **Cook** | Hits start, walks away. | Overcooks or undercooks. Does not stir or flip. Popcorn burns. Water can superheat and boil over suddenly. |
| **Take it out** | Opens door, grabs food. | Hot plates, steam burns from lifting a cover, reaching up to a high shelf. |
| **Eat** | Eats. | Food that is cold inside can be unsafe (reheated leftovers should reach 165°F). |

---

## 6. Prioritize Pain Points

**Top pain: the cook decision (time, power, steps) and the hot-container moment.** They are linked: wrong settings create the lava-and-ice food and the scorching plate. Both happen every single day and the harm is a burn.

**Second: wrong containers.** Less frequent, but metal can spark and start a fire, so it needs a hard stop, not a warning.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **"Show it the food" plus thermal finish** | Theo holds the box up to the door camera, or puts the plate in. Gemini reads the instructions or recognizes the dish ("leftover pasta, about one bowl") and runs the full program: power level, the pause to flip ("Flip it over, Theo"), the standing time. An infrared thermal camera inside watches the food and stops when the coldest spot reaches a safe temperature, instead of trusting a timer. When it's done it says "The plate is hot, use the green gripper," and the door stays latched through standing time so steam vents first. | Thermal camera adds cost. Recognition errors on unusual food. Kids may ignore spoken warnings. |
| 2 | **Learner's permit (Family Link)** | Parents set levels. Level 1: only "show it the food" programs and presets, max 3 minutes. Level 2: manual time up to 5 minutes at reduced power. Level 3: full control. Kids move up by doing successful cooks, and the parent approves. Dana gets a quiet notification: "Theo heated mac and cheese, 2:10, done safely." | Kids feel babied. Parents forget to level up. Notifications become noise. |
| 3 | **Moonshot: a microwave that heats the food, not the plate** | Normal microwaves spray energy from one magnetron and hope the turntable evens it out, which is why you get hot edges and frozen middles. Solid-state RF chips (the same kind of chips used in cell towers) can aim energy at specific zones and adjust many times per second. Paired with the thermal camera and a small model running on device, the oven sees the cold spot and sends energy there, so no flipping or stirring is needed, and it can avoid heating the dish itself. The plate comes out warm, not scorching. | Expensive today and only in a few premium ovens. Needs real cooking R&D. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Learner's permit (software, mostly built on Family Link) | **"Show it the food" plus thermal finish (winner)** |
| **Low impact** | | Solid-state targeted heating (moonshot, beautiful but expensive) |

**Picking "show it the food" with thermal finish, bundled with the learner's permit.** Why:

- **It removes the decision kids are worst at.** Theo does not need to read small print or guess. The microwave knows, and stops on temperature, not on a timer he set wrong.
- **It fixes the burn at the source.** Knowing when food is hot also tells you when the container is hot, so the warning about the plate is real, not generic.
- **The permit is what sells to the parent.** Dana is the buyer. "He can only run safe programs until you say so" is the sentence that gets the purchase.
- **It works for leftovers.** Grandma's lasagna has no barcode. A vision model that recognizes "a bowl of pasta" is where Gemini beats a barcode database.

**What I would ship first from the moonshot:** nothing in the heating hardware yet. But the thermal camera I am already shipping is the sensor that targeted heating needs, so version 1 quietly builds the data on where food stays cold.

**Hardware basics I would include anyway:** countertop at kid height, a metal detector that refuses to start, and a silicone tray with handles that stays cool.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Successful solo cooks per kid per week (North Star)** | Cooks by a kid profile that reached target temperature, finished without a parent override, and with no incident report / Active kid profiles / Weeks | Kids actually feeding themselves safely. Capability, not just usage. |
| Guided start rate | Cooks started with "show it the food" / All kid cooks | Whether kids use the safe path or route around it. |
| First-try success | Guided cooks where the kid did not restart or add time / Guided cooks | Recognition and program quality. |
| Permit progression | Kids moving up a level in 60 days / Kids at level 1 | The independence story, and the parent's trust growing. |
| Parent notification satisfaction | Parents who keep notifications on after 30 days / Parents who started with them | Peace of mind without nagging. |
| **Guardrails** | | |
| Burn or incident reports | Incidents reported in app / Active kid profiles per month | The outcome that matters most. |
| Under-temperature finishes | Cooks ended by the kid before target temperature / Kid cooks | Kids opening the door early and eating cold-center food. |
| Metal starts blocked | Start attempts blocked for metal / Start attempts | Should trend down as kids learn. Rising means a confusing design. |
| Recognition errors | Programs where Gemini identified the wrong food (parent or kid flag) / Guided cooks | Trust in the core feature. |

---

## 10. Risks and Launch

**Risks:**
- **False confidence.** A kid trusts the microwave and stops paying attention. Mitigate: the microwave narrates the why ("Flip it so the middle heats too"), so kids are learning, not just obeying. By level 3 they should not need it.
- **Child privacy.** A camera pointed at food in a kid's home. Mitigate: recognition on device, no images leave the appliance, no faces captured (camera points inward), and COPPA-compliant consent through Family Link.
- **Cost.** Thermal cameras add to price. Mitigate: start with a low-resolution thermal sensor, which is enough to find cold spots.

**Launch:**
- **Beta:** 300 families with working parents and kids 9 to 12, in 3 metros, recruited through after-school programs. 8 weeks. Watch incident reports, permit progression, and what kids actually cook.
- **Channel:** sold through Best Buy and the Google Store as a "first kitchen" product, alongside Family Link.
- **Then:** open the recognition and thermal finish to adults as a premium microwave feature. Adults have frozen-middle burritos too.

---

## Wrap-Up

I designed for after-school kids 9 to 12 like Theo, alone with a hot appliance and no judgment yet about time, power, or hot containers. The insight: kids can press the buttons fine, they just cannot make the decision, so the microwave should make it. The pick is "show it the food": Gemini reads the package or recognizes the dish, runs every step, and a thermal camera stops on real temperature and warns about the hot plate, all inside a Family Link learner's permit that sells it to the parent. The moonshot is solid-state heating aimed at the cold spot, and the thermal camera is the first step toward it. North star: successful solo cooks per kid per week, with burn reports as the guardrail.

---

## Likely follow-ups

- **"How is this different from a smart microwave with barcode scanning?"** Barcodes cover packaged food, and the scorching plate problem is about every food. Recognition handles leftovers, and the thermal finish means we stop on the food's actual temperature, not the box's estimate.
- **"What if the kid just wants popcorn and finds this annoying?"** Popcorn is a one-tap preset at level 1 with a sound sensor that stops when popping slows. The safe path has to also be the fastest path, or kids route around it.
- **"Would you ever let a kid under 9 use it?"** Only with a parent present, using a "co-cook" mode the parent starts from their phone. I would not design a solo flow for that age.
