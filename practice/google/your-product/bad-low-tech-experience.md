# Tell me about a bad experience with a low-tech product.

> Placeholder pick. Swap in your own real experience before a mock; the structure stays.

## The answer in one breath

My worst low-tech experience is the hotel shower: 6:30 am on a work trip, I turned what looked like the only handle, got a blast of cold water from the overhead rain head, then overcorrected and nearly scalded myself, with no way to tell which way was hot. The insight is that a hotel shower is a product used almost entirely by first-time users, often half-asleep and without their glasses, yet it's chosen by a designer and a plumber who will never stand in it. My fix is a hotel-wide standard: one lever with a physical stop at a safe warm temperature, and a diverter that always resets to the hand shower, so the first water never hits your head. I'd measure it as the share of first-time guests who reach a comfortable temperature within 30 seconds without help.

---

## 1. The Experience

Early flight the night before, a business hotel, 6:30 am. The shower has a chrome panel with two identical round knobs and a small lever, no markings. I turn the left knob. Nothing. I turn the right one, and freezing water hits me from the ceiling, because the last guest left the diverter on the rain head. I jump back and turn the knob the other way, which turns out to be the hot side, at full. Twenty seconds later the water is too hot to stand under. I spend the next two minutes adjusting in small steps, each with a lag, standing in the corner of the stall.

Nothing broke. It just took a simple, daily task and made it stressful.

---

## 2. What Went Wrong, in Design Terms

| Failure | What it looked like |
|---|---|
| **No mapping** | Two identical knobs, no hot or cold marking, no hint which way is more |
| **Hidden state** | The diverter remembered the last guest's choice, and nothing showed it |
| **No feedback** | Temperature changes arrive 10 to 20 seconds after you turn the knob, so you overshoot |
| **No safe limit** | Full hot was possible on the first turn |
| **No consistency** | Every hotel uses a different valve, so experience doesn't transfer |

The root issue is that the controls make sense only to someone who already knows them, and in a hotel, nobody does.

---

## 3. The Insight

**A hotel shower is used almost only by first-time users.** Most products get to teach you once and then rely on habit. A hotel guest uses each shower 1 to 3 times. On top of that, they're often jet-lagged, it's early, and many have taken their glasses off. The product is chosen by people optimizing for looks in the bathroom photo and ease of installation, not for the guest's first 30 seconds.

---

## 4. Who It Hurts Most

| Segment | Why it's worse for them | Prioritization |
|---|---|---|
| **Older guests** | **Slower reaction to hot water, higher fall risk when jumping back on a wet floor** | **Chosen. Highest harm. If it's safe and obvious for them, it works for everyone.** |
| Guests who need glasses | Can't read tiny markings, if any exist | Covered by designing for touch, not sight |
| Parents with kids | Kids scald faster and can't judge temperature | Covered by a hard temperature stop |
| Business travelers | Tired, rushed, new room every night | Most frequent, lowest harm |

**Persona: Linda, 72, a retired teacher visiting her grandchildren, staying in a hotel near their house.** She takes her glasses off before she gets in. The cold blast makes her step back fast on a wet tile floor. **The need underneath:** safety, and dignity. She doesn't want to call the front desk to ask how a shower works.

---

## 5. What I'd Fix

| # | Fix | How it works | Trade-off |
|---|---|---|---|
| 1 | **One lever with a safe stop (my pick, with #2)** | A single thermostatic lever that turns one way from off. The first stop is a click at a warm, safe temperature (around 38C or 100F). Going hotter means pressing a button to pass the stop. It holds that temperature even when someone flushes next door. These valves already exist; the fix is making them the hotel brand standard. | Higher cost per room than a basic valve. |
| 2 | **Diverter that resets** | When the water shuts off, the diverter drops back to the hand shower, mounted pointing at the wall. The first water never hits your head. Raised, large hot and cold marks you can read by touch. | Guests who love the rain head need one extra move each time. |
| 3 | **Wild card: the shower that's ready before you are** | Say "shower, warm" to the room, or tap it on the TV. Water runs into the drain through a bypass until a sensor reads 38C, then a chime sounds and the main flow opens. Home smart showers already do this. In a hotel it also saves the gallon or two people run waiting for warm water. | Electronics in a wet room, more maintenance, and it fails badly if the power is out. |

**Why the pick:** fixes 1 and 2 remove both bad moments (the cold blast and the scald) with no electronics and no instructions. They also standardize the experience across a brand's hotels, so a guest learns it once. From the wild card, I'd keep the "ready" chime idea for the premium tier, but the mechanical fix comes first because it can't break.

---

## 6. How I'd Measure It (as the PM for a hotel chain's room standard)

| Metric | Formula | What it captures |
|---|---|---|
| **First-try comfort rate (North Star)** | First-time guests who reach a comfortable temperature within 30 seconds without help / First-time guests tested | The whole problem, in one number. Measured in a usability lab, glasses off. |
| Front desk shower calls | Calls about shower controls / Occupied room-nights | Confusion in the real world |
| Review mentions | Negative mentions of "shower" / Reviews | What guests remember |
| **Guardrails** | | |
| Scald and slip incident reports | Incidents / Room-nights | Safety has to improve, not just comfort |
| Cost per room and maintenance tickets | Retrofit cost plus valve tickets per room per year | The business has to be able to afford it |

I'd pilot it in 3 hotels, compare front desk calls and reviews against 3 similar hotels for a quarter, then fold it into the brand standard for new builds and renovations, where the cost difference is smallest.

---

## 7. What It Taught Me About Product

Two things. **Design for the first-time user when that's who your user is**: some products never get a second chance to teach. And **the buyer isn't always the user.** The hotel bought a beautiful panel. I was the one standing in the cold.

---

## Wrap-Up

A hotel shower gave me a cold blast, then nearly a scald, because it had no mapping, hidden state and no safe limit. The root cause is that it's a product used only by first-time users but bought for looks. The fix is one lever with a safe warm stop and a diverter that resets to the hand shower, as a brand standard. North star: first-try comfort rate for first-time guests, with scald and slip incidents as guardrails.

---

## Likely Follow-ups

- **"Why not just put instructions on the wall?"** Instructions are a sign the design failed, and nobody reads a sign without their glasses at 6:30 am. The fix should work by touch.
- **"Why would a hotel pay for this?"** Hotels renovate rooms on a regular cycle anyway, roughly every 6 to 10 years, and the cost gap is smallest then. The return is fewer front desk calls, better reviews and lower injury liability.
- **"What's the one design principle here?"** Make the safe action the default action. The first turn should give you warm water at your hand, not cold water on your head.

---

## Connect to My Shipped Work

The buyer-versus-user lesson is one I learned on Seller AI at Microsoft. We built a prototype that wrote a complete quote, and I shipped it fast because the demo was so good. Adoption sat under 10%, because sellers use the quote to negotiate step by step. Once we flipped it so sellers start the quote and the AI helps, adoption reached 65%.
