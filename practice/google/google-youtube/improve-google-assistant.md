# How would you improve Google Assistant, now that it's Gemini on devices?

## The answer in one breath

Gemini replacing Assistant on phones, Nest speakers and cars made the assistant far smarter, but the job people hired Assistant for was never intelligence, it was reliably getting things done while their hands are busy, and the hardest version of that is a household where one tired parent carries the mental load for everyone. I'd improve it for parents running a family from the kitchen Nest Hub. My pick is **Household Follow-Through**: Gemini knows who's in the home, takes "remind Leo about his permission slip when he leaves" and delivers it to Leo's watch at the door, keeps shared lists and routines, and confirms back, all on top of a fast, boring, never-fails path for timers, alarms and lights. The north star is household follow-throughs delivered to the right person and acted on, per active home per week.

---

## 1. Clarifying Questions

- **Which surface?** Gemini now runs where Assistant did: Android phones, Nest speakers and displays (Gemini for Home), Android Auto, Wear OS and Google TV. I'll focus on the home, because that's where the transition has hurt most and where the assistant is shared by several people.
- **Goal?** Engagement and retention of the home ecosystem, plus trust in Gemini as the default assistant. I'm not optimizing for subscriptions, though richer household features could sit in Google One AI plans later.
- **Region?** US first, English, then the largest Nest markets.
- **Constraints?** Families include kids under 13, so Family Link rules and voice-only kid profiles apply.

---

## 2. Mission and Goal

Google's mission is to organize the world's information and make it useful; the assistant's version of that is **making it useful at the moment you need it, without a screen.** Goal: **make Gemini the thing that keeps a household running, not just a smarter speaker that answers questions.**

**Why Google in particular:** Google is the only company with all of the pieces of a family's day in one place: Calendar and Gmail (where school emails and appointments live), Family Link (who the kids are), Voice Match (who's talking), Nest devices in the kitchen, Wear OS and Android on everyone's wrist and pocket, and Maps for "when he leaves." With the Gemini app at about 1B users, the model and the brand aren't the constraint; the experience on the device is. Amazon is rebuilding the same thing with Alexa+, and whoever owns the household wins the home for a decade. Assistant passed 500M monthly users years ago; the risk now is losing them in the handover.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Phone power users | Ask Gemini complex questions, plan, write | Well served by the Gemini app already. |
| Drivers | Android Auto, hands and eyes busy | High need, but narrow tasks (navigation, messages, music) and safety-limited. |
| Older adults living alone | Reminders, calls, check-ins | Important and underserved. Phase 2, with family check-in features. |
| **Parents running a busy household** | **Two or more people, kids, a Nest Hub or speaker in the kitchen, shared calendars** | **Chosen. Highest frequency of use, the most multi-person tasks, and the group most hurt when basic commands got less reliable.** |
| People with motor or vision disabilities | Voice as the primary interface | Needs the reliability floor most. The fast path I build helps them first. |

**Why households:** most pain times easiest to reach times most likely to spread. Tens of millions of Nest devices sit in kitchens. Households hit the assistant dozens of times a day, and their pain is the multi-person stuff no chatbot solves. A family that says "we couldn't run the morning without it" doesn't switch to Alexa.

---

## 4. Persona

**Ana, 41, an ER nurse in Columbus, Ohio, with two kids (Leo, 11, and Sofia, 7) and a husband who works early shifts.** The Nest Hub on the kitchen counter is the family's control tower.

**The moment it breaks:** 6:40am. Ana is making lunches with peanut butter on both hands. She says: "Hey Google, set a 12 minute timer for the eggs, and remind Leo about his field trip form when he leaves." The new Gemini voice takes two seconds, sets the timer, then asks what time she wants the reminder and sets it for her, on the kitchen Hub. Leo is upstairs and leaves through the garage. She shouts up the stairs instead. Leo forgets the form. At 9:15 the school texts her, mid-shift.

