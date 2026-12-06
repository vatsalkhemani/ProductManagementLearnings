# YouTube comments increased but watch time decreased. What would you do?

## The answer in one breath

When two metrics move in opposite directions, the cause is usually something that sits upstream of both: a shift in what people are watching, or a change in what the recommender is rewarding, rather than comments "stealing" time. I'd confirm both numbers are real, decompose each, and test hypotheses in order of how cheap they are to check: a logging change, spam inflating comments, a UI change pulling people into comments, a mix shift toward Shorts, an outside event like the US midterms on November 3. My leading suspect, once the obvious ones are ruled out, is a ranking change that started rewarding videos that provoke comments, which tends to surface content people argue about and then leave. I'd confirm it against the long-term holdback, roll back the weight, and add satisfaction guardrails to ranking launches.

---

## 1. Clarify the metrics and the window

- **Which comments metric?** Comments posted per daily viewer, or comment-section opens? I'll assume **comments posted per daily active viewer up 14%**, and ask if comment opens and comment likes moved too.
- **Which watch time?** Total, or per viewer? I'll assume **watch time per daily active viewer down 3%**, with daily viewers flat. Per viewer matters: if viewers had dropped, it'd be a different question.
- **Window and shape?** Over the last two to three weeks, gradual not a step. That points away from a single outage and toward a launch ramping up, a mix shift, or an event.
- **Where?** I'll ask for the split by surface (mobile app, web, TV) and by format (long-form, Shorts, live). In the US, YouTube's biggest screen for watch time is now TV, where almost nobody comments, so the surface split will be revealing.
- **Is 3% real?** At YouTube's scale a 3% move per viewer is huge and well outside weekly noise. I'd still confirm against the same weeks last year.

---

## 2. Decompose both metrics

**Watch time per viewer** = sessions per viewer × videos per session × minutes per video.

**Comments per viewer** = videos per viewer × share of videos where the viewer opens comments × share who post × (posts per poster).

Then I'd pull each component, by surface and format, against the same weeks last year. Assume it shows:

- Sessions per viewer: flat.
- Videos per session: flat to slightly up.
- **Minutes per video: down about 4%**, concentrated on long-form, mostly on mobile.
- Comment opens per video: up. Posts per poster: up. Commenters per viewer: up a little.

So people are opening the same number of sessions and videos, but leaving videos earlier, and arguing more in the comments of the ones they do watch. That already tells me this isn't "comments eat time": time spent writing comments is far too small to explain a 3% watch time drop.

---

## 3. Internal causes, cheapest first

1. **Logging or definition change.** Did the watch time event or the comments count change (e.g., counting replies as comments, a new client sending duplicate events)? Check: compare the dashboard against raw counts in the comments store and watch time by client version.
2. **Spam or bots.** A spam wave can inflate comments without any real viewer change. Check: account age and reputation of commenters, share of comments held or removed by the spam classifier, comments per commenter.
3. **UI change.** Did the watch page or Shorts player make comments more prominent (expanded by default, a comment teaser over the video)? Check: release calendar and the effect by app version.
4. **Ranking or recommendation change.** Did a home feed, Up Next, or Shorts ranking model launch, or did a weight on engagement signals change? Check: the ranking launch log for the last month, and the long-term holdback, a small group of viewers kept on an older ranking to measure the cumulative effect of launches.
5. **Notifications.** Did a change to comment-reply notifications pull people back into threads? Check: share of sessions starting from a comment notification.

## 4. External causes

- **The US midterm elections on November 3, 2026.** Election weeks drive argument in comments on news and politics videos, and pull viewing time toward live TV coverage. Check: concentration in the US and in the news and politics category.
- **A big creator controversy or news event** in one country or category.
- **Competitor moves**, like a TikTok or Instagram feature launch, would usually show up as fewer sessions, not shorter ones with more comments. Sessions are flat, so this is low on my list.

## 5. Segment

I'd cut both metrics by: surface (TV, mobile, web), format (long-form, Shorts, live), country, content category, viewer tenure, and the ranking holdback vs everyone else. The question is: where is the change concentrated, and is the comments rise in the same place as the watch time fall? If they're in different places, these may be two separate stories that happened to coincide.

---

## 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**Guess 1: it's a logging artifact.** Raw comment counts in the database match the dashboard, and watch time drops on every client version. **Rejected.** The change is real.

**Guess 2: bots.** Commenters skew toward established accounts, the spam removal rate is flat, comments per commenter are only slightly up. **Rejected.** These are real people.

