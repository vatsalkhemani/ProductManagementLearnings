# How would you measure the success of Google Search, now that it has AI Mode and AI Overviews?

## The answer in one breath

The old scorecard for Search was queries and clicks, and AI breaks it: an AI Overview that answers the question well can produce zero clicks, and that's a success. So my north star is **information needs met per user per week**: tasks where the user got a correct, useful answer and didn't have to come back and ask again. I'd feed it with three inputs (people bringing harder questions, answer quality, and the clicks that still matter), and hold it with guardrails on the web ecosystem, revenue per query, and harmful answers. The bold part is how I'd test it: a long-running holdback, because the real effect of AI Search is that people learn to ask it things they never used to.

---

## 1. Clarifying Questions

- **Which Search?** The core Google results page with AI Overviews (about 2.5B monthly users), plus AI Mode (passed 1B monthly users at I/O 2026). I'll treat them as one product with two depths: AIO for a quick answer, AI Mode for a conversation.
- **Whose scorecard?** I'll assume this is the scorecard the Search leadership team steers by, so it has to work for users, publishers, and advertisers at the same time.
- **Context:** Q3 2026 Search revenue was $63.3B, up 12%, and query growth is the fastest in five years. So AI hasn't hurt the business yet. The question is whether we're measuring the right things to keep it that way.

---

## 2. Goal

**Google's mission** is to organize the world's information and make it universally accessible and useful. AI changes the "useful" part: Search can now do the reading for you.

**Product goal:** Answer anything a person asks, from "weather tomorrow" to "plan a 4-day Kyoto trip with a toddler and one rainy day," correctly and quickly, and send them to the web when the web does it better.

**Why the old metrics fail:**

| Old metric | Why it breaks with AI |
|---|---|
| Click-through rate | A great AI Overview means fewer clicks. CTR goes down when quality goes up. |
| Queries per user | AI Mode turns 5 separate searches into one conversation. Queries can drop while value rises. Or, the opposite: follow-ups inflate the count. |
| Time on page | Long time on the results page used to mean confusion. Now it can mean reading a good answer. |

So I need a metric that counts **needs**, not queries or clicks.

---

## 3. Segments that change the reading

I'd cut everything by query type, because AI helps some much more than others:

| Query type | Example | Where AI helps |
|---|---|---|
| **Navigational** | "chase login" | Barely. The blue link is the answer. AIO should usually not show. |
| **Quick fact** | "how many ounces in a cup" | AIO answers in one line. Zero-click is success. |
| **Complex / research** | "best way to pay off student loans vs invest at 26" | AI Mode shines. Multiple follow-ups. Clicks to deeper sources. |
| **Commercial** | "best running shoes for flat feet" | AI compares; user still needs to click to buy. Ads live here. |
| **Local** | "dentist open now near me" | Maps and Business Profiles do the work. |
| **Sensitive (health, money, news)** | "chest pain left arm" | Highest risk. Quality bar must be much higher. |

My focus segment is **complex and research queries**, because that's where the growth is coming from and where the competition is (ChatGPT, Perplexity, Gemini app itself).

---

## 4. North Star

**Information needs met per user per week**

Formula: number of distinct needs (a query plus its follow-ups on the same topic, grouped into one task) that end in a satisfied state / weekly active Search users

A need is **met** when:
- The user stops on that topic without going back to the results to try again (no "pogo-sticking" back from a click, no rephrase loop), and
- they don't return to the same need within 24 hours (a sign the answer didn't hold), and
- on a sampled basis, a human rater judges the answer correct and helpful.

**Why per user per week:** it rises when people bring more needs to Search (the real growth story) and when more of those needs get met. It doesn't care whether the need was met by an AI Overview, an AI Mode conversation, or a blue link, which is exactly right. Search shouldn't prefer its own AI over the web; it should prefer whatever met the need.

---

## 5. Inputs

| Input | Formula | Lever |
|---|---|---|
| **1. Hard-question share** | Needs classified as complex (multi-part, 8+ words, or with follow-ups) / all needs, per user | Are people bringing Search the questions they used to take to ChatGPT, a friend, or a forum? This is the growth engine behind the fastest query growth in five years. |
| **2. Answer quality** | Rater-judged accuracy and helpfulness on a fixed, refreshed set of queries, plus an AI judge calibrated to agree with the raters on live traffic | Quality is upstream of everything. If answers get worse, users stop bringing hard questions. |
| **3. Valuable clicks** | Clicks to a site where the user stays 60+ seconds (or converts) / needs that included a click | AI should reduce bad clicks, not good ones. The publisher still needs the reader who wants depth. |

