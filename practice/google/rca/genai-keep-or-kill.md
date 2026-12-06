# Your GenAI product hasn't shown traction in a year. Do you keep investing or kill it?

## The answer in one breath

I wouldn't decide on the average, because "no traction" across everyone often hides a small group that loves it. So I'd treat this as a diagnosis first: is the problem wrong user, wrong job, quality not there yet, or people simply can't find it, and is there any segment retaining well? My first test would be to re-run the product on today's model, because a GenAI product built a year ago is running on a model two generations old. Then I'd make a time-boxed call: narrow to the segment that loves it with kill criteria written down in advance, fold the capability into a product with real distribution, or kill it and keep what we learned.

---

## 1. Clarify what "no traction" means

- **What's the product?** I'll assume a standalone GenAI product at Google, launched about a year ago: say, an AI assistant for a specific job (writing, research, planning). Not a feature inside Search or Workspace.
- **What did we expect?** "No traction" only means something against a goal. Was the target 1M weekly users and we have 100K? Or was the goal retention, and people try it once?
- **Which number is flat?** Signups, weekly active users, retention, or revenue? I'd ask for the cohort retention curve, because it tells me more than any total. A curve that **flattens** (even at a low level) means some people found lasting value. A curve that **goes to zero** means nobody did.
- **How much are we spending?** Team size and serving cost. The decision is different for a 6-person team on Gemini Flash than a 60-person team on the largest model.

I'll assume: about 150K monthly users, week-4 retention around 8% overall, a team of about 25, and leadership wants a decision this quarter.

---

## 2. Separate the possible causes

A GenAI product fails to get traction for one of five reasons. Each one leads to a different decision, so I'd diagnose before deciding.

| Cause | What it looks like in data | Fixable? |
|---|---|---|
| **Wrong problem** | Low usage everywhere, users say "nice, but I don't need this" | Not really. Kill or pivot. |
| **Right problem, wrong user** | One segment retains well, the rest don't | Yes. Narrow. |
| **Quality not good enough yet** | People try it, hit bad output, leave. Low ratings, high retry rate | Maybe, if the model curve is closing the gap |
| **Can't find it / wrong place** | Users who try it retain OK, but few people ever try it | Yes. Distribution, not product. |
| **Takes away the part users want to own** | Output is good, adoption still low; users say "I'd rather do it myself" | Yes. Redesign to assist instead of replace. |

---

## 3. Internal checks

**1. Is the measurement right?** Are we counting active use or app opens? Do we count usage through integrations (an API, a plugin, a share link)? It's possible the product has traction somewhere we don't measure.

**2. Which model is it running on?** If it launched on a model from a year ago and nobody upgraded, quality might be the problem, and it may already be fixable. Gemini 4 Argon and 3.8 Flash are much stronger than what a product launched in late 2025 would have used.

**3. What has the team shipped?** A year of feature launches with no retention movement tells me the team is iterating on the wrong layer.

**4. Was it ever given distribution?** Many Google products launch as standalone apps with a blog post, then compete with products that live inside surfaces billions of people already open.

---

## 4. External checks

