# RCA: Copilot Summarize Quality Dropped After a Model Upgrade

## Question
Quality score on Copilot's Summarize feature dropped 5 percentage points after a model version upgrade. Diagnose and respond.

## Structure
Clarify > Triage > Diagnose > Mitigate > Communicate > Prevent > Wrap-up

---

## Clarify

A few things I'd want to know before acting:

- **5pp on what metric?** Overall quality, groundedness specifically, completeness, instruction following? Each implies a different root cause.
- **Measured how?** Offline eval (SEVAL run), online quality scorer, or user DSAT? Different latency, different reliability.
- **Concentrated where?** All summarize calls, or specific surfaces (meeting summaries vs document summaries vs email-thread summaries)? Specific user segments? Specific document types?
- **What was the upgrade?** Major model version, fine-tune refresh, or just a routing change?
- **When did it land in prod?** Did the metric drop immediately or trend down?

For this walkthrough I'll assume: 5pp drop on overall summarize quality (LMChecklist composite), measured on the offline eval, concentrated on long-document summarization (>5k tokens), upgrade was from one major model version to the next, rolled to 100% of traffic 3 days ago.

---

## Triage (first hour)

Before debugging, decide whether to *stop the bleeding*.

Three questions:
1. **User-visible impact?** Are users complaining, is DSAT rising, is anything circulating?
2. **Can we roll back?** Is the prior model version still available, or has it been deprecated upstream?
3. **What's the stakes profile?** Summarize is high-volume but moderate-stakes; a quality regression is annoying but not existential.

**Default action**: If rollback is available and cheap, roll back. Get back to the known-good state, then debug. A 5pp drop on a frequently-used feature is material; you don't debug while bleeding.

If rollback isn't trivial (model deprecation, eng cost), put the feature in **degraded mode** — route long-document summarization to a fallback path while debugging. Lower coverage > lower quality.

---

## Diagnose

### Step 1: Confirm the metric is real

The first move on any AI RCA: don't trust the dashboard. Look at the data.

- Pull 50 random samples from the offline eval where score dropped.
- Pull 20 high-scoring samples for comparison.
- Spot-check by eye. Do the new outputs actually look worse?

If yes → real regression. If no → evaluator drift. The LLM judge may have re-versioned, or the rubric was changed, or COEP (the synthetic tenant) shifted underneath.

Assume confirmed real.

### Step 2: Slice by dimension

Run the eval delta sliced by:
- **Surface** (meetings, docs, email threads) → already know: long documents
- **Document length** (token bands) → 1-2k, 2-5k, 5-10k, 10k+
- **Locale / language**
- **Tenant size / type**
- **Specific summary attributes** (groundedness, completeness, conciseness, instruction-following) — which sub-metric drove the 5pp?

The slice that moves the most is the suspect. Likely picture: groundedness dropped sharply on documents >5k tokens; other metrics roughly flat.

### Step 3: Map to layers

Use the relevance × groundedness 2×2:

| Relevance | Groundedness | Diagnosis |
|---|---|---|
| High | Low | Hallucination — generation problem |
| Low | High | Retrieval problem — wrong context |
| Low | Low | Both broken |
| High | High | Working |

If groundedness fell on long docs: high relevance, low groundedness on the slice → hallucination on long-context summarization. The new model handles long context differently from the old one.

### Step 4: Form hypotheses

Plausible causes ranked:
1. **Context window behavior changed.** The new model handles 5k+ token inputs differently — maybe it weighs earlier context differently, maybe it summarizes "from memory" past a certain length.
2. **Compaction step changed.** If the harness uses pre-summarization to fit context, the new model's compaction may be losing information.
3. **System prompt interaction.** The current system prompt was tuned for the old model. The new one may interpret instructions differently (e.g., conciseness instructions interpreted more aggressively).
4. **Tokenization difference.** Different tokenizer means same prompt → different effective context. Rare but possible.
5. **Eval drift coincident with upgrade.** Less likely; we confirmed by eye in step 1.

### Step 5: Trace individual failures

Pick 10 long-document failures from the regression slice. Trace each:
- What was retrieved / fed to the model?
- What did the prompt look like at generation?
- What did the model output?
- What's missing or hallucinated?
- Re-run on the old model: does it succeed?

By the 5th trace, the pattern usually clarifies. If 8 of 10 hallucinations are about content from the middle of long documents, it's a context-handling issue ("lost in the middle"). If failures are about not citing sources, it's instruction-following.

Assume the pattern shows: middle-of-document content is getting compressed away or under-weighted by the new model.

---

## Mitigate

Order of leverage:

1. **Roll back the model upgrade** for long-document summarization specifically. Route by document length.
2. **Adjust the prompt**: explicit "include details from every section of the document, not just the start and end." Test on the eval.
3. **Add a chunked-summarization fallback**: for long documents, summarize each section then synthesize, instead of feeding the whole document at once.
4. **Tighten groundedness post-check**: claim-level extraction + verification. If a claim isn't grounded in the source, regenerate or refuse.
5. **Hold further rollout** of the new model for any other feature pending full eval re-validation.

The fastest fix: route long documents to the old model (or chunked approach), let the new model handle short documents where it's likely equivalent or better. Then take the time to fix the long-document path properly.

---

## Communicate

**Internally** (first 4 hours):
- Brief eng leadership and the team that owns the model upgrade
- Brief support / CS with talking points for any user reports
- Slack the broader Copilot team — a 5pp drop is meaningful; transparency builds the muscle for next time

**To customers**:
- If user-visible (DSAT rising), a measured note: "We identified a quality regression in document summarization. We've mitigated and are root-causing. We'll share findings."
- Honest but not panicked.

---

## Prevent

The fix is the model gate, not just the rollback:

1. **Make the long-document slice a regression test.** Add to the eval set permanently, with a dedicated threshold.
2. **Per-slice eval gates on every model upgrade.** Not just aggregate — every major slice (length bands, surfaces, locales) has to clear its own bar before promotion.
3. **Canary stage by default.** Model upgrades hit 5% of traffic for 24-48 hours with quality monitoring before full ramp.
4. **Prompt regression test.** When the model upgrades, run the prompt-set across both old and new on the full eval suite. Document drift in instruction-following.
5. **Loss analysis = next sprint.** The long-document pattern becomes the roadmap: better chunking, better synthesis, possibly per-length-band routing.

---

## Wrap-up

The diagnostic playbook on this kind of AI RCA: confirm metric is real (look at data, not dashboards), slice by suspect dimension, map to layers with the relevance × groundedness 2×2, form ranked hypotheses, trace individual failures until pattern emerges. Mitigate by reversibility — rollback first, prompt next, harness changes after. Prevent by making per-slice eval gates the norm so the next model upgrade can't ship without clearing every slice that matters. The 5pp drop was on aggregate; the real story was a concentrated regression on long documents because the new model handles long context differently — exactly the kind of failure mode aggregate metrics hide.

---

## Connecting to background

This is the same shape as the regression analysis I ran on Voice Notes after a tokenizer change. The methodology — confirm the metric, slice by dimension, trace individual cases, fix by reversibility — is what made Voice Notes shippable on a quality-gated launch. Details in [microsoft-pm-m365/evals.md](../../../experience/projects/microsoft-pm-m365/evals.md), section 9.
