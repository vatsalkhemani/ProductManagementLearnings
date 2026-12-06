# Redesign the city park experience.

## The answer in one breath

I would redesign the park for people who are new to a neighborhood or quietly isolated, because a city park is full of recurring social life (pickup soccer, run clubs, tai chi, chess tables) that is completely invisible to anyone who isn't already in it. For Google this is an information problem: the park is one of the least organized places in the city, a green blob on Maps with a few reviews about parking. My pick is **Join In**, a layer in Google Maps that shows the open, recurring activities in a park, who they are for, and lets you tell the organizer "I'm coming for the first time." The north star is newcomers who come back to the same activity within four weeks.

---

## 1. Clarifying Questions

- **Who is building this, the city or Google?** I'll assume Google, working through Maps, with cities and park conservancies as partners. That changes the question from "build better benches" to "what does Google know or could know that makes the park better to use."
- **Which parks?** Large and mid-size urban parks in US cities first (think Humboldt Park in Chicago, Fairmount Park in Philadelphia, Prospect Park in Brooklyn), where there is a lot of informal activity.
- **Physical or digital?** Both are on the table, but Google's leverage is digital, so the hero should be digital with light physical touchpoints.
- **What is the goal?** I'll assume more people using parks, and more of them coming back, rather than revenue. For Google the business case is engagement and trust in Maps for "what should I do" moments, not ads in the park.
- **Is safety in scope?** Yes as a constraint on anything social. I won't design anything that shows where a specific person is.

---

## 2. Mission and Goal

Google's mission is to organize the world's information and make it useful. Maps' job is to help you explore the real world. **Goal: make the social life of a park findable, so someone who doesn't know anyone can walk into it with a reason and a welcome.**

**Why Google in particular:** a city could build an events page, and some do, but nobody visits it. Maps is where people already decide where to go (2B+ users), and it already has the raw pieces: Popular Times crowd patterns per place, Local Guides who contribute updates, Business Profiles that organizers could claim, Street View of the paths, and Gemini to turn messy posts and flyers into clean listings. Meetup, Eventbrite and Facebook Groups have events, but they live off the map and mostly cover formal, ticketed things. The pickup game that has happened at the same field every Saturday for nine years is in none of them.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Families with young kids | Weekends, playgrounds, picnics | Heaviest users already. Well understood, and their needs are mostly physical (shade, restrooms). |
| **Newcomers and the quietly isolated** | **Moved to the city in the last year, remote workers, recent grads, empty nesters, recent retirees. Want people, don't have an entry point.** | **Chosen. Most underserved, large, and Google can uniquely help. Roughly 1 in 12 Americans moves each year, and the 2023 US Surgeon General advisory put loneliness at about half of adults.** |
| Organizers of recurring activities | The person who brings the cones every Saturday | Critical supply side. I design for them second, because without listings nothing works. |
| Older adults | Walking groups, benches, accessibility | Strong overlap with my pick, and a phase 2 filter (accessible paths, seating). |
| Teens | Courts, skate parks, nowhere else to go | Real need, but minors plus "meet strangers" is a safety design of its own. Out of scope for v1. |

**Why newcomers:** most pain times easiest to reach times most likely to spread the word. They search Maps constantly in their first months ("parks near me", "things to do"), the cost of the problem is real loneliness, and someone who finds their Saturday group tells everyone how.

---

## 4. Persona

**Daniel, 29, a UX researcher who moved from Austin to Chicago three months ago for a remote job.** He lives in Logan Square, works from his kitchen table, and knows two people in the city.

**The moment it breaks:** Saturday, 9:40am. He walks through Humboldt Park and sees about 20 people playing pickup soccer on the east field. Mixed ages, some in jerseys, clearly a regular thing. He played in college. He stands at the touchline for six minutes trying to work out whether it's an open game or a league, whether he needs to know someone, and who to even ask. Nobody looks up. He walks home, opens Maps, and the park page tells him the lagoon is "beautiful" and the street parking is "tough."

**The need underneath:** belonging without the risk of rejection. Daniel isn't shy about soccer. He is afraid of being the stranger who walks up uninvited. What he needs is permission: a signal that says "this is open, newcomers come all the time, just show up at 9."

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Discover** | Looks for something to do | Maps shows the park as a place, not as a set of activities. Recurring games, classes and clubs are invisible. |
| **Evaluate** | Sees something that might fit | Can't tell if it's open, what level, what to bring, whether it's still happening. |
| **First arrival** | Walks up | The most awkward 60 seconds in city life. No name to ask for, no signal he's expected. |
| **During** | Plays, chats | Mostly fine once he's in. Physical gaps (water fountain broken, restroom locked) are annoying, not fatal. |
| **Return** | Next Saturday | Did it move because of the rain? Is it still on in November? No way to follow it. |

---

## 6. Prioritize Pain Points