**Guess 3: a UI change pushed people into comments.** This is the answer most people jump to. The release calendar shows no watch page or comment UI changes in the window, and the effect is the same across app versions. **Rejected.**

**Guess 4: a mix shift toward Shorts.** Shorts have far shorter minutes per video and lively comments, so more Shorts viewing could push both metrics in these directions. Check: Shorts share of viewing is up about a point, which, run through the math, explains maybe a quarter of the watch time drop. Within long-form alone, minutes per video still fell. **Partly true, not the main cause.**

**Guess 5: the midterms.** News and politics comments in the US spiked election week. But the pattern started about two weeks before the election, and shows up in India, Brazil and the UK, and in categories like gaming commentary and reaction videos. **A contributor in the US, not the root cause.**

**Guess 6: a ranking change.** The ranking launch log shows that about three weeks ago, a mobile home feed and Up Next model launched with a higher weight on predicted engagement, where "engagement" included the probability of commenting. Now the holdback check: **in the long-term holdback group, comments and minutes per video are both flat.** The change is entirely in the population that got the new model. Then the mechanism: the videos that gained impressions have high comment-to-view ratios, and they also have more "not interested" taps, more dislikes, lower scores on YouTube's "was this worth your time" survey, and viewers leave them earlier. Comment sentiment on those videos is more hostile. **Confirmed.**

The story: comments are a signal of arousal, not satisfaction. A model rewarded for predicting comments learned to show videos people argue about. They comment, they're annoyed, they don't finish, and the next video doesn't pull them in.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | Confidence |
|---|---|---|---|
| 1 | Ranking change that up-weighted predicted comments | Timing matches launch, effect only outside the holdback, gaining videos score low on satisfaction | High |
| 2 | Mix shift toward Shorts | Real, explains about a quarter of the drop | Medium, partial |
| 3 | Midterm elections | Real in US news and politics, can't explain the global pattern | Low as root cause |
| 4 | UI change, bots, logging | Ruled out by direct checks | Ruled out |

---

## 8. Action

**This week:**
- **Roll back** the comment-probability weight for the affected surfaces, or run the old model for a larger share of traffic, and watch minutes per video and survey satisfaction recover.
- **Tell the ranking team why**, with the holdback analysis. The goal isn't to punish engagement signals but to stop treating all comments as good.

**This quarter:**
- **Change what counts.** Weight comments by quality: replies from the creator, comments that get likes, threads where viewers keep watching, and down-weight comments in hostile threads. Or remove comments from the objective and keep them as a monitored outcome.
- **A/B the fix** against the rollback: primary metric valued watch time per viewer (watch time weighted by satisfaction), with comment volume as a secondary, not a target.

**Prevention:**
- Every ranking launch must report against the **long-term holdback** and pass guardrails on survey satisfaction, "not interested" rate and dislikes, not just the target engagement metric.
- Report Shorts and long-form watch time separately on every dashboard, so a format mix shift never gets mistaken for a product change again.

**Bold angle:** I'd start treating the comment section as a measurement of the conversation's health, not its size. A video where the creator answers questions and viewers thank each other is worth more than one with 10x the comments and a shouting match, and the ranking should know the difference.

---

## Likely follow-ups

- **"What if the holdback showed the same pattern? Then what?"** Then it's not our ranking, and I'd go back to the segments: if it's concentrated in a few countries and categories, an external event or a creator trend; if it's everywhere and gradual, a viewer behavior shift worth a research study, starting with session recordings and the survey data on what changed.
- **"Comments are up 14%. Isn't that good for creators?"** Only if those are comments creators want. I'd check with creators in the affected categories, and look at whether hostile threads raised moderation load and creator comment-turn-offs. A creator drowning in arguments isn't better off.
- **"How would you size the business impact?"** Ad revenue tracks watch time closely, so 3% less watch time per viewer on the affected surfaces is roughly that share of their ad impressions, which at about $11B a quarter in YouTube ads is very large. That's why I'd roll back first and refine second.

---

## Connect to my shipped work

The core of this is a proxy metric going green while the real thing gets worse, which is what I hit on Record. Our first eval scores came back healthy, but human raters said the summaries felt wrong, and the reason was that averaging hid hallucinations. I trusted the human signal, rebuilt the bar so the metric matched what users actually experienced, and held the launch two weeks to meet it. Same instinct here: when comments rise and watch time falls, I'd trust the satisfaction signals over the engagement count.
