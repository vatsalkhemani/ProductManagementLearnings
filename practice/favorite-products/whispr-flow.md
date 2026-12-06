# Favorite Product: Wispr Flow

## Personal Connection

I use Wispr Flow every day, for emails, docs, Slack, and more and more for prompts to AI tools. It is one of the few products I have used for months that keeps getting better. Every few weeks, something I used to fix by hand just stops needing a fix.

---

## 1. What It Is

AI voice dictation that works in any app on Mac, Windows, iPhone and Android. I hold a key, talk the way I think, and clean, formatted text appears where my cursor is. Since August 2026 it also takes meeting notes. The bigger idea: it upgrades the input layer of computing itself.

---

## 2. Why I Love It (about 2 minutes out loud)

**Invisible UX.** I do not feel like I am "using AI." I just speak and the work continues. No separate window, no copy-pasting. It even notices which app I am in: casual in Slack, formal in email. It is the rarest thing in software: a tool that gets out of its own way.

**It edits while it transcribes.** Other dictation gives you a raw dump: filler words, false starts, "no wait, I mean Thursday." Flow removes the junk, applies the correction and gives me something I can send. To change it after, I select the text and say "make this shorter."

**It is accurate, and they publish the proof.** In September 2026 Wispr released Canto, its own speech model, with the lowest word error rate of every model they tested, including Google's, OpenAI's and Deepgram's, on about 10 hours of real dictations. Their own benchmark, but measured on real use, not clean audiobooks. Multilingual got better too: 100+ languages, and Hinglish that stays in Roman script. They are building for how people actually talk.

**It learns me.** Personal dictionary, snippets (say a trigger, get a full block of text), a tone per type of app. Names and acronyms become automatic, so accuracy compounds the more I use it. That is a real switching cost: after a few weeks, nothing else is calibrated to me.

**The insight to land it:** raw transcription is now a commodity; Apple and Google give it away. What Flow sells is the layer on top: cleanup, context and a memory of me. Instead of me adapting to software, the software adapts to how I think and speak.

---

## 3. Who Uses It

- **Knowledge workers who write all day.** PMs, founders, consultants, lawyers. They need faster input, not better writing tools; speaking is 3 to 4x faster than typing. Wispr says Flow is used at 125,000+ businesses.
- **Developers and AI power users.** Prompts to Cursor, Claude Code or ChatGPT are long and full of context, exactly where voice wins.
- **Students.** A real push now: 3 months of Pro free, then half price ($6 a month in the US).
- **Multilingual, mobile-first users, especially in India.** Wispr's second-largest market, about 14% of installs, with Android, Hinglish and local pricing.
- **People with accessibility needs.** For RSI or motor impairments, voice is the input, and cleanup removes the tax.

---

## 4. What I'd Improve (a product sense answer, 8 to 10 minutes)

### First, what already shipped

My old answer was "make it workspace-aware": know the app, shift the tone, learn project names. Most of that has shipped. Personalized Styles (October 2025) sets a tone per type of app, and Context Awareness reads the text around my cursor and names on screen, even variable names in code. So I moved to the next real gap.

### Goal

