# Choose Chrome or Android. Tell me why it was built, and what it should do next.

## The answer in one breath

This is a "why did Google do X" question with a "what next" tail, and I'll pick Android, because it's where the AI shift threatens Google most and where Google has the most to gain. Android was built so that no single company could own the front door to the mobile internet. The AI era is about to move that front door again, from a grid of apps you open to an assistant that gets things done across them. So my thesis for what's next is that Android has to become the operating system for agents: apps expose actions, Gemini does the work across them, and the phone becomes the brain for glasses, watches and cars. The one bold move: a standard way for apps to offer their actions to any agent, with a 12-month Play fee holiday on agent-made transactions so developers say yes, measured by cross-app tasks completed per weekly user.

---

## 1. Why Android and not Chrome

Both were built for the same reason: to keep Google's services from being rented out by a platform owner (Microsoft on the desktop, Apple and others on phones). I'd pick Android for the "what next" because:

- **More context.** The phone knows location, notifications, the camera, what's on screen and what app you're in. An agent needs all of that. A browser sees only the web.
- **Bigger threat.** Chrome's AI rivals (ChatGPT Atlas, Perplexity Comet) attack one surface. On phones, the whole app model is up for grabs, and so is every new device that comes after the phone.
- **More upside.** About 3B active devices, plus the next categories: glasses, cars, headsets.

---

## 2. Why it was built (short version)

Google bought Android in 2005 and shipped the first phone in 2008. The bet: phones would become the main way people go online, and whoever owned the phone OS would own the defaults (search, maps, browser, store). Google gave Android away free to phone makers, who needed an answer to the iPhone, and in return got its services preinstalled on most phones outside China. The risk was real: in 2012 Apple swapped Google Maps out of the iPhone with one update. On Android, nobody could do that to Google.

---

## 3. What changed: the app grid is breaking

For 15 years the phone has been a grid of icons. You decide which app, open it, tap through it. AI changes that: you say what you want and something does it. Whoever owns that "something" owns the new front door.

| Rival | Their edge | Why it's a threat to Android |
|---|---|---|
| **Apple** | Owns hardware, OS and the premium customer. New Siri built on Gemini models, plus App Intents so apps can expose actions. | Apple can make "just ask Siri" work across apps on the iPhone first, with a privacy story people trust. |
| **OpenAI** | ChatGPT has the strongest consumer AI habit (around 800M weekly users by late 2025), and bought Jony Ive's device company io in 2025 to build its own hardware. | A new device that skips the app grid entirely. If people start tasks there, Android becomes plumbing. |
| **Meta** | Ray-Ban Meta glasses are selling, and Meta AI sits inside WhatsApp and Instagram. | Glasses could become the next front door, and Meta got there first. |
| **Phone makers** | Samsung has huge leverage; others ship Perplexity or Copilot integrations. | The 2025 US remedies barred exclusive deals for Gemini, so the assistant slot is contestable. |

**Google's honest weak spot:** it doesn't own most of the apps people use on Android. An agent that orders food, books a ride or pays a bill has to work through DoorDash, Uber or a bank app, and those companies like owning the screen, the upsells and the customer relationship. Without them, Gemini on Android is just a smarter chatbot.

---

## 4. Options I considered

| Option | Impact | Complexity | Verdict |
|---|---|---|---|
| A. Make Gemini a better chatbot on Android | Low. Every rival has a chatbot. | Low | Table stakes, not a strategy. |
| B. **Agent OS: apps expose actions, Gemini works across them** | High. Changes what a phone is for. | High (needs developers) | **Pick.** |
| C. Glasses first with Android XR | High long term | Very high, and the market is tiny today | The surface B unlocks, not the starting point. |
| D. Push Pixel as the premium AI phone | Medium | Medium | Pixel is a showcase, not the scale. The scale is Samsung and the rest. |

---

## 5. The plan: Android as the agent OS

**Part 1: one standard way for apps to offer actions.** Android has already started this with AppFunctions, which lets apps describe things they can do. I'd turn it into the main developer contract: an app declares actions like "order," "book," "send," "pay," "track" with typed inputs (restaurant, time, party size), and any agent can call them with the user's permission. **Any agent, not just Gemini.** That matters for two reasons: regulators will treat a Gemini-only version as self-preferencing, and developers trust an open contract more than a Google-only one.

**Part 2: Gemini does the work, on device first.** Gemini Nano plans the task locally where it can, so personal context (messages, location, calendar) stays on the phone. The bigger cloud models handle the hard reasoning. Before anything costs money or goes out in your name, there's one confirm card.

**Part 3: make the economics work for developers.** The biggest risk is developers refusing to be turned into back ends. So:

