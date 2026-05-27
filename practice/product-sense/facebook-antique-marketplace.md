# Design an Antique Marketplace for Facebook

---

## 1. Clarifying Questions

Before jumping in, I want to make sure I scope this right:

1. **Region**: Are we designing for the US market specifically, or is this a global product? I will assume US-first, since Facebook Marketplace is strongest domestically and antique markets vary hugely by region.
2. **Platform**: Is this a standalone experience or built within Facebook Marketplace? I will assume it lives inside Marketplace as a dedicated vertical, similar to how Vehicles already works.
3. **Timeline**: Are we designing a 0-to-1 product, or improving an existing antiques category? I will assume 0-to-1 -- building a dedicated antiques experience from scratch within Marketplace.
4. **Product scope**: Should I consider both buying and selling, or focus on one side? Since antiques are a two-sided marketplace, I will address both but prioritize from one side.
5. **Company context**: Is Facebook primarily trying to drive commerce revenue, or engagement and retention? I will assume the primary goal is engagement-driven commerce -- keeping users in the Facebook ecosystem by giving collectors and sellers a reason to come back daily.

---

## 2. Mission and Goal

**Mission:** Facebook's mission is to give people the power to build community. Antiques are deeply community-driven -- collectors know each other, sellers build reputations, and knowledge is passed down through generations. An antique marketplace is not just commerce, it is community.

**Goal:** Build a trusted antiques vertical within Facebook Marketplace that becomes the go-to destination for collectors and independent sellers, driving weekly active engagement in a high-value commerce category.

---

## 3. User Segments

This is a two-sided marketplace, so I need to think about both buyers and sellers.

### Buyers

| Segment | Description | Size | Underserved? |
|---|---|---|---|
| Collectors | Serious, knowledgeable, willing to pay for quality and authenticity | Medium | High -- no trusted online platform exists |
| Decorators | Looking for unique pieces for homes/offices, care about aesthetics over provenance | Large | Medium -- can use general marketplaces |
| Investors | Antiques as alternative assets, care about provenance and appreciation potential | Small | Medium -- use auction houses |

### Sellers

| Segment | Description | Size | Underserved? |
|---|---|---|---|
| Independent sellers | Individuals with inherited or collected pieces, need help pricing and authenticating | Large | Very high -- no tools, no storefront |
| Antique shops | Established businesses with inventory, already have some online presence | Medium | Medium -- already use eBay, Etsy, 1stDibs |

### Other Stakeholders
- **Subject Matter Experts (SMEs)** -- appraisers, historians, authenticators who could add value to the platform
- **Enablers** -- specialized shipping, insurance, and restoration services

**Chosen pair: Collectors (buy side) + Independent Sellers (sell side).** Collectors are the highest-value buyers and the hardest to retain because trust matters most to them. Independent sellers have the most friction -- no storefront, no authentication tools, no pricing guidance. Solving for this pair creates the most marketplace value and the strongest differentiation.

---

## 4. Pain Points

Let me walk through the user journey for both sides and identify friction at each stage.

### Collector (Buyer) Journey

| Journey Stage | What Happens | Pain Point |
|---|---|---|
| **Discover** | Collector searches for a specific era, style, or category | General marketplace search buries antiques in noise. No era/style/material filters. Hard to find what they are looking for. |
| **Evaluate** | Collector examines the listing and decides whether to trust it | **Authenticity is unknown.** "Is this a real 1920s Art Deco piece or a reproduction?" No certification, no expert validation, no provenance trail. This is the #1 barrier. |
| **Transact** | Collector makes the purchase or places a bid | Fixed pricing does not work for rare items with subjective value. No auction mechanics. |
| **Post-Purchase** | Collector receives the item | Privacy concerns -- do not want to broadcast high-value purchases to social network. Shipping damage risk for fragile items. |

### Independent Seller Journey

| Journey Stage | What Happens | Pain Point |
|---|---|---|
| **List** | Seller creates a listing for a piece they want to sell | No idea how to photograph, describe, or categorize antiques properly. No pricing guidance -- "What is this even worth?" |
| **Attract Buyers** | Seller waits for interest | Listings get lost in general Marketplace. No way to reach serious collectors specifically. |
| **Build Trust** | Buyer asks questions about authenticity | Seller cannot prove authenticity. No certification tools. Burden of proof falls entirely on them. |
| **Close** | Seller completes the transaction | No auction format to let the market set the price for rare items. |

---

## 5. Prioritize Pain Points

| Pain Point | Severity | Frequency | Impact on Marketplace |
|---|---|---|---|
| **Authenticity / Trust** | Critical | Every transaction | If buyers cannot trust listings, the marketplace fails entirely |
| Discovery / Search | High | Every session | Frustrating but solvable with filters |
| Pricing guidance | Medium | Every listing | Helpful but not a dealbreaker |
| Privacy | Medium | High-value transactions | Matters for a subset of purchases |

**Chosen: Authenticity.** This is the single biggest barrier in antique commerce. Both sides feel it -- collectors cannot verify what they are buying, and independent sellers cannot prove what they are selling. If trust is broken, nothing else matters. Discovery and pricing are important but secondary to this foundational problem. No existing platform solves authenticity well for antiques.

---

## 6. Solutions

