# How would you design a M365 Copilot mobile experience?

## 1. Clarifying Questions

- **Which platform?** iOS, Android, or both? I will assume both, but design mobile-first principles that are platform-agnostic.
- **New app or integrated?** A standalone Copilot mobile app, or embedded in existing M365 mobile apps (Outlook, Teams)? I will focus on a unified Copilot mobile surface -- one place, not scattered across apps.
- **User scope?** Enterprise M365 subscribers only, or also personal/education? I will focus on enterprise knowledge workers since that is where Copilot is licensed and differentiated today.
- **What does success look like?** Adoption (DAU), productivity gains, or retention? I will anchor on mobile DAU as the primary goal -- get people using Copilot on their phones regularly.

---

## 2. Mission and Goal

Microsoft's mission is to empower every person and every organization on the planet to achieve more. For M365 Copilot on mobile, the goal is to extend that into the moments when people are away from their desks -- commutes, gaps between meetings, walks, waiting rooms.

The key insight: for ICs, mobile productivity is not about creating documents. It is about clarity, capture, and control in small moments. Stop trying to shrink the desktop onto a phone. Design for the moments that are uniquely mobile.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| Students | Learning, assignments, group projects | Not the core Copilot audience. Education SKU is separate. |
| Frontline workers | Retail, manufacturing, healthcare -- mobile-first already | Different product needs, specialized workflows. Worth a separate answer. |
| Executives | Strategic thinking, high-level reviews, external-facing | Small segment, already have EA support for many of these tasks. |
| Managers | Coordinate teams, review work, make decisions | Better served by desktop Copilot features (dashboards, reviews). |
| **ICs (Individual Contributors)** | **Do the work, attend meetings, manage their own time** | **Chosen: largest group, most unstructured mobile time (commutes, gaps between meetings), and least well-served by current Copilot features that skew toward managers and executives.** |

---

## 4. Pain Points

Walking through the IC's day and where mobile moments go to waste:

| Journey Stage | Pain Point |
|---|---|
| **Morning before desk** | No clarity on priorities. Too many emails, messages, and tasks competing for attention. No single view of what matters most today. |
| **Micro-gaps (between meetings, waiting)** | 5-10 minute gaps are wasted scrolling social media. Could be productive if the right actions were surfaced, but the phone offers nothing useful from work. |
| **On the move (walking, commuting)** | Lost thoughts and tasks. Ideas and to-dos pop up during walks and commutes, but there is no quick capture that connects to work context. "I had a great idea on my commute but forgot it by the time I sat down." |
| **Before/after meetings** | Unstructured meeting output. Meetings end with vague action items. Notes are scattered or nonexistent. "What did we actually decide in that meeting?" |
| **Travel / working from hotel** | Travel breaks continuity. Working from the airport or hotel kills flow. No bridge between desktop and mobile work. |

---

## 5. Prioritize Pain Points

The top three pain points to solve:

1. **No clarity on priorities (Morning + micro-gaps)** -- this affects every single IC every single day. If Copilot can answer "what should I do right now?" on a phone screen, it earns a permanent place on the home screen.
2. **Lost thoughts and tasks (On the move)** -- universal pain. Every knowledge worker has lost a good idea because they could not capture it fast enough. This is a uniquely mobile problem.
3. **Unstructured meeting output (Before/after meetings)** -- meetings are the single biggest time sink for ICs. Bridging the gap between "meeting happened" and "I know exactly what to do next" is high-value and high-frequency.

Travel continuity is real but lower frequency. I will deprioritize it for v1.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Work Radar (Home Screen Cards)** | Copilot surfaces the top 3-5 things that need attention right now. Priority-ranked cards updated throughout the day. "Reply to Sarah's email (she's waiting on you)" / "Review the spec before your 2pm" / "Your PR has comments." Not a notification dump -- a curated, contextualized priority list. | Needs strong signal processing to avoid surfacing noise. If prioritization is wrong, trust erodes fast. |
| 2 | **Spark (Zero-Friction Capture)** | One-tap voice capture from lock screen or widget. "Follow up with Alex about the API after Thursday" -- Copilot transcribes, parses intent, creates task, links to the right contact and project. Also captures text, photos, links -- all auto-categorized. Capture in 5 seconds, organize later (or let Copilot do it). | Voice recognition accuracy in noisy environments. Privacy concerns with always-listening perception. Need to nail the "auto-categorize" or it becomes another inbox. |
| 3 | **Meeting Autopilot (Prep + After)** | Before: 5-minute prep card with attendees, agenda, last meeting's open items, relevant docs. "Sarah is going to ask about the timeline. Here's where the project stands." After: auto-generated summary with decisions, action items, follow-ups. "You agreed to send the revised spec by Friday. Want me to create a reminder?" Shared with attendees for alignment. | Requires Teams meeting recording/transcript. Prep quality depends on calendar and doc metadata. May duplicate existing Teams Copilot features -- needs clear mobile differentiation. |
| 4 | **Commute Mode (Voice-First)** | Activate by voice or one tap. "Read me my priority emails" / "Summarize what happened on Teams while I was in meetings" / "Draft a reply to Mark: let's push the deadline to next Wednesday." Optimized for driving, walking, transit. All output queued as drafts for review at the desk. | Voice-first UX is hard to get right. Driving mode has safety/liability implications. Draft quality needs to be high enough that editing is minimal. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Spark -- zero-friction capture (winner)** -- widget + voice capture is technically straightforward, solves the most universal IC pain, and builds a daily habit fast | Meeting Autopilot -- high value but depends on Teams integration, transcript availability, and avoiding overlap with existing Copilot in Teams |
| **Low Impact** | Work Radar -- powerful once the prioritization engine is tuned, but getting that engine right is a cold-start problem | Commute Mode -- voice-first UX is niche and complex, liability concerns for driving, lower frequency use |

