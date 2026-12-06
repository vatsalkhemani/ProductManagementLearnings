# How do you evaluate a model? (Is a new model actually better?)

**Say first:** "I look at public benchmarks, but every lab claims to win them, so I also run my own tests on work I know deeply. And my honest take: the industry needs to measure outcomes and cost, not just the hardest puzzles."

**1. Public benchmarks (name two or three)**
- **SWE-bench Verified:** fixing real GitHub issues in real codebases.
- **Terminal-Bench:** an agent completing tasks in a real command line.
- **GPQA Diamond / Humanity's Last Exam:** expert-level reasoning questions.
- **LMArena:** people blind-vote between two answers.
- **GDPval (OpenAI):** real work tasks from dozens of professions, graded by industry experts. Closest to measuring outcomes. Ethan Mollick, a Wharton professor I follow, writes a lot about evaluating models this way.

**2. My own tests**
- **A compression test:** I point the newest model at my personal project, a repo I've worked in for six months, and ask: "Review everything here. What's unique, and what's still missing?" A great model finds things I haven't seen after six months inside it. That tests reading a lot, compressing it, and having judgment.
- **A creative build test:** "Build a first-person broom flight over Hogwarts." It shows coding, taste and how far it gets on its own.
- **Mollick-style quirky tests** (like his "otter on a plane using wifi" image test): fun, but they show how a model handles something it has never seen.

**3. My take**
- Benchmarks reward the hardest tasks. But most real work is small, frequent and cost-sensitive.
- So I'd measure two things separately: **quality on hard, high-stakes tasks**, and **cost and speed on everyday tasks**. The best model for each is often different.
- For a product team, the real eval is your own: your golden dataset, your rubric, your users' tasks (like Record's evals).

**Close:** "Benchmarks tell you who's strongest. Your own evals tell you who's right for the job, at a price you can run at scale."
