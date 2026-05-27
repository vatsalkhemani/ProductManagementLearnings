# Improve: Google AI Overviews

## Question
How would you improve Google's AI Overviews (the AI-generated summary at the top of search results)?

## Structure
Clarify > Goal > User Segments > Current Gaps > Prioritize > Solutions > Metrics > Risks

---

## Clarify

- **Surface in scope**: AI Overviews on Google Search — the AI summary that appears above the blue links on certain queries. Not Gemini standalone, not Search Generative Experience as a separate product.
- **Goal**: I'll assume the brief is "make AI Overviews more trusted and more useful," not "increase coverage" — coverage is partly a strategic decision Google makes against publisher ecosystem health.
- **Tension to name upfront**: AI Overviews compete with Google's own publisher ecosystem. The ideal improvement keeps publishers in the value chain, not cuts them out.

---

## Goal

Make AI Overviews the answer users *trust first* on factual, multi-source queries — while keeping the publisher ecosystem viable enough that the underlying web stays good.

The honest current state: AI Overviews are inconsistent. Some queries get good answers; some get viral wrong answers ("glue on pizza"). Users have started to distrust them, which is a quiet existential problem for Search.

---

## User Segments by query intent

| Intent | What the user wants | Is an Overview the right answer? |
|---|---|---|
| **Fact lookup** ("how tall is Mt. Everest") | One verified answer | Yes — but the user already knew this; small win |
| **Synthesis** ("compare React vs Vue for a small team") | Multi-source summary | Yes — biggest unlock |
| **How-to** ("how to fix a leaky faucet") | Step-by-step | Mixed — risk of bad steps; publisher loss |
| **Health / legal / finance** ("is X safe to take with Y") | Authoritative + cautious | Mostly no — refer to authoritative sources |
| **Local / transactional** ("Italian restaurants near me") | Map + list | No — Overviews don't help here |
| **Navigational** ("Facebook login") | Single link | No — Overviews are noise |

**Prioritize: Synthesis queries.** Largest gap between current Google experience and what a user actually wants. Publisher impact is real but mitigable through citation density. This is where AI Overviews earn their place.

---

## Current Gaps (Synthesis queries)

1. **Hallucinated facts.** Famous failure modes (glue, rocks) made news. Even outside extreme cases, factual drift erodes trust.
2. **Citation opacity.** Sources are listed but not tied claim-to-source. User can't tell which sentence came from where.
3. **No "freshness" signal.** A 2019 article and a 2025 article are weighted equally — bad for time-sensitive synthesis.
4. **No "consensus" signal.** When sources disagree, the Overview picks one without saying so.
5. **Generic, not segmented.** A query about "best laptop for college" returns the same answer for an engineering student and a film major.

**Top two:** claim-level citation (the trust mechanism) and consensus signal (the honesty mechanism). Hallucinations are downstream of both.

---

## Solutions

### Solution 1: Claim-level inline citation

Every assertion in the Overview gets a hover citation tied to the specific paragraph in the source. Not a list of 5 URLs at the bottom — a citation per claim. User hovers a sentence, sees the source paragraph that backs it.

Two design moves:
- If a sentence can't be cited cleanly, it's removed from the Overview. The model is constrained to the "show your work" mode.
- Publisher attribution is visible inline, which preserves traffic value to publishers (this is the ecosystem-health argument).

### Solution 2: Consensus / disagreement signal

When sources agree, surface it briefly ("Most reviewers agree…"). When they disagree, surface that explicitly ("Sources are split: some say X, others say Y"). The Overview becomes a *map of the discourse*, not a single voice claiming authority.

This is the move that buys trust on synthesis queries.

### Solution 3: Conservative coverage gate

For health, legal, finance, news-breaking — don't generate an Overview. Surface authoritative source links instead. The current product casts too wide a net and pays for it in viral failures.

A simple intent classifier routes risky queries to traditional results. Lower coverage on the categories where Google can't afford to be wrong.

---

## Prioritization

| Solution | Effort | Impact | Risk |
|---|---|---|---|
| Claim-level citation | M | High (trust) | Eng complexity on attribution |
| Consensus signal | M | High (honesty) | UI noise if overused |
| Coverage gate | S | High (avoids existential risk) | Defensive, not user-positive |

Ship Solution 3 immediately — it's a backstop. Solution 1 over the next quarter as the trust unlock. Solution 2 alongside Solution 1.

---

## Success Metrics

**North Star**: Trusted answer rate — % of synthesis-intent queries where the user (a) sees the AI Overview, (b) doesn't click a follow-up search to verify, and (c) doesn't bounce to another source within 30 seconds. This is the closest behavioral proxy to "the user trusted this answer."

**Supporting metrics**:
- Citation click-through rate (signal: users are still able to verify, and publishers get traffic)
- % of synthesis queries that show an Overview (coverage)
- Time-to-task-completion on synthesis queries
- "Helpful" rating in feedback widget
- Hallucination report rate

**Quality / guardrails**:
- Factual accuracy on claim-level eval set (gold-labeled by domain experts)
- Citation correctness (does the cited paragraph actually support the claim?)
- Publisher traffic delta on Overview-shown queries (ecosystem health)
- Coverage rate on health / legal / finance (must stay near zero)
- Viral failure incidents (hard guardrail; one per quarter is too many)

---

## Risks

| Risk | Mitigation |
|---|---|
| Publishers sue over content use | Claim-level citation drives traffic back; data licensing where needed; legal posture must include attribution |
| Coverage gate makes the product feel less capable | Reframe as "we show the authoritative source for medical questions" — a feature, not a limitation |
| Consensus signal becomes noise on every query | Show only when sources actually disagree; threshold-gated |
| A new viral hallucination breaks trust again | Coverage gate + claim-level citation + faster takedown when reported |

---

## Wrap-up

AI Overviews have a trust problem, not a capability problem. The fix is to constrain the product where it's risky (coverage gate on health / legal / finance), show the work where it's helpful (claim-level citation), and be honest where sources disagree (consensus signal). North Star is trusted answer rate — a behavioral measure of trust, not an engagement metric. The hardest design constraint is publisher health: Overviews can't strip-mine the open web or the whole ecosystem collapses, and Search depends on that ecosystem to feed the model the next quarter's data.
