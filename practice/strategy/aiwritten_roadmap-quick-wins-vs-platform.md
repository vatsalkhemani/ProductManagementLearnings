# Execution (Trade-off): Quick Wins vs. Platform Investment

*AI-written practice answer*

## Question
You are PM for Google Docs. Your VP wants to see engagement gains this quarter. Your engineering lead says the team needs to spend 8 weeks refactoring the collaboration engine (no user-visible improvements) or technical debt will block the next 3 quarters of feature work. How do you handle this?

---

## Step 1: Name the Real Trade-off

This is not "quick wins vs. tech debt." It is **short-term visible impact vs. long-term velocity**.

| Option | Benefit | Cost |
|---|---|---|
| **All quick wins** | VP sees engagement lift this quarter. Team morale from shipping. | Tech debt compounds. Next 3 quarters get slower. Features are buggy or impossible to build. |
| **All platform refactor** | Unblocks future roadmap. Engineering velocity increases. | Nothing ships this quarter. VP sees a flat dashboard. Team feels invisible. |

Neither extreme is right. The question is: **what split?**

---

## Step 2: Quantify Both Sides

### What does the VP actually need?
- "Engagement gains" -- does this mean a specific number? A story for their QBR? Or just visible progress?
- Clarify: is this quarter existential (board pressure, OKR cliff) or routine (we should always be growing)?
- **Assume**: VP needs demonstrable progress, not a miracle. A 3-5% engagement lift with a credible story about future acceleration would satisfy.

### What does the eng lead actually need?
- 8 weeks with the full team? Or 8 weeks with 2 of 5 engineers?
- What specifically breaks if we defer? Which planned features are blocked?
- Can we scope a smaller refactor (4 weeks, partial) that unblocks the highest-priority future features?
- **Assume**: Eng lead says 2 engineers for 8 weeks can do the critical path. The other 3 can ship features.

---

## Step 3: Propose the Split

**60/40 split: 3 engineers on quick wins, 2 engineers on platform refactor.**

### Quick Win Track (3 engineers, 12 weeks)

Pick 2-3 high-impact, low-complexity features that move engagement:

**1. Smart Templates** (4 weeks)
When a user creates a new doc, offer contextual templates (meeting notes, project brief, 1-pager) based on their recent activity. Reduces blank-page friction.
- Impact: Increases doc creation rate (top-of-funnel engagement)
- Why quick: Template infrastructure exists, this is a recommendation layer

**2. @-mention Improvements** (3 weeks)
When you @-mention someone, they get a richer notification with context (the sentence around the mention, a one-click reply). Drives collaboration engagement.
- Impact: Increases comment/reply rate (core collaboration metric)
- Why quick: Notification system exists, this is UI + copy

**3. "Catch Me Up" Summary** (5 weeks)
For docs with 10+ edits since your last visit, show a one-line AI summary of what changed. Reduces the "I'm lost" feeling in shared docs.
- Impact: Increases return visits to shared docs (retention engagement)
- Why quick: Gemini summarization API exists, this is integration

### Platform Track (2 engineers, 8 weeks)

Focus the refactor on the **collaboration engine's real-time sync layer** -- the specific component the eng lead identified as the blocker. Do not boil the ocean. Define a scoped deliverable:
- After 8 weeks, the sync layer supports X concurrent editors (up from Y)
- This unblocks: real-time commenting at scale, multi-cursor performance, and the collaborative AI features planned for Q2-Q3

---

## Step 4: Communicate Up and Down

### To the VP
"This quarter we're shipping 3 engagement features targeting doc creation, collaboration, and return visits. In parallel, 2 engineers are doing foundational work that unblocks our Q2-Q3 AI collaboration roadmap. You'll see engagement lift this quarter and accelerating velocity next quarter. Here's the projected timeline..."

Frame it as **"we're investing in speed"** not "we're paying down debt." VPs respond to acceleration narratives, not maintenance narratives.

### To the Eng Lead
"You get 2 engineers for 8 weeks on the critical-path refactor. Scope it to unblock the top 3 features for next quarter. The rest of the team ships quick wins so we have cover with leadership. If the refactor needs more time, we'll revisit mid-quarter."

Frame it as **"I'm protecting your investment"** by ensuring leadership support continues.

### To the Team
Be transparent: "We're doing both. Here's why. Quick wins keep us visible and our users happy. Platform work keeps us fast. Nobody is doing busywork."

---

## Step 5: Define Success

| Track | Metric | Target |
|---|---|---|
| **Quick wins** | Weekly active docs (creation + return visits) | +3-5% this quarter |
| **Quick wins** | Comments/mentions per active doc | +5% |
| **Platform** | Concurrent editor capacity | 2x current limit |
| **Platform** | Feature development velocity next quarter | Ship 40% more features than this quarter |

**Mid-quarter check-in (Week 6)**: Are quick wins on track? Is the refactor scoped correctly? Adjust the split if needed. Maybe one more engineer moves to platform. Maybe one quick win gets cut.

---

## Anti-Patterns to Avoid

- **"Let's just do the refactor and explain it to the VP"** -- This gets your team defunded. VPs allocate resources to teams that ship visible results.
- **"Ship everything, tech debt can wait"** -- This works once. Next quarter your velocity drops 40% and the VP wonders why you can't ship anymore.
- **"Let's ask the VP to decide"** -- This is abdicating your job. PMs own the trade-off. Present your recommendation, not a menu of options.
- **"50/50 split"** -- Sounds fair but often means both tracks are understaffed and neither succeeds. Be deliberate about the split based on actual scoping.

---

## Key Principles Demonstrated

- **Never present a binary** -- find the split that serves both needs
- **Quantify before deciding** -- "8 weeks" could mean many things; scope it
- **Translate for each audience** -- VP hears "acceleration," eng lead hears "protection," team hears "purpose"
- **Define success for both tracks** -- the invisible work needs metrics too, or it becomes invisible forever
