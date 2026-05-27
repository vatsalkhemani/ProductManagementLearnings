# Facebook Marketplace: Success Metrics

## 1. Clarify and Understand the Product

Facebook Marketplace is a peer-to-peer commerce platform built into the Facebook app. Buyers browse, search, and message sellers about items listed for sale -- primarily used goods, furniture, vehicles, and rental housing. Sellers create listings with photos, descriptions, and prices. Most transactions happen locally and offline: buyer messages seller, they agree on a price, and they meet in person or arrange delivery. Payments are largely handled outside the platform (cash, Venmo, etc.), which means Facebook cannot directly observe whether a transaction completed.

It is a two-sided marketplace. The core mechanics are: seller lists item > buyer discovers item > buyer messages seller > negotiation > offline transaction.

Key constraint: because payments happen offline, we cannot directly measure "completed transactions." We need proxies.

---

## 2. Company Goal + Product Goal

**Company goal:** Increase Facebook engagement and time spent on the platform. Commerce is one of the strongest daily-use reasons to open Facebook -- people check Marketplace like they check Craigslist, but with the trust layer of real profiles.

**Product goal:** Facilitate successful local transactions between buyers and sellers. Success means buyers find what they want, sellers move their inventory, and both sides have a positive enough experience to come back. Secondary goal: generate revenue through promoted listings and shipping-enabled transactions (where Facebook can take a cut).

---

## 3. Product Stage

**Growth transitioning to Maturity.** Marketplace has massive awareness and adoption (hundreds of millions of monthly users), but it is still growing in transaction depth, seller tooling, and shipping-enabled commerce. In local peer-to-peer, it is approaching maturity. In categories like vehicles, housing, and shipped goods, it is still in growth mode. The strategic priority is deepening transaction success and expanding into categories where Facebook can capture more of the value chain.

---

## 4. User Segmentation

**Buyers -- Bargain hunters:** Price-sensitive users browsing for deals on used goods. They search broadly, compare options, and may message multiple sellers. High volume, lower intent per listing. They drive discovery metrics.

**Buyers -- Intent-driven shoppers:** Users searching for a specific item (a particular couch, a car model, an apartment). Fewer searches, higher conversion per search. They care about search quality and listing accuracy.

**Sellers -- Casual sellers:** Individuals listing a few items they want to get rid of. They care about speed-to-sell and simplicity. Most of the supply base by headcount but lower volume per seller.

**Sellers -- Power sellers:** Small businesses or frequent sellers who list regularly. They care about reach, promotion tools, and buyer quality. They are a small percentage of sellers but generate a disproportionate share of listings and transactions.

Why these matter: buyer segments tell you whether to optimize for browse experience or search quality. Seller segments tell you whether to invest in onboarding simplicity (casual) or advanced tools (power). A healthy marketplace needs all four segments thriving.

---

## 5. User Journey + Funnel Metrics (AARRR)

### Acquisition
Getting users to enter Marketplace for the first time (both sides).

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Buyer Activation Rate | Users who visited Marketplace at least once this month / Facebook MAU | Awareness and entry into the marketplace | You cannot transact if you never visit |
| New Seller Rate | Users who created their first listing this month / Facebook MAU | Willingness to supply the marketplace | Marketplace is only as good as its inventory |

### Activation
Whether first-time users experience enough value to continue.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| First Inquiry Rate (Buyer) | New Marketplace visitors who messaged a seller within 7 days / New Marketplace visitors | Buyer found something worth pursuing | Visiting without messaging means listings did not match intent |
| First Response Rate (Seller) | New sellers who replied to a buyer message within 24 hours / New sellers who received a buyer message | Seller engaged with demand | An unresponsive seller kills the buyer experience and wastes supply |

### Retention
Whether users come back consistently.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Buyer WAU | Unique users who viewed or interacted with a listing this week / Total Marketplace-aware users | Habitual browsing and buying | Demand-side health metric |
| Seller WAU | Unique users who created, edited, or managed a listing this week / Total users who have ever listed | Active supply management | Supply-side health metric |
| Week-4 Buyer Retention | Buyers active in Marketplace during week 4 after first visit / Buyers who first visited 4 weeks ago | Sustained demand beyond novelty | Separates habitual users from one-time browsers |
| Seller Relist Rate | Sellers who created a new listing within 30 days of their previous listing being sold or removed / Sellers with at least 1 completed listing | Sellers returning to supply the marketplace | Healthy seller retention means the supply flywheel is spinning |

### Revenue
Direct and indirect monetization.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Boosted Listing Revenue | Total spend on promoted/boosted listings in a given period / Total active listings | Willingness to pay for visibility | Primary direct revenue stream |
| Shipping Transaction Revenue | Commission collected on shipped transactions / Total shipped transactions | Facebook capturing value on transactions it facilitates end-to-end | This is the path to higher-margin commerce |
| Incremental Facebook DAU from Marketplace | DAU of users whose only Facebook session that day included Marketplace / Total Facebook DAU | Marketplace as a unique reason to open Facebook | Proves strategic value even beyond direct revenue |