**Top pain: Discover plus Evaluate.** If Daniel can't see the activity or can't tell it's open to him, nothing else matters. **Second: First arrival.** It's the moment where interest turns into a regular or into a walk home, so the product has to reach into that minute, not stop at a listing. Return comes for free if the first two work, as long as listings stay fresh. Physical amenities matter but cities own them, so I'd handle them with data (a reliable Park Profile), not as the hero.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Join In: open activities on the map** | Park pages in Maps get an "Activities" tab: recurring things with a day, time, spot on the map, level, "newcomers welcome" flag and a "last confirmed" date. Organizers claim an activity like a Business Profile and confirm it weekly with one tap. Gemini drafts listings from what already exists (a club's Instagram, a flyer photo, a city calendar) for the organizer to approve. A first-timer can tap **"I'm coming for the first time"**, and the organizer gets a heads-up ("Daniel, first time, played in college") and can reply "look for the orange cones, ask for Marco." | Supply cold start. Stale listings ("nobody was there") kill trust fast. Some groups don't want to grow. |
| 2 | **Park Profile: the park as a real place in Maps** | Every large park gets structured, fresh data: restrooms and whether they're open now, working water fountains, shaded areas, lit paths after dark, accessible routes, courts and fields. Sources: city 311 and parks department feeds, Local Guides check-ins, and Gemini reading Street View and user photos. | Data decays. City feeds are inconsistent. Useful, but it improves the visit more than it creates one. |
| 3 | **Wild card: the park that explains itself** | Point your phone (or, later, Android XR glasses) at what's happening in front of you and ask, Project Astra style, "what's this and can I join?" Gemini recognizes the *activity and the place*, never the people: "This looks like the Saturday pickup on the east field. It's listed as open, all levels, Marco organizes, it runs until noon." Then one tap sends the first-timer note. It turns Daniel's six minutes at the touchline into ten seconds. | Must never identify faces or individuals, only match the scene to a listing at that spot and time. Wrong matches feel creepy. Glasses adoption is early. |

**Does this exist today?** Partly. Maps has Popular Times, some events on venue pages, and reviews. Meetup and Facebook Groups cover formal groups off the map. Nobody lists the informal, recurring life of a park on the map, with a first-timer handshake.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Join In (winner)**: a new listing type on existing Profile and Maps infrastructure | Park that explains itself: transformative at the touchline, needs Join In data underneath it anyway |
| **Low Impact** | Park Profile: valuable, incremental, data partnerships | |

**Picking Join In.** It attacks the top pain directly, it uses machinery Google already runs at scale (claimable profiles, Local Guides, crowd data), and it compounds: every confirmed activity makes the park page more useful for the next newcomer. Park Profile is a P1 that rides along, because the same organizers and Local Guides who confirm activities can confirm the restroom is open.

**From the wild card, I'd ship the scene-to-listing match first, but on the phone camera inside Lens, not glasses.** Lens already does "search what you see." Matching "pickup soccer + this field + Saturday 10am" to a listing is a narrow, privacy-safe version that proves the moment before glasses exist at scale.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Newcomers who return (North Star)** | Users who tap "I'm coming for the first time" and then check in at the same activity again within 28 days / Users who tap "I'm coming for the first time". A check-in is a tap on "I'm here," or, for users who opted into Maps Timeline, a visit to that spot during the activity's hours | Whether a first visit became belonging. One visit is curiosity; a second one is a regular. |
| Fresh listings per park | Activities confirmed by the organizer in the last 14 days / Parks in launch cities | Supply health. A stale map is worse than an empty one. |
| View to "I'm coming" rate | First-timer taps / Activity listing views | Whether listings give enough confidence to commit. |
| Organizer response rate | First-timer notes answered within 24 hours / Notes sent | The handshake that makes the first minute less awkward. |
| **Guardrails** | | |
| "Nobody was there" rate | Reports of a missing activity / First-time arrivals | Trust in listings. Above a few percent, people stop believing the tab. |
| Safety and harassment reports | Reports per 1,000 first-timer notes | The social layer must not become a way to target people. |
| Organizer churn | Organizers who unclaim or stop confirming within 60 days / Organizers onboarded | Are we burying volunteers in notes from strangers? |

---

## 10. Risks and Launch

**Risks:**
- **Organizers get overwhelmed or their group changes character.** Mitigate: organizers set capacity and level, can pause first-timer notes, and can list as "regulars only" (visible but not open). It's their activity, not Google's.
- **Safety.** Mitigate: no live location of any person, ever. First-timer notes share a first name and a short line, through Maps, not phone numbers. Activities for minors aren't listable in v1.
- **Stale data.** Mitigate: a listing that isn't confirmed for 21 days greys out and says so. Local Guides get prompted to confirm activities they've been near.

**Launch:**
- **Phase 1:** three cities with dense park life (Chicago, Philadelphia, Austin), seeded by partnering with park conservancies and by inviting the organizers of the 500 most active recurring groups per city. Gemini pre-drafts listings from public posts; the organizer approves before anything goes live.
- **Phase 2:** an A/B test on park pages for users whose location history suggests a recent move (opt-in signal only), measuring newcomers who return and the "nobody was there" rate.
- **Phase 3:** Park Profile data, accessibility filters for older adults, then the Lens scene match.

---

## Wrap-Up

I'd redesign the city park for newcomers and the quietly isolated, because the park already has the social life they're looking for and they can't see it. Daniel stood at a touchline for six minutes and walked home. Join In puts the park's recurring activities on Google Maps with a fresh "last confirmed" date and a first-timer handshake with the organizer, with a Park Profile riding along. The north star is newcomers who come back to the same activity within four weeks, with stale listings and safety reports as guardrails. The long-term version is a park that explains itself when you point your phone at it.

---

## Likely follow-ups

- **"Why would Google care? There's no money here."** It makes Maps the answer to "what should I do this weekend," which is high-intent, recurring usage where Google competes with Instagram and TikTok for local discovery. Revenue can come later from paid classes (yoga, bootcamps) listing in the same tab, clearly labeled.
- **"How do you get organizers to keep listings fresh?"** Make confirming a one-tap weekly notification, and give them something back: a count of first-timers who came and stayed. Organizers want their group to survive; that number is their reward.
- **"Isn't this just Meetup on a map?"** Meetup is for formal, scheduled groups people already search for by name. The value here is the informal, place-bound activity, found at the place, at the moment you're looking at it.
