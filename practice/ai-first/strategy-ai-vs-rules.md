# Strategy: AI vs Rules — When to Choose Which

## Question
How do you decide when to build a feature with AI vs with rules (deterministic logic, heuristics, classifiers)?

## Structure
Frame > Decision Criteria > Worked Examples > Hybrid Patterns > Anti-Patterns > Wrap-up

---

## Frame

The wrong way to answer this question: "AI is more flexible, so use AI." That's the answer of someone who's never shipped an AI product.

The right frame: **default to the simplest thing that works.** Rules first, classifiers second, full LLM third. Every step up adds cost, latency, unpredictability, and a new class of failure modes. The question isn't "can AI do this?" — it's "do I need AI to do this?"

Most interview candidates over-reach for AI. The signal of seniority is knowing when *not* to use it.

---

## Decision Criteria

Five questions to walk through, in order:

### 1. Is the input bounded?

- Bounded (finite states, structured fields, enumerable cases) → **Rules**
- Unbounded (natural language, images, long context, open-ended user intent) → **AI**

Example: "Is this transaction over $10,000?" — bounded, rules. "Is this email an angry customer?" — unbounded, AI (or a small classifier).

### 2. Are the rules writable?

If a domain expert can write the logic in a flowchart, you should write the flowchart. Rules are:
- Cheaper to run
- Easier to debug ("why did this fire?" has a literal answer)
- Easier to audit and pass compliance review
- Faster (microseconds vs hundreds of milliseconds)

If the rules sprawl past ~100 if-statements with constant edge-case additions, that's the signal to consider a classifier or model. Not before.

### 3. What's the cost of being wrong?

- High and irreversible (compliance, financial, medical, legal) → **Rules + human in the loop, even if AI augments**
- Moderate, reversible → **AI is acceptable with guardrails**
- Low, reversible → **AI is fine**

The cost-of-wrong question is what separates "use AI" from "let AI act autonomously." A wrong AI-generated draft is recoverable; a wrong AI-executed wire transfer is not.

### 4. Can you measure quality reliably?

If you can't evaluate the output — no golden set, no rubric, no behavior signal — you can't ship AI responsibly. You'll never know if it's working, getting worse, or hallucinating. **No evals = no AI.**

Rules at least produce deterministic outputs you can spot-check. AI without evals is a coin flip whose results you can't see.

### 5. Does the problem need *understanding* or just *matching*?

- Pattern matching (regex, lookup, classification) → **Rules or a small classifier**
- Synthesis, summarization, reasoning across long context → **AI**

If the right answer is "match this input to a list of known cases," AI is overkill. If the right answer is "synthesize across 50 documents and produce a coherent recommendation," rules can't do it.

---

## Worked Examples

### Example 1: Email categorization (work, personal, promotional)

- Inputs: bounded enough (sender domain + subject patterns cover 80%)
- Rules writable: yes for the 80%
- Cost of wrong: low (user can recategorize)
- Quality measurable: yes (accuracy is easy to compute)
- Decision: **Rules for the 80%, small classifier for the 20% tail.** Don't use an LLM. Latency would tank inbox load time.

### Example 2: Draft a reply to a customer support email

- Inputs: unbounded (free-form text)
- Rules writable: no (every customer email is different)
- Cost of wrong: moderate (draft is reviewed before sending)
- Quality measurable: yes (eval set + LLM judge)
- Decision: **AI**, with review-before-send.

### Example 3: Detect a stuck or distressed user in a meditation app

- Inputs: behavioral signals (session abandonment, frequency drop)
- Rules writable: partially (frequency drop is a rule; distress signal in journal text is not)
- Cost of wrong: moderate (an unwanted check-in is annoying but recoverable)
- Decision: **Rules for behavioral triggers, AI for parsing free-text journal entries.** Hybrid.

### Example 4: Determine if a transaction is fraudulent

- Inputs: bounded (transaction features) but rules sprawl
- Rules writable: traditionally yes, but the long tail of fraud patterns exceeds what humans can maintain
- Cost of wrong: high
- Quality measurable: yes (labeled historical data exists)
- Decision: **Trained classifier (not LLM)** — supervised learning on labeled fraud. LLMs are wrong tool here; cost, latency, and explainability all favor classical ML.

### Example 5: Determine intent of a user's chat message ("complaint" vs "question" vs "feature request")

- Inputs: unbounded but a small label set
- Rules writable: no (paraphrasing kills rules)
- Cost of wrong: moderate (mis-routed ticket)
- Decision: **Small fine-tuned classifier** (BERT-class) over LLM. Cheaper, faster, and quality is comparable for narrow classification.

---

## Hybrid Patterns

The best production systems aren't pure-AI or pure-rules. Common hybrids:

| Pattern | What it looks like | Why |
|---|---|---|
| **Rules in front, AI behind** | Rule routes 80% of cases deterministically; AI handles the long tail | Fast and reliable on the common path; flexible on the edges |
| **AI in front, rules behind** | AI does intent extraction; rules execute the action | Trust the AI to read the input, trust the rules to act |
| **AI proposes, rules validate** | AI generates an action; rules check it doesn't violate constraints | Cheaper than AI guardrails; deterministic compliance |
| **Classifier as gate, LLM as worker** | Small classifier decides if LLM should run; LLM runs only when needed | Cost / latency control |

The instinct that wins points in interviews: **the rules-as-validator pattern**. AI generates, rules check ("does this output contain PII? does the total exceed the limit?"). It's how grown-up AI products avoid embarrassments.

---

## Anti-Patterns

Things to avoid (and to name in the interview when relevant):

1. **"We'll use AI to handle the edge cases."** AI *generates* edge cases. It does not handle them. Rules handle edge cases; AI handles ambiguity.
2. **LLM for what a classifier could do.** Sentiment analysis, intent detection, language ID — small classifiers crush LLMs on cost, latency, and reliability for narrow labels.
3. **AI on the critical path with no fallback.** If the model goes down or hallucinates, the product breaks. Production AI always has a degraded-but-functional fallback.
4. **No eval before launch.** If you can't measure quality, you can't ship. This is the bright line.
5. **"AI" used as a vibe, not a design.** "We'll add AI to make it smarter." Smarter how? Where? With what input? What does failure look like? If those questions don't have answers, neither does the product.

---

## Wrap-up

The decision tree: input bounded? cost of wrong? rules writable? quality measurable? understanding vs matching? Default rules. Step up to a classifier when rules sprawl. Step up to an LLM only when you actually need synthesis or reasoning on unbounded input. The best AI products are mostly rules with AI in the right places, not the other way around. The interview signal is showing you know when AI is the *wrong* answer — that's what production experience teaches.

---

## Connect to my shipped work

The canonical example I'd anchor this in: the Enterprise Commerce Rule Engine for quote/deal authoring at scale. The "AI vs rules" call was real — we kept rules where compliance + auditability were non-negotiable (pricing approvals, tax clauses, regulatory text) and added agentic AI on top for non-standard quote automation (Phase 4 of the Seller AI Assistant). The Decision Agent + Platform Admin governance role exists precisely because the agentic surface needed bounded autonomy with rule-backed escalation. See [microsoft-pm-ec/seller-ai-assistant.md](../../../experience/projects/microsoft-pm-ec/seller-ai-assistant.md) and [microsoft-pm-ec/rule-engine-first-pass-yield.md](../../../experience/projects/microsoft-pm-ec/rule-engine-first-pass-yield.md). The shipped design is exactly the wrap-up's thesis: *mostly rules, with AI in the right places.*
