# How would you 10x Duolingo?

## The answer in one breath

Duolingo has already solved the hardest problem in education, getting people to come back tomorrow: about 65 million people open it every day (Q3 2026), and the streak is the habit engine. So I wouldn't 10x usage. I'd 10x the outcome: the number of learners who can actually hold a real conversation, because the famous failure is the person with a 400-day streak who freezes when a real person speaks. I'd focus on learners with a real-life deadline, like someone moving abroad, and build "Rehearse my week": you tell Duolingo the real conversations coming up (call the landlord, see the doctor), and it builds speaking practice for exactly those, at your level. The north star is weekly learners who finish an unscripted conversation of 5+ turns without switching to English.

---

## 1. Clarifying Questions

- **10x what: users, revenue, or learning?** I'll pick learning outcomes, specifically conversational ability. Duolingo already wins on habit, and its biggest long-term risk is that people decide the streak doesn't make them fluent. If outcomes go up 10x, users and revenue follow.
- **Which skill?** Speaking. It's the skill people want most and the one the app trains least.
- **Which languages?** Start with the biggest pairs for movers: English, Spanish, German, French.
- **Can I use AI?** Yes. Duolingo already uses generative AI to build courses and runs video calls with its character Lily in the Max tier.
- **Timeline?** A v1 in 6 months, with a bigger bet on the horizon.

---

## 2. Mission and Goal

Duolingo's mission is to develop the best education in the world and make it universally available. The goal I'm choosing: move learners from "I practice every day" to "I can handle my life in this language."

**Why now, and why Duolingo:** AI voice made conversation practice cheap, so the moat is moving. Speak, ChatGPT voice, Gemini Live and Google Translate's practice mode can all hold a conversation with you. What none of them have is Duolingo's habit: about 65 million people who already show up daily. If Duolingo turns that habit into real speaking, it's very hard to catch. If it doesn't, the "streak but can't speak" story becomes the reason people leave.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Casual streak-keepers | Five minutes a day, learning for fun | Biggest group, well served by today's product. Low urgency to speak. |
| Students and test-takers | School requirements, the Duolingo English Test | Served by the test and school content. Different goal. |
| **Learners with a real-life deadline** | **Moving abroad for work or study, a partner's family, a new job with customers who speak the language. Months, not years.** | **Chosen. Highest need, clearest definition of success, and most willing to pay for Max.** |
| Heritage learners | Understand a family language, can't speak it | Real pain, but skewed to listening already. Second wave. |

**Why deadline learners win:** they have the sharpest gap between practice and use, they tell you exactly what success looks like ("I could call the landlord"), and they're the ones whose story spreads: "I moved to Berlin and Duolingo got me through it."

---

## 4. Persona

**Arjun, 29, a software engineer in Bangalore moving to Berlin for a job in four months.** He has a 212-day German streak and finishes his lessons every night on the bus.

**The moment it breaks:** his second week in Berlin, the heater in his flat stops working. He has to call the landlord. He knows *Heizung* (heater) from a lesson. But the landlord answers fast, in a dialect, and asks something about the *Hausverwaltung* (building management). Arjun freezes, says "sorry, English?", and the landlord sighs. He hangs up feeling like a child.

**The need underneath:** dignity. Arjun wants to be a capable adult in his new city, not someone who has to apologize for himself. The lessons gave him words. Nothing gave him the rehearsal.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Learn** | Daily lessons | Works well. Vocabulary and grammar arrive in small pieces. |
| **Practice speaking** | Speaking exercises, Max video calls with Lily | Scripted and general. Practice isn't about *his* week. |
| **Use it for real** | Landlord call, doctor, office small talk | Real speed, accents, and unexpected questions. No bridge from the app. |
| **Recover** | After a hard conversation | Nothing learns from what went wrong. Tomorrow's lesson is about the zoo. |
| **Measure progress** | Streak, XP, league | Measures showing up, not ability. He can't tell if he's getting better at what matters. |

---

## 6. Prioritize Pain Points

**Top pain: the gap between practice and real use.** It's where confidence breaks, it's where people decide the app "doesn't work," and it's the stage Duolingo controls least today. **Second: Recover.** Every real conversation is the best lesson Arjun will get, and it's currently thrown away. Measure folds into both fixes: if practice is about real conversations, progress can be measured in real conversations.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Rehearse my week** | Arjun tells Duolingo what's coming: "call my landlord about a broken heater," "first doctor visit," "team lunch." It builds a mini-path for each: the 15 words and phrases he'll need, then a voice role-play at his level that gets harder each round (faster speech, an unexpected question, a regional accent), until he can do it twice without English. Same streak, same five minutes, but about his life. | Role-play quality has to be high and safe. AI voice minutes cost money, which matters for free users. |
| 2 | **Debrief** | After a real conversation, Arjun taps "that was hard" and describes it in a sentence, in any language. Duolingo turns it into tomorrow's lesson: the phrase he needed, the question he didn't understand, a replay of the moment with a better answer. | Self-reports are vague. Must never ask to record other people. |
| 3 | **Ability, not just streak** | A monthly speaking check: a 3-minute unscripted conversation scored against a standard level (A1 to C1). Shows "you're now handling B1 conversations," next to the streak. | Scoring must be trustworthy, or it becomes another vanity number. |
| 4 | **Wild card: a wingman in your ear** | During the real call with the landlord, Arjun wears earbuds. When he pauses for more than 2 seconds, a whisper gives him the one word he's missing, in German, at his level. It doesn't translate, it hints. Afterward, every hint becomes a flashcard. How it would actually work: on-device speech recognition and a small model (Gemini Nano class on an Android phone) for latency under a second, because a cloud round trip is too slow mid-sentence; earbuds or Android XR glasses as the surface; the hint is chosen from words in his own course so it reinforces what he's learning. | Feels like cheating to some. Privacy: it hears the other person, so processing must stay on device and nothing is stored. Battery and latency are hard. |

