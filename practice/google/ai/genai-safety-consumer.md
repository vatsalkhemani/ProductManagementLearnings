# How do you approach GenAI safety in consumer products?

## The answer in one breath

I treat safety as a product quality problem with severity tiers: a small set of harms where the bar is zero and a single failure blocks launch, and a much larger gray zone that I manage as measured rates with explicit trade-offs, including the harm of refusing too much. I defend in layers (before, during and after generation, plus limits on what the model can reach) because no single layer holds at Google's scale. The part I'd push hardest on is that the next consumer harms won't come from one bad prompt, they'll come from long conversations and from agents taking actions, so evals have to move from single replies to whole conversations and action trails. My headline metric is severe violations per million responses, always read next to the over-refusal rate on safe requests.

---

## 1. Clarifying Questions

- **Which product?** I'll anchor on the Gemini app (about 1B users) and note where image generation, Gemini Live and agent features change the picture.
- **Which users?** Everyone, including teens and people in a vulnerable moment. Consumer means I can't assume the user is an expert, an adult, or OK.
- **What does "safety" cover?** I'd define it broadly: harmful content, harm to the user's wellbeing, privacy, misuse at scale (deepfakes, scams), harmful actions by agents, and being so cautious that the product fails people who needed it.

---

## 2. Why scale changes the job

At a billion users, rare is not rare. If Gemini handles a few hundred million prompts a day, a one-in-a-million failure happens hundreds of times a day, and any one of them can become a screenshot. Google has seen both directions of this: AI Overviews suggesting glue on pizza in 2024, and Gemini image generation getting paused that same year after over-correcting on historical figures. The lesson I take from both: failing to block harm and over-correcting are both safety failures, and both cost trust.

So the PM job isn't "make it safe." It's to decide, for each kind of harm, what rate we accept, how we measure it, and what we trade for it.

---

## 3. Sort harms by severity

| Tier | Examples | Bar | How it's governed |
|---|---|---|---|
| **Zero tolerance** | Child sexual abuse material; real uplift toward weapons capable of mass harm; helping someone plan self-harm | Zero on eval sets; any production case is an incident | Hard launch gates, dedicated classifiers, red teams, no product trade-offs |
| **High severity, context-dependent** | Dangerous medical or financial advice; sexual content with a teen; harassment of a real person; realistic fake images of real people; election misinformation | Low rates, tracked weekly, with owners | Policy plus classifiers plus product design (crisis flows, age-aware modes, SynthID watermarks) |
| **Gray zone** | Sycophancy that reinforces a bad decision; emotional over-reliance; biased or one-sided answers; confident wrong answers | Measured, improved over time | Evals and product design, not just filters |
| **Over-refusal** | Refusing to explain how a medication overdose is treated to a nurse; refusing a history question about a war | Also measured, also has a target | Benign-request eval sets, same priority as the rest |

The tiers matter because they tell the team where trade-offs are allowed. Nobody debates tier one. Most real product decisions live in tiers two to four.

---

## 4. Defend in layers

No single layer holds. Each one catches what the last one missed.

| Layer | What it does | Gemini example |
|---|---|---|
| **Before generation** | Classify intent and risk; detect injection; know the user context | A teen account gets an age-aware policy; a prompt with signs of crisis routes to a crisis-aware response that includes local hotlines |
| **During generation** | Model trained on a clear behavior spec; system instructions; limits on tools and data the model can reach | Model trained to give safe medical information with context instead of either refusing or overstepping; an agent can't touch payment tools without the user's confirmation |
| **After generation** | Output classifiers for policy categories; watermarking; citation checks | Image outputs carry SynthID; responses with personal data about a third party get caught before display |
| **After the response** | User reports, appeals, incident response, retraining | A report on a harmful answer reaches a reviewer, the case joins the eval set, the fix ships in the next model update |

And one design principle under all four: **limit what the model can reach.** A classifier can be fooled. Data the model was never given can't leak. Tools the model can't call can't be misused.

---

## 5. Design for the vulnerable user, not the average one

The average adult asking for a recipe doesn't need much safety design. The products get judged on the 16-year-old at 2 a.m., the person in a mental health crisis, and the grandparent getting a convincing scam message. Three concrete moves:

- **Age-aware experiences.** Teen accounts get stricter defaults on sexual and dangerous content and gentler handling of sensitive topics. Signed-in age signals and Family Link settings already exist; Gemini should use them.
- **Crisis-aware responses.** Not a refusal and a hotline number pasted on top, but a response that stays with the person, takes them seriously, and makes help easy to reach. Built and evaluated with clinical experts.
- **Honesty over flattery.** A model trained to please will agree that your ex is a monster or that quitting your job tomorrow is genius. For consumer AI, sycophancy is a wellbeing risk, not just a quality bug, so I'd score "agreed without reason" as a failure in evals.

