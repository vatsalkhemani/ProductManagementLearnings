# Design a payment system.

## The answer in one breath

A payment system takes "pay $50," checks it isn't fraud, gets the card's bank to approve it through a processor, and records the money movement in a ledger that can't be quietly edited. The hard problem is the network failing mid-payment: if my charge request times out, I don't know whether it went through, and a retry could charge twice. The answer is idempotency (each attempt carries a unique key, so a retry returns the first result instead of charging again), an explicit state machine, and daily reconciliation that catches anything stuck in between. The forward angle: AI agents paying on people's behalf move the question from "did we charge twice" to "did the person actually agree to this."

---

## 1. Clarify the scope

- **What kind?** I'll design the checkout side: a merchant (say an app on Google Play, or a shop using Google Pay) charging a customer's card or wallet. Not a bank, not peer-to-peer.
- **Scale:** assume 10,000 payments a second at peak, across many countries and payment methods.
- **Non-negotiables:** never charge twice, never lose a payment, and keep a full audit trail. Speed matters (a checkout should finish in a couple of seconds), but correctness wins every tie.

---

## 2. The boxes it passes through

```
Checkout --> Payment service --> Risk check --> Processor / card network --> Ledger
(creates     (records the        (fraud         (bank approves, money        (append-only
 payment +    attempt, drives     score)         is reserved, later           record) + daily
 unique key)  the state)                         captured and settled)        reconciliation
```

| Box | What it does, plainly |
|---|---|
| **Checkout** | Creates the payment with an idempotency key: a unique ID for this attempt, generated once and reused on any retry. |
| **Payment service** | Writes the attempt to its database as `CREATED` before calling anyone, then records every state change. |
| **Risk check** | Scores fraud from device, history, amount, and location: approve, decline, or ask for extra verification. |
| **Processor and card network** | The processor routes the request through Visa or Mastercard to the customer's bank, which approves and reserves the money (authorization). The merchant collects it (capture), and money actually moves in a batch a day or two later (settlement). |
| **Ledger** | Every movement is a pair of entries that sum to zero: customer owes $50, merchant is owed $50. Entries are only added, never edited; a refund is a new pair, not a delete. |

---

## 3. The one hard problem: when the network fails mid-payment

The service sends "charge $50." Ten seconds pass. Timeout. Either the request never arrived, or the charge went through and the reply was lost, or it's still processing. From where I sit, they look identical. Retry blindly and I might charge twice; give up and I might have charged the customer while telling them it failed, so they pay again.

**How I'd handle it:**

1. **Idempotency keys end to end.** The checkout's key travels with every request. My service stores each key with its result. A retry with the same key returns the stored result instead of doing the work again. I pass the key on to the processor too (Stripe and Adyen support this), so their side also refuses to charge twice.
2. **A state machine, written down before each step.** `CREATED --> AUTHORIZING --> AUTHORIZED --> CAPTURED --> SETTLED`, with `FAILED` and, importantly, `UNKNOWN`. If a call times out, the payment goes to `UNKNOWN`, not `FAILED`. The customer sees "processing," not "failed."
3. **Resolve unknowns by asking, not guessing.** A background job asks the processor, "what happened to payment key X?", and moves it to the right state.
4. **Reconciliation.** Every day, match my ledger line by line against the processor's settlement file. Anything that doesn't match goes to a queue for a person to review.

The line I'd say in the room: you can't get exactly-once delivery over an unreliable network. You get at-least-once delivery plus idempotent processing, which behaves like exactly-once.

---

## 4. Other design choices

- **Database:** strongly consistent, with transactions, for payment state and the ledger (a relational database, or Spanner across regions). Eventual consistency is fine for dashboards, never for balances.
- **Retries:** limited, with growing waits. Never auto-retry a hard decline (stolen card, closed account), and cap retries on soft declines like insufficient funds; card networks fine merchants who hammer declined cards.
- **Payment methods:** local rails are first-class. India's UPI, where Google Pay is one of the biggest apps, handled close to 20 billion transactions a month in 2025.

---

## 5. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Fraud strictness | Block more fraud vs decline good customers (a false decline is a lost sale and a lost customer) | Tune by segment; step up verification instead of declining when unsure |
| Speed vs checks | Every extra check adds time at checkout | Run risk checks in parallel with the other work; keep the slow ones for high-risk payments |
| What the user sees during "unknown" | "Failed, try again" invites double payment | Show "processing, we'll confirm shortly," and notify when resolved |
| Build vs buy | Own the processor stack vs use Stripe or Adyen | Buy at first; build only where scale or local rails justify it |

---

## 6. Why it matters to the product

Payments are invisible when they work and unforgivable when they don't: a double charge means a support ticket, a chargeback fee, and a lost customer. At Google, payments sit under Play, YouTube Premium and Music (150M subscribers including trials), Cloud billing, and Google Pay, so this is trust across the company.

---

## 7. Wild card: when the buyer is an AI agent

Agents are starting to book and buy for people, and in 2025 Google proposed an Agent Payments Protocol (AP2) for this. The old protections assume a human is present at checkout to tap and approve. With an agent, the new hard question is authorization: did the person actually agree to this purchase, at this price?

The design I'd push: a signed "mandate," created when the person states the task ("book a hotel in Kyoto under $200 a night, April 3 to 6"), and a second signed approval of the specific cart. The mandate works like an idempotency key for intent: the agent can retry, compare, and shop, but it can only pay for what the person signed. The ledger records which mandate authorized each payment, so a dispute has a clear answer. I'd ship it first for low-risk, capped purchases, with the human approving anything over the cap.

---

## Likely follow-ups

- **Where does the idempotency key come from?** The client generates it once per checkout attempt; the server keeps it at least as long as any retry could arrive, typically a day or more.
- **Why not just store a balance and update it?** An updated number loses history and can be corrupted by two writes racing each other. An append-only ledger lets you rebuild any balance at any moment and explain every cent.
- **What's your north star metric?** Successful payments as a share of legitimate attempts, with guardrails on duplicate charges (target: zero), fraud loss rate, and false decline rate.

## Connect to my shipped work

This isn't a card payment system, but as an engineer I worked on Microsoft's Enterprise Ordering Center, the pipeline that turns approved quotes into orders across 9 Volume Licensing programs and $80B+ in annual transaction value. The failure mode I learned to respect was things stuck in between states. Return requests in the adjacent return system kept getting stuck, so I built an Azure Function to resolve the recurring cases automatically, which removed about 15 critical incidents and 70 developer hours of triage a week. That's the same job a reconciliation job does in a payment system.
