# Wow Lines

The quote bank. Cross-cutting lines you say in the room that lift an answer from "structured" to "memorable." Skim this the week before any interview.

Each line is tagged with when to use it. None of these are framework jargon — they're plain English that lands.

---

## AI / Evals — these win senior rounds

> **"Trust is earned in drops and lost in buckets."**

When: any AI safety / trust / guardrails question. One bad output costs more than 1,000 good ones. Justifies why evals are infra, not a launch checklist.

> **"AI generates edge cases. It does not handle them."**

When: the interviewer hand-waves "AI will figure it out." Cuts dead the lazy non-answer. Forces the design back to failure modes.

> **"Quality is the unit of work. Don't list features. List quality gains."**

When: AI roadmap or prioritization question. Reframes the answer from "ship feature X" to "raise groundedness on the hard set from 35% to 50%."

> **"Evals are product infrastructure. Identity, networking, observability — same tier."**

When: asked about eval strategy or "why does this matter." Senior signal. Mirrors how security shifted from postmortems to secure-by-design.

> **"Loss analysis is where the AI roadmap comes from. The bottom of the scorecard is the top of the backlog."**

When: AI roadmap, AI prioritization, or "how would you decide what to fix first." Connects measurement to prioritization in one breath.

> **"Of the billion queries we see, can I sample 1,000 that represent the billion such that if quality goes up on the 1,000, I have a real guarantee it went up on the billion."**

When: eval set design question, or any "how do you measure" for an LLM product. The whole eval mindset shift in one sentence. Worth memorizing verbatim.

> **"The autonomy level is the design."**

When: any agent question. Forces you to commit to L1-L5 instead of waffling.

---

## Strategy — when the question is two-sided or competitive

> **"Multi-homing kills lock-in. Win on density or experience, not switching costs."**

When: marketplace / platform strategy. Applies to half of strategy questions (Uber, DoorDash, Airbnb, gig economy).

> **"Find the stage in the value chain where your strengths create unfair advantage. Don't try to own the whole chain."**

When: market entry, build-vs-buy, or any "should X enter Y." Example to follow: Facebook entering travel = own Discovery + Book (social graph), not Fly/Stay (physical ops).

> **"Anchor pricing to value, not cost."**

When: pricing question. Stops the trap of cost-plus thinking before it starts.

> **The marketplace seeding trio (memorize the three):**
> - *"Tinder threw college parties to seed both sides at once."*
> - *"Uber subsidized drivers so the supply side existed before demand could complain."*
> - *"Airbnb scraped Craigslist to bootstrap supply."*

When: chicken-and-egg or marketplace cold start question. Drop the right one and you've shown you study how products actually got off the ground, not theory.

---

## Metrics — when the question is "how do you measure X"

> **"Leading metrics tell you what to do. Lagging metrics tell you if it worked. A good framework has both."**

When: defining a metric system, or being asked "what would you watch." Shows you understand the difference between levers and outcomes.

> **"A 50% conversion rate on a base that shrank from 100 to 50 users is the ratio rising while the business dies. Always check absolute numbers alongside ratios."**

When: any metrics question, but especially the trap where the interviewer celebrates a rate without you noticing the denominator. Catches the vanity-ratio failure mode.

> **"Quality metrics are upstream of business metrics. The eval scorecard is upstream of the business scorecard — that's why PMs own it."**

When: defending why eval / quality investment is PM work, not just engineering. Senior framing.

---

## RCA — when something dropped or spiked

> **"Decompose first, investigate second. One step cuts your search space in half."**

When: any "metric X moved by Y%" question. The opening move that distinguishes a structured candidate.

> **"Time correlation is not causation. A release went out the same day the metric dropped — maybe. Also check what else happened that day."**

When: the interviewer offers you a tempting easy cause. Resists premature commitment.

> **"Diagnosis without a recommendation is incomplete. Even if it's 'I'd need X data to confirm,' that's a next step."**

When: closing an RCA answer. Earns the end-with-action signal.

---

## Product sense — when the question is "design / improve X"

> **"Don't solutionize too early. Interviewers notice when you rush past 'who' and 'why' to get to 'what.' The problem definition is where you earn points."**

When: as a self-reminder before launching into features. Most candidates fail here.

> **"Generate at least three solutions per pain point before narrowing. Picking the first idea is how you skip the prioritization point."**

When: in your own head as you're answering. Forces breadth before depth.

> **"The right segment is the one with most pain × easiest to reach × most likely to spread the word."**

When: segment prioritization beat in any design question. One-line decision rule.

---

## Favorite product — when the question is "what do you love"

> **"'I love the way Duolingo uses loss aversion with streaks to drive daily retention' beats 'Duolingo has good gamification.'"**

When: as a self-correction. If your sentence works for any product, it's not specific enough yet.

> **"Critique the product as if I'd be the next PM on it. Frame the improvement as building on what works, not tearing it down."**

When: the "what would you improve" beat. Avoids the armchair-critic vibe.

---

## Experimentation — when the question is "how would you test"

> **"If an engineer could run the experiment from my one-pager — hypothesis, audience, metrics, decision criteria, duration — I nailed it."**

When: closing an experiment design answer. Forces the rigor without saying "rigorous."

> **"Novelty effect is real. Run the test long enough to see if the lift survives the second behavior cycle."**

When: asked about pitfalls or "how long would you run this." Specific enough to sound like you've shipped tests.

---

## Cross-cutting moves (any question)

> **"Three things first: who is this for, what's their job to be done, and what does 'good' look like for them. The rest of the answer flows from those three."**

When: opening any answer. Calms the panic, signals structure.

> **"There's no right NSM. There are NSMs you can defend and NSMs you can't. Pick one, justify it, build around it."**

When: NSM definition, or the interviewer challenges your metric. Owns the ambiguity instead of waffling.

> **"Data gravity — years of docs, email, calendar — is the retention mechanism for enterprise products. Switching cost is high not because of features, but because of accumulated state."**

When: enterprise SaaS, productivity, or M365/Workspace question. Specific term that signals enterprise-PM thinking.

> **"Habit routing — once a product becomes part of someone's commute, gym, or morning, it's retention without engagement work."**

When: consumer product retention. Maps to Google Maps, Strava, Headspace, podcasts. Cleaner than "stickiness."

---

## How to use this file

- The week before an interview, read this top to bottom, twice.
- The morning of, skim only the section matching the interview type (AI round → AI section, strategy → strategy section).
- Don't try to insert every line — one or two well-placed quotes per answer is the bar. More than that sounds rehearsed.
- A wow line works only when the surrounding answer is already structured. The line is the finishing move, not the opener.
