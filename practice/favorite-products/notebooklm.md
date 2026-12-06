# Favorite Product: NotebookLM (now Gemini Notebook)

> Check: swap in your real use moments before a mock.

## Personal Connection

In 2023, at a Microsoft hackathon, I built a prototype that let people create their own GPTs on top of their own files. It was a top 5 AI project across Microsoft that year, and it never became a product on its own, which is normal for a Microsoft hackathon project. A year later NotebookLM, which had started as a small Google Labs experiment, found the thing my prototype was missing: two AI hosts talking through your documents like a podcast. I had built the Q&A. Google found the format. That is when it became my favorite Google product.

---

## 1. What It Is

An AI research and learning tool that only works from the sources you give it: PDFs, Docs, slides, websites, YouTube. It answers with citations and turns your sources into audio and video overviews, mind maps, flashcards, quizzes and slides. Google renamed it Gemini Notebook in July 2026; it is still standalone, and the same notebooks now sync into the Gemini app.

---

## 2. Why I Love It (about 2 minutes out loud)

**It only knows what I give it, and it shows its work.** Every answer points back to the passage in my sources it came from. When I prep a case, I am not wondering whether it pulled a number off some random website. In AI, trust is the product, and NotebookLM gets trust by limiting itself on purpose.

**It changes the format of understanding, not just the speed.** At Wharton the reading pile never ends. I drop a week of cases into one notebook and listen to the Audio Overview on the walk to class. Before a discussion I run the debate format to hear both sides argue. Before an exam it makes flashcards from the same sources. Same material, a different shape for each moment.

**It is what my prototype wanted to be.** Chatting with your files was the obvious idea. The hard insight was that most people do not know what to ask. They want to understand. A conversation between two people is how we have always learned, and Google turned that into a product.

**It shows how Google builds.** It started as Project Tailwind, a Labs experiment shown at I/O 2023. Google gave it room to find its format, then scaled it to more than 30 million people and 600,000 organizations, and kept it standalone even after bringing it into Gemini.

**The insight to land it:** most AI tools compete on how much they know. NotebookLM competes on how little it pretends to know, and on what it does with exactly what you gave it.

---

## 3. Who Uses It

- **Students and learners.** Readings, lectures, exam prep. Flashcards, quizzes and a tutor-style chat were built for them.
- **Researchers and knowledge workers.** Reports, specs and data. Deep Research and a code-running cloud computer serve them.
- **Teams and publishers.** Shared notebooks at work, and featured notebooks from partners like The Economist and The Atlantic.

---

## 4. What I'd Improve (a product sense answer, 8 to 10 minutes)

### Goal

NotebookLM is brilliant at the front half of learning: getting sources in and making sense of them. It is weak at the back half: making it stick. **Goal: move NotebookLM from "helps me get through the reading" to "helps me actually know it."** For Google, that means weekly use instead of cramming, stronger retention, more paid conversions, and students who bring it to work.

### The lens: the learning loop

Learning has five steps: **collect** sources, **understand** them, **practice**, **retain** over time, and **apply** across contexts. NotebookLM nails the first two, half-does practice, and barely touches the last two. Each notebook is an island, and nothing remembers what I learned last month.

### Segments

| Segment | Reading load | Need to retain over months | Already using it? | Fit |
|---|---|---|---|---|
| High school and college students | Medium | Medium, exam to exam | Yes | Medium |
| **Grad and professional students (MBA, law, med)** | **Very high** | **Very high: cumulative exams, recruiting, licensing** | **Yes** | **High** |
| Knowledge workers | High, bursty | Low to medium | Yes | Medium |
| Lifelong learners | Low | Low | Some | Low |

**Pick: grad and professional students.** They read the most, they need it to stick for months, and they are about to become the knowledge workers Google Workspace sells to. Picture Priya, a first-year MBA who preps each case the night before and has forgotten most of week 2 by finals.

### Pain points, mapped to the loop

| Step | What fails for Priya |
|---|---|
| Collect | Fine: drag in PDFs, Drive syncs |
| Understand | Fine, and it is the reason she uses it |
| Practice | Quizzes exist, but only if she remembers to make them, one notebook at a time |
| **Retain** | **Nothing brings back what she learned. Week 2 is gone by week 10** |
| Apply | She cannot see that the pricing case and the operations case are the same idea |

**Prioritize: retain.** It is the biggest gap and it happens every week. It is buildable now, because flashcards, quizzes, the tutor-style Learning Guide and interactive audio already exist; what is missing is a schedule and a memory of what she knows. It is low risk, because it only uses her own sources. Apply comes next and depends on it.

### Solutions

