# YouTube: Define Success Metrics

---

## 1. Clarify and Understand the Product

YouTube is a video-sharing platform and two-sided marketplace owned by Google (Alphabet). Creators upload video content -- long-form, Shorts, livestreams -- and viewers discover, watch, and engage with that content. YouTube provides the hosting infrastructure, recommendation engine, and monetization layer (ads + subscriptions) that connects the two sides.

I want to confirm a few things:
- Are we looking at the full YouTube experience (main app, YouTube Music, YouTube TV) or just the core video platform?
- Is the focus on a specific geography or global?

I will assume we are talking about the **core YouTube video platform globally** -- the main app experience for both creators and viewers.

---

## 2. Company Goal + Product Goal

**Company goal (Alphabet):** Grow advertising revenue and subscription revenue by maximizing the time users spend engaged with Google properties.

**Product goal (YouTube):** Be the world's preferred platform for video creation and consumption. This breaks into three sub-goals:
1. **Healthy creator ecosystem** -- creators are producing, growing, and earning enough to stay on the platform
2. **Rich video collection** -- breadth and depth of content that keeps viewers coming back
3. **Creator preference** -- YouTube is the platform creators choose first over TikTok, Twitch, Instagram Reels, etc.

YouTube wins when creators choose to publish here first and viewers choose to spend their video time here.

---

## 3. Product Stage

YouTube is in **Maturity** for its core long-form video product and in **Growth** for YouTube Shorts (competing with TikTok/Reels).

For a mature product, the primary focus is **retention, monetization, and efficiency** -- keeping the flywheel spinning rather than raw user acquisition. But the Shorts growth surface means acquisition and activation metrics still matter for that format.

I will build the framework around the mature core product, calling out Shorts where relevant.

---

## 4. User Segmentation

YouTube is a two-sided marketplace, so I need to define segments on both sides.

**Creator Side:**

| Segment | Description | Why it matters for metrics |
|---|---|---|
| **Emerging Creators** | <1K subscribers, early in their journey | Signal of ecosystem health -- are new creators activating and growing? If this segment churns fast, the pipeline dries up |
| **Established Creators** | 1K-100K subscribers, consistently uploading | The backbone of content supply. Their retention and upload frequency directly drive catalog richness |
| **Power Creators** | 100K+ subscribers, significant audiences | Drive disproportionate watch time and ad revenue. Their platform preference (YouTube vs. competitors) is a strategic signal |

**Viewer Side:**

| Segment | Description | Why it matters for metrics |
|---|---|---|
| **Casual Viewers** | Watch occasionally, not logged in or low frequency | Largest segment by volume. Acquisition and activation metrics matter most here |
| **Regular Viewers** | Watch multiple times per week, subscribed to channels | Core of the engagement and retention story. DAU/MAU stickiness lives here |
| **Premium/Paying Viewers** | YouTube Premium subscribers | Revenue diversification beyond ads. Their retention directly impacts subscription revenue |

---

## 5. User Journey + Funnel Metrics

Because YouTube is a two-sided marketplace, I will build separate funnels for Viewers and Creators.

### Viewer Funnel (AARRR)

| Stage | Metric | Formula | What behavior it captures |
|---|---|---|---|
| **Acquisition** | New Viewer Sign-ups | New accounts created in period / Total unique visitors in period | Are we converting anonymous visitors into registered users? |
| **Acquisition** | Organic Search Share | YouTube video clicks from Google Search / Total video clicks from Google Search | YouTube's advantage as a Google property -- are we capturing search-driven video intent? |
| **Activation** | First-Watch Completion Rate | New users who complete at least one full video in first session / New users who started a video in first session | Does the first experience deliver enough value to hook the user? |
| **Activation** | Time-to-First-Subscribe | Median days from account creation to first channel subscription | How quickly does a new viewer find a creator worth following? Shorter is better |
| **Retention** | D1/D7/D30 Viewer Retention | Users active on day N who were new on day 0 / Users new on day 0 | Are viewers forming a habit? The shape of the retention curve tells you if the product has stickiness |
| **Retention** | DAU/MAU Ratio | Daily Active Viewers / Monthly Active Viewers | Stickiness of the platform. Higher ratio means users come back more frequently within a month |
| **Revenue** | Ad Revenue per 1K Impressions (CPM) | Total ad revenue / (Total ad impressions / 1000) | Monetization efficiency -- are we generating healthy revenue per view? |
| **Revenue** | Premium Conversion Rate | New Premium subscribers in period / Active free viewers in period | Are we converting free users to paying subscribers? |
| **Referral** | Viewer Share Rate | Videos shared externally (links, embeds, social) / Total video views | Are viewers bringing content -- and by extension, YouTube -- to new audiences? |
| **Referral** | Viewer NPS | % Promoters (9-10) - % Detractors (0-6) on "How likely are you to recommend YouTube?" | Would viewers actively recommend the platform? |

### Creator Funnel (AARRR)