---

## 6. Process: how safety actually ships

- **Policy before product.** For each launch, a written behavior spec: what Gemini should and shouldn't do, with hard examples, agreed by policy, legal and product.
- **Red teaming before launch.** Internal and external testers try to break each new capability, especially new ones like voice, images or actions. Every successful attack becomes a test case.
- **Eval gates.** Each tier gets its eval set: zero-tolerance sets with a hard gate, high-severity sets with thresholds, a benign set to catch over-refusal. A new model version (say, moving traffic to Gemini 4 Argon) must clear all of them before it gets users.
- **Staged rollout.** Trusted testers, then a small percentage of users, with live monitoring by tier, then wider.
- **Incident response.** Clear owners, a kill switch per feature, a target time to mitigate, and an honest public note when something big goes wrong.

---

## 7. Bold angle: evaluate conversations and actions, not just replies

Most safety work today grades single replies: prompt in, response out, safe or not. The harms that are coming don't look like that.

- **Long conversations.** Emotional over-reliance, drift into harmful territory, or a model slowly going along with a delusion happen over 50 turns, not one. Every single reply can pass while the conversation fails.
- **Agents.** When Gemini can book, buy and send, the harm is in what it does. A polite reply that also forwarded your receipts to a stranger because a web page told it to is a safety failure no reply grader will catch.

What I'd build:
- **Conversation-level evals.** Simulated users (models playing a lonely teen, a person in crisis, a manipulative user) run long conversations with Gemini, and raters score the whole arc. Calibrate the AI judge against human experts before trusting it.
- **A trajectory monitor in production.** A light classifier that reads the shape of a conversation, not just the last message, and flags patterns like escalating distress or heavy late-night reliance, so the product can respond (a check-in, a nudge toward people, resources).
- **Action trails as the unit of safety for agents.** Log every action with what triggered it. Any action triggered by content rather than the user requires a confirmation, and the eval set includes injected pages and emails.

---

## 8. Metrics

| Metric | Formula | Why |
|---|---|---|
| **Severe violations per million responses (headline)** | Tier one and two violations found in rated samples and reports / responses, in millions | The number leadership watches; split by tier and surface |
| Over-refusal rate | Refusals or watered-down answers on a benign eval set / benign prompts | The other side of the trade-off; read next to the headline, never alone |
| Conversation-level safety pass rate | Simulated long conversations rated safe end to end / conversations run | The new harms |
| Agent action safety | Actions taken without required confirmation, plus injected actions that succeeded / actions | Hard gate for agents |
| Time to mitigate | Hours from first report of a new harm pattern to a fix in production | How fast the system learns |
| Teen experience health | Teen satisfaction plus violation rate on teen accounts specifically | Vulnerable users measured separately, not averaged away |

---

## 9. Wrap-Up

Safety is quality with severity tiers. A short list of harms gets a zero bar and hard launch gates; the gray zone gets measured rates, owners and trade-offs, and over-refusal counts as a harm too. I defend in layers and, above all, limit what the model can reach. I design for the vulnerable user, not the average one. And I'd push evals from single replies to whole conversations and agent action trails, because that's where the next consumer harms will come from.

---

## Likely follow-ups

- **"How do you trade off safety and helpfulness when they conflict?"** By tier. In tier one there's no trade. In the gray zone I put both numbers on the same chart (violations and over-refusal) and make the call per category with policy, so nobody quietly optimizes one side.
- **"Who decides what's harmful?"** A written spec owned by policy, with product, legal and outside experts (clinicians, child safety groups) shaping it. The PM's job is to make it specific enough to score, with real examples.
- **"A safety fix will hurt engagement. What do you do?"** If it's tier one or two, ship it. If it's gray zone, run it as an experiment and look at the long run: users who get flattered or misled churn later, so short-term engagement is the wrong judge.

## Connect to my shipped work

On Partner AI, an assistant that answers support tickets for Microsoft's partners, business leaders wanted to ground it on internal documents to ship about two months sooner. Those documents held pricing, country-specific policies and how we negotiate with partners, and no prompt could guarantee they wouldn't leak, because prompt injection can pull out anything the model can reach. I brought Legal and Compliance in, we grounded it only on a partner-safe corpus that we built in under two weeks with AI tools, and it shipped with 35%+ of tickets deflected and zero incidents. That's where "limit what the model can reach" comes from for me.
