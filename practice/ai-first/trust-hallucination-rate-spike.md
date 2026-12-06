# Trust: Hallucination Rate on Your AI Product Spiked 30% — What Do You Do?

## Question
Your AI product's hallucination rate jumped 30% week-over-week. Walk me through how you'd respond.

## Structure
Clarify > First 24 Hours > Diagnose > Mitigate > Communicate > Prevent > Wrap-up

---

## Clarify

A few things I'd want to know before acting:

- **What's the absolute rate, not just the delta?** 30% relative on a 1% base is very different from 30% relative on a 5% base. One is a quality regression, the other is a five-alarm fire.
- **What's the measurement?** Is it our offline eval, our online quality scorers, or user-reported? Each is a different signal with a different time lag.
- **Is the regression concentrated or spread?** A specific feature, slice, or model variant — or everywhere at once?
- **Did anything change recently?** Model upgrade, prompt change, retrieval index update, new tool integration. The first move in any RCA is "what shipped lately."

I'll assume: absolute rate went from 2% to 2.6%, measured on offline groundedness evals, concentrated on a specific feature (summarization), and a model upgrade rolled out 4 days ago.

---

## First 24 Hours (Triage)

Before debugging, decide whether to *stop the bleeding* or keep shipping. Three triage questions:

1. **Is anything user-visible going wrong right now?** Are users reporting it, are screenshots circulating, is a journalist asking?
2. **Can I roll back?** If the model upgrade is the suspect, what's the cost of reverting?
3. **What's the trust risk?** Hallucination on a low-stakes summary is annoying. Hallucination on a financial figure or a legal claim is existential.

Default action: **roll back the model upgrade now** unless rollback cost is prohibitive. Get back to the known-good state, then debug in a controlled environment. You can always re-roll forward; you can't un-hallucinate.

If rollback isn't feasible (e.g., the old model has been deprecated), default to **degraded mode**: increase the conservative-prompt strictness, raise the refusal threshold, route the affected feature to a backup model.

---

## Diagnose

Now investigate, with the bleeding stopped.

### Step 1: Confirm the metric is real

Compare:
- Offline eval signal — did groundedness drop, or did the evaluator drift?
- Online signal — DSAT rate, thumbs-down rate, user reports — did they spike?
- Spot-check 20 examples by hand. The fastest way to confirm a metric is to look at the data.

If only the offline eval moved but online didn't, your evaluator may have drifted (LLM judge re-versioned, rubric change you didn't notice). If both moved, the regression is real.

### Step 2: Isolate the layer

Use the relevance × groundedness 2×2:

| Relevance | Groundedness | Diagnosis |
|---|---|---|
| High | Low | Hallucination — generation problem |
| Low | High | Retrieval problem — wrong context |
| Low | Low | Both layers broken |
| High | High | Working — eval drift maybe? |

If high relevance + low groundedness, the model is generating fluent-but-wrong content. That points to:
- Model behavior change (the upgrade)
- Prompt drift (system prompt changed)
- Compaction issue (relevant retrieved context got dropped before generation)

### Step 3: Slice by suspect dimension

- By feature (just summarization, or all features?)
- By query type (long inputs vs short, specific verticals)
- By model version (canary cohort vs stable cohort)
- By tenant / locale

The slice that moves is the one to investigate. If only summarization regressed, the problem is in that feature's prompt or harness. If everything regressed equally, it's a model-level change.

### Step 4: Trace individual failures

Pick 10 high-confidence hallucinations from the offline eval. Trace each:
- What was retrieved?
- What did the prompt look like at generation?
- What did the model output?
- Was the failure consistent across re-runs?

This is the slow part of RCA but it's where the actual cause emerges. Patterns will form by the third or fourth trace.

---

## Mitigate

Once you have a working theory, the playbook in order of reversibility:

1. **Roll back** the change if it's still in your control (model version, prompt, retrieval config).
2. **Tighten the prompt** — explicit instructions like "only state facts present in the provided context; if not present, say 'not stated'."
3. **Add a grounding check post-generation** — claim-level extractor + verifier. If any claim isn't grounded, regenerate or refuse.
4. **Reduce coverage on the affected feature** — route harder cases to a more conservative model or to a human in the loop. Lower coverage, higher quality.
5. **Pin the model version** — until you re-validate any upgrade in your eval pipeline.

The order matters. Rollback is highest leverage and lowest cost. Adding a verifier is expensive and slows the feature.

---

## Communicate

This is the part most candidates skip. A 30% hallucination spike is a stakeholder event.

**Inside the company** (first 4 hours):
- Notify engineering leadership and your eng counterpart
- Brief support and CS teams with a one-pager: what's happening, what we're doing, how to respond to user reports
- File the incident in your tracking system

**To customers** (12-24 hours, if needed):
- If user-visible, an honest disclosure: "We identified a quality regression in [feature]. We have mitigated and are root-causing. We expect resolution by [time]."
- Do not over-promise the fix timeline. Do not under-disclose.

**Externally** (only if needed):
- If a viral example surfaces, respond fast, factually, and without defensiveness.

---

## Prevent

The fix isn't just rolling back; it's making sure this can't ship blindly next time.

1. **Add this case to the regression eval set permanently.** Every hallucination that hit production becomes a test that has to pass.
2. **Gate model upgrades on the eval.** No model version ships to prod without clearing the eval bar (groundedness floor, regression set pass rate).
3. **Add a canary stage.** New model versions hit 5% of traffic with quality metrics monitored before full ramp.
4. **Continuous quality monitoring**, not just at-launch. Hallucination rate should be a dashboard with alerts, not a metric you look at when something feels off.
5. **Loss analysis is the next sprint.** The patterns you found in the diagnose step become roadmap items.

---

## Wrap-up

The playbook: stop the bleeding (roll back or degrade), then diagnose carefully (confirm metric is real, isolate the layer, slice by dimension, trace individual cases), then mitigate in order of reversibility, then communicate proportionally, then make sure the regression can't re-ship. The mistake most teams make is jumping to mitigation before diagnosis — they ship a prompt change that helps and an eval gate that doesn't, then the underlying cause hits them again two weeks later. The 30% spike isn't the problem; the *next* spike is. The eval gate prevents the next one.

---

## Connecting to background

This is the exact playbook I used on Voice Notes when the rubric flagged a groundedness regression after a tokenizer change — rolled back the model first, confirmed the eval signal, found the regression was concentrated on long-form transcripts, and locked the version. See [voice-notes-eval-infra.md](../../../experience/stories/m365/voice-notes-eval-infra.md) for the full mechanics.
