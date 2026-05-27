# Guesstimate: How Many Uber Rides Happen Per Day in NYC?

*Common ride-sharing estimation question*

## Question
How many Uber rides happen per day in New York City?

## Structure
Clarify > Approach > Top-Line Equation > Estimation Tree > Calculate > Sanity Check

---

## Clarify

- NYC proper (5 boroughs) or including the greater metro (NJ suburbs, Westchester)? **5 boroughs.**
- Just UberX or all Uber products (Uber Black, Uber Pool, Uber Eats)? **Just rides, all ride types (X, Black, Pool, XL). Not Eats.**
- A typical weekday or including weekends? **Average across the week.**

---

## Approach

**Top-down from population**: Estimate what fraction of NYC's population uses Uber on any given day and how many rides they take.

---

## Top-Line Equation

Uber rides/day = NYC population x % who use ride-hailing on any given day x Rides per user per day x Uber's market share

---

## Estimation Tree

### NYC population
- ~8.3 million residents
- Plus daily commuters/tourists. ~1.5 million commuters enter Manhattan daily. ~60 million tourists per year = ~165,000 on any given day
- **Effective daily population: ~10 million**

### What % use ride-hailing on any given day?
Not everyone rides every day. Segment:

| Segment | Population | % using ride-hail today | Riders |
|---|---|---|---|
| **Daily commuters who ride-hail** | ~500K (subset of workers who use it regularly) | 40% on any given day | 200,000 |
| **Occasional users** (going out, errands, airport) | ~2 million | 5% on any given day | 100,000 |
| **Tourists** | ~165,000 | 20% | 33,000 |
| **Late-night / bar crowd** (weekends averaged in) | ~300,000 potential | 10% averaged across week | 30,000 |

**Total daily ride-hail users: ~363,000**

### Rides per user per day
- Most users take 1 ride (one-way trip). Some take 2 (round trip).
- Average: **~1.5 rides per user per day**

### Total ride-hail rides
- 363,000 x 1.5 = **~545,000 ride-hail rides per day** (all platforms)

### Uber's market share in NYC
- NYC is competitive: Uber, Lyft, and traditional yellow/green cabs
- Yellow cabs still strong in Manhattan (hail on street)
- Uber has ~60-65% of the app-based ride-hail market in most US cities
- But in NYC, include cabs as competition: Uber probably has ~35-40% of ALL for-hire rides
- **Use 55% of app-based rides** (excluding traditional cabs)
- App-based rides are maybe 65% of all for-hire rides (cabs are 35%)
- App-based rides: 545,000 x 0.65 = ~354,000
- **Uber rides: 354,000 x 0.55 = ~195,000**

---

## Calculate

**~190,000-200,000 Uber rides per day in NYC**

---

## Sanity Check

### Driver check
- If there are ~80,000 active Uber drivers in NYC (a known approximate number)
- ~60% are active on any given day = 48,000 drivers
- Each driver completes ~4 rides in a day (some drive full-time and do 10+, many part-timers do 2-3)
- 48,000 x 4 = 192,000 rides. **Matches.**

### Revenue check
- Average Uber ride in NYC: ~$25 (short Manhattan rides are $15, airport runs are $50+)
- 195,000 x $25 = ~$4.9M/day in NYC gross bookings
- ~$1.8B/year for NYC alone
- Uber's total US gross bookings are ~$40-50B. NYC being ~4% of that feels right for one city (NYC is the biggest market but the US is huge).

### Known data
- NYC TLC reports ~400,000-500,000 total for-hire vehicle (FHV) trips per day. Our estimate of ~200,000 Uber rides is ~40-45% of that, which aligns with Uber's market share. **Checks out.**

---

## Key Takeaway

Segmenting users (commuters, occasional, tourists, nightlife) is much more accurate than applying a single percentage to the whole population. The sanity check from the driver side is a powerful cross-check -- if you can validate demand from both the rider and driver perspectives and they converge, your estimate is robust.
