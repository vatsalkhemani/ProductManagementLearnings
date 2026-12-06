# How would you improve Gmail?

## The answer in one breath

Gmail's job is to be the safest, most useful inbox in the world for its roughly 3B users (per Google, January 2026), and its north star is the important email that gets seen and acted on safely. I would improve it for an underserved pair: older adults and the adult children who quietly help run their lives, because today the only way a daughter can protect her mom's inbox is to take her password, which costs the mom her privacy and her dignity. My pick is Trusted Contact: the parent invites a family member who never sees the inbox, but gets alerted on high-risk emails and can be asked for a one-tap second opinion before the parent pays or replies. The north star is the safe-resolution rate on high-risk emails, with the parent's revoke rate as the guardrail that keeps it honest.

---

## 1. Clarifying Questions

- **What does "improve" mean: engagement, revenue, or trust?** I will assume trust and safety. Gmail does not need more opens; it needs people to feel safe in it.
- **Consumer or Workspace?** Consumer Gmail. Workspace already has admin controls.
- **Region?** US first, where elder fraud is well documented, then global.
- **Platform?** Mobile and web. Older adults split between a tablet, a phone, and a desktop.
- **Can I use Gemini?** I will assume yes. Gmail already uses AI to block spam and phishing, and Gemini is in the product.

---

## 2. Mission and Goal

Gmail's mission sits inside Google's: organize information and make it useful, and keep it safe. The goal I am choosing: **cut the harm from scams and missed important emails for older adults, without taking control away from them.**

**Why Google in particular:** Gmail says it blocks more than 99.9% of spam, phishing, and malware, so it already has the best scam classifiers in the world. But the 0.1% that gets through lands disproportionately on the people least equipped to judge it. The FBI's internet crime reports put losses by Americans over 60 in the billions of dollars a year, and rising. AARP counts more than 50 million unpaid family caregivers in the US, and many of them are already doing this job by phone and screenshot. Google has the classifiers, the identity system, and family features (Family Link, family groups) to make this a product instead of a workaround.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Knowledge workers | Heavy volume, want triage and drafting | Well served by Gemini in Gmail and Workspace. Crowded with ideas. |
| Students | Light use, school accounts | Fine as is. |
| Solo business owners on personal Gmail | Customer email mixed with promotions | Real need, closer to a Workspace upsell problem. |
| **Older adults and the family who help them** | **A parent in their 70s or 80s, sharp but less fluent in tech, plus an adult child who "handles the computer stuff"** | **Chosen. Highest harm per mistake, completely underserved by design, and the family member is the natural distributor.** |
| Non-native English readers | Struggle to judge tone and legitimacy | Overlaps with the pick; benefits from the same plain-language explanations. |

**Why this pair:** most pain times easiest to reach times most likely to spread the word. One bad email can cost thousands of dollars, the adult child is easy to reach (and is usually the one who set up the account), and caregivers talk to other caregivers. Designing for the pair, not just the parent, is the unusual move.

---

## 4. Persona

**Joan, 81, a retired bookkeeper in Tucson,** lives alone, sharp, proud, and slower with technology than she used to be. **Her daughter Linda, 52,** is a high school counselor in Phoenix who is already "the IT department" for her mom.

**The moment it breaks:** on a Tuesday, Joan calls Linda, a little rattled. She got an email saying her Geek Squad subscription renewed for $399 and called the number to cancel. The man on the phone was very helpful and is now "processing her refund" with remote access to her computer. Linda tells her to hang up. The same week, Joan missed a real email from her pharmacy saying her insurance denied a refill. It was buried under 40 promotional emails.

Linda's options today are both bad. She can take Joan's password and read everything, which means reading letters from Joan's friends and treating her mom like a child. Or she can do nothing and wait for the next call.