I'd add one AI Mode-specific input: **follow-up depth on met needs** (average follow-ups in conversations that end satisfied). It tells me the conversation is productive, not that the first answer was so bad people had to keep asking. I'd only count follow-ups in conversations that ended in a met need.

---

## 6. Guardrails

| Guardrail | Formula | What it protects |
|---|---|---|
| **Harmful or wrong answer rate** | Rater-flagged answers that are false, unsafe, or misleading / sampled AI answers, cut by sensitive categories | The "glue on pizza" moment from AIO's 2024 launch. One viral bad answer costs more trust than a thousand good ones earn. |
| **Web ecosystem health** | Total valuable clicks to the open web, and the number of distinct sites receiving them, vs last year | If Google stops sending traffic, publishers stop writing, and the AI has nothing to read in 3 years. |
| **Revenue per need** | Search revenue / needs met | Ads must keep working where commercial intent lives. If needs rise and revenue per need collapses, the business is in trouble even if users are happy. |
| **Cost to serve** | Model inference cost per met need | AI answers cost far more than ten blue links. TPUs (Ironwood, the 8i inference chip) bring this down, but it has to be watched. |
| **Latency** | Time to first useful text on screen | AI Overviews that take 4 seconds lose to a blue link that takes 0.3. |

---

## 7. Bold angle: measure what people learn, not just what they do today

The thing most candidates miss: AI Search **changes user behavior over months**. People who get good answers start asking longer, harder questions. A two-week A/B test will catch the immediate effect (fewer clicks, maybe fewer queries) and miss the learning effect (more needs brought to Search over time).

So I'd run a **long-term holdback**: keep a small slice of users (say 1%) on Search without AI features for 6 to 12 months, and compare:
- needs per user per week (do AI users bring more needs as they learn?),
- hard-question share (do they start asking things they never would have typed into a search box?),
- retention against competitors (do holdback users drift to ChatGPT or Perplexity faster?).

Two practical details that make this credible:
1. **Measure at the user level, not the query level.** Query-level metrics can't see a user who stopped coming back.
2. **Rotate the holdback carefully.** Users in a 12-month holdback are being denied a product others have, which raises fairness and competitive-risk questions. I'd keep it small and use it as the source of truth for the one question nothing else can answer: is AI growing the size of what people ask Google?

If that holdback shows AI users bringing, say, 20% more needs per week after six months, that's the real proof that AI is expanding Search instead of cannibalizing it.

---

## 8. What I'd watch in the first month

1. The north star split by query type. I expect quick facts to show high met-rates with fewer clicks and research queries to show the most growth.
2. Wrong-answer rate on health and finance queries, read by a person, weekly.
3. Valuable clicks to the open web, by site size. The risk is that big sites hold up and small independent sites fall off a cliff.
4. Whether AI Mode users come back to AI Mode, or try it once and return to the classic results page.

---

## 9. Wrap-Up

AI breaks clicks and queries as the scorecard. My north star is information needs met per user per week, which counts tasks completed regardless of whether AI or a blue link did it. Inputs: hard-question share, answer quality from raters plus a calibrated AI judge, and valuable clicks. Guardrails: harmful answers, web ecosystem health, revenue per need, cost to serve, and latency. And because AI changes what people ask over months, I'd keep a long-term holdback to prove AI is growing Search, not just reshaping it.

---

## Likely follow-ups

- **"How do you group queries into a 'need'?"** Same user, same session, and the queries are about the same topic (a model can score topic similarity). It won't be perfect, so I'd validate the grouping on a hand-labeled sample and keep it simple: a need ends when the topic changes or after 30 minutes of inactivity.
- **"Publishers say AI Overviews kill their traffic. How do you answer that with metrics?"** By tracking valuable clicks and the number of sites receiving them, not total clicks. If total clicks fall but the clicks that remain are longer and convert better, that's a defensible story. If small sites lose disproportionately, that's a real problem and ranking needs to fix it.
- **"Which one metric goes to the CEO?"** Needs met per user per week, with revenue per need right next to it. One says users are winning, the other says the business is.

## Connect to my shipped work

For Record in M365 Copilot, I set up our team's first AI evals, and the lesson was that an automated score is only worth something if it agrees with human raters. We calibrated our AI judge to at least 85% agreement with human reviewers before we trusted it at scale. That's why my answer-quality input pairs a human rater set with an AI judge calibrated against it, instead of trusting either one alone.
