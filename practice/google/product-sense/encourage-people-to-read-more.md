# Design a product that encourages people to read more.

## The answer in one breath

I would design for lapsed adult readers, people in their late 20s and 30s who read a lot as kids, still call themselves readers, and now finish two books a year. Their problem is not finding books, it is that the phone in their hand at 11 p.m. makes scrolling free and starting a book feel like work. My pick is "swap the scroll": at the moment they open a feed during their own wind-down window, Android offers to drop them right back into their book at the exact page, with "6 minutes left in this chapter," one tap away. North star: share of enrolled users who read on 4 or more days a week.

---

## 1. Clarifying Questions

- **Who is building this?** Google. Android and Google Play Books are the assets I would use, plus Gemini.
- **Read what?** I will assume books, including e-books and print, not articles or posts. Audiobooks count as a related win but the goal is reading.
- **Which people?** Open. I will segment and pick.
- **Business goal?** Engagement for Play Books, and a "digital wellbeing that actually works" story for Android.
- **Region?** US first, where surveys keep showing fewer adults reading for pleasure than a decade ago.

---

## 2. Mission and Goal

Mission: help people spend time on what they say matters to them. Goal: turn some of the time lapsed readers already spend on their phones into reading, so they read on most days again.

**Why Google specifically:** Google owns the moment of temptation, because Android runs on about 3 billion devices and Digital Wellbeing already knows when you are in a wind-down window, and it owns the book through Play Books and Google Books, so it can connect the two at the exact second no single reading app can reach.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Kids and teens | Reading for school, competing with games and video. | Huge long-term value, but parents and schools are the channel, and phones may not be the right surface. |
| Avid readers | Already read 30+ books a year. | Not the target. They read already. |
| Never-readers | Do not enjoy reading, do not want to. | Hardest to move and they did not ask. |
| **Lapsed readers (25 to 40)** | Read a lot growing up, still want to, now read 1 to 3 books a year. Long "want to read" list. Heavy phone users. | **Chosen. They already want it, so we are removing friction, not changing values.** |
| Commuters | Time in transit. | A situation, not a segment. Lapsed readers include many commuters. |

**Why lapsed readers:** most pain (the gap between who they say they are and what they do), easiest to reach (they already own the phone and often a Play Books or Kindle library), most likely to spread (people love telling friends "I'm reading again").

---

## 4. Persona

**Camille, 29, junior architect in Austin.** In high school she read 40 books a year. Last year she finished two. Her Goodreads "want to read" shelf has 63 books. She has a half-finished novel on her phone she started in March.

**The moment it breaks:** 10:50 p.m., in bed. She tells herself she will read for 20 minutes. She unlocks her phone to open the book, sees a notification, opens Instagram "for a second," and it is 11:45. She turns the light off feeling a little guilty, the same feeling as most nights.

**What she needs underneath:** identity and self-respect. She wants to feel like the reader she used to be. She is not short of books or time, she is short of a fair fight against the feed.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Intend** | "I'll read tonight." | Intention without a plan. Reading never gets a specific moment. |
| **Start** | Picks up the phone to read. | The phone's first screen is notifications and feeds. Starting the book takes more taps and more effort than scrolling. |
| **Re-enter** | Opens a book after weeks away. | Forgot who the characters are, where the plot was. Restarting feels like homework, so she picks something new or nothing. |
| **Keep going** | Reads a few pages. | No sense of "how long until a good stopping point," so it feels open-ended. |
| **Come back tomorrow** | Next day. | Nothing pulls her back. The feed pulls her back hundreds of times a day. |

---

## 6. Prioritize Pain Points

**Top pain: starting.** Reading loses the battle in the first five seconds, because scrolling has zero setup and the book has some. The competition is not another book app, it is the feed. **Second: re-entry after a break,** because a book left alone for three weeks often dies right there.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Swap the scroll** | Camille opts in and sets a wind-down window (10:30 to 11:30 p.m.) using Android Digital Wellbeing. During that window, when she opens a feed app, a gentle card appears first: her book cover, "Chapter 9, 6 minutes left in this chapter," and one tap opens Play Books at the exact sentence, in night mode, with notifications paused. She can always tap "not tonight." | It can feel preachy. Only works if her book is in Play Books or a partner app. Card fatigue. |
| 2 | **"Previously on" re-entry** | When she opens a book after a long break, Gemini offers a 60-second spoken or written recap of what she has read so far, without spoilers beyond her page: who the main characters are, where she left them. She can ask "who is Marguerite again?" and get an answer limited to pages she has already read. | Needs rights from publishers to process book text. Any spoiler destroys trust. |
| 3 | **Moonshot: the robotaxi becomes a reading room** | Autonomy is about to give back the biggest block of found time in history: the commute. The average US one-way commute is close to half an hour. Waymo has already driven over 270 million rider-only miles (through mid-2026) and offers rides in about 15 US cities. A "reading ride" mode would match the book to the trip: Gemini picks a stopping point that fits the ride length ("23 minutes, that is chapters 10 and 11"), the cabin screen or your phone opens the book, lights warm, audio goes quiet. For people who get carsick, it switches to the audiobook at the same spot. | Small share of trips today. Carsickness. Not every rider wants it. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | **Swap the scroll (winner)** | "Previously on" re-entry (rights and quality work) |
| **Low impact** | | Reading ride in Waymo (huge later, small today) |

