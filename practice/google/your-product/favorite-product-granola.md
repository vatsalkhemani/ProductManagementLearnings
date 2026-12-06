# What's your favorite product and why? How would you improve it and measure it?

## The answer in one breath

My favorite product is Granola, the AI meeting notepad, because it makes your notes better instead of replacing you: you type three scrappy words, and after the call it fills in the rest from the transcript, with no bot joining the meeting. Where it falls short is what happens between meetings: the promises people make in a call ("I'll send that over by Friday") end up buried in a note nobody reopens. I would build Follow-through: Granola pulls out every commitment, keeps one running list per person and per account, and shows you what's still open three minutes before your next meeting with them. The north star is commitments closed on time per weekly active user, with invented or misattributed commitments as a hard guardrail.

---

## 1. What It Is

A notepad for meetings. It listens to your computer's audio (or your phone, in person) while you jot rough notes, then rewrites your notes into a clean document grounded in the transcript. It's built for people who live in back-to-back meetings and need to remember what was decided.

---

## 2. Why I Love It

**It enhances your notes instead of replacing them.** Every other meeting tool hands you its summary. Granola starts from yours. The three words I typed ("pricing: worried about seats") become the headline, and the transcript fills in the detail under them. So the note reflects what *I* thought mattered, and I stay the author. That's the core insight: people don't want an AI to decide what was important in their meeting. They want help with the parts they couldn't write down fast enough.

**No bot joins the call.** Otter, Fireflies and Fathom send a visible participant into the meeting, which changes the room: people get guarded, and some customers ask you to remove it. Granola captures audio on your own device, so there's no social cost to using it. Choosing not to build the bot was the hard product call, and it's the reason it spread person to person.

**The proof is retention, and the business model compounds.** Granola kept about half its users after 10 weeks, with roughly 6 meetings a week per user (per its 2024 Series A post), which is very high for a productivity tool. It's a per-seat subscription, and the growth loop is built in: when I share a note with a customer or teammate, they see what a Granola note looks like, and that's how teams adopt it. Its May 2025 Series B valued it at about $250M, and its March 2026 Series C at about $1.5B.

---

## 3. Who Uses It (and who I'd improve it for)

**Clarifying assumptions for the improve half:** I'm the PM at Granola. The goal is retention and seat expansion inside paying teams, not new-user acquisition. Desktop and mobile both in scope. Timeline: a v1 in one quarter.

| Segment | Description | Prioritization |
|---|---|---|
| **Customer-facing roles** | **Account executives, customer success, recruiters. 20 to 30 external calls a week, promises made to outsiders.** | **Chosen. A missed promise here costs a deal or a candidate, and they already pay for tools that save them time.** |
| Founders and investors | Granola's earliest fans. Many meetings, lots of intros promised. | Same need, much smaller group, and already loyal. |
| Managers in internal meetings | 1:1s, standups, reviews | Commitments are internal and often already land in Jira or Asana. Lower pain. |
| Researchers and consultants | Interviews, discovery calls | Need synthesis across interviews more than follow-through. A different feature. |

**Why customer-facing wins:** highest frequency of commitments, highest cost when one is dropped, and they're the users most likely to pull a whole team onto paid seats.

---

## 4. Persona

**Priya, 33, an enterprise account executive at a mid-size security software company in New York.** She runs about 25 calls a week across 40 accounts and uses Granola on every one.

**The moment it breaks:** Thursday, 2 pm, a renewal call with a customer's IT lead. He opens with: "Before we start, did you get us the SOC 2 report you mentioned?" She said "I'll send that over by Friday" twelve days ago. It's in her Granola note, on line 14, under a heading she never reopened. She apologizes, and the renewal conversation starts on the back foot.