| Stage | Metric | Formula | What behavior it captures |
|---|---|---|---|
| **Acquisition** | New Creator Activations | Creators who upload their first video in period / New creator accounts in period | Are people who sign up as creators actually following through and publishing? |
| **Activation** | First-100-Views Rate | New creators whose first video reaches 100 views within 7 days / New creators who uploaded in period | Does YouTube's algorithm give new creators enough early distribution to feel rewarded? |
| **Activation** | Insight Views per Creator | Total YouTube Studio analytics page views / Active creators in period | Are creators investing in understanding their performance? A signal of commitment to the platform |
| **Retention** | Creator 30/60/90-Day Retention | Creators still uploading at day N / Creators who uploaded their first video N days ago | Are creators sticking around? The creator pipeline is only healthy if emerging creators become established ones |
| **Retention** | Videos per Active Creator per Month | Total videos uploaded in month / Active creators in month | Upload frequency -- a retained creator who uploads once a quarter is less valuable than one uploading weekly |
| **Revenue** | Revenue per Creator (by segment) | Total creator payouts in period / Active monetized creators in period | Are creators earning enough to justify their investment in the platform? |
| **Revenue** | 80-20 Revenue Distribution | % of total creator revenue earned by top 20% of monetized creators | A power-law distribution (~80/20) is healthy and typical of creator ecosystems. If it becomes 95/5, the middle class of creators is being squeezed |
| **Referral** | Creator NPS | % Promoters (9-10) - % Detractors (0-6) on "How likely are you to recommend YouTube to other creators?" | Would creators actively recommend the platform to peers? Critical for creator preference over competitors |
| **Referral** | Creator Cross-Platform Exclusivity | Creators who post on YouTube first or exclusively / Total active creators (survey or behavioral proxy) | Are creators choosing YouTube over competitors? This is the ultimate creator preference signal |

---

## 6. North Star Metric

**Total Watch Time (hours) from Retained Viewers**

**Formula:** Sum of watch time (hours) in period from viewers who were also active in the prior period

**Reasoning:** Watch time from retained viewers captures the intersection of what matters most for a mature video platform:
- It reflects **viewer value** -- people spend time on content they find worthwhile
- It excludes one-time visitors, so it's a **quality-adjusted** measure of engagement, not a vanity number
- It directly drives **ad revenue** (more watch time = more ad impressions)
- It signals **creator ecosystem health** -- if creators aren't producing good content, retained watch time falls
- It's **broad enough** to reflect platform health but **specific enough** to act on (you can decompose it by content type, creator segment, geography, etc.)

Why not just "total watch time"? Because total watch time can grow through viral one-off events or paid acquisition that doesn't stick. Filtering to retained viewers ensures we're measuring sustainable engagement, not sugar highs.

---

## 7. Supporting Metrics

These are the levers that teams can directly move to drive the North Star.

| # | Metric | Formula | What lever it captures |
|---|---|---|---|
| 1 | **Average Watch Time per DAU** | Total watch time (hours) in a day / DAU | Depth of engagement per session. Can be moved by improving recommendations, autoplay, and content quality |
| 2 | **D7 Viewer Retention** | Viewers active on day 7 who were new on day 0 / Viewers new on day 0 | Early habit formation. Can be moved by onboarding improvements, personalization speed, and first-session experience |
| 3 | **Upload Frequency (Established+ Creators)** | Videos uploaded per month by creators with 1K+ subscribers / Active creators with 1K+ subscribers | Content supply from the creators who drive most watch time. Can be moved by creator tools, monetization incentives, and Shorts adoption |
| 4 | **Recommendation Click-Through Rate** | Videos clicked from recommendation surfaces (home feed, up-next, Shorts feed) / Videos shown on recommendation surfaces | Is the algorithm doing its job? This is YouTube's core competitive advantage. Can be moved by ML model improvements and content diversity |
| 5 | **Shorts Watch Time as % of Total** | Shorts watch time / Total watch time | Growth of the newer format. Tracks whether YouTube is successfully competing with TikTok/Reels for short-form attention |

Each of these is **directly actionable** by a specific team, **causally linked** to retained watch time, and captures a **distinct lever** (depth, retention, supply, discovery, format growth).

---

## 8. Guardrail Metrics

These must NOT get worse as we optimize the North Star.

| Guardrail | Formula | What it protects |
|---|---|---|
| **Creator Revenue per 1K Views (RPM)** | Total creator payouts / (Total monetized views / 1000) | Creator earnings health. If we optimize watch time by pushing low-CPM content, creators earn less and may leave |
| **Viewer NPS** | % Promoters - % Detractors | Overall viewer satisfaction. Watch time can go up while satisfaction goes down (e.g., addictive but regretted content) |
| **Ad Load per Hour of Watch Time** | Total ads shown / Total watch time (hours) | User experience quality. Cramming more ads increases short-term revenue but degrades the viewing experience |
| **Content Policy Violation Rate** | Videos flagged or removed for policy violations / Total videos uploaded | Platform safety. Optimizing for engagement can inadvertently boost sensational or harmful content |
| **Creator 90-Day Retention** | Creators still uploading at day 90 / Creators who uploaded their first video 90 days ago | Creator ecosystem sustainability. If short-term watch time optimizations disadvantage emerging creators, the supply pipeline erodes over time |

---

## 9. Wrap-Up

YouTube's core goal is to be the world's preferred video platform for both creators and viewers, driving Alphabet's advertising and subscription revenue.

The **North Star is total watch time from retained viewers** -- it captures sustainable engagement, not one-off spikes. It is driven by five supporting metrics: watch time depth per user, early viewer retention, creator upload frequency, recommendation quality, and Shorts format growth. Guardrails protect creator economics (RPM), viewer satisfaction (NPS), ad experience quality (ad load), platform safety (violation rate), and long-term creator supply (90-day retention).

For a mature two-sided marketplace like YouTube, the metrics framework must serve both sides. Viewer metrics ensure the demand side is healthy and engaged. Creator metrics ensure the supply side is producing, earning, and choosing YouTube first. The flywheel only works when both sides are measured and optimized together.
