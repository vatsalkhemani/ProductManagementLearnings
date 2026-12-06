# How would you price YouTube Premium?

## The answer in one breath

I'd anchor the price on two things: what an ad-free, background-play hour is worth to a heavy viewer, and the floor, which is the ad revenue YouTube gives up when that viewer stops seeing ads (for a heavy US viewer, roughly $15 a month). That says Premium at $15.99 (after the April 2026 increase from $13.99) is priced right at its floor, so the room to grow revenue is in the ladder, not a headline hike: a cheap Lite tier for ad-haters, Premium for heavy and music users, a family plan that's underpriced per person today, and a bold test of bundling Premium into Google's AI subscription. The metric I'd judge any price test on is **total revenue per eligible user, subscription plus ads**, because a subscriber who cancels doesn't disappear, they go back to watching ads.

---

## 1. Clarifying questions

- **Market?** US first. Pricing is set by country (India is under $2 a month), and the logic transfers.
- **Goal?** Maximize long-run revenue per user without hurting watch time. Not "maximize subscribers" (easy: make it cheap) and not "maximize price" (easy: lose people).
- **Starting point?** US pricing since April 2026: Premium $15.99 a month (up from $13.99), Family $26.99 for up to six accounts, Student $8.99, and Premium Lite $8.99 (ad-free on most videos, no background play, downloads or Music). Annual Premium is $159.99.
- **Scale?** 150M YouTube Music and Premium subscribers globally, including trials (Q3 2026). That's big enough that a $1 move is worth on the order of $1B+ a year.

---

## 2. Value to the user

What Premium actually gives a heavy viewer:

| Benefit | What it's worth | Logic |
|---|---|---|
| **No ads** | ~$10 to $15 a month | A heavy viewer watches ~1.5 hours a day and sees ~4 minutes of ads an hour: ~3 hours of ads a month. Even at $4 an hour of their time, that's $12 |
| **Background play and downloads** | ~$3 to $5 | Podcasts and music on the phone with the screen off; downloads for flights and commutes |
| **YouTube Music** | ~$12 to $13 | It replaces a Spotify Premium subscription ($12.99) for anyone who switches |
| **Stacked value for a music user** | **~$25+** | Which is why Premium at $15.99 converts well among music listeners |

## 3. The floor: the ads YouTube gives up

- US YouTube ad revenue is roughly half of ~$45B a year globally, call it ~$20B, across ~250M US monthly users: **~$7 per user per month on average.**
- Premium subscribers skew heavy: they watch 2 to 3x the average, so their ad value is **~$15 to $20 a month.**
- Both ad revenue and Premium revenue are shared with creators on a similar basis, so the comparison holds after payouts.

**Implication:** for the heaviest viewers, Premium at $15.99 is roughly break-even against ads. YouTube doesn't need Premium to be a profit engine on its own; it needs it to keep heavy users happy and paying. But it should never discount Premium below the ad value of the people buying it.

---

## 4. Willingness to pay by segment

| Segment | What they want | WTP | Right tier |
|---|---|---|---|
| **Ad-haters, moderate viewers** | Just no ads | $6 to $9 | Lite |
| **Music listeners** | Replace Spotify plus ad-free video | $12 to $16 | Premium |
| **Heavy viewers on TV and phone** | Ad-free everywhere, background play | $14 to $18 | Premium |
| **Families with kids** | Ad-free for kids, shared plan | $20 to $28 | Family |
| **Students** | Cheap | $6 to $8 | Student |

## 5. Competitors

| Product | US price (approx.) | What it says about Premium |
|---|---|---|
| Spotify Premium | ~$13 | The anchor for music users. Premium at $15.99 is "Spotify plus ad-free YouTube for $3 more" |
| Apple Music | ~$12 | Same anchor |
| Netflix with ads / standard | ~$9 / ~$20 | Consumers already pay ~$20 for one video service |
| Free YouTube with ads | $0 | The real competitor. Most people choose this |

---

## 6. The tiers I'd test

My view: the headline is about right, and the money is in the shape of the ladder.

