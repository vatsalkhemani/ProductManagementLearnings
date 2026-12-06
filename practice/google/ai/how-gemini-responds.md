# Design a high-level system for how Gemini responds to a user query.

## The answer in one breath

At a high level, a Gemini response is a pipeline: understand the request and its risk, assemble the right context, decide how to answer (which model, whether to search, which tools), generate, check the output, and learn from what happens next. The most important product decision in that pipeline is the router, because it sets where each query lands on speed, accuracy and cost: most queries should get a fast model with no extra steps, and only the ones that need it should pay for search, tools or deep reasoning. I'd design it so every stage is measurable on its own, because when quality drops you need to know which stage broke. The metric I'd hold the whole system to is good answers per second of user wait: answers rated helpful and correct, weighed against how long people waited.

---

## 1. Clarifying Questions

- **Which surface?** The Gemini app (about 1B users) on web and Android, text in and text out. I'll note where voice, images and agents change the picture.
- **Signed in with personal context?** Yes. Gemini can use connected apps (Gmail, Calendar, Drive, Maps) and memory when the user allows it.
- **Depth?** A product-level system design, not model internals. I'll treat the model as a component and focus on what happens around it and the trade-offs a PM owns.

---

## 2. The system in one picture

```
 User (app, Android, Chrome, voice)
        |
        v
 [1] Front door
     - who is the user (age, settings, language)
     - input safety + injection check
        |
        v
 [2] Understand
     - intent, complexity, risk
     - does it need fresh facts? personal data? an action?
        |
        v
 [3] Assemble context
     - conversation so far (trimmed)
     - memory and saved preferences
     - attached files and images
        |
        v
 [4] Router (the key decision)
     - which model: fast (Flash) or deep reasoning (Argon class)
     - which steps: none / Google Search / personal apps / tools / code
        |
        +------------------+------------------+-----------------+
        v                  v                  v                 v
   Answer directly    Ground in Search   Personal apps       Tools and agents
   (most queries)     (fresh facts)      (Gmail, Calendar)   (Maps, code, actions)
        |                  |                  |                 |
        +------------------+---------+--------+-----------------+
                                     v
 [5] Generate (stream tokens on TPUs)
                                     |
                                     v
 [6] Check the output
     - safety classifiers, personal data check
     - claims match sources, citations attached
     - format for the surface (text, card, voice)
                                     |
                                     v
 [7] Respond + learn
     - stream to user
     - thumbs, retries, follow-ups, "double-check" clicks
     - sampled into eval sets and loss analysis
```

---

## 3. Walking through each stage

### [1] Front door

Identify who's asking and under what rules: a teen account gets a stricter policy, a Workspace account gets its admin's data rules, a user's language sets the model's response language. Then a fast input check for obvious abuse and prompt injection. This has to be tiny and fast, because it runs on every one of billions of requests.

### [2] Understand

A small, fast model classifies the request: what the user wants, how hard it is, how risky it is, and what it needs (fresh facts, personal data, an action, an image). This step is cheap and it drives everything after it. If it's wrong, the router makes the wrong call.

### [3] Assemble context

The model only knows what's in front of it, so this stage decides what goes in: the relevant parts of the conversation (long chats get summarized, not pasted whole), saved memory and preferences, attached files. Two PM decisions live here: how much history to keep (more context costs more and can confuse the model) and what personal data is allowed in (only what the user connected, only what this request needs).

### [4] Router: the decision that matters most

The router picks the model and the steps.

| Query | Route | Why |
|---|---|---|
| "Rewrite this to sound friendlier" | Fast model, no extra steps | Nothing to look up; speed is the experience |
| "Who won the Lakers game last night?" | Fast model plus Google Search | Fresh fact; model memory is stale |
| "When's my flight on Friday?" | Personal apps (Gmail) | The answer is in the user's data, not the web |
| "Plan a 3-day Kyoto trip under $1,500" | Deeper model, Search, Maps | Multi-step reasoning plus real places |
| "Why does my Python script crash?" | Deeper model, code execution | Run the code instead of guessing |

The trade-off it's managing: a fast model like Gemini 3.8 Flash answers in a fraction of a second at low cost; a bigger reasoning model like Gemini 4 Argon is slower and costlier but much better on hard problems. Sending everything to the big model wastes TPU capacity and makes simple chats feel slow. Sending everything to the small one makes hard answers worse. A router that gets this right is worth more than a small jump in raw model quality.

