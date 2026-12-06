# How does Google Maps compute ETA?

## The answer in one breath

Maps treats the world's roads as a giant graph, puts a predicted travel time on every road segment, finds the fastest path through it, and adds up the segment times. The one hard problem is that the ETA is a prediction about the future: on a 40-minute drive, what matters for the last stretch is the traffic 35 minutes from now, not right now. Maps blends live speeds from phones on the road with historical patterns for that road at that hour, and a machine learning model (built with DeepMind) predicts how traffic will evolve. The PM calls are accuracy versus stability, and whether rerouting everyone creates the next traffic jam; the forward angle is that once cars are driven by software, ETA turns from a prediction into a plan.

---

## 1. What the user does

Arjun opens Maps at 5:10pm, types his daughter's school, and taps Directions. He sees "28 min" and decides whether he can make the 5:45 pickup. That number has to be right, and it has to be the same number the second time he looks.

---

## 2. The boxes it passes through

```
Road graph --> Speed data --> Route search --> ETA model --> Live updates
(roads as      (live + past   (fastest path    (predict      (re-estimate
 nodes and      speeds per     through the      future        and reroute
 edges)         segment)       graph)           traffic)      while driving)
```

| Box | What it does, plainly |
|---|---|
| **Road graph** | Every intersection is a node, every road segment an edge. Each edge carries length, speed limit, turn rules, one-way, tolls. Built from Street View imagery, satellite, government data, and user edits. |
| **Speed data** | Two sources. Live: anonymized, aggregated speeds from phones that share location while moving, plus Waze reports of crashes and closures. Historical: how fast this exact segment usually moves at 5:10pm on a Tuesday. |
| **Route search** | The classic answer is Dijkstra's shortest path, but running that across a continent is too slow. So routing engines like Maps precompute shortcuts: they pre-solve the road hierarchy (local roads feed arterials feed highways) so a query only explores a tiny fraction of the graph and answers in milliseconds. It finds a few candidate routes, not just one. |
| **ETA model** | For each candidate route, predict how long each segment will take at the time Arjun will actually reach it. Sum them, add turn and signal delays. |
| **Live updates** | While he drives, the app keeps re-checking. If a crash appears ahead, it recomputes and may offer a faster route. |

---

## 3. The one hard problem: predicting traffic you haven't seen yet

Live data is great for the next five minutes and useless for the segment Arjun reaches in 25 minutes, because the jam may have cleared or formed by then. Historical data is great for "Tuesday at 5:30" and blind to today's crash.

So the model blends them, leaning on live data for nearby segments and on history for far ones. In 2020 Google and DeepMind moved this to graph neural networks working over "supersegments" (groups of adjacent roads that share traffic), which let the model learn how a slowdown on one road spills into the next. Google reported that cut inaccurate ETAs by up to about 50% in some cities, and that ETAs were already accurate for over 97% of trips before that work.

Two details I'd bring up:
- **When history lies.** In early 2020, lockdowns made historical patterns wrong overnight. Google said it re-weighted the model toward the last 2 to 4 weeks of data. That's the general lesson: a prediction built on the past needs a way to notice the past stopped applying.
- **Sparse roads.** A quiet residential street might have one phone an hour. There the model falls back to history, speed limits, and road type, and accepts a wider error.

---

## 4. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Accuracy vs stability | Update the ETA every few seconds vs keep it steady so people trust it | Smooth small changes, show big ones with a reason ("crash ahead, +6 min") |
| Optimistic vs honest | Lower ETAs feel better and win the comparison with Apple Maps | Aim for unbiased. Being late twice teaches the user to pad every Maps number |
| Rerouting everyone | Sending all drivers down the same side street jams it | Spread suggested routes across drivers and favor main roads unless the gain is real |
| Fastest vs other goals | Pure speed vs fuel, tolls, safety | Maps defaults to the eco-friendly route when the time cost is small; I'd keep that rule explicit |
| Privacy vs data | More location data means better ETAs | Aggregate and anonymize, never show individual traces, and keep it opt-in |

---

## 5. Why it matters to the product

ETA is the number people plan their lives around. Maps has more than 2 billion monthly users, and every ride-hailing and delivery app makes promises on top of ETAs. One bad estimate costs a missed pickup or a late meeting, and the user remembers. It's also a data moat: the accuracy comes from billions of trips, which a new competitor can't copy by writing better code.

---

## 6. Wild card: when cars are software, ETA becomes a plan

Today ETA is a forecast of human drivers' behavior. Waymo now drives in 15 US cities and has logged more than 300 million autonomous miles. In a city where a meaningful share of cars are driven by software, the system doesn't have to guess where those cars will be in 20 minutes: it planned their routes. ETA moves from predicting traffic to coordinating it, like air traffic control for streets, spreading cars across routes so the jam never forms.

Closer to today, the AI angle I'd ship first is the ETA people actually care about: door to door, not curb to curb. Arjun doesn't need to know when he reaches the street; he needs to know when he's at the school gate. Add predicted parking time (Maps already estimates parking difficulty) and the walk from the lot, and let Gemini in Maps answer in plain language: "You'll park around 5:38 and be at the gate by 5:42."

---

## Likely follow-ups

- **How do you measure ETA quality?** Compare predicted time at the start of each trip with actual arrival, and track the share of trips within a tolerance (say, plus or minus 10%), cut by city, time of day, and trip length. I'd also track bias, not just error: are we late more often than early?
- **Why not just use Dijkstra?** It's correct but explores too much of the graph for a continent-wide road network. Precomputed shortcuts give the same answer in a fraction of the time.
- **What if lots of phones are stuck at a red light?** The model learns that a signal causes a normal stop, and it looks at aggregated speeds over a stretch, so one red light doesn't look like a jam.
