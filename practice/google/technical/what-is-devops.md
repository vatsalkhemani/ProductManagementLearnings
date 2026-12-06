# What is DevOps?

## The answer in one breath

DevOps means the team that builds software also runs it, and automates the path from code change to users so changes ship small, often, and safely. In practice: every change is built and tested automatically (continuous integration), released to a small slice of users first (continuous delivery), watched against clear reliability targets, and rolled back fast when something breaks. The hard problem is shipping fast without breaking things for billions of people, since most outages are caused by changes. A PM cares because it sets how fast the team learns, and staged rollouts and feature flags are launch tools the PM actually uses. The forward angle: as AI writes more code and AI features behave unpredictably, evals become part of the pipeline.

---

## 1. What the user does

Two users here. Riya, a Gmail engineer, merges a change that improves search suggestions. And Gmail's roughly 3 billion users (Google's January 2026 figure) get it without knowing, and should notice nothing except that search got better.

---

## 2. The boxes it passes through

```
Code review --> Build + tests (CI) --> Staged rollout (CD) --> Monitoring --> Rollback / fix
(a teammate     (every change,         (internal users, then    (error rates,   (automatic if the
 approves)       automatically)         1%, 10%, 50%, 100%)      latency, SLOs)  canary looks bad)
```

| Box | What it does, plainly |
|---|---|
| **Code review** | Another engineer reads the change before it merges. At Google, every change is reviewed. |
| **Continuous integration** | Every change is built and run against automated tests within minutes; a failing test blocks the merge, so the main branch is always releasable. |
| **Continuous delivery and staged rollout** | The change goes out in rings: first to employees ("dogfooding"), then a small canary slice of real traffic, then larger slices. Feature flags let the code ship turned off, so turning the feature on becomes a separate, reversible decision. |
| **Monitoring** | Dashboards and alerts on what users feel: error rate, latency, crashes. Each service has a target, a service level objective, such as "99.9% of requests succeed." |
| **Rollback** | If the canary's numbers are worse than the rest of the fleet, the rollout stops and reverts, ideally automatically. Afterward, a blameless postmortem asks what in the system allowed it, not who to blame. |

Google's own version of this is site reliability engineering, which its founder Ben Treynor Sloss described as what happens when you ask a software engineer to design an operations team.

---

## 3. The one hard problem: speed vs stability, settled with numbers

Google's SRE book says roughly 70% of outages come from changes to a live system. The instinct is to slow down, but that makes each release bigger, riskier, and harder to debug. Two ideas resolve it:

**1. Make changes small and catch them while they're small.** A canary at 1% means a bad change hurts 1% of users for a few minutes instead of everyone for hours. The tension: the canary has to be big enough to show a real signal in the metrics, and small enough to limit the damage. The cautionary tale is CrowdStrike in July 2024: one faulty update went to about 8.5 million Windows machines at once, with no gradual rollout to catch it. Config and data changes need staged rollouts too, not just code. Google Cloud's own June 2025 incident report made the same point: a new code path had no feature flag around it.

**2. Error budgets.** A 99.9% availability target allows 0.1% failure, about 43 minutes a month. While budget remains, ship freely; when it's spent, launches pause for reliability work. "Should we ship?" stops being an argument and becomes a rule product and engineering agreed on in advance.

The way I'd measure the whole pipeline is Google's DORA research, which tracks four numbers: how often you deploy, how long a change takes to reach users, what share of changes cause problems, and how fast you recover.

---

## 4. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Rollout speed | Faster ramps get features to users sooner; slower ramps catch more problems | Ramp fast on low-risk UI changes; slow, with holds, on anything touching data, money, or AI quality |
| Reliability target | 99.99% sounds better than 99.9% but costs far more and slows every launch | Set it by what users notice, per feature. Search needs more nines than a settings page |
| Feature flags | Flags make launches reversible but pile up as clutter | Every flag gets an owner and a removal date |
| Who goes first | Employees and early-access users tolerate rough edges; they also aren't typical users | Use them to find breakage, not to judge success. Judge success on a real-user slice |
| Freeze when the budget is spent | Missing a launch date vs eroding trust | Honor the freeze. A rule broken once stops being a rule |

---

## 5. Why a PM cares

- **Speed of learning.** A team that deploys daily can run ten experiments in the time a monthly-release team runs one.
- **Launches become dials, not switches.** With flags and staged rollouts, I can launch to 5%, read the metrics, and decide, which is how good A/B tests and safe launches both work.
- **Reliability is a product feature.** Users don't separate "the feature is bad" from "the feature was down."
- **It sets the honest launch date.** If CI is slow and rollouts are manual, the date in my roadmap is fiction.

---

## 6. Wild card: DevOps when AI writes the code and is the feature

Two shifts. First, Google has said about 75% of its new code is now AI-generated (April 2026, up from about 30% in early 2025), so writing code stops being the bottleneck. Review and testing become the bottleneck, and the pipeline has to catch more, faster.

Second, AI features break the core assumption of testing: same input, same output. A prompt or model change can pass every unit test and still make answers worse. So evals (a fixed set of real examples scored against a rubric) become a stage in the pipeline, a quality gate next to the test suite, and the canary watches answer quality, not just error rates.

The bold version: an AI on-call agent that reads an alert, matches it to the change that went out ten minutes earlier, and proposes the rollback. The PM call is how much autonomy it gets. I'd let it roll back automatically, since rollback is safe and reversible, but never let it push a fix to production without a human.

---

## Likely follow-ups

- **What's the difference between deploying and releasing?** Deploying puts the code on servers; releasing turns it on for users. Feature flags separate the two, so a launch decision doesn't need a new deploy.
- **How do you roll back a database change?** Often you can't, which is why schema changes are done in steps: add the new column, write to both, switch reads, and only then remove the old one.

## Connect to my shipped work

Record in M365 Copilot shipped in stages: proven inside Microsoft's own tenant first, then launched to the Frontier early-access program of about 10,000 top enterprise users, not yet GA. Before the Frontier launch I set up our team's first evals for an AI feature and made them a gate: accuracy at least 4.5 out of 5, zero hallucinations on the test set. When human reviewers said summaries felt wrong despite green scores, I found averaging was hiding hallucinations and held the launch two weeks to fix it. Shipped summaries held hallucinations under 4%. That's the AI version of a release gate: one you're willing to stop the launch for.
