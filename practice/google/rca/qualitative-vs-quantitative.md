# How do you handle qualitative insights that contradict the data?

## The answer in one breath

I don't let either side win by default: when user interviews or feedback say one thing and the dashboard says another, the contradiction itself is the finding, because it means one of them is measuring the wrong people or the wrong thing. I run four checks: who is speaking compared to who is in the data, whether the metric actually measures what users feel, whether the qualitative signal is early and the data hasn't caught up yet, and how intense the pain is for the group that's speaking. Then I turn the anecdote into a hypothesis the data can test, agree up front what result would settle it, and decide. I've been on both sides: once the loud feedback was wrong and the data was right, and once the humans were right and my metric was blind.

---

## 1. What the interviewer is testing

Three things: whether I have a default bias (always trust data, or always trust the user's voice), whether I can diagnose *why* two signals disagree instead of picking one, and whether I can get to a decision instead of commissioning research forever.

---

## 2. My stance

**Anecdotes are hypotheses. Data decides, but only once I've checked that the data is measuring the right thing.** Qualitative tells me *why* and *what to look for*. Quantitative tells me *how many* and *how much*. When they disagree, one of them has a blind spot, and my job is to find which.

---

## 3. The method

### Step 1: Restate both signals precisely

Vague versions always seem to contradict. "Users hate the new layout" vs "engagement is up" might not conflict at all once I write them down exactly: *which* users said what, in what setting, and *which* metric moved, for whom, compared to what. Half the time the contradiction dissolves here.

### Step 2: Check *who* (is the qualitative signal representative?)

- Who did we hear from? Forum posters, power users, one big customer, people who opted into research, people who complain on Reddit. These are rarely a random sample.
- How many of them, from how many distinct accounts or companies?
- Do they look like the users in the data, by tenure, segment, region, plan?

If the voices come from a narrow room, they're real but not representative. That doesn't make them wrong; it means they describe a segment, and I should check that segment in the data.

### Step 3: Check *what* (does the metric measure what users feel?)

- Is the metric a proxy that can go up for bad reasons? Clicks go up when something is confusing. Time spent goes up when a task gets harder. Averages hide a bad tail.
- Is it measuring the whole experience or one step of it?
- Would the metric still look fine if the users' complaint were completely true? If yes, the metric can't see the problem, and the qualitative signal wins until I build one that can.

### Step 4: Check *when* (is qual early and quant late?)

Qualitative signals often lead. People complain the week a change ships; churn shows up two months later. If the feedback is about trust, quality or annoyance, I look for leading indicators in the data (repeat attempts, undo, settings changes, support contacts) rather than waiting for retention to move.

### Step 5: Check *how much it hurts* (intensity vs breadth)

A small group with severe pain can matter more than the average: accessibility users, a top enterprise customer, people for whom a failure means real harm. Data that says "95% are fine" doesn't settle it if the other 5% can't use the product at all.

### Step 6: Design the tiebreaker, and agree on it up front

Turn the qualitative claim into something testable: a segment cut, a new metric, a survey to a random sample, a small A/B, a usability study with a representative group. Before running it, agree with the team what result would change the decision. That stops both sides from reading the result as proof of what they already believed.

### Step 7: Decide, and close the loop with both sides

Make the call, tell the users who raised it what we found and what we did, and fix whichever signal was blind: widen the research sample, or add the metric the dashboard was missing.

---

## 4. Worked example: Gemini summary cards in Gmail

**The setup (a hypothetical, to show the method).** Gmail shows a Gemini summary card at the top of long email threads. The dashboard says it's a hit: card interaction rate is up and the time spent per long thread is up 15%. But in user research sessions and on support forums, people keep saying the card is in the way and they've stopped reading it.

**Step 1, restate.** Qual: in 12 research sessions with heavy Gmail users and a few hundred forum posts, people say the card "pushes the email down" and they "scroll past it." Quant: card interactions per thread up, time per long thread up.

**Step 2, who.** The research sessions are heavy users, the forum is self-selected. So I check the data for heavy users specifically: their interaction rate is also up. The voices aren't just a narrow room.

**Step 3, what.** I look at *which* interactions. Most of them are the collapse arrow and scrolling past the card. "Interaction" was counting dismissals as engagement. And time per thread going up isn't good news for a summary feature, whose whole job is to save time. **The metric would look exactly like this if the complaint were true. The metric is blind.**

**Step 4, when.** Leading indicators: the share of users who collapse the card on every thread is rising week over week, and the "turn off summaries" setting is getting found. That's the qualitative story showing up early in behavior.

**Step 5, intensity.** It's an annoyance, not a harm, but it's on the most-used surface of a product with well over a billion users, so breadth makes it serious.

**Step 6, tiebreaker.** New metrics: "summary helped" = threads where the user read the card and then replied or archived without opening older messages, and a one-question survey to a random sample of users, not just those who complain. Agreed rule: if fewer than half of card views lead to "summary helped," the default changes.

**Step 7, decide.** Result: about a third helped. I'd change the card to collapsed by default on threads under a certain length, expanded only on genuinely long threads, and replace "interactions" with "summary helped" and time saved as the success metric. The qualitative signal was right; the dashboard was measuring the wrong thing.

The reverse is just as common, which is why I run the same steps every time and not just when I agree with the users.

---

## 5. Bold angle: make qualitative quantitative, carefully

The usual problem with qualitative input is that it arrives as a pile: interview notes, support tickets, forum posts, app reviews, survey free text. Today Gemini can read all of it, cluster it into themes, and count them by segment, which turns "people are saying" into "18% of free-text feedback from new users this month is about X, up from 6%." That collapses the gap between the two kinds of signal.

Two cautions. The model's theme labels have to be checked against a human reading a sample before anyone trusts the counts, the same way an AI judge has to agree with human raters. And counting complaints still only counts people who complain, so step 2 still applies.

---

## 6. Wrap-Up

When qualitative and quantitative disagree, I treat the disagreement as the clue. I restate both precisely, then check who's speaking, whether the metric measures what users feel, whether qual is simply early, and how intense the pain is. I turn the anecdote into a test with a decision rule agreed in advance, decide, and fix whichever signal was blind. Anecdotes are hypotheses; data decides, but only data I've checked can actually see the problem.

---

## Likely follow-ups

- **"What if you can't get more data before you have to decide?"** I decide on the side whose failure is cheaper to reverse, and say so. If the qualitative risk is trust or safety, I'd act on it now and verify after; if it's a feature request, I'd wait for the data.
- **"What if a senior stakeholder's opinion is the qualitative signal?"** Same method. I'd treat their view as a hypothesis worth testing, agree with them what evidence would change it, and make it about the test, not about who's right.
- **"How many interviews is enough?"** Enough to stop hearing new themes, usually 8 to 12 per segment. Interviews tell me what exists, not how common it is; for "how common," I need a survey or behavior data.

---

## Connect to my shipped work

I've been wrong in both directions, which is why I run this method. On our self-service platform at Microsoft, I saw a long, active forum thread asking for a save-preferences feature and shipped it. Engagement came in at about 5%, and when I looked back, every requester was from the same company: a loud but narrow room. I owned the call, ran surveys to find broad demand, and that pointed to country search, which mattered to about 30% of users. There the data was right and the anecdote was narrow. On Record in M365 Copilot it went the other way: our first eval scores came back green, but human raters said the summaries felt wrong. I trusted them, found that averaging was hiding hallucinations, rebuilt the bar with accuracy weighted 2x and hallucination as a ship-blocker, and held the launch two weeks. There the humans were right and the metric was blind.
