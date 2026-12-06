# Name your top three favorite products. Pick one and scale it 10x.

## The answer in one breath

My three are Granola, Wispr Flow and the Kindle, and they share one thing: each is great because of what it chose to remove (the meeting bot, the cleanup after dictation, the distractions of a tablet). I'd scale Granola, because it has the biggest gap between how good its insight is and how far it reaches: today most notes still help one person, mostly from calls on one laptop (it launched team Spaces in March 2026, but a note only reaches teammates if someone shares it into one). To get 10x, I'd turn it from a personal notepad into a team's memory, where every conversation the team has, on a call or in person, becomes something any teammate can ask about. The north star is notes reused per week: notes opened, searched or cited by anyone after the day of the meeting.

---

## 1. My Three

| Product | What it is | Why I love it | What it removed |
|---|---|---|---|
| **Granola** | AI meeting notepad | It enhances my notes instead of replacing them. I type three words, it fills in the rest from the transcript, and I stay the author. Kept about half its users after 10 weeks. | The bot that joins your call |
| **Wispr Flow** | Voice dictation across every app | It edits while it transcribes, so what I say is close to sendable. Its personal dictionary learns my words, so it gets better the more I use it. It upgrades the input layer of computing. | The cleanup tax after dictation |
| **Kindle** | E-ink reader | It changes behavior for years, not minutes. Weeks of battery, no notifications, and a business model (cheap device, money in the store) that lets every hardware choice serve reading. | Everything on a tablet that isn't the book |

The thread: the hardest product decision is usually what not to build, and all three made it.

---

## 2. Which One to Scale, and Why Granola

- **Kindle** is mature. Its ceiling is how many people want to read, and its biggest enemy is attention, not product.
- **Wispr Flow** has a strong product, but its biggest threat is OS dictation getting smarter, so scaling it is a defense question.
- **Granola** has the widest gap between its insight and its reach. It remembers conversations beautifully, but only some conversations, for one person at a time. That's where 10x lives.

---

## 3. Clarifying Questions

- **10x what?** I'll define it as 10x the conversations Granola remembers *and that get used again*, in about 3 years. Revenue follows seats, and seats follow how much of a team's memory lives in Granola. Raw sign-ups would be the wrong target.
- **Business or consumer?** Business. Paid seats in teams are where the money and the network effect are.
- **Constraints?** Keep the core: no bot, the user stays the author, private by default.

---

## 4. Where Granola Is Capped Today

I'd break reach into three multipliers:

**Conversations remembered = users x conversations captured per user x people who benefit from each note**

- **Conversations per user:** about 6 meetings a week per user (the figure I found when I researched Granola in 2025), mostly video calls from a laptop. My assumption is that a meeting-heavy knowledge worker has 15 to 20 real conversations a week once you count in-person meetings, hallway chats and phone calls. That's a 2.5x to 3x headroom.
- **People per note:** today, mostly one. Granola's Spaces (March 2026) let a team share folders and ask questions across them, but notes stay private unless someone shares them, so in a 6-person account team the other five often never see a note. That's the biggest multiplier.
- **Users:** grow with the first two. Team value pulls the rest of the team onto seats.

Rough math: 2.5x more conversations captured times 4x more people getting value from each note is about 10x. So the plan is two levers, not one.

---

## 5. Segments