**The need underneath:** for Joan, control and dignity: "I am not helpless, and my email is mine." For Linda, peace of mind: "I'll know if something is wrong before it costs her." Any solution has to serve both, and if it has to pick, it picks Joan.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Receive** | Dozens of emails a day | Important ones (pharmacy, Medicare, bank) look exactly like the promotions around them. |
| **Judge** | "Is this real?" | Scams copy real brands well. Gmail's warning banners are generic and easy to dismiss. |
| **Act** | Clicks, replies, calls the number | The dangerous step happens fast, often by phone, outside Gmail entirely. |
| **Ask for help** | Calls Linda, sends a screenshot | Clumsy, and Joan only asks when she already suspects something. Asking every time feels embarrassing. |
| **Follow through** | Did the real bill get paid? | Nobody knows until a late notice or a missed prescription. |

---

## 6. Prioritize Pain Points

**Top pain: Judge and Ask for help, together.** The harm happens between "this looks real" and "I called the number," and the fix is getting a trusted second opinion into that gap without making Joan feel watched. **Second: Receive,** because a missed pharmacy email is quieter harm but more frequent. I would design the pick around the first and let the second ride on the same rails.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Trusted Contact** | Joan invites Linda from Gmail settings. Linda never sees the inbox. She gets an alert only when something high-risk happens: Joan opens or replies to an email Gmail rates as a likely scam, a new sender asks for payment or gift cards, or someone asks Joan to call a number about a "refund." Joan sees exactly what is shared, with a banner she can tap to pause or remove Linda any time. | Alert fatigue if the classifier is noisy. Risk of misuse by a family member who is the problem (more below). |
| 2 | **Ask Linda (second opinion button)** | On any email, a big "Ask Linda" button sends just that email to Linda, who answers "looks real" or "scam, don't call" in one tap. Meanwhile Gemini gives its own read in plain language: "This looks like a fake renewal. Geek Squad doesn't send invoices like this, and the phone number isn't theirs. Don't call it." | Gemini's read must be right far more often than not. The button must not feel like a training wheel. |
| 3 | **Things to Handle** | A simple list at the top of the inbox, built by Gemini from bills, appointments, prescriptions, and government letters, with due dates, in large text. Joan can optionally share just this list with Linda. | Extraction errors on a due date matter. Overlaps with Gmail's existing summary cards. |
| 4 | **Wild card: Scam Sink** | When Gmail is near-certain an email is a scam, a Gemini agent writes back to the scammer from a sandboxed decoy identity, never Joan's address. It plays a slow, chatty, confused retiree (the UK carrier O2 did a version of this for phone scams with an AI "granny" called Daisy). Every hour a scammer spends on a bot is an hour not spent on a real Joan. The real prize is intelligence: the agent extracts the scammer's payment rails (gift card instructions, crypto wallets, phone numbers, fake sites) and feeds them to Safe Browsing, Gmail filters, Android's scam detection for calls and messages, and law enforcement. | Must never reply to a legitimate sender. Legal and policy review. Compute cost. Could escalate an arms race. |

**Does this exist today?** Pieces. Gmail has strong spam filtering, warning banners on suspicious emails, and Gemini summaries. Consumer Gmail also supports mail delegation, but delegation hands over the whole inbox, which is exactly the dignity problem. Google's family features are built for parents supervising kids, not adult children helping parents. As far as I know, there is no way to give someone safety alerts on your account without giving them your account. That gap is the product.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Trusted Contact + Ask Linda (winner)**: classifiers exist; this is a new sharing model and notification on top | Scam Sink: protects everyone, not just Joan, but heavy policy and safety work |
| **Low Impact** | Things to Handle: helpful, partly covered by existing summary cards | |

**Picking Trusted Contact, with Ask Linda bundled in.** It sits exactly in the gap where harm happens, it reuses Gmail's existing scam signals, and it solves the dignity problem that delegation and password sharing create. Bundling the button matters: alerts protect Joan when she does not notice, and the button lets her ask on her own terms when she does, so she stays the one making the decision.

