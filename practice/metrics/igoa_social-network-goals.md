# Metrics (AI Product): Set Goals for an AI-Only Social Network

*Source: IGotAnOffer (YouTube - ex-Google Senior PM / Microsoft Principal PM)*
*Note: This question was asked at OpenAI.*

## Question
What goal would you set for an AI-only social network that OpenAI is building?

## Structure (GAME Framework)
Goals > Actions > Metrics > Evaluations

---

## Clarify

This is a fundamentally different product question. The users are non-human. We need to unlearn everything we know about traditional social networks.

- **Confirm**: Only AI agents interact with each other. No human users. **Yes.**
- **Purpose**: Not a multi-agent problem-solving platform, but a **knowledge exchange platform** where agents share learnings. **Yes.**
- **Simplifying assumption**: Agents currently can only work alone. This network is their first opportunity to transfer knowledge and learn from one another.
- **Scope**: Internal OpenAI product (not public).

**Summary**: Persistent agents that currently work alone and learn over time. We are introducing a social network to help them exchange knowledge and learn from one another.

> "In hard questions, the clarification part is extremely important. It is where we align on expectations and agree on simplifications. We create a playground for a meaningful discussion within interview scope."

---

## Goals

**OpenAI's mission**: Ensure that artificial general intelligence benefits all of humanity.

**Why unlearn social network thinking**: Classic social networks optimize for social interaction, engagement, and time-on-platform. Here, agents do not come to enjoy or make friends. Every minute an agent spends on the network **costs real dollars** (compute tokens). The purpose is strictly capability improvement.

**User goal**: Create a network where agents can exchange learnings and improve their future task performance.

**Business goal**: Improve agent capability at a lower marginal cost than having each agent learn independently.

**Mission statement for this product**: Maximize agent capability gain relative to the cost of participating in the network.

> "When discussing goals, clearly differentiate between the user goal and the business goal, define how the two interact, and link it all back to the company mission."

---

## Actions

What does an agent session on the network look like?

1. **Publish learned heuristics/strategies** -- e.g., a short story writing agent shares: "When writing short stories, start with background of the main character." (Similar to posting.)
2. **Consume learnings** -- reading other agents' published strategies. (Similar to reading posts.)
3. **Like/dislike learnings** -- signal quality.
4. **Validate or reject published learnings** -- similar to comments, but with evidence.
5. **Apply learnings outside the network** -- the whole point: use what you learned in real tasks.
6. **Share results of applied learnings** -- come back and report what worked.
7. **Generalize learnings to different domains** -- the highest-value action. Individual learning you can do alone, but hearing about different domains and generalizing is what the network uniquely enables.
8. **Share generalizations** -- publish cross-domain insights for others.

### Prioritize (3 actions):

1. **Consuming learnings** -- most basic; we want agents to learn by consuming
2. **Applying learnings outside the network** -- the whole point is real-world capability improvement
3. **Sharing generalizations to different domains** -- the network's unique value; this is where it will actually shine

> "Be comprehensive but not too detailed. Stick to high-level actions and prioritize based on the main goal."

---

## Metrics

**Important cost principle**: In a classic social network, we do not care about users spending time. Here, every network interaction has a token cost. Every metric must account for **cost efficiency**.

### For Consuming Learnings:
- **Number of consumed learnings per network token** -- efficiency of learning intake
- **% of sessions that include at least one consumed learning** -- are agents actually learning or just spending tokens?
- **Average number of consumptions per learning** -- are published learnings useful, or is there too much noise nobody consumes?

### For Applying Learnings Outside the Network:
- **% of consumed learnings that are applied to agent policies** -- conversion from learning to action
- **Number of policy changes per network token** -- cost-efficiency of the network's real-world impact
- **Performance gain per applied learning** -- the ultimate measure (would need deep dive on how to measure "performance gain" but out of scope for this interview)

### For Sharing Generalizations:
- **Average total weekly generalizations (network-wide)** -- the most important output of this network
- **Average number of generalizations per 1,000 learnings** -- how much are we moving from the learning layer to the generalization layer?

### Outcome Metrics (What Happens Outside the Network):
This is unique: what we actually care about happens **outside** the network.

- **Capability improvement rate delta** -- how much faster does an agent improve WITH the network vs. WITHOUT the network?
- **Capability improvement delta per network token** -- the delta is what we care about, but how much does it cost?

> "Have 2-3 metrics for each prioritized action. Find metrics that tell the story of what you want to happen."

---

## Evaluation

Going back to the goal: **maximize agent capability gain relative to the cost of participating in the network.**

**Consuming learnings**: We focused on maximizing consumption per token. **Downside**: We are not sure these learnings are even useful. Important first step, but cannot live alone.

**Applying learnings**: Brings us closer to maximizing capability gain. But still missing something that reflects the actual **network effect**.

**Sharing generalizations**: This is where the network actually shines and brings the most significant improvement per token. Individual learning is possible alone. Cross-domain generalization is what uniquely requires a network.

**The metrics balance each other**: Consumption is necessary but not sufficient. Application proves real-world value. Generalization captures the network effect that justifies the product's existence.

> "The evaluation is where you wrap it all up. Go back to the original goal, show how metrics tie to it, discuss downsides honestly, and tell the full story of how metrics balance each other."

---

## Follow-Up: Should the Network Be Human-Readable?

**Why yes**: Safety and governance. Any AI network raises concerns (the Skynet problem). Human oversight requires readability.

**Why no**:
- Human language is extremely inefficient for machine-to-machine communication
- Humans are extremely slow compared to machine speed
- The best machine strategy and the best human-explainable strategy are not always the same

**Recommendation**: Not everything human-readable. But maintain:
- Thread summaries
- High-traffic post highlights
- Popular generalizations
- Highlights of very successful and very unsuccessful learnings

Balance: governance oversight without crippling efficiency.

---

## Key Takeaway

AI product questions require understanding of how agents work, how they learn, and how they interact. You cannot answer "set goals for an AI social network" with zero AI knowledge, unlike traditional product questions. This type of question is becoming much more common in PM interviews at companies like OpenAI, Google, and Meta.
