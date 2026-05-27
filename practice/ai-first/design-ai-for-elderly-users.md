# Product Design: Design an AI Assistant for Elderly Users

## Question
Design an AI assistant for elderly users (65+).

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Failure Modes > Metrics > Risks > Launch

---

## Clarify

- **"Elderly"** is too broad. I'll segment by capability rather than age: independent-active (65-75, tech-comfortable), independent-limited (75-85, tech-cautious), supported (85+, often need family or caregiver involvement). I'll design for the **independent-limited** group as the primary user — biggest opportunity, hardest to serve well today, family is willing to pay.
- **Geography**: US first. Medicare-eligible population, large family-led tech buying.
- **Buyer vs user**: Often different. The adult child buys; the parent uses. Both have to feel good about it.
- **Channel**: Voice-first. Phone or a dedicated countertop device. Visual UI is supplementary. Typing is not a primary interaction.

The reframe most candidates miss: this isn't "ChatGPT but with bigger fonts." Elderly users distrust devices that hide what they're doing, fear getting scammed, and have decades of mental models built around landline phones and printed letters. **Predictability beats capability.** The product wins by being patient and boring, not flashy.

---

## Mission and Goal

**Mission**: Help older adults stay independent and connected, without the tech feeling like the enemy.

**Product goal**: Be the single trusted assistant for the everyday things — reminders, calls, questions, scheduling, family connection. Replace 4-5 fragmented tools (phone, calendar, search, video call) with one voice-first surface.

**Business goal**: $25-40/month subscription, often paid by adult children, with retention as the primary success metric (because churn = "Mom stopped using it").

---

## User Segments

| Segment | Tech comfort | What they need from the product |
|---|---|---|
| **Independent-active (65-75)** | Smartphone, comfortable | Faster access to routine tasks; reminders |
| **Independent-limited (75-85)** | Basic phone, some smartphone | Confidence and patience; the *primary* segment |
| **Supported (85+)** | Often need help | Caregiver-shared interface; safety monitoring |
| **Adult children (buyer)** | Tech-fluent | Peace of mind, light monitoring, easy onboarding for parent |

**Prioritize: Independent-limited.** The product can reach them through adult children, retain them on real daily utility, and extend to supported users via the same UX.

---

## Pain Points

1. **The tech learning curve.** New apps, settings, updates that change the layout — exhausting and erodes confidence.
2. **Scam exposure.** Phishing texts, robocalls, fake tech-support pop-ups. The fear of being tricked is real and depressing.
3. **Medication and appointment management.** Multiple meds, multiple doctors, multiple windows for follow-up — easy to lose track.
4. **Social isolation.** Especially after a spouse passes; calling family means navigating a phone tree of apps.
5. **Finding reliable info.** "Is this med side effect normal?" — currently routed through anxious Google searches.

**Top three:** scam protection, medication / appointment management, and social connection. The first is the trust wedge; the second is the daily-use anchor; the third is the retention driver.

---

## Solution Design

### Core experience: A trusted voice + one big-button surface

The product runs on a dedicated countertop device (a tablet with a docked speaker) and a paired phone app for the adult child.

**Primary input: voice.** "Call Sarah." "What time is my doctor appointment Tuesday?" "Remind me to take my morning pills." The model handles routing, no app switching.

**Visual UI is large, predictable, and never changes.** Four buttons on home: Call, Calendar, Medications, Ask. No menus that move. No surprise updates. Every change is announced ahead of time and approved by the adult child.

### Three primitives

**1. Daily check-in.** Each morning, the device says good morning, runs through the day's schedule, asks if the user took yesterday's evening meds. A natural 60-second pattern. Builds the habit.

**2. Scam shield.** Incoming calls and texts are screened by the AI. Clear visual + audio flag: "This appears to be a scam call. We're not connecting it." Provides a record the adult child can review weekly. This is the *trust earner*.

**3. Family video calls without the friction.** "Call Jess and the grandkids" → the device places a video call to a family member's preferred app (FaceTime, WhatsApp, Messenger) without the user navigating any of them. Family side gets a simple notification.

