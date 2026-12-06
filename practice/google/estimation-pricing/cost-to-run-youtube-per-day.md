# Estimate how much it costs to run YouTube for a day.

## The answer in one breath

I'd split it into the machine (storage, compute, bandwidth), the people, and creator payouts as a separate line, because payouts behave like revenue share, not like running costs. The machine plus the people comes to roughly **$20M a day (about $7B a year)**, and bandwidth is the biggest infrastructure line. Creator and rights payouts add another **$70M to $80M a day**, so "all in" YouTube costs about $100M a day. The product takeaway: a watch hour costs under a cent to serve and earns roughly 6 to 12 cents in ads, so YouTube's economics are decided by ad yield and payouts, not by servers.

---

## 1. Clarifying questions

- **Which YouTube?** Main YouTube (long form, Shorts, Music, Premium). I'll exclude YouTube TV, whose big cost is content licensing like NFL Sunday Ticket (roughly $2B a year), and say so.
- **Cost to whom?** Google's internal cost, not retail cloud prices. Google owns its data centers, network, and video chips, which changes the answer by 5 to 10x.
- **Operating cost or cash?** Operating cost per day, with hardware amortized into the per-GB and per-hour rates.
- **Payouts?** Separate line. They scale with revenue, so mixing them with infrastructure hides what's actually expensive to run.

---

## 2. Approach and top-line equation

Bottom-up, from two usage numbers I trust: hours uploaded and hours watched.

**Daily cost = Storage + Compute (transcoding + serving) + Bandwidth + People**, and separately, **Payouts**.

Two anchors:
- **Uploads:** the last public figure was about 500 hours per minute, which is 720K hours a day. I'll round up to **750K hours a day** for Shorts growth.
- **Watch time:** the last company-wide figure was about 1B hours a day (2017), but YouTube said in 2025 that TVs alone now pass 1B hours a day, so the real total is likely 2B+. I'll build on **1B hours a day** to keep the math simple, then double the usage-driven lines (see the follow-ups).

---

## 3. Estimation tree

### A. Storage

| Component | Estimate | Logic |
|---|---|---|
| Library size | ~2B hours | ~270M hours uploaded a year today; growth means roughly 8 "years at today's rate" in total |
| Bytes per stored hour | ~5 GB | Every video is kept in a ladder of resolutions and codecs. Most uploads are phone 1080p; 4K is a small share but huge |
| Redundancy overhead | ×1.5 | Erasure coding across data centers, not three full copies |
| Total | ~15 EB | 2B × 5 GB × 1.5 |
| Internal cost | ~$0.002 per GB per month | Mostly cold disk; popular videos are served from edge caches, not from storage |
| **Storage per day** | **~$1M** | 15B GB × $0.002 = $30M a month |

### B. Compute

| Component | Estimate | Logic |
|---|---|---|
| Transcoding | ~$0.5M a day | 750K hours × ~$0.60 per hour to encode the full ladder in H.264, VP9 and AV1. Google built its own video transcoding chips because this was getting expensive on CPUs |
| Serving and ML | ~$2.5M a day | Every watch hour triggers ~10 to 20 calls: recommendations, search, ad auctions, Content ID, safety classifiers, auto captions. ~$0.0025 per watch hour × 1B |
| **Compute per day** | **~$3M** | |

### C. Bandwidth (the big one)

| Component | Estimate | Logic |
|---|---|---|
| Average data per watch hour | ~1.5 GB | Phones at 480p to 720p use ~0.5 to 1 GB an hour. TVs at 1080p to 4K use 3 to 7 GB. TV is now a large and growing share, so I'll blend to 1.5 GB |
| Data served per day | ~1.5 EB | 1B hours × 1.5 GB |
| Internal cost per GB | ~$0.0015 | Google Global Cache boxes sit inside ISPs, and Google runs its own backbone, so most traffic never touches paid transit |
| **Bandwidth per day** | **~$2M to $3M** | At retail CDN prices ($0.005 to $0.01 per GB) this would be $7M to $15M a day, which is exactly why Google built the edge network |

