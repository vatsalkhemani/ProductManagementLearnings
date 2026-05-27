# Product Sense: Design an Agentic AI Customer Support System for Spotify

*Source: StellarPeers*

## Question
Design an agentic AI customer support system for Spotify's paid subscriber base, focusing on high-stakes issues that require investigation, coordination, and verification over time.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Prioritize > Metrics > Risks

---

## Clarify

- **Agentic AI**: A system that can reason and take actions toward a goal within policies and guardrails -- not just answer questions. It can investigate, make decisions, execute actions, and verify outcomes.
- **Scope**: Paid subscribers only (highest revenue impact, highest trust stakes).
- **Focus**: High-stakes issues requiring multi-step investigation, not simple FAQ responses.
- **Autonomy spectrum**: Fully autonomous (no human in the loop) vs. semi-autonomous (human approval at key decision points). I will design for semi-autonomous to start, with a path to autonomy.

---

## Mission and Goal

**Spotify's mission**: Unlock the potential of human creativity by giving a million creative artists the opportunity to live off their art and billions of fans the opportunity to enjoy and be inspired by it.

**Customer support's role**: Protect the subscriber relationship. When something goes wrong (billing error, lost playlists, account compromise), the quality of the resolution determines whether the user stays or churns. For paid subscribers, each resolution is a retention event.

**Product goal**: Resolve high-stakes support issues faster, more accurately, and with greater transparency than human-only support -- while maintaining trust.

**Business goals**:
- Reduce support cost per ticket
- Increase first-contact resolution rate
- Improve CSAT for high-stakes issues
- Reduce subscriber churn attributable to support experiences

---

## User Segments

| Segment | Description | Support Impact |
|---|---|---|
| **Paid individual subscribers** | Single account, pay monthly | High volume, moderate stakes per ticket |
| **Family plan managers** | Manage 2-6 accounts, pay more | Higher stakes (multiple people affected), complex account issues |
| **Student plan users** | Discounted, verification required | Frequent verification issues, lower revenue per user |
| **Premium Duo users** | Shared with partner | Moderate complexity, billing disputes |

**Prioritize: Paid individual subscribers.** Highest volume, highest total revenue impact, and the system can be expanded to family/student after proving the model.

---

## Pain Points (High-Stakes Issues)

Grouping by problem area:

**Account and access issues**:
- Locked out of account (password reset failures, compromised accounts)
- Account merge requests (multiple accounts with different playlists)
- Wrongful account suspension

**Billing issues**:
- Unexpected charges (price changes, accidental upgrades, failed cancellations)
- Payment method failures (card expired, bank blocked)
- Refund requests for service outages or feature failures

**Content and playback issues**:
- Lost playlists (years of curation vanished)
- Songs becoming unavailable (licensing changes)
- Cross-device sync failures (different libraries on different devices)

**Priority: Billing issues.** These are the highest-stakes for trust and retention. A user who feels wrongly charged will churn faster than a user with a playback bug. Billing is also the most automatable -- the data is structured (transactions, plans, payment methods).

---

## Solution Design

### Core Architecture: Ownership Loop

The agentic AI follows a six-step cycle for each ticket:

**Understand** > **Diagnose** > **Decide** > **Act** > **Verify** > **Learn**

1. **Understand**: Parse the user's issue. Classify it (billing, access, content). Extract key details (transaction dates, amounts, account state).

2. **Diagnose**: Investigate the root cause. Pull transaction history, check payment processor logs, compare plan state vs. what the user expected. Identify the discrepancy.

3. **Decide**: Based on policies and guardrails, determine the resolution. Is this a clear case (refund eligible) or ambiguous (needs human judgment)?

4. **Act**: Execute the resolution. Issue the refund, adjust the plan, update the payment method. Or escalate to a human agent with full context.

5. **Verify**: Confirm the action was successful. Check that the refund posted, the plan is correct, the user can access their account. Send the user a confirmation with details.

6. **Learn**: Log the case. Feed outcomes back into the model for future similar issues. Flag edge cases for policy team review.

### Operating Model

**Policies** define what the agent CAN do:
- Auto-refund up to $X for billing errors with clear evidence
- Auto-unlock accounts with successful identity verification
- Auto-escalate to human when confidence is below threshold

**Guardrails** define when the agent MUST escalate:
- Refund amount exceeds $X
- User explicitly requests a human
- Issue involves legal, regulatory, or safety concerns
- Confidence score below threshold on diagnosis
- Multiple failed resolution attempts

### UI/Interaction Design

- **Progress visibility**: User sees each step the agent is taking ("Checking your transaction history..." "Found the discrepancy..." "Issuing refund...")
- **Autonomy transparency**: Clearly indicate when the agent is acting vs. when it is waiting for human approval
- **Handoff legibility**: If escalating to a human, transfer the full context so the user does not repeat themselves

---

## Success Metrics

**North Star**: First-contact resolution rate for high-stakes issues (% resolved without escalation or follow-up).

**Supporting metrics**:
- Mean resolution time (target: 50% reduction vs. human-only)
- CSAT for AI-resolved tickets vs. human-resolved tickets
- Escalation rate (should decrease over time as agent improves)
- Cost per ticket (AI vs. human)
- Subscriber retention rate within 30 days of a support interaction

**Guardrails**:
- Wrongful action rate (agent took incorrect action, e.g., refunded wrong amount)
- Escalation-to-human success rate (when agent escalates, does the human resolve it successfully?)
- User opt-out rate (users who switch to "talk to a human" immediately)
- Repeat contact rate (user comes back with the same issue -- means it was not actually resolved)

---

## Risks

| Risk | Mitigation |
|---|---|
| **AI takes wrong action on billing** (issues incorrect refund, cancels wrong plan) | Start semi-autonomous: AI proposes, human approves for first 3 months. Gradually increase autonomy as error rate drops below threshold. |
| **Users do not trust AI for high-stakes issues** | Transparency-first design. Show the agent's reasoning. Always offer human escalation. |
| **Edge cases the AI cannot handle** | Clear escalation paths. Log all edge cases for training. Weekly review of escalated tickets by policy team. |
| **Over-automation erodes human expertise** | Keep humans in the loop for complex cases. Use AI to augment, not replace, the support team. |

---

## Launch Approach

1. **Phase 1 (Month 1-2)**: Shadow mode. AI runs alongside human agents, proposes resolutions, but humans execute. Measure accuracy.
2. **Phase 2 (Month 3-4)**: Semi-autonomous. AI executes simple, high-confidence cases (clear billing errors under $X). Humans handle the rest.
3. **Phase 3 (Month 5+)**: Expand autonomy. AI handles majority of billing issues. Humans focus on complex, novel, and high-value cases.
