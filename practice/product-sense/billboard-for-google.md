# Google PM for the Billboard Industry

## 1. Clarifying Questions

- **What is the scope?** Is Google entering billboard advertising as a new vertical within Google Ads, or building a standalone product? I will assume integrating into the existing Google Ads ecosystem -- that is the strongest distribution play.
- **Digital or all billboards?** Digital billboards (programmable, time-slotted) are the natural fit for Google's auction model. Static billboards are harder to automate. I will focus on digital first.
- **Geography?** US first. The US outdoor advertising market is $30B+ and has high digital billboard adoption.
- **Revenue model?** Commission on bookings (marketplace take rate) vs SaaS fee? I will assume commission -- aligns with Google's ad business model.

---

## 2. Mission and Goal

Google's mission is to organize the world's information and make it universally accessible. Outdoor advertising is a $30B+ market that is still largely analog: phone calls, manual scheduling, opaque pricing. Google can bring the same data-driven, auction-based model that transformed digital advertising to the physical world.

Goal: build a two-sided marketplace connecting billboard providers (supply) with advertisers (demand), integrated into Google Ads.

---

## 3. User Segments

This is a two-sided marketplace. Both sides matter.

**Supply side -- Billboard Providers:**

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| Large operators (Clear Channel, Lamar) | Own thousands of locations, have some digital infrastructure | High value but hard to sign -- they have their own sales teams |
| **Mid-size regional operators** | 50-500 locations, limited tech, rely on manual sales | **Chosen: most underserved, most to gain from a platform, easier to onboard** |
| Small/independent owners | 1-10 boards, no digital tools | Long tail. Valuable later but too fragmented for launch |

**Demand side -- Advertisers:**

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| **SMBs already using Google Ads** | Know the platform, want local reach, budget-constrained | **Chosen: lowest friction (already in Google Ads), largest volume, biggest unlock for Google** |
| Enterprise / agency buyers | Large budgets, buy outdoor at scale | Already have agency relationships. Harder to displace. |
| Local businesses (no Google Ads today) | Restaurants, dealerships, events | New to digital advertising. Higher onboarding cost. |

**Focus:** Mid-size billboard providers (supply) + SMB advertisers already on Google Ads (demand).

---

## 4. Pain Points

| Pain Point | Side | Journey Stage |
|-----------|------|---------------|
| **Idle inventory with no way to fill it** | Supply | Manage inventory -- gaps between bookings lose money, no marketplace to list availability |
| **No data on billboard performance** | Demand | Evaluate -- advertisers cannot compare billboards by audience, traffic, or ROI. Buying is gut-feel. |
| **Pricing is a black box** | Both | Transact -- no transparent market price. Every deal is a manual negotiation. |
| Manual scheduling for every booking | Both | Transact -- phone calls, emails, PDFs. No self-service. |
| No campaign-level management | Demand | Use -- cannot book multiple billboards as a coordinated campaign with unified reporting |

---

## 5. Prioritize Pain Points

**Pricing opacity** and **idle inventory** are the core blockers. Providers lose revenue on empty slots. Advertisers cannot buy confidently without transparent pricing. Solve these two and the marketplace unlocks -- everything else (campaign management, performance data) layers on top.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Billboard Ads inside Google Ads** | Add "Outdoor" as a channel in Google Ads. Advertisers search by geography, traffic, demographics. Auction-based bidding. Book and pay in the same interface they already use. | Requires provider onboarding to populate inventory. Chicken-and-egg. |
| 2 | **Standalone billboard marketplace** | Separate platform (like a "Zillow for billboards"). Both sides register and transact. | Loses the Google Ads distribution advantage. Higher acquisition cost on both sides. |
| 3 | **Provider SaaS tool only** | Build inventory management and pricing optimization for providers. No demand-side marketplace. Monetize via SaaS subscription. | Does not solve the core problem (connecting supply to demand). Smaller market. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | -- | **Billboard Ads inside Google Ads (winner)** |
| **Low Impact** | Provider SaaS tool (useful but does not create a marketplace) | Standalone marketplace (no distribution advantage) |

