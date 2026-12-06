# Facebook: Reactions Up 20%, Comments Down 10%

**Type: Metric Conflict** -- Two metrics moved in opposite directions. What is happening and what should we do?

---

## 1. Clarify

- **Product:** Facebook newsfeed. Reactions (like, love, haha, wow, sad, angry) and comments on posts.
- **Timeline:** When did this start? Was there a recent product change (e.g., reaction picker redesign, feed algorithm update)?
- **Scope:** All users globally, or specific segments/geographies?
- **Metric definitions:** Reactions = total reactions per day? Per user? Comments = total comments, or comments per post? I will assume both are per-user-per-day metrics.

---

## 2. High-Level Goal / NSM

Facebook's stated priority is **Meaningful Social Interactions (MSI)** -- connections that create real value for users, not just passive engagement.

MSI is the deciding lens. Reactions and comments are both inputs to engagement, but they contribute differently. Comments (especially multi-turn conversations) are higher-signal MSI. Reactions are lower-signal but still indicate engagement.

The question is not "which metric matters more" in isolation. It is: **what is happening to MSI?**

---

## 3. Hypothetical Extreme

Push both metrics to extremes to build intuition:

**If comments went to zero and reactions replaced everything:**
- Feed becomes a silent gallery of emoji responses
- No conversations, no debates, no shared stories in the comments
- MSI collapses. Facebook becomes Instagram-like (passive consumption)
- Creators lose feedback depth. Content quality declines over time.

**If reactions went to zero and everything was comments:**
- Every response requires effort. Low-effort engagement disappears entirely.
- Total engagement volume drops (most people will not type a comment on every post)
- But the engagement that remains is higher quality
- Feed feels slower, more deliberate, more niche

**What this reveals:** Losing comments is more dangerous than losing reactions. Comments are where MSI lives. Reactions are a convenience layer -- nice to have, but they should not be cannibalizing the conversations that make Facebook valuable.

---

## 4. Define Data to Pull

Before running experiments, I need diagnostic data:

| Data point | Why it matters |
|---|---|
| **Comment quality (avg length, replies per comment)** | If comment length is stable or up, the 10% drop is just low-effort comments ("lol", "nice") being replaced by reactions. That is fine. If comment length is also dropping, real conversations are disappearing. |
| **MSI score trend** | The single most important diagnostic. If MSI is stable, this is a non-issue. If MSI is declining, intervene. |
| **Comment drop by post type** | Is it dropping on all posts or concentrated on specific types (memes, news, personal updates)? |
| **User segment analysis** | Are power commenters (people who comment 5+ times/day) commenting less? Or is it casual commenters who switched to reactions? |
| **Time-on-post** | Are users spending less time on posts overall (just reacting and scrolling), or same time but expressing via reactions instead of comments? |
| **Reaction-to-comment correlation** | When a user reacts, do they ever come back to comment? Or does the reaction feel like "done"? |

---

## 5. Scenario Analysis and Experiments

### Scenario A: Reactions Replace Low-Effort Comments (Likely Neutral/Positive)
**Evidence would show:** Comment quality stable or improving. MSI stable. Casual "lol" comments disappeared, replaced by a heart or haha reaction.

**Action:** No intervention needed. This is actually a UX improvement -- users have a faster way to express simple sentiment without cluttering comment threads.

### Scenario B: Reactions Suppress Real Conversations (Negative)
**Evidence would show:** Comment quality declining alongside quantity. MSI dropping. Power commenters commenting less. Time-on-post declining.

**Action:** Run experiments to nudge users back toward commenting without killing the reaction feature:

| # | Experiment | Hypothesis | Control vs Treatment | P0 Metric | Duration |
|---|-----------|-----------|---------------------|-----------|----------|
| 1 | **Post-reaction comment prompt** | Showing "Want to share more?" after a reaction will increase comment rate without reducing reaction usage | 50% see prompt, 50% don't | Incremental comments per user per day | 4 weeks |
| 2 | **Reaction delay (0.5s)** | A small delay before the reaction picker appears nudges users toward the comment box first | 50% with delay, 50% without | Comment volume recovery rate | 4 weeks |
| 3 | **Enhanced reactions (short notes)** | Letting users attach 1-2 sentences to a reaction bridges the gap between reaction and comment | 50% have the feature, 50% don't | MSI score, note attachment rate | 6 weeks |

---

## 6. Decision Framework and Next Steps

**If MSI is stable:** Do nothing. The shift from comments to reactions is a natural UX evolution. Monitor quarterly.

**If MSI is declining:**
- Run the post-reaction comment prompt first (lowest cost, most direct test)
- If it lifts MSI without hurting reaction usage, ship it
- If it does not work, try the reaction delay test
- Enhanced reactions is the highest-cost experiment -- only run if the first two fail

**Guardrails for any experiment:**
- Total engagement (reactions + comments) must not decline
- User satisfaction (NPS, app session length) must not drop
- Notification opt-out rate should stay flat

---

## Wrap-Up

Reactions up 20%, comments down 10%. The deciding factor is MSI, not the individual metrics. If reactions are replacing low-effort "lol" comments, this is fine -- maybe even better. If reactions are suppressing real conversations, intervene with targeted experiments (comment prompts, reaction delays, enhanced reactions). The hypothetical extreme reveals that losing comments is more dangerous than losing reactions -- comments are where meaningful connection lives. Pull MSI data first before experimenting.