**Picking Spark.** It directly addresses the most universal pain point (lost thoughts and tasks), is buildable as a lock-screen widget with voice-to-text + intent parsing, and creates the daily habit that makes Copilot Mobile sticky. Every knowledge worker has lost a good idea because they could not capture it fast enough. Making capture a 5-second action from the lock screen is the breakthrough.

Ship Spark first, then layer Work Radar as the "morning check-in" surface and Meeting Autopilot as the "meeting companion."

---

## How These Fit Together

| Moment | Solution | Time Required |
|--------|----------|--------------|
| Morning (before desk) | Start My Day via Work Radar | 60 seconds |
| Between meetings | Micro-actions from Work Radar | 2-5 minutes |
| Walking to lunch | Spark capture | 10 seconds |
| Before a meeting | Meeting Autopilot prep | 3 minutes |
| After a meeting | Meeting Autopilot summary | 1 minute |
| Commuting | Commute Mode | 10-20 minutes |

---

## 8. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Mobile Copilot DAU (North Star)** | Unique users who complete at least one Copilot action on mobile per day / Total Copilot-licensed users | Whether the mobile experience is earning a daily place in IC workflows |
| Spark captures per user per week | Total captures (voice + text + photo) / Active Spark users (trailing 7 days) | Whether capture is becoming a habit |
| Capture-to-action rate | Captures that result in a completed task, email, or calendar event within 7 days / Total captures | Whether captured thoughts actually turn into work output |
| Time-to-capture | Median seconds from app launch (or widget tap) to completed capture | Whether the "5-second capture" promise holds |
| **Guardrails** | | |
| Notification opt-out rate | Users who disable Copilot mobile notifications / Total users with notifications enabled | Ensures we are not creating fatigue |
| Desktop Copilot DAU | Same formula as North Star but for desktop | Ensures mobile is additive, not cannibalizing desktop usage |
| Enterprise admin override rate | Orgs that disable Copilot mobile features / Total orgs with Copilot licenses | Ensures IT teams are comfortable with the data access model |

---

## 9. Risks and Launch Approach

**Risks:**
- **Adoption inertia:** People do not think of M365 as a mobile-first experience. Copilot Mobile needs to prove value in the first session or users will not come back. Mitigation: onboarding flow that walks through one Spark capture and one Work Radar card, so the value is felt immediately.
- **Notification fatigue:** Work Radar and Meeting Autopilot could easily become noise. Mitigation: start with conservative defaults (3 cards max, no push notifications until user opts in), and let the user tune frequency.
- **Enterprise IT concerns:** Mobile means data on personal devices. IT admins will worry about data leakage, especially with voice capture. Mitigation: build on Microsoft Intune and MAM policies from day one. All captures stay within the M365 boundary. No local storage of sensitive data.
- **Privacy perception:** Voice capture from lock screen may feel invasive even if it is only activated on tap. Mitigation: clear visual indicators when recording, no background listening, and explicit consent flows.

**Launch approach:**
- Dogfood internally at Microsoft for 4 weeks (ICs in engineering and marketing orgs -- high meeting load, lots of mobile time)
- Expand to 10-15 enterprise design partners across industries for 6 weeks
- Measure: DAU, captures per user, capture-to-action rate, and qualitative feedback on trust
- Ship to GA if DAU retention at week 4 holds above 30% and enterprise admins report no blockers
- Launch Spark first, then Work Radar in the next release, then Meeting Autopilot

---

## Wrap-Up

Goal: design a M365 Copilot mobile experience that ICs actually use every day. ICs are the right segment because they are the largest group, have the most unstructured mobile time, and are least served by Copilot today. The core reframe: mobile productivity for ICs is not about creating documents -- it is about clarity, capture, and control in small moments. Lead with Spark (zero-friction capture) because it solves the most universal pain, is technically achievable, and builds the daily habit. Key metric: mobile Copilot DAU. Launch by dogfooding internally, then expanding to enterprise design partners with a focus on trust and adoption retention.
