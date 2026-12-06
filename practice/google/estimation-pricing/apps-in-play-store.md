# Estimate the number of apps in the Google Play Store.

## The answer in one breath

I'd estimate it from the supply side: apps = publishers × live apps per publisher, segmented into brands, game studios, indie developers, and template shops that mass-produce apps for small businesses. That lands at **about 2 million live apps**, and a flow cross-check (roughly 1,200 new apps a day that live about 4 to 5 years) lands in the same place. The number that matters for the product is not 2 million, it's that maybe 1% of those apps get the vast majority of installs, so Play's job is discovery and a quality floor, not growing the count.

---

## 1. Clarifying questions

- **What counts as "an app"?** Live, publicly listed apps and games on Google Play today. I'll exclude apps that were published and later removed, private enterprise apps, and Wear OS or TV-only listings counted separately.
- **Geography?** Global catalog, since one listing serves many countries.
- **Apps or listings?** Listings. A bank with one app in 40 countries counts once.
- **Games included?** Yes, games are apps on Play.

---

## 2. Approach and top-line equation

Bottom-up from who publishes, then a flow check.

**Live apps = Σ (publishers in segment × average live apps per publisher)**

Cross-check: **Live apps ≈ new apps per day × 365 × average years an app stays listed**

---

## 3. Estimation tree

Segmenting by who publishes, because a bank, a game studio and a hobbyist behave completely differently.

| Segment | Publishers | Live apps each | Apps | Logic |
|---|---|---|---|---|
| **Brands and institutions** (banks, retailers, airlines, media, restaurant chains, governments, universities) | ~400K | ~2 | ~800K | Roughly 2M organizations worldwide are big enough to want an app; ~20% have one on Android. Many have two (consumer app plus a staff or merchant app) |
| **Game studios** | ~50K | ~4 | ~200K | Mobile games are a hit-driven business where studios ship many small titles to find one winner. Hyper-casual studios ship dozens |
| **Indie and hobby developers** | ~400K | ~1.5 | ~600K | ~30M software developers globally; ~20% have done Android; ~1 in 15 of those still has a live app. Students, side projects, utilities, calculators |
| **Template and agency shops** | ~10K | ~30 | ~300K | Agencies that churn out near-identical apps for churches, radio stations, gyms, local restaurants, wallpaper packs |
| **Total** | | | **~1.9M** | Round to **~2M** |

---

## 4. Cross-check by flow

- **New apps per day:** ~1,200. That's about one every 70 seconds globally, which feels right for a platform with ~3B active Android devices.
- **Per year:** ~1,200 × 365 ≈ 440K.
- **Average listed life:** ~4.5 years. Many apps get abandoned within two years, but Google only removes them when they stop meeting target API level or quality rules, so they linger. Brand apps live a decade.
- **Live apps:** 440K × 4.5 ≈ **~2M.**

Both methods land at ~2M. If they had been 10x apart I'd go back to the publisher counts first, since the "apps per template shop" number is the shakiest.

---

## 5. Sanity check

- **Public trackers.** Third-party trackers put Google Play at roughly 1.6M to 1.8M apps in 2025 (Appfigures: ~1.8M in April 2025), down from about 3.4M in early 2024, after Google tightened the rules on low-quality and inactive apps. My ~2M is a little above the post-cleanup number, which is the right order of magnitude.
- **Apple comparison.** Apple's App Store sits at a similar ~1.6M (Appfigures, 2025). Play has twice the devices (about 3B vs ~1.5B iPhones), but developers build for both platforms, so the catalogs track the number of serious publishers, not devices. Apple's stricter review and $99 yearly fee keep its tail slightly smaller than Play's one-time $25 fee does. Similar catalogs make sense.
- **Ratio check.** ~3B devices / ~2M apps ≈ 1,500 devices per app. For a power-law catalog where most apps have under 1,000 installs, that's believable.
- **Confidence:** medium-high on order of magnitude (1.5M to 3M), lower on the exact split.

---

## 6. What the number means for the product

1. **The count is a vanity number.** I'd guess the top ~20K apps (1%) drive 90%+ of installs and spend. The 2M is mostly a long tail that very few people ever see.
2. **The real problem is discovery.** With ~2M apps, a user searching "budget tracker" sees hundreds of near-identical results. That's a ranking and trust problem, which is why Play's work on quality signals, verified badges and AI-written review summaries matters more than catalog size.
3. **The 2024 cleanup was the right instinct.** Cutting the catalog by nearly half made Play better, not worse. The metric I'd care about is **apps with 1K+ monthly active users**, not total listings.
4. **The bold angle: AI coding could make this number explode, or make it matter less.** Two forces pull in opposite directions. Tools like Gemini in Android Studio make it trivially easy to build an app, so the catalog could double in two years with low-effort apps. At the same time, agents like Gemini can do tasks across apps without the user ever opening a store. If I were the Play PM, I'd plan for both: a stricter quality floor for publishing, and a way for apps to expose their actions to Gemini so a well-built long-tail app gets used through the agent even if nobody browses to it.

---

## Likely follow-ups

- **"What's your biggest uncertainty?"** The template shops. A few thousand agencies can create hundreds of thousands of near-duplicate listings, and that's exactly the segment Google's 2024 policies cut. If they still exist at scale, the number could be 2.5M.
- **"How many of those apps are games?"** About 10 to 15% by count (~200K to 300K), but games are a much larger share of spend.
- **"How would you estimate it if you couldn't think about publishers?"** Demand side: ~3B devices × ~40 apps installed each, with heavy overlap; then work out how many distinct apps are needed to cover the long tail. It's messier, which is why I'd lead with supply.

---

## Connect to my shipped work

I saw the same shape on M365 Copilot mobile. The question was why agent usage was low, and the answer wasn't "we need more agents": customer-built agents retained at 31% vs 22% for Microsoft's own, but they were buried a few taps deep. Making the right agents easy to reach (pinning, sharing, widgets) took agent weekly users from 8K to 45K. Same lesson as Play: once there's enough supply, the leverage is in access and discovery, not catalog size.
