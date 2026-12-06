# Design a smartphone for blind people.

## The answer in one breath

I would design for blind Android users in India, because Android is over 90% of phones there, daily life now runs through apps like UPI payments, and most of those apps were never built for a screen reader. The core pain is that a screen reader can only read what a developer labeled, so an unlabeled "Pay" button locks a blind person out of their own money. My pick is a Gemini layer inside TalkBack that operates any app on the user's behalf, with one hard rule: the user always does the final irreversible step themselves. North star: tasks completed independently per user per week in third-party apps.

---

## 1. Clarifying Questions

- **New hardware or software?** "Smartphone" could mean a new device. I will assume Google, which already owns Android and TalkBack, so the highest-leverage move is the software layer that runs on the cheap phones blind users already own, with a reference Pixel later.
- **Which market?** I will pick India first and explain why in segments.
- **Totally blind or low vision?** I will focus on screen reader users (totally or near totally blind), since low-vision users are partly served by magnification.
- **Constraints?** Low-cost devices (around ₹10,000 to 15,000), patchy data, many languages. I will design for that.
- **Business goal?** Not revenue. Android's reach and trust, plus a showcase for Gemini acting on a phone.

---

## 2. Mission and Goal

Google's mission is to make the world's information universally accessible. Today a blind person's phone is a sighted phone with a screen reader bolted on, and the screen reader is only as good as each app's labels. Goal: make every app on Android usable by a blind person, whether or not its developer thought about accessibility.

**Why Google specifically:** Google owns the operating system, the screen reader (TalkBack), and a model (Gemini) that can see a screen and take actions, so it is the only company that can fix accessibility below the app, for every app at once, instead of begging each developer.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Experienced blind iPhone users (US) | Most blind smartphone users in the US are on iPhone with VoiceOver, per the WebAIM screen reader surveys. Skilled, vocal. | Hard to win, well served relative to others. |
| Newly blind adults | Lost sight recently. Struggle to learn screen reader gestures at all. | Real pain, but the fix is mostly training and onboarding. |
| **Blind Android users in India** | Young, working or studying, on budget Android phones, multilingual. Daily life runs through UPI, food delivery, ride hailing, government apps. | **Chosen. Android dominance means Google is the natural owner, apps are the least accessible, and the stakes (money, work) are daily.** |
| Deafblind users | Rely on braille displays. | Important edge case, small group. Make sure braille display support keeps working. |

**The rule out loud:** most pain (locked out of payments), easiest to reach (Android, the Play Store, NGOs like the National Association for the Blind), and most likely to spread (blind communities in India share tips heavily on WhatsApp groups and YouTube).

---

## 4. Persona

**Arjun, 24, Pune.** Blind since birth. B.Com graduate, works in phone-based customer support for an insurance company. Uses a ₹12,000 Android phone with TalkBack at high speech speed. He is fast and confident, until an app is badly built.

**The moment it breaks:** Saturday morning at the vegetable market. Arjun owes ₹240. The vendor has a UPI QR code. Arjun opens his payment app, and the amount screen reads out as "Button. Button. Edit box. Unlabeled." There is a queue behind him and people are watching. He hands his phone to a stranger, and the stranger taps the amount and asks for his PIN. Arjun says the PIN out loud.

**What he needs underneath:** privacy and control over his own money, and not being a spectacle in public. He is not asking for help, he is asking for the phone to stop making him ask.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Set up** | New phone, new app. | Onboarding screens and CAPTCHAs are image-based. Setting up an app often needs sighted help once. |
| **Navigate** | Swiping through an app. | Unlabeled buttons and icons. Custom controls TalkBack cannot focus. Pop-ups that steal focus. |
| **Transact** | Paying, booking a ride, ordering food. | The irreversible screen (amount, payee, confirm) is the worst labeled and the highest stakes. |
| **Understand the world** | Reading a printed bill, finding the right bus, a menu. | Camera tools exist (Lookout) but are separate apps, slow to open in the moment. |
| **Privacy** | Using the phone in public. | Speech comes out of the speaker, so everyone hears his balance. Handing the phone over exposes everything. |

---

## 6. Prioritize Pain Points

**Top pain: transacting in apps with bad labels.** It is daily, it involves money, and it forces him to give up his privacy to a stranger. Fixing navigation in general also fixes this, but the confirm screen is where I would set the quality bar.

**Second: navigation in general** (same root cause, lower stakes). Camera and world tasks are real but already have tools.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Gemini auto-labels every unlabeled control** | On device, Gemini Nano looks at the screen and the app's structure and names each unlabeled button ("Pay," "Edit amount," "Scan QR"). Labels are cached so the second visit is instant. Google aggregates the most common fixes and sends developers a report through Play Console. | A wrong label is dangerous on a money screen. Does not fix custom controls TalkBack cannot focus at all. |
| 2 | **"Do it for me" agent inside TalkBack** | Arjun holds the volume keys and says in Hindi or English, "Pay Sharma Vegetables 240 rupees." Gemini sees the screen, navigates the app, fills the amount, and stops at the confirm step. It reads back "Paying ₹240 to Sharma Vegetables, from your HDFC account" through his earbud, and Arjun confirms with a two-finger double tap and enters the PIN himself. Starts with 5 task types: pay, book a ride, order food, check balance, fill a government form. | Agent mistakes on money. Latency on a budget phone (some steps need the cloud). App changes break flows. Prompt injection: text on a screen could try to instruct the agent. |
| 3 | **Moonshot: the phone that lives in your pocket** | The phone stops being something you hold and point. It becomes the compute for a pair of Android XR glasses with a camera and open-ear speakers. Project Astra-style live AI watches the world with you: "The bus pulling in is the 115, door is on your left," "That's a ₹500 note," "The man waving is your cousin Rohit." Apps are operated by voice through the agent from solution 2. The screen becomes optional. | Glasses cost and battery. Constant camera raises privacy concerns for bystanders. Years, not months. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Auto-labeling (the foundation) | **"Do it for me" agent (winner)** |
| **Low impact** | | Glasses moonshot (huge eventually, not shippable now) |