**Picking Google Ads integration.** Millions of advertisers already use Google Ads. Adding billboards as a channel means zero new acquisition cost on the demand side. Providers get instant access to the world's largest advertiser base. This is the moat -- no standalone billboard marketplace can match this distribution.

Higher complexity, but Google has the ad infrastructure, the data (Maps traffic, demographic overlays), and the advertiser base. This is a build where Google has an unfair advantage.

---

## 8. Product Design

### For Advertisers (inside Google Ads)

- **Billboard locator:** Search by geography, radius, traffic patterns, demographics. "Show me digital billboards within 5 miles of I-95 exits in NJ."
- **Audience data overlay:** Foot and vehicle traffic per location, demographic breakdown, time-of-day patterns. Powered by Google Maps data.
- **Auction-based bidding:** ML-driven bid recommendations. "This billboard averages $X/week. Current bids at $Y." Transparent pricing.
- **Campaign management:** Book multiple billboards as a campaign. Set budgets, schedules, targeting. Unified reporting alongside digital ad campaigns.

### For Providers (self-service dashboard)

- **Registration:** List billboard locations with photos, dimensions, traffic data. Upload availability calendar.
- **Inventory management:** Dashboard showing bookings, gaps, revenue. "You have 3 open weeks in Q4 -- here are suggested pricing strategies."
- **Auto-fill for idle inventory:** Opt in to let the platform auto-price and sell empty slots at a discount.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Billboard utilization rate (North Star)** | Days booked per billboard per month / Total available days | Whether the marketplace is delivering value to both sides |
| Provider onboarding rate | New providers registered per month | Supply growth |
| Advertiser adoption rate | Advertisers who run at least 1 billboard campaign / Total Google Ads advertisers shown the option | Demand-side traction |
| Bid-to-book conversion | Bookings completed / Bids placed | Marketplace friction |
| Revenue per billboard (take rate) | Platform commission earned / Total billboard bookings value | Unit economics |
| **Guardrails** | Advertiser churn (billboard-specific), provider satisfaction (NPS), time-to-first-booking for new providers | Marketplace health |

---

## 10. Risks and Launch Approach

**Risks:**
- **Cold start:** No providers means nothing to sell. No advertisers means providers leave. Mitigate: supply-first strategy with free listings and commission-only model.
- **Large operator resistance:** Clear Channel and Lamar have their own sales teams and may refuse to list. Mitigate: start with mid-size operators who lack sales infrastructure. Large operators join once the marketplace has liquidity.
- **Measurement challenge:** Billboard impressions are estimated, not clickable. Advertisers used to digital precision may be disappointed. Mitigate: use Google Maps traffic data for credible impression estimates. Be transparent about measurement limitations.

**Launch approach:**
- **Supply first:** Sign up mid-size providers in one high-density city (Los Angeles or Miami). Free listing, commission on bookings only. Target 500+ digital billboard locations.
- **Demand seeded from Google Ads:** Surface "Outdoor Advertising" as a beta channel to SMB advertisers already running local campaigns in the pilot city. Zero acquisition cost.
- **Prove unit economics:** Run 3-6 months. Target: 60%+ utilization rate on listed billboards, positive ROI for advertisers vs baseline.
- **Expand city by city** once the model works.

---

## Wrap-Up

Google entering billboard advertising by integrating outdoor ads into Google Ads. Two-sided marketplace: mid-size billboard providers (underserved, most to gain) and SMB advertisers (already in Google Ads, lowest friction). Core pain points: pricing opacity and idle inventory. Solution: auction-based billboard buying inside Google Ads, powered by Maps traffic data. North star: billboard utilization rate. Launch supply-first in one city, seed demand from existing Google Ads advertisers.