### D. People

| Component | Estimate | Logic |
|---|---|---|
| YouTube employees | ~10K at ~$350K fully loaded | Engineering, product, sales, partnerships, policy |
| Content reviewers | ~10K contractors at ~$50K | Google publicly committed to thousands of reviewers years ago |
| **People per day** | **~$11M to $12M** | ~$3.5B + ~$0.5B a year, over 365 |

### E. Payouts (separate line)

YouTube said it paid creators, artists and media companies more than $100B over the four years from 2021 (announced September 2025). It's grown since: ad revenue is running at ~$45B a year (Q3 2026 ads were $11.2B), long-form creators get ~55% of ad revenue on their videos, Shorts creators ~45% of their pool, and music labels take a large share of Music and Premium. That lands around **$27B a year, or $70M to $80M a day**.

---

## 4. Calculate

| Line | Per day | Per year |
|---|---|---|
| Storage | ~$1M | ~$0.4B |
| Compute | ~$3M | ~$1.1B |
| Bandwidth | ~$2.5M | ~$0.9B |
| People | ~$12M | ~$4.3B |
| **Running YouTube** | **~$20M** | **~$7B** |
| Payouts | ~$75M | ~$27B |
| **All in** | **~$95M to $100M** | **~$35B** |

---

## 5. Sanity check

- **Against revenue.** YouTube ads are ~$45B a year plus subscription revenue (150M Music and Premium subscribers including trials, so plausibly $10B to $15B). That's ~$150M to $165M a day of revenue against ~$100M of cost. A healthy but not crazy margin, which matches how people talk about YouTube.
- **Against Alphabet capex.** Alphabet guided to roughly $195B to $205B of capex for 2026, overwhelmingly AI data centers and TPUs. My infrastructure total is ~$2.5B a year of operating cost, implying a few billion dollars of installed video hardware. That's a small slice of one year of Alphabet capex, which is right: YouTube runs on a mature, depreciated stack. If I'd landed at $100M a day for infrastructure alone (~$36B a year), YouTube would be eating nearly a fifth of Alphabet's entire 2026 capex budget, and that's clearly wrong.
- **Against the internet.** Sandvine has put YouTube at about 11% of global downstream traffic (2022 data), one of the top two or three traffic sources. 1.5 EB a day is plausible for that share, though this is the loosest of the checks.
- **Confidence:** medium on infrastructure (each line could be 2x off), high that payouts dominate.

---

## 6. What the number means for the product

1. **A watch hour costs under a cent to serve and earns ~6 to 12 cents in ads** ($123M of daily ad revenue over 1B to 2B hours). Infrastructure is not the constraint on growth. Ad yield and payout terms are.
2. **Bandwidth is the infra line worth fighting for.** A 30% bitrate saving from wider AV1 use on TVs is worth ~$0.75M a day, about $270M a year. That's a real roadmap item for the playback team.
3. **Storage is so cheap that keeping every video forever is correct.** The long tail is a moat, and deleting old content to save money would be a bad trade.
4. **The new cost line is AI.** Auto-dubbing, Gemini summaries on videos, and AI-generated Shorts tools add per-view and per-upload compute. That's the line I'd watch grow fastest, and the reason Google's own inference chips (Ironwood, TPU 8i) matter to YouTube, not just to Cloud.

---

## Likely follow-ups

- **"What if watch time is 2B hours a day?"** That's likely closer to today, given TVs alone pass 1B hours a day. Bandwidth and serving roughly double, so running cost goes to ~$25M a day. People don't scale with views, so the total moves less than you'd think.
- **"Why are people more expensive than machines?"** Because Google's per-unit infra costs are tiny after a decade of custom hardware and edge caching. At retail cloud prices the machine would be ~$30M to $40M a day and would dominate.
- **"How would you cut cost 20%?"** I wouldn't start with infra. 20% of running cost is ~$4M a day, and payouts are 4x bigger, but those are a deliberate creator-trust choice. On infra, codecs and smarter caching of Shorts at the edge are the levers.
