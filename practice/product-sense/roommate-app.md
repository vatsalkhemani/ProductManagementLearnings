# Design a Roommate Matching App

**"Hinge for Roommates."** Intentional matching based on compatibility, not just listings and availability.

---

## 1. Clarifying Questions

1. **Company context**: Are we building this as a startup (0-to-1) or as a feature inside an existing platform like Zillow, Apartments.com, or even Hinge?
2. **Region**: US only to start, or global? Housing norms vary a lot -- co-living is common in India, rare in suburbs of the US.
3. **Platform**: Mobile-first, or web too? Moving logistics often happen on desktop, but browsing profiles feels mobile.
4. **Revenue model**: Freemium with premium matching, or commission-based tied to lease signings?
5. **Scope**: Are we matching people who already have a place with those who need one, or also helping matched pairs find a place together?

I will assume: **standalone startup, US-focused, mobile-first, freemium model, matching people first (housing search is secondary).**

---

## 2. Mission and Goal

**Mission**: Help people find roommates they actually want to live with -- not just ones who can split rent.

**Goal**: Build a trusted matching platform that reduces roommate regret and makes moving to a new city less lonely and less risky. The primary business goal is growing a large, engaged user base in top 10 US metro areas within the first year.

---

## 3. User Segments

| # | Segment | Description | TAM | Underserved? | Alignment with Goal |
|---|---------|-------------|-----|-------------|-------------------|
| 1 | **Young professionals (22-30) relocating to a new city** | Don't know anyone locally. Need a roommate for financial AND social reasons. High anxiety about safety and compatibility. | Large -- millions relocate annually | Very underserved. Craigslist and Facebook groups are the status quo. | High -- this is the core pain. |
| 2 | Recent college grads entering workforce | First time living outside campus housing. Budget-constrained, socially motivated. | Medium | Somewhat served by university housing offices | Medium |
| 3 | Existing residents looking for a replacement roommate | Already have a place, need to fill a room fast. More transactional. | Medium | Partially served by Craigslist, SpareRoom | Lower -- less about matching, more about speed |

**Prioritized segment: Young professionals (22-30) relocating to a new city.** Largest TAM, most underserved, highest willingness to pay for trust and compatibility. They are anxious, lonely, and currently stuck with terrible options (Craigslist posts, random Facebook groups, asking friends of friends). This is where the product can create the most value.

---

## 4. Pain Points

Walking through the user journey of a young professional moving to a new city and looking for a roommate:

| # | Journey Stage | Pain Point | Severity |
|---|--------------|------------|----------|
| 1 | **Searching** -- finding potential roommates | No centralized, trustworthy platform. Options are scattered across Craigslist, Facebook groups, Reddit, and word of mouth. Hard to know who is real. | High |
| 2 | **Evaluating** -- deciding if someone is a good fit | Listings only show budget and location. No way to assess lifestyle compatibility (sleep schedule, cleanliness, social habits, guest policy). You are basically guessing. | High |
| 3 | **Meeting** -- connecting before committing | Awkward first conversations with no structure. No safety net -- you are giving your number to a stranger from the internet. | Medium |
| 4 | **Deciding** -- committing to live together | Fear of making a bad choice. No references, no background checks, no way to verify someone's identity or history. Trust gap is huge. | High |
| 5 | **Living together** -- early weeks cohabitating | Unspoken expectations surface (chores, noise, guests, shared expenses). No framework for alignment before move-in. | Medium |

**Maslow's lens on why this matters**: A roommate decision touches multiple levels of human needs simultaneously -- safety (is this person trustworthy?), shelter (can I afford this place?), belonging (will I have a friend in this new city?), financial security (will they pay rent on time?), and lifestyle fit (will we coexist well?). Most existing tools address only the financial/logistical layer and completely ignore the emotional and safety layers.

---

## 5. Prioritize Pain Points

