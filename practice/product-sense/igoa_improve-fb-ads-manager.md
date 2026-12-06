# Product Sense (Improvement): Improve Facebook Ads Manager for Small Businesses

*Source: IGotAnOffer (Blog)*

## Question
How would you improve Facebook Ads Manager?

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Prioritize > Metrics > Risks

---

## Clarify

Facebook Ads Manager is the primary tool for creating, managing, and analyzing ad campaigns on Facebook and Instagram. It serves a wide range of advertisers from individuals to enterprises.

- Are we improving for all users or a specific segment?
- What is the business objective -- increase revenue, increase adoption, reduce churn?
- Any platform constraints (mobile, desktop, both)?

**Interviewer says**: Focus on increasing the activation rate (getting more advertisers to create their first campaign). Desktop focus.

---

## Mission and Goal

**Meta's mission**: Give people the power to build community and bring the world closer together.

**Ads Manager's role**: Enable businesses of all sizes to reach their target audiences. Ads are Meta's primary revenue engine (~97% of revenue).

**Product goal**: Increase the activation rate -- get more signed-up advertisers to create and publish their first ad campaign.

---

## User Segments

Three main advertiser types:
- **Small businesses** (1-50 employees): Local shops, freelancers, early-stage startups. Limited marketing budget and no dedicated ads team.
- **Medium businesses**: Have a marketing person but not a dedicated paid ads specialist.
- **Large enterprises/agencies**: Professional media buyers with deep expertise.

**Pick: Small businesses.** They represent the largest pool of potential new advertisers, have the lowest activation rate (the tool is too complex for them), and represent massive untapped revenue for Meta.

---

## Pain Points

Walking through the small business advertiser journey:

1. **Discovery**: Small business owner hears about Facebook Ads but does not know where to start
2. **Onboarding**: Opens Ads Manager and is immediately overwhelmed by the complexity -- campaign objectives, ad sets, targeting options, bidding strategies, placements
3. **Technical setup**: Cannot install the Facebook Pixel on their website (requires code) -- this means they cannot track conversions, which makes ads less effective and harder to justify
4. **Campaign creation**: Too many options, too much jargon. Does not know what "reach" vs "engagement" vs "conversions" means as an objective.
5. **Optimization**: After launching, does not know how to interpret results or improve performance.

**Prioritize problems 2 and 3.** These are the biggest activation blockers. Problem 2 (overwhelming complexity) stops users from even starting. Problem 3 (Pixel installation) prevents them from measuring success, which kills long-term retention.

---

## Solutions

### For Problem 2: Ads Manager is too complex for small businesses

| Solution | Simplicity (1-3) | Value (1-3) | Total |
|---|---|---|---|
| Custom onboarding to guide first simple ad creation | 2 | 2 | 4 |
| Ad campaign "templates" as starting points | 2 | 2 | 4 |
| **Simpler separate Ads Manager** with fewer controls | 1 | 3 | **4** |

**Pick: Simpler separate Ads Manager.** Despite higher implementation cost, this is the only solution that truly solves the problem. The full Ads Manager has hundreds of options that small businesses will never use. A stripped-down version removes the intimidation factor entirely.

**Trade-off**: Users who succeed on the simple version may eventually need the full version. This creates a second onboarding hurdle. Design a clear upgrade path.

### For Problem 3: Cannot install Facebook Pixel

| Solution | Simplicity (1-3) | Value (1-3) | Total |
|---|---|---|---|
| **Integrate with website builders** (WordPress, Shopify) for one-click Pixel install | 1 | 3 | **4** |
| List of approved developer partners who install it for a fee | 1 | 2 | 3 |
| **Step-by-step tutorial** for DIY installation | 3 | 2 | **5** |

**Pick both: Integration + Tutorial.** The integration handles the majority of small business websites (Shopify, WordPress, Wix cover most). The tutorial covers edge cases and empowers savvier users. Together they address the full spectrum.

---

## Recommendation

Three features to increase small business activation:

1. **Simplified Ads Manager** -- a separate, stripped-down interface with only the controls small businesses need (objective, audience, budget, creative). No jargon, no advanced options.
2. **Website builder integrations** -- one-click Facebook Pixel installation for Shopify, WordPress, Wix, Squarespace users
3. **Step-by-step Pixel tutorial** -- for users on custom or unsupported platforms

---

## Success Metrics

**North Star**: Activation rate = Small business accounts that publish their first ad / Total small business accounts signed up

**Supporting metrics**:
- Time-to-first-ad (from account creation to first published campaign)
- Simplified Ads Manager adoption rate
- Pixel installation rate (via integration vs. tutorial)
- First-campaign performance (CTR, conversion rate) -- if early campaigns perform well, advertisers stick around

**Guardrails**:
- Upgrade rate from simplified to full Ads Manager (healthy if growing)
- Ad quality score for simplified-created campaigns (ensure quality does not drop)
- Support ticket volume from small businesses