**Does this exist today?** Partly. Max video calls with Lily are good open-ended practice, and Duolingo already has speaking exercises. What's missing is practice *for the specific conversations in your life*, and any loop from real use back into lessons.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Debrief (text in, lessons out) | **Rehearse my week (winner)** |
| **Low Impact** | | Wild card wingman (horizon) |

Ability check sits in the middle: medium on both, and it ships alongside the pick as the way to show progress.

**Picking Rehearse my week, with Debrief as the follow-on.**
- **It attacks the top pain directly.** Rehearsal is the bridge from practice to use.
- **It rides the habit Duolingo already has.** It uses the same five minutes, the same streak, and the same character voices. No new behavior to learn.
- **It's a clear Max upgrade.** Personal scenarios are the reason a deadline learner pays, which grows revenue without taxing free users. A small free taste (one scenario a week) keeps the funnel open.
- **It builds a data moat.** Thousands of real-life scenarios ("broken heater," "pharmacy," "visa office") become the best map of what learners actually need to say.

From the wild card, I'd ship the post-call part first: hints and flashcards from what you were missing, which is Debrief with better input.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Weekly real speakers (North Star)** | Weekly learners who finish an unscripted conversation of 5+ turns without switching to English / Weekly active learners | Speaking ability in action. The thing I want to 10x. |
| Scenarios rehearsed per user | Rehearsal paths completed / Users who created one | Whether the feature becomes a habit |
| Real-world success self-report | "It went well" after a debrief / All debriefs | Whether rehearsal transfers to real life |
| Level gain per quarter | Average change in speaking-check level for active users | Learning outcome over time |
| Max conversion in deadline learners | New Max subscribers / Deadline learners | Business outcome |
| **Guardrails** | | |
| Daily active users and streak retention | DAU, and 7-day streak retention vs control | Don't break the habit engine for the larger casual base |
| AI cost per active speaker | Voice inference cost / Weekly real speakers | Free-tier economics |
| Role-play safety | Flagged or unsafe role-play turns / All turns | User-written scenarios can go anywhere |

**The 10x math:** if today roughly 1 in 50 weekly learners finishes an unscripted conversation in a week (my assumption, to be measured), getting to 1 in 5 is 10x. That's a big but concrete target.

---

## 10. Risks and Launch

**Risks:**
- **Speaking is scary.** Many learners skip speaking exercises today. Mitigate by making the first round private and forgiving, starting with one sentence, not a conversation.
- **Cost.** Voice AI minutes are expensive at Duolingo's scale. Mitigate with shorter rounds, cheaper models for early rounds, and the full version in Max.
- **Quality of role-play.** A wrong correction teaches the wrong German. Mitigate with a labeled eval set per language, native speaker review of common scenarios, and a hard bar on incorrect corrections before launch.

**Launch:**
- **Beta:** deadline learners in English, Spanish and German who tell onboarding they're moving or starting a job. 6 weeks.
- **A/B:** compare weekly real speakers and 30-day retention against matched learners without it.
- **Scale:** expand languages, open one free scenario a week, then build Debrief on top.

---

## Wrap-Up

Duolingo already won the habit. The 10x is in outcomes: learners who can hold a real conversation. I'd start with learners who have a real-life deadline, like Arjun moving to Berlin, and build Rehearse my week, practice for the actual conversations coming up, followed by Debrief, which turns hard real conversations into tomorrow's lesson. The wild card is a wingman in your ear that hints only the missing word. North star: weekly learners who finish an unscripted 5+ turn conversation without English, with daily users and streak retention as guardrails.

---

## Likely Follow-ups

- **"Won't ChatGPT or Gemini just do this for free?"** They can hold a conversation, but they don't know your level, your course, or bring you back tomorrow. Duolingo's moat is the habit plus the curriculum, and this feature puts both behind the conversation.
- **"Why not 10x users instead?"** Duolingo is already at about 65 million daily users (Q3 2026). Outcomes are what protect that number long term, and they're the story that brings the next 50 million.
- **"How do you know self-reports are honest?"** I don't fully trust them, which is why the north star is an in-app unscripted conversation and the speaking check is scored, while self-reports are a supporting signal.

---

## Connect to My Shipped Work

On Copilot mobile I worked on a habit problem: only 17% of users came back three or more days a week. Rather than wait eight months for a fully personalized assistant, we shipped a simple Daily Brief on existing data to prove people would come back, then layered personalization on top, and moved that number to 26%. I'd sequence this the same way: Rehearse my week on the existing course and voices first, then the personal loop with Debrief.
