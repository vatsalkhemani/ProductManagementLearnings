# Design a garage door opener.

## The answer in one breath

Phone-controlled openers already exist (Chamberlain's myQ, for example), so "open it from your phone" is not the answer. I would design for families with an attached garage and a quiet car: a hybrid, an EV, a push-button-start car, or a remote start on a cold morning. For them the garage is where a car left running can quietly fill the house with carbon monoxide, and today's "smart" auto-close feature can make it worse by sealing the garage. My pick is an opener that watches the garage: the motor unit on the ceiling gets a CO sensor and a camera, so it refuses to close on a running car, opens and sounds the alarm through every Google speaker in the house if CO rises, and confirms the door is really shut every night. North star: verified-safe nights per household.

---

## 1. Clarifying Questions

- **Who is building this?** Google, through Google Home and Nest, with an opener maker for the motor and rails. Google's part is the sensing, the camera intelligence, and the home integration.
- **Retrofit or new install?** Retrofit kit that replaces or upgrades the ceiling unit, since most homes already have an opener that works.
- **Which users?** Open. I will segment and pick.
- **What is the goal?** I will propose safety and security over convenience, since convenience is already well served.
- **Region?** US, where most single-family homes have a garage, and cold-climate states where people warm up cars in the garage.

---

## 2. Mission and Goal

Mission: a home that looks after the people in it. Goal: the garage is never the most dangerous room in the house: no car running in a sealed garage, no door left open overnight, and the family knows it.

**Why Google specifically:** Google Home already reaches millions of homes with cameras and speakers, Gemini can now describe what a home camera sees, and Android Auto and Android Automotive can tell when a car arrives, so Google can connect the car, the garage and the house in a way a standalone opener company cannot.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Commuting homeowners | Want the door to open as they pull in. | Served today by phone apps and car buttons. Low pain. |
| Families managing access | Teens, dog walkers, babysitters, deliveries. | Real, partly served by smart locks and in-garage delivery programs. |
| **Households with quiet cars and attached garages** | Hybrids, EVs, keyless push-button cars, remote starters. The car can be on without anyone noticing. | **Chosen. Rare but fatal risk, invisible to the user, and getting more common as cars get quieter.** |
| Older adults living alone | Forgetfulness, mobility. | Overlaps heavily with my pick. The same feature protects them. |

**Why this segment:** most pain (the CDC estimates more than 400 Americans die from accidental CO poisoning each year, and news investigations have linked dozens of deaths to keyless cars left running in garages), easiest to reach (sold through the Google Home ecosystem and insurers), most likely to spread (one near miss story gets shared by every neighbor).

---

## 4. Persona

**Grace, 44, physical therapist in Minneapolis.** She drives a hybrid, lives in a house with an attached two-car garage, and has a 3-year-old, Leo. Last winter she set her opener's "auto-close after 5 minutes" feature after leaving the door open overnight twice.

**The moment it breaks:** A January evening, -10°F. Grace pulls in, Leo has fallen asleep in his car seat. She carries him inside, juggling her bag and his boots, and the hybrid is silent, so she does not notice it is still on. The door auto-closes 5 minutes later. Two hours later the hybrid's battery runs low and the gas engine starts quietly in the sealed garage, right below Leo's bedroom. In this story, a CO alarm in the hallway catches it at midnight. Many homes don't have one near the garage.

**What she needs underneath:** confidence that the house is looking out for her family on the nights she is too tired to. She does not want another app to check. She wants to not have to think about it.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Arrive** | Pulls in, carries kids and bags. | Hands full, distracted. Quiet car gives no "still on" cue. |
| **Close up** | Door closes, by button or auto-close. | The opener closes no matter what is in the garage, including a running engine. |
| **Night** | House asleep. | Nobody knows if the door is actually closed (a sensor said closed, but it bounced back up). Nobody knows the air in the garage. |
| **Morning** | Warms the car up with remote start. | Many people remote start in a closed garage, and exhaust seeps into the house. |
| **Away** | Traveling. | "Did I close the garage?" anxiety. Packages, theft. |

---

## 6. Prioritize Pain Points

**Top pain: a running car in a closed garage.** Rare, but the severity is death, and the user cannot see it coming because the car is quiet and the opener is blind. **Second: not knowing the door's true state overnight,** which is frequent, causes theft, and is the daily reason people would open the app. I will solve the first and use the second as the everyday habit.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **The opener that watches the garage** | The ceiling motor unit gets a CO sensor, a temperature sensor, and a wide camera pointed down, which is the best view in the garage. A small model on the device recognizes "car present and running" from exhaust heat, CO, and whether the car's lights are on. If the car is running, the door will not auto-close and Grace's phone says "Your car is still on in the garage." If CO rises with the door closed, the door opens, the motor unit sounds an alarm, and every Google speaker in the house announces it. | False alarms that open the door at night (security, heat loss). Camera privacy. Older cars give different signals. |
| 2 | **Verified closed, every night** | At 10 p.m., the camera checks the door is really down and nothing is blocking it, and Grace gets nothing at all unless it is open. If it is open: "Garage is open, close it?" One tap on her phone or Pixel Watch, or "Hey Google, close the garage," and the camera confirms it closed. With Android Auto or Android Automotive, the car also tells the opener "engine off" as she leaves. | Notification fatigue. Depends on a good Wi-Fi signal in the garage. |
| 3 | **Wild card: the garage as an airlock for autonomous things** | In 10 years, a lot of what comes into a home will not be a person: autonomous cars, delivery robots, drones. The opener becomes the house's airlock. A Waymo-style car arriving empty gets the door opened, drives in, the opener confirms it parked and plugged in, and closes. A delivery robot gets the door opened two feet, drops the package inside, and the camera verifies it left. Every entry has a short video clip and a reason. | Robots and cars need a standard way to request access. Security of a door anyone's robot can ask to open. Mostly future. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Verified closed (camera plus software) | **The opener that watches the garage (winner, includes verified closed)** |
| **Low impact** | | Airlock for autonomous things (wild card, needs the world to catch up) |

**Picking the opener that watches the garage, with verified closed as its daily habit.** Why:

- **It closes a real, growing gap.** Cars keep getting quieter and openers keep getting more automatic, and those two trends together create the danger. The fix is giving the opener eyes and a nose.
- **The ceiling is the perfect spot.** The opener already has power, a view of the whole garage, and a motor that can open the door. No new device, just a smarter one.
- **The safety feature earns trust, the nightly check earns habit.** A family hears about the CO feature and buys it. They keep using it because every morning they know the door was closed.
- **It fits Google's home.** The alarm reaches every Nest speaker and display, and every phone in the family.

**What I would ship first from the wild card:** verified courier drop. The courier gets a one-time code, the door opens a set height, and the camera confirms the package is inside and the door closed. That is the airlock with a human, and robots can use the same flow later.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Verified-safe nights per household (North Star)** | Nights where at 2 a.m. the door was confirmed closed and no engine was running in the garage / Total household-nights | The promise: the garage was safe and secure all night. Combines the daily habit and the rare life-safety case. |
| Running-engine catches | Times the opener blocked a close or alerted on a running car / Households per month | How often the core feature does its job. |
| Alert response time | Median minutes from "car still on" alert to engine off | Whether alerts work. |
| Left-open fixes | Left-open alerts resolved within 10 minutes / Left-open alerts | The everyday value. |
| 30-day retention | Households with the opener online in week 5 / Households installed | Whether it stays connected (garage Wi-Fi is a real issue). |
| **Guardrails** | | |
| False CO openings | Doors opened for CO with no real CO issue / All CO openings | A garage door opening at 3 a.m. for no reason is a security problem and erodes trust. |
| Missed running engines | Running-engine events found later (by car data or user report) with no alert / All running events | False negatives are the dangerous ones. |
| Alerts per household per week | Total notifications / Households / Weeks | Keep it quiet unless something is wrong. |

---

## 10. Risks and Launch

**Risks:**
- **False alarms open the house.** Mitigate: require two signals (CO rising plus heat or camera sees the car running) before opening, and always alert first and open second within a short delay unless CO is high.
- **Camera in the garage.** Mitigate: video stays on the device by default, only short clips around events are saved, and a physical privacy shutter covers the lens if the family wants.
- **Liability.** "The opener failed and someone got hurt." Mitigate: the opener adds a layer, it does not replace a CO alarm inside the house, and the app says so clearly. Work with UL on certification.

**Launch:**
- **Pilot:** 1,000 households in cold states (Minnesota, Michigan, Wisconsin) with attached garages and hybrid, EV, or remote-start cars, through the Google Store and a partner opener brand. One winter, measuring catches and false openings.
- **Partners:** home insurers, who might discount premiums for verified-safe garages, and automakers on Android Automotive so the car reports its own engine state.
- **Then:** nationwide, then courier drop, then the robot airlock.

---

## Wrap-Up

I skipped phone-controlled opening, which already exists, and designed for families with quiet cars and attached garages, like Grace, where a car left running can fill the house with CO and today's auto-close can seal it in. The insight: cars got quieter and openers got more automatic, and nobody gave the opener eyes. The pick is an opener that watches the garage, with a CO sensor and camera on the ceiling unit that refuses to close on a running car and sounds the alarm through every Google speaker, plus a nightly verified-closed check as the everyday habit. The wild card is the garage as an airlock for autonomous cars and robots, and I would ship verified courier drop first. North star: verified-safe nights per household.

---

## Likely follow-ups

- **"Isn't this a rare event? Why build around it?"** It is rare per household but severe, and getting more common as cars get quieter. And the same hardware does the daily job (verified closed), so the rare case rides on a feature people use every night.
- **"Why not just tell people to buy a CO alarm?"** They should, and most CO alarms are inside the house, not in the garage. Only the opener can open the door and let the gas out. An alarm can only warn.
- **"How do you test it without dangerous setups?"** Lab testing with controlled CO in a test garage, the opener maker's existing safety testing, and certification work with UL. Then field data from the pilot winter, with false openings tracked as closely as catches.
