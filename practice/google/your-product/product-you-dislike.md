# What's the product you dislike the most, and why?

> Placeholder pick. Swap in your own real experience before a mock; the structure stays.

## The answer in one breath

The product that frustrates me most is Spotify, which is a little unfair, because its core is excellent: the recommendations, Discover Weekly and Wrapped are best in class. My problem is the home screen: I open the app to play something I already know I want, and it greets me with what Spotify wants to sell me, video podcasts, audiobooks and promoted rows, so my own playlist is two scrolls away. That isn't a design accident, it's an incentive: music pays roughly two thirds of its revenue to rights holders, so podcasts and audiobooks are where the margin is, and the home screen is the billboard. My fix is a "pick up where you were" row that always comes first, predicted from context (car, gym, headphones), with the store below it, measured by time from open to first play.

---

## 1. Why This Pick Is Fair

I'd rather critique a product I respect than one that's simply bad. Spotify has about 790 million monthly users and about 306 million paying subscribers (Q3 2026), so it clearly works for a lot of people. That makes the flaw more interesting: it's a great product making a deliberate trade-off I think is wrong.

---

## 2. What It Gets Right

- **Recommendations that feel personal.** Discover Weekly and Release Radar made "the algorithm knows me" a feeling people like, not one they fear.
- **Wrapped.** The best annual marketing moment in consumer tech, and it's built from the product itself.
- **Connect.** Start on the phone, move to the speaker, then the car, without thinking about it.

So the base is strong. The problem is one screen.

---

## 3. The Flaw, in One Moment

7:40 am at the gym. I put my headphones in and open Spotify to play the same workout playlist I've played 60 times. The home screen shows a video podcast clip autoplaying, a row of audiobooks "included in Premium," and a new show from a creator I've never heard of. My playlist is below the fold. I scroll, or I tap Library, filter by playlists, and scroll again. It takes 10 to 15 seconds, standing at the rack, every single time.

The issue isn't that discovery exists. It's that **the app treats every open as a chance to sell, when most opens are a chance to resume.** My guess is that the large majority of opens are for something the user already knows they want.

---

## 4. Why It Happens (the incentive, said with respect)

- **Music margins are thin.** Roughly two thirds of music revenue goes to labels and publishers, so Spotify's gross margin sits around a third (33% in Q3 2026). Every hour I spend on my own playlist is its lowest-margin hour.
- **Podcasts and audiobooks have better economics.** Spotify spent heavily on podcasts, then added 15 hours a month of audiobooks to Premium in 2023, and is now pushing video. Each needs discovery to pay back.
- **The home screen is the most valuable space it owns.** So it becomes a store window.

It's a rational choice. I'd argue it's the wrong one, because it taxes the habit that keeps people subscribed in order to sell the newer formats.

---

## 5. Who It Hurts Most

| Segment | What they open the app for | How much the flaw hurts |
|---|---|---|
| **Routine listeners** | **The same playlists, albums or a podcast in progress, at the gym, commuting, working** | **Most. Every open is a resume, and every resume has a tax.** |
| Drivers | Music or a podcast in the car | High, and a safety issue: scrolling a busy screen while driving. Car mode helps but not fully. |
| Explorers | New music, new shows | Least. The home screen is built for them. |
| Casual or free users | Whatever's on | Low. They're mostly fine with being told what to play. |

---

## 6. What I'd Fix

| # | Fix | How it works | Trade-off |
|---|---|---|---|
| 1 | **"Pick up where you were" row (my pick)** | The top row of Home is always yours: the thing you were playing, plus 3 to 5 items predicted from context. Headphones connect at 7:30 am on a weekday: gym playlist. Car connects: the podcast in progress. Pins let you lock items there. Everything promotional starts below it. | Fewer impressions on the top promotional slot. |
| 2 | **Split Home from the store** | Home is your listening; a separate Explore tab holds new podcasts, audiobooks and video. Discovery doesn't go away, it gets a front door you choose to walk through. | Explore gets fewer visits than Home does today. Harder sell internally. |
| 3 | **Wild card: no screen at all** | The moment your headphones connect, Spotify starts the most likely thing at low volume with a two-word voice cue: "Gym mix." Tap the earbud to keep it, double-tap to switch to the next guess. How it would actually work: an on-device model learns your patterns (time, day, place, device) so it's fast and private, and the earbud gesture is the only interface. It turns Spotify's best asset, prediction, into the whole product. | Wrong guesses are more annoying audibly than visually. Opt-in only. |

**Why the pick:** it's the smallest change that removes the tax for the people who pay it most, and it keeps every discovery surface, just one row lower. From the wild card, I'd ship the headphone-connect trigger first, by letting the top row update the moment your headphones connect.

---

## 7. How I'd Measure It

| Metric | Formula | What it captures |
|---|---|---|
| **Time to first play (North Star)** | Median seconds from app open to audio playing | The tax, directly |
| Top-row hit rate | Sessions where first play comes from the top row / All sessions | Whether the prediction is right |
| Abandoned opens | Opens with no play within 60 seconds / All opens | Frustration, and people giving up |
| Premium churn among routine listeners | Monthly cancellations / Routine-listener subscribers | The business case: protect the habit |
| **Guardrails** | | |
| Podcast and audiobook starts per user | Starts from any surface / Weekly active users | Discovery mustn't collapse. I'd accept a small dip on Home if total starts hold. |
| Audiobook hours used | Premium audiobook hours / Premium users | The newer business still gets fed |

I'd A/B it on routine listeners first (users whose top 5 items make up most of their plays) for 6 weeks to read time to first play and discovery, and keep a small holdout for 6 months to read churn, since that's where the real case is.

---

## 8. The Trade-off I'd Defend

I'm moving the store window down one row. I'd defend it with one argument: a subscriber who feels the app respects their routine stays longer, and retention is worth more than a top-slot impression. And discovery that the user chooses converts better than discovery forced on them.

---

## Wrap-Up

Spotify is the product that frustrates me most precisely because it's so good underneath. The flaw is that Home sells instead of resumes, driven by a real incentive: music is low margin, podcasts and audiobooks need discovery. My fix is a context-aware "pick up where you were" row that always comes first, with the store below. North star: time to first play, with podcast and audiobook starts as the guardrail.

---

## Likely Follow-ups

- **"Spotify obviously tested this. Why would they be wrong?"** I don't know what they measured, but a short test that reads discovery starts per session will always favor the billboard. The cost shows up in 6-month churn of routine listeners, which is why I'd keep the long holdout.
- **"Isn't this just your preference?"** It would be if explorers were the majority. My bet is that most plays are repeats, and it's the first thing I'd check: share of plays from items the user has played before. The A/B on routine listeners settles the rest.
- **"What would you say to the audiobooks team?"** They keep the Explore surface and the second row, and I'd give them the post-playlist moment (when a routine session ends) instead of the start.

---

## Connect to My Shipped Work

On Copilot mobile I was asked to grow agent usage, and the plan was to add more agents. The data showed the agents people's own organizations had built retained 31% of users against 6% for third-party ones, but they were buried on a small screen. We focused on access (pinning, sharing, widgets) instead of supply, and weekly agent users went from 8,000 to 45,000. Same lesson: put what people already chose first.
