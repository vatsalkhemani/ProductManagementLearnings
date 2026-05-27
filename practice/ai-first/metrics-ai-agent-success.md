# Metrics: Measuring Success of an AI Agent

## Question
How would you measure the success of an AI agent (one that takes actions on behalf of a user)?

## Structure
Clarify > Company Goal + Product Goal > Product Stage > User Segmentation > Funnel > Three-Bucket Framework > North Star > Supporting > Guardrails > Wrap-up

---

## Clarify

- **What kind of agent?** I'll assume a task-completion agent — the user states a goal in natural language, the agent reasons, calls tools, takes actions, and returns a completed task. Examples: book my travel, file my expense report, resolve this support ticket. Not just a chatbot.
- **B2B or B2C?** I'll cover both but lead with a B2B agent (e.g., a customer-support agent), since metrics there are sharpest. The framework generalizes.
- **Autonomy level?** Mid-spectrum: agent acts, but high-risk actions need human confirmation. This is most common in production today.

The interview reframe: chatbots are measured by engagement, agents by **completed tasks**. The whole metric shape changes when you go from "did the user keep chatting?" to "did the agent finish the work?"

---

## Company Goal + Product Goal

**Company goal**: Replace human labor on a defined task class — at higher quality, lower cost, faster turnaround.

**Product goal**: Reach a task completion rate and quality threshold where the agent is the *default* path, not a fallback for the human team.

---

## Product Stage

**Early growth.** Agents are real but not yet trusted at scale. The fight is for the *autonomy ramp* — earning the right to handle more cases without human review.

---

## User Segmentation

For a B2B customer-support agent:

| Segment | Use pattern |
|---|---|
| **Customer (end user)** | Files the ticket; wants resolution |
| **Customer-success agent (human)** | Receives escalations; needs quick context handoff |
| **Operations leader (buyer)** | Watches resolution rate, cost-per-ticket, CSAT |

The agent's success has to satisfy all three. End user wants resolution; human agent wants clean handoffs on hard tickets; ops leader wants the math to work.

---

## Funnel

| Stage | What it captures | Metric |
|---|---|---|
| **Engagement** | User starts a task with the agent | % of tickets routed to agent |
| **Understanding** | Agent correctly identifies the task | Intent / task classification accuracy |
| **Planning** | Agent generates a viable plan | % of plans that execute without re-planning |
| **Execution** | Agent completes each step | Step success rate; tool call success rate |
| **Completion** | Task is done end-to-end | Task completion rate |
| **Resolution** | Customer is actually satisfied | Resolved-without-followup rate; CSAT |

This funnel matters more than the engagement funnel because each stage can fail differently. A high engagement rate with low completion is a worse product than the opposite.

---

## Three-Bucket Framework

### Goal Metrics
- **Task completion rate** — % of tasks the agent finishes end-to-end without human handoff
- **Cost per resolved task** — agent cost vs human cost on equivalent tasks
- **Time to resolution** — vs human baseline

### Health Metrics
- **% of total tasks handled by agent** (coverage)
- **% of agent tasks that escalate to a human**
- **Repeat-task rate** (the same user filing the same task — signal the agent didn't really resolve it)
- **User opt-out rate** (% of users who choose "talk to a human" immediately)

### Performance / Quality Metrics
- **Tool-call success rate** (% of agent tool calls that return valid results)
- **Plan-revision rate** (how often the agent re-plans mid-task — signal of fragility)
- **Latency to first action and total task latency**
- **Wrong-action rate** (took an action the user didn't intend or couldn't undo)

---

## North Star Metric

**Resolved task rate at acceptable quality** — % of tasks the agent completes end-to-end *and* the user does not re-open within 7 days.

Two clauses, both load-bearing:
- Completion alone is misleading (you can mark a ticket "resolved" while the user is still frustrated)
- Quality alone is misleading (a hand-off to a human can have high quality but doesn't reflect agent value)

The 7-day re-open window converts "resolved" from agent self-report into customer-validated.

---

## Supporting Metrics

1. **Coverage** — % of incoming tasks the agent attempts. Without coverage, completion rate is meaningless.
2. **Escalation success rate** — when the agent does escalate, does the human resolve it? (signal that context handoff is good)
3. **CSAT delta** — agent-resolved tickets vs human-resolved
4. **Cost per resolved task** — the business-case metric
5. **Autonomy ramp** — % of resolutions executed without human confirmation, tracked over time. The slope of this curve is the product's actual progress.

---

## Guardrail Metrics

The metrics that catch the agent being unhealthy beneath good completion:

- **Wrong-action rate** — agent took an irreversible or harmful action. Ship-blocker if rising.
- **Repeat-task rate** — user comes back with the same issue. Signal the resolution was nominal, not real.
- **Confidence calibration** — does the agent's stated confidence correlate with actual success? (Overconfident agents are worse than uncertain ones.)
- **Plan-revision blowup rate** — agents that re-plan more than N times often spiral; should be hard-capped.
- **PII / sensitive-data exposure** — agent should never include secrets in tool calls or logs.
- **Human reviewer load** — if agent escalates rising % of tasks, the cost story is breaking.

---

## How this differs from non-agent AI metrics

| Non-agent (chatbot) | Agent |
|---|---|
| Engagement (turns per session) | Task completion rate |
| Thumbs up/down | Resolved without re-open |
| Time in session = good | Time in session = bad (faster = better) |
| Latency per response | Latency to *finish* |
| User retention | Task volume + retention |

Most candidates carry chatbot metrics into agent answers. Naming this distinction is a seniority signal.

---

## Wrap-up

For an agent, the central question is "did it finish the work?" — not "did the user enjoy the conversation." North Star is resolved task rate validated by no re-open within 7 days. The supporting story has to include coverage (without it, completion rate is gamed by skipping hard tasks), cost per resolved task (the business case), and autonomy ramp (% of resolutions without human confirmation — the product's actual progress trajectory). The guardrail to watch hardest is wrong-action rate, because a single irreversible mistake is worth more than 1,000 successful tasks in the trust math.

---

## Connect to my shipped work

I'm the Mobile Business Update DRI for Agents on M365 Copilot mobile and own the weekly scorecard. The metrics in this answer aren't theoretical for me — I run them. Recent reality: 35.8K mobile Agent AU vs 490K web (the parity gap is the primary metric to close), custom-built agent retention at 31.2% (highest tier — autonomy + bespoke task fit), 5% self-pin vs 53% org-pin (admin push currently dominates over user pull). The agent-vs-chatbot framing here is the exact distinction I make every week — stop measuring agents on engagement metrics from the chatbot era. See [microsoft-pm-m365/agents-on-mobile.md](../../../experience/projects/microsoft-pm-m365/agents-on-mobile.md) and [microsoft-pm-m365/metrics.md](../../../experience/projects/microsoft-pm-m365/metrics.md).
