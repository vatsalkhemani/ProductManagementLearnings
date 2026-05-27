# Improve M365 Copilot on Mobile

> Practice answer for "Improve M365 Copilot's mobile experience." Anchored in my actual ownership of Agents-on-Mobile — the segments, numbers, and design decisions reflect what I've seen in the data, not generic guesses.

---

## 1. Clarifying Questions

Before designing, I'd want to scope:

- **Surface:** Are we improving the M365 Copilot app on phone (iOS + Android) or also Copilot inside Teams/Outlook mobile apps? I'd scope to the standalone M365 Copilot app on phone — that's where the parity gap is biggest.
- **Geography & device mix:** Global, but with heavier weight on the markets where M365 commercial revenue is concentrated.
- **Business goal:** Closing the web-vs-mobile engagement parity gap and growing mobile actives — both matter, but the gap closer is the goal here.
- **Constraint:** Phone form factor + intermittent attention + voice-friendly contexts (commute, between meetings, walking).

I'll design for **closing the mobile Copilot engagement gap with the desktop experience over the next 12 months**, focused on the standalone Copilot app on iOS + Android.

---

## 2. Goal and Mission

**Microsoft's mission:** empower every person and every organization on the planet to achieve more. M365 Copilot is the AI assistant that lives across Office, Teams, and Outlook.

**Mobile-specific goal:** Mobile is where 80%+ of knowledge-worker waking hours happen *between* desk sessions. Today, Copilot mobile is ~7% the size of Copilot web (35.8K mobile Agent AU vs 490K web in recent data). The product strategy is wrong if the assistant only works when the user is already at their desk.

**My goal for this answer:** redesign mobile Copilot for the moments where mobile actually wins (low-friction, voice-friendly, glanceable, between-meeting), not as a shrunken-down desktop experience.

---

## 3. Identify User Segments

Three real mobile-knowledge-worker segments:

| Segment | Description | Mobile Copilot Job |
|---|---|---|
| **Information Catcher-Upper** | Senior IC or manager checking in between meetings, on commute, after-hours. Already at inbox-zero ambition. | "Tell me what I missed and what matters." |
| **In-Motion Operator** | Walking, driving, between rooms, in transit. Hands-busy or eyes-busy. | "Read it to me. Let me reply with my voice." |
| **Pre-Meeting Prepper** | The 5 minutes before a meeting where they want to walk in informed. | "What do I need to know about who I'm meeting and what we're meeting about?" |

Lower-priority but real: Power user editing docs on phone (rare), email-only mobile user (less Copilot need).

**Prioritization criteria:** TAM × differentiation potential × alignment with mobile constraints.

**Pick: Information Catcher-Upper.** Largest segment, the daily-habit segment (which is the retention engine), and the one where mobile-native design has the most differentiation potential vs trying to clone the desktop chat surface.

---

## 4. Pain Points (Catcher-Upper journey)

Walk the user journey: **Wake / commute → between meetings → end of day**

| Stage | Pain |
|---|---|
| Wake / morning | "I have 28 unread emails, 3 Teams threads, 2 doc comments. What actually matters?" Today: they open mail, scroll, miss things, arrive at desk uncertain. |
| Pre-meeting (5 min before) | "Who am I meeting with? What's the context? What did we last discuss?" Today: searching across calendar, email, last Teams thread, last meeting notes — manually. |
| Between meetings (gap) | "I have 4 minutes. What's one or two things I can clear before the next meeting?" Today: scrolling email reactively, not knowing what's worth doing in 4 minutes. |
| Returning after a stretch | "I was off-screen for 2 hours. What changed?" Today: noisy notifications and no consolidated view of what's actually relevant. |
| End-of-day capture | "I have a thought I want to act on tomorrow." Today: scattered between Notes, Tasks, Outlook flags, and memory. |

**Top 2 pains (severity × frequency):**
1. **Pre-meeting prep is manual** — happens 5-8x/day for a busy IC. Highest frequency.
2. **No "what matters" view in moments of fragmented attention** — every morning, every between-meeting moment. Affects the catch-up loop.

---

## 5. Solutions (basic / middle / moonshot)

| Pain | Basic | Middle | Moonshot | Risk |
|---|---|---|---|---|
| Pre-meeting prep is manual | "Pre-meeting card" surfaced 5 min before each calendar event with attendees + last-thread context | **Smart Pre-Meeting Brief**: 60-second auto-generated brief with relationship history, open threads, attendee role-aware "you should know" notes, voice-readable | Agentic pre-meeting agent that drafts your talking points based on the open work items between you and the attendees | Privacy risk (cross-mailbox context), groundedness risk (brief invents history), latency risk (60-sec generation cost) |
| No "what matters" view | "Daily Brief" — morning summary card surfaced in app | **Catch Me Up** — tap-once, generate a priority-ranked feed of changes since last open: emails, Teams threads, doc changes, calendar moves, with explicit "why this matters to you" attribution | Persistent ambient assistant that proactively pings you when something genuinely needs your attention, otherwise stays silent | Notification fatigue, false-positive cost (one wrong "urgent" tag and trust drops), enterprise priority signal calibration |