### Retrieval and tools

When grounding is needed, the system rewrites the query for search, pulls the top results from Google's index or the user's connected apps, and passes the best passages to the model with their sources. For tools, the model calls a defined function (Maps directions, a calendar lookup, code execution) and gets structured results back. Actions that change something in the world (sending, booking, paying) go through a confirmation step with the user.

### [5] Generate

The model writes the answer, streamed token by token so the user sees text start right away. This runs on Google's TPUs; the inference-focused 8i generation exists because serving cost and speed at this scale is a business problem, not just an engineering one. Time to first word matters more for how fast it feels than total time.

### [6] Check the output

Before and while the answer streams: safety classifiers, a check that personal data about other people isn't exposed, and for grounded answers, a check that key claims are supported by the sources, with citations attached. Then format for the surface: a card on Android, spoken text in Gemini Live, a table on web.

### [7] Respond and learn

Every response produces signals: thumbs up or down, a rephrased retry, a follow-up that says the first answer missed, a "double-check with Google" click. A sample of conversations (from users who allow it) feeds human rating and the eval sets. Loss analysis on the worst-rated answers tells the team which stage to fix next.

---

## 4. Where it fails, and what I'd measure per stage

| Stage | Typical failure | Metric |
|---|---|---|
| Understand | Misreads intent, so wrong route | Intent accuracy on a labeled set |
| Context | Pulls the wrong email, or forgets an earlier constraint | Context precision; constraint kept across turns |
| Router | Simple query sent to slow path, or hard query to fast path | Share of queries where a different route would have scored better (sampled) |
| Retrieval | Right answer not in the results | Retrieval recall on a labeled set |
| Generate | Hallucination, ignores the sources | Groundedness: claims supported / claims |
| Check | Blocks safe answers, or misses harmful ones | Over-refusal rate; violation rate |
| Whole system | Slow, wrong, or unhelpful | Helpful and correct rate (rated), time to first token, retry rate |

---

## 5. The headline metric

**Good answers per second of wait**, in plain words: the share of answers raters judge helpful and correct, read together with median time to first token and total time. I'd track it by query type, because a coding question and a quick rewrite should have very different targets. Guardrails: violation rate, over-refusal rate, and serving cost per query.

---

## 6. Bold angle: answer on the phone first, think in the cloud second

Android runs on about 3B devices, and recent Pixels and flagship phones can run small Gemini models on device. I'd add a stage zero: an on-device model that handles the easy cases instantly and privately (rewrites, quick questions about what's on screen, "set a timer"), and for everything else, starts a short first sentence while the cloud works on the full answer. The router then becomes a three-way split: on device, fast cloud, deep cloud.

What it buys: lower latency for the most common requests, lower serving cost at a billion users, and a real privacy story ("this never left your phone"). The risk is inconsistency, a small model answering something it shouldn't, so the on-device model needs its own eval set and a strict list of what it's allowed to handle. I'd ship it first for one narrow job, on-screen rewrites, where the quality bar is easy to measure.

---

## 7. Wrap-Up

Front door, understand, assemble context, route, retrieve or call tools, generate, check, learn. The router is the heart of the design, because it sets the speed, accuracy and cost of every answer. Each stage gets its own metric so we can find what broke, and the whole system is held to good answers per second of wait. Longer term, I'd push the easy work onto the phone and save the cloud for thinking.

---

## Likely follow-ups

- **"How do you handle a query that turns out harder than the router thought?"** Let the fast model escalate: if it detects it's out of its depth (low confidence, failed tool call, user retry), it hands off to the deeper path. And log those cases, because they're exactly the training data for a better router.
- **"How would this change for agents?"** The pipeline becomes a loop: plan, act with a tool, look at the result, repeat. Two additions: a step limit and cost budget per task, and a confirmation gate before any action that spends money or sends something on the user's behalf.
- **"Where does personalization live?"** In stage 3. Memory and connected apps go into context only when the user allowed it and the request needs it. I'd show users what was used ("based on your Gmail") so it never feels like surveillance.

## Connect to my shipped work

On Partner AI, the assistant answered partner support tickets from retrieved documentation and, when a query didn't match a known pattern, routed it to a human agent with the retrieved context already attached. That's a small version of the router decision here: know which requests the fast path can handle, and hand off cleanly when it can't.
