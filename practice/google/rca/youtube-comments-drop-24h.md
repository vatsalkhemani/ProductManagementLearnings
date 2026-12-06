# Engagement on YouTube comments dropped in the last 24 hours. What are your next steps?

## The answer in one breath

A drop that shows up inside 24 hours is almost always something we did (a release, a model change, a logging change) rather than something users decided, so I'd start internal and fast. The key move is to split comments into a pipeline: viewers who saw the comments section, started typing, submitted, and actually got published. Wherever the step breaks tells me which team to call. My first guess would be an app release; if that's ruled out, my next suspect is a spam or moderation model change holding back real comments, and I'd keep going down the list until one hypothesis survives a test, then roll back first and investigate second.

---

## 1. Clarify the metric and the window

Before anything, I'd pin down what dropped:

- **Which metric?** "Comment engagement" could mean comments posted, likes on comments, replies, or comment-section opens. I'll assume **comments posted per daily active viewer** dropped, and ask whether likes and replies dropped too. If everything moved together, it's probably upstream (fewer people seeing comments). If only posting dropped, it's in the compose or publish step.
- **How much?** I'll assume **down 12% vs the same day last week**. Comparing to the same weekday matters: comments are seasonal by day of week, and comparing Tuesday to Sunday would mislead me.
- **Sudden or gradual?** Sudden: a step down at a specific hour. That points to a change, not a trend.
- **Is it outside the normal range?** I'd check the last 8 weeks of the same weekday. If 12% is within normal day-to-day swings, I'd say so and watch, not panic.

Assume it's real: a step change starting around 2pm UTC yesterday, well outside the normal range.

---

## 2. Decompose the metric

Comments posted per viewer = viewers who reached a video with comments enabled × share who opened or scrolled to comments × share who started composing × share who submitted × **share of submitted comments that got published**

That last step matters for YouTube specifically. Every comment goes through spam and policy classifiers. Some are held for review, some are hidden, some publish. So "comments dropped" could mean users stopped writing, or that **we stopped showing what they wrote**.

Five steps, five different owners. I'd ask the data team to pull each step for yesterday vs the same day last week, by hour.

---

## 3. Rule out internal causes first

Order matters: start with what's quickest to check and most likely in a 24-hour window.

**1. Logging or data pipeline.** Did the comment event schema change? Is one data center's logs late? Quick check: compare the dashboard against the raw count of rows in the comments database. If the database is fine and the dashboard is down, it's a reporting bug and the "drop" isn't real.

**2. App or web release.** Did an Android, iOS, or web version roll out yesterday? Check the release calendar and the drop by app version.

**3. Moderation or spam model change.** Did Trust and Safety push a new classifier, or tighten a threshold?

**4. Ranking or UI experiment.** Is an experiment moving the comments section lower, collapsing it, or replacing "Top comments" with something else?

**5. Infra.** Comment submit latency, error rates, a regional outage.

---

## 4. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

This is how I'd expect it to actually go.

**First guess: a bad app release.** A new Android version went out yesterday morning. Plausible, so I check comments per viewer by platform.

Result: the drop is **roughly the same on Android, iOS, and web**. A client release can't hit all three at once. **Rejected.** I don't stop at "it wasn't the release," I go to the next step in the pipeline.

**Second guess: fewer people are seeing the comments section.** Maybe a UI experiment collapsed it. I check comment-section opens per viewer.

Result: **opens are flat.** Compose starts are flat. Submits are flat. **Rejected.** People are writing as many comments as ever.

**Third guess, now pointed at by the data: the publish step.** Published / submitted fell from about 92% to about 80%. Users are writing; we're not showing what they write. That's a moderation-side change.

I check the Trust and Safety change log: a new spam classifier version rolled out yesterday at 1:30pm UTC. The timing lines up with the step change.

**Now I test it, instead of declaring victory:**
- **Segment the held-back comments.** If the new classifier is right, the held-back ones should look like spam (links, repeated text, new accounts). If it's wrong, they'll look normal: long comments from accounts that have been commenting for years. I'd pull a random sample of 200 held comments and have reviewers label them.
- **Check by language and region.** A classifier tuned mostly on English often over-flags other languages. If the drop is concentrated in, say, Hindi and Portuguese comments, that's a strong signal.
- **Check by creator.** Do creators see a jump in "held for review" in YouTube Studio? Creators will notice before our dashboards do.