**The need underneath:** credibility. Priya's job is being the person whose word holds. Granola remembered the promise perfectly; it just never gave it back to her when it mattered.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Before the meeting** | Priya has 5 minutes between calls | She can't reread last month's note in 5 minutes, so she walks in cold. |
| **During** | Granola captures, she jots | Solved. This is what Granola does best. |
| **Right after** | Sends a recap to the customer | Partly solved with templates and sharing. |
| **Between meetings** | Promises scatter across 25 notes a week | Nothing tracks who owes what. Commitments live as sentences, not as tasks with owners and dates. |
| **Next meeting with them** | Same account, two weeks later | No memory of what's open on either side, hers or theirs. |

---

## 6. Prioritize Pain Points

**Top pain: Between meetings, with the next meeting as the moment of truth.** Granola has nailed capture, so the marginal value of a 5% better summary is small. The value now is in what the notes *do* after the call. A dropped promise is the most expensive failure in Priya's week, and it happens because the information exists but arrives at the wrong time. **Before the meeting** folds into the same fix.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Commitment ledger** | After each meeting, Granola pulls out promises ("I'll send," "we'll get back to you on," "can you share") with an owner, a counterparty and a due date read from the words ("by Friday"). They appear as suggested chips at the bottom of the note; one tap confirms. Confirmed items roll into one list per person and per account, both directions: what I owe and what they owe me. | False positives ("we should think about pricing" isn't a promise). Speaker attribution errors. Vague "we." |
| 2 | **"Last time" brief** | Three minutes before any calendar event whose attendees or company match past notes, a small card: "Last time with Northwind (Oct 24): you owe the SOC 2 report, due Oct 31, still open. They owe you the seat count. They raised pricing twice." | Notification fatigue. Calendar matching errors when the attendee list changes. |
| 3 | **Push to where work lives** | Send confirmed commitments to Salesforce or HubSpot tasks, Linear, Asana, or a Gmail draft. | Every integration is maintenance. Pulls Granola toward being a CRM add-on. |
| 4 | **Wild card: Granola keeps the promise for you** | For small, well-defined promises (send a doc, introduce two people, book the next call), an agent drafts the fulfillment itself: finds the SOC 2 PDF in Drive, writes the email in Priya's voice from her past follow-ups, proposes three times from her calendar. She reviews and taps send. How it would actually work: the ledger turns a sentence into a structured task (verb, object, recipient, due date), which is exactly what an agent needs; connectors to Drive, Gmail and Calendar fetch the pieces; it never sends without approval. | Attaching the wrong document to a customer email is a data leak. Needs broad permissions. |

**Does this exist today?** Partly. Granola can already answer "what did I promise Northwind?" in chat, if Priya thinks to ask. That's the gap: she has to remember to ask, and the whole problem is that she forgot. Google Meet's Gemini notes and Teams recaps list suggested next steps, but they stop at the end of that meeting. None of them carry the promise to the next one.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | "Last time" brief (existing notes plus calendar) | **Commitment ledger (winner, bundled with the brief)** |
| **Low Impact** | Push to other tools (v2) | Wild card agent (horizon, very high complexity) |

**Picking Follow-through: the ledger plus the brief, shipped together.** The ledger alone is a to-do list nobody opens. The brief alone is a recap. Together, the promise shows up at the one moment it matters, right before Priya sees that person again.

Why this over other improvements:
- **It builds on the core insight.** Suggested chips she confirms keep Priya the author. Granola never decides she promised something.
- **It turns memory into retention.** The more meetings in Granola, the more complete the ledger, so the switching cost grows every week.
- **It pulls teams in.** A shared account ledger is only useful if the whole account team uses Granola. That's seat expansion.