**The need underneath:** relief from being the household's only memory. Ana doesn't need a smarter conversation partner. She needs to hand something off and trust it'll land with the right person at the right moment, so she can stop holding it in her head.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Ask** | Speaks with hands busy | Simple commands got slower in the switch to an LLM. Sometimes it chats when it should just act. |
| **Act** | Expects it done | Works for "me," fails for "Leo" or "everyone." Each family member is a separate island. |
| **Confirm** | Wants to know it worked | Vague confirmations. "OK" doesn't tell her it'll reach Leo's watch at 7:50. |
| **Follow through** | The moment the task matters | Reminders fire by time, not by moment (leaving, arriving, after school). They reach the wrong person or no one. |
| **Return** | Next morning | If it failed once, she goes back to shouting upstairs. Trust lost in one miss is slow to rebuild. |

---

## 6. Prioritize Pain Points

**Top pain: Act plus Follow through for other people.** Delegating to the household is the job only a home assistant can do, and today it barely works beyond time-based reminders. **But the precondition is Ask.** If timers and lights get slower or flakier, nothing I build on top will be trusted. So I rank them: reliability floor is the P0 I won't launch without; household follow-through is the improvement I'd lead with.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **The fast path** | A small on-device model on the Nest or phone recognizes the top 30 or so simple intents (timers, alarms, lights, volume, "what's the weather") and sends them straight to the old reliable handlers, aiming for under a second. Gemini only gets involved when the request actually needs reasoning. One rule: never answer a command with a paragraph. | Routing mistakes (a "simple" command that wasn't). Two code paths to maintain. |
| 2 | **Household Follow-Through** | Gemini knows the household (Google Family group plus Voice Match). Ana can assign to anyone: "remind Leo when he leaves," "add diapers to Marco's list when he's at Target," "tell everyone dinner's at 6." It picks the right moment (Wear OS or phone geofence, a calendar event ending, arriving home) and the right device (Leo's watch, the kitchen Hub, Marco's car). Confirmation is specific: "I'll remind Leo on his watch when he leaves home, around 7:50." Leo can mark it done, and Ana sees a quiet checkmark. | Kids' devices, permissions and Family Link rules. Getting the moment wrong ("when he leaves" fired at 2am). Spouses don't want to be nagged by an algorithm. |
| 3 | **Wild card: the family chief of staff that reads the paper trail** | Most household chaos arrives as paper and email: the school newsletter PDF, the soccer club's schedule change, the flyer on the fridge. On Sunday night, the kitchen Hub (with the parents' opt-in to Gemini reading their Gmail) reads that week's school and club emails, and Ana can snap a photo of the fridge flyer. Gemini proposes the week: "Tuesday is picture day, Thursday Leo needs a field trip form and $12, Sofia's practice moved to 5:30, which conflicts with Marco's shift." It asks who owns each item and turns approvals into Follow-Throughs. Later, with an Astra-style camera on the Hub, she could just hold up a paper and say "deal with this." | Errors on dates are costly, so nothing goes on a calendar without a tap to approve. Reading kids' school emails is sensitive, so it's parent-account only and opt-in per sender. |

**Does this exist today?** Partly. Assistant added assignable reminders for Family group members back in 2019, but they fire at a time, land on a speaker or phone, and nobody knows if they were done. What's missing is delivery at the right *moment* (leaving, arriving, after practice) to the right person's own device, with a closed loop back to the parent.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Fast path: the P0 reliability floor | **Household Follow-Through (winner)**: new identity and delivery plumbing across devices |
| **Low Impact** | | Chief of staff: high delight, needs Follow-Through underneath it |

**Picking Household Follow-Through, shipped on top of the fast path.** It solves the top pain, it's a job no chatbot or competitor phone assistant can do without the household graph, and it turns Gemini from "a better answer" into "a reason the home runs." The fast path isn't the pick because it's restoring a promise, not making a new one, but it ships first, because one failed timer erases ten good reminders.

