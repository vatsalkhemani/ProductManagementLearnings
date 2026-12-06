# Design a vending machine for a hotel lobby.

## The answer in one breath

A hotel lobby vending machine is really the hotel's front desk at 2 a.m., so I would design for late-night arrivals, especially international travelers coming off long flights, whose need is not chips but "I'm missing something I need before morning." The core pain is that the restaurant is closed, the front desk has one tired clerk, the gift shop is locked, and the machine only has candy and only takes certain cards. My pick is a "forgot it" machine stocked from what guests actually ask the front desk for at night (chargers, toothbrushes, pain relievers, contact lens solution), with room-charge and any-card payment, and a Gemini screen that talks in the guest's language. North star: needs solved per 100 occupied room-nights.

---

## 1. Clarifying Questions

- **Who is building this, and why would Google?** I will assume Google Cloud is building it with a hotel chain (think Hilton or Marriott) and a machine maker. Google is not in the vending business; this is a showcase for selling Cloud and Gemini to hospitality.
- **What kind of hotel?** Mid-to-upper business hotel near an airport or city center, the kind with a small staff overnight and lots of late arrivals.
- **What can go in it?** Open. I will challenge the assumption that it has to be snacks.
- **Hotel's goal?** Guest satisfaction scores and some ancillary revenue, without adding night staff.
- **Region?** US first, where airport hotels see lots of international late arrivals.

---

## 2. Mission and Goal

Mission for the hotel: no guest goes to bed stuck. Goal: when a guest needs something late at night, the lobby solves it in under two minutes without needing staff.

**Why Google specifically:** Google Cloud can forecast demand per property from front desk logs and purchase data, Gemini can talk with a guest in dozens of languages, and Google Wallet covers tap-to-pay from Android phones, so this becomes a reference product Google Cloud uses to sell AI to every big hotel chain.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Families with kids | Need snacks, diapers, milk. Often arrive in the evening. | Real need, but nearby stores often cover them earlier in the day. |
| Domestic business travelers | Know the drill, packed light, have a corporate card. | Moderate need, mostly snacks and chargers. |
| **Late-night arrivals, especially international** | Land after 11 p.m., jet-lagged, possibly with delayed bags, often with foreign cards and limited English. | **Chosen. Highest need, nothing else is open, and a fix becomes the story in their review.** |
| Hotel staff | Night clerks fielding requests. | Stakeholder, not user. Every solved need is one less interruption. |

**Why late-night international arrivals:** most pain (stuck, tired, high-stakes morning), easiest to reach (they literally walk past the machine at check-in), most likely to spread (they write the reviews about "the hotel that saved me").

---

## 4. Persona

**Keiko, 45, product engineer from Osaka.** She flies to Chicago for a two-day supplier meeting. After a 13-hour flight and a connection, she arrives at an airport hotel at 12:40 a.m. Her checked bag did not make the connection and will arrive tomorrow afternoon. Her meeting is at 9 a.m.

**The moment it breaks:** She needs a toothbrush, deodorant, a USB-C charging cable (hers was in the checked bag), contact lens solution, and something to eat. The restaurant closed at 10. The single clerk is handling a line of three people. The lobby machine has chips, candy, and soda, and rejects her Japanese card twice. She goes to bed with her contacts in a hotel water glass, her phone at 6%, and no breakfast plan.

**What she needs underneath:** composure and control before a high-stakes morning. She does not want luxury, she wants to feel like a professional at 9 a.m., not like someone who lost her bag.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Arrive** | Checks in late, realizes what she is missing. | No idea what the hotel has or who to ask. Front desk is busy. |
| **Find** | Walks to the machine. | Wrong products: snacks, not essentials. Nothing for lost luggage. |
| **Understand** | Reads the screen. | English only, prices unclear, no idea if something else is available elsewhere. |
| **Pay** | Tries to pay. | Foreign cards, chip versus tap, no room charge. |
| **Leave unsolved** | Goes to her room. | Still missing things. Calls the desk, waits, or gives up. |

---

## 6. Prioritize Pain Points

**Top pain: the machine sells the wrong things.** Even perfect payment and a beautiful screen fail if the toothbrush is not there. **Second: payment.** A machine with the right item that rejects her card is worse than nothing, because she sees the fix and cannot reach it. Language matters but comes third, because a clear screen with pictures helps a lot even without translation.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **The "forgot it" machine** | Stock comes from data, not habit: what guests ask the night desk for, by property. At an airport hotel that is chargers (USB-C, Lightning), toothbrush kits, razors, deodorant, pain relievers, contact lens solution and cases, period products, socks, a plain T-shirt, earplugs, and a few real meals. Google Cloud forecasts demand per property and per season. Pay with any card, phone wallet, or room charge by scanning the room key. | Higher-value items need secure dispensing. Stocking a wider range takes work. Pharmacy items have rules. |
| 2 | **Gemini at the machine** | A screen with a microphone. Keiko says in Japanese, "My bag is lost, I need things for tomorrow." It suggests a bundle from what is inside, answers "Where can I get breakfast at 7 a.m.?" from Google Maps, and can file a request to the front desk ("Iron to room 814") so the clerk handles it in order without the line. | Voice in a lobby is not private. Has to handle noise. Cannot overpromise what the hotel can do. |
| 3 | **Moonshot: the infinite shelf** | The machine's real inventory is every 24-hour store within a few miles. If what you need is not inside, you order at the machine and it arrives in a locker next to it in about 30 minutes. In the roughly 15 US cities where Waymo runs (late 2026), an autonomous car could do the pickup run from the 24-hour pharmacy, so it works at 3 a.m. without a courier. The machine becomes a small storefront for the whole neighborhood. | Delivery times at night vary. Pharmacies need to hand off to a robot or courier. Waymo deliveries are still early. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | **The "forgot it" machine (winner)** | Infinite shelf (moonshot) |
| **Low impact** | | Gemini at the machine on its own (helpful, but a great conversation about an empty shelf is still an empty shelf) |

