# Strategy: Build vs Buy — Foundation Model Decision

## Question
Should your company use a foundation model (GPT-4, Claude, Gemini) via API, fine-tune an open-source model, or train your own from scratch?

## Structure
Frame > Three Options > Decision Criteria > Worked Examples > Risks Per Path > Wrap-up

---

## Frame

This is almost always a question about leverage, not capability. Most companies should buy. A small number should fine-tune. Almost none should train from scratch. The seniority signal here is being honest about that math instead of defaulting to "we'd train our own to be defensible."

Three options on the table:

- **A. API to a foundation model** (OpenAI, Anthropic, Google) — pay per token, no model ownership
- **B. Fine-tune an open-weights model** (Llama, Mistral, Qwen) — own the inference, modest training cost
- **C. Train your own from scratch** — own the data, the model, and the differentiation; massive upfront cost

---

## Three Options

### Option A — API to a foundation model

- **Cost**: Low upfront. Per-token at run-time.
- **Time to first product**: Days.
- **Quality ceiling**: State of the art on general tasks, since you ride frontier upgrades.
- **Defensibility**: Low at the model layer. Your differentiation has to come from elsewhere (data, workflow, distribution).
- **Risks**: Vendor lock, pricing changes, model deprecation, your domain isn't covered well, latency.

### Option B — Fine-tune an open-weights model

- **Cost**: Moderate upfront (compute + data prep). Lower per-inference at scale.
- **Time to first product**: Weeks to a couple months.
- **Quality ceiling**: Below frontier on general tasks. Can match or exceed frontier on *your specific domain* with the right data.
- **Defensibility**: Moderate. You own the weights and the data. Switching cost for a competitor to replicate.
- **Risks**: Fine-tuning is its own discipline; cold-start data is hard; quality drift over time; your fine-tuned model lags the next-gen frontier model the moment it ships.

### Option C — Train from scratch

- **Cost**: $10M-$100M+ for a competitive base model. Plus ongoing.
- **Time to first product**: Year-plus.
- **Quality ceiling**: Frontier — if you have enough capital, talent, and data.
- **Defensibility**: High at the model layer.
- **Risks**: The labs (OpenAI, Anthropic, Google, Meta) are spending tens of billions and have a head start. Catching them is improbable for almost everyone.

---

## Decision Criteria

Six questions, in order:

### 1. Is your differentiation in the model or in the workflow / data / distribution?

If your moat is workflow (a sticky UX, a network effect, regulated distribution, proprietary data integrated into the experience), the model isn't your differentiator. **Buy the API.** Spend your engineering on the moat that actually compounds.

If your moat *is* model quality on a narrow domain (legal, medical, code in a specific language, a vertical no general model covers well), then fine-tuning is on the table. Training from scratch almost never is, unless you're a lab.

### 2. Do you have the data?

Fine-tuning needs labeled or curated data in the domain. If you don't have at least 10,000 high-quality examples that the foundation model can't already produce, you can't fine-tune your way to a meaningful win.

Training from scratch needs *internet-scale* data. If you're asking this question, you don't have it.

### 3. What's your run-rate token volume?

At low volume (< $50K/month on API costs), API is cheaper than the engineers who'd run fine-tuning. At high volume (> $500K/month), the math shifts. Above $5M/month, owning inference is a serious unlock.

Run the math, don't guess. Most teams overestimate their volume and under-invest in their workflow.

### 4. How fast does the frontier move on your task?

If frontier models are improving 2x/year on your specific use case, riding the API gives you free quality lift every quarter. Fine-tunes go stale.

If your task is one frontier models are ignoring (your domain is too narrow for them to optimize for), fine-tuning has more headroom.

### 5. What are your privacy / compliance constraints?

- Customer data can't leave your tenant → API only if vendor offers tenant-isolated inference (most do)
- Industry requires model auditability → fine-tune or train, with documented data sources
- Foreign-vendor constraints (government, defense) → may force fine-tune of open-weights

### 6. What's your time-to-market pressure?

If you need to ship in 6 weeks, API. If you have 6 months and a defensible reason, consider fine-tune. If you have 6 years and $100M, consider training — but ask whether the world will look anything like it does today by the time you finish.

---

## Worked Examples

### Example 1: A startup building an AI legal contract reviewer

- Differentiation: workflow (multi-party redline coordination, partner approval flows, billing integration)
- Data: limited proprietary; mostly public case law
- Volume: low at first
- Frontier movement: legal reasoning improving fast
- Decision: **API.** Spend the eng on workflow and a clean legal-citation grounding layer. Revisit fine-tuning at scale.

### Example 2: A health-tech company building a clinical-coding assistant

- Differentiation: domain accuracy on medical coding (ICD-10, CPT)
- Data: proprietary labeled corpus of coded charts
- Volume: high at scale
- Frontier movement: general medicine improving fast, but not coding specifically
- Privacy: PHI cannot leave tenant under HIPAA
- Decision: **Fine-tune** an open-weights model on the labeled chart corpus. Run in HIPAA-compliant infrastructure. The proprietary coding dataset is the moat.

### Example 3: A bank building a customer-service assistant

- Differentiation: regulated workflow, internal knowledge
- Data: customer interaction logs (sensitive)
- Volume: high
- Frontier movement: fast on conversational tasks
- Privacy: data residency, model auditability required
- Decision: **API via a vendor with appropriate enterprise contracts** (e.g., Azure OpenAI in a dedicated deployment). The auditability and residency story is solvable through the right vendor relationship. Fine-tuning only if a specific regulated task isn't well-covered.

### Example 4: A search engine startup challenging Google

- Differentiation: would need to be at the model layer to compete
- Data: web scale
- Volume: web scale
- Capital: would need $1B+
- Decision: **Don't start this company.** If you do, training from scratch is the only path, and the bar is being a frontier lab.

---

## Risks Per Path

| Path | Top risk | Mitigation |
|---|---|---|
| **API** | Vendor changes pricing, deprecates the model, or has an outage | Multi-vendor architecture; abstract the model call; cache where you can |
| **Fine-tune** | Quality regression on the next frontier release; eval drift | Continuous eval against current frontier; refresh the fine-tune quarterly; have an API fallback for novel tasks |
| **Train from scratch** | You spend $50M and the result is 18 months behind the frontier | Don't do this unless you're a lab. If you are, raise more, hire more, and ship a research narrative meanwhile. |

---

## Wrap-up

The simple framework: **API by default, fine-tune when you have the data + the volume + a narrow domain advantage, train from scratch almost never.** The question is rarely about model capability — it's about where your moat lives. Most products lose because the workflow isn't sticky enough or the distribution isn't earned, not because the model is one notch off frontier. Spend the engineering accordingly.

For an interview, the move is to refuse the false default. Don't say "we'd train our own to be defensible." Say "the moat is workflow and proprietary data integration; the API is the right model substrate, and we'll fine-tune the specific narrow task where our data gives us an edge frontier models can't catch."

---

## Connect to my shipped work

M365 Copilot sits on OpenAI's foundation models — Microsoft made the API-by-default call at the company level and built the workflow + cross-app context as the moat. I've worked downstream of that decision on Voice Notes, Daily Brief, and Agents-on-Mobile, and the architecture validates the thesis: the unlock isn't the model, it's the cross-context retrieval, the eval methodology, and the surface design. See [microsoft-pm-m365/evals.md](../../../experience/projects/microsoft-pm-m365/evals.md) for how we measure quality against frontier models rather than competing with them.
