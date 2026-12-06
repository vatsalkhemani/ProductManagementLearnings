# What metrics would you track for the Gemini app?

## The answer in one breath

The Gemini app has passed 1B users, so reach isn't the question anymore; whether those users get real work done and come back is. My north star is **weekly users who completed a valued task on three or more days**: it captures habit and value together, not just opens. The inputs are activation into a first real task, how many jobs a user trusts Gemini with, and answer quality, with guardrails on harmful answers, cost per user, and unhealthy reliance. The thing I'd be careful about: on Android, Gemini replaced Google Assistant, so a big share of "users" are setting timers, and I'd keep them in a separate bucket so they don't hide what's happening with the assistant people choose to talk to.

---

## 1. Clarifying Questions

- **Which surfaces?** The Gemini app on Android and iOS, gemini.google.com, and Gemini as the assistant on Android phones. Not Gemini inside Workspace or Search (different teams).
- **Free or paid?** Both. Free users plus Google AI Pro and Ultra subscribers. I'll track them separately, since paid users are where the business case lives.
- **Stage?** Growth. 1B users is massive reach, but the race with ChatGPT is about daily habit and paid conversion, not installs. And Google keeps shipping models: Gemini 4 Argon in October, Gemini 3.8 Flash as the fast model since September, Gemini 4 Carbon just announced.

---

## 2. Goal

**Company goal:** Gemini is Google's bet that the assistant becomes the next front door to information and to getting things done, the same way Search was for the web. It also proves the models (and TPUs) that Cloud sells to enterprises.

**Product goal:** Be the AI people use every day for real work: learning, writing, planning, creating, and, more and more, acting on their behalf across Gmail, Calendar, Maps, and YouTube.

**Google's edge, which the metrics should reflect:** Gemini can connect to your Google apps (Gmail, Calendar, Drive), it ships on Android by default, and it has Search grounding. If the metrics don't show those advantages turning into usage, we're just another chatbot.

---

## 3. Segments

| Segment | What they do | Why separate |
|---|---|---|
| **Assistant-style users** | "Set a timer," "call mom," "turn off the lights" through the Android assistant | Huge volume, low depth. Inflates DAU. Success is the command working. |
| **Casual askers** | A few questions a week, quick facts, homework help | The biggest group to grow into habit |
| **Power users** | Daily, many jobs: writing, coding, Deep Research, Gemini Live | Where retention and paid conversion come from |
| **Paid subscribers** | Google AI Pro and Ultra | Revenue and churn |
| **Students** | Homework, studying, Gemini Notebook | Fast-growing, highest risk of unhealthy reliance |

The single most important move in this answer is **reporting assistant-style users separately**. If Gemini gets worse at real conversations but timers keep working, a blended DAU barely moves.

---

## 4. North Star

**Weekly users with valued tasks on 3+ days**

Formula: users who, on at least 3 of the last 7 days, completed at least one valued task / weekly active users (and the absolute count, tracked side by side)

A **valued task** is a conversation (or Live session, or agent run) that meets at least one of:
- the user acted on the output (copied it, shared it, exported to Docs or Gmail, saved it, followed a link), or
- the user gave positive feedback, or
- it ended without signs of failure (no regenerate, no rephrase loop, no thumbs-down, no "that's wrong").

Assistant-style commands don't count toward the north star. They get their own success metric (command success rate).

**Why this and not the alternatives:**

| Candidate | Problem |
|---|---|
| DAU / MAU | Inflated by assistant commands and by Gemini appearing on every Android phone. |
| Messages sent | Rewards bad answers that need five follow-ups. |
| Time spent | A slow, rambling answer looks like engagement. |
| Paid subscribers | Lagging. Teams can't move it directly. |

**Why 3+ days:** a habit threshold that separates people who rely on Gemini from people who try it. It's the same reasoning as "days per week" being a better habit signal than total usage.

---

## 5. Inputs

