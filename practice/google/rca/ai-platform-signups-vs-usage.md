# Signups for your AI platform are growing, but production usage is flat. Diagnose it.

## The answer in one breath

Signups growing while production stays flat means the funnel between "tried it" and "shipped it" is leaking, or new production is arriving while old production quietly churns. So I'd first split production usage into new agents, existing agents growing, and agents dying, and then walk the builder funnel from signup to sustained traffic to find the step that broke. My first guess would be that the signup mix shifted toward explorers who were never going to ship; if the cohort data rejects that, I'd look at the gap between a working prototype and production (evals, security reviews, cost), and then at whether shipped agents simply can't find their end users. Most of the time the platform is fine at building and bad at everything after the demo.

---

## 1. Clarify the metric and the window

- **What's the platform?** I'll assume a Google platform where teams (internal or external developers) build agents on Gemini: model access, an agent framework, tools and connectors, evals, and deployment. Think of the Gemini API with the Agent Development Kit, or an internal equivalent.
- **What counts as a signup?** A new project or workspace created. Cheap, a few clicks.
- **What counts as production usage?** I'll assume traffic from agents tagged as production, measured as weekly production requests or weekly production end users. I'd ask which one, because they can tell different stories.
- **How big and how long?** I'll assume signups are up about 40% over the last two quarters, and production usage is flat over the same period. Gradual, not sudden. That points to something structural, not a bug.
- **Context:** the Gemini API is at 32B tokens per minute and the Gemini app at 1B users, so interest in building on Gemini is high. Plenty of curiosity is coming in the top of the funnel. The question is what happens next.

---

## 2. Decompose the metric

Production usage = number of production agents × traffic per agent

And the change in production agents over a period = new agents shipped minus agents that died

So "flat" can mean three different things:

| Scenario | What it looks like | What it means |
|---|---|---|
| **A. Nothing new ships** | New production agents per week is flat or falling while signups rise | The funnel from signup to production is broken |
| **B. New ships, old dies** | New agents are shipping, but just as many stop getting traffic | A retention problem: agents launch and fade |
| **C. Agents ship and stay, but each gets less traffic** | Agent count rising, traffic per agent falling | End users aren't finding or adopting the agents |

This one split decides which half of the problem I'm working on. I'd pull it before anything else.

---

## 3. Rule out internal causes

**1. Measurement.** Is "production" still tagged correctly? If we changed how environments are labeled, or teams started deploying through a new path (say, a managed runtime that logs differently), production traffic could be undercounted. Check: compare tagged production traffic against billing data. If billing is rising and "production usage" is flat, it's a tagging problem.

**2. A pricing or quota change.** Did free credits get bigger (more signups, same intent)? Did a quota tighten so production traffic gets throttled?

**3. Reliability and latency.** Did p95 latency or error rate creep up over the period? Teams won't move a customer-facing agent to a platform that times out.

**4. A deprecation.** Did a model version or API get deprecated, forcing teams to migrate before shipping?

**5. Cannibalization.** Did Google launch a competing path (a no-code agent builder, a managed product) that pulls the serious builders away while the curious ones still sign up here?

---

## 4. External causes

- **Hype cycle.** A big model launch (Gemini 4 Argon in October) drives a wave of signups from people who want to try it. Those signups have low intent.
- **Competitors.** Did OpenAI, Anthropic, or AWS ship an agent platform that serious builders prefer for production while still prototyping on ours? Builders often prototype on several platforms and ship on one.
- **Enterprise budget cycles.** Production launches cluster around quarters and fiscal years; a flat quarter can be timing.
- **The market itself.** Across the industry, many agent prototypes never reach production because they aren't reliable enough. If that's true everywhere, the question becomes how we beat the industry, not what we broke.

---

## 5. Segment

| Cut | What I'm looking for |
|---|---|
| **Signup source** | Hackathons, a launch event, students, a free-credit promo, vs enterprise sales and existing Cloud customers |
| **Builder type** | Solo developers, startups, large enterprises, internal Google teams |
| **Agent type** | Customer support, coding, internal workflow, consumer-facing |
| **Region** | Some regions may need data residency we don't offer |
| **Cohort** | Signup month. Are newer cohorts converting worse than older ones at the same age? |

---

## 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**First guess: the signup mix changed.** The recent growth is explorers (students, hackathons, launch-day curiosity), not builders. If true, conversion to production for **enterprise and startup** signups should be unchanged, and the drop is just dilution.

I check cohort conversion by segment. Result: enterprise and startup conversion to production has **also** fallen, from about 1 in 8 projects shipping within 90 days to about 1 in 14. Mix shift explains some of it, not all. **Partly rejected.** The funnel is also getting worse for serious builders.

**Second guess: a reliability problem.** I check latency and error trends over the period. Flat and healthy. **Rejected.**

**Third guess: the prototype-to-production gap.** I look at where in the funnel serious builders stall:

