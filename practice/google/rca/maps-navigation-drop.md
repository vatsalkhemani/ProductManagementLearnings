# Google Maps navigation sessions dropped 8% in one week. What happened?

## The answer in one breath

Navigation on Maps is stable, habitual behavior, so an 8% drop in one week means something changed: our code, our logging, a partner's platform, or the real world (weather, holidays). I'd decompose navigation sessions into people opening Maps, starting navigation, and where they start it from, and cut by phone vs in-car. My first guesses would be a bad release or a storm; if both are rejected, the trail in this walkthrough leads to in-car: a change that removed the one-tap "resume your usual route" prompt when a phone connects to Android Auto, so commuters drove familiar routes without starting navigation. It matters more than it looks, because those sessions also feed Maps' live traffic data.

---

## 1. Clarify the metric and the window

- **What's a navigation session?** I'll assume it's a turn-by-turn session started (pressing "Start"), across driving, walking, transit, and cycling. I'd ask whether it counts starts or completed arrivals, because they diagnose differently.
- **How much and when?** Down 8% this week vs last week. I'd also compare to the same week last year to rule out a seasonal pattern.
- **Sudden or gradual?** Assume a step down starting on a specific day mid-week, not a slow slide.
- **Is it real?** For a product used by 2B+ people, 8% in a week is far outside normal variation outside of holidays.

---

## 2. Decompose

Navigation sessions = Maps active users × share who start navigation × sessions per navigating user

And split by **where navigation starts**:
- In the Maps app on the phone (search, then directions, then Start)
- From a suggestion (a commute card, a calendar event, a "resume" prompt)
- In the car: Android Auto, Apple CarPlay, and cars with Google built-in
- From another app (a link from Gmail, a restaurant site, a ride or delivery app)

Each entry point has a different owner and a different failure mode.

---

## 3. Internal causes

1. **Logging.** Did the navigation-start event change? Check against an independent signal: traffic data contributions (location pings from navigating users) and server-side route requests. If those are flat and the dashboard dropped, it's a measurement problem.
2. **Releases.** Maps app versions on Android and iOS, Android Auto app versions, and the navigation engine itself.
3. **Server-side changes.** A ranking change in search results (fewer people find the place, so fewer navigate), a new directions card layout, an experiment moving the Start button.
4. **Integrations.** Did a deep link format change, so links from other apps open Maps but don't start directions?
5. **Performance.** Route calculation latency, GPS lock problems, crashes on start.

---

## 4. External causes

- **Weather:** a major storm or snow in a big market cuts driving.
- **Holidays and calendar:** a school break ending, a long weekend last week (inflated baseline), daylight saving time ending.
- **Fuel prices or transit strikes:** fewer people drive, or more people take transit (which would shift modes, not cut the total).
- **Partner platforms:** an iOS update that changes CarPlay behavior, a car-maker software update, a new Android version.
- **Competitors:** Apple Maps getting a big update or becoming the default somewhere. Waze is Google's own, so a shift there is a portfolio question, not a loss.

---

## 5. Segments

| Cut | What I'd look for |
|---|---|
| **Platform** | Android, iOS, Android Auto, CarPlay, Google built-in cars |
| **Mode** | Driving vs walking vs transit vs cycling |
| **Region** | One market (weather, holiday) or everywhere |
| **Trip type** | Commute and familiar routes vs new destinations |
| **User type** | Daily commuters, occasional drivers, travelers |
| **Entry point** | Search, suggestion, in-car, external link |

---

## 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**First guess: a bad Maps app release.** A new Android version rolled out this week. I split by platform: the drop is **on both Android and iOS**, roughly equal. A single client release can't do that. **Rejected.**

**Second guess: weather or a holiday.** I split by region: the drop is spread across the US, Europe, and India, not concentrated in one storm zone. Last year's same week was flat. **Rejected.**

**Third guess: logging.** I compare to server-side route requests and traffic data contributions: both fell too, though by less (about 5%). So it's mostly real. **Mostly rejected**, though I'd note the gap for later.

**Fourth guess, pointed at by the segments: mode and trip type.** I cut by mode: walking and transit are flat. **Driving is down about 11%.** Then by trip type: navigation to **new destinations is flat**. The drop is almost entirely on **familiar routes**: commutes, home, work, school pickup.

That's a strong clue. People still navigate when they need directions. They've stopped starting navigation for trips they could drive without it. Something made starting a familiar trip harder.

Then by entry point: in-app phone starts are flat. **Starts from in-car projection are down about 25%**, and almost all of those were from the "resume" or suggested-destination prompt that appears when the phone connects to the car.

