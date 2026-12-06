# Agentic: Handling Tool Failures and Human-in-the-Loop

## Question
How do you handle tool failures in an AI agent, and what's the right human-in-the-loop strategy?

## Structure
Frame > Tool Failure Taxonomy > Handling Tool Failures > The HITL Spectrum > When HITL Triggers > Worked Example > Pitfalls > Wrap-up

---

## Frame

Two questions, deeply related.

Agents call tools (APIs, databases, browsers, payment rails) to get work done. **Tools fail constantly.** APIs return 500s, rate-limit, return malformed data, time out. Modern agents see tool failure rates of 5-30% depending on the tool ecosystem.

Human-in-the-loop is the safety net underneath tool failures *and* the design lever for trust. The question is when to invoke a human, and how cleanly the handoff works.

The seniority signal: production agents are 60% tool-handling code and HITL routing, 40% reasoning. Most candidates design around the model and treat the rest as plumbing. It isn't.

---

## Tool Failure Taxonomy

Five distinct failure modes — each needs a different handler:

### 1. Transient failures
- Timeouts, rate limits, 502 / 503, network blips
- **Strategy**: Retry with backoff. Cap retries. Surface to user only on final failure.

### 2. Malformed responses
- Tool returns 200 but the payload is garbage, missing fields, schema-broken JSON
- **Strategy**: Strict schema validation at the tool boundary. Don't pass invalid data into the model. Retry once with a clarification, else degrade.

### 3. Wrong-result failures
- Tool returns plausible data that's actually wrong (search returns irrelevant results; database returns stale data)
- **Strategy**: Hardest to detect. Use cross-checking when high-stakes — call a second tool or different query path. Confidence calibration on the result.

### 4. Permission / auth failures
- 401, 403, scope-too-narrow errors
- **Strategy**: Don't retry; ask the user for permission re-grant. Bypass with HITL where possible.

### 5. Capability failures
- The tool simply can't do what the agent expected (no API for that, the feature was deprecated, the user is in the wrong region)
- **Strategy**: Re-plan. The agent's plan was wrong; replanning with the new constraint is the recovery.

The first thing a production agent does well is **distinguish these five at the boundary** and route appropriately. Bad agents treat every tool failure as "I'll just try again" and spiral.

---

## Handling Tool Failures

### Defense layers, in order:

**1. Boundary contracts.** Every tool call has a strict input and output schema. Validate both ways. Reject malformed responses at the boundary, don't let them poison the agent's reasoning.

**2. Bounded retries.** Each tool has a retry policy: max attempts, backoff, conditions. The agent doesn't decide whether to retry — the harness does, based on the error class.

**3. Confidence on results.** Tools return both data and a confidence signal where possible. A search that returns 0.3-relevance results triggers different handling than 0.9.

**4. Re-planning.** When a tool fails terminally, the agent re-plans rather than retries the same path. Re-planning is bounded too (max 2-3 re-plans, then escalate).

**5. Graceful degradation.** When a non-critical tool fails, the agent proceeds with reduced scope and tells the user. "I couldn't fetch your calendar, but I drafted the email based on the prior conversation."

**6. Escalation to human.** When confidence drops below threshold, when stakes are high, when re-planning has failed — escalate.

### Anti-pattern: the silent loop

Agents that retry the same failing tool 20 times, burning tokens, while the user waits. This is the canonical bad agent. Hard cap on retries, hard cap on plan iterations, hard cap on time.

---

## The HITL Spectrum

Five autonomy levels for the agent, mapped to when humans are involved:

| Level | What the agent does | Human role |
|---|---|---|
| **L1 — Advise** | Suggests; doesn't act | Human does everything |
| **L2 — Confirm** | Drafts the action; waits for human approval before executing | Approve / edit / reject |
| **L3 — Act with audit** | Acts, logs everything, human can review and reverse within a window | Audit + reverse, not approve each |
| **L4 — Act with escalation** | Acts on confident cases; escalates uncertain ones | Handles escalations only |
| **L5 — Full autonomous** | Acts without human oversight | Reviews outcomes in aggregate |

Most production agents live at L2-L4. L5 is rare and usually limited to narrow, well-evaluated domains (ad bidding, content moderation, market-making).

The right level for a given action depends on **reversibility × stakes × confidence**:

- Low stakes + reversible → L4 or L5
- High stakes + reversible → L3 with audit
- High stakes + irreversible → L2 (confirm) or higher human involvement
- Anything where the agent's confidence is below threshold → escalate up the spectrum