| # | Solution | How It Works | Potential Issues |
|---|---|---|---|
| 1 | **SME Certification Program** | Verified antique experts (appraisers, historians) can certify items on the platform. Sellers submit photos and details, experts review and issue a digital certificate that displays as a trust badge on the listing. Experts earn fees per certification, creating an expert marketplace within the marketplace. | Cold start problem -- need to recruit enough SMEs. Certification adds time to listing flow. Cost per certification may deter low-value items. |
| 2 | **Crowdsourced Authenticity** | Community members with reputation scores vote and comment on item authenticity. Leverage Facebook Groups -- antique collector communities already exist on the platform. Wisdom of the crowd for mid-value items. | Unreliable for high-value pieces. Vulnerable to manipulation. Not authoritative enough for serious collectors. |
| 3 | **AI-Powered Authenticity Screening** | ML model trained on authentic vs. reproduction antiques analyzes listing photos and flags potential issues. Outputs like "This pattern is consistent with 1920s Art Deco" or "This finish looks modern -- may need expert review." | Not trustworthy enough to stand alone. Training data is limited. False positives could frustrate honest sellers. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Crowdsourced Authenticity | **SME Certification Program** |
| **Low Impact** | -- | AI-Powered Screening |

**Winner: SME Certification Program.** Yes, it is higher complexity than crowdsourcing, but the impact justifies it. Here is why:

- **It creates a two-sided flywheel within a two-sided marketplace.** Experts earn money, sellers get credibility, buyers get confidence. Three stakeholders aligned with compounding value.
- **Facebook is uniquely positioned** to verify expert identities and build professional profiles. No other marketplace can do this as well.
- **It is the strongest differentiator.** eBay has buyer protection but no expert certification. 1stDibs curates sellers but is expensive and exclusive. A certification program is accessible to independent sellers while still earning collector trust.
- **Crowdsourcing supplements but does not replace it.** Community input is great for mid-value items, but serious collectors spending thousands need expert validation. We can layer crowdsourcing on top later.

**MVP feature set to support this:**
1. Marketplace with antique categories -- furniture, art, jewelry, ceramics, etc.
2. Search with era/style/material filters -- collectors search differently than general shoppers
3. SME certification system -- the differentiator (expert profiles, submission flow, trust badges)
4. Bidding/auction functionality -- antiques sell better at auction than fixed price
5. Anonymity options -- let high-value buyers stay private

---

## 8. Success Metrics

| Metric | Formula | What It Captures |
|---|---|---|
| **North Star: Certified Transactions per Week** | Transactions involving at least one SME-certified item / Week | Whether the trust flywheel is working -- are certified listings actually converting? |
| Certification adoption rate | Listings with SME certification / Total antique listings | Seller willingness to invest in certification |
| Buyer repeat purchase rate | Buyers who make 2+ purchases in 90 days / Total buyers who made 1 purchase | Whether trust is high enough to bring collectors back |
| SME utilization rate | Active certifying experts per month / Total registered experts | Whether the expert side of the marketplace is healthy |
| Avg. time to certification | Median hours from certification request to certificate issued | Whether the certification process is fast enough to not block listings |
| Certified vs. uncertified sale price | Avg. sale price of certified items / Avg. sale price of uncertified items | Whether certification is creating real perceived value |
| **Guardrail: Dispute rate** | Transactions with authenticity disputes / Total transactions | Whether certification is actually reducing fraud and disagreements |
| **Guardrail: Seller listing completion rate** | Sellers who complete a listing / Sellers who start one | Whether the certification step is adding too much friction and causing sellers to abandon |
| **Guardrail: General Marketplace cannibalization** | Antique-related listings in general Marketplace before vs. after launch | Whether we are growing the pie or just moving existing activity |

---

## 9. Risks and Launch Approach

### Risks

1. **Cold start on the expert side.** If we do not have enough SMEs at launch, certification wait times will be long and sellers will abandon. **Mitigation:** Pre-recruit 50-100 verified appraisers before launch through partnerships with antique dealer associations and existing Facebook Groups for antique professionals. Offer waived platform fees for the first 6 months.

2. **Certification becomes a bottleneck.** If every listing needs certification to get traction, the process could slow down the marketplace. **Mitigation:** Make certification optional but highly visible -- certified items get a trust badge, priority placement in search, and access to auction features. This creates pull rather than mandating it. Use AI screening as a lightweight first pass to flag items that most need expert review.

### Launch Approach

**Phased rollout:**
- **Phase 1 (Beta):** Launch in 3 metro areas with strong antique markets (e.g., New York, Los Angeles, Chicago). Invite-only for SMEs, open for sellers and buyers. Validate certification flow, measure adoption and conversion.
- **Phase 2 (Expansion):** If certification adoption > 20% and certified items convert at 1.5x+ uncertified, expand to top 20 US markets. Add crowdsourced authenticity as a supplement for uncertified items.
- **Phase 3 (Scale):** National rollout. Introduce AI screening to triage certification requests and reduce expert workload. Add enabler integrations (specialized shipping, insurance).

A/B test certified vs. uncertified listing placement during Phase 1 to measure whether trust badges meaningfully lift conversion rates.

---

## Wrap-Up

The core insight is that antique commerce lives and dies on trust, and no online marketplace has cracked authenticity at scale. By building an SME Certification Program inside Facebook Marketplace, we create a three-way flywheel -- experts earn income, sellers gain credibility, and collectors gain confidence -- that compounds over time. The launch is phased and metrics-driven, starting in strong antique markets with pre-recruited experts, expanding only when the trust signal proves it lifts conversion.
