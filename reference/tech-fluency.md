# Tech Fluency for PM Interviews

The 15-term cheat sheet plus pointers to your shipped tech work. For PM interviews that include a technical fluency check or "explain this to me."

You don't need to code. You need to:
1. Define each term in one sentence in plain English.
2. Give one example of when it matters in a product decision.
3. Be able to ELI5 the gnarlier ones.
4. Point to your own shipped artifacts that demonstrate hands-on familiarity.

For the AI-specific technical layer, see [evals-deep-dive.md](evals-deep-dive.md) and [frameworks/ai-pm-craft.md](../frameworks/ai-pm-craft.md).

---

## The 15 terms (interview-explainable definitions)

### 1. API
A contract that lets one piece of software ask another for something. *Example:* when your app shows weather, it's calling a weather service's API rather than building its own weather sensors. *PM context:* deciding whether to build a capability or call someone else's API is a build-vs-buy call.

### 2. REST vs GraphQL
Two ways to design APIs. REST has fixed endpoints (each returns a fixed shape); GraphQL lets the client ask for exactly the fields it wants. *PM context:* GraphQL reduces over-fetching on mobile (matters for data-light geographies); REST is simpler to cache.

### 3. Sync vs async
Sync = call and wait for the answer. Async = call and get the answer later. *Example:* clicking "send" on email is async — you don't watch the SMTP handshake. *PM context:* anything that touches an AI model should usually be async with optimistic UI, because model latency is unpredictable.

### 4. Latency vs throughput
Latency = how long one request takes. Throughput = how many requests per second the system can handle. *PM context:* you can usually trade one for the other. Inline AI autocomplete needs low latency (sub-200ms); a batch summarization job needs throughput.

### 5. Caching
Keep a recent answer in fast storage so you don't recompute. *Example:* when you reload a webpage, your browser cache shows it instantly. *PM context:* AI inference caching saves cost dramatically for repeated queries — but you have to handle cache invalidation when the model or context changes.

### 6. CDN (Content Delivery Network)
A network of servers around the world that store copies of your content close to users. *PM context:* matters for global products — without a CDN, users in India loading your site hit servers in Virginia, and the page is slow.

### 7. Queue
A line — first-in, first-out. Used when you can't process requests instantly. *Example:* image generation requests queue up at peak; queue length determines wait time. *PM context:* if your queue is growing faster than your processing rate, you're either under-provisioned or have a bug.

### 8. Idempotency
A request that produces the same result whether you call it once or five times. *Example:* "charge this credit card $10" must be idempotent — a network retry shouldn't charge twice. *PM context:* anytime you have user-money or user-actions, idempotency is a design requirement, not an option.

### 9. Eventual consistency
Different parts of the system might briefly disagree, but they catch up. *Example:* you change your Twitter profile pic; some followers see the new one immediately, others see the old one for a few seconds. *PM context:* eventual consistency lets systems scale; strict consistency is slower. Pick based on whether brief disagreement is acceptable.

### 10. OAuth
A standard way for apps to access your account on another service without seeing your password. *Example:* "sign in with Google" is OAuth. *PM context:* matters for integration strategy — third-party developers building on your platform live and die by your OAuth UX.

### 11. Rate limiting
Cap on how many requests a user (or app) can make in a time window. *Example:* free-tier ChatGPT users hit rate limits during peak. *PM context:* rate limits are a tool for both abuse prevention and tier differentiation (free = strict limit, paid = looser).

### 12. Vector database
A database optimized to find "similar" items, not exact matches. *Example:* "find documents that mean roughly the same thing as this query." *PM context:* this is the search layer underneath RAG. Without it, retrieval is keyword matching.

### 13. Embeddings
A way of turning words, sentences, or documents into long lists of numbers (vectors) where "similar meaning" = "vectors that are close together." *PM context:* embeddings power semantic search, recommendation, and RAG. The embedding model you pick determines what "similar" means for your product.

### 14. RAG (Retrieval-Augmented Generation)
LLM workflow: retrieve relevant documents first, then ask the model to answer using those documents as context. *PM context:* RAG is what lets an LLM answer questions about *your* data instead of just what it was trained on. The diagnostic 2×2 (relevance × groundedness) tells you which layer is failing.

### 15. Eval set
A representative sample of inputs used to test an AI system's quality. *Example:* 1,000 sampled queries that stand in for the full distribution. *PM context:* without an eval set, you can't ship AI changes responsibly. The set's design — regression vs aspirational, representative vs intent-sliced — is the PM's job. See [evals-deep-dive.md](evals-deep-dive.md).

---

## ELI5 practice — three to rehearse

Pick three; practice saying each in 30 seconds aloud.

