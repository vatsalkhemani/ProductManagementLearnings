# Design a Product to Encourage Voting

---

## 1. Clarifying Questions

Before jumping in, I want to make sure I scope this correctly:

1. **Who is building this?** A civic tech nonprofit (like Vote.org), a social media platform adding a feature (like Instagram or Snapchat), or a government agency? I will assume a **civic tech nonprofit** building a standalone product, since that gives us the most design freedom without platform constraints.
2. **What geography?** US elections specifically, or global? I will assume **US elections** -- the system is complex enough to warrant focused design (primaries, midterms, local ballots, etc.).
3. **Which elections?** Federal only, or all the way down to local (school boards, ballot measures)? I will assume **all levels** -- local elections often have the worst turnout and the most direct impact on daily life.
4. **What is the timeline?** Are we designing for the next election cycle (6-12 months) or a long-term platform? I will assume **long-term platform** that launches in time for the next major cycle.
5. **What does "encourage" mean?** Increase registration, increase turnout among registered voters, or both? I will focus on **increasing actual turnout** -- getting people who could vote to actually show up.

---

## 2. Mission and Goal

**Mission:** Make every eligible citizen feel confident and motivated enough to cast an informed vote in every election that affects them.

**Goal for this answer:** Increase voter turnout among young Americans (18-25) by reducing the information gap that prevents them from feeling ready to vote.

---

## 3. User Segments

| # | Segment | Description | Turnout Gap | Reachability via Product | Prioritization |
|---|---------|-------------|-------------|--------------------------|----------------|
| 1 | **Young new voters (18-25)** | First-time or early voters, digitally native, consume information through social media and short-form content | Largest -- eligible turnout hovers around 50% in presidential years, drops to ~20% in midterms | Highest -- lives on mobile, responds to social formats, open to new products | **Chosen** |
| 2 | Middle-aged voters (35-55) | Generally higher turnout, established habits, already follow news | Moderate | Medium -- harder to change entrenched behavior | Deprioritized |
| 3 | Elderly voters (65+) | Highest turnout rates across all election types | Smallest | Low -- barriers are accessibility (mobility, tech literacy), not information | Deprioritized |

**Why young voters:** They have the largest gap between eligibility and actual turnout, and research consistently shows the reason is not apathy. Young people care about issues. The barrier is feeling uninformed and overwhelmed by the complexity of ballots -- especially down-ballot races. This is a problem a product can solve. And if we build the habit now, it compounds for decades.

---

## 4. Pain Points

Let me walk through the journey a young voter goes through leading up to an election:

| # | Journey Stage | Pain Point | Severity |
|---|---------------|------------|----------|
| 1 | **Becoming aware an election is happening** | Many young people do not know there is an election until it is almost too late, especially for midterms and local races | High |
| 2 | **Understanding what is on the ballot** | Ballots have dozens of races and propositions -- candidates for city council, state judges, bond measures. It feels impossible to research all of them | Very High |
| 3 | **Forming opinions they trust** | News sources feel biased. Googling a candidate returns partisan content. Young voters do not trust that they can get neutral information | High |
| 4 | **Figuring out logistics** | Registration deadlines, polling locations, ID requirements, early voting windows | Medium -- increasingly solved by existing tools and mail-in voting |
| 5 | **Actually showing up** | Day-of friction: time off work, transportation, long lines | Medium -- real but secondary to motivation |

---

## 5. Prioritize Pain Points

**Top pain point: #2 -- Understanding what is on the ballot.**

This is the real blocker. Most young people do not vote because they feel uninformed, not because they do not care. When you ask a 22-year-old why they did not vote, the most common answer is some version of "I didn't know enough about the candidates." The ballot is overwhelming -- 15+ races, propositions written in legalese, judges nobody has heard of. The cognitive load of researching all of it is enormous, so people just skip the whole thing.

**Secondary pain point: #1 -- Becoming aware an election is happening.** If you do not know there is an election next Tuesday, nothing else matters. This is especially true for off-cycle and local elections.

Solving #2 also partially addresses #3 (trust) -- if the information feels neutral and clear, the trust problem diminishes.

---

## 6. Solutions

| # | Solution | How It Works | Potential Issues |
|---|----------|--------------|------------------|
| 1 | **Ballot Breakdown Stories (Instagram/TikTok distribution)** | Short, visual, non-partisan summaries of every race and measure on a user's specific ballot. Delivered as Instagram Stories and TikTok-style cards -- swipeable "What's on your ballot" format. Users enter their address, get a personalized ballot guide in digestible 15-second cards. Shareable to normalize political awareness among friend groups. | Depends on platform algorithms for reach. Maintaining strict non-partisanship is hard. Content creation for every local race at scale is a massive lift. |
| 2 | **Politician Track Record Dashboard** | A searchable database showing what elected officials promised vs. what they delivered. "Your representative voted YES on X, NO on Y." Think of it like a performance review for politicians -- clear, factual, no editorializing. Users look up their district and see a scorecard. | High effort to build and maintain. Data sourcing for local officials is patchy. Could still be perceived as biased depending on which votes are highlighted. |
| 3 | **Friends Voting Feed (Social Proof Engine)** | Anonymous polling within friend groups connected through contacts or social accounts. Shows "8 of your friends plan to vote Tuesday" and "60% of your friend group has already looked at their ballot." No individual vote disclosure -- just aggregate social proof. Research shows knowing your peers are voting is one of the strongest predictors of your own turnout. | Privacy is critical -- any perception of exposing how someone votes kills trust. Requires network effects to be useful. Cold start problem. |

