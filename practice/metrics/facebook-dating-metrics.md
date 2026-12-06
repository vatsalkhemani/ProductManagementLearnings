# Facebook Dating: Success Metrics + Debug a 10% WAU Drop

## 1. Clarify and Understand the Product

Facebook Dating is a feature built into the Facebook app -- not a standalone app. Users opt in by creating a separate Dating profile (distinct from their main FB profile). The product suggests potential matches based on preferences, interests, groups, and events. Users express interest by liking or commenting on a profile; if both sides express interest, they match and can message each other through a dedicated Dating chat (separate from Messenger). The product is free -- there is no subscription tier or paid feature.

Key mechanics: one-way interest > mutual match > conversation > real-world outcome.

---

## 2. Company Goal + Product Goal

**Company goal:** Increase daily engagement and time spent on the Facebook platform. Facebook is a mature social network fighting for attention against TikTok, Instagram, and standalone dating apps. Dating gives users a reason to open Facebook daily that does not exist on other Meta surfaces.

**Product goal:** Help single adults form meaningful romantic connections -- which drives daily app opens, retention, and stickiness on the core Facebook app. Monetization is explicitly not a goal; Dating exists to keep users in the Facebook ecosystem, not to generate direct revenue.

---

## 3. Product Stage

**Growth.** Facebook Dating is past introduction (launched 2019, available in 20+ countries) but has not reached maturity. User awareness is still low relative to the Facebook user base, and it competes against entrenched players (Tinder, Hinge, Bumble). The strategic priority is growing the active user base and proving the core value loop (match > conversation > real connection) so that more users adopt and retain.

---

## 4. User Segmentation

**New daters** -- Users who created a Dating profile in the last 30 days. They are still evaluating whether the product delivers value. First-session experience and early match quality are make-or-break. High churn risk if the first few suggestions feel irrelevant.

**Active experienced daters** -- Users with a Dating profile older than 30 days who are still active. They have validated the value proposition and are now in the habit loop. Metrics focus shifts to engagement depth and conversation quality.

**Re-activated daters** -- Users who previously deactivated their Dating profile and came back. They churned once, so understanding what brought them back (and what drove them away) matters. They are a signal of product-market fit strength.

Why these matter: new daters drive the top of the funnel and are the growth lever; experienced daters are the core engagement base; re-activated daters reveal whether the product is improving enough to win back lapsed users.

---

## 5. User Journey + Funnel Metrics (AARRR)

### Acquisition
How effectively we attract new users into Dating.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Dating Profile Creation Rate | New Dating profiles created / Facebook MAU eligible for Dating | Willingness to try the feature | Measures top-of-funnel conversion from the Facebook user base into Dating |
| Dating Awareness Impressions | Users who saw a Dating entry point (tab, prompt, notification) / Total eligible MAU | Reach of discovery surfaces | You cannot convert users who do not know Dating exists |

### Activation
Whether new users experience the core value quickly enough to stay.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| First Match Rate | New users who receive at least 1 match in first 7 days / New Dating profiles created | Early value delivery | If users do not match quickly, they conclude the product is empty and churn |
| First Conversation Rate | New users who send or receive at least 1 message in first 7 days / New Dating profiles created | Crossing from passive browsing to active engagement | A match without a conversation is zero value delivered |

### Retention
Whether users come back and stay engaged over time.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Dating WAU | Unique users who open the Dating tab or take any Dating action in a given week / Total Dating profiles (active, not deactivated) | Habitual usage | The base health metric -- are people coming back? |
| Week-4 Retention | Users active in Dating during week 4 after profile creation / Users who created a Dating profile 4 weeks ago | Sustained engagement past the novelty phase | Separates real users from tourists |
| Positive Churn Rate | Users who deactivated Dating and updated their relationship status (or added a partner) within 30 days / Total Dating deactivations | Users leaving because they found someone | This is success, not loss. If positive churn is high, the product works. We need to track it separately so it does not inflate raw churn numbers |

### Revenue
Not a primary goal for Dating, but worth tracking ecosystem impact.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Incremental Facebook DAU from Dating | DAU of users whose only Facebook session that day included Dating / Total Facebook DAU | Dating as a unique daily reason to open Facebook | Proves Dating's strategic value to the broader platform |

### Referral
Whether the product grows through word-of-mouth.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Organic Invite Rate | Dating users who shared Dating with a friend (via invite feature or link) / Dating WAU | Willingness to recommend | Unprompted sharing is the strongest signal of satisfaction |
| Relationship Status Change Rate | Users who changed their Facebook relationship status after using Dating / Total users with 5+ matches | Public signal that Dating worked | Every relationship status change is a free billboard for the product |

---

## 6. North Star Metric

**Conversations with 2+ messages per week**

Formula: Count of unique match pairs where both users sent at least 1 message (total messages in thread >= 2, from both sides) in the past 7 days.

Why this is the NSM: A single message could be spam or low-effort. Two messages -- one from each side -- means both people engaged. This is the closest measurable proxy to "this product is creating real connections." It sits at the inflection point between a match (which is passive) and a real-world outcome (which we cannot directly observe). If this number grows, the product is delivering its core promise.

