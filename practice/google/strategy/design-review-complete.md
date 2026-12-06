# When do you consider a design review complete?

## The answer in one breath

A design review is complete when it has done its job, not when the meeting time runs out: the problem and the user outcome are agreed, every major decision is made and written down with the reason, the hard cases are covered, engineering has confirmed it can be built, and every open question has an owner and a date. The simplest test I use: the questions still open are cheaper to answer by building and testing than by talking. And it is not complete if someone with a real objection stayed quiet, so I make sure dissent is either resolved or explicitly committed past.

---

## 1. What a Design Review Is For

A design review exists to catch expensive mistakes while they are still cheap: wrong problem, wrong user, a flow that breaks on real data, or something engineering cannot build in time. So "complete" means those risks have been checked, not that the design is perfect.

## 2. My Exit Checklist

| Check | What "done" looks like |
|---|---|
| **Problem and outcome** | Everyone can state the user problem and the metric this design should move, in the same words |
| **Key decisions** | Each major choice (layout, flow, what is in and out of scope) is recorded with the reason and the alternative we rejected |
| **Hard cases** | Errors, empty states, slow or offline networks, accessibility (screen readers, contrast, touch targets), long text and other languages, first-time vs returning users |
| **Feasibility** | Engineering has walked the design and confirmed it can be built, with a rough estimate and the riskiest technical part named |
| **Measurement** | We know what we will log to see whether it works, and what result would make us change it |
| **Open questions** | Each has one owner and a date, and none of them blocks starting the build |
| **Dissent** | Every real objection is resolved, or the owner of the decision has made the call and the person disagreeing has said they will commit |

## 3. The Cheaper-to-Build Test

At some point the review starts going in circles: two good options, no data to separate them. That is the signal to stop reviewing. If a prototype or an A/B test will settle the question faster than another meeting, the review is complete and the next step is building the test.

## 4. When It Is Not Complete

- People agreed in the room, but engineering has not looked at the hard parts.
- The decisions are in someone's head, not on the page.
- "We'll figure out the error states later."
- The person most likely to object did not say anything. Silence is not agreement, so I ask them directly, in the room or right after.

---

## Example: A Google Calendar Feature

Say the design is a Gemini feature in Google Calendar that finds a meeting time for five people across time zones and proposes it in one tap.

- **Problem and outcome:** agreed that the user problem is the back-and-forth of scheduling, and the metric is meetings scheduled without a reply thread.
- **Key decisions:** we chose to propose one time with two alternatives behind a tap, not a list of ten, and wrote down why (fewer choices, faster decision).
- **Hard cases:** what happens when no time works, when someone's calendar is private, when the organizer is on a screen reader, when one invitee is outside the company.
- **Feasibility:** engineering flagged that reading free and busy status across organizations is the risky part, so v1 is internal invitees only.
- **Open questions:** whether to auto-send or always ask first. Two good arguments, no data. We agreed to test both with a small group instead of debating, which is what made the review complete.

---

## Likely follow-ups

- **"Who decides when it's done?"** The PM owns calling it, but only after design and engineering leads agree the checklist is met. If they don't, it isn't done.
- **"What if design and engineering disagree at the end?"** I find what each side is really protecting before choosing, because the answer usually comes from that, not from picking a winner. If they still disagree, I make the call and own it.
- **"How many reviews is too many?"** When a review produces no new decisions, it is a status meeting. Stop and build.

## Connect to my shipped work

The dissent check comes from a real one. On Microsoft's agreement engine, UX wanted users to be able to adjust terms the system normally locked, so deals would not slip at quarter close, and engineering wanted a consistent, locked-down system. Both were right. I sat down with the engineering manager and learned his real worry was long-term maintenance, and user sessions showed where flexibility genuinely mattered. Putting both insights on the table landed the design: consistent everywhere, with flexibility only for a defined set of cases in the last week of the quarter. And I make a habit of asking domain experts to attack a design before calling it done, which I started when I took over that engine.
