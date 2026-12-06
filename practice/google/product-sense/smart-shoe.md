# Design a smart shoe.

## The answer in one breath

Most candidates design a smart shoe for runners, and runners already have Garmin, Strava and foot pods. I would design for people with diabetes who have lost feeling in their feet, because they cannot feel a blister forming, and a small wound they never noticed is how most diabetic amputations start. My pick is a smart insole that slips into any shoe, maps pressure and temperature, and warns when one spot has been loaded too long or one foot runs hotter than the other, plus a nightly phone check of the soles they cannot see. North star: protected days per user, meaning days the insole was worn for most of the day and every warning was dealt with.

---

## 1. Clarifying Questions

- **Who is building this?** Google, through Fitbit and Pixel Watch, with a shoe or insole partner. Google does not need to make shoes.
- **Shoe or insole?** I will push on this: a "smart shoe" forces people to replace footwear they already depend on, like work boots. I will assume the smart part can be an insole that fits any shoe.
- **Which user?** Wide open. I will segment and pick.
- **Consumer or medical?** I will aim for a medical-grade wellness product sold through doctors and insurers, because that is where the stakes and the willingness to pay are.
- **Region?** US first. About 38 million Americans have diabetes, and a large share develop nerve damage in their feet.

---

## 2. Mission and Goal

Mission: help people keep their bodies working and their lives on track. Goal: catch foot damage before it becomes a wound, for people who cannot feel it coming.

**Why Google specifically:** Google owns Fitbit and Pixel Watch for alerts on the wrist, Health Connect on Android to share data with doctors, and has already built medical-grade AI screening for diabetic eye disease, so diabetic foot care is the natural next step for Google Health.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Runners and athletes | Want pace, form, injury prevention. | Well served by watches and foot pods. Low pain, crowded market. |
| Older adults at fall risk | 1 in 4 adults over 65 falls each year. Gait changes predict falls. | Strong, but they rarely wear the same shoes all day and in-home sensing may do better. |
| On-your-feet workers | Nurses, warehouse pickers, retail. Sore feet, fatigue. | Real but mostly comfort, not harm. |
| **People with diabetic neuropathy** | Lost protective feeling in their feet. Blisters and pressure sores go unnoticed and become ulcers. | **Chosen. Highest stakes (amputation), clear clinical early warning signals, and someone (insurers) pays.** |

**The rule out loud:** most pain (losing a foot), easiest to reach (podiatrists, endocrinologists, insurers), and most likely to spread (once a doctor prescribes it, they prescribe it to every similar patient).

---

## 4. Persona

**Ramón, 56, order picker at a distribution warehouse outside Columbus, Ohio.** Type 2 diabetes for 14 years. He walks roughly 10 miles a shift in steel-toe boots. His feet feel numb and tingly, and he has gotten used to it. He has a wife and two kids in community college, and his health insurance comes from this job.

**The moment it breaks:** Friday, after a double shift. He takes off his boot and his sock is stuck to his heel with dried blood. A seam inside the boot rubbed the same spot for two days. He never felt a thing. It becomes an ulcer, he is off work for six weeks wearing a special boot, and his podiatrist says the word amputation for the first time.

**What he needs underneath:** control over his own body, and keeping his job. His feet have stopped warning him, and he needs something that warns him instead, without making him feel like a patient on the warehouse floor.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Put on shoes** | Boots on at 5:30 a.m. | Cannot feel a pebble, a bad fold in the sock, or a seam. |
| **During the day** | Walking, standing, squatting. | Pressure builds on the same spot for hours. No pain signal tells him to shift. |
| **Notice damage** | Evening, shoes off. | Cannot easily see the soles of his own feet. Small wounds go unnoticed for days. |
| **Get care** | Podiatrist visit every few months. | Problems are found late, when they are already ulcers. |
| **Recover** | Weeks off his feet. | Lost wages, job risk, high chance it comes back. |

---

## 6. Prioritize Pain Points

**Top pain: during the day, pressure building with no warning.** That is where the damage is made, and where an alert can still change the outcome. **Second: noticing damage at night**, because catching a wound on day 1 instead of day 5 is the difference between a bandage and an ulcer. Both are worth solving together, and one is cheap.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Pressure and temperature insole** | A thin insole with pressure sensors and temperature sensors fits into any shoe, including work boots. Two signals matter. First, sustained pressure on one spot for too long, so his Pixel Watch or Fitbit buzzes: "Left heel loaded 45 minutes, shift your weight." Second, temperature: a spot on one foot that runs about 2°C (4°F) hotter than the same spot on the other foot is a known early sign of inflammation before a wound. That triggers "Check your left heel tonight." Data goes to his podiatrist through Health Connect. | Battery life across a 12-hour shift. Alert fatigue. Insole durability under 10 miles a day. |
| 2 | **Nightly sole check with the phone** | At night, Ramón props his phone on the floor and holds each foot above the camera for a few seconds. Gemini on device compares tonight's image with past nights and flags redness, blisters, calluses, or cuts: "There is a red spot on your left heel that wasn't there yesterday." | Lighting and skin tone variation (has to be tested across skin tones). People skip it. Not a diagnosis. |
| 3 | **Moonshot: a shoe that moves the pressure for you** | Instead of telling Ramón to shift his weight, the shoe does it. The midsole is a grid of small cells that can change stiffness, using soft robotics or materials that change firmness with a small current. A small model running on the insole chip watches the pressure map and softens the cell under a hot spot while firming the ones around it, spreading the load in real time. Every few months, his pressure history also drives a 3D-printed custom insole. | Power hungry. Durability under heavy loads. Medical device approval. Years of R&D. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Nightly sole check (software only, phone he owns) | **Pressure and temperature insole (winner)** |
| **Low impact** | | Self-adjusting midsole (moonshot) |

