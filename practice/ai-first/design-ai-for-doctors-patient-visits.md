# Product Design: Design an AI Assistant for Doctors During Patient Visits

## Question
Design an AI product that helps doctors during patient visits.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Failure Modes > Metrics > Risks > Launch

---

## Clarify

- **Setting**: Outpatient primary care first. Highest visit volume, most documentation burden, lowest acuity (so an AI mistake is less catastrophic than in the ICU).
- **Geography**: US. The documentation burden and reimbursement linkage are most pronounced here. HIPAA constraints anchor the design.
- **Business model**: B2B, sold to health systems. Per-provider per-month, with risk-based pricing for outcomes.
- **What the AI does vs doesn't do**: This is the most important clarification in a healthcare AI question. **The AI assists; the doctor decides.** No autonomous diagnosis, no autonomous prescription, no autonomous billing. Every action surfaces through a clinician.

I'd anchor the design on the single biggest pain in primary care today: **doctors spend 1-2 hours every evening writing notes after seeing patients.** This is the burnout driver. Fix this and the product earns the right to do more.

---

## Mission and Goal

**Mission**: Give doctors their evenings back. Let them practice medicine instead of typing.

**Product goal**: Ambient documentation that produces a clinical-grade note from the visit conversation, plus a pre-staged set of orders and follow-ups the doctor approves with one tap.

**Business goal**: Become the system of record for visit documentation in primary care, sold to health systems on a per-provider per-month basis with a clear ROI story (reclaimed clinician hours, reduced burnout-driven turnover).

---

## User Segments

| Segment | What they need |
|---|---|
| **Primary care physicians** | High visit volume, high documentation burden, broadest patient mix |
| **Specialists** | Lower volume, more structured templates, more complex coding |
| **Nurse practitioners / PAs** | Same documentation burden, different scope of practice |
| **Residents** | Trainees; AI as both helper and learning risk |

**Prioritize: Primary care physicians.** Largest segment, clearest pain, simplest scope. Specialists later — each specialty needs a tuned template.

---

## Pain Points

1. **Documentation drag**: 30-60% of the workday is typing into the EHR. Notes are written after each visit, often into the evening.
2. **Pre-visit context cost**: 5-10 minutes spent reviewing the patient's chart before each visit. Often skipped under pressure.
3. **Order entry friction**: Lab orders, imaging, prescriptions — each is a multi-click flow in the EHR.
4. **Coding ambiguity**: Doctors guess at billing codes. Wrong code → underpayment or compliance flag.
5. **Patient-facing burden**: Doctor stares at a laptop instead of the patient. Patients hate this; doctors hate this.

**Top one:** documentation. Everything else is downstream of "I'm typing instead of practicing."

---

## Solution Design

### Core experience: Ambient scribe + structured assist

1. **Visit recording (with explicit patient consent)**. Microphone on a desk device or phone. Patient sees a clear "Recording" indicator. Audio never leaves the room without their say-so.

2. **Real-time note draft.** During the visit, the model is structuring a SOAP note (Subjective / Objective / Assessment / Plan) in the background. Not shown to the doctor mid-visit to avoid distraction.

3. **Post-visit review.** Within 30 seconds of the doctor closing the visit, a draft note appears. The doctor reads, edits inline, accepts. **Doctor is the final author.**

4. **Suggested orders, surfaced not auto-placed.** If the conversation mentioned "let's get an A1C and a lipid panel," the orders are pre-staged. Doctor taps to confirm. They never land in the EHR without that tap.

5. **Suggested ICD-10 / CPT codes.** Billing codes inferred from the visit. Doctor picks. Confidence and rationale shown for each suggestion.

### Pre-visit primer

Before the visit, a 30-second briefing card: "Mrs. Garcia, 62, last seen 4 months ago for HTN follow-up. Most recent A1C 7.8, BP trending up. Open med refills. Last note from Dr. Chen noted poor adherence." Pulled from the EHR, summarized by the model, citing source records inline.

### Doctor stays the author

Every claim in the note traces back to a moment in the conversation transcript. Doctor can hover or tap a line to hear the audio fragment that produced it. This is the trust mechanism — and the legal defense.

---

## AI-Specific Failure Modes

| Failure mode | Why it matters here | Mitigation |
|---|---|---|
| **Hallucinated clinical facts** | "Patient denies chest pain" when patient was never asked — malpractice exposure | Claim-level grounding to transcript; doctor sees source line; high-confidence threshold required for inclusion |
| **Missed critical findings** | Patient said "I've been getting dizzy" and it didn't make the note | Recall-tuned over precision; flag uncertainty rather than drop |
| **Wrong ICD code** | Compliance risk, billing fraud risk | Codes are suggestions only; doctor selects; never auto-billed |
| **PII / PHI leakage** | Any leak = HIPAA breach, headline risk | Visit audio + transcript stored encrypted, region-locked, no cross-tenant model training |
| **Bias in clinical summarization** | Model under-weights symptoms reported by certain patient groups | Audit summarization quality by patient demographic; explicit bias eval set |
| **Patient discomfort with recording** | Some patients won't consent | Clear opt-out per visit; doctor can document manually when needed |

---

## Success Metrics

**North Star**: Documentation time per visit (target: from ~16 minutes to under 4 minutes within 90 days of provider onboarding).

This is the metric that converts to dollars (provider hours), retention (less burnout), and growth (provider-to-provider word of mouth).

**Supporting metrics**:
- % of notes accepted with minimal edits (target: ≥80% accepted with under 10% of text changed)
- Daily active providers
- Visits per day with AI-assisted notes (% of total visits)
- Pre-visit primer engagement rate
- After-hours EHR time (the burnout proxy)

**Quality / guardrails**:
- Hallucination rate at claim level (ship-blocker; target: <0.5%)
- Critical-finding recall (does the note capture clinically significant moments? Target: ≥99%)
- ICD code suggestion accuracy (vs coder gold standard)
- Patient complaint rate about recording
- PHI breach incidents (zero tolerance)

---

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Malpractice claim references AI-generated note | Doctor signs every note; source-line traceability proves human review; legal indemnification in enterprise contract |
| Patient sues over recording without consent | Explicit verbal + written consent flow; opt-out per visit always available |
| Model bias produces lower-quality notes for some patient demographics | Bias eval set with stratified samples; quarterly audit; published transparency report |
| Health system IT delays integration | Pre-built integrations for top 3 EHRs (Epic, Cerner, athena); HL7 / FHIR standard endpoints |
| AI hype crash causes regulatory backlash | Position as "documentation tool" not "diagnostic AI." Stay in the lower-risk regulatory lane. |

---

## Launch Approach

1. **Phase 1 — Single specialty (primary care), 3 design-partner clinics, 50 providers.** Heavy on-site presence, manual eval of every note in week one. Target: prove documentation time drops by 60%+.
2. **Phase 2 — 10 clinics, ICD code suggestions added, EHR integrations to Epic and athena.** Roll out provider council. Track burnout proxy metrics.
3. **Phase 3 — Health-system contracts, specialty expansion (cardiology, dermatology), pre-visit primer.** Move toward outcome-linked pricing (per-provider per-month with bonuses for clinician retention).

---

## Wrap-up

The healthcare AI question is a question about *what you don't automate*. I'd build ambient documentation with the doctor as the final author on every note, suggested orders that never land without a tap, and claim-level traceability back to the conversation. North Star is documentation time per visit; the guardrail is hallucination rate at claim level. The win isn't "AI diagnoses faster" — it's "doctor gets home for dinner." That's a product clinicians pull in, not one IT pushes down.