### Supporting flows

- **Medication routine.** Photos of bottles, family sets up the schedule once. Voice reminders. Adult child gets a weekly adherence summary.
- **Appointment management.** Reads aloud the day's appointments. Can take a phone call from a clinic and surface what was said. Adds new appointments by voice.
- **Health questions.** "Is this normal?" gets a calibrated, sourced answer that always ends with "this isn't medical advice — your doctor's number is one tap away."

---

## AI-Specific Failure Modes

| Failure mode | Why it matters here | Mitigation |
|---|---|---|
| **Mishearing voice input** | "Call Jen" → calls "John"; "took my pills" misheard as "didn't" | Confirm action before executing on irreversible calls or messages; soft confirmation on logging |
| **Hallucinated medical information** | A wrong answer to "is this safe to take with..." could cause harm | Health questions route to a curated, sourced knowledge layer; always offer a "call the pharmacist" path; no diagnosis or recommendation |
| **Accidentally training the user to trust uncritically** | Older adults are more deferent to authority; AI sounding confident = AI being believed | Calibrated language; explicit "I'm not sure — should we ask Sarah?" path |
| **Privacy: data accessible to adult child** | Adult child should not see every conversation, only the agreed-upon summaries | Explicit consent UI; user can see exactly what their child sees; ability to mark something private |
| **Loneliness as a use case** | Risk of the AI becoming a substitute for human connection — net negative | Always nudge toward real people ("It's been a few days since you talked to Mike — want to call?") |

---

## Success Metrics

**North Star**: Days/week the user has an active, voluntary interaction (not just a reminder going off in the background).

This is hard to game and reflects whether the product is *helping* or just *sitting there*.

**Supporting metrics**:
- Morning check-in completion rate
- Medication adherence (% of doses logged on time)
- Family video calls per week
- Scam calls blocked per month (the "wow, this is useful" moment for the family)
- 30-day, 90-day, 12-month retention
- Adult-child NPS

**Quality / guardrails**:
- Voice misrecognition rate on actionable commands (target: <2% on confirmed actions)
- False positive rate on scam shield (don't block real calls from doctor offices)
- Health-question safety eval (rubric scored monthly; ship-blocker)
- Time-to-resolve when the user reports something is wrong
- "I'm confused" / "I don't know how to..." utterance rate (signal the UX is breaking down)

---

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| User abandons the device after the novelty fades | Morning check-in is the habit; daily call summary to adult child reinforces the value to the buyer |
| Privacy concerns from the user about being "monitored" by the family | User-controlled sharing settings; visible mirror of what adult child can see |
| Scam shield blocks a real call (doctor, pharmacy) | Whitelist by user; one-tap "this was real" feedback retrains the classifier |
| Health-info hallucination causes harm | Curated knowledge layer; conservative refusal; pharmacist-line fallback; ship-blocker eval |
| Voice model struggles with regional accents or age-related voice changes | Per-user voice fine-tuning on the first 100 utterances; explicit "did I hear that right?" loop |

---

## Launch Approach

1. **Phase 1 — Dedicated device + paired family app, 1,000 design-partner households.** 6-month commitment, weekly check-ins, manual eval of every flagged call.
2. **Phase 2 — Open beta in 3 metros, partner with home-health agencies for distribution.** Add appointment-call assistance.
3. **Phase 3 — Scale + insurance pilots.** Medicare Advantage plans pay per-member for the scam shield + medication adherence value; positions the product as a healthcare benefit, not just a consumer device.

---

## Wrap-up

The atypical-user question rewards specificity, not feature accumulation. I'd build for predictability — fixed UI, voice-first, big buttons, no surprise updates — and use AI in the places that matter: scam shield, medication routine, family connection without app-juggling. The North Star is voluntary active days, not engagement minutes, because the product is healthiest when it's *trusted*, not when it's *used the most*. The adult child is the buyer and the user is the parent — both have to feel like the product is on their side.
