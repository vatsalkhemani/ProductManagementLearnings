# Agentic: Design a Personal Finance Agent

## Question
Design an AI agent for personal finance.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solution > Autonomy Decision > Failure Modes > Metrics > Risks > Launch

---

## Clarify

- **What does "personal finance agent" mean here?** Not just a chatbot that answers "how should I budget?" An *agent* — meaning it can take actions (move money, pay bills, rebalance, alert) on behalf of the user, within bounds the user sets.
- **Scope of action**: I'll design for read-everywhere, write-bounded — the agent can see all accounts (read), and can act within explicit user-authorized actions (transfers between linked accounts, paying bills from a known biller list, moving idle cash to high-yield).
- **User**: US consumer, 30-50, mid-to-upper income. Multiple accounts, multiple subscriptions, would benefit from coordination but doesn't have a financial advisor.
- **Regulatory**: Read access via Plaid-style aggregation. Write access via the user's own connected banks and payment rails, never on behalf of a third party. The agent is not giving investment advice (that's a regulated activity); it's executing user-authorized actions.

The reframe: the personal finance space is crowded with budgeting apps (Mint, YNAB) and robo-advisors (Wealthfront, Betterment). The agentic unlock isn't "see your accounts in one place" — that's solved. It's **acting**: moving money to where it belongs, paying bills on time, catching overdrafts before they happen, automating decisions the user has been meaning to make for two years.

---

## Mission and Goal

**Mission**: Make every dollar in your accounts work the way you said you wanted it to.

**Product goal**: Take ownership of the routine financial decisions the user has already made in principle but never executes — sweeping idle cash, paying bills on time, surfacing subscriptions to cancel, rebalancing toward target allocation.

**Business goal**: $10-20/month subscription. The math: the agent should save the user that much in interest, fees, and missed-bill penalties in the first quarter.

---

## User Segments

| Segment | Financial state | What they'd pay the agent to do |
|---|---|---|
| **Dual-income, no kids** | High income, lots of accounts, mental overhead | Coordinate; sweep idle cash; cancel forgotten subscriptions |
| **Young family** | Income climbing, savings sporadic, college on the horizon | Force discipline; automate savings rules; catch overdrafts |
| **Pre-retirement** | Multiple investment accounts, complex tax picture | Rebalance; tax-loss harvest; coordinate withdrawals |
| **Gig / variable income** | Income unpredictable, hard to plan | Cash-flow smoothing; catch low-balance moments before they hit fees |

**Prioritize: Dual-income, no kids.** Highest willingness to pay, most accounts to coordinate, fewest emotional triggers (no joint-account dynamics yet, no kid expenses to argue over).

---

## Pain Points (DINK segment)

1. **Idle cash sitting in checking.** $10K+ earning 0.01% because moving it is a chore.
2. **Subscriptions piling up.** Streaming, software, gym, app trials — most users have $200+/month of "I'll cancel that" they haven't canceled.
3. **Bills paid late or wrong.** Every account has its own portal, due date, auto-pay setting. Tracking failure is when one misses.
4. **No coordinated savings policy.** Money lands in checking and stays. No automated rule pushing it toward goals (down payment, IRA, brokerage).
5. **Tax-relevant moments missed.** Tax-loss harvest opportunities, IRA contribution windows, HSA reimbursement deadlines.

**Top three:** idle cash, subscriptions, bill payment. These are the wedges where the agent can demonstrate value in week one.

---

## Solution Design

### Core experience: A coordinator, not a chatbot

The agent has three modes, layered:

**1. Observer.** Connects to all accounts via Plaid. Surfaces a weekly briefing: balances, upcoming bills, idle cash, subscription anomalies, low-balance warnings, savings progress. Read-only. **Most value here is just clarity; many users stay in this mode for weeks.**

**2. Suggester.** Surfaces specific actions: "You have $12K idle in checking. Move $10K to your high-yield savings account?" One-tap approval. **Action is the user's, not the agent's.**

**3. Auto-pilot.** User pre-authorizes specific rules ("any cash over $5K in checking moves to savings on the 1st", "pay all bills 2 days before due date from this account"). Agent executes automatically. **Each rule is opt-in, named, reviewable, with a clear undo and audit log.**

The autonomy ramp is the product. Users start at Observer, graduate to Suggester after a few weeks of trust, opt into Auto-pilot rules one at a time.

### Three differentiators

