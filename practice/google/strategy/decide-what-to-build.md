# How would you decide which features to build and not build?

## The answer in one breath

I decide from the goal backward, not from the request list forward: first agree on the one outcome the team is trying to move, then judge every candidate by how much it moves that outcome for how many users, how sure we are, and what it costs. Requests are hypotheses, not votes, so I check whether a loud ask reflects broad need before it gets a slot. And I write down what we are not building, with the reason, because a clear "no" is as much a decision as a "yes." Then I revisit the list when the data comes in.

---

## 1. Start With the Goal

Before ranking anything, I make sure the team agrees on one outcome for the period, tied to the product's north star. "Grow weekly active users of the Android app" and "cut time to first value for new users" lead to completely different lists. If leadership cannot name the outcome, that is the first conversation, because ranking features without it is just ranking opinions.

## 2. Collect Candidates Widely, Then Test Them

Ideas come from users, support tickets, sales, data, competitors, engineers and leadership. I take all of them, but I treat each one as a hypothesis to check, not demand to fulfill:
- **Who is asking, and how many?** A long thread from one customer is one customer.
- **What problem is underneath the request?** People ask for a feature; they need an outcome.
- **What does the data say?** Usage logs, funnels and a short survey usually settle what a debate cannot.

## 3. Score on the Same Four Questions

For each candidate I estimate reach (how many users hit this problem), impact (how much it moves the goal for each of them), confidence (how sure I am, given the evidence), and effort (engineering weeks). That is the RICE approach, and the value is less in the number than in forcing the same questions on every idea, including the executive's favorite.

## 4. Check What the Score Misses

A score does not capture everything, so I check four more things:
- **Strategy:** does it build toward where the product is going, or is it a one-off?
- **Dependencies:** does it unlock other work, or need other work first?
- **Reversibility:** a cheap, reversible bet can be made on less evidence than an expensive, permanent one.
- **Table stakes:** some things (accessibility, security, reliability) are not ranked against features. They are the floor.

## 5. Say No Out Loud

I publish a short "not now" list next to the roadmap, with one line of reason for each: "Not now: offline mode. Under 3% of sessions are offline, revisit if we expand to markets with weak connectivity." This saves weeks of relitigating, and it tells people their idea was heard and judged, not lost.

## 6. Revisit With Data

Every shipped feature gets a success metric before it ships. If it misses, I say so, learn why, and let that change the next round.

---

## Example: Google Keep

Say I am the PM for Google Keep, and the goal this half is increasing weekly active users who create notes on Android. Four candidates:

| Candidate | Reach | Impact | Confidence | Effort | Call |
|---|---|---|---|---|---|
| Rich text formatting | High (top request on the forums) | Low, people already create notes | Medium | 4 weeks | **Not now.** Popular ask, but it improves notes for people already writing them, not getting new people to write. |
| Capture from the lock screen and a home-screen widget | High | High, removes the step between thought and note | High (capture friction shows up in the funnel) | 3 weeks | **Build first.** |
| Gemini turning messy notes into lists and reminders | Medium | High | Medium, needs a test | 6 weeks | **Build second,** as an experiment with a clear success metric |
| Notebooks and folders | Low | Low for the goal | Medium | 8 weeks | **Not now.** Matters to power users, does not move weekly creators. |

The interesting call is formatting: the loudest request does not win, because the goal is more people creating notes, and formatting serves people already doing it. That gets written on the "not now" list with the reason, so the forum hears an answer rather than silence.

---

## Likely follow-ups

- **"What if a senior leader wants a feature that scores low?"** I run it through the same four questions in front of them and share the result. Usually either the score changes because they know something I don't, or the conversation shifts to the goal, which is where the real disagreement was.
- **"How do you handle bets with no data?"** I make the smallest reversible version and pick a metric and a date to judge it, so the bet produces the data.
- **"Do you ever skip the scoring?"** For table stakes, yes. A security fix is not ranked against a widget.

## Connect to my shipped work

Two of my own decisions shaped this process. On the self-service platform at Microsoft, I shipped a save-preferences feature because a forum thread was loud about it, and it reached about 5% engagement. Every requester came from one company. Surveys then found country search mattered to about 30% of users, and I reprioritized to it. That is why I treat requests as hypotheses. And on Copilot mobile, I was handed a plan to add more agents. The data showed customer-built agents already retained around 31%, but people could not find them, so I chose not to build more supply and fixed access instead. Weekly agent users went from 8K to 45K.
