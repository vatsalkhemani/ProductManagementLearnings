# Execution (Prioritization): You Have 3 Engineers and 5 Feature Requests. What Do You Ship?

*AI-written practice answer*

## Question
You are a PM on Instagram Reels. Your team has 3 engineers and one quarter (12 weeks). You have 5 feature requests from stakeholders. How do you decide what to build?

## The 5 Feature Requests
1. **Duet/Remix improvements** -- Product team wants better side-by-side video creation tools
2. **Creator analytics dashboard** -- Creators are asking for deeper performance metrics
3. **AI-generated captions** -- Accessibility team wants auto-captions on all Reels
4. **Reels in DMs** -- Growth team wants Reels shareable in direct messages with inline preview
5. **Sound trending alerts** -- Creators want notifications when a sound they used is trending

---

## Step 1: Anchor to the Product Goal

Instagram Reels exists to **capture short-form video market share from TikTok** and **increase time spent on Instagram**.

The North Star is **Reels watch time per DAU**. Everything gets evaluated against this.

---

## Step 2: Define Prioritization Criteria

| Criteria | Why It Matters |
|---|---|
| **Impact on NSM** | Does this move Reels watch time? |
| **Reach** | How many users are affected? |
| **Engineering cost** | Can 1-2 engineers ship this in 6 weeks? Or does it need all 3 for 12? |
| **Strategic urgency** | Is there a competitive or regulatory reason to do this NOW? |
| **Reversibility** | If we skip this, can we do it next quarter without damage? |

---

## Step 3: Score Each Feature

| Feature | Impact | Reach | Eng Cost | Urgency | Skip Cost |
|---|---|---|---|---|---|
| **Duet/Remix** | Medium (creation tool, affects creators not viewers directly) | Low (5-10% of users create) | High (video editor work) | Low | Low |
| **Creator analytics** | Low-Medium (helps creators but doesn't directly drive watch time) | Low (creators only) | Medium | Low | Low |
| **AI captions** | Medium-High (improves accessibility + watch-with-sound-off behavior, which is huge on mobile) | Very High (all viewers) | Medium (ML model exists, needs integration) | High (accessibility compliance, competitive parity -- TikTok has this) | High (regulatory + competitive risk) |
| **Reels in DMs** | High (sharing is the strongest growth loop -- every shared Reel is a potential new viewer) | Very High (all users who DM) | Low-Medium (DM infra exists, need inline preview) | High (sharing drives viral distribution) | Medium |
| **Sound trending alerts** | Low (nice-to-have for creators, doesn't affect viewers) | Low | Low | Low | Low |

---

## Step 4: Make the Call

### Ship This Quarter

**1. AI Captions** (1 engineer, ~6 weeks)
- Highest reach (all viewers), accessibility compliance urgency, competitive parity
- Increases watch time by enabling sound-off viewing (70%+ of mobile video is watched without sound)
- Relatively contained: ML model exists, this is integration work

**2. Reels in DMs** (2 engineers, ~8 weeks)
- Direct impact on NSM via viral distribution loop
- Every shared Reel = potential new viewer = more watch time
- Leverages existing DM infrastructure

### Defer to Next Quarter
**3. Duet/Remix** -- Important for creator ecosystem long-term but high engineering cost and lower immediate NSM impact. Sequence after shipping the viewer-side improvements.

**4. Creator analytics** -- Valuable but not urgent. Creators care more about reach (which Reels in DMs helps) than dashboards.

**5. Sound trending alerts** -- Nice-to-have. Low cost but also low impact. Could be a quick win next quarter.

---

## Step 5: Communicate the Decision

**To the Product team** (Duet advocates): "We're prioritizing viewer-side features this quarter because growing the audience is what makes creation tools worthwhile. Duet is Q2 priority."

**To the Accessibility team**: "AI captions is shipping this quarter. Full support."

**To the Growth team**: "Reels in DMs is happening. Let's define the sharing metrics together."

**To creators**: "Analytics dashboard is on the roadmap. This quarter we're focused on getting your Reels in front of more people via DMs and captions."

---

## Key Principles Demonstrated

- **Anchor every decision to the NSM** -- not to who is asking loudest
- **Score on multiple dimensions** -- impact alone is not enough; cost and urgency matter
- **Sequence, don't reject** -- deferred features get a timeline, not a "no"
- **Communicate the "why"** to each stakeholder in terms they care about