From the wild card, I'd ship the drafted follow-up email in v1.5: same ledger data, no autonomy, and it saves the most typing.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Commitments closed on time per weekly active user (North Star)** | Confirmed commitments marked done by due date / Weekly active users | Real follow-through, not just extraction. Combines volume and completion so it can't be gamed by confirming fewer items. "Done" means she ticks it, or Granola sees the matching email go out. |
| Suggestion confirm rate | Commitments confirmed / Commitments suggested | Extraction precision as users judge it. Target 70%+. |
| Brief open rate | Briefs expanded / Briefs shown | Whether the timing and content earn attention |
| Missed promise rate | Promises in a labeled sample that Granola didn't suggest / All promises in the sample | Recall, measured by human review of ~500 meetings a month |
| Seats per account | Paid seats / Paying accounts, 90 days after launch | The business outcome: team expansion |
| **Guardrails** | | |
| Invented or misattributed commitments | Confirmed-then-deleted items plus labeled errors / Total suggestions | The trust killer. Telling someone they promised something they never said. Hard bar under 2% before launch. |
| Notification mute rate | Users who turn off briefs / Users who got them | Fatigue |
| 10-week retention | Users active in week 10 / New users | Must stay at or above the ~50% baseline |

---

## 10. Risks and Launch

**Risks:**
- **Wrong commitments.** One invented promise ("you said you'd waive the fee") is worse than ten missed ones. Mitigate with a labeled eval set, a hard bar on invented items, suggestions not auto-adds, and a visible quote from the transcript on every chip.
- **Consent.** Granola relies on the user to tell people they're transcribing. A ledger of what the *other side* promised raises the stakes. In all-party-consent states like California and Pennsylvania, I'd add a one-click consent line to the recap and the brief.
- **Scope creep into a CRM.** Stay the individual's memory across every meeting, and push to the CRM rather than becoming one.

**Launch:**
- **Eval gate first:** label 500 real meetings (with permission) from sales-heavy teams; ship only when invented commitments are under 2%.
- **Beta:** opt-in for paid users with 15+ meetings a week, 4 weeks.
- **A/B:** brief on vs off, read commitments closed on time, retention and mute rate. Then ship to all paid seats, with account ledgers for teams.

---

## 11. Competitive Context

- **Bot-based notetakers (Otter, Fireflies, Fathom):** strong summaries, but the bot is the social cost Granola avoided.
- **Platform bundles (Gemini in Meet, Copilot in Teams, Zoom AI Companion):** free inside each platform. This is the biggest threat.
- **Notion AI meeting notes, ChatGPT record:** pulling notes into a broader workspace.

**Granola's edge:** it works on every platform and in person, and you stay the author. **The defense against the bundles is exactly Follow-through:** Priya's customer is on Zoom, her team is on Meet, her manager is on Teams. A commitment ledger that spans all three is something no single platform can build.

---

## Wrap-Up

Granola got the hardest call right: help the person take better notes instead of replacing them, and skip the bot. Its next gap is between meetings, where promises get buried. Follow-through suggests commitments you confirm, keeps one ledger per person and account, and briefs you three minutes before the next meeting. North star: commitments closed on time per weekly active user, with invented commitments as a hard guardrail.

---

## Likely Follow-ups

- **"Isn't this just Gong or a CRM?"** Gong analyzes sales calls for managers (coaching, forecasting). This is for the individual, across every meeting they have, and it pushes into the CRM instead of replacing it.
- **"How do you know extraction is good enough to launch?"** A labeled set of real meetings, precision and recall measured against it, and a hard ship blocker on invented commitments, with an automated judge checked against human reviewers before I trust it at scale.
- **"Why would someone at Google care?"** Meet's notes already list next steps. The same gap applies: the value is carrying them into the next meeting, and Calendar plus Gmail make that easier for Google than for anyone.

---

## Connect to My Shipped Work

Granola is the product that made me go build something. Using it heavily, and seeing it keep half its users after 10 weeks, was part of my case at Microsoft for Record, voice capture inside M365 Copilot, which reached an 80% product-market-fit score with its early-access cohort. The risk I named above is one I lived: before launch, the aggregate eval score was green, but human raters found summaries that invented action items. I made hallucination a hard ship blocker, held the launch two weeks, and shipped under 4%. Follow-through would get the same bar.
