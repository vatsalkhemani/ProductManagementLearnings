# Guesstimate: How Many Gas Stations Are in the US?

*Classic PM interview estimation question*

## Question
How many gas stations are there in the United States?

## Structure
Clarify > Approach > Top-Line Equation > Estimation Tree > Calculate > Sanity Check

---

## Clarify

- Are we counting unique station locations, or individual fuel pumps? **Locations.**
- Do we include stations that also serve as convenience stores (like 7-Eleven with pumps)? **Yes, any location that sells gasoline.**
- Time period? **Current, 2024-ish.**

---

## Approach

**Top-down**: Start from the number of cars in the US, estimate how often they refuel, then figure out how many stations are needed to serve that demand.

---

## Top-Line Equation

Gas stations = Total fuel demand per day / Fuel each station can sell per day

But an easier formulation:

Gas stations = Number of cars / Cars served per station

---

## Estimation Tree

### How many cars in the US?
- US population: ~330 million
- ~130 million households
- Average ~2 cars per household (some have 0, some have 3+)
- ~260-280 million registered cars
- **Use: 280 million cars**

### How many cars does one gas station serve?
Think about a gas station you know:
- Average station has ~8 pumps
- Each pump serves a car in ~5 minutes (pull in, pump, pay, pull out)
- That is 12 cars per pump per hour
- Station operates ~16 hours/day at meaningful volume (6am-10pm)
- Capacity: 8 pumps x 12 cars/hour x 16 hours = **1,536 cars/day at full capacity**
- But stations are not at full capacity. Average utilization maybe ~30%
- Realistic throughput: ~460 cars/day

### How often does each car refuel?
- Average car gets ~25 mpg, drives ~12,000 miles/year = ~480 gallons/year
- Tank is ~12-15 gallons. So ~35 fill-ups per year
- That is roughly **once every 10 days**

### On any given day, how many cars need gas?
- 280 million cars / 10 days = **28 million cars refueling per day**

### How many stations needed?
- 28 million cars/day / 460 cars per station per day = **~61,000 stations**

---

## Calculate

**~60,000-65,000 gas stations**

---

## Sanity Check

- **Known data**: The actual number is approximately 145,000-150,000 gas stations in the US. My estimate is about half.
- **Where I'm off**: My utilization assumption (30%) is probably too high. Many rural stations serve far fewer cars. Also, I assumed 8 pumps per station -- many smaller/rural stations have only 2-4 pumps. If the average station serves ~200 cars/day instead of 460, the math gives 28M / 200 = **140,000 stations**, which is very close.
- **Adjusted estimate**: ~120,000-150,000 is a better range.

The key driver is cars-per-station-per-day. In an interview, I would flag this assumption as the one with the most leverage and offer the adjusted number.

---

## Key Takeaway

When your first estimate feels off, identify the **most sensitive assumption** and adjust it. Interviewers care about your ability to self-correct more than getting the number right on the first try.