---

## 7. Prioritize and Pick

|  | **Low Complexity** | **High Complexity** |
|--|-------------------|---------------------|
| **High Impact** | **Ballot Breakdown Stories** | Politician Track Record Dashboard |
| **Low Impact** | -- | Friends Voting Feed |

**Winner: Ballot Breakdown Stories (Solution #1)**

Here is why:

- **Impact is highest** because it directly solves the core pain point. The number one reason young people skip voting is "I don't know enough." This puts a personalized, digestible ballot guide in their hands through channels they already use every day.
- **Complexity is lowest** relative to the other options. We need ballot data (available through civic data APIs like Google Civic Information or BallotReady), a content team to write plain-language summaries, and a distribution pipeline to social platforms. No cold start problem, no network effects required.
- **Distribution is built in.** We do not need people to download a new app. We meet them on Instagram and TikTok, where young voters already spend hours daily. Sharing a story normalizes civic engagement without being preachy.
- **The other solutions are strong complements for V2.** The Track Record Dashboard adds depth for engaged users. The Social Proof Engine adds motivation once we have a user base. But for launch, Ballot Breakdown Stories is the clearest path to moving the turnout needle.

---

## 8. Success Metrics

| Metric | Formula | What It Captures |
|--------|---------|------------------|
| **North Star: Informed Voter Rate** | (Users who viewed their full personalized ballot guide) / (Total users who entered their address) | Whether we are actually solving the information gap -- the core problem |
| **Reach** | Total unique users who saw at least one Ballot Breakdown Story | Top-of-funnel awareness -- are we getting in front of young voters? |
| **Ballot Completion Rate** | (Users who swiped through all cards in their ballot guide) / (Users who started) | Content engagement -- is the format working, or are people dropping off? |
| **Share Rate** | (Users who shared a story to their own feed or sent to a friend) / (Users who viewed) | Organic distribution and social normalization of voting |
| **Voter Registration Clicks** | Clicks on "Register to Vote" CTA / Total users | Are we converting awareness into action for unregistered users? |
| **Self-Reported Turnout** | (Users who confirmed "I voted" post-election) / (Total users who viewed their ballot guide) | Closest proxy to real-world impact -- did our product translate to actual votes? |
| **Guardrail: Perceived Bias Score** | % of user survey respondents rating content as "neutral" or "slightly biased" (target >85% neutral) | If users perceive partisanship, trust collapses and the product dies |
| **Guardrail: Misinformation Flags** | Number of fact-check complaints or corrections per 1,000 stories published | Ensures content accuracy -- one viral mistake could destroy credibility |

---

## 9. Risks and Launch Approach

### Risks

1. **Political bias perception.** Even if the content is objectively neutral, any perceived slant -- in word choice, which issues get emphasized, which candidates get more screen time -- could destroy trust and invite political backlash. **Mitigation:** Establish a non-partisan editorial board with reviewers across the political spectrum. Use a standardized template for every candidate and measure (same structure, same word count, same tone). Publish the editorial methodology transparently. Run bias audits with diverse focus groups before each election cycle.

2. **Misinformation risk at scale.** Covering every local race across the country means thousands of pieces of content. Errors in even one race could go viral and undermine the entire platform. **Mitigation:** Use verified civic data APIs as the source of truth. Implement a two-person review process for every published card. Build a rapid correction pipeline with clear "we got this wrong, here's the fix" communication. Start with a limited number of states and expand as the editorial process matures.

### Launch Approach

**Phased rollout, not a big bang.**

- **Phase 1 (Pilot -- 2 states, 1 election cycle):** Launch in two states with upcoming elections. Focus on college campuses and urban areas with high concentrations of 18-25 year olds. Instagram Stories only. Measure Informed Voter Rate, Ballot Completion Rate, and Perceived Bias Score. Goal: validate the content format works and bias scores stay above 85% neutral.
- **Phase 2 (Expand -- 10 states):** Add TikTok distribution. Introduce the share mechanic. A/B test card length (10-second vs. 20-second summaries), card order (top-of-ballot first vs. most-contested races first), and CTA placement for voter registration.
- **Phase 3 (National):** Full US coverage. Begin layering in V2 features (Track Record Dashboard for power users, Social Proof Engine for friend groups). Partner with universities and civic organizations for distribution.

---

## Wrap-Up

Young voters do not skip elections because they are apathetic -- they skip because the ballot is overwhelming and they do not feel informed enough to make choices they trust. Ballot Breakdown Stories solve this by putting personalized, non-partisan, bite-sized ballot guides directly into Instagram and TikTok feeds where young people already spend their time. The key to making this work is ruthless neutrality in the content and a phased rollout that lets us prove the format before scaling nationally.
