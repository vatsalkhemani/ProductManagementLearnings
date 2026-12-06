# Guesstimate: Time Spent at Stop Lights Per Year

How long do people spend at stop lights per year?

---

## 1. Clarifying Questions

- **Geography:** US only.
- **Who counts:** Licensed drivers who actively drive, not total population.
- **Time period:** Annual, pre-COVID (normal commuting patterns).
- **Definition:** Time physically stopped at red lights, not time approaching/decelerating. Includes traffic signals at intersections, not stop signs.
- **Output:** Both per-driver average and national aggregate.

---

## 2. Approach

**Bottom-up by driver segment.** Different types of drivers encounter very different amounts of red-light time. I will segment into commuters, professional drivers, and leisure-only drivers, estimate per-segment, then aggregate.

---

## 3. Top-Line Equation

**Total time at stop lights = SUM across segments of (Number of drivers x Days driven per year x Minutes at lights per day)**

**Per-driver average = Total time / Total drivers**

---

## 4. Estimation Tree

### Total US Drivers

- ~210M licensed drivers who actively drive (out of ~230M total licensed)

### Segment A: Daily Commuters (~130M drivers)

| Component | Estimate | Logic |
|---|---|---|
| Days driven per year | ~250 | 5 days/week x 50 weeks |
| Stop lights per trip (round-trip commute) | ~15 | Average commute is ~25 min each way. In suburban/urban mix, you hit a light roughly every 2-3 minutes. Round-trip: ~15 lights. |
| Average wait per red light | ~45 seconds | Some you catch green, some are full 90-second cycles. ~45 sec average wait. |
| Minutes at lights per day | ~11 min | 15 lights x 45 sec = 675 sec = ~11 min |

Note: My original estimate of 20 min/day felt high. 11 minutes is more realistic -- it means roughly 20% of a 50-minute round-trip commute is spent at red lights, which tracks with urban driving studies.

- **Annual per commuter:** 250 x 11 min = 2,750 min = **~46 hours/year**

### Segment B: Professional Drivers (~5M drivers)

| Component | Estimate | Logic |
|---|---|---|
| Days driven per year | ~300 | Truckers, delivery drivers, rideshare -- work more days |
| Minutes at lights per day | ~25 min | Much more time on road (8-10 hrs/day). Truckers on highways hit fewer lights, but delivery/rideshare drivers in cities hit many. Blended: ~25 min. |

- **Annual per professional:** 300 x 25 min = 7,500 min = **~125 hours/year**

### Segment C: Leisure/Occasional Drivers (~75M drivers)

| Component | Estimate | Logic |
|---|---|---|
| Days driven per year | ~100 | Weekenders, retirees, stay-at-home parents running errands |
| Minutes at lights per day | ~8 min | Shorter trips, fewer lights per outing |

- **Annual per leisure driver:** 100 x 8 min = 800 min = **~13 hours/year**

---

## 5. Calculate

| Segment | Drivers | Hours/year each | Total hours |
|---|---|---|---|
| Commuters | 130M | 46 | 5.98B |
| Professional | 5M | 125 | 0.63B |
| Leisure | 75M | 13 | 0.98B |
| **Total** | **210M** | -- | **~7.6B hours** |

**Per-driver average:** 7.6B / 210M = **~36 hours/year**

---

## 6. Sanity Check

- **Per commuter:** 46 hours/year = roughly 55 minutes/week. That is about 11 minutes per workday -- less than a quarter of a typical 50-minute round-trip commute. Feels right for a suburban/urban mix.
- **Per driver overall:** 36 hours/year = about 40 minutes/week across all driver types. Various sources cite 20-60 hours/year depending on methodology and how "stop light time" is defined. 36 hours sits comfortably in that range.
- **National aggregate:** 7.6B hours is a big number, but with 210M drivers each spending ~36 hours, the math checks out. For context, Americans spend roughly 70B hours driving per year total, so ~10% of driving time at red lights seems plausible.
- **Urban vs. rural gap:** This is the biggest source of variance. A New York City commuter might spend 20+ minutes/day at lights; a rural commuter might spend 2 minutes. My blended estimate smooths this out, but an urban/rural split would sharpen it.
- **Confidence:** Medium. The per-commuter math is grounded, but the leisure segment is rough, and the urban/rural mix matters a lot. I would put the true answer somewhere between 25-50 hours/year per driver.

**Final answer: ~36 hours/year per driver, ~7.6 billion hours nationally**
