# Design Google Maps for a remote area where it doesn't exist yet.

## The answer in one breath

Google Maps exists to map the real world and help people navigate it, and its north star is getting people where they meant to go. In a remote area the satellite imagery already exists, so the missing piece is not roads, it is people's homes: the real problem is not "how do I get there" but "how does anyone find me," and that is life or death when an ambulance is looking for a woman in labor. My pick is Home Pins with spoken landmarks, created offline by the community health workers who already visit every household, and handed to ambulances as a link. The north star is first-attempt arrivals at pinned homes.

---

## 1. Clarifying Questions

- **What does "doesn't exist yet" mean?** I will assume satellite imagery exists (it does almost everywhere), but there are no named roads, no addresses, few business listings, and footpaths are not on the map.
- **Which area?** I will pick rural Jharkhand in eastern India: scattered hamlets, dirt tracks and footpaths, monsoon flooding, patchy 2G and 4G, budget Android phones, and languages like Santhali and Hindi. The design should carry to rural Nigeria or the Peruvian Andes.
- **Who is it for?** Open. I will let segmentation decide.
- **Constraints?** Offline-first, low data, low literacy friendly, works on a $100 Android phone.
- **Is this a revenue play?** No, not for years. I will treat it as a mission and next-billion-users bet, and say so.

---

## 2. Mission and Goal

Maps' mission is to map the world and help people navigate it. The goal I am choosing: **make every household in a remote district findable,** so health care, emergency services, and deliveries can reach people on the first try.

**Why Google in particular:** Google has already done the hardest parts at planetary scale. Google Research's Open Buildings dataset has mapped about 1.8 billion building footprints across Africa, South and Southeast Asia, and Latin America from satellite imagery. Plus Codes give any spot on earth a short address. Address Maker already lets governments assign Plus Code addresses. Android runs on about 3 billion devices, and offline maps already exist. What is missing is the human layer that turns a rooftop into "Sunita's sister's house, blue door, past the mahua tree." Nobody else has the imagery, the phones, and the address system together.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Residents | Farmers, families, elders. Rarely navigate far; mostly need to be found. | They are the beneficiaries, but hard to onboard one by one. |
| **Frontline health and emergency workers** | **Community health workers (India has about 1 million ASHA workers), ambulance drivers on the 108 emergency service** | **Chosen. They visit every household already, the stakes are life and death, and they are organized, so one state partnership reaches thousands.** |
| Government and NGOs | District planners, census, welfare delivery | The buyer and partner. Partly served by Address Maker. |
| Traders and transport | Shared jeep drivers, market sellers | Useful for routes and markets later. Lower urgency. |
| Visitors | Officials, researchers, tourists | Low volume. |

**Why health workers:** most pain times easiest to reach times most likely to spread the word. They feel the pain on every visit, they are reachable through one state health department, and they are the natural mappers: an ASHA walks to every home in her area as part of her job. Map with them, and the map spreads to ambulances, then deliveries, then residents.

---

## 4. Persona

**Sunita, 34, an ASHA worker covering four hamlets in Dumka district, Jharkhand.** She keeps a paper register of about 1,000 people, tracks every pregnancy, and is the first call when something goes wrong at night. She has a budget Android phone and a WhatsApp group with the other ASHAs.

**The moment it breaks:** 11pm, monsoon season. A woman in the far hamlet goes into labor with bleeding. Sunita calls 108. The ambulance driver asks for an address. There isn't one. She says "past the old school, after the pond, the house near the big mahua tree." The driver has never been here, the track forks twice, and the pond is now three ponds because of the rain. Sunita stays on the phone for 40 minutes, guiding him turn by turn from memory, while also trying to calm the family.

**The need underneath:** being seen, and confidence. For Sunita, it is the confidence that help will arrive when she calls it. For the families, it is the dignity of existing on the map at all. Being unfindable is a quiet message that the system does not count you.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Record** | Sunita registers a household | No address. The register says "near the well." Nothing a stranger can use. |
| **Locate** | Someone new needs to find the house | Hamlets are scattered, houses look alike, and landmarks only make sense to locals. |
| **Route** | Getting there | Paths are footpaths and tracks, not roads on the map. Some vanish under water June to September. |
| **Communicate** | Explaining the location by phone | Landmark directions in a local language, to a driver from the city, over a bad connection. |
| **Offline** | No signal in half the area | Anything that needs live data fails exactly where it is needed. |
| **Keep it current** | New houses, washed-out tracks | Whatever gets mapped goes stale within a season. |

---

## 6. Prioritize Pain Points

**Top pain: Locate and Communicate, the "being findable" problem.** It is the bottleneck for every service that has to reach a home, and it is the one where minutes cost lives. **Second: Route,** because footpaths and seasonal crossings decide whether the ambulance can get close at all. Offline is not a pain to prioritize, it is a constraint on every solution. Keeping it current matters later, once there is something to keep current.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Home Pins with spoken landmarks** | During her normal visit, Sunita taps the household's roof on an offline map (pre-loaded with Open Buildings footprints, so she taps a real building, not a vague dot). She takes one photo of the door and records a 10-second voice note in Santhali or Hindi: "blue door, behind the mahua tree." Under the hood it is a Plus Code, linked to India Post's DIGIPIN where possible. It syncs when she gets signal. When she calls 108, she sends the pin as a short code or a WhatsApp link; the driver opens it in Maps and sees the photo and hears the landmark. | Privacy of home locations, especially of pregnant women. GPS drift under tin roofs. Adds time to her visits. |
| 2 | **Footpath map from walked traces** | Opted-in health workers' phones record their walking routes as they do their rounds. Those traces become footpaths and tracks on the map, confirmed when several people walk them. Seasonal flags: "river crossing usually flooded July to September." | Battery drain. Traces are noisy. Needs enough walkers per area. |
| 3 | **Landmark directions by voice** | Gemini turns a route into the kind of directions locals give: "go past the school, turn left at the big banyan tree, third house with the blue door," spoken in the local language. It uses landmarks from pin photos and voice notes. | Local language coverage. Landmarks change. Must stay simple. |
| 4 | **Wild card: the living map that draws and spreads itself** | Every week, a Gemini vision model on TPUs compares fresh satellite imagery with the map and drafts edits: a new roof, a washed-out track, a new path worn into a field. Those drafts go to local ASHAs to confirm with one tap. Then the map spreads like a WhatsApp forward: Android phones share map updates phone to phone over Quick Share (formerly Nearby Share) and Bluetooth, so a fix confirmed in one hamlet reaches the next one when two people meet at the weekly market, and reaches Google whenever anyone finds signal. Open Buildings already proves the imagery side works; the new part is weekly change detection plus offline peer sync. | Compute cost per district (small on TPUs, but not free). Spoofed edits. Phone-to-phone sync needs careful trust and battery design. |

