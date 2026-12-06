# Design an elevator system for a skyscraper and estimate how many elevators it needs.

## The answer in one breath

I'd design for the hardest moment, the 8:45am rush, because if the system handles that it handles everything else. For a 60-floor office tower with ~8,000 people, I'd split the building into four zones with express runs to the upper ones and use destination dispatch (you pick your floor in the lobby and get assigned a car), which cuts stops per trip roughly in half. The math says **about 40 passenger cars without destination dispatch, about 30 with it, plus 3 to 4 service cars**. The metric I'd hold the design to is average wait under 30 seconds at the morning peak, while giving up as little rentable floor space to elevator shafts as possible.

---

## 1. Clarifying questions

- **What kind of building?** Office tower, 60 floors. Offices have the sharpest peak (everyone arrives at once). Residential and hotel towers have flatter demand and need fewer cars.
- **Size?** ~25,000 sq ft floor plate, ~1.5M sq ft total, ~80% usable at one person per ~150 sq ft: **~8,000 occupants**, ~135 per floor.
- **New build or retrofit?** New build, so I can choose zoning and shaft layout.
- **What's "good"?** Industry practice for premium offices: average wait under ~30 seconds at peak, and the system can move ~12% of the building's population in the busiest 5 minutes.

---

## 2. Who the elevator serves, and what each needs

| User | What they need | What breaks today |
|---|---|---|
| **Daily occupants** | Short wait, few stops, not packed in | Lobby crush at 8:45; car stops at 9 floors before yours |
| **Visitors** | Know which bank goes to floor 47 | Confusing bank signs, getting in the wrong car |
| **People with disabilities** | Step-free, audio and braille, time to board | Doors closing too fast in a crowded car |
| **Building owner** | Maximum rentable space, low energy and maintenance | Every shaft eats ~75 sq ft on every floor it passes |
| **Fire and operations** | Safe evacuation, freight and moving days | Freight sharing passenger cars at peak |

**The core tension:** occupants want more elevators; the owner wants fewer shafts. The design job is to get the most people moved per shaft.

---

## 3. Design choices

| Choice | How it works | Why |
|---|---|---|
| **Zoning (4 zones of 15 floors)** | Each bank serves only its zone; upper banks run express past the lower floors | Fewer stops per trip, and low-zone shafts end at floor 15, so upper floors get that space back |
| **Destination dispatch** | You tap your floor (or your badge does it at the turnstile) and the screen says "Car C". People going to nearby floors ride together | Cuts stops per trip from ~10 to ~5 and shortens the round trip ~25 to 30% |
| **Double-deck cars or sky lobby** | Two stacked cabins, or a shuttle to a transfer floor | Only worth it above ~70 floors; I'd skip for 60 |
| **Separate service cars** | 2 freight/service cars, one doubling as the firefighter lift | Keeps deliveries and moving days out of the rush |
| **Regenerative drives** | Motors feed power back when a full car goes down | ~20 to 30% energy saving; standard now |

**Pick: zoning plus destination dispatch tied to badge entry.** It's proven, it's mostly software, and it buys back about 10 shafts, which I'll quantify below.

---

## 4. Estimation: how many cars

### Top-line equation

**Cars per zone = peak demand per zone (people per 5 min) / people one car moves in 5 min**, where **people per car per 5 min = (300 seconds / round trip time) × passengers per trip**

### Demand

- Peak: 12% of 8,000 in 5 minutes = **~1,000 people**, so **~250 per zone**.
- Car: rated for ~20, realistically **16 people** per trip.

### Round trip time (no destination dispatch)

Floor height ~4 m. A round trip = load at the lobby + stops + travel up and back.

| Zone | Lobby loading | Stops (~10 × 10 s each) | Travel | Round trip |
|---|---|---|---|---|
| Low (2 to 15) | 25 s | 100 s | 120 m at ~3 m/s ≈ 40 s | **~165 s** |
| Mid-low (16 to 30) | 25 s | 100 s | ~55 s | **~180 s** |
| Mid-high (31 to 45) | 25 s | 100 s | ~70 s (faster express cars) | **~195 s** |
| High (46 to 60) | 25 s | 100 s | ~85 s (express at ~7 m/s) | **~210 s** |