**From the wild card, I would ship the intelligence half first, without replying to anyone.** Gmail already catches millions of scam emails; mining them for phone numbers and payment details and feeding Android's call and message scam detection protects people even when the scam moves off email to the phone, which is exactly what happened to Joan.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Safe-resolution rate (North Star)** | High-risk emails in protected accounts that end with no risky action (no payment, no reply, no call) or a second opinion first / High-risk emails opened in protected accounts | Whether the safety net catches people in the gap. |
| Protected accounts | Accounts with an active Trusted Contact / Eligible accounts | Reach. |
| Ask usage | "Ask" taps per protected account per month | Joan choosing to use it, the clearest sign it does not feel like surveillance. |
| Second-opinion speed | Median minutes from Ask to the contact's answer | The window before the parent acts alone. |
| Alert precision | Alerts the contact marks "useful" / Alerts sent | Classifier quality as felt by the family. |
| **Guardrails** | | |
| Parent revoke rate | Parents removing their contact within 90 days / Parents who set one up | If Joan feels watched, she turns it off. This is the dignity metric. |
| False alarm rate | Alerts on emails later confirmed legitimate / All alerts | Cry wolf twice and Linda stops reading them. |
| Misuse reports | Reports of coercive setup / Protected accounts | Elder financial abuse is often by family. Target near zero. |

---

## 10. Risks and Launch

**Risks:**
- **The helper is the abuser.** A lot of elder financial abuse comes from family. Mitigate: setup needs Joan's own sign-in and confirmation; Linda never sees the inbox; Gmail privately asks Joan every 90 days whether she still wants this; and Linda cannot remove Joan's ability to revoke.
- **Alert fatigue.** Mitigate: start with only the highest-confidence signals (payment requests from new senders, "call this number" scams), and let the contact rate each alert to tune it.
- **Feels like a senior product.** Mitigate: no age labels. Anyone can have a Trusted Contact: a recent immigrant, someone recovering from surgery, a person who was scammed once and wants backup.

**Launch:**
- **Phase 1:** US English, recruited through AARP's Fraud Watch Network and Google's own family groups. 5,000 parent and helper pairs, 8 weeks, with interviews of both sides.
- **Phase 2:** A/B test in eligible accounts that opt in. Ship decision: safe-resolution rate up, parent revoke rate low, false alarm rate under an agreed bar.
- **Phase 3:** global rollout, Things to Handle as an optional shared list, and scam intelligence feeding Android call screening.

---

## Wrap-Up

I would improve Gmail for older adults and the family members who help them. Today the only way a daughter can protect her mom's inbox is to take her password, which costs the mom her privacy and dignity, so most families just wait for the next scared phone call. Trusted Contact lets the parent invite a helper who never sees the inbox but gets alerts on high-risk emails, plus an "Ask" button that gets a one-tap second opinion and a plain-language Gemini read before the parent pays or calls. North star: safe-resolution rate on high-risk emails, with the parent's revoke rate as the dignity guardrail. The bold bet is Scam Sink, which turns Gmail's scam detection into intelligence that protects people off email too.

---

## Likely follow-ups

- **"Why not just make the spam filter better?"** It already blocks over 99.9%. The last 0.1% is the hardest by definition, because it looks real. The gap is human judgment at the moment of action, and a trusted human is the best fix we have.
- **"What does Linda see, exactly?"** The alert says which email triggered it (sender and subject) and why, and nothing else in the inbox. If Joan taps Ask, Linda sees that one email. That line is the whole design.
- **"How do you measure scam losses you prevented?"** Directly, you can't. Safe-resolution rate is the measurable proxy, and I would pair it with a survey of protected households and reported fraud from partners like AARP.

## Connect to my shipped work

The principle here is the one I learned on Seller AI: assist, don't decide. Our first version wrote finished quotes for sellers and adoption sat under 10%, because it took away the part of the job they owned. When we flipped it so sellers started the quote and the AI helped, and moved it one tap from where they start a quote, adoption reached 65% of enterprise sellers. Trusted Contact is the same call: the safety net helps Joan decide, it does not decide for her.