**Picking the "forgot it" machine, with a light version of Gemini on the screen.** Why:

- **It fixes the top pain directly.** The right items, chosen by data, beat a smarter interface in front of the wrong items.
- **It pays for itself.** Essentials carry better margins than snacks, and guests who are stuck will happily pay for a $12 cable at 1 a.m.
- **It takes load off the night clerk.** Every toothbrush the machine sells is one less walk to a back closet while a line waits.
- **Light Gemini, not full concierge:** language selection, picture-first menus, and a "lost bag kit" bundle button. Full voice concierge comes later.

**What I would ship first from the moonshot:** the locker, with regular delivery partners like DoorDash for the 20 most-requested items the machine cannot fit. The Waymo run comes after, in Phoenix or San Francisco, where Waymo is most established.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Needs solved per 100 occupied room-nights (North Star)** | (Completed purchases + desk requests filed through the machine and fulfilled) / Occupied room-nights x 100 | How often the lobby actually unsticks a guest. Normalized so busy and quiet hotels compare fairly. |
| Browse to buy | Sessions ending in a purchase / Sessions with any interaction | Whether the right things are in stock and payment works. |
| Payment failure rate | Failed payment attempts / All payment attempts, split by card country | The Keiko problem, measured directly. |
| Stockout rate, top 20 items | Hours a top-20 item was out / Total hours | Forecasting quality. |
| Revenue per machine per day | Gross sales / Machines / Days | Hotel's business case. |
| Night desk interruptions | Item requests to the front desk 10 p.m. to 6 a.m. per occupied room-night, before vs after | Staff relief. |
| **Guardrails** | | |
| Price complaints | Reviews or feedback mentioning machine prices / Purchases | Stuck guests should not feel gouged. Cap markups on essentials. |
| Guest satisfaction for late arrivals | Satisfaction score for check-ins after 10 p.m. | The reason the hotel bought it. |
| Shrinkage | Missing items / Items stocked | Higher value items mean more theft risk. |

---

## 10. Risks and Launch

**Risks:**
- **Wrong stock at each property.** An airport hotel and a beach resort need different things. Mitigate: start every machine with a standard essentials core, then let Cloud forecasting swap 30% of slots by property after 4 weeks of data.
- **Regulated items.** Some medicines have limits. Mitigate: only stock what any convenience store can sell, and the machine points to the nearest 24-hour pharmacy on Maps for anything else.
- **Price backlash.** Mitigate: price essentials close to a convenience store, and make margin on convenience items like meals.

**Launch:**
- **Pilot:** 20 airport hotels across 4 US cities with one chain, 3 months, comparing night desk requests and late-arrival satisfaction against similar hotels.
- **Then:** the full chain, then the locker plus delivery, then Waymo where it operates.
- **For Google:** turn the pilot into a Google Cloud case study for every hotel group.

---

## Wrap-Up

I reframed the lobby vending machine as the hotel's 2 a.m. front desk, and designed for late-night international arrivals like Keiko, who land stuck with nothing open. The insight: the problem is not the machine's interface, it is that it sells the wrong things. The pick is a "forgot it" machine stocked from what guests actually ask for at night, with room charge, any card, and a language-friendly screen. The moonshot is an infinite shelf where anything nearby arrives in a locker, with Waymo doing late-night runs, and I would ship the locker with delivery partners first. North star: needs solved per 100 occupied room-nights.

---

## Likely follow-ups

- **"Why would Google care about a vending machine?"** It would not care about the box. It cares about selling Cloud forecasting and Gemini to hotel chains, and a guest-facing product that visibly works is the best sales demo.
- **"How do you decide what to stock on day one, before you have data?"** Ask night clerks at 10 pilot hotels to log every request for two weeks. That is cheap, fast, and better than any assumption.
- **"What if guests just use DoorDash on their phone?"** Many do for food. But at 1 a.m. delivery is slow and thin, an international traveler may have no data plan, and "it's right here, now" beats 45 minutes.

---

## Connect to my shipped work

This is the same shape as Partner AI in Enterprise Commerce: I pulled thousands of partner tickets, found about 35% were simple repetitive lookups, and built the assistant to handle those so humans could focus on the hard ones, which deflected 35% of tickets. Night desk requests work the same way. Most are a toothbrush or a cable, so the machine takes the repetitive middle and the clerk keeps the hard cases.