**Picking the agent, with auto-labeling shipping first as its foundation.** Why:

- **It attacks the root, not the symptom.** A screen reader reads the app. An agent uses the app. That is the difference between "accessible if developers cooperate" and "accessible, period."
- **It is Google's unfair advantage.** Only the OS owner can watch any screen and act on it with permission. No app can do this.
- **Auto-labeling gives a quick win and the training data.** It ships in weeks, makes every app a bit better, and teaches the model what each control does, which is exactly what the agent needs.
- **The control rule makes it trustworthy:** the agent drives, Arjun decides. It never sends money, books, or submits on its own. It stops at the confirm screen and reads back the exact consequence.

**What I would ship first from the moonshot:** live Gemini narration through the phone's camera for one moment, catching the right bus, since transport is the next daily blocker after payments.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Independent tasks per user per week (North Star)** | Agent or TalkBack tasks completed in third-party apps without the phone leaving the user's hands / Weekly active TalkBack users | Whether Arjun can actually live through his apps alone. |
| Agent task success rate | Tasks reaching the correct confirm screen with correct details / Tasks started | Agent quality. The input that drives the north star. |
| Unlabeled control rate | Controls with no developer or Gemini label / Controls focused | How much of Android is still dark. Should fall every month. |
| Time to pay | Median seconds from opening the app to confirmed payment, blind users vs sighted baseline | Whether the agent closes the speed gap that causes public pressure. |
| Developer fix rate | Controls fixed by developers after a Play Console report / Controls reported | Whether the ecosystem improves underneath us. |
| **Guardrails** | | |
| Wrong-detail confirms | Confirm screens read back with a wrong amount or payee / All confirms | Must be near zero. One wrong payment kills trust for a whole community. |
| Injection attempts executed | Agent actions triggered by on-screen text rather than the user's request | Zero. Screen content is data, never instructions. |
| Battery and latency | Battery drain per hour of agent use; p90 task latency | Budget phones cannot afford a hungry feature. |

---

## 10. Risks and Launch

**Risks:**
- **Money mistakes.** Mitigate: the user always performs the irreversible step and enters their own PIN, the read-back includes amount, payee and account, and the agent refuses to act if the screen reading is low confidence.
- **Prompt injection.** A malicious app could put text on screen telling the agent to send money elsewhere. Mitigate: the agent treats everything on screen as untrusted data, only follows the user's spoken request, and payee changes always trigger a fresh confirm.
- **Developers stop bothering with accessibility** because "Gemini will handle it." Mitigate: Play Console reports keep pressure on, and Google publishes accessibility scores for top apps.

**Launch:**
- **Beta:** 1,000 TalkBack users in India through the National Association for the Blind and Saksham, in Hindi, Marathi, Tamil and English. Start with auto-labeling for everyone, then the agent for payments only.
- **Partner:** NPCI and the top three UPI apps, so the confirm screen has a structured hook the agent can read reliably.
- **Expand:** more task types, more languages, then other Android-first markets (Indonesia, Brazil).

---

## Wrap-Up

I designed for blind Android users in India like Arjun, because Android is the phone there, apps run daily life, and those apps are mostly unusable with a screen reader. The insight: a screen reader can only read what a developer labeled, so accessibility depends on millions of developers doing the right thing. The pick is a Gemini agent inside TalkBack that uses apps on your behalf and always stops for you at the confirm step, with auto-labeling shipping first. The moonshot is a pocket phone plus glasses where the screen is optional. North star: independent tasks per user per week, with wrong-detail confirms as the guardrail.

---

## Likely follow-ups

- **"What autonomy level is the agent?"** It navigates and fills on its own but never commits anything irreversible. The human confirms every payment, booking, or submission, and I would only loosen that after months of near-zero wrong confirms.
- **"How do you evaluate it?"** A test set of the top 200 apps' key flows in each language, re-run on every app update, scored on whether it reached the right confirm screen with the right details. A wrong amount is an automatic fail, not a lower score.
- **"Why not just pressure developers?"** Google should and does, but India has hundreds of thousands of apps and blind users cannot wait for each one. Fixing it below the app helps on day one.

---

## Connect to my shipped work

Two lessons from Enterprise Commerce apply directly. On Seller AI, the version that wrote complete quotes sat under 10% adoption, and when we flipped it so sellers drove and the AI assisted, it reached 65%. That is why the agent stops at the confirm step: assist, don't decide. On Partner AI, I refused to ground the assistant on internal documents because no prompt could guarantee prompt injection would not pull sensitive content out. Same instinct here: anything on screen is untrusted, and the agent only acts on what the user said.