- **Did the category move?** If ChatGPT, Claude, or the Gemini app itself now does this job as a feature, a standalone product is fighting general assistants that people already use every day.
- **Did a competitor win the segment?** For example, if it's an AI meeting notes product, Granola and Otter may already own the users who care.
- **Is the timing early?** Some GenAI categories had no traction until the model got good enough (AI coding assistants were a curiosity until they weren't). If the job is real and the quality gap is closing, a year might just be early.

---

## 5. Segment (where I'd expect to find the answer)

I'd cut retention by:
- **User type and job:** students, professionals, small businesses, a specific role.
- **Entry point:** came from Search, from a Workspace link, from the app store, from a shared output.
- **Use case:** cluster the actual prompts. What are people really using it for, as opposed to what we built it for?
- **Heavy users:** look at the top 5% by usage. What do they have in common?

This is the most important step. In my experience, products that look dead on average often have one segment where they're working.

---

## 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**First guess: quality. The product is running on an old model and the output isn't good enough.**

Test: take 500 real user tasks from the logs, run them on the current product and on the same product with today's best model, and have human raters score both blind. I call this a **rebase test**: before you kill a GenAI product, rebase it on the current model.

Result: today's model scores noticeably better, but users who got the **good** outputs in the old logs (the ones raters scored highly) **still didn't come back** at a much higher rate. Quality helps, but it isn't the main reason people leave. **Partly rejected.** Upgrade the model anyway, but keep looking.

**Second guess: distribution. People who try it like it; too few try it.**

Test: compare retention for users by entry point. Result: week-4 retention is about the same across entry points, and low everywhere. If people loved it once they found it, I'd see better retention among those who tried it. **Rejected.**

**Third guess: right problem, wrong user.** I cut retention by cluster of use case.

Result: one cluster stands out. Say it's people using it to **prepare for a specific recurring task**, like small business owners drafting weekly customer updates. That cluster is about 7% of users but retains around 35% at week 4, and its curve flattens. Everyone else retains under 5%.

Now I check that it's real and not noise: is the cluster big enough to matter (could it get to millions of users at Google's scale)? Do those users say they'd be very disappointed if it went away? I'd run the "how would you feel if you could no longer use this?" survey on that cluster. If 40%+ say very disappointed, that's product-market fit for that segment, even if the product as a whole has none.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | How I'd confirm |
|---|---|---|---|
| 1 | Right problem for one segment, built for everyone | One use-case cluster retains about 35% vs under 5% | Disappointment survey on that cluster; size the segment |
| 2 | Quality gap from an old model | Rebase test shows better output | Ship the new model to half the users and compare retention |
| 3 | Product replaces work users want to own | Check whether users heavily edit or rewrite output | Interview churned users |
| 4 | Category absorbed by general assistants | Overlap of our users with Gemini app power users | Ask churned users what they use now |
| 5 | Distribution | Ruled out: retention low across entry points | |

---

## 8. The decision

I'd give leadership a time-boxed call, not "keep" or "kill."

**Keep, narrowly, for 90 days:**
- Refocus the whole product on the segment that retains. Rewrite onboarding, examples, and the home screen for them.
- Rebase on the current model.
- Cut the team to the size the narrow bet needs, and move the rest to other work now, not later.

**With kill criteria written down today, agreed with leadership before we start:**
- Week-4 retention in the target segment holds above 30% as we grow it, and
- that segment grows to a number that matters at Google's scale (I'd agree a specific target, say several hundred thousand weekly users in 90 days), and
- serving cost per retained user is on a path to work with the business model.

If we miss, we stop. Writing the criteria down first is the most important part. Without them, every quarter ends with "almost there, give us one more."

**If the diagnosis had shown no segment retaining:** I'd kill the standalone product and **keep the capability**: fold the best part into a surface with real distribution (the Gemini app at 1B users, Workspace, or Search). Google has done this well before: Bard became Gemini, Duet AI folded into Gemini for Workspace, and NotebookLM grew into Gemini Notebook. The team's work survives; the separate brand doesn't.

---

## 9. Bold angle: run the kill as an experiment

Most companies kill products by announcement. I'd do it as a test first. For a random 10% of users, show a notice that the product is going away in 30 days with an easy export. Measure who protests, who exports, and who asks where to go next. The people who fight to keep it tell you exactly who the product is for. If almost nobody reacts, the kill decision is confirmed with data, and the rest of the rollout is easy. If one segment reacts strongly, I've just found my narrow bet.

---

## Likely follow-ups

- **"Isn't 90 more days just sunk cost thinking?"** It would be if it were 90 days of the same plan. It's a different bet (one segment, current model, smaller team) with criteria set in advance. The year of sunk cost doesn't enter the decision; only the next 90 days do.
- **"What if the segment is too small for Google?"** Then it's probably a feature, not a product. I'd fold it into the Gemini app or Workspace, where 7% of a very large audience is meaningful, rather than running a standalone app for it.
- **"How do you tell the team?"** Early and honestly, with the data. Teams usually know before leadership does. The kill criteria help here too: the team helped write them, so the outcome isn't a surprise.

## Connect to my shipped work

Two things I've done map to this. Seller AI at Microsoft had great output quality and adoption stuck under 10%. Talking to sellers showed the product was taking over the part of the job they owned (the quote is their negotiation), so we flipped it to assist instead of decide and put it one tap from where they start a quote; adoption reached 65% of sellers. That's why "takes away what users want to own" is on my list of causes. And Record started tiny: two borrowed engineers for a month and an internal launch first, which got a real signal from one group (the sales team) before asking for more. The early-access cohort then scored 80% on product-market fit. Finding the group that loves it, before scaling, is the same move I'd make here.
