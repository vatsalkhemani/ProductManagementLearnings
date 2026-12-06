# Design an Alarm for the Blind

## 1. Clarifying Questions

- **Who is building this?** A consumer electronics company, a tech company, or an accessibility nonprofit? I will assume a consumer electronics company (like Philips or Braun) looking to expand into accessible products.
- **Region?** US market first. ~7 million Americans have significant vision loss.
- **Form factor open?** Hardware, software, or either? I will explore both before picking.
- **Price range?** Mainstream consumer ($30-80), not luxury or medical-grade.
- **Scope?** Just the alarm, or a broader accessible bedside device? I will keep it focused on the alarm use case.

---

## 2. Mission and Goal

Mission: make everyday products work for everyone, regardless of ability. Goal: design an alarm that blind users can operate independently with confidence and dignity.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| **Totally blind (primary)** | No functional vision. Relies on touch, sound, spatial memory. | **Chosen: highest need, most underserved. If it works for them, it works for everyone.** |
| Low vision / partially sighted | Can see some shapes, contrast, large text. Uses magnification. | Partially served by existing large-display alarms. Less acute need. |
| Blind + hard of hearing (dual sensory) | Needs haptic/vibration as primary modality. | Important edge case to design for but smaller population. |

**Why totally blind wins:** Design for the hardest case first. A product that works for someone with zero vision will also work for low-vision and sighted users. The reverse is not true.

---

## 4. Pain Points

Walking through the alarm experience for a totally blind user:

| Stage | Pain Point |
|---|---|
| **Set the alarm** | Standard alarm clocks rely on visual displays and touchscreens. Setting the time requires seeing numbers. This creates dependency on a sighted person. |
| **Confirm it is set** | No way to verify the alarm is correctly set without sight. "Is it 7:00 AM or 7:00 PM?" Uncertainty erodes trust. |
| **Wake up** | Standard alarms work fine here (sound). But snooze vs dismiss is often a tiny visual distinction between buttons. |
| **Check the time** | In the middle of the night, you cannot glance at the clock. This feels isolating. |

**Emotional needs (as important as functional):**
- **Independence** -- "I can do this myself without asking anyone"
- **Dignity** -- "This does not make me feel different or lesser"
- **Confidence** -- "I trust the alarm is set correctly and will work"

---

## 5. Prioritize Pain Points

The **Set** and **Confirm** stages are the core blockers. If a user cannot independently set an alarm and trust it is correct, the product fails. Wake-up and time-check are secondary (sound works for wake-up; time-check is a nice-to-have).

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Smartphone app with screen reader** | Leverage existing accessibility (VoiceOver, TalkBack) on the phone's native alarm. | Depends on phone charge, updates, learning the phone. Not a dedicated device. Many older blind users do not use smartphones. |
| 2 | **Smart speaker integration** | "Alexa, set alarm for 7 AM." Fully voice-driven. | Depends on Wi-Fi, power, cloud service. No tactile confirmation. Feels like talking to a computer, not using your alarm clock. |
| 3 | **Dedicated hardware alarm with braille + voice** | Physical device with tactile controls, voice activation, and audio confirmation. Fixed location on nightstand. | Higher build cost. Needs manufacturing investment. Niche market. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Smart speaker integration (already exists, just needs better voice UX) | **Dedicated hardware alarm (winner)** |
| **Low Impact** | Smartphone app (already partially solved by OS accessibility) | -- |

**Picking dedicated hardware.** Here is why:

- **Reliability:** Physical device with backup battery. No Wi-Fi dependency, no app updates, no cloud outages. For someone who cannot visually verify if their alarm is working, reliability is non-negotiable.
- **Tactile trust:** A fixed device on the nightstand that you can touch and operate by feel. You know where it is. You know how it works. This builds confidence.
- **Dignity:** It looks like a normal alarm clock. It does not look like a medical device or require a "Hey Alexa" every night. Independence without performative accessibility.

Smart speakers are the alternative for tech-savvy users, but the dedicated device serves the widest range of blind users.

---

## 8. Product Design

### Core Features

**Braille + tactile controls:**
- Raised braille labels on all buttons
- Distinct button shapes by function: smooth for snooze, ridged for dismiss, raised dot for set
- Tactile click feedback on every press

**Voice activation + confirmation:**
- "Set alarm for 7 AM" / "What time is it?" / "Snooze"
- Audio confirmation: "Alarm set for 7:00 AM, Monday through Friday"
- Works alongside physical buttons, not as a replacement

**Backup battery:**
- Built-in rechargeable battery for power outages
- Audio alert: "Running on backup battery" when power disconnects
- For someone who cannot see if the display went dark, this is essential

**Standard form factor:**
- Looks like a normal bedside alarm clock
- LCD display still present (for sighted helpers or low-vision users)
- Does not signal "assistive device" visually

### Additional Considerations
- Vibration pad (under pillow) for users who are also hard of hearing
- Multiple alarm presets: "Weekday" and "Weekend" toggle
- Gentle volume ramp-up option

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Independent setup rate (North Star)** | Users who set alarm without sighted help / Total users | Core value: independence |
| Setup success rate | Alarms set correctly on first attempt / Total setup attempts | Usability of tactile + voice controls |
| Daily active usage | Users who use the alarm on any given day / Total device owners | Retention and trust |
| Support ticket rate | Support inquiries / Units sold (per month) | Product intuitiveness |
| **Guardrails** | Return rate (< 5%), missed alarm reports, NPS among accessibility communities | Product-market fit and trust |

---

## 10. Risks and Launch Approach

**Risks:**
- **Niche market size:** ~7M Americans with significant vision loss. Mitigate by designing for mainstream appeal (sighted users also benefit from voice-set alarms and backup batteries).
- **Manufacturing cost:** Braille + tactile controls add per-unit cost. Mitigate by keeping the feature set focused and targeting $50-60 price point.

**Launch approach:**
- Partner with the American Foundation for the Blind and National Federation of the Blind for user testing and distribution
- Beta with 200 users across different blindness levels, ages, and tech comfort
- Launch through accessibility retailers + Amazon, with mainstream positioning ("the alarm that just works -- for everyone")

---

## Wrap-Up

Designing for totally blind users (hardest case first). Core problem: you cannot independently set and trust a standard alarm. Solution: dedicated hardware with braille controls, voice activation, audio confirmation, and backup battery -- all in a normal alarm clock form factor. Dignity and independence drive every design choice. North star: independent setup rate. Launch through accessibility partnerships with mainstream positioning.
