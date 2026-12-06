# What happens, technically, when someone does a Google Search?

## The answer in one breath

Most of the work happens before anyone searches: Google crawls the web and builds an index, which is basically the back-of-the-book index for hundreds of billions of pages. When I press Enter, Google figures out what I mean, asks thousands of machines holding slices of that index for their best matches at the same time, ranks the few hundred survivors with heavier models, and assembles the page, all in a few hundred milliseconds. The one hard problem is doing that over the whole web faster than you can blink, and the trick is a funnel: cheap scoring for millions of pages, expensive scoring for a few hundred. AI Overviews and AI Mode sit at the very end of that funnel, and AI Mode changes the shape of it, because one question becomes dozens of searches.

---

## 1. What the user does

Maya types "best time to visit kyoto with kids" and presses Enter. She expects a useful page in well under a second.

---

## 2. The boxes it passes through

Two halves: one runs all the time in the background, one runs when Maya presses Enter.

```
BEFORE ANY QUERY (continuous)
  Crawl  -->  Index
  (fetch      (parse, dedupe, store
   pages)      word -> pages lists)

WHEN MAYA PRESSES ENTER (a few hundred ms)
  Understand query --> Retrieve from index shards --> Rank --> Serve the page
  (spelling, intent,   (thousands of machines in      (many     (results, ads,
   synonyms)            parallel, cheap scoring)        signals)  AI Overview)
```

| Box | What it does, plainly |
|---|---|
| **Crawl** | Googlebot fetches pages, follows links, reads sitemaps, and re-visits pages that change often. It renders pages in a headless Chrome, because much of the web is built with JavaScript. |
| **Index** | Pages are parsed, near-duplicates collapsed, and stored as an inverted index: for every word, the list of pages containing it. Google says it holds hundreds of billions of pages, well over 100 million gigabytes, split into shards across many machines. |
| **Understand the query** | Fix "kyto" to "kyoto," and recognize that "with kids" changes what's useful. Language models like BERT do much of this. |
| **Retrieve** | The query goes to every shard at once; each returns its best candidates using cheap scoring; results are merged. |
| **Rank** | The top few hundred get scored on many signals: relevance, quality, freshness, links to the page (the original PageRank idea), location, and models trained on what people found useful. |
| **Serve** | Assemble the page: links, an ads auction run in parallel, Maps and image modules, and an AI Overview if the query qualifies. |

---

## 3. The one hard problem: the whole web in a few hundred milliseconds

Google handles more than 5 trillion searches a year (its 2025 figure), so roughly 14 billion a day. Each one has to search an index far too big for one machine and come back faster than a page load.

Three ideas make it work:

1. **Precompute everything you can.** Crawling and indexing are slow, so they happen ahead of time. At query time Google is looking things up, not reading the web.
2. **The funnel.** Score millions of candidates with something cheap, keep thousands, score those with something better, keep hundreds, and only then run the expensive models. You never run the expensive model on everything.
3. **Fight the slowest machine.** If a query fans out to 1,000 shards and each is fast 99% of the time, almost every query hits at least one slow one. So Google keeps replicas of each shard and, if one is slow, asks a second copy and takes whichever answers first. Jeff Dean wrote this up as "the tail at scale." It's the kind of detail that separates "I know the boxes" from "I know why it's fast."

---

## 4. Where AI Overviews and AI Mode fit

**AI Overviews (about 2.5B monthly users)** sit in the serving step. A classifier decides whether the query deserves one (not "chase login," yes "best time to visit kyoto with kids"). If so, Gemini reads the top-ranked results and writes a summary with links back to them. Classic ranking still decides what Gemini reads, so the old machinery is the foundation, not the casualty.

**AI Mode (passed 1B monthly users at I/O 2026)** changes the shape. Google calls the technique query fan-out: Gemini breaks Maya's question into subquestions (weather by month, crowds, kid-friendly sights, school holidays in Japan), runs many searches at once, then writes one answer. So one human query becomes dozens of index queries, plus seconds of model time.

Consequences: more index load per user, much higher compute cost per answer (where Google's own Ironwood TPUs matter), and a latency budget in seconds, not milliseconds, which is why the answer streams in.

---

## 5. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Crawl freshness | Re-crawl news sites every few minutes vs the cost of crawling | Spend crawl budget where pages change and queries are time-sensitive |
| When to show an AI Overview | Coverage vs the risk of a wrong answer on health or money | Lower trigger rate and a higher bar on sensitive queries |
| Answer on the page vs send traffic out | User convenience vs the publishers who make the web Search depends on | Answer, but keep prominent links and track clicks to sources as a guardrail |
| Latency vs depth | Instant blue links vs a slower, richer AI Mode answer | Let the user pick the depth: Search for fast, AI Mode for hard questions |
| Ads density | Revenue vs trust | Ads have to stay relevant and labeled; Search revenue ($63.3B in Q3 2026, up 12%) depends on trust lasting |

---

## 6. Why it matters to the product

Speed and relevance are the brand. Google found years ago that adding even a fraction of a second of delay measurably reduced searches. And query growth in Q3 2026 was the fastest in five years, which tells me AI is making people ask harder questions, not fewer. The architecture decides whether Google can afford to answer them.

---

## 7. Wild card: the index stops being for humans

Today the index is built for a human scanning ten links. In AI Mode, its main reader is a model issuing dozens of searches per question. Taking that seriously, I'd index for the model: passages instead of whole pages, facts tagged with freshness and trust, and a source attached to every claim so answers cite precisely. The bigger step is Search that keeps running after you leave: "tell me when Kyoto flights under $900 open for April," with the same fan-out running nightly. I'd ship passage-level indexing first, since it improves citations today.

---

## Likely follow-ups

- **How do AI Overviews avoid making things up?** They're grounded in the retrieved pages, so the main lever is retrieval quality, plus a stricter trigger and quality bar for health, money, and news.
- **What breaks first as AI Mode grows?** Cost per query and index load, because one question now fans out into many searches. That's why the TPU roadmap and smaller, faster models like Flash matter to the Search business.

## Connect to my shipped work

I've built a small version of the "precompute, don't query live" idea. As an engineer on Microsoft's Enterprise Ordering Center, order search ran SQL stored procedures live against the database on every query. I moved it to an Azure Search index with caching, so queries hit a pre-built index instead, and response time dropped 80%. Same principle Google runs at planet scale: do the expensive work before anyone asks.
