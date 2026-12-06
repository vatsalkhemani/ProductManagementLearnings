# Design a refrigerator for blind people.

## The answer in one breath

I would design for people who lost their sight late in life, mostly over 65, because they are the biggest group, they never learned braille or blindness workarounds, and food poisoning hits them hardest. Their real pain is not opening the fridge, it is not knowing what something is or how old it is, and the most dangerous item is the leftover in an unlabeled container. My pick is a retrofit kit for any fridge: talking tag clips you label by voice, plus a door pad that tells you what a container is and how many days old it is. North star: confident retrievals per user per week, meaning the person learned an item's identity and age from the product without asking anyone.

---

## 1. Clarifying Questions

- **Who is building this?** Google. I will assume Google does not want to become an appliance maker, so the product is the intelligence (software, a small hardware kit, Gemini) and an appliance partner like LG, Samsung or GE builds it into new fridges later.
- **New fridge or works with the one they have?** I will assume a retrofit kit first. My user already owns a working fridge and will not replace it for $2,500.
- **Which kind of blindness?** "Blind" covers totally blind from birth all the way to low vision. I will lay out segments and pick one.
- **Region?** US first. Roughly 7 million Americans have significant vision loss, and the majority are older adults.
- **Price?** Under $150 for the kit, so it can be a family gift or covered through vision rehab programs.

---

## 2. Mission and Goal

Google's mission is to organize the world's information and make it universally accessible and useful. A fridge is a box of information you cannot read if you cannot see: names, flavors, dates. Goal: let a blind person know what is in their own fridge and whether it is safe, without asking a sighted person.

**Why Google specifically:** Google already ships Lookout (its camera app for blind users that reads food labels), Gemini can run on device and understand speech and images, and Google Home speakers already sit in millions of kitchens, so Google can build the brain once and put it in anyone's fridge.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Blind since birth or childhood | Fluent in braille, screen readers, labeling systems. Many already use Be My Eyes or Seeing AI. | Most skilled at workarounds. Real pain, but the least underserved. |
| **Late-onset vision loss (mostly 60+)** | Macular degeneration, glaucoma, diabetic eye disease. Lost sight over a few years. No braille, low tech comfort, often living alone. | **Chosen. Biggest group, fewest coping skills, and the highest stakes: older adults are more vulnerable to foodborne illness.** |
| Blind people in sighted households | Partner or kids cook and rearrange. Items move without warning. | Strong secondary. My pick handles them too because tags travel with the item. |
| Low vision, still reading large print | Can use magnifiers and high-contrast labels. | Partially served today. Less acute. |

**Why late-onset wins:** most pain times easiest to reach times most likely to spread. The pain is acute, they are reachable through eye doctors and adult children, and adult children are exactly the people who buy and recommend things like this.

---

## 4. Persona

**Harold, 71, retired machinist in Dayton, Ohio.** He lost most of his central vision to macular degeneration over the last three years. His wife passed two years ago and he lives alone. His daughter Karen drives over every Sunday, cooks a few meals, puts them in matching glass containers, and writes the contents on masking tape in marker. Harold cannot read the tape.

**The moment it breaks:** Thursday, 7 p.m. Harold wants the chicken and rice from Sunday. Three containers on the middle shelf feel identical. He opens each one and smells it. One is chicken and rice, one is chili, and one is chicken from the Sunday before that he forgot about. He picks the wrong chicken. Friday he is sick, and on Sunday Karen starts gently bringing up assisted living.

**What he needs underneath:** dignity and control. The fridge has become a test of whether Dad can still live alone. Every time he has to call Karen to ask "what is this," he loses a little of the argument.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Stock** | Groceries go in, or Karen loads Sunday meals. | Packaging that feels the same (milk vs buttermilk, plain vs vanilla yogurt). Handwritten labels he cannot read. |
| **Remember** | Days pass. | He has to hold an inventory in his head. Memory is the only database, and it is lossy. |
| **Find** | He opens the door to get something specific. | Items move, especially after a family member cleans. He has to touch everything, which is slow and messy. |
| **Judge safety** | He decides whether something is still good. | Dates are tiny print. Leftovers have no date at all. Smell is unreliable for some bacteria. |
| **Restock and toss** | He runs low or something goes bad. | He finds out he is out of milk when the carton is empty, and old food stays because he cannot tell it is old. |

---

## 6. Prioritize Pain Points

**Top pain: judging safety on leftovers.** It is the most severe (it makes him sick and threatens his independence) and frequent (several times a week). Packaged goods are partly solved already: Lookout and Seeing AI can read a printed date if you aim the phone well. **The most dangerous food in the fridge is the one with no label at all.**