| Tier | Today | Test | Why |
|---|---|---|---|
| **Lite** | $8.99 | Hold at $8.99 | It's the safety valve. It lets me raise Premium without pushing price-sensitive users back to free |
| **Premium** | $15.99 | **Read the April 2026 hike's churn first, then test $17.99** | With Lite in place, the users left on Premium are the ones who value background play and Music most. The gap can widen |
| **Family** | $26.99 for 6 | Hold at $26.99, plus a **Duo at ~$19.99** | About $4.50 per person is still cheap per head. A Duo catches couples who'd otherwise share one account |
| **Annual** | ~12 months for the price of 10 | Make it the default on the checkout page | Annual plans cut churn sharply; churn is the hidden cost of any price move |

**Bold test: a Google bundle.** Google AI Pro (Gemini, 5 TB storage since April 2026) is ~$20 a month. Offer "Google AI Pro + YouTube Premium" at ~$29.99, against ~$36 separately. The logic is the same as Amazon Prime: two subscriptions that each churn on their own churn much less together, and YouTube is the most-used product in the bundle, so it carries the AI subscription through the months when someone isn't using Gemini much. I'd test it as an upgrade offer to existing Premium subscribers first, where the downside is small.

---

## 7. The experiment

Price tests are different from feature tests: prices are public, people compare notes, and unequal pricing for the same product invites backlash. So I'd split it into two tests.

**Test 1: the price point, by geography.**
- **Hypothesis:** raising Premium from $15.99 to $17.99 with Lite visible as the downgrade path increases revenue per eligible user, with less than a 5% rise in cancellations.
- **Design:** matched markets, not randomized users. Pick comparable countries or regions where Premium behaves similarly (e.g. two treatment markets, two control). Existing subscribers get the increase with standard notice; new subscribers see the new price.
- **Duration:** at least 3 billing cycles. Churn from a price rise shows up at renewal, not on day one.

**Test 2: the ladder, randomized at checkout.**
- Same prices for everyone, but randomize what's shown: whether Lite appears, whether annual is the default, whether the Duo exists. Presentation tests don't raise fairness concerns.

**Metrics:**

| Tier | Metric | Formula |
|---|---|---|
| **P0** | **Revenue per eligible user** | (Subscription revenue + ad revenue from non-subscribers) / eligible users, over 6 months |
| P1 | Subscriber mix | Share on Lite, Premium, Family, Duo, annual |
| P1 | Cancellation and downgrade rate | Cancellations or downgrades / subscribers at renewal |
| **Guardrail** | Watch time per user | Hours per eligible user per week: price must not make people watch less |
| **Guardrail** | Creator payouts | Total payouts in treatment vs control: creators shouldn't lose out |
| **Guardrail** | Sentiment | Support contacts and social complaint volume about price |

**Decision rule:** ship if revenue per eligible user rises and watch time is flat. If many people downgrade to Lite but revenue still rises, that's the ladder working, not a failure.

---

## 8. Risks

- **Price-hike backlash.** Premium just went up in April 2026; another one lands harder. Mitigation: pair the increase with something new (higher-quality audio, Gemini features in YouTube) and give long notice.
- **Lite cannibalization.** If too many Premium users drop to Lite, revenue falls. That's exactly what Test 2 measures before I scale.
- **Ad blockers.** If ad blocking is easy, the "free" alternative is really ad-free, and WTP collapses. Price only holds if YouTube keeps enforcing against blockers.

---

## Likely follow-ups

- **"Why not just raise the price to $20?"** Because the people at the margin go back to free, and a heavy viewer on ads is worth ~$15 anyway, so I'd gain little per lost subscriber and annoy everyone else. The ladder captures more of the value with less churn.
- **"How would you price in India?"** Start from local ad revenue per user, which is a small fraction of the US, and local music anchors. That's why Premium there is under $2 and should stay low: subscriber count and habit matter more than price.
- **"What if the bundle cannibalizes Google AI Pro revenue?"** Measure it: bundle uptake among people who'd have bought AI Pro anyway is the cost, and the reduction in churn on both products is the gain. I'd ship only if the combined revenue per user over 12 months is higher.