Say the sample shows **most held comments are legitimate**, and the drop is concentrated in non-English languages. The root cause is the classifier.

**And if it hadn't been the classifier?** I'd keep going: external causes next, then deeper segments.

---

## 5. External causes (if internal comes up empty)

In a 24-hour window, these are less likely but worth naming:

- **Day and event effects.** A holiday in a big market (Diwali in India, a long weekend in the US) can shift activity. A huge live event (World Cup final, an Apple launch) usually *raises* comments on related videos and lowers them elsewhere.
- **A big creator going quiet.** A few top channels drive a lot of comments. If one stopped uploading or turned comments off, it can move the total.
- **Policy enforcement.** Comments are disabled on content made for kids. A wave of videos being reclassified would remove comment surfaces overnight.
- **Spam wave ending.** If a bot network was hammering comments last week and got shut down, last week's baseline was inflated. The "drop" is a return to normal, and a good thing.
- **Competitor or outage elsewhere:** rarely moves comments in a day, but if a Google sign-in issue hit, logged-out users can't comment.

---

## 6. Segments I'd always cut

- **Platform:** Android, iOS, web, TV (TV barely has commenting).
- **Region and language.**
- **User type:** new accounts vs long-standing commenters. A spam filter change hits new accounts first; a bug hits everyone.
- **Video type:** Shorts vs long-form vs live chat (live chat is a different system, so if it's down too, the cause is broader).
- **Creator size:** small creators often depend most on comments for community.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence for | How I'd confirm |
|---|---|---|---|
| 1 | New spam classifier over-holding legit comments | Publish rate fell, submits flat, timing matches the rollout | Label a sample of held comments; check by language |
| 2 | Logging change undercounting published comments | Would also be sudden | Compare dashboard to raw database counts |
| 3 | Policy reclassification disabling comments on many videos | Would cut opens, not publish rate | Count of videos with comments disabled, day over day |
| 4 | Spam wave ended, baseline was inflated | Would show as fewer comments from new accounts | Compare against 4 weeks ago, not 1 |
| 5 | Client release bug | Ruled out: drop is cross-platform | |

---

## 8. Action

**Today:**
1. **Roll back the classifier** to the previous version, or raise its threshold for the over-flagged languages, while we investigate. Wrongly hiding real comments is worse than letting a bit more spam through for a day; creators and viewers feel censored, and that's a trust problem.
2. **Release the wrongly held comments** so the conversations come back, not just future ones.
3. **Tell creators** through YouTube Studio and the Creator Insider channel if the impact was visible to them.

**This week:**
4. Root-cause with Trust and Safety: why didn't the offline evaluation catch the language skew? Most likely the test set was English-heavy.
5. Re-launch the classifier as a staged rollout by language, starting with 1% of traffic.

**To prevent it:**
6. Make **publish rate (published / submitted) a launch guardrail for every moderation model**, with an automatic alert if it drops more than 2 points in any language within an hour of a rollout.

---

## 9. Bold angle: treat moderation models like product launches

Here's the bigger idea. YouTube ships moderation and ranking models far more often than app releases, but the release discipline (staged rollouts, guardrail metrics, automatic rollback) is much stronger for app code than for models. I'd propose that every classifier change ships with a **"collateral damage" holdout**: 1% of comments skip the new model and go through the old one, permanently, so we can always compare false positives between versions on live traffic. It's cheap, and it turns a 24-hour mystery into a 1-hour alert.

---

## Likely follow-ups

- **"What if the held comments really were spam?"** Then the drop is good news and I'd say so: we cleaned up spam that was inflating the metric. I'd reset the baseline and report "real comments" going forward, so nobody optimizes to bring the spam back.
- **"Why not just wait a day and see if it recovers?"** For a 24-hour sudden drop, waiting costs real conversations and creator trust. Checking the pipeline steps takes an hour; I'd only wait if the drop were within normal daily variance.
- **"How do you avoid blaming the first change you find?"** Timing isn't proof. I'd confirm with a segment that should be affected (non-English comments, new model) and one that shouldn't (comments routed through the old model), and only act when they diverge the way the hypothesis predicts.