---

## 7. Supporting Metrics

These feed directly into the North Star. Each one is a lever a PM can pull.

| Metric | Formula | What it captures | Causal link to NSM |
|--------|---------|------------------|--------------------|
| Match Rate | Mutual matches / Total likes sent | Quality of the suggestion algorithm | More relevant matches > more conversations started |
| Conversation Start Rate | Matches where at least 1 message was sent / Total matches | Willingness to initiate after matching | Matches that sit idle never become 2+ message conversations |
| Avg. Suggested Profiles per Session | Profiles shown to a user per Dating session / Dating sessions | Supply of potential matches | If users see too few profiles, they cannot match, and conversations never happen |
| Reply Rate | Messages that received a reply / Total first messages sent | Responsiveness of the other side | A first message without a reply never becomes a 2+ message conversation |

---

## 8. Guardrail Metrics

These must not degrade as we optimize the North Star.

| Metric | Formula | What it guards against |
|--------|---------|----------------------|
| Report Rate | Profiles or messages reported for harassment, spam, or misrepresentation / Dating WAU | Pushing conversations at the expense of safety |
| Block Rate | Users blocked by other users / Dating WAU | Toxic interactions that erode trust |
| Profile Completeness | Dating profiles with photo + bio + 3+ preferences filled / Total active Dating profiles | Algorithm recommending low-effort profiles that waste other users' time |
| Core Facebook Engagement Impact | Facebook DAU among Dating users (trailing 28 days) vs. Facebook DAU among non-Dating eligible users | Dating cannibalizing time from core Facebook instead of adding to it |
| Notification Opt-Out Rate | Users who disabled Dating notifications / Users who received Dating notifications | Over-notifying to drive WAU, causing annoyance |

---

## 9. Wrap-Up

**North Star:** Conversations with 2+ messages per week -- the first real proof that two people are connecting.

**Supporting metrics:** Match Rate, Conversation Start Rate, Suggested Profiles per Session, and Reply Rate -- each one a distinct lever that feeds conversations.

**Guardrails:** Report Rate, Block Rate, Profile Completeness, Core Facebook Engagement Impact, and Notification Opt-Out Rate -- ensuring growth does not come at the cost of safety, quality, or the broader Facebook ecosystem.

**Tie back to goal:** Dating exists to make Facebook indispensable for single adults. Every 2+ message conversation is a reason to come back tomorrow. Growing this metric means more users forming real connections, which means more daily opens, which means Facebook wins attention in a category its competitors do not touch.

---

---

# Part 2: Debug a 10% WAU Drop

## Validate the Data

Before investigating causes, confirm the drop is real:
- Is this a data pipeline or logging issue (instrumentation change, tracking bug)?
- Is the 10% absolute or relative? (10% of WAU is a different magnitude depending on the base)
- Is this a sudden cliff or a gradual trend that just crossed a threshold?

## Segment the Drop

Break WAU into segments to isolate where the problem lives.

**By user type:**
- New users (created Dating profile in last 30 days) -- if this segment dropped, it is an acquisition or activation problem
- Experienced users (profile older than 30 days, previously active) -- if this segment dropped, it is a retention problem
- Re-activated users -- if this segment dropped, the re-engagement channel broke

**By geography:**
- Is the drop concentrated in specific markets or global?
- Any market where Dating recently launched or was recently promoted?

**By platform:**
- iOS vs. Android vs. web
- Any recent OS update or app release that could have broken the Dating tab?

**By funnel stage:**
- Are users opening the Dating tab but not swiping? (Discovery problem)
- Are users swiping but not matching? (Algorithm or supply problem)
- Are users matching but not messaging? (Conversation friction)

## Check Internal Factors

- **Algorithm changes:** Did the matching or suggestion algorithm get updated? A change that reduces match quality would cascade into fewer conversations and fewer reasons to return.
- **UI/UX changes:** Was the Dating entry point moved, redesigned, or de-prioritized in the navigation?
- **Notification changes:** Were Dating notifications reduced in frequency, changed in content, or deprioritized by a broader notification throttling policy?
- **Bugs:** Messaging failures, profile loading errors, crash spikes in the Dating flow.
- **Policy changes:** Stricter profile review or content moderation flagging legitimate profiles?

## Check External Factors

- **Competitor moves:** Did Hinge, Bumble, or Tinder launch a major feature or campaign that pulled users away?
- **Seasonality:** Post-holiday dip (January/February), summer travel, exam season for younger demographics.
- **Cultural/news events:** Negative press about Facebook, privacy scares, regulatory changes in specific markets.
- **Platform-level changes:** Facebook-wide DAU drop that is not specific to Dating.

## Prioritize and Act

1. Identify which segment accounts for the largest share of the 10% drop
2. Cross-reference timing of the drop with internal changes (deployments, experiments, policy changes)
3. If no internal cause is found, investigate external factors
4. Run a quick experiment (e.g., restore previous notification frequency for a holdout group) to validate the hypothesis before committing to a fix
