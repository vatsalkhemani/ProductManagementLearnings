# RCA: 15% Drop in Facebook Groups Usage

*Source: StellarPeers (Medium)*

## Question
How would you find the cause of a 15% drop in Facebook Groups usage?

## Structure
Decompose > Sanity Check > External Factors > Internal Factors > Synthesize > Fix/Prevent

---

## Decompose

"Usage" here means engagement: posts created, replies, reactions, and shares, tracked as a combined metric. 15% decline.

First question: is the drop in **how many users are engaging** or **how much each user is engaging**?

- Usage = Active Group Users x Engagement per User
- If active users dropped but engagement-per-user is stable: acquisition/retention problem
- If active users are stable but engagement-per-user dropped: product/experience problem

---

## Sanity Check

Before investigating, gather context across five dimensions:

**Time**: Is this a one-time event or progressive decline?
- Sudden drop = likely a specific event (bug, outage, competitor launch)
- Progressive decline = systemic issue (content quality, cannibalization, market shift)

**Geography**: Is the decline isolated to specific regions?
- Regional drop could mean local competition, regulatory changes, or infrastructure issues

**Platform**: Does it affect iOS, Android, or all platforms equally?
- Platform-specific drop may indicate a bad release or OS update breaking something

**Ecosystem**: Are other Facebook features also declining?
- If everything is down, it is a platform-level issue (brand, macro trend), not Groups-specific

**Competition**: Are competitors experiencing similar declines?
- Industry-wide trend = external market factor outside your control

---

## External Factors

Assuming the decline is progressive and isolated to Groups:

- **New competitor gaining traction**: A rival platform (Discord, Reddit, Slack) offering better community features? Check if user overlap data shows migration patterns.
- **Regulatory or macro shift**: New privacy regulations limiting group visibility or reach? Economic downturn reducing discretionary engagement time?
- **Indirect competition**: Is a different product stealing the same time/attention? (e.g., TikTok pulling short-form content creation away from Groups)

---

## Internal Factors

**Technical/User Behavior:**
- Posts not displaying in members' feeds -- likely too drastic for a progressive decline, but worth checking feed algorithm changes
- Notification failures preventing member awareness -- would cause sudden drop, not gradual
- UI problems with reply/reaction/share functions -- users would report immediately, check support ticket volume
- **Increased spam** driving users away -- plausible for progressive decline; spam degrades content quality, which reduces engagement, which reduces content creation (death spiral)

**Feature Competition:**
- **Internal cannibalization**: Did a new Facebook feature (e.g., Reels, Channels, AI features) pull users away from Groups? Check user overlap and switching rates between features.
- **Algorithm changes**: Did the News Feed algorithm reduce Groups content visibility? Even a small ranking change can dramatically affect impressions and engagement.

**Product Changes:**
- Recent design changes that increased friction (more taps to post, changed notification settings, moved Groups deeper in navigation)
- Privacy or moderation policy changes that discouraged posting

---

## Synthesize

**Most probable causes, ranked:**

1. **Increased spam** -- fits progressive decline pattern; degrades experience gradually; testable by checking spam report rates and content quality metrics
2. **Internal cannibalization** -- new feature pulling engagement away; testable by analyzing user time allocation across features before and after the decline started
3. **Algorithm ranking change** -- Groups content getting fewer News Feed impressions; testable by checking impression and reach data for Group posts

**What data I would need to confirm:**
- Spam report volume trend over the same period
- Time-spent breakdown by feature (Groups vs. Reels vs. Feed vs. other)
- News Feed impression data for Group content posts
- Cohort analysis: are new users or long-time users driving the decline?

---

## Fix and Prevent

**If spam:**
- Quick fix: Collaborate with engineering to strengthen spam detection and auto-moderation
- Investigation: Analyze whether a specific attack vector or bot pattern emerged
- Monitoring: Track spam-to-legitimate-post ratio, user reports per group
- Prevention: ML-based proactive spam detection; empower group admins with better moderation tools

**If cannibalization:**
- Evaluate whether the new feature generates enough incremental value to justify the Groups trade-off
- If yes: accept the shift and reallocate resources
- If no: identify features that could be added to Groups to recapture engagement (e.g., short-form video in Groups, better discovery)

**If algorithm change:**
- Quick fix: Restore previous ranking weights for Groups content as an A/B test
- Investigation: Measure whether the ranking change improved overall platform engagement enough to justify Groups decline
- Monitoring: Set up alerts for significant changes in any feature's impression share after ranking updates

---

## Key Takeaway

Progressive declines rarely have a single dramatic cause. The investigation should focus on content quality (spam), feature competition (cannibalization), and distribution changes (algorithm). Segment the analysis by user type, geography, and platform before drawing conclusions. Always end with a concrete next step, even if it is "I need X data to confirm."
