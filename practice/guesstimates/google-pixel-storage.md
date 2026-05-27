# Guesstimate: Cost of Free Storage for Pixel Buyers

Estimate the cost to Google of offering free unlimited storage to Pixel phone buyers.

---

## 1. Clarifying Questions

- **Scope:** Are we looking at US only or global Pixel sales? I will assume US only, since Pixel has limited international distribution.
- **Time period:** Annual cost, or cumulative? I will estimate annual cost with a note on cumulative storage buildup.
- **Definition:** "Free storage" means unlimited Google Photos/Drive storage bundled with Pixel purchase. I will focus on photos and videos (the main use case).
- **Constraints:** I will assume current-generation pricing and usage patterns, not projecting future growth.

---

## 2. Approach

**Top-down.** Start from US phone buyers, funnel down to Pixel users, then estimate per-user storage cost.

---

## 3. Top-Line Equation

**Annual Cost = Pixel users with free storage x Average cumulative storage per user x Cost per GB per month x 12 months**

---

## 4. Estimation Tree

### A. Pixel Users with Free Storage

| Component | Estimate | Logic |
|---|---|---|
| US population | ~300M | Round number |
| Buy a new phone per year | ~40% = 120M | ~2.5 year upgrade cycle |
| Android share | ~50% = 60M | Roughly even iOS/Android split in US |
| Premium Android buyers | ~50% = 30M | Half of Android buyers go mid-to-high tier |
| Pixel share of premium Android | ~10-15% | Samsung dominates (~60%), then OnePlus, others. Pixel is growing but still niche. 25% would be aggressive -- I will use ~13%, giving ~4M/year. |
| Cumulative active Pixel users with free storage | ~10M | Assuming ~3-year device life, so roughly 3 cohorts of ~3-4M each, with some churn. Round to 10M. |

**Assumption note:** Pixel's actual US market share is in the low single digits overall, but within premium Android it is higher. 10M cumulative users is a reasonable upper bound.

### B. Average Storage Per User Per Year

Segment users by photo-taking behavior:

**High-usage users (~30% of users):**
- Weekdays: 5-10 photos/day
- Weekends: ~50 photos (trips, events)
- Weekly total: ~75 photos, ~375/month, ~4,500/year

**Low-usage users (~70% of users):**
- Weekdays: ~1 photo/day
- Weekends: ~10 photos
- Weekly total: ~15 photos, ~75/month, ~900/year

**Average file size:** ~5 MB per photo (mix of photos and occasional video clips)

**Storage per user per year:**
- High users: 4,500 x 5 MB = 22.5 GB/year
- Low users: 900 x 5 MB = 4.5 GB/year
- Weighted average: (0.3 x 22.5) + (0.7 x 4.5) = 6.75 + 3.15 = ~10 GB/year

**Cumulative storage per user (3-year average device life):** ~30 GB

### C. Cost Per GB to Google

- Consumer cloud plans: ~$10/month for 100 GB = $0.10/GB/month
- Google's internal cost is roughly 1/10th of consumer pricing = ~$0.01/GB/month
- This reflects bulk storage infrastructure at hyperscale -- reasonable for cold/warm storage tiers.

---

## 5. Calculate

- **Annual cost per user:** 30 GB x $0.01/GB/month x 12 months = **$3.60/year**
- **Total annual cost:** 10M users x $3.60/year = **~$36M/year**

---

## 6. Sanity Check

- $36M/year against Google's ~$300B annual revenue is 0.012% -- essentially a rounding error. This makes sense as a customer acquisition cost: if Pixel averages ~$700 per device and Google makes ~30% margin, that is ~$210 profit per device. Spending $3.60/year on storage to drive loyalty and lock-in is extremely cheap.
- Another angle: 30 GB per user is well below the 15 GB free tier Google already offers everyone. The incremental cost of "unlimited" is really just the delta above 15 GB for heavy users, which makes $36M feel like an upper bound if anything.
- **Confidence:** Medium-high. The storage cost math is solid. The biggest uncertainty is the Pixel user count -- if it is closer to 5M, the cost drops to ~$18M. Either way, it is clearly a cheap lever for Google.

**Final answer: ~$36M/year**
