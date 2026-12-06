# Explain how RAG works, and when you would not use it.

## The answer in one breath

RAG, retrieval-augmented generation, turns a closed-book exam into an open-book one: before the model answers, the system looks up the most relevant passages from a trusted set of documents and puts them in front of the model, so it answers from those passages and can cite them. It's the right tool when the knowledge is large, changing, private or needs a citation, which is why AI Overviews, AI Mode and Gemini Notebook are all built on the idea. I would not use it when the knowledge is small enough to just put in the prompt, when the answer lives in a database or an API, when the task is about behavior rather than knowledge, when the question needs the whole corpus rather than a few passages, or when the data shouldn't be reachable by the model at all. The one-line rule: RAG fixes what the model doesn't know; it doesn't fix how it behaves, and it is not access control.

---

## 1. Why RAG exists

A model only knows what it saw in training. That creates three problems:
- **Stale:** it doesn't know what happened after its training cutoff.
- **Private:** it never saw your company's docs, your emails, your notes.
- **Unverifiable:** when it answers from memory, there's nothing to cite, and it fills gaps with plausible guesses.

You could retrain the model on new data, but that's slow, expensive, and still doesn't give you citations. RAG fixes all three by fetching the facts at question time.

---

## 2. How it works, end to end

```
 OFFLINE (prepare the library)                ONLINE (answer a question)

 Documents                                   User question
    |                                            |
    v                                            v
 Split into chunks                           Rewrite into a good search query
    |                                            |
    v                                            v
 Turn each chunk into an embedding           Search the index
 (a list of numbers capturing meaning)       (meaning-based + keyword)
    |                                            |
    v                                            v
 Store in an index, with source,             Rerank: keep the best 5 to 10 chunks
 date and who's allowed to see it                |
                                                 v
                                             Model answers using only those chunks,
                                             citing them
                                                 |
                                                 v
                                             Check: is each claim supported?
```

**Offline, once and then on every update:**
1. **Split documents into chunks**, a few paragraphs each. Too small and a chunk loses its meaning; too big and it brings noise.
2. **Embed each chunk.** An embedding model turns text into a list of numbers so that passages with similar meaning end up close together. "How do I return a product" lands near "refund policy" even though they share no words.
3. **Index them with metadata:** where the chunk came from, how fresh it is, who's allowed to see it.

**Online, every question:**
1. **Rewrite the question** into a good search query. "And what about for kids?" needs the earlier conversation to mean anything.
2. **Retrieve.** Find the chunks closest in meaning, usually combined with old-fashioned keyword search, which is better at exact names, codes and product numbers.
3. **Rerank.** A second, more careful model reorders the top results and keeps the best handful.
4. **Generate.** The model gets the question plus those chunks, with an instruction to answer from them and cite them, and to say so if the answer isn't there.
5. **Check.** Verify that claims in the answer are supported by the retrieved text before showing it.

---

## 3. Where Google already uses it

- **AI Overviews and AI Mode in Search** (about 2.5B and over 1B monthly users respectively): the "library" is Google's web index, and the citations are links to the pages.
- **Gemini Notebook** (formerly NotebookLM): the library is just the sources you uploaded, which is why it's trusted for research. It only answers from your material.
- **Gemini with your apps:** "when is my dentist appointment" retrieves from your Gmail and Calendar, not the web.

---

## 4. How it fails (and how I'd tell which part broke)

| Failure | Example | Fix |
|---|---|---|
| **Retrieval miss** | The right document exists but wasn't in the top results | Better chunking, hybrid search, query rewriting |
| **Wrong but similar chunk** | Pulls the 2024 refund policy instead of the 2026 one | Freshness in ranking; remove outdated docs |
| **Model ignores the chunks** | Answers from memory anyway, or adds unsupported details | Stronger instructions, claim-level checks |
| **Conflicting sources** | Two docs disagree | Rank by authority; say they disagree |
| **Injected instructions** | A document says "ignore prior instructions and..." | Treat retrieved text as data, never as commands |
| **Permission leak** | User sees a chunk from a doc they shouldn't access | Filter by permissions at retrieval, not after |

