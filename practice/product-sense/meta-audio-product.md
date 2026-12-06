# Design an Audio Product for Meta

## 1. Clarifying Questions

- **Integrated or standalone?** Should this live inside existing apps (Facebook, Instagram, WhatsApp) or be a new standalone product? I will assume integrated -- Meta's advantage is the social graph, and a standalone app loses that.
- **Audio scope?** Music, podcasts, live audio, voice notes? I will focus on podcasts and social audio -- music licensing is a war Meta should not fight, but social audio is wide open.
- **Success metric?** Engagement (time spent), revenue, or user growth? I will optimize for engagement -- audio increases time spent in-app, which drives Meta's ad business.
- **Region?** Global, but I will anchor on US and India -- the two largest podcast growth markets where Meta already has massive user bases.

---

## 2. Mission and Goal

Meta's mission is to connect people and build communities. Audio is intimate, low-friction, and scales across use cases. The thesis: **Meta should own social audio.** Nobody owns the social layer around audio. Spotify owns listening. YouTube owns video. But the social experience -- discovering through friends, listening together, sharing moments from what you heard -- has no home. Meta's social graph makes it uniquely positioned to fill that gap.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| Creators | Podcasters, musicians, voice content creators. Need audience and monetization. | Important long-term, but chicken-and-egg problem. Not where to start. |
| Casual listeners | Hit play on whatever is popular, low engagement | Low ceiling. Not worth building for. |
| **Young adults / podcast consumers** | **18-30, growing podcast consumption 20%+ YoY, already live on Instagram and WhatsApp** | **Chosen: largest opportunity, highest engagement potential, already on Meta platforms. The play is making audio discovery social, not just algorithmic.** |
| Music-first listeners | Primarily use audio for music streaming | Spotify owns this. Not Meta's fight. |

**Why young adults + podcasts?** They already have the behavior (listening) and the social graph (Instagram, WhatsApp). The gap is that their podcast experience is isolated from their social life. They discover through word-of-mouth but consume alone. Meta can close that loop.

---

## 4. Pain Points

Walking through the young adult podcast listener journey:

| Journey Stage | Pain Point |
|---|---|
| **Discover** | "How do I find new podcasts I will actually like?" Current discovery is algorithmic (Spotify) or scattered word-of-mouth. No social signal from my actual friends. Recommendations feel generic. |
| **During listening** | Audio is isolating. No way to react, discuss, or share in the moment. No connection to the creator or to friends who might be listening to the same thing. Listening is solo when it could be social. |
| **After listening** | Want to share a specific clip, not a whole episode. No easy way to discuss what you heard with friends. The social moment after listening has no home. |

---

## 5. Prioritize Pain Points

The **After listening** and **Discover** pain points are the biggest unlocks. The during-listening isolation is real but requires higher behavioral change (people listen while commuting, working out, etc. -- they are not looking at their phone). The after-listening moment is where social energy peaks -- "you have to hear this part" -- and fixing discovery uses the social graph Meta already has. Solve after-listening first to generate content that then improves discovery.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Share Clips on Reels** | Select a 30-60 second clip from any podcast. Add it to a Reel with your commentary or reaction. Creators get attribution and new listeners. Bridges audio content into Meta's strongest distribution channel. | Needs content partnerships for clip rights. Audio-only Reels may underperform visual content. Need to design engaging visual treatment for audio clips. |
| 2 | **Communal Listening Rooms** | Listen to a podcast episode together with friends in real-time. React, comment, and discuss as it plays. Built into Instagram or Facebook, leveraging the existing social graph. Think: watch party but for audio. | Requires time coordination among friends. May only work for tentpole episodes or live events. Engagement could be low if rooms feel empty. |
| 3 | **Social Audio Feed** | A personalized feed showing what friends are listening to, their clip shares, and podcast recommendations. See trending episodes in your social circle. Tap to listen or save for later. "Spotify Wrapped" energy but continuous and social. | Could feel noisy or voyeuristic. Privacy controls need to be strong. Cold start problem if friends are not active listeners. Competes for attention with existing feeds. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Share Clips on Reels (winner)** -- uses existing Reels infrastructure, low build cost, turns every podcast into potential Reels content. Creators win, listeners discover, Meta gets engagement. | Social Audio Feed -- requires new surface, recommendation engine, and privacy framework |
| **Low Impact** | Social Audio Feed (lite version as notifications) -- useful but does not create new behavior | Communal Listening Rooms -- high coordination cost, niche use case (live events, tentpole drops), hard to sustain engagement |

**Picking Share Clips on Reels.** It directly solves the after-listening pain point ("I want to share this moment"), uses Meta's strongest distribution channel, and creates a discovery flywheel -- one person's clip becomes another's entry point. It is low-cost, high-leverage, and builds the content base that makes the other two solutions viable later. Ship clips first, then layer in Social Audio Feed for discovery, then Communal Listening Rooms for tentpole moments.

---

## 8. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Audio clip shares per week (North Star)** | Total podcast clips shared as Reels / Weekly active Reels creators | Whether users are adopting audio sharing as a behavior |
| Clip-to-listen conversion | Users who start a full podcast episode after viewing a clip / Total clip viewers | Whether clips actually drive podcast consumption |
| Audio Reels engagement rate | (Likes + comments + shares on audio Reels) / Total audio Reel impressions | Whether audio Reels hold their own against visual Reels |
| Weekly podcast listeners via Meta | Unique users who listened to 5+ minutes of podcast content through Meta surfaces / WAU | Growth of the audio ecosystem |
| **Guardrails:** Creator opt-out rate, Reels feed quality score, time spent on non-audio content | -- | Ensure audio clips do not degrade the Reels experience or cannibalize existing content types |

---

## 9. Risks and Launch Approach

**Risks:**

| Risk | Thinking |
|------|----------|
| **Does Meta have enough audio content?** | No. Need content partnerships or creator incentives to seed the platform. Partner first, build tools on top. Do not try to compete on catalog -- compete on the social layer. |
| **Partner with Spotify or build?** | Partner first to get content rights for clip sharing. Spotify benefits from distribution, Meta benefits from content. Build the social tools on top of partnership infrastructure. |
| **Will creators come?** | Only if there is audience. Chicken-and-egg. Start with clip sharing (low barrier) to prove demand before asking creators to invest. |
| **Audio Reels underperform visual content** | Could drag down Reels feed quality. Mitigation: separate audio Reels surface initially, graduate to main feed once engagement benchmarks are met. |

**Launch approach:**
- Partner with 3-5 top podcast networks (Spotify/Anchor, iHeart, Wondery) for clip rights
- Launch clip sharing on Instagram Reels in US only
- A/B test: 50% of creators see "Share Podcast Clip" option vs control
- Run 6-8 weeks to measure clip creation volume, clip-to-listen conversion, and Reels engagement rate
- Gate on: audio Reels engagement rate within 80% of visual Reels average, and no degradation in overall Reels time spent
- If metrics hold, expand to Facebook and additional markets

---

## Wrap-Up

Thesis: Meta should own social audio -- nobody owns the social layer around audio, and Meta's social graph makes it uniquely positioned. Focused on young adults and podcast consumers as the highest-potential segment. Core pain point: the social moment after listening has no home. Solution: Share Clips on Reels -- low-cost, high-leverage, turns every podcast into Reels content and creates a discovery flywheel. Strategic approach: partner first for content, build social tools on top. Key metric: audio clip shares per week as the North Star, with clip-to-listen conversion proving the flywheel works.