| Segment | Description | Prioritization |
|---|---|---|
| **Customer-facing teams** | **Sales, customer success, recruiting. Many people talk to the same account or candidate.** | **Chosen. Shared accounts mean a note is useful to 5 people, and turnover makes lost context expensive.** |
| Product and engineering teams | Internal meetings, decisions, design reviews | Real need ("why did we decide this?"), but decisions also live in docs and tickets. Second wave. |
| Executives | Many meetings, delegated follow-up | Small segment, high value, sensitive content. |
| Individuals (today's core) | Founders, investors, consultants | Already served. They're the entry point, not the 10x. |

---

## 6. Persona

**Marcus, 29, joins a software company as an account executive and inherits 30 accounts from Sam, who just left.** Sam had used Granola for two years. Every account's history lived in Sam's notes, in Sam's account.

**The moment it breaks:** Marcus's first call with an inherited account. The customer's VP says, "As we told Sam in March, we can't expand until you support SSO." Nothing in the CRM says that. Marcus says "let me look into it," and the customer hears that the company forgot them.

**The need underneath:** confidence. Marcus wants to walk in sounding like he's been on the account for two years. The memory existed; it just belonged to one person.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Team memory** | Notes about a shared account or project go into a team space, permissioned by folder. Anyone with access can ask "what have we told Northwind about SSO?" and get an answer citing each note and who was in the room. When an owner leaves, the notes stay with the account. | Privacy (1:1s, HR conversations). Must be private by default and shared by folder, never by surprise. |
| 2 | **Every conversation, not just calls** | Make in-person capture as easy as a call: one tap from the lock screen or watch, a room mode for a laptop on a conference table, automatic matching to the calendar event so the note lands in the right team folder. | Consent is harder in person. Speaker labels with 4+ people in a room are less accurate. |
| 3 | **Wild card: Granola cancels your meetings** | The most valuable meeting is the one you didn't need. Granola watches recurring meetings and measures how much of each one is new versus last week. When the Tuesday status meeting is 80% repeat, it drafts a written update from everyone's notes and open tickets, posts it to Slack, and suggests skipping this week. If anyone says "we need to talk," the meeting stays. How it would actually work: it already has every past instance of the series, so novelty is a comparison across notes; the draft is grounded only in those notes and linked tickets. | It sounds like it shrinks Granola's own usage. It doesn't: the update is built from Granola notes, and "hours given back to your team" is the best retention story a manager can show their boss. |

**Does this exist today?** Partly. With its March 2026 Series C, Granola launched Spaces: a team space for shared notes that anyone with access can query through Granola Chat. What's still missing is the account, not the author, as the default home for a note, so that when Sam leaves, his notes stay with the account without anyone remembering to share them.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Every conversation (mostly UX on capture that already exists) | **Team memory (winner)** |
| **Low Impact** | | Wild card (horizon) |

**Picking team memory, with in-person capture as the second lever.**

- **It's the biggest multiplier.** One note serving five people does more than one person capturing more notes.
- **It deepens a network effect Granola has only started on with Spaces.** Every teammate who joins makes the space more complete for everyone else. That's the switching cost a free bundled notetaker can't match.
- **It's the defense against the bundles.** Meet, Teams and Zoom each remember their own calls. An account team's memory spans all three, plus in-person.

Sequence: team spaces and cross-note answers first (6 months), in-person defaults next, and the meeting-cancel pilot with a few design partners once team memory exists, since it needs a team's notes to work.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Notes reused per week (North Star)** | Notes opened, searched or cited in an answer after the day of the meeting, per week | Memory that gets used, not just captured. This is the thing that should grow 10x. |
| Conversations captured per user | Notes created / Weekly active users / Week | Lever 1. Today about 6; target 15. |
| Cross-author reuse | Note opens or citations by someone other than the author / All reuse | Lever 2. Whether team memory is real. |
| Active seats per account | Weekly active seats / Paying accounts | Team pull, the business outcome |
| In-person share | In-person notes / All notes | Whether capture moved beyond the laptop |
| **Guardrails** | | |
| Wrong-access incidents | Notes surfaced to someone without folder access | Must be zero. One leak ends team adoption. |
| Answer accuracy | Cited answers judged correct on a labeled set | Team memory that's wrong is worse than none |
| Individual 10-week retention | Users active in week 10 / New users | Must hold at or above ~50%. Don't break the solo product. |

---

## 10. Risks and Launch

**Risks:**
- **Feels like surveillance.** If managers can read every rep's calls, reps stop using it. Private by default, sharing by folder the author controls, and no "manager sees everything" mode.
- **Consent.** In person and in all-party-consent states, add a visible recording indicator and a consent line in every shared note.
- **Staying simple.** Team memory must not turn Granola into a workspace with dashboards. The surface stays a note and a question box.

**Launch:** start with 20 design-partner sales teams, measure cross-author reuse and seats per account for a quarter, then open team spaces to all paid plans.

---

## Wrap-Up

Granola, Wispr Flow and Kindle each win by what they removed. I'd scale Granola, because its insight is ahead of its reach. 10x means 10x the conversations remembered and reused: about 2.5x more conversations captured (in person, not just calls) times about 4x more people helped by each note (team memory). The pick is team memory, private by default and permissioned by folder. The wild card is Granola telling you which meetings to skip. North star: notes reused per week.

---

## Likely Follow-ups

- **"Isn't team memory just a shared drive of transcripts?"** No: the product is the answer, with citations, not the folder. Nobody reads 40 transcripts; Marcus asks one question and gets "the VP said this on March 12, Sam was in the room."
- **"Why not 10x by going consumer (doctor visits, parent-teacher meetings)?"** It's real, but it's a new brand promise and a new channel. Team memory grows from the users and the payer Granola already has.
- **"What would you not do?"** Build a bot, or a manager dashboard that scores reps. Both break the reason people chose Granola.

---

## Connect to My Shipped Work

When I built Record in M365 Copilot, the case for winning against standalone recorders was the same insight as team memory: a recording is worth more when it connects back to everything else you work with (your email, files and meetings) than as an isolated transcript. Record also took off first with Microsoft's sales team, people in back-to-back meetings, online and offline, which is why I'd start team memory with customer-facing teams.