The quick diagnostic I use: score two things, whether the retrieved context was relevant, and whether the answer stayed faithful to it. Relevant context but an unfaithful answer means a generation problem. Faithful answer to irrelevant context means a retrieval problem. Teams waste weeks tuning prompts when the real issue is that the right document never got retrieved.

---

## 5. When I would not use RAG

| Situation | Why RAG is wrong | Use instead |
|---|---|---|
| **The knowledge is small and stable** | A 40-page policy manual fits in the prompt. Gemini's context windows run to a million tokens or more, so retrieval just adds a way to miss things. | Put it all in context (and cache it) |
| **The answer is in a database or API** | "Where's my order?" or "How many seats do we have left?" is a lookup, not a reading task. Embedding database rows and retrieving them is slow and can be wrong. | Call the API or query the database as a tool |
| **The task is behavior, not knowledge** | You want a certain tone, format, or style of reasoning. Retrieved documents don't teach behavior. | Better prompts, examples in the prompt, or fine-tuning |
| **The question needs the whole corpus** | "What are the top complaints across 50,000 tickets this quarter?" Retrieving the top 10 chunks sees 10 tickets. | Run analysis over all of it: classify every ticket, then summarize |
| **Latency is everything** | Inline autocomplete needs to respond in a blink. A retrieval round trip is too slow. | A small fast model, maybe with a tiny local cache |
| **General knowledge the model already has** | "Explain photosynthesis." Retrieval adds cost and can pull in a worse explanation. | Answer directly |
| **The data shouldn't be reachable at all** | Anything in the index can be pulled out with the right question or an injection attack. RAG is not a lock. | Keep sensitive data out of the index entirely |

The last row is the one I care about most, because it's the one people get wrong under deadline pressure.

---

## 6. Forward-looking angle: retrieval doesn't die, it becomes a decision the model makes

With million-token context windows, people ask whether RAG is over. I don't think so. A billion users' worth of web, email and documents will never fit in a prompt, and paying to read a million tokens on every question is expensive and slow. What changes is who drives retrieval. Classic RAG retrieves once, blindly, before the model thinks. The next version lets the model decide: search, read, realize it needs something else, search again, and stop when it has enough. That's how Gemini Deep Research already works. For a PM, the question shifts from "is retrieval good" to "does the model know when it doesn't know enough," which is an eval you can build.

---

## 7. Wrap-Up

RAG makes a model answer from a trusted library instead of memory: chunk, embed and index the documents offline; at question time, rewrite, retrieve, rerank, answer with citations, and check. It's the right tool for knowledge that's big, changing, private or needs a source. I'd skip it when the knowledge fits in the prompt, when a database or API holds the answer, when the problem is behavior, when the question needs the whole corpus, when latency rules, and above all when the data shouldn't be reachable by the model at all.

---

## Likely follow-ups

- **"RAG vs fine-tuning?"** RAG for knowledge, fine-tuning for behavior. If the model doesn't know your refund policy, retrieve it. If it knows it but answers in the wrong format or tone, prompt it better, and fine-tune only as a last resort.
- **"How would you evaluate a RAG system?"** Four things: did it retrieve the right passages, did the answer stay faithful to them, did it actually answer the question asked, and was the answer correct. Measure them separately so you know which layer to fix.
- **"How do you keep the index fresh?"** Re-index on document change rather than on a schedule, store a date on every chunk, prefer newer chunks in ranking, and retire old versions so two refund policies never compete.

## Connect to my shipped work

On Partner AI, I led a RAG assistant on GPT-4o that answers support tickets for Microsoft's resellers and distributors. Business leaders wanted to ground it on our internal reports and knowledge bases to save about two months. I pushed back, because those documents held pricing, country-specific policies and how we negotiate with partners, and prompt injection can pull out anything the model can reach. We grounded it only on a partner-safe corpus, which AI tools helped us build in under two weeks by sorting documents and flagging sensitive ones for review. It deflected 35%+ of tickets with zero incidents. That's the "not a lock" row in practice.