**Picking swap the scroll.** Why:

- **It fights where the battle is actually lost.** Every other reading product assumes the user already chose to read. This one shows up at the moment she is about to choose not to.
- **It reduces effort to one tap.** The book opens to the exact sentence, at night brightness, with notifications off. Starting becomes as easy as scrolling.
- **"Minutes left in this chapter" is the hook.** A small, finite commitment is easy to say yes to, and once she is reading, she often keeps going.
- **She asked for it.** It only exists in a window she set. That is what keeps it from being nagging.

"Previously on" is my second ship, because it fixes the other place books die. **What I would ship first from the moonshot:** "fit the chapter to the time" on the phone, for any commute or wait. If Maps knows the train ride is 23 minutes, the card can say "This ride fits chapters 10 and 11." Waymo comes later.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **4+ day readers (North Star)** | Enrolled users who read at least 5 minutes on 4+ days in the week / Enrolled users | A habit, not a spike. The identity Camille wants back. |
| Card acceptance rate | Swap cards tapped into the book / Swap cards shown | Whether the moment works. |
| Minutes per accepted session | Reading minutes after a swap card tap / Accepted cards | Whether people keep going past the chapter. |
| Books finished per quarter | Books completed by enrolled users / Enrolled users / Quarter | The outcome readers care about. |
| Scroll minutes in the window | Feed app minutes inside the wind-down window, before vs after | Substitution: reading should replace scroll, not add phone time. |
| **Guardrails** | | |
| Opt-out rate | Users who turn off swap cards within 30 days / Users who enrolled | A bad nudge trains a permanent opt-out. This is the line I would watch most. |
| Total screen time | Total phone minutes per day, before vs after | We should not raise overall phone time. |
| Wellbeing sentiment | "This helps me" survey score at day 30 | People should feel helped, not policed. |

---

## 10. Risks and Launch

**Risks:**
- **Feels like nagging.** Mitigate: strictly opt-in, only in her own window, max one card per window, and "not tonight" snoozes for the night.
- **Feed apps push back.** Interrupting Instagram or TikTok could anger partners. Mitigate: it is an Android Digital Wellbeing feature the user controls, the same as app timers and bedtime mode, which already exist.
- **Book is not in Play Books.** Mitigate: support a "I'm reading a print book" mode, where the card just says "Your book is on the nightstand, page 142," and track reading by a quick tap.

**Launch:**
- **Beta:** 5,000 Pixel users who own at least one unfinished Play Books title and set a bedtime mode. Randomize: half get swap cards. Run 8 weeks and compare 4+ day readers and opt-outs.
- **Then:** all Android users through Digital Wellbeing, and partner apps like Libby (public library e-books) so it works with borrowed books.
- **Later:** "Previously on," then fit-the-chapter-to-the-ride.

---

## Wrap-Up

I designed for lapsed readers like Camille, who want to read and already have the books, but lose to the feed every night. The insight: reading loses in the first five seconds, because scrolling has zero setup. The pick is swap the scroll: in a wind-down window she sets, opening a feed offers one tap back into her book at the exact sentence, with minutes left in the chapter. The moonshot is turning autonomous rides into reading rooms, and I would ship fit-the-chapter-to-the-trip on the phone first. North star: share of users reading 4+ days a week, with opt-out rate as the guardrail I would watch hardest.

---

## Likely follow-ups

- **"Isn't Google undermining its own engagement (YouTube)?"** A bit, and that is the point of a wellbeing feature. People who trust their phone to respect their goals stay loyal to the platform, and it only shows up in a window they chose.
- **"Why 4 days a week and not minutes read?"** Minutes can spike from one long weekend and fade. Days per week tells you if it became a habit, which is what predicts people still reading in three months.
- **"What about kids?"** Same idea through Family Link, with the parent setting the window and a kids' library. I would start with adults because they opted in themselves.

---

## Connect to my shipped work

This is Daily Brief again. On M365 Copilot mobile, only about 17% of weekly actives engaged 3+ days a week; Daily Brief and scheduled prompts moved that to 26% across 2025 by giving people one repeatable reason to come back. We also learned a bad nudge trains a permanent opt-out, so we started narrow and measured opt-outs before ramping. Same plan here: days-per-week as the north star, opt-out rate as the guardrail, start small.
