# Watch time on YouTube dropped 5% week over week. Diagnose it and design an A/B test for your fix.

## The answer in one breath

A 5% week-over-week drop on a product as big and stable as YouTube is huge, so I'd first make sure it's real, then split watch time into viewers × sessions × time per session, by surface. My first guesses would be seasonality or a logging change; if those are rejected, I'd go to what launched in the last two weeks, and in this walkthrough the trail leads to a recommendations update that shortened lean-back sessions on the TV. The fix is a TV-aware ranking change, and I'd test it with households (not users) as the unit, two full weeks minimum, watch time per household as the primary metric, and guardrails on satisfaction and creator distribution.

---

## Part 1: Diagnose

### 1. Clarify the metric and the window

- **Which watch time?** Total hours watched across all surfaces (long-form, Shorts, live, TV, Music). I'd confirm it isn't a long-form-only definition, because then a shift to Shorts would look like a drop.
- **Compared to what?** This week vs last week. I'd also compare to the same week last year to check for seasonality.
- **How sudden?** I'll assume it stepped down over 2 to 3 days, not a slow slide. Sudden points to a change, slow points to a trend.
- **Is 5% outside normal?** I'd assume YouTube's weekly watch time normally moves 1% or less outside holidays (I'd confirm the real band), so 5% is far outside normal noise.

### 2. Decompose

Watch time = daily viewers × sessions per viewer × minutes per session

And split each by surface: phone, desktop, TV (connected TV is now a large share of US watch time), and by format.

| If this moved | It points to |
|---|---|
| Daily viewers | Something stopped people from coming: an outage, a sign-in bug, a store or OS issue |
| Sessions per viewer | Fewer reasons to open: notifications, home feed appeal |
| Minutes per session | Something shortened sessions once people were in: recommendations, autoplay, playback quality |

### 3. Internal causes

1. **Logging.** Did a client or pipeline change undercount watch events? Check against an independent source, like bytes served by the delivery network. If bytes are flat and "watch time" fell, it's measurement.
2. **Releases.** App versions on Android, iOS, and TV platforms (Android TV, Google TV, Roku, Fire TV, smart TVs, game consoles) in the last 2 weeks.
3. **Recommendation or ranking launches.** Home feed, up-next, autoplay.
4. **Ads changes.** Higher ad load or a new ad format can end sessions.
5. **Playback.** Buffering or startup time regressions, especially on low-end Android or older TVs.
6. **Policy or content.** A big batch of removed content, or a major creator or league going off-platform.

### 4. External causes

- **Seasonality and events:** end of school holidays, a big holiday week last week (inflated baseline), daylight saving time change, a World Cup or Olympics last week driving extra viewing.
- **Competition:** a big launch on Netflix, TikTok, or a streaming event that pulls TV time.
- **Platform partners:** a dispute or outage with a TV platform (YouTube's app on Roku has been in fee disputes before), an OS update breaking the app.
- **Regional outages:** an internet disruption in a big market.

### 5. Segments

Platform and device, region, viewer type (new, casual, heavy), format (long-form, Shorts, live), traffic source (home, up-next and autoplay, search, subscriptions, external), and household vs individual devices.

### 6. Walking it through (and what happens when the first guess is wrong)

*The results and numbers below are illustrative, to show the method, not real data.*

**First guess: seasonality.** Was last week inflated by a holiday or big event? I compare to the same weeks last year: last year's equivalent week was flat. And there was no major event last week. **Rejected.**

**Second guess: logging.** I compare watch time to bytes delivered by the delivery network: bytes fell by about the same amount. The drop is real. **Rejected.**

**Third guess: an app release.** I split by surface. Phone and desktop are down about 1%, within normal range. **TV is down about 11%.** That's where the drop lives. I check TV app releases: none in the last 3 weeks on the big platforms, and the drop is the same across Google TV, Roku, and smart TVs. A client bug wouldn't hit every TV platform the same way. **Rejected.**

**Fourth guess, now pointed at by the data: something server-side that affects TV more than phones.** I break TV watch time down:
- Daily TV viewers: flat. People are still turning YouTube on.
- Sessions per viewer: flat.
- **Minutes per session: down about 12%**, and almost all of that is from **autoplay and up-next**: sessions end after 1 or 2 videos instead of 3 or 4.

That points to recommendations. I check the launch log: **a new up-next ranking model went to 100% of traffic 9 days ago.** Timing fits. It was tested in an A/B, but the test showed a small win, which makes me ask how.

**Confirming it, instead of trusting timing:**
- The A/B test results, split by surface: the new model **won on phones** (clicks on up-next went up) and **lost on TV**, but TV was a small share of the test's traffic and the blended result was positive. The win on phones hid the loss on TV.
- What the model changed: it ranked for **click-through on the next video**, which favors shorter, punchier videos. On a phone, that works. On a TV, people watching from a couch want the next long video to just play. A 12-minute clip after a 40-minute documentary ends the session.
- A holdback group still on the old model (if one exists) should show no TV drop. It does.

### 7. Hypotheses ranked

| Rank | Hypothesis | Evidence | Confirmed by |
|---|---|---|---|
| 1 | New up-next model hurts lean-back TV sessions | TV-only drop, minutes per session, autoplay chain shorter, timing | A/B split by surface; holdback comparison |
| 2 | TV platform partner issue | Drop is TV-only | Rejected: same across all TV platforms, viewers flat |
| 3 | Ad load change on TV | Would end sessions | Check ad load per hour on TV: unchanged |
| 4 | Seasonality / inflated baseline | | Rejected by year-over-year |
| 5 | Logging | | Rejected by bytes delivered |

### 8. Action

1. **Today:** roll back the new up-next model **on TV only**, keeping it on phones where it wins. That should recover most of the drop within days.
2. **This week:** fix how launches are judged: every recommendation A/B must report results by surface, and a launch can't ship if any major surface loses beyond a set threshold, even if the blended result wins.
3. **The real fix:** a TV-aware up-next ranking, which is what the A/B test below is for.

---

## Part 2: Design the A/B test for the fix

### The fix

A version of the up-next model that knows it's on a TV and ranks for **continued session satisfaction** (will the viewer keep watching and be happy with it) instead of next-video click-through. In practice: on TV, it favors videos similar in length and type to what was just watched, and it weights the "satisfied with this video" survey score more heavily.

### Hypothesis

On TV, the surface-aware model will increase watch time per household by at least 2% compared with the old model, without lowering satisfaction or narrowing which creators get watched.

### Unit of randomization: the household, not the user

This is the part most people miss. A TV is shared: one device, often several people, sometimes not signed in. If I randomize by user account, the same TV can switch between models depending on who's signed in, and the groups contaminate each other. So I'd **randomize by TV device** (and keep all TVs on the same home network in the same group where possible). Phones are excluded from this test since the fix is TV-only.

### Groups

- **Control:** the old up-next model on TV (what we just rolled back to).
- **Treatment:** the new surface-aware model on TV.
- I'd keep the phone-optimized model out of TV entirely; it already lost.

### Metrics

| Type | Metric | Why |
|---|---|---|
| **Primary** | Watch time per TV device per day | The thing that dropped. |
| **Secondary** | Videos per session, autoplay continuation rate, session length | Show how the primary moved. |
| **Secondary** | Days active per TV per week | Did better sessions bring people back more? |
| **Guardrail** | Satisfaction survey score on TV | Longer sessions must not mean worse sessions. |
| **Guardrail** | Share of TV watch time going to creators outside the top 1% | The model shouldn't just play the same giant channels on loop. |
| **Guardrail** | Ad revenue per TV hour | Make sure ads still serve well in longer sessions. |
| **Guardrail** | "Not interested" and "don't recommend channel" taps on TV | Direct dissatisfaction. |

### Size and duration

- **Minimum detectable effect:** 2% on the primary metric. Watch time per device is noisy (some TVs run for hours, some for minutes), so I'd use a variance-reduction method that adjusts for each device's watch time before the test. That can cut the sample needed substantially.
- **Sample:** YouTube has an enormous TV audience, so traffic isn't the limit. I'd start at 1% of TV devices per group and grow to 5% if the early read is clean.
- **Duration:** at least **2 full weeks**, to cover two weekend cycles (TV viewing peaks on weekends) and let any novelty wear off. I'd look at results by week, and only call it if week 2 holds up.

### Pitfalls I'd plan for

- **Novelty:** a new kind of up-next can lift sessions at first just because it's different. The second-week check handles it.
- **Peeking:** decide the success bar and duration in advance; don't stop early on a good day.
- **Mixed results across regions:** TV viewing habits differ a lot by country. I'd pre-register the US, India, and Brazil as segments to check, so I'm not hunting for a winning slice after the fact.

### Decision rule

Ship to all TVs if the primary metric is up at least 2% with statistical confidence, every guardrail is flat or better, and the result holds in week 2. If watch time rises but satisfaction falls, **don't ship**. That would be repeating the same mistake in the other direction: optimizing a number viewers don't actually feel good about.

---

## Likely follow-ups

- **"Why not just keep the rollback and move on?"** The rollback fixes the drop, but the old model wasn't built for TV either. TV is the fastest-growing screen and, by most accounts, among the highest-earning per hour, so it deserves its own ranking.
- **"How did the original A/B miss this?"** Blended results. TV was a small share of the test's traffic, so a phone win outweighed a TV loss. That's a process fix: report every recommendation test by surface.
- **"What if the drop had been across every surface?"** Then I'd look at things that hit everything at once: a server-side ranking change on home, an ads change, a logging pipeline, or a big external event, and I'd go back to viewers vs sessions vs minutes to see which part moved.
