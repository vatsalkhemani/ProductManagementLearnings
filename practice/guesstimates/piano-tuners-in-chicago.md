# Guesstimate: How Many Piano Tuners Are in Chicago?

*The original Fermi estimation problem, famously used by Google*

## Question
How many piano tuners are there in Chicago?

## Structure
Clarify > Approach > Top-Line Equation > Estimation Tree > Calculate > Sanity Check

---

## Clarify

- Professional piano tuners only, or hobbyists too? **Professional -- people who tune pianos as their primary or significant income source.**
- Chicago metro area or city proper? **Metro area** (more realistic market).
- Are we counting tuners who also repair pianos? **Yes, anyone who tunes as part of their work.**

---

## Approach

**Bottom-up from demand**: Figure out how many pianos exist in Chicago, how often they need tuning, and how many tunings one tuner can do. Then: tuners needed = total tunings per year / tunings per tuner per year.

---

## Top-Line Equation

Piano tuners = (Number of pianos x Tunings per piano per year) / Tunings per tuner per year

---

## Estimation Tree

### How many pianos in Chicago metro?

**Household pianos:**
- Chicago metro population: ~9.5 million people, ~3.5 million households
- What % of households own a piano? Maybe ~5% (pianos are expensive, take up space, but Chicago is a big music city)
- Household pianos: 3.5M x 5% = **175,000**

**Institutional pianos:**
- Schools: Chicago metro has ~2,000+ schools. Maybe 40% have at least one piano = 800 pianos
- Churches: ~3,000 churches in metro, maybe 60% have a piano = 1,800 pianos
- Concert halls, hotels, restaurants, bars with live music: maybe 500
- Music schools, studios, universities: maybe 1,000 (some have many pianos -- a music school might have 20+)
- Institutional total: **~4,100**

**Total pianos: ~180,000** (households dominate)

### How often does a piano need tuning?
- Recommended: twice a year
- Reality: most household piano owners tune once a year or less. Maybe average 1x/year for households.
- Institutions (schools, concert halls) tune 2-4x/year. Use 3x.
- Total tunings: (175,000 x 1) + (4,100 x 3) = 175,000 + 12,300 = **~187,000 tunings/year**

### How many tunings can one tuner do per year?
- A tuning takes ~1.5-2 hours (including setup and small talk)
- Travel between appointments: ~30-45 min average in a metro area
- So each appointment is ~2.5 hours door-to-door
- Working 8 hours/day: ~3 tunings per day
- Working 5 days/week, 50 weeks/year: 250 working days
- But not every day is fully booked. Utilization ~80%: 200 effective days
- **Tunings per tuner per year: 200 x 3 = 600**

---

## Calculate

Piano tuners = 187,000 tunings / 600 tunings per tuner = **~310 piano tuners**

**Round to: ~300 piano tuners in the Chicago metro area.**

---

## Sanity Check

- **Per capita check**: 300 tuners for 9.5M people = 1 tuner per ~32,000 people. For a specialized trade, this feels reasonable. A city of 100K would have ~3 piano tuners. That passes the gut check.
- **Income check**: 600 tunings/year x ~$100-150 per tuning = $60,000-90,000/year. That is a livable wage for a skilled trade in Chicago. If tuners were earning significantly less, some would leave the profession, which would reduce supply toward equilibrium. This checks out.
- **Actual data**: Various sources estimate 200-300 piano tuners in the Chicago area. Our estimate is right in range.

---

## Key Takeaway

The Fermi method works because errors in individual estimates tend to cancel out (overestimates and underestimates balance). The most important thing is to have a clear equation, state assumptions explicitly, and sanity check with a different angle (per-capita, income check). This question specifically tests whether you can break an unknowable number into knowable components.
