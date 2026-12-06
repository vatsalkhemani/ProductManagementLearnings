# Product Design: Design an AI Tutor for High Schoolers

## Question
Design an AI tutor for high school students.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Failure Modes > Metrics > Risks > Launch

---

## Clarify

- **Scope**: Grades 9-12. I'll focus on the US for a first version (curriculum maps cleanly to common standards) but the design should generalize.
- **Subjects**: Start with the two most universal — math and writing. These have the most consistent rubrics and the clearest signal.
- **Channel**: Web + mobile. Most high schoolers do homework on both.
- **Business model**: Assume freemium with a paid tier (more sessions, deeper subjects). Not the focus, but worth naming.

The single most important question for an AI tutor design: **is the goal grades, learning, or both?** I'll design for *learning*, because tutors that optimize for grades end up doing the homework for the student, which destroys long-term value. The product has to be defensible against the "I'll just have it write my essay" failure mode.

---

## Mission and Goal

**Mission**: Give every high schooler access to a one-on-one tutor — patient, available, and adapted to how they learn.

**Product goal**: Help students *understand* their work, not just complete it. Measured by retention of concepts, not by tasks done.

**Business goal**: Become the default homework-time companion for high schoolers, with a strong free tier and a paid upgrade path for families.

---

## User Segments

| Segment | Description | Why they use a tutor |
|---|---|---|
| **Strugglers** | Below grade level on one or more subjects | Falling behind, embarrassed to ask in class |
| **Strivers** | At or above grade level, college-aspiring | Want to maximize understanding, prep for AP / SAT |
| **Coasters** | Doing OK, want minimum effort | Want answers, not learning — anti-persona |
| **English Language Learners** | Native language is not English | Need scaffolding on both content and language |

**Prioritize: Strivers.** They self-select for the product, retain better, convert to paid, and their parents are willing to pay. Strugglers are the mission target but harder to reach without school-side distribution.

---

## Pain Points (Strivers)

1. **Stuck mid-problem with no one to ask.** Parent doesn't remember calculus. It's 11pm.
2. **The textbook answer doesn't match how their teacher explains it.** Multiple methods exist; the student needs theirs.
3. **They don't know what they don't know.** A wrong answer doesn't tell them which concept underneath broke.
4. **Writing feedback is shallow.** "Add more detail" doesn't teach them what good writing looks like.
5. **Test prep is generic.** SAT books treat everyone the same; the student wastes time on what they already know.

**Top two:** (1) the late-night stuck moment and (3) not knowing the underlying concept gap. The first is where they reach for the product; the second is where it earns retention.

---

## Solution Design

### Core experience: Socratic-mode tutor, not answer engine

The student photographs or types their problem. The tutor's first move is **never** to give the answer. Instead:

1. **Diagnose the gap.** Ask one targeted question that surfaces what the student already understands.
2. **Walk through the next step together.** Give a hint, not the solution. Ask the student to attempt.
3. **Adjust to their method.** If their teacher uses substitution and the model defaults to elimination, switch.
4. **Concept callout.** When a misconception surfaces, name it explicitly: "You're thinking of distributing across an exponent — that doesn't work because…" Link to a 60-second explainer.

The product *can* show the full solution on request, but the default flow is guided.

### Per-student concept graph

Every interaction updates a private model of the student: which concepts they have, which are shaky, which haven't been touched. This drives:

- **Spaced-recall mini-quizzes** that surface 3-4 days after a shaky concept first appeared.
- **Pre-test diagnostics** that focus on the student's weak nodes, not the whole curriculum.
- **Parent / student dashboards** that show real progress (not "minutes used") — which concepts have moved from shaky to confident.

### Three differentiators

1. **Voice mode for the late-night stuck moment.** Hold the phone, talk through it like a tutor in the room.
2. **"Show your work" capture.** Student photographs handwritten work. Tutor critiques the *method*, not just the answer.
3. **Multi-method support.** Tutor can switch explanation style — substitution vs elimination, paragraph-by-paragraph vs outline-first — based on how the teacher teaches it.

---

## AI-Specific Failure Modes

| Failure mode | Why it matters here | Mitigation |
|---|---|---|
| **Hallucinated math** | Confidently wrong answers destroy trust — and grades | Symbolic solver under the LLM for math; tutor explains, solver computes |
| **The "do my homework" jailbreak** | Students will try to force the answer | Detect direct-answer asks; route to Socratic flow; cap full-solution requests per day |
| **Inappropriate content for minors** | Hard ship-blocker | Pre-generation content classifier; conservative system prompt; logged refusals |
| **Cheating optics with schools** | A teacher seeing the product on a phone is a problem | "School-friendly mode" toggle that disables full-solution surfacing |
| **Bias in writing feedback** | The model might preferentially praise certain styles | Rubric-driven scoring (calibrated against teacher scoring), not free-form |

---

## Success Metrics

**North Star**: Concept mastery gained per student per week (% of weak-graph nodes that moved to confident, validated by a follow-up quiz).

This puts learning at the center. Engagement-only metrics ("minutes used") incentivize the wrong product.

**Supporting metrics**:
- WAU / MAU among active subscribers
- Sessions per active week
- Concept-graph coverage growth per student
- Follow-up quiz accuracy on previously shaky concepts (the *real* signal of learning)
- Parent-reported grade improvement (long-cycle, but the business case)

**Quality / guardrails**:
- Hallucination rate on math (target: <1% on standardized problems)
- Direct-answer ask rate (we don't want to *eliminate* it, but we want guided-mode to dominate)
- Inappropriate output rate (ship-blocker)
- Subject coverage accuracy (does the tutor get into hard cases on AP Calc?)

---

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Schools ban it as a cheating tool | School partnership program; school-mode UI; transparency for teachers |
| Parents balk at AI raising their kids | Parent dashboard that shows what the student actually learned; periodic teacher-style summary email |
| Hallucinations on STEM kill trust | Symbolic solver underneath; eval set of 5,000 standardized problems with ≥95% target |
| Students push for "just give me the answer" | The Socratic constraint is the moat. Don't break it for short-term retention. |

---

## Launch Approach

1. **Phase 1 — single subject (Algebra II), invite-only beta, 2,000 users.** Calibrate evals, measure if concept mastery is moving.
2. **Phase 2 — math + writing, public free tier, paid upgrade.** Roll out parent dashboard. Start school-mode pilot.
3. **Phase 3 — SAT / AP prep, full curriculum.** Strugglers segment through school partnerships.

---

## Wrap-up

The AI tutor question is really a question about *what you optimize for*. Most candidates build a faster Chegg. I'd build something the student gets smarter from. Socratic-by-default, concept graph as the moat, symbolic solver under the math to kill hallucinations, parent dashboard as the trust layer. North star is concept mastery, not minutes used — because the product that gets students grades by doing their homework is the same product that gets banned in six months.
