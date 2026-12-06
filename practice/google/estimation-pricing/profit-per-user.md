# Pick a product and tell me how you'd increase its profit per user.

## The answer in one breath

I'd pick **Google One**, because it's a clean subscription business where both sides of the equation move: price tiers on the revenue side, and storage plus Gemini inference on the cost side. Profit per user is roughly $4 a month today on my estimate, and the biggest swing is the AI Pro tier, which has the highest revenue per user but also the most volatile cost. My pick is a two-part play: **turn the "storage full" moment into an AI Pro upgrade instead of a cheap storage bump**, and **route Gemini requests to the cheapest model that passes the quality bar**, which together could add roughly $0.80 to $1 of monthly profit per user, about 20 to 25%. North star: contribution profit per paying user per month, with churn and Gemini answer quality as guardrails.

---

## 1. Clarifying questions

- **Why Google One?** It has ~150M subscribers (Google's last standalone figure, May 2025), a tier ladder, and real per-user costs. Search or YouTube profit per user is dominated by ad auctions, where a PM has fewer clean levers.
- **Profit meaning?** Contribution profit per paying subscriber per month: revenue minus the costs that scale with each user (storage, inference, payment fees, support). Not fixed R&D.
- **Time horizon?** 12 to 18 months, so I care about lifetime value, not just this month.
- **Constraint?** No tricks that raise churn or feel like dark patterns. Storage is people's family photos; trust matters more than any one quarter.

---

## 2. Top-line equation

**Profit per user = ARPU − (storage cost + inference cost + payment fees + support) per user**

And because this is a subscription, the real target is **profit per user per month × average months subscribed.**

---

## 3. Today's economics (my estimate)

### Revenue

| Tier | US price | Share of subs (assumed) | Contribution to ARPU |
|---|---|---|---|
| 100 GB | ~$2 | ~55% | ~$1.10 |
| 2 TB | ~$10 | ~30% | ~$3.00 |
| Google AI Pro (5 TB + Gemini) | ~$20 | ~15% | ~$3.00 |
| **Gross ARPU** | | | **~$7.10** |
| Less free trials and promos (Pixel, students) | | | **~$6 effective** |

(For simplicity I fold the $4.99 AI Plus tier, 400 GB plus basic Gemini, into the lower tiers.)

### Cost to serve

| Cost | Per user per month | Logic |
|---|---|---|
| Storage | ~$0.65 | Users fill well under their cap (100 GB tier ~60 GB used, the bigger tiers ~400 GB). At ~$0.003 per GB per month internal cost for warm, replicated storage |
| Gemini inference | ~$0.60 blended | AI Pro users average maybe ~$4 a month, but it's a heavy tail: a power user running Deep Research and video generation daily can cost $20+ |
| Payment fees | ~$0.20 | Subscriptions bought on iPhone pay Apple 15 to 30%; Android and web are mostly in-house |
| Support and overhead | ~$0.30 | |
| **Profit per user** | **~$4.20** | |

**What jumps out:** storage is cheap and predictable. Inference is small on average but has the widest spread and grows fastest as Gemini gets more capable. And AI Pro users bring ~2x the revenue of a 2 TB user, so the tier mix matters more than any cost line.

---

## 4. Revenue levers

| # | Lever | How it works | Size |
|---|---|---|---|
| R1 | **Storage-full upgrade to AI Pro** | When a 100 GB user hits full, today's prompt mostly offers the next storage step. Instead lead with AI Pro: "5 TB plus Gemini that can find any photo, summarize your inbox, plan the trip." Make 2 TB the comparison, not the default | Biggest. Storage-full is the moment people are already deciding to pay more |
| R2 | **Trial-to-paid on AI Pro** | Pixel and student trials give AI Pro free for months. Show what Gemini did for them during the trial ("you used it 40 times") before the trial ends | High; trials are a large share of AI Pro users |
| R3 | **Annual and family plans** | Annual plans cut churn; family plans make one subscription stick to a whole household | Raises lifetime, not monthly ARPU |
| R4 | **Bundles** | YouTube Premium plus AI Pro, or Pixel plus AI Pro on financing | Raises retention more than price |

## 5. Cost levers

| # | Lever | How it works | Size |
|---|---|---|---|
| C1 | **Model routing** | Most Gemini requests ("rewrite this email") don't need the biggest model. Send them to Gemini 3.8 Flash and reserve the top model for hard reasoning. Cache common requests | Could cut inference per AI Pro user 30 to 50% |
| C2 | **Cheaper inference hardware** | Shift serving to TPU 8i, the inference-specific chip | Lowers cost per token over time; mostly an infrastructure win the PM benefits from |
| C3 | **On-device for simple tasks** | Run summaries and smart replies on Gemini Nano on Pixel and recent Android phones | Zero marginal cost for those calls |
| C4 | **Billing steering** | Make web and Android sign-up the easiest path where rules allow | Small, but pure margin |

---

## 6. Prioritize and pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | **R1: storage-full to AI Pro** | **C1: model routing** |
| **Low impact** | C4: billing steering | C3: on-device |

**Pick: R1 plus C1.** They work together. R1 moves more people into the tier with the most revenue; C1 makes sure those people are profitable once they're there. Doing R1 alone would grow revenue and inference cost together; doing C1 alone saves money on a tier that isn't growing.

**Rough size:** if R1 moves the AI Pro share from 15% to 20% of subscribers (half from the 100 GB tier, half from 2 TB), blended ARPU rises ~$0.70 (2.5% × $18 + 2.5% × $10), or ~$0.50 after the new AI Pro users' extra inference. If C1 cuts AI Pro inference ~40% on a 20% share, that's another ~$0.30 across the base, and more as the share grows. **~$0.80 to $1 more profit per user per month**, roughly 20 to 25% on ~$4.20.

---

## 7. Wild card: Gemini cleans up your storage

Counterintuitive for a business that makes money when storage fills up: give AI Pro users a Gemini that tidies their Photos and Drive. It finds the 400 near-duplicate burst shots, blurry pictures, old screenshots and huge forgotten video files, and offers to clear them in one tap, explained in plain language ("I found 38 GB of screenshots from 2021").

Why it could raise profit, not lower it: (1) it cuts Google's own storage cost on the heaviest users; (2) the main reason people churn from storage plans is that they feel trapped paying for clutter, and this flips that feeling into "Google is looking after my stuff"; (3) as an AI Pro feature, it gives 2 TB users a reason to move up. Google already has the pieces: Photos groups similar shots and spots blurry ones, and Gemini can explain the choices. The risk is obvious: deleting something someone loved. So everything goes to a 60-day recoverable bin and nothing is deleted without a tap. **What I'd ship first:** the scan and the report ("here's what's taking your space"), with no deletion, to measure whether people engage before automating anything.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **North star: contribution profit per paying user per month** | (Revenue − storage − inference − payment fees − support) / paying users | Captures both sides |
| Storage-full upgrade rate | Users upgrading within 14 days of storage-full / users who hit storage-full | R1 working |
| AI Pro share of subscribers | AI Pro subs / all paying subs | Tier mix |
| Inference cost per AI Pro user | Monthly inference cost / AI Pro users | C1 working |
| Trial-to-paid conversion | Trials converting to paid / trials ending | R2 |
| **Guardrails** | | |
| Monthly churn by tier | Cancellations / subscribers at start of month | Upsell must not push people out |
| Gemini answer quality after routing | Thumbs-up rate, task success, and offline eval scores on the routed traffic | Cheaper must not mean worse |
| Upsell complaints | Support contacts or feedback mentioning pressure to upgrade | Trust check on R1 |

---

## 9. Risks and launch

- **Routing degrades quality quietly.** Users don't say "you switched me to a smaller model," they just use Gemini less. Mitigation: route only request types where offline evals show the small model matches the large one, then flight to a small share of traffic and watch the guardrails before ramping.
- **Upsell feels predatory.** The storage-full screen is a moment of frustration. Mitigation: always show the cheap option clearly, and test the framing, not just conversion.
- **Regulation.** Bundling and default-tier tactics get scrutiny in the EU. Keep tier comparisons clear.

**Launch:** test R1 as a randomized experiment on the storage-full screen (users who hit full in a given week), 4 to 6 weeks, judged on 90-day profit per user, not just upgrade rate. Run C1 in parallel behind evals.

---

## Likely follow-ups

- **"Why not just raise prices?"** Price rises are the bluntest lever and the most visible to users. Tier mix and cost to serve can add as much profit without anyone's bill going up.
- **"What if AI Pro users get more expensive as Gemini adds video and agents?"** That's the real risk to this business, so I'd set usage limits on the most expensive features within the tier (fair-use caps on video generation) and route everything else. Unlimited flat pricing on a metered cost is how AI subscriptions lose money.
- **"How do you know R1 doesn't just pull forward upgrades that would have happened anyway?"** Measure 90-day profit per user for the whole cohort that hit storage-full, treatment vs control, not just upgrades in week one.

---

## Connect to my shipped work

The routing guardrail is the part I've actually done. On Record in M365 Copilot, every model change was gated on offline evals before it shipped: a human-scored golden set, LLM judges calibrated to at least 85% agreement with humans, and a ship gate requiring statistically significant wins against the production baseline. Swapping in a cheaper model to cut cost is exactly that kind of change, and I'd gate it the same way.
