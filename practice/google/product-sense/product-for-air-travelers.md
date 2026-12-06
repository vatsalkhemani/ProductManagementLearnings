# Design a product for air travelers.

## The answer in one breath

Most answers go to frequent business flyers, who already have airline apps, lounges and status. I would design for older parents flying internationally alone to visit their children abroad, like a mother flying Indore to Seattle through Doha, because they face the hardest airports in a language they don't read, often with no mobile data, while their kids watch a flight tracker at 3 a.m. and can do nothing. The core pain is the connection: a delayed inbound flight, a gate change, signs and announcements they can't follow. My pick is a guided journey: an offline, step-by-step airport guide in the traveler's own language that speaks every turn and knows every gate change, plus a family co-pilot view for the child back home. North star: guided connections made on time.

---

## 1. Clarifying Questions

- **Who is building this?** Google, through Google Maps, Google Flights, Translate and Gemini.
- **Which air travelers?** Very broad. I will segment and pick.
- **Which part of the trip?** Booking, airport, in flight, arrival. I will look at the whole journey and focus where it hurts most.
- **Phone or something else?** Phone first, since almost every traveler has one, with a paper fallback.
- **Region?** I will pick a corridor: India to the US through Gulf and European hubs, one of the busiest family travel routes in the world.

---

## 2. Mission and Goal

Mission: help everyone get where they are going. Goal: a first-time international traveler who does not speak English well gets through their connection alone, on time, and without panic, and their family knows they are okay.

**Why Google specifically:** Google has indoor maps for major airports in Maps, live flight and gate data through Google Flights, Translate in well over 200 languages, and Gemini Nano that can run on supported phones without a connection, and Android is over 90% of phones in India, so it can guide this traveler end to end where no airline app can.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Frequent business flyers | Know airports, have status and apps. | Well served. Low pain. |
| Families with small kids | Strollers, security, boredom. | Real pain, but they travel with another adult and usually speak the language. |
| Travelers with disabilities | Wheelchair assistance, missed handoffs. | Very important. Partly served by airline assistance programs. |
| **Older parents flying alone to visit children abroad** | 60 to 75, first or second international trip, limited English, often no roaming data, a connection in an unfamiliar hub. | **Chosen. Highest anxiety, real risk of missed connections, and a family on the other end who would gladly set it up for them.** |

**Why this segment:** most pain (alone, lost, scared), easiest to reach (the adult child books the ticket and installs the app), most likely to spread (Indian family WhatsApp groups pass these tips around constantly).

---

## 4. Persona

**Sushila, 67, retired schoolteacher from Indore.** She speaks Hindi and some English. She is flying to Seattle to meet her new granddaughter, on Qatar Airways through Doha. Her son Vikram booked everything and printed a page of instructions.

**The moment it breaks:** Her flight into Doha lands 50 minutes late, leaving 1 hour 10 minutes to connect. The gate on Vikram's printout has changed. Announcements are in Arabic and English, fast. The boards are a wall of codes. Her phone has no data because she didn't buy a roaming plan, and the airport Wi-Fi login page confuses her. She follows a crowd that turns out to be going to a different terminal. Meanwhile, in Seattle at 3 a.m., Vikram refreshes a flight tracker and has no idea where his mother is.

**What she needs underneath:** dignity and calm. She does not want to look lost or helpless in front of strangers, and she does not want to be a worry. **Vikram needs** to know she is okay.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Prepare** | Son books, prints instructions. | Instructions go stale the moment anything changes. |
| **Departure airport** | Check-in, security, immigration in her home country. | Mostly manageable, home language, family dropping her off. |
| **Connection** | Lands at a foreign hub. | Delays, gate changes, signs in other languages, no data, long walks, transfer security. **Hardest moment.** |
| **In flight** | 14 hours. | Forms to fill (customs declaration), meals, not knowing what's next. |
| **Arrival** | US immigration and baggage. | Questions in English, finding her son, confusing exits. |

---

## 6. Prioritize Pain Points

**Top pain: the connection.** It is where things change in real time, where language is the biggest barrier, and where a mistake means a missed flight in a country where she knows no one. **Second: arrival immigration,** which is stressful but has staff, signs, and a line to follow. The fix for the connection also helps arrival, since the guide covers the whole trip.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Guided journey, offline and in her language** | Before the trip, Vikram adds her flights in Google Maps or a Gemini "trip for someone else" flow. The phone downloads an offline pack: indoor maps for each airport, the steps, and a Hindi voice. In Doha, the phone speaks: "Walk straight, then take the escalator on your right to Transfers." Gate changes come in through the airport Wi-Fi or even SMS, and the route updates. A "show to staff" card appears in English and Arabic: "I am connecting to QR 719 to Seattle, gate C12. Please help me." | Indoor positioning is imprecise without Wi-Fi. Battery after a long flight. Gate data must be live. |
| 2 | **Family co-pilot** | Vikram sees a simple view: "Landed Doha. At transfer security. Walking to gate C12, 14 minutes away, boarding in 35." He can record a voice note ("Ma, you're doing great, the gate is close"), and it plays for her. If she has not moved toward the gate in time, he is alerted, and the card nudges her to show it to staff. | Location sharing needs consent and a clear end time. Works only when the phone has some connection. |
| 3 | **Moonshot: a guide who walks with her** | With Project Astra-style live AI through the phone camera, or later Android XR glasses, Sushila just points her phone at the board and asks in Hindi, "Which way is my flight?" Gemini reads the board, finds her flight, and answers "Gate C12, follow the yellow signs on your left." With glasses, arrows appear on the floor. In airports that run autonomous wheelchairs (Tokyo Haneda has tested them), the guide could book one that drives her to the gate. | Needs data or a strong on-device model. Glasses are years away for her. Camera use in security areas has rules. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Family co-pilot (mostly Maps location sharing plus flight status) | **Guided journey, offline (winner, with co-pilot bundled)** |
| **Low impact** | | Live camera guide and glasses (moonshot) |