The biggest pain points are **Evaluating (#2)** and **Deciding (#4)** -- both rooted in the same core problem: **you cannot assess compatibility or trust from a Craigslist post.**

Searching (#1) is also severe, but it is a distribution problem solved by having a dedicated platform. The deeper product challenge is: once people find each other, how do they know it is a good match?

I will design solutions around: **making compatibility visible and trust verifiable before anyone commits.**

---

## 6. Solutions

| # | Solution | How It Works | Potential Issues |
|---|----------|-------------|-----------------|
| 1 | **Compatibility-first profiles with Hinge-style prompts** | Profiles go beyond budget and location. Users answer prompts ("My morning routine is...", "On weekends you'll find me...", "My deal-breaker is..."), set weighted preferences (cleanliness, sleep schedule, guest policy, noise tolerance, pet tolerance), and get a compatibility score with every potential match. "You and Jordan are 87% compatible -- you are both early risers who work from home." | Cold start problem -- need enough profiles to generate good matches. Scores might feel reductive for nuanced compatibility. Users might game prompts to seem more appealing. |
| 2 | **Trust and safety layer** | ID verification (government ID + social media cross-check via LinkedIn/Instagram), mutual references from previous roommates or colleagues, optional background check, and a verified badge system. A "trust score" builds as users complete more verification steps. | Background checks add cost and friction to onboarding. Some users may not have prior roommate references. Privacy concerns around ID and social media linking. |
| 3 | **Guided connection flow** | After matching, the app provides a structured "Get to Know You" experience: in-app messaging with suggested conversation starters, a shared checklist of "Questions to ask before moving in together" (splitting bills, guest rules, cleaning expectations), and a video call option for remote movers. Think of it as a compatibility interview with training wheels. | Users might skip the structured flow and go straight to messaging. Hard to enforce without making the experience feel rigid. |
| 4 | **Co-living marketplace (partner model)** | Instead of just matching roommates, partner with managed co-living properties (Common, Bungalow, etc.) where the app's compatibility profiles feed into pre-matched apartment placements. All-inclusive rent, vetted residents, community events, shared spaces. Solves housing AND belonging in one product. | Capital-intensive if building properties. Partner model has margin pressure. Limited to cities where co-living exists. Premium positioning may exclude budget-conscious users. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Solution 1: Compatibility profiles** | Solution 4: Co-living marketplace |
| **Low Impact** | Solution 3: Guided connection flow | Solution 2: Full trust/safety layer |

**Winner: Solution 1 -- Compatibility-first profiles with Hinge-style prompts.**

This is the highest-impact, lowest-complexity option because it directly addresses the core pain (you cannot assess compatibility from existing tools) and it is the foundation everything else builds on. The matching algorithm and profile system are the product's core differentiator -- the "Hinge for Roommates" positioning lives or dies here.

Solution 2 (trust layer) is critical but high complexity -- it becomes the v1.1 priority. Solution 3 (guided connection) is a nice-to-have layered on after. Solution 4 (co-living) is a long-term platform play once the matching network has scale.

**MVP scope**: Profile creation with lifestyle prompts and weighted preferences, compatibility scoring algorithm, basic matching feed, in-app messaging. Ship this first, layer in verification and guided flows next.

---

## 8. Success Metrics

| Metric | Formula | What It Captures |
|--------|---------|-----------------|
| **North Star: Matches that convert to roommates** | Users who confirm they moved in together / Total matches made | Whether the product actually works -- are good matches leading to real living arrangements? |
| Match acceptance rate | Matches accepted (conversation started) / Total matches shown | Quality of the matching algorithm |
| Profile completion rate | Users with fully completed profiles / Total signups | Onboarding health -- incomplete profiles cannot be matched well |
| D30 retention | Users active on day 30 / Users who signed up on day 0 | Are people sticking around through the search process (which takes weeks)? |
| Time to first match conversation | Median days from signup to first message sent | Speed of value delivery |
| **Guardrail: Safety incidents reported** | Reports filed (harassment, fraud, fake profiles) / Total active users | Trust is existential for this product -- if this rises, nothing else matters |
| **Guardrail: Roommate churn within 3 months** | Matched pairs where one person moved out within 90 days / Total confirmed matches | Catches bad matching -- if people are leaving quickly, the compatibility scoring is failing |

---

## 9. Risks and Launch Approach

**Risks:**

1. **Safety liability**: If a user has a bad experience with a matched roommate (theft, harassment, worse), the platform faces reputational and legal risk. This is why the trust layer (Solution 2) must follow quickly after MVP.
2. **Fake profiles and scams**: Housing scams are rampant on Craigslist. Without verification, the platform inherits the same trust deficit it is trying to solve. Mitigation: require at least one social media link at signup, add photo verification early.
3. **Ghosting and low conversion**: People may browse profiles but never commit to reaching out. The stakes feel high (you are choosing someone to live with), which can cause decision paralysis. Mitigation: guided prompts, "compatibility highlights" that give users a reason to message.
4. **Cold start / network effects**: Matching platforms need density. If there are not enough profiles in a given city, the experience is empty. This is a chicken-and-egg problem.

**Launch approach:**

- **Phase 1**: Closed beta in 2-3 high-density relocation cities (NYC, SF, Austin) targeting recent job-switchers through LinkedIn ads and relocation company partnerships. Focus on profile completion, match quality, and early conversion data.
- **Phase 2**: Open launch in those cities with the trust/safety layer (ID verification, references). Measure match-to-roommate conversion rate.
- **Phase 3**: Expand to next 10 cities. Begin testing co-living partnerships as a premium tier.
- A/B test the matching algorithm weights continuously -- which compatibility dimensions actually predict successful roommate relationships?

---

## Wrap-Up

We are building "Hinge for Roommates" -- a standalone startup, mobile-first, targeting young professionals relocating to a new city. The core problem is that existing tools (Craigslist, Facebook groups) let you find a roommate but give you zero ability to assess compatibility or trust. Our solution is compatibility-first profiles with Hinge-style prompts and a matching algorithm that surfaces lifestyle alignment, not just budget overlap. We measure success by matches that convert to actual roommate arrangements, with guardrails on safety incidents and early roommate churn. Launch as a closed beta in 2-3 high-density cities, then layer in trust features and expand.
