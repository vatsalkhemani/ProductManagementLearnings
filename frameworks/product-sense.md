# Product Sense Framework

Quick-reference for "Design a product for X" or "Improve product Y" questions.

---

## The Structure (9 Steps)

### 1. Clarifying Questions
Ask 3-5 questions to narrow scope. Use constraints to limit the problem:
- **Region**: US only? Global?
- **Platform**: Mobile / Desktop / Web / Native OS?
- **Timeline**: Near-term improvement or 0-to-1?
- **Company context**: What does the company care about right now?
- **Product scope**: Which part of the product, or the whole thing?
- **Unmet needs**: What is not being served today? Anything beyond the obvious (e.g., accessibility)?

### 2. Set the Goal / Mission
State the company mission and tie your answer to a specific goal.
- Example: "Uber's mission is reliable rides for everyone. I will focus on improving rider retention in suburban markets."

### 3. Identify User Segments and Prioritize
Pick 2-3 segments. Use the segmentation types below, then shortlist one to design for.

**Segmentation Types:**
- **Demographic**: Age, income, location, profession
- **Usage level**: Disbelievers / Rookies / Power users
- **Motivation**: Explorer / Catch-up / Learning
- **Role**: Students / Knowledge workers / Frontline workers
- **Platform**: Mobile / Native OS / Web
- **Discipline**: Sales / Ops / Legal / Product / Eng / HR / Finance

**Shortlisting Criteria:**
- TAM (total addressable market size)
- Alignment with the stated goal
- Company strengths and USP
- Most underserved segment

**One-line decision rule:** the right segment is the one with *most pain × easiest to reach × most likely to spread the word.* Say this out loud when you pick.

### 4. Identify Pain Points
List 3-5 pain points for the chosen segment. Walk through the user journey stage by stage to find friction:

**Discover** (how they find the product) > **Evaluate** (why they'd choose it) > **Use** (core experience) > **Return** (what brings them back)

At each stage, ask: what's hard, slow, confusing, or missing? That's where pain points live.

### 5. Prioritize Pain Points
If multiple strong pain points, briefly rank by severity and frequency. Pick the top 1-2.

### 6. List Solutions
For each pain point, generate a range:
- **Basic**: Low effort, incremental improvement
- **Middle**: Meaningful change, moderate effort
- **Moonshot**: High effort, high reward, creative

Aim for 3-5 solutions total. Add a **3rd column for potential issues** with each solution (technical risk, adoption risk, edge cases).

### 7. Prioritize and Pick
Use an **Impact / Complexity matrix** to select your MVP solution:

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | Do this first (winner) | Plan carefully |
| **Low Impact** | Quick win if time allows | Skip |

Briefly explain why you are picking this one over others.

### 8. Define Success Metrics (with Calculations)
Tie metrics to the product goal. Include how you would calculate each one.

- **Activation**: Signups, first-time completions, onboarding rate
  - Example: Activation rate = Users who complete onboarding / Total signups
- **Engagement**: DAU, MAU, sessions per user, time spent
  - Example: DAU/MAU ratio = Daily active users / Monthly active users
- **Retention**: 7-day, 30-day retention curves
  - Example: D7 retention = Users active on day 7 / Users who signed up on day 0
- **Revenue / Conversion**: Trial-to-paid, ARPU, purchase frequency
  - Example: Conversion rate = Users who upgrade to paid / Total free users
- **Guardrails**: Performance (latency, crash rate), cannibalization of other products, support tickets

### 9. Risks and Launch Approach
- Name 1-2 risks (adoption, technical, unintended consequences)
- Suggest a launch approach: A/B test, phased rollout, beta with specific segment

### Wrap-Up
Summarize: Goal, chosen segment, core pain point, solution, key metric, launch plan. Keep it tight.

---

## Principles to Remember

- Generate minimum 3 features/solutions per pain point before narrowing
- Frame everything customer-centric: start with the user's words, not your abstraction
- Lead with impact: state the biggest win first, then explain how you get there
- Watch for high substitution risk: if users can easily solve this another way, your solution needs a stronger hook
- Use insights from real user research/data whenever possible, not hypotheticals
- Don't solutionize too early. Spend real time on the user and the problem before jumping to features. Interviewers notice when you rush past "who" and "why" to get to "what." The problem definition is where you earn points.

---

## AI overlay

If the question turns AI-flavored, layer the overlay from [ai-pm-craft.md](ai-pm-craft.md) on top of this spine:
- After clarifying, name the unbounded nature: "this is a quality-distribution problem, not a pass/fail one."
- In the solutions section, pick your point on the latency × accuracy × cost triangle.
- In risks, name 2-3 specific AI failure modes (hallucination, prompt injection, drift, tool misuse).
- In metrics, add quality-side metrics (groundedness, task completion, retry rate) alongside behavior.
- If it's agentic, state your autonomy level (L1-L5).
- Close with one sentence on the eval plan.

---

## User Segments Reference Table

Common segments by industry. Use this to quickly generate realistic segments during practice.

| Industry | Segment | Sub-Segments |
|---|---|---|
| Ride-Sharing | Riders | Commuters, Occasional, Airport travelers, Late-night |
| Ride-Sharing | Drivers | Full-time, Part-time, New drivers |
| Marketplace | Buyers | Bargain hunters, Brand-loyal, First-time |
| Marketplace | Sellers | Small business, Individual resellers, Enterprise |
| Streaming | Viewers | Binge watchers, Casual, Family accounts |
| Streaming | Creators | Professional, Amateur, Live streamers |
| Travel | Travelers | Business, Budget, Luxury, Group/family |
| Travel | Hosts/Providers | Professional hosts, Casual hosts, Hotels |
| FinTech | Users | Unbanked, Young professionals, Small business owners, Retirees |
| Social Media | Users | Creators, Lurkers, Casual sharers, Community moderators |
| Gaming | Players | Casual, Competitive, Social gamers |
| Healthcare | Patients | Chronic condition, Preventive care, Emergency |
| Healthcare | Providers | Primary care, Specialists, Telehealth |
| EdTech | Learners | K-12 students, College students, Working professionals, Lifelong learners |
| EdTech | Educators | Teachers, Tutors, Course creators, Institutions |
| Enterprise SaaS | Users | Admins, End users, Managers, IT buyers |
| Food Delivery | Consumers | Busy professionals, Families, Late-night, Health-conscious |
| Food Delivery | Restaurants | Small local, Chains, Cloud kitchens, Premium dining |
| Logistics | Shippers | SMBs, Enterprise, D2C brands, Marketplace sellers |

---

## Worked Example: ATM for Visually Impaired Users in India

**Context**: Bank with 15 years in India wants to make ATMs accessible.

**User pain points:**
1. Locating the ATM
2. Transacting (navigating the screen)
3. Knowing the amount dispensed
4. Safety and privacy

**Solutions generated:**
- ATM Alexa (voice-controlled ATM)
- Braille keypad + voice assistant
- Image recognition for currency
- ATM door lock for privacy

**Prioritization via Impact/Complexity matrix:**
- Winner: Braille keypad + voice assistant (high impact, relatively low complexity compared to full voice AI or image recognition)
- Addresses transacting, knowing amount, and partially safety (voice guidance reduces errors and confusion)