| Step | Then | Now |
|---|---|---|
| Signup to first working call | 80% | 82% |
| First call to working prototype | 45% | 47% |
| **Prototype to production** | **30%** | **16%** |
| Production to still active after 8 weeks | 60% | 58% |

The break is clearly at **prototype to production**. Building is easy; shipping got harder.

Now I need to know **why**, so I'd do two things in parallel: look at what stalled teams did last in the product, and **call 10 to 15 stalled teams**. Common reasons I'd expect to hear, and what each would look like in the data:

- **"We couldn't prove it was good enough."** Teams have a demo but no way to measure quality, so they can't get sign-off. Data: stalled teams rarely created an eval set.
- **"Security and privacy review blocked us."** Especially for agents that touch customer data or take actions. Data: stalled teams stuck in a launch review queue, or asking support about data handling.
- **"We couldn't predict the cost."** An agent that loops through tools can cost 10x a simple chat call. Data: teams that ran a load test and then went quiet.
- **"We couldn't connect it to our systems."** The agent needs a CRM, a ticketing system, internal docs, and the connectors don't exist or need custom auth.

Say the data shows stalled teams mostly never built an eval set, and the interviews say the same: "my manager won't let it talk to customers until I can prove it doesn't make things up." **That's the leading hypothesis: no paved path to proving quality.**

**And I'd still check scenario C before closing:** for agents that did ship, is traffic per agent flat because end users can't find them? If those agents are buried (an internal agent nobody knows exists, a support agent that's three clicks deep on a help page), then even fixing the shipping gap won't move usage much. In my mobile agents work, that was the whole problem: the high-value agents existed but were hard to reach.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | How I'd confirm |
|---|---|---|---|
| 1 | No easy way to prove quality, so teams can't get sign-off to ship | Prototype-to-production fell; stalled teams rarely made eval sets; interviews | Compare ship rate for teams that created an eval set vs those that didn't |
| 2 | Signup mix shifted toward explorers | Enterprise conversion fell too, so only partial | Cohort conversion by signup source |
| 3 | Security and launch review is a bottleneck for action-taking agents | Some stalls cluster in review | Time spent in review, by agent type |
| 4 | Cost is unpredictable for agentic workloads | Load tests followed by silence | Survey stalled teams; check cost estimator usage |
| 5 | Shipped agents can't reach end users | Need to check traffic per agent | Traffic per agent by how it's surfaced (embedded in a workflow vs standalone link) |
| 6 | Measurement or tagging bug | Ruled out against billing | |

---

## 8. Action

**Fix the measurement first:** report signups, but steer by **new production agents per week** and **prototype-to-production rate by cohort**, so leadership stops reading signup growth as health.

**Quick fixes (this month):**
1. **Eval kit in the box.** Starter eval sets per agent type (support, coding, internal workflow), an AI judge with a recipe for checking it against human labels, and a one-page quality report a team can show their manager.
2. **Cost estimator** that runs an agent on 100 sample tasks and reports cost per task, before the team commits.

**Bigger bets (this quarter):**
3. **A paved path to production:** pre-approved security patterns for common agent types, so a support agent that follows the template gets a fast review.
4. **Connectors** for the 5 systems stalled teams asked for most.
5. **Distribution help** for shipped agents: embed snippets for the places end users already work, rather than a standalone chat page.

**How I'd test that it worked:** randomize new serious-builder signups into a "production-first onboarding" (pick a real end-user task and build an eval set in the first session) vs the current "build a demo" onboarding. Measure prototype-to-production at 60 days. That's my bold bet: **start onboarding at the finish line.** Most platforms onboard you to a demo, which is exactly the step that's already easy.

---

## Likely follow-ups

- **"Isn't flat production fine if signups are just top-of-funnel noise?"** Only if serious builders still convert at the old rate, and here they don't. Signup growth was hiding a real decline in the step that matters.
- **"How do you get stalled teams to talk to you?"** Offer something: free credits or an hour with a solutions engineer to get unblocked. The stalled teams are the most valuable research we have, because they wanted to ship and couldn't.
- **"What if the real reason is a competitor?"** Then stalled teams would ship somewhere else, and I'd see them in interviews or in churned billing. I'd ask directly: "Did you ship this on another platform?" If yes, the question becomes what they got there that we didn't give them.

## Connect to my shipped work

This is close to my mobile agents work on M365 Copilot. The brief was "more agents," but supply wasn't the problem: customer-built agents already retained about 31% of users versus about 6% for third-party ones, and they were buried on a small screen. Fixing access took weekly agent users from 8K to 45K. That's why I'd check whether shipped agents can reach their users before assuming the fix is more builders. And on Record, I learned the eval bar is what earns the right to launch: we gated on accuracy and zero hallucinations, calibrated the AI judge to at least 85% agreement with human raters, and held the launch two weeks to clear it. Builders here need that same kind of bar, handed to them ready to use.