### Explain an API to a 5-year-old
"You know how at a restaurant you don't go into the kitchen to cook your food? You tell the waiter what you want, and the kitchen sends it out. An API is the waiter — it's a way for one program to ask another program for something without having to do the work itself."

### Explain a database to a 5-year-old
"It's a really organized filing cabinet, but for a computer. Every drawer (table) has a specific kind of thing in it. And the computer knows how to find any folder really fast — faster than you could ever flip through paper."

### Explain RAG (retrieval-augmented generation) to a non-technical exec
"A language model on its own can only answer from what it learned during training — which doesn't include our company's internal documents. With RAG, when a user asks a question, we first search our documents for the most relevant ones, then we ask the model to answer using *those documents*. It's the difference between asking a smart stranger to guess vs. handing them the relevant pages and asking them to summarize."

---

## Problem-solving prompts (high-leverage practice)

Common technical PM prompts. Try one cold per drill session.

1. **Scale**: How would you scale ChatGPT's image-generation queue when demand 10x's overnight?
2. **Cost**: A new feature uses 5x more LLM tokens per request than expected. How do you investigate and respond?
3. **Latency**: P95 latency on a feature spiked 2x overnight with no code change. Diagnose.
4. **Data privacy**: A user reports their data appeared in someone else's session. Walk through your response plan.
5. **System design (PM-shaped)**: How would you design a system that lets enterprise customers fine-tune a foundation model on their private data without us seeing it?

For RCA-shaped problems, see [frameworks/rca.md](../frameworks/rca.md). For AI-specific RCAs, see [practice/ai-first/rca-copilot-summarize-quality-drop.md](../practice/ai-first/rca-copilot-summarize-quality-drop.md).

---

## My shipped tech work — defendable claims

When the interviewer asks "tell me about a time you made a technical decision" or "walk me through a system you've worked on," anchor in these. Each claim should be one sentence that a smart engineer would respect.

### M365 Copilot evals stack
- **Claim:** owned the eval methodology for Voice Notes on M365 Copilot — SEVAL platform, golden-set design, LMChecklist scorer, 7-attribute rubric, ≥85% LLM-judge / human calibration target, WER pipeline for the transcription side.
- **One technical detail I can defend:** the two-layer architecture — deterministic scorers for what they can do (transcription word-error-rate), LLM-as-judge for subjective rubric attributes (tone, structure), calibrated against human raters so the LLM judge's score is trusted.
- **Deeper:** [microsoft-pm-m365/evals.md](../../experience/projects/microsoft-pm-m365/evals.md).

### Voice Notes eval infrastructure
- **Claim:** moved Voice Notes from ad-hoc eyeball-quality assessment to a systematic eval infra v2 for GA — 3 prompt candidates measured against the rubric, regression set + aspirational set + production sampling, scorecard gating ship decisions.
- **One technical detail I can defend:** the regression set is built from every prod bug — once a failure is captured, that failure can never re-ship because it's permanently in the eval.
- **Story:** [voice-notes-eval-infra.md](../../experience/stories/m365/voice-notes-eval-infra.md).

### Daily Brief AI evals
- **Claim:** same eval methodology applied to a different feature surface — proved the methodology was the artifact, not the specific feature.
- **Story:** [daily-brief-ai-evals.md](../../experience/stories/m365/daily-brief-ai-evals.md).

### Enterprise Commerce — Rule Engine first-pass yield
- **Claim:** worked on the rule engine and AI-forward framings for quote / deal authoring at scale — including the agentic non-standard quote workstream and the Decision Agent / Platform Admin governance design.
- **One technical detail I can defend:** the failure mode of an agentic deal authoring system isn't "model gets it wrong"; it's tool-call permission scoping and decision auditability. The Decision Agent + Platform Admin role pattern exists to give enterprise customers governance over what the agent can autonomously commit to.
- **Project:** [microsoft-pm-ec/seller-ai-assistant.md](../../experience/projects/microsoft-pm-ec/seller-ai-assistant.md).

### Pre-PM SDE work
- **Claim:** SDE at Microsoft for 2+ years before transitioning to PM — search performance work, automation, internal AI POCs. The "I've been on both sides of the boundary" claim is real, not aspirational.
- **Projects:** [microsoft-sde/](../../experience/projects/microsoft-sde/).

---

## How to use this file

- Read the 15 terms once a quarter. Most of them you know but the one-sentence definitions go stale.
- Rehearse 3 ELI5s aloud before any round flagged as technical.
- Before any round where I might be asked about my own technical depth, re-read the "shipped tech work" claims so I can drop them in cleanly.
- Don't try to memorize the entire vector DB / embeddings / RAG stack from this file alone. For depth, read [evals-deep-dive.md](evals-deep-dive.md) and the Voice Notes / Daily Brief stories.