I check releases for the in-car surfaces: a new **Android Auto** version rolled out this week, and a CarPlay change came in an iOS update the same week. On Android Auto, the update changed what opens on connect: instead of Maps showing the suggested destination with a one-tap Start, the car screen now opens to the last media app. On CarPlay, the iOS update changed how the dashboard prioritizes suggestions.

**Confirming it, not just trusting timing:**
- Compare Android Auto users on the new version vs those still on the old one (rollouts are staged, so both exist this week). The old version should show no drop. It doesn't.
- For CarPlay, compare users who have the iOS update vs those who don't.
- Check if those same commuters opened Maps at all during their usual commute window. If they're driving (the phone is connected to the car) but not navigating, that confirms the trip happened without Maps.

### And why the logging gap matters

Route requests fell by less than navigation starts. That fits: some users now open Maps on the phone just to glance at the ETA, without pressing Start. They get some value, but Maps loses something important: **people navigating are the source of Maps' live traffic data.** Fewer commuters navigating on the busiest roads at rush hour means slower traffic detection and worse ETAs for everyone. So this isn't just a usage dip; it slowly weakens the product's core data.

---

## 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | Confirmed by |
|---|---|---|---|
| 1 | In-car connect behavior changed (Android Auto update, plus a CarPlay change), removing the one-tap familiar-route start | Driving only, familiar routes only, in-car entry down about 25%, timing | Old vs new Android Auto version; iOS updated vs not |
| 2 | Commute suggestion cards on the phone got worse | Would hit familiar routes | Check phone suggestion card starts: flat |
| 3 | Logging change | Partial gap vs route requests | Explained by users glancing at ETAs without starting |
| 4 | Weather or holiday | | Rejected: spread across regions, year-over-year flat |
| 5 | Maps client release | | Rejected: cross-platform |

---

## 8. Action

**This week:**
1. Work with the Android Auto team to **restore Maps' suggested destination on connect**, or at least make it the default for users who navigated on their last 3 trips. If it's our own team's change, roll it back.
2. For CarPlay, Apple controls the dashboard, so we can't roll anything back. We can make sure Maps' suggestion is ready the moment the phone connects, and bring the data to Apple through our partner channel.
3. **Communicate internally:** this hit traffic data quality, so the ETA and traffic teams should check for accuracy changes in big metros.

**This quarter:**
4. Make in-car entry points their own line in the Maps dashboard, with alerts. In-car is a large share of driving navigation, and it depends on platforms we don't fully control.
5. Add **"traffic data coverage"** (share of major road segments with live navigating users at rush hour) as a guardrail on any change to navigation entry points.

**How I'd confirm the fix worked:** the in-car start rate for familiar routes returns to the prior level for users on the fixed version, compared against users still on the broken version during the staged rollout.

---

## 9. Bold angle: stop needing the Start button for familiar trips

The deeper lesson is that Maps depends on a tap that commuters don't really need. People who know their route only press Start out of habit, and any small change breaks that habit. So I'd test **automatic background guidance for familiar trips**: when the phone connects to the car at a usual commute time, Maps quietly starts a lightweight "commute mode" (no turn-by-turn voice, just traffic alerts and a better route if there's a crash ahead), with a clear setting to turn it off and full privacy controls. Users get value without a tap, and Maps keeps the traffic data that makes everyone's ETA accurate. I'd test it as opt-in first, measuring alert usefulness, opt-out rate, and traffic data coverage.

---

## Likely follow-ups

- **"Isn't fewer navigation sessions fine if people know their way?"** For the user in that moment, maybe. For Maps, no: those users miss crash alerts and faster routes, and their trips stop feeding traffic data, which makes ETAs worse for everyone else. The metric dropped because a habit broke, not because users decided they didn't need it.
- **"How would you have caught this earlier?"** Alerts on navigation starts by entry point, and a launch check with the Android Auto and CarPlay teams for anything that changes connect behavior. In-car was a blind spot because it sat between teams.
- **"What if it had been iOS only?"** Then I'd look at Apple: an iOS update, a CarPlay change, Apple Maps becoming more prominent. I can't roll back Apple's change, so the response would be making our own entry points (widgets, Siri shortcuts) faster to use.

## Connect to my shipped work

On M365 Copilot mobile, part of the access work I drove was entry points outside the app itself: widgets and OS shortcuts on the home screen, lock screen, and Control Centre. About 10% of highly engaged users added one, and they became a power-user surface. That's where I learned that on mobile, the entry point is often the product, and when someone else's platform controls the entry point, it deserves its own metric and its own alert.