**Picking the insole as the hero, with the nightly sole check as its companion.** Why:

- **It works where the damage happens:** during the shift, in his own boots. A smart shoe would mean replacing his steel toes, which his job requires.
- **It replaces the missing sense.** His nerves stopped sending warnings. The insole sends them to his wrist instead.
- **The temperature signal is clinically grounded.** It is not a made-up score, it is a known warning sign doctors already use with manual thermometers at home.
- **The nightly check is cheap, catches what the insole misses** (a cut from stepping on something barefoot), and gives the doctor a visual record.

**What I would ship first from the moonshot:** the 3D-printed custom insole made from his own pressure map. It is passive, durable, approvable, and it uses data the smart insole is already collecting.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Protected days per user per month (North Star)** | Days where the insole was worn 6+ hours and every high-priority alert was acted on within 30 minutes / Active users | Whether his feet are actually being watched and warnings change behavior. Leads the real outcome. |
| Ulcer rate (outcome) | New foot ulcers per 100 enrolled users per year, vs matched patients without the insole | The thing we exist to prevent. Lagging, measured with partner clinics. |
| Wear time | Average hours worn per day | No wear, no protection. |
| Alert action rate | Pressure alerts followed by a weight shift within 5 minutes / Pressure alerts | Whether alerts are useful and trusted. |
| Nightly check completion | Nights with a sole check / Nights in period | Habit for the companion feature. |
| **Guardrails** | | |
| Alerts per day | Average buzzes per user per day | Cap it. Too many and he turns them off forever. |
| Missed warnings | Ulcers where no alert or flag fired in the prior 14 days / All ulcers | False negatives. These hurt most. |
| Skin issues from the insole | Reports of irritation caused by the insole itself / Users | The product must never be the cause. |

---

## 10. Risks and Launch

**Risks:**
- **Alert fatigue.** If the watch buzzes all shift, Ramón turns it off. Mitigate: start with only the highest-confidence alerts, cap daily buzzes, and use a weekly summary for the rest.
- **False reassurance.** "No alerts" might make him skip his own foot check. Mitigate: the nightly check stays part of the routine, and the app says plainly that it supports care, it does not replace the podiatrist.
- **Regulation.** Claims about preventing ulcers make it a medical device. Mitigate: launch with clinical partners, go through FDA clearance for the temperature warning, and position early features as monitoring.

**Launch:**
- **Pilot:** 500 patients with neuropathy through two podiatry networks and one large employer health plan with warehouse workers. 6 months, measuring alerts, wear time, and early ulcer rates.
- **Pay:** insurers and employers. Medicare already pays for remote patient monitoring, and an ulcer that leads to surgery costs far more than a year of insoles.
- **Expand:** older adults at fall risk using the same gait data, then everyday comfort insoles for workers.

---

## Wrap-Up

I skipped runners, who are well served, and designed for people with diabetic neuropathy like Ramón, whose feet no longer warn them. The insight: the damage happens silently during the day, and the body's alarm is broken, so the shoe has to become the alarm. The pick is a pressure and temperature insole that fits his work boots and buzzes his watch, plus a nightly phone check of the soles he cannot see. The moonshot is a midsole that shifts pressure by itself, and I would ship the custom 3D-printed insole first. North star: protected days per user, with alerts per day and missed warnings as guardrails.

---

## Likely follow-ups

- **"Why not just a smart sock?"** Socks get washed daily and wear out, so the electronics either die or need removing. An insole stays in the boot, charges at night, and lasts months.
- **"How do you know an alert is right?"** I would set the thresholds with podiatrists, then test on a labeled set of patients whose ulcers we know about, and measure how many we would have flagged in the two weeks before. Missed warnings matter more than extra ones, but extra ones are capped.
- **"Who pays?"** Insurers and employers, because a single ulcer can mean weeks of lost work and expensive treatment. Ramón should not pay out of pocket.

---

## Connect to my shipped work

The alert design comes straight from Daily Brief and the proactive work in M365 Copilot mobile, where we learned that a bad nudge trains a permanent opt-out, so we started narrow, capped frequency, and measured opt-outs before ramping. A buzz on Ramón's wrist is a nudge with much higher stakes, so the same rule applies: fewer, better alerts, and opt-out rate as a guardrail from day one.