**Second: identifying look-alike packages.** Frequent and annoying, but usually low harm. Buttermilk in coffee is bad, not dangerous.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Inside camera that keeps a spoken inventory** | A camera bar mounts at the top inside the fridge. Each time the door closes, Gemini on device logs what went in or out and reads printed dates. Harold asks the kitchen speaker "Do I have milk?" or "What expires this week?" | Cameras cannot see inside opaque containers, which is exactly where the leftovers are. Items hide behind each other. Some people dislike a camera in their kitchen. |
| 2 | **Talking tag clips plus a door pad** | Silicone clips with a cheap NFC chip, each a different shape so they are easy to feel. When food goes in, you hold the clip to a pad on the fridge door and say "chicken and rice." The pad stamps the date. Later, Harold holds any container's clip to the pad and hears "Chicken and rice, 4 days old." Karen can tag from her phone on Sunday. At day 5 the pad says "This one is getting old." | People have to remember to tag. Clips get lost or end up in the dishwasher. Needs a simple first-week habit. |
| 3 | **Moonshot: a fridge that smells for you** | Small gas sensors in each drawer and shelf zone pick up the chemicals food gives off as it spoils (amines from meat and fish, ethylene from ripening produce). A small model trained on spoilage patterns, running on device, learns what "turning" looks like per zone. The fridge says "Something in the bottom drawer smells like it is spoiling." It extends the sense blind people already rely on (smell) instead of replacing it. | Sensors drift and need calibration. Hard to tell which item in a zone is the culprit. Real research, not off-the-shelf. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | **Talking tag clips (winner)** | Spoilage-smelling fridge (moonshot) |
| **Low impact** | | Inside camera inventory (great for packaged goods, blind to leftovers) |

**Picking the talking tag clips with the door pad.** Why:

- **It hits the riskiest item directly.** The camera solves the half of the problem Lookout already half solves. The clips solve leftovers, where the harm is.
- **It fits how families already work.** Karen already labels with tape. Now she labels by voice in the same moment. No new behavior, just a better label.
- **It works on any fridge, today.** No appliance partner needed for version 1. Ships in months.
- **Touch plus voice builds trust.** Harold holds the container, hears the answer, and knows it is about the thing in his hand. A camera answering from across the room asks for more faith.

**What I would ship first from the moonshot:** one gas sensor in the meat drawer only. Raw meat is the highest-harm category and it lives in one known place, so attributing the smell is easy. If that sensor is accurate, it earns the right to expand.

The camera becomes version 2, through an appliance partner, for packaged goods and "do I have milk."

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Confident retrievals per user per week (North Star)** | Pad reads followed by the item being taken out within 2 minutes / Active users / Weeks | Harold learning what an item is and how old it is, then using it, without asking anyone. The core value. |
| Tag coverage | Containers tagged / Containers that went into the fridge (estimated from pad activity plus a weekly check-in question) | Whether the habit stuck. Untagged leftovers are the failure case. |
| Helper tagging share | Tags created by family from their phone / All tags | Whether the family loop is working. Healthy, not bad, as long as reads come from the user. |
| Old-food warnings acted on | Containers warned at day 5+ that were removed within 24 hours / All day 5+ warnings | Whether warnings change behavior. |
| 8-week retention | Users with pad activity in week 8 / Users activated in week 1 | Whether it became part of the kitchen. |
| **Guardrails** | | |
| Wrong reads | Reported mismatches (clip says chili, it was soup) / All reads | Trust. One wrong answer about food teaches him to stop believing it. |
| Self-reported food illness | Users reporting a food-related illness per month (monthly voice check-in) | The outcome we exist to drive down. Directional only, small numbers. |
| Clip loss rate | Clips replaced / Clips shipped per quarter | Cost and frustration. |

---

## 10. Risks and Launch

**Risks:**
- **The habit does not form.** If people forget to tag, the system is empty. Mitigate: clips live in a holder on the fridge door so one is always within reach, the kit ships with 30 so Harold never runs out, and family onboarding makes Sunday tagging the default.
- **Wrong information about food is worse than none.** A clip moved to the wrong container gives a confident wrong answer. Mitigate: clips are shaped to fit lids so they stay with the container, and the pad always says the date it was tagged so Harold can sanity check.
- **It feels like a medical device.** Mitigate: design it like a normal kitchen gadget and sell it to everyone ("never guess how old leftovers are"). Sighted families have the same leftover problem.

**Launch:**
- **Beta:** 200 users recruited through low-vision clinics and the American Foundation for the Blind, at least half living alone, each with one family helper. 8 weeks.
- **Channel:** sold through optometrists and low-vision rehab programs, and on the Google Store as a gift for parents.
- **Version 2:** camera inventory and the meat-drawer sensor, built into a partner fridge line.

---

## Wrap-Up

I designed for late-onset blind adults like Harold, because they are the largest and least equipped group and food safety stakes are highest for them. The core insight: printed packaging is partly solved, but leftovers in matching containers have no label at all, and that is where people get sick. The pick is a $150 retrofit kit: voice-labeled tag clips plus a talking door pad that gives name and age. The moonshot is a fridge that smells spoilage, and I would ship one sensor in the meat drawer first. North star: confident retrievals per user per week, with wrong reads as the guardrail I would never trade.

---

## Likely follow-ups

- **"Why not just use Lookout on the phone?"** Lookout reads printed labels, and a leftover container has nothing printed on it, so there is nothing for the camera to read. The clips create the label that was missing.
- **"How do you make money on a $150 kit?"** The kit is not the business. It proves the Gemini-in-the-kitchen layer that appliance partners license, and it is a strong accessibility story for Google Home.
- **"What if Harold has hand tremors or arthritis?"** The pad is a large target on the door at chest height, and the clips work from a few centimeters away, so he does not need precise aim. Physical shapes on clips matter more than tiny buttons.

---

## Connect to my shipped work

This is the same loop as Record in M365 Copilot: capture something by voice in the moment, then get it back later when you need it. The lesson I would carry over is from the Record launch, where I made hallucinations a hard ship-blocker instead of averaging them into a score. Here a wrong read about food is the hallucination, so it gets the same treatment: a gate, not a line on a dashboard.
