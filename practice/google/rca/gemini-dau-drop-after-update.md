# Gemini app daily active users fell 5% the week after a model update. Diagnose it.

## The answer in one breath

The timing makes the model update the obvious suspect, but timing isn't proof, so I'd check measurement, the baseline, and other launches before blaming the model. The key move is to split Gemini's users by what they use it for, because a model update can be better on average and much worse for one kind of task. My first guess would be that the new model feels worse in conversation; if ratings say otherwise, I'd check whether last week was inflated, and in this walkthrough the trail leads to Android assistant users: the new model is worse at device actions like timers and calls, so people who use Gemini as their phone assistant hit failures and stopped. The fix is to route those requests correctly now and make every model launch pass a per-task check, not just an average.

---

## 1. Clarify the metric and the window

- **What's DAU here?** Users with at least one Gemini interaction in a day, across the app, the web, and Gemini as the Android assistant. I'd confirm whether Android assistant invocations count, because that turns out to matter a lot.
- **Which update?** I'll assume the default model for free users was switched to a new version (say, from Gemini 3.8 Flash to a newer Flash build) about 8 days ago, at 100% after a short ramp.
- **How big and how sudden?** Down 5% vs the week before. I'd check the same week last year and the daily curve: did it step down on the launch day, or slide over the week?
- **Is it outside normal?** For a product past 1B users, 5% in a week is very large outside holidays.

---

## 2. Decompose

DAU = new users + returning users

And returning users split by **what they use Gemini for**:
- **Assistant-style:** "set a timer for 10 minutes," "call mom," "turn off the kitchen lights," "navigate home"
- **Chat-style:** questions, writing, homework, planning
- **Creation:** images, video
- **Voice:** Gemini Live conversations
- **Connected apps:** asking about Gmail, Calendar, Drive

If new users dropped, it's acquisition (app store, marketing, a default setting). If returning users dropped, it's experience, and the task split tells me which experience.

---

## 3. Internal causes