A useful thing to notice: **stops are about half the round trip.** That's why destination dispatch is the lever.

### Calculate

| Zone | People per car per 5 min | Cars needed (250 / that) | Wait interval (round trip / cars) |
|---|---|---|---|
| Low | 300/165 × 16 ≈ 29 | ~9 | ~18 s |
| Mid-low | ≈ 27 | ~10 | ~18 s |
| Mid-high | ≈ 25 | ~10 | ~20 s |
| High | ≈ 23 | ~11 | ~19 s |
| **Total** | | **~40 passenger cars** | All under 30 s |

**With destination dispatch:** ~5 stops per trip instead of ~10 takes ~50 s off each round trip, so each car moves 30 to 45% more people (the low zone gains most). Rerunning the table gives 6, 7, 8 and 9 cars: **~30 passenger cars.** Add **3 to 4 service and freight cars**, so **~34 total**, versus ~44 without it.

---

## 5. Sanity check

- **Real buildings.** The Empire State Building (102 floors) has 73 elevators; One World Trade Center (94 floors) has 71. That's roughly 0.7 per floor. My 60-floor tower at ~44 without destination dispatch is ~0.7 per floor. Right in line. Newer towers with destination dispatch run leaner, which matches my ~34.
- **Wait times.** ~20 second intervals at peak means an average wait around 10 to 15 seconds once you account for arriving mid-interval. Comfortable.
- **Biggest swing assumption:** the 12% peak. Hybrid work makes Monday and Friday light, but Tuesday to Thursday can still hit near-full occupancy, and you design for the worst normal day, not the average one.

---

## 6. What the number means

**The ten shafts are worth real money.** Each shaft is ~75 sq ft per floor. Ten fewer shafts, averaged over the ~30 floors they would have passed through, frees ~22,000 sq ft. At ~$80 per sq ft per year in a prime office market, that's **~$1.8M a year of rent**, every year, for what is mostly a software and kiosk decision. That's how I'd sell destination dispatch to the owner.

---

## 7. Wild card: elevators that move sideways

Ropeless elevators use linear motors (the same idea as maglev trains) instead of cables, so several cabins can share one shaft and even switch shafts horizontally, running in a loop like a vertical subway. thyssenkrupp has tested this concept in a test tower in Germany. The effect is dramatic: 6 to 8 cabins in two shafts instead of one cabin per shaft, which could cut the elevator core by something like half and make 150-floor towers practical without sky lobbies. The catch is it's unproven at scale, and safety certification for a cabin with no cable will take years.

**What I'd ship first from that direction:** predictive dispatch. The building already knows when badges tap in and, with company calendar data, roughly when people will arrive and leave. A model can park empty cars at the lobby at 8:40 and on the busiest floors at 5:55 before the rush starts. It's the same playbook as using machine learning to run data center cooling: no new hardware, just smarter control on the system you already have.

---

## 8. Metrics

| Metric | Formula | Target |
|---|---|---|
| **Average wait at peak (north star)** | Sum of wait times from call to car arrival / number of calls, 8:30 to 9:30am | Under 30 s |
| Time to destination | Lobby call to arriving at floor, averaged | Under 90 s at peak |
| 5-minute handling capacity | People moved in busiest 5 min / building population | At least 12% |
| **Guardrails** | | |
| Core share of floor plate | Shaft and lobby area / gross floor area | As low as possible, ~10% or less on upper floors |
| Uptime | Hours in service / total hours, per car | 99.5%+ |
| Energy per trip | kWh / trips | Down vs a non-regenerative baseline |

---

## Likely follow-ups

- **"What about lunch, when traffic goes both ways?"** Two-way traffic is less intense than the morning up-peak in most offices, so a system sized for 8:45am handles it. Destination dispatch helps more at lunch because it groups mixed directions intelligently.
- **"Why not just make elevators faster?"** Speed only helps the travel portion, which is less than half the round trip. Doors and stops are the bottleneck, and above ~10 m/s passengers' ears start to complain.
- **"What would change for a 120-floor tower?"** Add a sky lobby around floor 60 served by double-deck shuttles, then local zones above it. Otherwise the core would eat the building.
