# You own an internal AI platform that other teams build agents on. If you could own only one metric, what is it?

## The answer in one breath

A platform succeeds when the things built on it succeed, so I wouldn't measure the platform at all, I'd measure its agents. My one metric is **weekly retained production agents**: the number of agents built on the platform that real end users used this week and came back to from last week. It ignores the vanity numbers (signups, agents created, tokens) and counts the only thing that proves value: an agent good enough that people return to it. I'd break it into a short funnel teams can work on, and the leading indicator I'd watch hardest is how many teams ship a second agent.

---

## 1. Clarifying Questions

- **What does the platform do?** I'll assume it's what Google's internal teams would use to build agents on Gemini: model access, tools and connectors to internal systems, an agent framework (like the Agent Development Kit), evals, and deployment. Teams build agents for their own users: support agents, coding helpers, sales assistants, HR bots.
- **Who are the users?** Two layers. **Builders** are the teams using the platform. **End users** are the people using the agents those teams ship. The platform's customer is the builder; the builder's customer is the end user.
- **Stage?** I'll assume it's about a year old: lots of teams have tried it, some have shipped, leadership wants to know if it's working.

---

## 2. Why this needs one metric

Internal platforms drift toward measuring what the platform controls: API uptime, number of onboarded teams, tokens served. Those are easy to grow and say nothing about whether anyone got value. An "owned only one metric" question is really asking: **what's the unit of value?**

For an agent platform, the unit of value is not a call, a team, or a token. It's **an agent that people come back to.**

---

## 3. The candidates, and why I'd reject most of them

| Candidate | Why it's tempting | Why I'd reject it as the one metric |
|---|---|---|
| Teams onboarded | Easy to grow, looks like adoption | Signing up costs nothing. Most teams try and stall. |
| Agents created | Shows building activity | Most agents are demos and hackathon projects that never reach a user. |
| Tokens / API calls | Directly tied to compute and cost | Rewards wasteful agents. One looping agent can dominate it. Volume, not value. |
| Production end users | Closer to value | Counts people who tried an agent once. No signal on whether it worked. |
| Task success rate | Measures quality | A ratio with no scale. Great on one tiny agent, says nothing about the platform. |
| **Weekly retained production agents** | Counts breadth and value together | **My pick.** |

---

## 4. The metric

**Weekly retained production agents**

Formula: count of agents where, this week,
1. the agent served **real end users** (production traffic, not test or eval traffic, and not only the team that built it),
2. it had at least **N distinct end users** (I'd start with N = 20, so a team's internal toy doesn't count), and
3. at least **X% of last week's users came back** this week (I'd start around 20%, then tune it per agent type).

**Why this works:**
- **It counts breadth.** One giant agent can't carry it. The platform only wins when many teams succeed. That's what a platform is for.
- **It bakes in quality.** Retention is the most honest quality signal for an agent. Nobody returns to an agent that hallucinates or fails at their task, no matter how good the demo was.
- **It can't be gamed by spending.** Tokens can be inflated. Retained users can't be faked without actually helping people.
- **It's owned by the platform but moved by builders.** That's the right tension: the platform team has to make builders successful, not just make the platform look busy.

---

## 5. How it breaks down (what teams actually work on)

One metric to own, but I'd show the funnel behind it so every platform team knows their lever:

| Stage | Input metric | Platform lever |
|---|---|---|
| **Start** | Teams that make a first working call within 1 day of signing up | Templates, docs, starter agents |
| **Build** | Teams with an agent that passes its eval set | Built-in eval tooling, sample eval sets per agent type |
| **Ship** | Median days from first call to first production traffic | Paved path through security, privacy, and launch reviews |
| **Retain** | Share of production agents still retained after 8 weeks | Monitoring, quality alerts, cost controls, connectors to the data agents need |
| **Expand** | **Second-agent rate**: teams that ship a second production agent within 90 days of their first | The trust signal (below) |

I'd also cut the metric by **agent type**. Agents built for a specific team's own workflow will retain very differently from general-purpose agents, and averaging them hides which type the platform is actually good at.

---

## 6. The leading indicator I'd watch hardest: second-agent rate

Retained production agents lags. It takes weeks to see retention. The earliest signal that the platform is working is **whether a team that shipped one agent ships a second.**

A first agent tells you a team was curious or had a mandate. A second agent tells you the first one was worth it, the platform didn't fight them, and they'd rather build here than roll their own on raw API calls. That's the behavior that compounds, and it's the platform's real moat inside a company where any team could build its own stack.

---

## 7. Guardrails (yes, even with one metric)

The interviewer said one metric to own. I'd still name what I'd never let it break:

- **Cost per retained user.** Agents that retain users by spending 10x the compute aren't a win.
- **Safety incidents.** Data leaks, an agent taking a wrong action, prompt injection pulling out data it shouldn't. One incident can shut the whole platform down for a quarter.
- **Builder satisfaction.** A quarterly survey of builders. If teams hate the platform but use it because they're forced to, retained agents can look fine while a shadow stack grows.

---

## 8. Bold angle: make the metric the gate

Here's what I'd do that goes past choosing a number. I'd make **"retained production agent" a status the platform grants, not just a count it reports.** Every agent gets a public readiness score inside the company: does it pass its eval set, does it meet a quality bar, is it retaining users. Agents that clear it get promoted to an internal agent directory where other employees can find them. Agents that fall below it get flagged to their team.

Why that matters:
- It aligns the metric with what builders want. Teams want distribution. The platform offers distribution in exchange for quality.
- It solves the next problem before it hits: once there are hundreds of agents, the bottleneck becomes employees finding the good ones, not teams building more.

---

## 9. Wrap-Up

One metric: weekly retained production agents, meaning agents with real end users who come back week over week. It counts breadth and quality at once, can't be bought with tokens, and forces the platform team to care about builder success. Behind it: a five-step funnel from first call to second agent, with second-agent rate as the earliest signal. Guardrails on cost, safety, and builder satisfaction. And I'd turn the metric into a gate: clear the quality bar, earn distribution.

---

## Likely follow-ups

- **"Why not end-user task success? That's the real value."** It's the right quality metric for each agent, and builders should own it. But as the platform's one metric it's a ratio with no breadth: one perfect agent and fifty dead ones would score well. Retention is the closest proxy for task success that also scales across every agent type without a custom eval for each.
- **"Some agents are used monthly, like a quarterly planning agent. Doesn't weekly retention punish them?"** Yes, so I'd let builders declare an expected cadence when they ship (weekly or monthly) and measure retention on that window. The default stays weekly because most work agents are.
- **"How do you pick N and X?"** Start from the distribution: look at all production agents, see where the long tail of dead ones sits, and set the bar just above it. Then revisit every quarter so the bar rises as the platform matures.

## Connect to my shipped work

On M365 Copilot mobile, my charter was to grow agent usage, and the brief was to add more agents. When I segmented every agent by who built it, retention told the real story: agents that customers' own organizations built retained about 31% of users, versus about 22% for Microsoft's own and about 6% for third-party. A count of agents would have said nothing; retention by type showed us what was actually valuable. Weekly agent users went from 8K to 45K once we made those agents easy to reach. And on Record, I learned that a quality bar only counts if it gates the launch, which is why I'd make the readiness score a gate here, not a report.