**Picking the offline guided journey with the family co-pilot.** Why:

- **Offline is the whole game.** The moment she needs help most is the moment she has no data. A guide that only works online fails exactly where it matters.
- **It speaks, so she does not need to read.** Turn-by-turn in Hindi is something she already trusts from Google Maps driving directions back home.
- **The son sets it up.** She does not need to learn anything. Vikram adds the trip in 2 minutes. That makes distribution easy: target the adult children.
- **The co-pilot turns the son's worry into help,** and that is the testimonial that spreads.

**What I would ship first from the moonshot:** "point at the board" with Gemini on the phone, using the airport Wi-Fi. Reading a departures board and answering "where is my flight" is a narrow, testable task.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Guided connections made on time (North Star)** | Guided connections where the traveler boarded their onward flight / Guided connections started | Whether the guide got her through the hardest part. |
| Offline pack readiness | Trips with the offline pack downloaded before departure / Trips set up | The thing that makes the rest work. |
| Time to gate | Median minutes from landing to arriving at the gate, guided vs similar unguided travelers | Whether guidance is faster than following crowds. |
| Staff card use | Trips where the "show to staff" card was opened / Guided trips | The fallback is being used when needed. |
| Co-pilot adoption | Trips where a family member opened the co-pilot view / Trips set up for someone else | The family half of the product. |
| Repeat setups | Families who set up a second trip within 12 months / Families who set up one | Trust, and what the family tells others. |
| **Guardrails** | | |
| Wrong-direction guidance | Trips where the traveler was routed to the wrong gate or terminal / Guided trips | One wrong turn in a big hub can cost the flight. Must be near zero. |
| Battery drain | Battery used per hour of active guidance | A dead phone mid-connection is worse than no guide. |
| Location sharing left on | Trips where sharing stayed on 24 hours after arrival / Trips | Privacy. Sharing must end on its own. |

---

## 10. Risks and Launch

**Risks:**
- **Bad indoor position.** Airport GPS is weak. Mitigate: step-by-step landmarks ("after the duty-free shop, turn right") rather than a moving dot, and the phone asks "Do you see the yellow sign for Transfers?" to confirm progress.
- **Stale gate data.** Mitigate: pull from airline and airport feeds through Google Flights, and always tell her to check the gate on the screen near the gate when she arrives.
- **Privacy and consent.** Mitigate: she agrees to sharing during setup in her language, and it turns off automatically after arrival.

**Launch:**
- **Pilot corridor:** India to the US and UK through Doha, Dubai, Frankfurt and London, in Hindi, Gujarati, Tamil, Telugu and Punjabi. Distribute through Google Maps and Google Flights when a booking is made for "someone else."
- **Partners:** Qatar Airways and Emirates for live gate data and staff awareness of the card.
- **Then:** other big family corridors (Mexico to the US, Philippines to the Middle East), then the camera guide.

---

## Wrap-Up

I skipped frequent flyers and designed for older parents flying alone to visit their kids abroad, like Sushila, who face foreign hubs with no data and no English while their kids worry at 3 a.m. The insight: the connection is where everything changes in real time, and that is exactly where she has no data, so the guide has to work offline and speak her language. The pick is an offline guided journey in Google Maps with a show-to-staff card, plus a family co-pilot for the child back home. The moonshot is a live camera guide that reads the board for her, and I would ship "point at the board" first. North star: guided connections made on time.

---

## Likely follow-ups

- **"Why not let the airline do this?"** Her trip often spans two or three airlines and three airports, and no single airline app covers that. Google is neutral and already has maps for all of them.
- **"How do you make money?"** It strengthens Google Flights and Maps for an underserved, very large group, and later it can earn from airport services (wheelchairs, lounges) booked through it. It is a trust product first.
- **"What if her phone dies?"** Setup prints a one-page backup with the staff card and her flights. And the guide has a low-power mode that only speaks at turns.

---

## Connect to my shipped work

I made Record offline-first in M365 Copilot: recording works without internet, saves locally, and uploads when reconnected, because enterprise users in transit and the field could not count on a connection, and ChatGPT and Granola needed one at capture time. The same call decides this product. The traveler's worst moment is exactly when she has no signal, so offline is the feature, not a fallback.
