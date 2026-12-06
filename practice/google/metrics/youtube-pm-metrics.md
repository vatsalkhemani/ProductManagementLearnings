# What metrics would you focus on as the PM for YouTube?

## The answer in one breath

YouTube is a three-sided machine: viewers bring attention, creators bring supply, advertisers and subscribers pay for it, and the recommender is the matchmaker in the middle. My north star is **valued watch time per daily viewer**: hours watched that viewers themselves say were worth it, not raw hours. I'd run it through three inputs (viewer habit, creator supply that gets found, and revenue per valued hour) and protect it with guardrails on regret, harmful views, and creator churn. In week one I'd mostly be checking that the numbers mean what everyone thinks they mean, surface by surface.

---

## 1. Clarifying Questions

- **Which YouTube?** The main YouTube app across phone, web, and TV. Not YouTube TV (the cable product), not YouTube Music as a standalone. I'll assume I'm the PM accountable for overall consumer health, so my job is to pick what the whole org steers by.
- **New in the seat or designing from scratch?** I'll assume I just joined and there's already a metric stack. Part of the answer is what I'd question in it.
- **What's the pressure right now?** Q3 2026: YouTube ads did $11.2B, up 9%, while Alphabet overall grew 25% and Search grew 12%. YouTube Music and Premium are at 150M subscribers including trials. So the business is healthy but ads growth is the slowest line in the company. I'll assume leadership wants growth without buying it with ad load.

---

## 2. Goal

**Company goal:** Alphabet wants YouTube to be its second engine: ad revenue plus a growing subscription base, both of which depend on people spending real, satisfying time on the platform.

**Product goal:** Be the place people choose for video, whether that's a 30-second Short, a 40-minute explainer on the living room TV, or a podcast in the background. And be the place creators choose to publish first, because without them there's nothing to watch.

**Why the goal has to say "valued":** YouTube learned this the hard way. Optimizing clicks (pre-2012) rewarded clickbait. Optimizing raw watch time rewarded long, low-quality, sometimes borderline content and pulled regulators in. Since then YouTube has publicly leaned on satisfaction surveys and "responsibility" signals. So I'd start from where the company actually is, not from a textbook "DAU and time spent."

**Stage:** Maturity for long-form (2B+ logged-in monthly users, little headroom on reach). Growth for Shorts and the TV screen, which is now where a large share of US watch time happens. Different stages, different weights, same north star.

---

## 3. North Star

**Valued watch time per daily active viewer**

Formula: sum over all watch sessions of (watch hours × predicted satisfaction score) / daily active viewers

How it works in plain words: YouTube already asks a sample of viewers "how satisfied were you with this video?" Those survey answers train a model that predicts satisfaction for every view. Multiply each hour by that predicted score (0 to 1). An hour someone loved counts as close to an hour. An hour of autoplay they regret counts for much less.

**Why this and not the alternatives:**

| Candidate | Why I didn't pick it |
|---|---|
| DAU / MAU | Reach is saturated at 2B+. It moves too slowly to steer a team. |
| Raw watch time | Rewards long, regretted sessions. The thing YouTube already moved away from. |
| Revenue | A lagging output. Teams can't push it directly without pushing ad load. |
| Views | Easy to inflate with Shorts swipes. A 3-second swipe and a 20-minute video count the same. |

**Per daily viewer**, not total, so it can't grow just because the user base grew, and it doesn't punish us for adding casual viewers.

---

## 4. Segments that change how I read the number

I'd never look at the north star as one blended number. The same total can hide opposite stories.

| Cut | Why it matters |
|---|---|
| **Surface: Shorts / long-form / TV / Music background** | Shorts lifts frequency but earns less per hour; TV earns the most per hour. A shift from long-form to Shorts can raise views and cut revenue. |
| **Viewer type: new, casual, daily, heavy** | Heavy viewers are where regret lives. New viewers are where the future lives. |
| **Creator tier: emerging, mid, top** | If only top creators grow, the supply pipeline is dying underneath a healthy number. |
| **Region** | Most new viewers are in India, Indonesia, Brazil. Bandwidth, devices, and ad prices differ a lot. |

---

## 5. Inputs (the three levers teams actually move)

