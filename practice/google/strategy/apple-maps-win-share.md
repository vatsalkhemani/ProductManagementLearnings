# You're a PM for Apple Maps. How would you win market share?

## The answer in one breath

This is a "play the rival" question from the other side, so I'll start with Google's edge and Apple's weak spot. Apple Maps already wins navigation on the iPhone by default; it loses the moment before, deciding where to go, because Google has far more reviews and places data. So I'd define share as the share of iPhone users' place decisions made in Apple Maps, and target the iPhone users who use both apps. My pick is the one thing Google can't copy: ratings that only come from verified customers, using Apple Pay and Wallet, matched on the phone so Apple never learns where you went.

---

## 1. Clarifying questions

- **Which share?** Navigation sessions, place searches, monthly users, or global share? I'll assume **share of place decisions on iPhone**, because navigation is already mostly won by default and global share would mean Android, where Apple Maps doesn't exist.
- **Which users?** iPhone users first. Over a billion active iPhones is the market Apple can actually move.
- **Timeline?** 18 months to show movement.
- **Constraints?** Apple's privacy principles are non-negotiable. Any idea that needs Apple to track where people go is dead on arrival, and it should be.

---

## 2. Where Apple Maps stands

**Assets:** default on every iPhone, iPad, Mac and Apple Watch; built into CarPlay, which almost every new car in the US supports; Siri; Messages (ETA sharing, location sharing); Wallet and Apple Pay; Photos; on-device Apple Intelligence; Look Around imagery; a clean design with only light, labeled ads (added in the US and Canada in August 2026); a privacy reputation no competitor matches.

**Position:** In the US, driving navigation is now about as good as Google's. But many iPhone users keep Google Maps installed for one job: finding places.

---

## 3. Google's edge and Apple's weak spot, honestly

| | Google Maps | Apple Maps |
|---|---|---|
| **Their edge** | Over 250M places, years of reviews and photos, business owners managing listings, Gemini answering "where should I go" questions. | The default slot, CarPlay, Watch, privacy, design. |
| **Their weak spot** | A guest on iPhone; busy with ads; trust in reviews (Google itself blocks or removes well over 100M policy-violating reviews a year, many of them fake). | Thin, partner-sourced reviews (Yelp, TripAdvisor). One bad "closed but shown open" experience sends users back to Google. |

**The insight:** Apple won't beat Google on review volume, not in 18 months and maybe not ever. But Google's review count is also its weakness: anyone can post. Apple can offer something Google structurally can't: **reviews you can trust because every one came from someone who actually paid there.**

---

## 4. Segments

| Segment | Behavior | Priority |
|---|---|---|
| **"Both apps" iPhone users** | Decide in Google Maps, drive in Apple Maps through CarPlay or Siri. | **Pick. They already trust Apple Maps for the drive; I only need to win the decision.** |
| Google-only iPhone users | Changed habits years ago, often after the 2012 launch. | Hard. Win them later, through friends sharing Apple Maps plans. |
| Apple-only users | Already happy. | Retain, don't chase. |
| International iPhone users | Thinner Apple data abroad. | Later; data investment first. |
| Android users | No app. | Out of scope. |

**Persona: Maya, 29, Chicago.** Product designer, iPhone, drives a car with CarPlay. Friday 6:30pm she's choosing where to take three friends for dinner. In Apple Maps, the Thai place she's curious about shows 3.9 stars from 40 Yelp reviews. In Google Maps, it's 4.6 from 2,100. She picks in Google Maps, sends a Google link to the group chat, then taps it into CarPlay, which opens Apple Maps for the drive anyway. **The break:** the moment she sees 40 reviews against 2,100, she stops trusting Apple Maps for the decision. **The emotional need:** confidence. It's her one night out with these friends this month, she picked the place, and she doesn't want to be the one who chose badly.

---

## 5. Pain points by stage

| Stage | What happens | Pain |
|---|---|---|
| Wonder | "Where should we go?" | Apple Maps search answers literally, not like a local who knows. |
| Compare | Looks at options | **Few, thin reviews. Can't tell which are real.** |
| Decide together | Group chat debate | Apple Maps links break for Android friends; no easy group vote. |
| Go | Drives | Fine. This is Apple's strength. |
| After | Had a great or bad meal | Nobody asks her. Her opinion never makes it back into the map. |

