# YouTube: Comments Up, Watchtime Down

YouTube comments on mobile are up, but watchtime is down. I need to figure out what is happening and whether this is a problem worth fixing.

---

## 1. Decompose the Metric

Two metrics are moving in opposite directions. I need to break each one down.

**Watchtime:**
- Watchtime = Sessions x Avg Session Length x Videos per Session
- Pulling the components: Sessions are flat. Avg session length is down ~4%. Videos per session is down ~6%. So users are opening the app at the same rate, but watching less per session and clicking through to fewer videos.

**Comments:**
- Comments = Sessions x Comment Rate (comments per session)
- Sessions are flat, but comment rate is up ~50%. Users are commenting significantly more per session.

**The inverse relationship:** Users are spending more time commenting and less time discovering and watching the next video. This is a zero-sum attention problem within a fixed session -- time spent in the comment section is time not spent watching.

---

## 2. Sanity Check the Data

- **Platform:** This is mobile only. Desktop watchtime and comment behavior are unchanged. This immediately points to a mobile-specific UX factor, not a content quality issue.
- **Sudden or gradual?** Gradual change over 6-8 weeks. A steady decline means a structural change, not a bug or outage.
- **Geography:** Global. Not market-specific. This rules out regional content issues, language changes, or localized experiments.
- **Content type:** Consistent across content categories -- not driven by a single genre or creator type.
- **Statistical significance:** At YouTube's scale, even a 1% watchtime shift is significant. A ~5% net watchtime drop on mobile is a major signal.
- **Cohort check:** Both new and existing users show the same pattern. Not an onboarding issue.

The signal is real, global, mobile-only, and structural.

---

## 3. External Factors

- **Competitor activity:** No major competitor launch (TikTok, Instagram Reels) that would explain a mobile-only, comment-specific shift. If users were leaving for a competitor, sessions would drop -- but sessions are flat.
- **Creator behavior:** No significant change in upload frequency or content length from top creators.
- **Seasonal:** No seasonal pattern matches a global, steady, mobile-only comment increase paired with watchtime decrease.
- **Cultural/viral trends:** No viral trend driving unusual comment behavior across all content types.

External factors do not explain this. The cause is internal to YouTube's mobile product.

---

## 4. Internal Factors

- **Recent releases:** ~8 weeks ago, the mobile team shipped a redesign of the video player page. The key change: the comment section was moved higher on the page, now sitting directly below the video player and above the recommendation feed.

Previously, the mobile layout was: Video Player > Recommendations > Comments (collapsed). Now it is: Video Player > Comments (expanded, showing top 3 comments) > Recommendations.

- **Why this matters -- mobile real estate:** On desktop, recommendations live in a right sidebar that is always visible alongside comments. On mobile, everything is vertical. Pushing recommendations below comments means users have to scroll past the entire comment section to discover next videos. Many users never scroll that far.

- **UX funnel breakdown:**
  - Video completion rate: unchanged (users finish the video they came for)
  - Scroll-to-comments rate: up 70% (comments are now immediately visible without scrolling far)
  - Comment engagement (reads + writes): up ~50%
  - Scroll-to-recommendations rate: down 35% (users engage with comments and leave instead of scrolling to recs)
  - Next-video click rate: down 25%
  - Result: fewer videos per session, lower average session length

- **Other metrics that moved:** Likes per session are up slightly (the like button is also more prominent in the new layout). Share rate is unchanged. Subscription rate from video pages is unchanged.

The layout change made comments a "stopping point" in the scroll flow. Users land on comments, engage, and then either close the app or go back to the home feed -- instead of flowing naturally into the next recommended video.

---

## 5. Synthesize

**Most likely root cause:** The mobile video page redesign moved the comment section above the recommendation feed. On mobile's vertical scroll layout, this makes comments highly visible and engaging (driving the 50% comment increase) while burying recommendations below the fold (driving the ~5% watchtime drop through fewer next-video clicks and shorter sessions).

**Why this over alternatives:**
- **Timing:** The shift began within 1-2 weeks of the redesign shipping and has been steady since -- consistent with a gradual user behavior adaptation to a new layout.
- **Platform isolation:** Desktop is unaffected because desktop uses a sidebar layout where recommendations are always visible regardless of comment section placement.
- **Mechanism is clear:** The scroll funnel data shows exactly where behavior changed -- more users stop at comments, fewer scroll to recommendations. This is not correlation; it is a direct UX causation chain.
- **Content quality ruled out:** The pattern is uniform across all content types and geographies, which would not be the case if creator content quality or algorithmic recommendation quality had degraded.
- **Competitor ruled out:** Sessions are flat -- users are still coming to YouTube, they are just doing less watching and more commenting per session.

**Expected impact assessment:** A 50% comment increase is a strong engagement signal, but comments are a small fraction of total time spent. A ~5% watchtime drop on mobile is disproportionately costly because watchtime is YouTube's core monetization metric (ad revenue scales with watchtime, not comments). This is a net negative trade if left unchecked.

---

## 6. Fix and Prevent

**Quick fix (this sprint):**
- Make the comment section collapsible by default, showing only a "View comments (X)" bar below the video. Users who want to comment can tap to expand. Recommendations stay immediately visible below the collapsed bar.
- This preserves the discoverability of comments (users know they are there) while restoring the scroll-to-recommendations flow.

**Investigation (A/B test design):**
- Run a 3-arm test across a random 5% sample of mobile users:
  - **Control:** Current layout (comments above recs, expanded)
  - **Variant A:** Comments collapsed by default, recommendations immediately visible. Tap to expand comments.
  - **Variant B:** Split view -- show top 2 comments inline, then recommendations, then full comment section below. Comments are visible but do not block the recommendation flow.
- **Primary metric:** Watchtime per session
- **Secondary metrics:** Comment rate, next-video click rate, session length, ad impressions per session
- **Guardrail metric:** Comment engagement should not drop more than 20% (we want to keep the gains where possible)
- **Duration:** 2 weeks minimum to capture behavioral adaptation
- **Segmentation:** Analyze by user tenure (new vs. established), content type, and geography to check for heterogeneous effects

**Monitoring:**
- Add a layout-level metric dashboard tracking scroll depth distribution on the video page. Any future layout change should have scroll-to-recommendations rate as a gating metric.
- Set up an alert: if next-video click rate drops more than 3% week-over-week on any platform, flag for review.

**Prevention:**
- For any mobile layout change that reorders core UI elements (comments, recommendations, description), require a pre-ship A/B test with watchtime as a primary metric. No full rollout without 2 weeks of neutral-or-positive watchtime data.
- Document this case as a reference: on mobile, vertical ordering of UI elements is a zero-sum game. Moving one engagement surface up necessarily pushes another down, and the behavioral effects compound over weeks as users form new scroll habits.

---

**Key takeaways:**
- When two metrics move in opposite directions, decompose both to find the shared variable (in this case, user attention within a fixed session)
- Steady decline = structural change, not a bug. Look for UX or product changes that shipped in the right timeframe
- Mobile layout is a zero-sum game for attention. Desktop has sidebars; mobile has a single scroll column. Reordering elements on mobile has outsized behavioral effects
- A 50% increase in a secondary metric does not justify a 5% drop in your core monetization metric. Always weigh the trade-off in terms of what the business actually optimizes for