The fastest-growing destination for my words is not people. It is AI. And Apple (iOS 27, announced June 2026) and Google (Gboard's Rambler, Gemini on Mac) now give AI cleanup away for free. **Goal: make Flow the way people talk to AI, winning on what the OS cannot copy: context about you and your work.** For Wispr: more dictation, more Pro upgrades, and a defense against free built-in dictation.

### Segments

| Segment | How often | Length of input | Is built-in dictation good enough? | Fit |
|---|---|---|---|---|
| Writing to people (email, Slack) | Daily, many times | Short to medium | Increasingly, yes | Medium, Styles covers it |
| **Prompting AI (chat, coding agents)** | **Daily, many times** | **Long, context heavy** | **No** | **High** |
| Meetings | Daily for some | Not applicable | No, but Granola and Otter exist | Medium, notetaker just shipped |
| Students | Daily during term | Medium | Partly | Medium, price sensitive |

**Pick: people prompting AI.** Frequent and long, where built-in dictation is weakest, and where Flow already holds context nobody else has. Picture Meera, a PM who prompts Claude, ChatGPT and Cursor dozens of times a day and re-explains the same project every time.

### Pain points

| Pain | What fails for Meera |
|---|---|
| **Re-explaining context** | **Every prompt starts from zero: who the customer is, what the team decided yesterday. Flow heard yesterday's meeting and knows her terms, but none of it reaches the prompt** |
| Prose, not a prompt | Flow turns speech into a nice paragraph for a human. A model works better with goal, context, constraints and format |
| Hopping between tools | She speaks in one app, the answer lands in another, she copies it back |

**Prioritize: re-explaining context.** It happens on almost every prompt, it is the longest part to say, and Apple's keyboard cannot fix it, because it does not have her meetings or her dictionary. Prompt structure is a quick win inside it. Tool-hopping needs reliable agents, so it comes later.

### Solutions

| Idea | What it does | Impact | Effort | Risk |
|---|---|---|---|---|
| Basic: Prompt Style | When the destination is an AI tool, shape speech into goal, context, constraints and format | Medium | Low | Low |
| **Bigger: Context Pack** | Flow attaches what it already knows: decisions from the last meeting on this project, the right names, the doc that is open. A one-line preview ("Adding: Tuesday's pricing sync, 3 decisions") before it sends | **High** | Medium | Medium: privacy |
| Moonshot: the voice layer for every agent | One key, say what you want done, and Flow routes it with context to the right agent (Claude, Cursor, your inbox), then shows or reads back the result | Very high | Very high | High: reliability, trust, platform access |

**Pick: Context Pack, with Prompt Style first as the quick win.** It uses assets only Wispr has: the notetaker already sends notes to Claude and ChatGPT through MCP, and this turns the pipe around. Each step earns the next: structure, then context, then routing, then acting.

### The rules that make it work

- **Always show what it adds,** in one editable line, before anything is sent.
- **Only sources I opted into,** never a meeting I was not in; admins can switch it off.
- **Only for AI destinations.** It never pads a Slack message.

### Where this goes

Wispr says it wants to build the first voice interface a billion people use every day, starting with software and, over time, hardware. As agents do more of the work, the bottleneck becomes how fast and fully you can tell them what you want. The prize is being the input layer for every AI tool, the way the keyboard was for every app.

---

## 5. Metrics

- **North star: words dictated into AI tools per weekly active user.** Is Flow becoming how people talk to AI?
- **Edit rate** = dictations I edit by hand / total dictations. Wispr's own target for Canto was 30 to 35% fewer edited dictations.
- **Context Pack acceptance** = packs sent without removing anything / packs suggested.
- **Follow-up rate** = follow-up prompts per task, with vs without Context Pack.
- **Guardrails:** context removed as wrong, privacy opt-outs, latency added.

---

## 6. Competitive Context

| Competitor | Strength | Threat to Flow |
|---|---|---|
| Apple dictation (iOS 27), Gboard Rambler, Gemini on Mac | Free, built in, now with AI cleanup | **The biggest threat:** cleanup is commoditized, and Apple made third-party keyboards harder to start in iOS 26.4 |
| Willow, Monologue, Aqua, Superwhisper | Cheaper, local and private (Superwhisper), speed (Aqua) | Medium: price pressure among prosumers |
| Granola, Otter, Fireflies | Meeting notes | Flow now competes with them directly |

**How they are winning:**
- **Every platform.** Android since February 2026, so Flow is the same on any device, including Apple's.
- **A price for every segment.** Free tier, Pro at $15 a month ($12 annually), students 3 months free then $6, India at ₹320 a month annually since December 2025. Buy the habit early, earn later.
- **Loud marketing.** The April 2026 Bengaluru launch put 100+ branded autos and 20 billboards on the road, and India growth jumped from about 60% to about 100% month over month.
- **Owning the model.** Canto means accuracy is theirs, not rented.
- **Momentum.** $280M at a $2B valuation (August 2026), revenue up 150%+ in each of the last four quarters, about 70% retention after a year.

**Moat:** memory of me, context about my work, and habit across every device. Raw transcription is free now; the defense is context the OS will never have.

---

## Delivery Notes

- Pause after "why I love it" and let them ask for the improvement.
- Say early that my old idea shipped. It shows I follow the product and sets up the new gap.
- Say the goal, the pick, Meera, the prioritized pain, Context Pack, the north star and the agent vision. Keep the tables for follow-ups.
- Google probe: "Gboard just did this. Why would anyone pay?" Google wins on default and distribution. Flow wins on one personal layer across every OS and app, and on context the keyboard does not have.

---

## Interview Summary

My favorite product is Wispr Flow, because it upgrades the input layer of computing: it is invisible, it edits while it transcribes, it is measurably accurate, and it learns me, so the software adapts to how I think. My old improvement, app awareness, has largely shipped, so I would go after the next gap: people prompting AI. Start with Context Pack, so every prompt carries what Flow already knows about my work. North star: words dictated into AI tools per user. Then the ladder: structure, context, routing, acting, until Flow is the voice layer for every AI tool.