**Priority:** Compare first (that's where the decision is lost), then After (which is the fix for Compare, because it creates the reviews).

---

## 6. Solutions

| # | Solution | How it works | Issues |
|---|---|---|---|
| 1 | **Verified-visit ratings** | When you pay with Apple Pay at a place, your phone matches the merchant to the map place on device. Next morning, a quiet notification: "How was Thai Spoon?" One tap: thumbs up or down, optional photo suggested from Photos. Ratings show a "verified customers" count. Apple only receives the anonymous rating, never your payment or location. | Cold start: few ratings at first. Only covers places that take Apple Pay. |
| 2 | **Decide together in Messages** | Share up to three Apple Maps place cards to a group chat; friends vote in the thread; the winner becomes a shared plan with live ETAs. Android friends get a web version of the card. | Needs Messages and Maps teams aligned; depends on Apple Maps on the web being good. |
| 3 | **Wild card: a local who knows you, and tells no one** | Apple Intelligence builds a private taste profile on the phone from your Visited Places, Wallet history and saved spots. Ask Siri, "somewhere quiet near Maya's place she'd like," and it reasons over your history and her shared preferences, entirely on device or in Apple's Private Cloud Compute. Google can build a taste profile too, but it lives on Google's servers next to an ad business. Apple's version is the only one that's personal and private at the same time. | Needs strong on-device models; must avoid feeling creepy even if it is private. |

---

## 7. Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | **Verified-visit ratings (pick)** | Private local guide (wild card) |
| **Low impact** | | Decide together in Messages |

**I'd pick verified-visit ratings, with "decide together" as the follow-on.**

- **It attacks the exact moment Maya leaves.** The gap is trust in the comparison, and this creates trust Google can't match.
- **It uses assets only Apple has together:** Apple Pay at most US merchants, Wallet, on-device matching, and a privacy brand people believe.
- **It compounds.** Every visit can produce a rating. Apple sees a huge number of Apple Pay transactions every day; even a small reply rate builds a review base quickly in big cities.
- **From the wild card I'd ship first:** on-device "for you" picks at the top of Maps search, built from Visited Places. It's the simplest piece and it starts training the habit of asking Apple Maps where to go.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **North star: place decisions in Apple Maps per weekly iPhone user** | Place searches that end in directions, call, booking, save or share / weekly active Apple Maps users | Measures winning discovery, not just driving. |
| Verified coverage | Popular places in top 20 US metros with 50+ verified ratings / popular places | Whether the cold start is solved. |
| Rating reply rate | Ratings submitted / rating prompts shown | Whether the prompt feels useful or annoying. |
| Decision share (external) | Share of iPhone users who chose a place in Apple Maps last week, from surveys and panels | Apple can't see Google Maps usage, and shouldn't, so share is measured outside. |
| **Guardrails** | | |
| Prompt opt-out rate | Users turning off rating prompts / users prompted | Creepiness or annoyance. |
| Rating fraud | Flagged or reversed ratings / ratings | Verified must stay verified. |
| Privacy incidents | Count | One leak kills the whole idea. |

On measurement itself: Apple's privacy rules mean most of these come from aggregated, privacy-protected data (Apple already uses differential privacy, adding noise so no individual can be identified). That's a real constraint, and I'd say it out loud rather than pretend Apple can measure like Google does.

---

## 9. Risks and launch

**Risks:**

- **Cold start.** Show verified ratings next to partner reviews at first, and only switch to "verified" as the main score once a place has enough.
- **Merchant pushback.** Restaurants may dislike a new rating system. Give them a free dashboard of their verified feedback.
- **The ads business.** Apple started showing search ads in Maps in the US and Canada in August 2026. As the PM, I'd push hard to keep ads out of ratings and rankings entirely and clearly labeled elsewhere. If verified ratings ever look for sale, the whole edge is gone.
- **Regulators and payment data.** Fully opt-in, matching on device, with nothing about the payment ever leaving the phone.

**Launch:**

- **Phase 1:** iOS release in the US, top 10 metros, restaurants and coffee only.
- **Phase 2:** all categories that take Apple Pay, decide-together in Messages.
- **Phase 3:** the private local guide in Siri, and international markets as Apple's map data catches up.

---

## 10. My recommendation

**Make "verified customers only" the default rating in Apple Maps within 18 months in the top 20 US metros.** Don't try to out-count Google's reviews; make them look untrustworthy by comparison. Google can't easily follow: it doesn't own the wallet on the iPhone, and an ad-funded company promising ratings it never sells is a harder promise to believe.

---

## Likely follow-ups

- **"Why not just buy Yelp?"** It gets you volume, not trust. Yelp reviews have the same "anyone can post" problem, and Apple already licenses them. The edge is verification, which only Apple Pay provides.
- **"What about places that don't take Apple Pay?"** Fall back to partner reviews and Visited Places-based prompts ("You were at this park for an hour, rate it?"), which don't need a payment. Payment-verified is the strongest badge, not the only signal.
- **"Won't Google copy with Google Wallet?"** On iPhone, Google doesn't control the wallet. On Android it could try, but Google's business is ads, which makes "these ratings are never for sale" harder to believe from Google than from Apple.