| Input | Formula | What it tells me |
|---|---|---|
| **1. Activation** | New users with a valued task within their first 24 hours / new users | Does the first session deliver? Most AI apps lose people on day one because they don't know what to ask. |
| **2. Job breadth** | Average number of distinct task types (write, learn, plan, code, create images, research, act in Google apps) per weekly user | Users who trust Gemini with 3+ kinds of jobs retain far better than one-job users. Breadth is the strongest lever for habit. |
| **3. Answer quality** | Human-rated accuracy and helpfulness on a fixed set of real prompts, plus a calibrated AI judge on live traffic, and regenerate rate | Quality is upstream of everything. It also tells us whether each model update helped. |
| **4. Connected-app usage** | Share of weekly users with a task that used Gmail, Calendar, Drive, Maps, or YouTube | Google's real edge over ChatGPT. If this stays low, we're competing on the model alone. |

---

## 6. Guardrails

| Guardrail | Why |
|---|---|
| **Harmful or wrong answers** | Rater-flagged unsafe or false answers, with a much tighter bar for health, money, and anything involving teens. |
| **Cost per weekly user** | Serving cost on TPUs per active user. Free users on the largest model can sink the economics. |
| **Latency** | Time to first token, and Gemini Live response delay. Voice feels broken past about a second. |
| **Assistant command success** | Timers, calls, smart home commands that fail. Android users notice instantly and blame Gemini for replacing Assistant. |
| **Unhealthy reliance** | For students: share of homework sessions that are "give me the answer" with no follow-up learning. For everyone: sycophancy flags in rater reviews. |
| **Privacy trust** | Opt-out rate on connecting Google apps and on activity history. |
| **Paid churn** | Monthly cancellations of AI Pro and Ultra. |

---

## 7. What I'd watch around every model update

Google ships models often, and each one can quietly change behavior. I'd run a standing check at every launch:
- North star and job breadth for the 2 weeks after, against a small holdback group still on the old model.
- Quality on a fixed prompt set **cut by task type**, because an average across tasks can hide a big drop in one (say, coding improves while device commands break).
- Refusal rate and answer length, the two most common "the new model feels different" complaints.

---

## 8. Bold angle: count work done, not conversations had

The direction of Gemini is from answering to doing: agent mode booking things, filling in forms, managing your inbox. Conversations are the wrong unit for that world. A great agent might need one sentence from you and then do 20 minutes of work.

So I'd add a forward-looking metric now: **delegated tasks completed per week**, meaning multi-step tasks Gemini finished on the user's behalf (an email drafted and sent, a reservation made, a document assembled from Drive files) where the user didn't have to redo it.

Two reasons to add it before it matters:
1. When agents grow, message-based metrics will go **down** (fewer back-and-forths) while value goes **up**. Without this metric, agent features look like they're hurting engagement.
2. It forces the right guardrail early: **undo rate** on delegated actions. If people regularly reverse what Gemini did, that's a trust problem no engagement number will show.

---

## 9. Wrap-Up

North star: weekly users with valued tasks on 3 or more days, with assistant-style commands kept in their own bucket so they can't hide real trends. Inputs: activation, job breadth, answer quality, and connected-app usage (Google's edge). Guardrails: harmful answers, cost per user, latency, command success, unhealthy reliance, privacy, and paid churn. A holdback check at every model update, cut by task type. And a new metric for where Gemini is going: delegated tasks completed, paired with undo rate.

---

## Likely follow-ups

- **"How do you know a task was valued without asking?"** Behavior (copy, share, export, no regenerate) as the default, calibrated against a small in-app survey on a sample. I'd check every quarter that the behavior proxy still agrees with what users say.
- **"ChatGPT has more weekly users in many markets. What metric shows we're winning?"** Job breadth and connected-app usage. Matching ChatGPT on general chat is a tie at best; winning means people doing things in Gemini they can't do elsewhere, like asking about their own Gmail and Calendar.
- **"Free users cost money. Why not push everyone to paid?"** Free users are how people form the habit that later converts. I'd track paid conversion by habit level and expect it to be several times higher for users already at 3+ days a week, so the free tier is the funnel, as long as cost per free user is controlled.

## Connect to my shipped work

On M365 Copilot mobile, the problem I worked on was habit, not reach: only 17% of users came back three or more days a week, against about half on desktop. We built a Daily Brief on existing permissions to test whether people would open it and come back, and users at 3+ days a week went from 17% to 26%. That's why my north star uses a days-per-week threshold rather than DAU: it's the number that showed whether the assistant had become part of someone's day.