| Idea | What it does | Impact | Effort | Risk |
|---|---|---|---|---|
| Basic: spaced review | Brings back flashcards right before you are likely to forget them | Low to medium | Low | Low |
| **Bigger: Daily Recall** | A 10-minute interactive audio session each morning, built across all her notebooks from what she is about to forget. The hosts mix week 2 with this week, quiz her (answer out loud or with a tap), and connect courses: "same pricing logic as the Netflix case" | **High** | Medium | Low to medium |
| Moonshot: it knows what you know | A personal knowledge model across every notebook and every year, owned by you. Gemini and Search explain new things in terms you already learned. When you start a job, it builds your onboarding from the gap between what you know and what your team's notebooks assume | Very high | Very high | High: privacy, accuracy |

**What exists today:** flashcards, quizzes and Learning Guide work inside one notebook, and Google has reportedly tested remembering your preferences across notebooks. Mine is different: it tracks what you have mastered, across notebooks and over time, and it comes to you instead of waiting.

**Pick: Daily Recall.** Anki already does spaced review. Only Google can make review a podcast for your commute, grounded in your sources, across everything you study. It also builds the knowledge model the moonshot needs.

**Proof from my work (optional, one line):** on M365 Copilot mobile, the Daily Brief and scheduled prompts moved users engaging 3+ days a week from 17% to 26%. Proactive works when it is earned.

### The rules that make it work

- **Only her sources,** with citations, so a wrong recall is easy to check.
- **She can see and edit what it thinks she knows.** It is hers, never shared with professors unless she opts in.
- **No streaks, no guilt.** A skipped day just reshuffles the queue.

### Where this goes: the five-year view

- **A tutor that knows what you know,** across every course and job.
- **Notebooks that stay fresh:** agents watch your sources and add what changed.
- **Class notebooks:** a professor shares the course, each student gets a tutor on top, and the professor sees where the class is confused.
- **Your knowledge everywhere:** in Gemini today, and in AI Mode in Search, which Google has said is coming.

---

## 5. Metrics

- **North star: 30-day recall** = correct answers on material first studied 30+ days ago / questions asked on it, measured with the same delayed check for Daily Recall users and a control group. Did learning stick?
- **Adoption** = students who finish 3+ Daily Recall sessions in their first two weeks / students who turn it on.
- **Weekly return** = share of Daily Recall users active in 3+ of the next 4 weeks, vs control.
- **Business** = paid plan conversion among students using Daily Recall.
- **Guardrails:** mute or opt-out rate, "marked wrong when I was right" reports, citation accuracy.

**Risks and launch.** Wrong grading kills trust fast, a daily push can feel like nagging, and a model of what you know is sensitive data. Launch as an opt-in beta with grad students for one semester, then expand.

---

## 6. Competitive Context

| Competitor | Strength | Threat |
|---|---|---|
| ChatGPT Projects | Free, huge user base, general purpose | High on reach; weaker on grounding and formats |
| Claude Projects | Deep reasoning and drafting | Medium: wins writing, not learning |
| Microsoft Copilot Notebooks | Grounded in work data across Microsoft 365 | Medium: built for work, not study |
| Perplexity Spaces | Web research with sources | Low to medium |
| Anki, Quizlet | Built for retention | The real threat to Daily Recall, but they start from cards, not your sources |
| Gemini app notebooks | Google's own front door, synced | Overlap to manage, not a threat |

**Moat:** grounding people trust, formats nobody else matches, and Google distribution through Drive, Gemini and Search.

---

## Delivery Notes

- **This is my favorite Google product answer.** For favorite product overall, use AirPods.
- **Say the name once,** "NotebookLM, now Gemini Notebook," to show I am current, then use the interviewer's name for it.
- **If the hackathon story already came up in Why Google,** give it one line here.
- **"How is this different from Gemini?"** Gemini answers from the world; Gemini Notebook answers from your sources, with citations, and turns them into formats. Gemini is the front door, the notebook is where the deep work happens.
- **Google probe: should it fold into Gemini?** No. Keep it standalone for deep work and let Gemini route people in, which is what Google did.
- Pause after "why I love it." Say the goal, the loop, the pick at each step, Daily Recall, the north star. Keep the tables for follow-ups.

---

## Interview Summary

My favorite Google product is NotebookLM, now Gemini Notebook, because it only knows what you give it and shows its work, it changes the format of understanding, it is the product my hackathon prototype wanted to be, and it shows how Google lets a Labs experiment find its audience. To improve it, I would fix the back half of learning for grad and professional students with Daily Recall, a short morning audio session built from what you are about to forget across every notebook. North star: 30-day recall. Then the ladder: retain, apply, and a tutor that knows what you know.