1. **The "I'll handle that" mode.** Users want financial routines automated without rebuilding their whole money system. Each automation is a small contract: name the rule, name the account, name the trigger.
2. **Subscription audit.** Surfaces every recurring charge, sorted by "haven't used in 90 days." One-tap initiate-cancellation flow (the agent navigates the cancellation, the user confirms).
3. **Pre-emptive alerts.** "Your checking will dip below $500 in 4 days based on your typical spending — should I move $1K from savings?" The agent runs ahead of the problem.

---

## Autonomy Decision

For each action class, place on the spectrum:

| Action | Default level |
|---|---|
| Showing balances and forecasts | L5 (full auto) |
| Suggesting a transfer or savings move | L1 (suggest only) |
| Executing a pre-authorized rule | L4 (act with audit) |
| Initiating a subscription cancellation | L2 (draft and user confirms) |
| Any one-time action over $X (user-defined) | L2 (confirm) |
| Investment trade or rebalance | L2 (confirm), or never (out of scope without advisor registration) |

The cost of being wrong here is real and irreversible (money moved is money moved). Default conservative; the user earns the agent's autonomy by setting explicit rules.

---

## AI-Specific Failure Modes

| Failure mode | Why it matters here | Mitigation |
|---|---|---|
| **Wrong transfer** | Real money moved to wrong place | All transfers L2 minimum; daily transfer limits; one-tap reverse for 24 hours |
| **Hallucinated balance / transaction** | Agent shows numbers that aren't real | Numbers always come from Plaid pull; never generated by the model; UI distinguishes "from your bank" vs "agent commentary" |
| **Phishing / impersonation through agent UI** | Bad actor tells user "your agent says you need to move money to..." | Never request external transfers from chat; UI hard-walled from action prompts |
| **Misclassified bill** (skipping a payment thinking it's a subscription) | Late fees | Confirmation flow on auto-pay rules; user-reviewable categorization |
| **Account credentials compromise** | Worst case scenario | Read-only Plaid by default; write actions only on user's own accounts via their bank's APIs (no stored credentials) |

---

## Success Metrics

**North Star**: Active users with at least 2 automation rules running per month, retained at 12 months.

Two-rule floor is what separates "downloaded" from "lives in their financial life." 12-month retention is the right horizon — finance products are evaluated annually.

**Supporting metrics**:
- Idle cash moved to higher-yield (dollar volume, by user)
- Subscriptions cancelled per active user
- Bills paid through the agent (volume, on-time rate)
- Average automation rules per user
- Trial-to-paid conversion (target: 25%+)

**Quality / guardrails**:
- Wrong-action rate (must trend to zero; ship-blocker)
- User-reversed actions in 24-hour window (signal that agent is acting wrong)
- "Talk to a human" / cancel-subscription rate
- Average days to first authorized automation (faster = better; signal of trust)
- Account-connection security incidents (zero tolerance)

---

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Agent makes a wrong transfer and user loses real money | Daily transfer limit; 24-hour reverse; explicit per-rule authorization; insurance |
| User assumes agent gives investment advice | UI explicitly says "this is automation, not advice"; never recommend specific securities |
| Plaid outage breaks the read pipeline | Cached state shown with timestamps; graceful degradation; no actions taken on stale data |
| Banks change their APIs and break write flows | Multi-bank coverage; fallback to suggest-only mode |
| Regulatory creep (CFPB / SEC) | Stay in "automation, not advice"; consult counsel quarterly; transparent practices |

---

## Launch Approach

1. **Phase 1 — Observer mode only, 5,000 design-partner users.** No actions yet. Validate the briefing and surfacing experience. Earn trust.
2. **Phase 2 — Suggester mode, with 3 named automations: idle-cash sweep, subscription cancellation, bill pay.** Paid tier launches.
3. **Phase 3 — Auto-pilot rules + tax-aware features.** Adjacent segments (young families, pre-retirement).

---

## Wrap-up

The agent design question rewards being explicit about the *autonomy ramp* and the *failure modes that matter*. I'd build a coordinator that starts read-only, earns the right to suggest, earns the right to act under specific rules — never "AI runs your money." The wedge is idle cash, subscriptions, and bill pay because they're high-volume and the user has already decided in principle; the agent just executes. North Star is two automation rules at 12 months because finance is a long-cycle product. The risk to design around is wrong action — every transfer has a limit, a confirmation, and an undo, and the agent never crosses the "advice" line.