**From the wild card, I'd ship school-email-to-week first.** Gemini in Gmail already summarizes and extracts; pointing it at a handful of opted-in senders (the school, the club) and producing a Sunday plan Ana approves is a contained version with clear value and a human in the loop.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Household follow-throughs acted on (North Star)** | Assigned reminders and handoffs that reached the assigned person at the intended moment and were marked done or acted on / Active households / Weeks | Whether the assistant is actually carrying part of the household's load. |
| Simple command success rate | Top-30 intents completed on the first try without a repeat or correction / Top-30 intent attempts | The reliability floor. I'd want this above where Assistant was before the switch. |
| Fast path latency | P90 time from end of speech to action for top-30 intents | Feels instant or doesn't. |
| Household setup rate | Homes with 2+ members on Voice Match and in the Family group / Homes with a Nest device | Whether the household graph exists for Follow-Through to use. |
| **Guardrails** | | |
| Wrong-person or wrong-moment deliveries | Follow-throughs delivered to the wrong person or outside the intended moment / All follow-throughs | One mistake here feels like a privacy breach or a nag. |
| Notification mutes and opt-outs | Household members muting Follow-Throughs within 30 days / Members receiving them | Are we nagging family members into turning it off? |
| "Repeat yourself" rate | Commands repeated within 10 seconds / All commands | Frustration, across every intent. |

---

## 10. Risks and Launch

**Risks:**
- **Reliability regression during the handover.** Mitigate: the fast path ships first, and Follow-Through only launches in homes whose simple command success rate is at or above the old Assistant baseline.
- **Privacy within the family.** Mitigate: teens see and control what they're assigned, parents can't read kids' private reminders, and nothing reads Gmail without explicit opt-in.
- **Feels like surveillance or nagging.** Mitigate: frequency caps per person, quiet hours, and every family member can pause it for themselves.

**Launch:**
- **Phase 1:** fast path to all Gemini for Home devices, measured against the pre-switch Assistant baseline on command success and latency.
- **Phase 2:** Follow-Through beta with 20,000 US households that already use Family Link and Wear OS, the cleanest setup for "remind Leo when he leaves."
- **Phase 3:** A/B test in a broader set of homes, ship decision on follow-throughs acted on, with mutes and wrong-person deliveries under agreed bars. Then the Sunday plan from school emails.

---

## Wrap-Up

Gemini on devices made the assistant smarter but the job is getting things done with your hands full, and the hardest version is a household. For Ana, the kitchen Hub should take "remind Leo when he leaves" and land it on his watch at the door, not explain that it can't. Household Follow-Through is the pick, built on a fast, never-fails path for simple commands that ships first. North star: follow-throughs that reach the right person and get acted on, with wrong-person deliveries and opt-outs as guardrails. The long-term version reads the school emails and the fridge flyer and proposes the family's week.

---

## Likely follow-ups

- **"Isn't the real problem just that Gemini is slower than Assistant? Why not fix that only?"** That's the P0 and I'd ship it first, but fixing latency only gets back to parity. Users won't stay because it's as good as before; they'll stay because it does something for the family that nothing else does.
- **"How does Gemini know 'when he leaves'?"** Leo's watch or phone leaving the home geofence, or his first calendar event, with a fallback time Ana confirms. If it can't know, it says so and asks for a time.
- **"What about Alexa+?"** Amazon has the speakers and is going after the same household. Google's advantage is the graph Alexa doesn't have: Gmail and Calendar where the school's emails and appointments already live, and Android and Wear OS on every family member.

---

## Connect to my shipped work

This is the same sequencing I used on Daily Brief in M365 Copilot mobile. The big vision was a personalized proactive assistant, but I shipped a simple win on existing permissions first to prove the loop (notification, open, value, come back), then layered personalization on top. Users coming back three or more days a week went from 17% to 26%. I also held the bar on what went into the brief, because one bad item makes users distrust the whole thing, which is exactly why the fast path ships before Follow-Through here. And Record taught me the entry point decides adoption: moving voice capture into the Chat tab, with auto-start, is what doubled voice usage over Dictate.
