# Execution (Diagnosis + Action): Your North Star Metric Has Been Flat for 2 Quarters

*AI-written practice answer*

## Question
You are PM for Spotify Free tier. Your North Star Metric (monthly listening hours per free user) has been flat for two quarters despite launching several features. What do you do?

---

## Step 1: Confirm the Signal Is Real

Before panicking, validate:

- **Is the metric defined consistently?** Any changes to how "listening hours" or "free user" is counted? (e.g., did we start excluding background play?)
- **Is it truly flat or masking movement?** Check cohorts: are new users listening more while old users are declining? A flat aggregate can hide a retention problem.
- **Seasonal effects?** Compare year-over-year, not just quarter-over-quarter. Music consumption dips in some seasons.
- **Is flat actually bad?** If the market is saturating and competitors are declining, flat might be defensible. Check Spotify Free growth rate vs. YouTube Music free tier, Amazon Music free tier.

**Assume**: Metric is correctly measured, cohort analysis shows slight decline in returning users offset by new user growth, and competitors are growing. Flat is bad.

---

## Step 2: Decompose the Metric

Listening hours per free user = Sessions per user x Duration per session

Which lever is underperforming?

| Component | Trend | Interpretation |
|---|---|---|
| **Sessions per user** declining | Users open the app less often -- discovery or habit problem |
| **Duration per session** declining | Users leave sooner -- content quality, ad load, or UX friction |
| **Both flat** | No engagement growth despite feature launches -- features aren't moving the needle |

**Assume**: Sessions per user is slightly down, duration per session is slightly up. Users who open the app stay longer, but fewer are opening it. This is a **frequency/habit problem**, not a content problem.

---

## Step 3: Diagnose Why Frequency Is Dropping

Walk through the user journey for a free Spotify user:

**Trigger** (what reminds them to open Spotify?) > **Open app** > **Find something to play** > **Listen** > **Hit an ad** > **Continue or leave** > **Come back tomorrow?**

Where in this chain is the breakdown?

### Hypothesis 1: Notification fatigue / weak triggers
Free users get generic push notifications ("New music for you"). If these are being ignored or opted out of, the app loses its trigger mechanism.

**Data to check**: Push notification open rates over the last 6 months. Opt-out rate trend. Compare notification-driven sessions vs. organic sessions.

### Hypothesis 2: Ad load is killing return visits
Free tier has 30-second ads every few songs. If ad frequency or ad quality has worsened, users may associate opening the app with an annoying experience.

**Data to check**: Ad-to-music ratio trend. Session drop-off rate during/after ads. Compare listening hours on days with higher ad load vs. lower.

### Hypothesis 3: Features launched are for the wrong segment
If we launched features that power users love (e.g., collaborative playlists, lyrics, podcast chapters) but casual free users never discover or use, the features do not move the NSM.

**Data to check**: Feature adoption rate by user segment. Are casual free users (1-3 sessions/week) using any of the new features?

### Hypothesis 4: Competitive substitution
Users may be splitting their listening between Spotify Free and YouTube Music (free, no ad interruption on music videos). Not churning, just sharing time.

**Data to check**: Session frequency trend by cohort vintage. Install overlap data with competitors (if available via panels).

---

## Step 4: Propose Actions (Based on Most Likely Hypothesis)

Assume diagnosis confirms: **Hypothesis 1 (weak triggers) + Hypothesis 3 (features miss casual users)** are the primary drivers.

### Action 1: Personalized Smart Notifications (Quick Win, 4-6 weeks)
Replace generic "New music for you" with contextual, time-aware notifications:
- "Your Monday morning playlist is ready" (habit-forming trigger)
- "The artist you listened to 3 times last week just dropped a new song"
- "Your friend shared a playlist with you"

**Hypothesis**: Contextual push notifications increase weekly app opens by 10%+.
**Metric**: Sessions per user per week (7-day rolling), notification open rate.
**Test**: A/B test on 10% of free users for 4 weeks.

### Action 2: "Quick Listen" Entry Point (Medium Effort, 6-8 weeks)
A lightweight one-tap play button that starts personalized music immediately, bypassing browse/search. Reduces friction from trigger to listening.

**Hypothesis**: Reducing time-to-music from 15 seconds to 2 seconds increases session frequency.
**Metric**: Sessions per user, time-to-first-play.
**Test**: A/B test, 4 weeks.

### Action 3: Reduce Ad Friction for Re-Engagement (Experiment)
For users who haven't opened the app in 3+ days, offer the first 30 minutes ad-free as a re-engagement incentive. This reduces the "ugh, ads" association that suppresses return visits.

**Hypothesis**: Ad-free re-engagement window increases D7 return rate by 15%.
**Metric**: D7 return rate for lapsed users, listening hours in the re-engagement session.
**Risk**: Could train users to churn and return for free windows. Monitor pattern.

---

## Step 5: Define Success and Timeline

| Action | Ship | P0 Metric | Target | Kill Criteria |
|---|---|---|---|---|
| Smart notifications | Week 6 | Sessions/user/week | +10% | No lift after 4 weeks |
| Quick Listen | Week 10 | Sessions/user/week | +5% | No lift, or session duration drops |
| Ad-free re-engagement | Week 8 | D7 return rate for lapsed | +15% | Gaming pattern emerges |

**Quarterly review**: If these three actions collectively lift listening hours per free user by 5-8%, we are back on a growth trajectory. If not, the problem is structural (market saturation or product-market fit erosion) and requires a bigger strategic conversation.

---

## Key Principles Demonstrated

- **Flat is not "nothing happened"** -- decompose to find what's offsetting what
- **Diagnose before prescribing** -- pull data on each hypothesis, don't jump to solutions
- **Match solutions to the actual bottleneck** -- features were missing casual users, so fix triggers and friction, not power-user features
- **Always define kill criteria** -- know when to stop an experiment, not just when to start
