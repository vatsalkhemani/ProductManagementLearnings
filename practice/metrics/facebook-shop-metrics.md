# Facebook Shop: Define Goals and Metrics

## 1. Clarify and Understand the Product

Facebook Shop is a B2C storefront embedded inside Facebook. Brands and SMBs set up a shop on their Facebook Page, list products with images and prices, and buyers browse, discover, and click to purchase -- either through Facebook's native checkout or by redirecting to the brand's own website.

Key distinction: **FB Shop is B2C** (brands sell to users). **Facebook Marketplace is C2C** (users sell to users). Shop is a curated retail experience; Marketplace is a classifieds board. They coexist but serve different jobs.

This is a two-sided platform: sellers (brands/SMBs) and buyers (Facebook users). Facebook itself is the third party -- it provides discovery, trust, and infrastructure.

---

## 2. Company Goal + Product Goal

**Company goal**: Facebook (Meta) wants to increase revenue and time spent on the platform. Commerce is a new revenue vector beyond advertising, and shopping keeps users inside the Facebook ecosystem longer.

**Product goal**: Make Facebook a destination for product discovery and purchase. If people browse and buy on Facebook, that creates new ad inventory (shopping ads), new data signals for ad targeting, and a reason for brands to invest more in Facebook Pages -- which reinforces the core ads business.

---

## 3. Product Stage

**Growth.** Facebook Shop launched in 2020 and is still expanding its seller base and buyer adoption. The priority is acquisition and engagement, not monetization. Facebook needs to prove that shops drive real transactions before it can charge fees or build premium seller tools.

| Stage | Primary focus |
|---|---|
| Introduction / Launch | Activation, early retention, PMF signals |
| **Growth (current)** | **Acquisition, engagement, conversion** |
| Maturity | Retention, monetization, efficiency |
| Decline / Renewal | Churn prevention, reactivation, pivot |

At this stage, the right tradeoff is volume over margin. Get more shops live, get more buyers browsing, prove the flywheel works.

---

## 4. User Segmentation

**Sellers:**
- **SMBs (long tail)** -- small businesses with <50 products, no dedicated e-commerce team. They need the setup to be dead simple. This is the volume play.
- **Mid-market brands** -- established brands with 50-500 products and an existing website. They use FB Shop as an additional channel. They care about traffic and attribution.
- **Enterprise / D2C brands** -- large brands using Facebook as a discovery layer. They almost always redirect to their own checkout. They care about reach and conversion quality.

**Buyers:**
- **Intentional shoppers** -- users who navigate to a Shop or search for a product. Higher purchase intent, smaller segment.
- **Discovery shoppers** -- users who encounter products through feed, ads, or friends' activity. Lower intent per impression, but much larger volume. This is where FB's distribution advantage matters.
- **Window shoppers** -- users who browse but rarely buy. They still generate engagement signals that improve recommendations.

Segmentation matters because the metrics that define "success" differ. For SMB sellers, activation means listing their first product. For enterprise sellers, activation means driving measurable traffic. For discovery shoppers, the funnel starts in the feed, not the shop page.

---

## 5. User Journey + Funnel Metrics

This is a two-sided marketplace, so I will map funnels for both sellers and buyers.

### Seller Funnel (AARRR)

| Stage | Metric | Formula |
|---|---|---|
| **Acquisition** | New shop applications per week | Count of unique sellers who submit a shop application in a 7-day period |
| **Acquisition** | Shop approval rate | Approved shops / Total shop applications |
| **Activation** | Sellers with 1+ product listed within 7 days | Sellers who list at least 1 product within 7 days of approval / Total approved sellers |
| **Activation** | Time to first listing | Median hours from shop approval to first product listed |
| **Retention** | 30-day active seller rate | Sellers with at least 1 catalog update or order in the last 30 days / Total approved sellers |
| **Retention** | 60-day seller retention | Sellers active in both Month 1 and Month 2 / Sellers active in Month 1 |
| **Revenue** | GMV listed per active seller | Total GMV of listed products / Number of active sellers |
| **Revenue** | Items sold per active seller per week | Total items sold / (Number of active sellers * Number of weeks) |
| **Referral** | Seller-to-seller referral rate | New sellers who cite an existing seller as referral source / Total new sellers |

### Buyer Funnel (AARRR)

| Stage | Metric | Formula |
|---|---|---|
| **Acquisition** | Weekly unique shop visitors | Count of unique users who view any Shop page in a 7-day period |
| **Acquisition** | Shop discovery rate from feed | Users who visit a Shop via feed/ad impression / Total users who saw a Shop-related post in feed |
| **Activation** | Product view rate | Users who view at least 1 product detail page / Total Shop visitors |
| **Activation** | First purchase intent click rate | Users who click "Buy" or "Checkout" for the first time / Total users who viewed a product |
| **Retention** | Repeat shop visitor rate (30 days) | Users who visit a Shop on 2+ distinct days in 30 days / Users who visited a Shop at least once |
| **Retention** | Repeat purchase intent rate | Users with 2+ purchase intent clicks in 30 days / Users with at least 1 purchase intent click |
| **Revenue** | Purchase intent clicks per buyer per week | Total purchase intent clicks / (Number of buyers with at least 1 click * Number of weeks) |
| **Revenue** | GMV per purchase intent click | Total GMV of clicked products / Total purchase intent clicks |
| **Referral** | Shop share rate | Users who share a Shop or product link / Total Shop visitors |