- **Agent-made transactions through Play billing pay a 0% Play fee for the first 12 months.**
- The order lands in the app's own system, under the app's own brand and receipt. The app keeps the customer.
- Developers get a dashboard showing how many orders came from agents. That's new demand, not lost screen time.

---

## 6. Moonshot: the phone that stays in your pocket

Take it seriously for a minute. Once apps expose actions and Gemini can drive them, the phone doesn't need its screen for most tasks. It becomes a pocket computer that runs your agent, and the interface moves to your face, wrist and ears.

How it would actually work with Google's pieces: you're wearing Android XR glasses and walking past a restaurant. You look at it and say "book us here at 7." The glasses send the camera frame to the phone; Gemini plus Maps data (Google has street-level imagery and place data for the whole street) identifies the restaurant; the phone calls the booking app's "book" action, puts it on your calendar, and texts your partner. The glasses show one line: "Booked for two at 7. Confirm?" You nod. This is basically Project Astra's live AI wired into app actions.

What I'd ship first from this: **the same app actions triggered by voice from Pixel Buds and Wear OS watches.** No new hardware, and it proves the phone can do real work with its screen off. When glasses hit mass market, the action layer is already there.

---

## 7. Metrics

| Metric | Formula | Why |
|---|---|---|
| **North star: cross-app tasks completed per weekly active Android user** | Tasks Gemini completed that used at least one third-party app action, confirmed by the user and not undone within 24 hours / weekly active Android users using Gemini | Counts real work done across apps, not chats. The "not undone" rule bakes in quality. |
| Action coverage | Top 500 apps by usage with at least one declared action / 500 | Whether developers are coming. Supply of actions is the gating input. |
| Task success rate | Tasks completed / tasks attempted | Whether the agent actually works. |
| Hands-free share | Tasks started from voice, watch or earbuds / all tasks | Progress toward the moonshot. |
| **Guardrails** | | |
| Wrong-action rate | Tasks undone, refunded or reported / tasks completed | The trust killer. One bad booking story hurts more than a hundred good ones. |
| Developer revenue per user on participating apps | Before vs after joining | If apps lose money, they leave, and the whole thing collapses. |
| Privacy and security incidents | Count, by severity | Includes prompt injection (a web page or message tricking the agent). |
| Battery drain from agent tasks | mAh per task | An agent that kills your battery won't be used. |

---

## 8. Risks and launch

**Risks:**

- **Developers say no.** The fee holiday, keeping the customer with the app, and showing agent-driven demand are the answers. Start with categories where the app's business is the transaction, not ads (food delivery, rides, travel, bills).
- **Self-preferencing.** Open the action contract to every agent, and let users pick their default agent. That's also the best legal defense under the 2025 remedies.
- **Security.** Agents can only call declared, typed actions for anything involving money. No scraping the screen and tapping "Pay."
- **Phone-maker fragmentation.** Ship through Play services and the Gemini app, not an OS release, so it reaches older phones.

**Launch:**

- **Phase 1 (Google I/O to fall):** Pixel and Samsung flagships, three categories (food, rides, messaging), US and India.
- **Phase 2 (the year after):** top 500 apps, Wear OS and Pixel Buds as triggers, open to third-party agents.
- **Phase 3:** Android XR glasses as the first device built around actions instead of apps.

---

## 9. My recommendation

**Make app actions the main Android developer contract, open to any agent, and pay developers to adopt it with a 12-month 0% Play fee on agent-made transactions.** The goal for the first year: half of the top 500 Android apps exposing at least one action, and a cross-app task habit that Apple and OpenAI's device have to catch up to. Android won the first platform war by giving the OS away. It wins this one by giving the actions away.

---

## Likely follow-ups

- **"Why would DoorDash help Google disintermediate it?"** Because the alternative is worse: if users start tasks in ChatGPT or Siri, those agents will route the order somewhere, and DoorDash wants to be the one called. The fee holiday makes saying yes cheap, and the app keeps the receipt and the customer.
- **"Doesn't the fee holiday cost Google a lot?"** It's a year of fees on a slice of transactions that mostly don't exist yet. The prize is owning where tasks start, which protects Search, Maps and Gemini for a decade.
- **"Apple already has App Intents. Aren't you copying?"** The idea isn't new; the scale and openness are. Apple keeps it Siri-only on about a quarter of the world's phones. Android can make it open to every agent on about 3B devices.

---

## Connect to my shipped work

On M365 Copilot mobile I grew weekly agent users from 8K to 45K by fixing access rather than adding agents: pinning in the app, plus OS-level surfaces like widgets, lock-screen shortcuts, the action button and the share sheet. That's the bet here at OS scale: the agent wins by being reachable everywhere. And on Partner AI I refused to ground the assistant on internal documents, because prompt injection can pull anything out of whatever the model can see. That's why I'd limit money-moving tasks to declared actions rather than screen tapping.