**Note on the AI overlay** (this is an AI feature, so I'd apply [ai-pm-craft.md](../../frameworks/ai-pm-craft.md)):
- Latency × accuracy × cost: pre-meeting brief is high-accuracy + can accept 2-3 second latency (user opens 5 min before, not 5 seconds). I'd use a heavier model with stronger grounding.
- Failure modes: hallucinated history (made-up past interactions), missed relevance (filtering the wrong "urgent"), stale context (calendar moved but brief didn't update).
- Eval-driven: regression set of "what good brief looks like" + ongoing thumbs feedback feeding loss analysis.

---

## 6. Prioritize and Pick

Impact × Complexity matrix:

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Daily Brief (morning surface, leverages existing summarization) | Smart Pre-Meeting Brief (cross-context retrieval + relationship history is hard) |
| **Low Impact** | Lock-screen card | Ambient assistant |

**Winner: Smart Pre-Meeting Brief.**

Why this one over the simpler Daily Brief:
- The frequency is higher (5-8x/day vs 1x/day morning).
- It addresses a deep pain (preparation gap) instead of a shallow one (status awareness).
- The defensibility is real: nobody else has the cross-app context (calendar + email + Teams + docs + last interactions) that M365 holds. ChatGPT mobile can't do this. Notion AI can't do this. This is a moat exercise as much as a feature.
- It's the wedge for the broader mobile Copilot vision. If pre-meeting brief works, the model for "moment-specific AI cards on mobile" is proven, and Daily Brief, Catch-Me-Up, and end-of-day capture all unlock.

---

## 7. Define Success Metrics

Tied to the goal (closing mobile vs web engagement gap):

**Activation:**
- Pre-meeting brief view rate = users who opened the brief / users who had a calendar event that day. Target: 40%+ within 3 months of launch.

**Engagement:**
- Mobile Copilot DAU growth (lift over baseline). Target: 25% lift over 6 months.
- Mobile Copilot sessions / mobile DAU. Target: 2.5+ within 6 months.

**Retention:**
- D30 retention for users who used pre-meeting brief at least 3x in their first week. Target: 70%+ (above current Copilot mobile D30).

**Quality (AI-specific):**
- Brief accuracy rate (sampled): % of briefs where the surfaced "you should know" facts are correct. Target: ≥90%.
- Thumbs-down rate on briefs. Target: ≤5%.
- Hallucination rate (sampled): % of briefs containing a fabricated fact. Target: ≤1%.

**Guardrails:**
- Notification opt-out rate. Must not increase.
- Latency p95: brief generation under 3 seconds. (Pre-meeting context means the 5-min lead time hides most latency, but late generation is wasted.)
- Cross-mailbox / cross-context privacy: zero incidents where a brief leaks context the user shouldn't see.

---

## 8. Risks and Launch Approach

**Risks:**
1. **Hallucinated history risk** — brief invents a "last time we discussed" that didn't happen. Mitigation: ground every claim in a cite-able source (specific email ID, meeting note, doc), refusal-to-generate path when source is weak.
2. **Privacy / context-overreach risk** — brief surfaces info the user has but the meeting attendee doesn't expect to be surfaced (HR notes, internal threads). Mitigation: role-aware filtering, IT admin controls on what sources feed the brief.
3. **Adoption risk** — users don't trust the brief enough to rely on it instead of manual prep. Mitigation: launch with a "see sources" link on every claim, build trust through transparency.

**Launch approach:**
- **Phase 1 (8 weeks)**: Internal Microsoft pilot — 1000 IC + manager users. Measure accuracy, thumbs feedback, opt-in rate.
- **Phase 2 (8 weeks)**: External preview with 5 enterprise design partners with active mobile Copilot usage. Tighten the eval scorecard, fix the top 3 patterns surfaced by loss analysis.
- **Phase 3 (rollout)**: Phased GA — admin-opt-in by tenant, gradual user-level enablement, measure mobile DAU lift in real production.

---

## 9. Wrap-Up

The pitch: **The biggest unlock for mobile Copilot is not making the desktop chat surface smaller. It is reimagining what the assistant does in mobile-native moments.** Pre-meeting brief is the highest-leverage starting point because it has frequency, depth of pain, real defensibility from M365's cross-context advantage, and it's the wedge for the broader "moment-specific AI cards" mobile vision.

**Where I've done a version of this:** I own Agents-on-Mobile at M365 Copilot. The mobile parity work — Pin/Unpin GA, Mobile Business Update DRI, Widget + OS Shortcuts spec, third-party agent onboarding for Sales/ESS, Agent Store v2 partnership with Teams platform team — is the foundation this builds on. The 74K-user inventory analysis (82% see agents that don't work on mobile, 5% self-pin vs 53% org-pin, custom-built agent retention at 31.2%) is the data backing the diagnosis above. For the project context, see [microsoft-pm-m365/agents-on-mobile.md](../../../experience/projects/microsoft-pm-m365/agents-on-mobile.md).