### Referral
Organic growth signals.

| Metric | Formula | Behavior | Why it matters |
|--------|---------|----------|----------------|
| Listing Share Rate | Listings shared outside Marketplace (to friends, groups, Messenger) / Total active listings | Organic distribution of supply | Shared listings bring new buyers into the funnel for free |
| Seller Referral Rate | New sellers who listed within 7 days of receiving a shared listing / Total shared listings | Seeing others sell inspires new supply | Word-of-mouth is the cheapest way to grow the seller base |

---

## 6. North Star Metric

**Estimated successful transactions per week**

Formula: Count of unique buyer-seller pairs where 6+ messages were exchanged OR the listing was marked as "Sold" in the past 7 days.

Why this is the NSM: The entire point of Marketplace is to help people buy and sell things. Since most payments happen offline, we cannot directly observe completed transactions. But 6+ messages between a buyer and seller is a strong proxy -- it means they discussed the item, likely negotiated, and probably arranged a meetup. Combined with "marked as Sold," this captures the closest measurable signal to a real transaction. If this number grows, both sides of the marketplace are getting value.

Why 6+ messages: fewer than 6 messages usually means the conversation stalled (price disagreement, item already sold, no-show). Six or more messages typically indicate logistical coordination -- agreeing on price, time, and location -- which strongly correlates with a transaction happening.

---

## 7. Supporting Metrics

These are the levers that drive the North Star. Each one is distinct and actionable.

| Metric | Formula | What it captures | Causal link to NSM |
|--------|---------|------------------|--------------------|
| Listing-to-Inquiry Rate | Listings that received at least 1 buyer message / Total active listings | Whether supply is generating demand | Listings nobody messages will never become transactions |
| Buyer Message-to-Reply Rate | Seller replies within 24 hours / Total buyer inquiry messages | Seller responsiveness | Slow or absent replies kill transactions before they start |
| Search-to-Click Rate | Listing clicks / Marketplace searches | Relevance of search results and browse quality | If buyers cannot find what they want, they never message |
| Avg. Time-to-Transaction | Median days from listing creation to listing marked as "Sold" or 6+ message threshold | Marketplace velocity | Faster transactions mean more throughput and more seller relists |
| Purchase Distribution (Gini Coefficient) | 1 minus the Gini coefficient of transactions per seller | How evenly transactions are distributed across sellers | If transactions concentrate in a few power sellers, casual sellers churn and supply diversity collapses |

---

## 8. Guardrail Metrics

These must not degrade as we push for more transactions.

| Metric | Formula | What it guards against |
|--------|---------|----------------------|
| Scam / Fraud Report Rate | Listings or sellers reported for fraud, misrepresentation, or scams / Total active listings | Growth in transactions masking an increase in bad actors |
| Listing Removal Rate | Listings removed by moderation (policy violations) / Total new listings created | Low-quality or prohibited items flooding the marketplace |
| Boosted Listing Organic Displacement | Organic listing click-through rate in categories with high boosted listing density vs. categories with low density | Promoted listings crowding out organic sellers, hurting casual seller experience |
| Buyer No-Response Rate | Buyer inquiries where seller never replied / Total buyer inquiry messages | Seller-side friction destroying buyer trust and demand |
| Message Spam Rate | Buyer messages flagged as spam or automated / Total buyer messages sent | Bots or low-quality buyers wasting seller time |
| Geo Coverage | Markets with fewer than X active listings per 10,000 population / Total markets | Dense metro areas looking healthy while rural/suburban areas are barren |

---

## 9. Wrap-Up

**North Star:** Estimated successful transactions per week (6+ messages exchanged or listing marked "Sold") -- the closest proxy to "a buyer got what they wanted and a seller moved their item."

**Supporting metrics:** Listing-to-Inquiry Rate, Buyer Message-to-Reply Rate, Search-to-Click Rate, Time-to-Transaction, and Purchase Distribution -- five distinct levers that a PM can directly influence to drive more completed transactions.

**Guardrails:** Scam/Fraud Report Rate, Listing Removal Rate, Boosted Listing Organic Displacement, Buyer No-Response Rate, Message Spam Rate, and Geo Coverage -- ensuring transaction growth does not come at the cost of trust, quality, seller fairness, or geographic equity.

**Tie back to goal:** Marketplace exists to make Facebook the place people go to buy and sell locally. Every successful transaction is a reason to come back, tell a friend, and list the next item. Growing estimated transactions per week means the flywheel is spinning -- more buyers attract more sellers, more sellers attract more buyers -- and Facebook captures daily engagement that no other social platform offers.