| Input | Formula | Why it drives the north star | Who owns it |
|---|---|---|---|
| **1. Viewer habit: days active per weekly viewer** | Sum of days active in the week / weekly active viewers | Valued time compounds when people come back on purpose. A viewer at 5 days a week is worth far more than a 1-day viewer with one long session. | Home, Shorts, notifications |
| **2. Creator supply that gets found: share of new uploads that reach a meaningful audience** | Uploads in week that reach 100+ valued views within 7 days / total uploads in week (cut by creator tier) | YouTube has more supply than anyone (500+ hours uploaded every minute). Supply isn't the problem; discovery of new and mid-tier creators is. If emerging creators never get found, they leave for TikTok. | Recommendations, creator tools |
| **3. Revenue per valued hour** | (Ad revenue + allocated subscription revenue) / valued watch hours | Keeps monetization tied to value instead of volume. If this rises because ad load rose, the guardrails catch it. | Ads, Premium |

I deliberately kept it at three. Each one is a different lever (demand, supply, money) and none of them double-counts another.

---

## 6. Guardrails

These must not get worse while the north star goes up:

| Guardrail | Formula | What it protects |
|---|---|---|
| **Regret rate** | Survey responses "I wish I hadn't watched this" / total survey responses, cut for heavy viewers and teens | Stops us from counting compulsive autoplay as value |
| **Violative view rate** | Views of content later removed for policy / total views (YouTube publishes this in its transparency report) | Trust and regulatory risk |
| **Creator churn** | Monetized creators who stop uploading for 60+ days / monetized creators at start | The supply side quietly dying |
| **Ad experience** | Ad skips before 5s, "stop seeing this ad" rate, ad load per hour | Ads revenue bought with viewer patience |
| **Premium churn** | Monthly cancellations / start-of-month subscribers | Subscription health as we push ads |

---

## 7. What I'd watch in week one

As a new PM I would not change any metric in week one. I'd make sure I trust them.

1. **Read the definitions.** What counts as a "view" on Shorts versus long-form? When was the satisfaction model last retrained, and what is its agreement with actual survey answers? If the model is stale, the north star is drifting without anyone noticing.
2. **Split every top-line chart by surface.** I want to know how much of the last year's growth was Shorts and TV versus long-form. My guess is that much of the headline is mix shift.
3. **Pull the creator funnel by tier.** Uploads, first-week views, and 90-day retention for emerging creators. This is the number nobody looks at until it's too late.
4. **Sit with the survey data, not just the model.** Read 50 raw "not satisfied" responses. The model averages; people tell you what's wrong.
5. **Find the metric that's red but nobody owns.** Every mature product has one.

---

## 8. Bold angle: count the hours that happen without the screen

Here's the metric I'd propose that most candidates wouldn't. A growing share of YouTube isn't watched. It's listened to: podcasts on a commute, music in the background, a lecture while cooking. Gemini is also arriving inside YouTube (ask a question about a video, jump to the moment that answers it). Both break watch time as a measure:

- A podcast listened to with the screen locked looks like low engagement but is high value.
- If Gemini takes you straight to the 40-second answer inside a 20-minute video, watch time drops and the viewer is happier.

So I'd add a **"need met" measure next to valued watch time**: for intent-driven sessions (search, a question asked to Gemini, a how-to), did the viewer get what they came for, measured by satisfaction plus no immediate re-search. It's the one place on YouTube where less time can be the win, and if we don't measure it, the AI features will look like they're hurting the business when they're doing the opposite.

---

## 9. Wrap-Up

North star: valued watch time per daily viewer, so we grow the hours people are glad they spent. Three inputs: viewer habit (days active per week), creator supply that gets found (new uploads reaching an audience), and revenue per valued hour. Guardrails on regret, violative views, creator churn, ad experience, and Premium churn. Week one is about trusting the numbers, split by surface. And as Gemini and background listening grow, I'd add a "need met" measure so the product isn't punished for saving people time.

---

## Likely follow-ups

- **"Isn't the satisfaction model just a black box you can game?"** It can drift, which is why I'd track its agreement with fresh survey answers every month and treat a drop in agreement as a P1. The surveys stay the ground truth; the model just scales them.
- **"Shorts is cannibalizing long-form watch time. Is that bad?"** Only if it lowers valued time or revenue per valued hour. If Shorts brings in younger viewers who later graduate to long-form and TV, it's a funnel, so I'd track how many Shorts-first viewers watch a long-form video within 30 days.
- **"If you could only keep one guardrail?"** Creator churn. Viewer problems show up fast and loudly; creators leave quietly, and by the time watch time shows it, the best ones are already on another platform.

## Connect to my shipped work

When I set up the first evals for Record in M365 Copilot, the aggregate score was green while the human raters kept saying the summaries felt wrong. Averaging was hiding the failures that mattered. That's the same reason I don't trust raw watch time here, and why I'd keep reading raw survey responses even with a satisfaction model in place: the number has to match what people actually feel.
