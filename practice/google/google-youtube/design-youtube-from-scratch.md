# Design YouTube from scratch.

## The answer in one breath

If I were building YouTube today with no YouTube in the world, I'd start from the fact that in 2026 making video is no longer the hard part (anyone with a phone and Veo can produce it), so the scarce things are a viewer's trust and a new creator's first audience. A video platform is a marketplace, so I'd start on the supply side with **expert hobbyists who teach**, people like a retired HVAC tech who can fix any air conditioner, matched to viewers who arrive with a question. My pick is **answer-first distribution**: Gemini indexes every video down to the moment, so a brand-new creator's 40 seconds that answer "why is my AC blowing warm air" reach the person searching for it on day one, with pay from the first view. The north star is viewers helped per week: sessions where someone found what they came for and didn't have to search again.

---

## 1. Clarifying Questions

- **"From scratch" meaning?** I'll assume: YouTube doesn't exist, Google wants to build the world's video platform in 2026, and I can use Google's assets (Search, Gemini, Veo, TPUs, the ads system, Android, Google TV). I'll design the whole system briefly, then go deep on the v1 wedge.
- **Goal?** Become the place people go to watch and to publish video, with a business that pays creators. For v1, I'll optimize for a healthy two-sided loop rather than revenue.
- **Platform?** Mobile and web for creating, every screen for watching, with TV as a first-class surface from day one (YouTube today is about 1 in 6 minutes of all US TV viewing, a record 15.8% in Nielsen's August 2026 Gauge).
- **Short form, long form, live?** I'll start with on-demand video of any length and leave live for later.

---

## 2. Mission and Goal

Mission: **give everyone a voice and show them the world.** Goal for v1: **prove that a new creator with real knowledge and no following can reach the people who need them, and get paid, within their first month.**

**Why Google in particular:** Google already holds the demand. People type "how to" questions into Search billions of times a year, and today that traffic goes to whoever ranks. Google also has the pieces that make a from-scratch platform possible in 2026: Gemini to understand video at the moment level, TPUs to transcode and index at enormous scale cheaply, an ads system that can pay creators from the first view, and SynthID to label AI-generated video. TikTok proved distribution can come from interest instead of follower count. I'd take that lesson and apply it to *usefulness*.

---

## 3. The System, in One Table

| Side | What they need | v1 answer |
|---|---|---|
| Viewers | Find something worth their time, trust it | Moment-level search and recommendations, provenance labels |
| Creators | An audience early, money, low effort to publish | Answer-first distribution, pay from view one, simple phone publishing |
| Advertisers | Reach people with intent, brand safety | Contextual ads matched to the problem in the video ("AC repair" next to a capacitor video) |
| The matchmaker | Rank for satisfaction, not just minutes | Optimize for "found what they came for" and survey satisfaction from day one |

**Decisions I'd make on day one that the real YouTube had to retrofit:** rank for satisfaction instead of clicks or raw watch time; label AI-generated video from the first upload; make kids a separate product with its own rules; treat TV as a primary screen.

---

## 4. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Professional creators | Studios, big channels, high production | They follow audiences. They won't come to a platform with no viewers. Phase 2. |
| AI-native creators | Mostly generated video, high volume | Infinite supply, low trust. Not who I want defining the platform. |
| **Expert hobbyists who teach** | **Retired tradespeople, nurses, mechanics, teachers, cooks. Deep knowledge, no audience, phone camera** | **Chosen. Their videos are evergreen and searchable, so each one keeps working for years. Google Search can send them intent traffic from day one.** |
| Lean-back viewers | Entertainment, background viewing | Biggest demand pool long term, but hardest to satisfy with a thin catalog. |
| **Learners with a question (paired)** | Arrive with a specific problem | The demand side of my pick. Easy to reach through Search, and they know when they've been helped. |

**Why this pair:** most pain times easiest to reach times most likely to spread. A marketplace has to solve the cold start on one side, and teachers are the supply that compounds: a video about replacing an AC capacitor gets searched every summer for a decade. Learners are already in Google Search, and "this stranger saved me a $400 service call" is the story people share.

---

## 5. Persona

**Rosa, 58, a retired HVAC technician in Phoenix.** Thirty years of fixing air conditioners. Her neighbors call her before they call a company.

**The moment it breaks:** July, 112 degrees. A neighbor's AC is blowing warm air. Rosa knows it's almost always the capacitor, a $20 part. She films a 14-minute walkthrough on her phone while she fixes it. That night she spends three hours trying to cut it down, gives up, uploads the raw 14 minutes to a platform where she has 11 followers. It gets 38 views in a month. Meanwhile, 40 miles away, Jamal, 31, sweating with a newborn in the house, searches "AC blowing warm air" and gets a slick, generic video that tells him to "call a professional."

**The need underneath:** usefulness and recognition. Rosa doesn't need to be famous. She wants what she knows to reach the people who need it, and some proof that it did. Jamal needs confidence: someone credible telling him he can fix this himself, and exactly which 40 seconds to watch.

---

## 6. Pain Points by Journey Stage (Creator first)

| Stage | What happens | Pain point |
|---|---|---|
| **Make** | Films on her phone | Editing is the wall. Raw footage is long and hard to follow. |
| **Publish** | Uploads | Titles, thumbnails, tags are a skill she doesn't have. |
| **Get found** | Waits | Distribution goes to people with followers. A new creator is invisible, no matter how good. |
| **Earn** | Checks earnings | Nothing until she hits a threshold. On YouTube today that's 1,000 subscribers plus 4,000 watch hours in a year (or 500 subscribers plus 3,000 watch hours and recent uploads for a lower tier with fewer ways to earn). |
| **Return** | Decides whether to film again | No signal she helped anyone, so she stops. |

---

## 7. Prioritize Pain Points

**Top pain: Get found.** Every other fix is wasted if the first audience never arrives, and it's the step where the platform, not the creator, decides the outcome. **Second: Return.** A creator who sees "you helped 600 people this month" makes another video. Earn matters too, but even small money works when it starts at view one. Make and Publish are real, and AI can help, but a perfectly edited video nobody sees doesn't fix the loop.

---

## 8. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Answer-first distribution** | Gemini watches every upload (speech, on-screen text, the actual visuals) and indexes it by moment: "0:42 to 1:25, testing a capacitor with a multimeter." Search and recommendations match a viewer's question to the moment, not just the video, so Jamal lands at 0:42. Ranking weighs whether that moment helped (did he stop searching, did he rate it helpful) far more than the creator's follower count. Every new upload gets a guaranteed test audience of people with matching questions. | Moment indexing at scale costs real compute. Gaming: creators stuffing keywords into speech. Dangerous advice (electrical, medical) needs a higher bar. |
| 2 | **Pay from view one, plus a "helped" ledger** | Creators earn a share of contextual ad revenue from the first view, with a quality and policy review instead of a subscriber threshold. A dashboard shows "people helped" (sessions where a viewer stopped searching after her video) and their thank-you notes. Viewers can tip in one tap. | Fraud with fake views. Small payouts can feel insulting; show helped count first, money second. |
| 3 | **Wild card: the video that answers back** | Jamal pauses and asks, "my capacitor looks fine, what else could it be?" Gemini answers in the context of Rosa's video, grounded only in what Rosa said in this and her other videos, with timestamps, and says "Rosa doesn't cover this" when she doesn't. Every answer is credited and paid to Rosa as a view. Unanswered questions roll up into her "what people asked you this week" list, which becomes her next video. The library turns into a living, creator-owned FAQ, and the questions write the roadmap. | Hallucination is the core risk: the model must refuse rather than invent advice in her name. Creators must opt in and be able to review answers. |

---

## 9. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Pay from view one: mostly a policy and fraud-model choice | **Answer-first distribution (winner)**: hard, but it is the platform |
| **Low Impact** | | The video that answers back: delightful, needs grounding and trust work first |

**Picking answer-first distribution, with pay from view one as the business rule that ships alongside it.** It solves the top pain (get found) for exactly the creators I need, and it plays to the one thing Google has that no new entrant does: understanding video at the moment level, connected to Search demand. Pay from view one is cheap to decide and is what makes "film another one" rational for Rosa.

**From the wild card, I'd ship the question roll-up first.** Collecting the questions viewers ask (from search queries and comments matched to her videos) and showing Rosa "what to film next" needs no generated answers at all, so it carries no hallucination risk, and it directly drives the Return stage.

---

## 10. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Viewers helped per week (North Star)** | Unique viewers with at least one session in the week where they watched the matched moment and then did not search the same question again within 30 minutes, or rated it helpful | Did someone find what they came for? This is the core verb of a learning platform. |
| New creator first-audience rate | New creators whose first video reaches 100 views from matched questions within 30 days / New creators | Supply cold start is solved, not just demand. |
| Creator second upload rate | Creators who upload again within 30 days of their first / New creators | The Return loop. |
| Moment-match coverage | Searches answered by a moment-level match / Total searches | How much of the catalog is actually findable. |
| **Guardrails** | | |
| Harmful how-to rate | Flagged unsafe instructions per 10,000 views in high-risk categories (electrical, medical, chemicals) | Usefulness can't come with danger. |
| AI provenance coverage | Uploads with generation detected that carry a label / Uploads with generation detected | Trust in what you're watching. |
| Satisfaction survey score | Average "was this worth your time" rating on sampled sessions | Guards against clickbait ranking well on the helped metric. |

---

## 11. Risks and Launch

**Risks:**
- **Thin catalog means bad answers early.** Mitigate: launch in a few categories where I can recruit deep supply fast, and fall back to web results in Search when there's no good video.
- **Dangerous advice.** Mitigate: high-risk categories need creator credential checks (licensed electrician, RN) to be ranked as the top answer, and safety warnings on any video involving mains power or medication.
- **Gaming the helped metric.** Mitigate: combine stop-searching with survey ratings and hold out a random sample for human quality review.

**Launch:**
- **Phase 1:** US English, three categories with evergreen demand and clear "helped" signals: home repair, cooking, and coding. Recruit 5,000 expert creators through trade associations, community colleges and Search Console data on who already writes helpful how-to pages.
- **Phase 2:** put moment-level video answers into Google Search results for those categories, measured by viewers helped and creator first-audience rate.
- **Phase 3:** open uploads to everyone, add TV and lean-back recommendations once the catalog is deep, then the answer-back feature for opted-in creators.

---

## Wrap-Up

Building YouTube from scratch in 2026, I'd start where the scarcity is: not production, but trust and a new creator's first audience. I'd win the supply side with expert hobbyists who teach, like Rosa, matched to learners with a question, like Jamal. Answer-first distribution indexes every video by the moment and ranks by whether it helped, not by follower count, with pay from the first view. North star: viewers helped per week, guarded by harmful-advice rate and AI provenance coverage. The long-term version is a library that answers back in the creator's own words, and tells the creator what to film next.

---

## Likely follow-ups

- **"Why not start with entertainment? That's where the hours are."** Entertainment needs a deep catalog and big creators, who only come where viewers already are. Learning is the wedge where a thin, high-quality catalog can still win, and Search gives me the demand to bootstrap. Entertainment follows once creators and viewers are there.
- **"How do you make money if you pay from view one?"** Contextual ads in learning content are high intent and valuable (the AC repair ad next to the capacitor video), and the revenue share is a percentage, so paying early costs little per creator. Fraud controls are the real cost, not the payouts.
- **"What stops AI-generated slop from flooding answer-first ranking?"** The ranking rewards whether a moment helped real viewers, generated video is labeled with SynthID, and high-risk categories need verified credentials to rank first. Generated video can compete, but it has to help just as much, and viewers can see what it is.