1. **Logging.** Did the model update ship with a client or server change that altered how a "session" is logged? Check against server-side request counts by user.
2. **The model itself:** quality, refusal rate, answer length, tone, latency, and **tool-calling** (the model's ability to correctly call functions like setting an alarm or reading your calendar).
3. **Things that shipped alongside the model:** new system instructions, changed safety filters, new rate limits for free users, a UI change.
4. **Infrastructure:** higher latency or errors at peak because the new model needs more serving capacity.
5. **Other launches that week:** a Google app update, an Android release, changes to how Gemini is triggered on the lock screen.

---

## 4. External causes

- **Inflated baseline:** was the previous week unusually high because of a viral moment (a trending image feature, a big announcement)? Then part of the "drop" is a return to normal.
- **Competitors:** did ChatGPT, Claude, or Meta AI ship something big the same week?
- **Calendar:** school holiday starting (students are a big chat-style segment), exam season ending.
- **Press:** a viral bad answer or news story about the new model can scare off casual users.

---

## 5. Segments

Platform (Android app, Android assistant, iOS, web), free vs paid (Google AI Pro and Ultra users may be on a different model), region and language, task type, new vs returning, and device tier (low-end Android phones with slower connections feel latency most).

---

## 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**First guess: the new model is worse at conversation.** That's what everyone assumes after a model update. I check chat-style quality: thumbs-down rate, regenerate rate, and the rater scores from the launch eval. All **flat or slightly better**. Chat-style returning users are down only about 1%. **Rejected** as the main cause.

**Second guess: the baseline was inflated.** I check the prior 4 weeks. There was a small bump two weeks ago from a trending feature, but last week was normal. Same week last year was flat. It explains maybe half a point. **Mostly rejected.**

**Third guess: latency.** The new model could be slower at peak. I check time to first response: up slightly on low-end Android, flat elsewhere. Not enough to explain 5% across the board. **Rejected**, but I note it.

**Fourth guess, pointed at by the segments.** I split returning users by platform and task:
- iOS and web: roughly flat.
- Android app (chat): roughly flat.
- **Android assistant users: down about 14%.** And they're a large share of Gemini's daily users, because on Android, Gemini replaced Google Assistant, and many people's daily use is "set an alarm," "remind me," "call," "play music."

Now I look at what changed for those requests. **Device action success rate** (did the alarm actually get set, did the call go through, did the smart home light turn off) **dropped from about 96% to about 88%** on the new model. Users ask for a timer, Gemini replies with a cheerful paragraph about timers instead of setting one, or asks a clarifying question nobody needed.

**Confirming it:**
- **Holdback:** a small group still on the old model should show no drop in assistant users. It doesn't.
- **By intent:** the failures concentrate in short, command-style requests that need a tool call. Longer chat requests are fine.
- **User behavior:** after a failed command, how many users try again in the same day, and how many don't come back tomorrow? If the "don't come back" rate jumped after a failure, it shows the failure is causing the DAU drop, not just happening alongside it.
- **Feedback channels:** Android users posting "Gemini can't set a timer" on Reddit and in Play Store reviews. These usually show up within days.

**Why the launch eval missed it:** the eval set was mostly chat and reasoning tasks, where the new model was better. Device commands were a small slice, so the average looked great. A single average hid a failure in the task that a big share of daily users depend on.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | Confirmed by |
|---|---|---|---|
| 1 | New model worse at device-action tool calls, so Android assistant users churn after failures | Assistant users down about 14%, command success 96% to 88%, chat flat | Holdback on old model; failure then no-return rates |
| 2 | Inflated baseline from an earlier spike | Small spike 2 weeks ago | Explains about 0.5 points |
| 3 | Latency on low-end Android | Small increase | Partial contributor in some markets |
| 4 | Chat quality regression | | Rejected: ratings and regenerate rate flat |
| 5 | Logging change | | Rejected: server requests match |

---

## 8. Action

**Today:**
1. **Route device-action requests back to the old model** (or the previous tool-calling configuration) while the team fixes the new one. Short command-style requests are easy to detect, and the user doesn't care which model sets their timer.
2. Watch Android assistant DAU and command success daily until they recover.

**This week:**
3. Fix the new model's tool-calling on device actions: more training examples of short commands, a system instruction that says "act, don't explain" for commands, and tests on the top 50 most common assistant intents.

**To prevent it:**
4. **Make the launch eval per task, not just an average.** Every model update must pass a bar on each major task type (assistant commands, chat, writing, coding, connected apps, voice) separately. No task can drop beyond a set threshold, even if the overall score goes up.
5. **Weight the eval by how people actually use Gemini.** If assistant commands are a big share of daily usage, they need a big share of the eval set.
6. **Ramp model updates by segment**, starting with users who mostly chat, then assistant-heavy users, watching command success at each step.

---

## 9. Bold angle: a permanent model holdback

Google ships Gemini model updates every few weeks. Each one is tested before launch, but tests can't catch everything real users do. I'd keep **1% of users on the previous model at all times**, refreshed at every update. It costs a little (some users get a slightly older model for a few weeks), but it gives a clean answer within days to the question that matters every time something moves: "is it the model, or something else?" Without it, every post-launch dip turns into a week of arguing over timing.

---

## Likely follow-ups

- **"Why not just roll the whole model back?"** Because it's better for most users at most tasks. Rolling back everything would give up real quality gains to fix one task type. Routing the failing requests is faster and keeps the wins.
- **"Assistant users setting timers aren't valuable. Why care?"** They're the daily habit on a few billion Android devices. A user who sets alarms with Gemini every day is one good experience away from asking it something bigger. And if Gemini can't set a timer, they'll trust it with nothing.
- **"How would you have caught this before launch?"** A per-task bar in the eval, with assistant commands weighted by real usage, and a staged ramp where assistant-heavy users come last. Either would have shown command success falling before it reached everyone.

## Connect to my shipped work

This is the same trap I hit on Record in M365 Copilot. Our first eval scores came back green on average, but human raters said the summaries felt wrong. Averaging was hiding the failures that mattered, like a summary inventing an action item. I rebuilt the bar so accuracy counted double and any hallucination blocked the launch, and I held the launch two weeks to meet it. A model update that wins on average and breaks one task is exactly why I'd gate Gemini launches per task rather than on an overall score.