The product design move: **autonomy is per-action-class, not per-agent.** A single agent might be L4 on email triage and L2 on bill payment.

---

## When HITL Triggers

Five triggers worth designing in:

1. **Low model confidence on the plan or output.** Calibrated confidence below threshold → escalate.
2. **Tool failure cascade.** Two or more tool failures in the same task → escalate; the agent's plan likely doesn't fit reality.
3. **Irreversible action threshold.** Any action over an authority limit, any destructive action, any external commitment.
4. **User-flagged trigger.** Specific words ("I want a human"), specific account states (recent complaint).
5. **Out-of-distribution input.** Input that doesn't match any pattern in the training / eval set.

The good design names *the trigger conditions explicitly* and shows them to the user.

### Handoff design — the part most candidates miss

When the agent escalates to a human, the handoff has to be **fast and complete**:

- The human gets the full context: user's original request, agent's plan, what it tried, what failed, current state, recommended next action.
- The user doesn't have to repeat themselves.
- The handoff happens inside the same conversation thread, not a new ticket.
- The human can act *and* the agent learns from the resolution (the handoff becomes training data for next time).

Bad handoffs are why HITL programs fail. The human resolves the case, and the agent never gets smarter.

---

## Worked Example: AI Customer Support Agent

Walking through a real flow:

1. User: "I was double-charged for my subscription this month, please refund."
2. Agent calls `get_billing_history(user_id)`. Tool returns 200 but two records have null amounts (malformed response). Schema validator catches it.
3. Agent retries once with a clarification. Still malformed. Boundary contract rejects.
4. Agent re-plans: try `get_transactions_by_date_range` instead. Returns clean data showing the double charge.
5. Agent identifies the duplicate charge with high confidence. Refund amount is $14.99, below the $50 auto-refund threshold.
6. **Action authorized at L4** (act with escalation): agent issues refund, logs the action, confirms with user.
7. User: "Thanks, also I never got my December credit, can you check that?"
8. Agent investigates. December credit was processed via a legacy system the current tools don't cover. Tool capability failure.
9. Agent re-plans, can't find a path. **Escalates to human** with full context: original request, refund just issued, December credit investigation, what was checked.
10. Human picks up in the same thread with all context loaded. Resolves in 30 seconds.
11. The resolution feeds back: a new tool integration is queued, the escalation is logged for pattern analysis.

The agent handled what it could, escalated cleanly, the user never repeated themselves. That's the design.

---

## Pitfalls

1. **Treating all tool failures the same.** Retry-on-everything is a spiral pattern. Distinguish the five classes.
2. **No retry cap.** Agents that try forever burn tokens and trust.
3. **Silent failures in the model.** The model continues reasoning on broken tool output — the boundary contract must reject upstream.
4. **HITL as a dumping ground.** If 40% of cases escalate, the human team can't scale. The escalation rate is a product metric — design to drive it down through tool quality.
5. **Bad handoffs.** Humans receiving "agent escalated this" with no context. Forces user to repeat themselves; humans hate it; trust dies.
6. **Confidence theater.** Models report confidence numbers that are uncalibrated to actual success rate. Calibrate or don't use confidence as a routing signal.
7. **No learning from escalations.** Every escalation should produce either a tool fix, a prompt fix, an eval case, or a HITL pattern doc.

---

## Wrap-up

Tool failures are the dominant production failure mode for agents and HITL is the safety net. The design: distinguish the five failure classes at the tool boundary, bound retries and re-plans, escalate when confidence drops or stakes rise. Autonomy is per-action-class, not per-agent — the same agent can be L4 on safe actions and L2 on irreversible ones. Handoffs have to carry full context or the HITL program collapses under its own weight. The metric that tells you the design is healthy: **escalation rate trending down over time while wrong-action rate stays near zero.** Both at once is the product working.

---

## Connect to my shipped work

The canonical case I'd anchor this in: the Seller AI Assistant Phase 4 agentic non-standard quote automation in Enterprise Commerce. The Decision Agent + Platform Admin governance role is exactly the per-action-class autonomy pattern from this answer. Standard quote actions ship at higher autonomy (revised custom-quote autonomous rate >75%), exception flows escalate to humans with full context, and the Platform Admin role lets enterprise customers configure where the line sits. The 700% deal-quality lift came from getting that design right — not from making the agent more autonomous everywhere. See [microsoft-pm-ec/seller-ai-assistant.md](../../../experience/projects/microsoft-pm-ec/seller-ai-assistant.md).