---

## 6. North Star Metric

**Number of purchase intent clicks per week.**

Formula: Count of unique "Buy Now" / "Checkout" / "View on Website" button clicks across all shops in a 7-day period.

Why this and not completed purchases: many shops redirect buyers to an external website for checkout. Facebook cannot track the final conversion once the user leaves. Purchase intent click is the last reliable signal Facebook owns -- it captures the moment a buyer decides to act on a product, regardless of where checkout happens.

Why this captures value:
- For buyers, it reflects genuine product interest leading to action
- For sellers, it measures the traffic and intent that FB drives to their business
- For Facebook, it quantifies the commercial value the platform creates
- It is upstream enough to be actionable (improve discovery, product pages, recommendations) and downstream enough to reflect real purchase behavior (not just browsing)

---

## 7. Supporting Metrics

These are the levers teams actually pull day-to-day to drive the North Star.

1. **Active shops with 10+ products listed**
   - Formula: Count of shops with 10+ products that had at least 1 catalog update in the last 30 days / Total approved shops
   - Why: A shop with a full catalog drives more browsing and purchase intent than a shop with 2 items. Supply quality directly drives buyer engagement.

2. **Product detail page views per shop visitor**
   - Formula: Total product detail page views / Total unique shop visitors in the period
   - Why: This captures discovery depth. More product views per visitor means the recommendation and browsing experience is working, which directly feeds purchase intent clicks.

3. **Feed-to-shop conversion rate**
   - Formula: Users who visit a Shop page after seeing a Shop-related post in feed / Total users who saw a Shop-related post in feed
   - Why: Most buyer acquisition happens through the feed, not direct navigation. This metric tells you whether Facebook's distribution engine is effectively surfacing shops to interested buyers.

4. **Buyer 7-day return rate**
   - Formula: Buyers who return to any Shop within 7 days of their first visit / Total first-time shop visitors in the cohort
   - Why: Repeat visits signal that buyers found value. Without retention, purchase intent clicks are a one-time spike, not a sustainable flywheel.

5. **Seller activation rate (first sale within 14 days)**
   - Formula: New sellers who receive at least 1 purchase intent click within 14 days of listing / Total new sellers who listed at least 1 product
   - Why: If a seller lists products and gets zero traction, they churn. Early demand validation is the strongest predictor of seller retention.

---

## 8. Guardrail Metrics

These should not degrade as we optimize for purchase intent clicks.

| Guardrail | Formula | Why it matters |
|---|---|---|
| **Listings taken down rate** | Products removed for policy violation / Total products listed in the period | Quality floor. If we grow shops by lowering the bar, buyer trust erodes. |
| **Buyer complaint rate** | Complaints + disputes filed / Total purchase intent clicks | Captures post-click friction -- misleading listings, broken redirects, scam shops. |
| **Shop churn rate (90 days)** | Sellers with zero activity in the last 90 days / Total sellers who were active 90 days ago | If sellers set up shops and abandon them, the catalog goes stale and buyers stop trusting the platform. |
| **Newsfeed engagement impact** | Feed engagement rate (likes, comments, shares per impression) on sessions with Shop content vs sessions without | Shop content in the feed must not cannibalize core social engagement. If users see too many product posts and engage less with friends' content, the core product suffers. |
| **Marketplace cannibalization** | Marketplace weekly active users (current period) / Marketplace weekly active users (baseline period), segmented by overlapping categories | Shops should grow the commerce pie, not just pull buyers away from Marketplace. Track categories where both products compete. |
| **Ad revenue per user impact** | Ad revenue per user in cohorts exposed to Shop content vs control cohort | Shops should complement ads, not replace ad clicks with organic shop clicks that generate less revenue. |

---

## 9. Wrap-Up

North Star is **purchase intent clicks per week** -- the last reliable signal Facebook owns before the buyer leaves the platform. Supporting metrics focus on supply quality (active shops with full catalogs), discovery effectiveness (feed-to-shop conversion, product views per visitor), buyer retention (7-day return rate), and seller activation (first sale within 14 days). Guardrails protect listing quality, buyer trust, seller retention, and ensure shops don't cannibalize feed engagement, Marketplace, or ad revenue.

The key tradeoff at this stage: **volume vs quality**. Growth demands more shops and more buyers, but without a quality floor -- listings taken down, complaints, stale catalogs -- buyer trust collapses and the flywheel never starts. Optimize for volume with a hard floor on quality.