**Does this exist today?** Pieces do. Plus Codes exist. Address Maker lets governments and NGOs assign addresses with Plus Codes. Open Buildings exists. Offline maps exist. Local Guides lets people add places. What is different here is who maps and how: bottom-up, inside a health worker's existing routine, with a photo and a spoken landmark in her language, handed straight to the ambulance. Address Maker is a tool for officials; Home Pins is a tool for the people who already walk to every door. Google's earlier crowdsourced Map Maker was shut down partly because of vandalism, which is why I would restrict editing to verified local workers at first.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Home Pins with spoken landmarks (winner)**: Open Buildings, Plus Codes, and offline maps exist; this is a workflow on top | Living map: the long-term answer to staleness, but needs change detection plus offline sync |
| **Low Impact** | Landmark directions by voice: valuable once pins and landmarks exist, not before | Footpath traces: useful, but noisy and battery-hungry at first |

**Picking Home Pins.** It attacks the life-or-death bottleneck directly, it fits inside a visit Sunita is already making (under a minute added per household), and it reaches scale through one partnership: a state health department and its 108 ambulance service. Every pin also becomes training and evaluation data for everything after it.

**From the wild card, I would ship change detection first, without peer sync.** Flagging "new building here, not yet pinned" in Sunita's app turns the satellite pipeline into her to-do list right away. Phone-to-phone sync comes once we see how stale the map really gets.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **First-attempt arrivals at pinned homes (North Star)** | Ambulance and health visits that reach a pinned home within 50 meters without a call back for directions / All visits to pinned homes | Whether people can now be found. |
| Household coverage | Households with a verified pin / Households in the pilot district (from Open Buildings and the ASHA register) | How much of the district exists on the map. |
| Dispatch to arrival time | Median minutes from 108 dispatch to arrival, pinned vs unpinned homes | The outcome the state health department cares about. |
| Pin quality | Pins with a photo and voice landmark that drivers confirm as correct / All pins used | Whether pins are actually usable by a stranger. |
| Active mappers | ASHAs adding or confirming at least one pin per week / ASHAs onboarded | Is the workflow sticking. |
| **Guardrails** | | |
| Time added per visit | Median seconds spent pinning per household | Must stay under about a minute or it becomes a burden on underpaid workers. |
| Privacy incidents | Pins exposed beyond intended viewers | Home locations of vulnerable people are sensitive. Target zero. |
| Data and battery use | MB and battery percent per day | Has to work on a budget phone and a small data pack. |

---

## 10. Risks and Launch

**Risks:**
- **Privacy and safety.** A map of where pregnant women live is sensitive. Mitigate: pins are private by default, shared only by link or with the 108 service, never searchable publicly. Households consent at registration, and it is easy to remove a pin.
- **Worker burden.** ASHAs are already overloaded and paid largely through incentives. Mitigate: under a minute per household, and work with the state to count pinning as recognized work.
- **Vandalism and spam,** which helped kill Map Maker. Mitigate: only verified health workers can create pins at first; edits need confirmation by a second local.

**Launch:**
- **Phase 1:** one district (for example Dumka) with the Jharkhand health department and the 108 service, 6 months, measuring dispatch to arrival time before and after.
- **Phase 2:** state-wide, plus footpath traces and landmark voice directions once there are enough pins to make them useful.
- **Phase 3:** offer the same kit to health ministries in Nigeria, Kenya, and Peru alongside Address Maker, and open pins (with consent) to delivery and welfare services.

---

## Wrap-Up

For a remote area where Maps does not exist yet, I would start from the insight that the imagery is already there and the missing layer is people's homes, so the problem is being found, not finding. I would design for community health workers, who already walk to every household and feel the cost when an ambulance cannot find a woman in labor. Home Pins let them tap a real rooftop from Google's Open Buildings data, add a photo and a spoken landmark in their own language, and hand the pin to the ambulance as a link, all offline-first. North star: first-attempt arrivals at pinned homes. The long-term bet is a living map that updates itself from satellite imagery and spreads phone to phone.

---

## Likely follow-ups

- **"How does Google make money from this?"** Not directly, and I would not pretend otherwise. It is a next-billion-users and mission bet; local businesses, payments, and Android engagement follow once people and places exist on the map.
- **"Why not just let everyone add places like Local Guides?"** Open editing in a low-trust, low-data area invites spam and errors, which is part of why Map Maker died. Starting with verified workers gives us a clean, trusted base, and we open up once quality is proven.
- **"How do you handle five languages and low literacy?"** Voice notes and photos carry the landmark, so nobody has to type or read. Gemini handles translation for the driver, and the pin works even if the translation is imperfect because the photo of the blue door does not need translating.
