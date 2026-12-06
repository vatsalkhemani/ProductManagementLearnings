# How would you build a roadmap without prior knowledge of the product?

## The answer in one breath

I would not write a roadmap in week one. I would spend the first few weeks learning fast from the four sources that already know the answer (users, data, the team and stakeholders, and the history of past decisions), then draft a rough roadmap and ask the people who know the domain best to attack it. The roadmap itself is short: a goal, three or four themes, and Now, Next and Later, with what is already committed kept separate from new bets. I did exactly this when I took over Microsoft's agreement engine with no handover, and it took processing from 8 days to 2.

---

## 1. Weeks 1 to 2: Learn From Four Sources

- **Users.** Sit in on 8 to 10 sessions or support calls, and walk the product's main flow myself as a new user. I am looking for where people get stuck, not what they ask for.
- **Data.** The north star and its trend, the funnel, retention by cohort, and the top reasons in support tickets. Even a rough dashboard tells me where the product leaks.
- **People.** Intro calls with every stakeholder group: engineering, design, sales or support, legal, and leadership. Same three questions every time: what is this product for, where does it break, and what would you do first?
- **History.** Past roadmaps, launch reviews and the decisions that were made and dropped. The fastest way to look smart is to learn why things are the way they are before proposing to change them.

## 2. Week 3: Write the Problem Down

One page: who the users are, what the product's goal is, the three or four biggest problems with evidence for each, and the open questions I still cannot answer. This is the document I am asking people to argue with.

## 3. Week 3 to 4: Invite People to Attack It

I take the page and a rough flow to the domain experts and the engineers and ask them to pick holes in it. Not "does this look right," but "where is this wrong, what am I missing, what would break." People nod at a polished deck. They argue with a whiteboard. That argument is the most valuable input a new PM can get.

## 4. Week 4 to 6: Build the Roadmap

- **Goal:** one measurable outcome for the next two or three quarters.
- **Themes:** three or four bets, each tied to a problem from the page. For example: fix reliability, cut time to value, open a new segment.
- **Now, Next, Later:** Now is work I am confident about. Next has open questions. Later is direction, not a promise.
- **Committed vs new:** I keep what the team already promised to customers or leadership visibly separate. Breaking an inherited commitment quietly is the fastest way to lose trust.
- **What would change my mind:** for each theme, the metric or finding that would make me drop it.

## 5. After: Revisit Every Quarter

A roadmap built on three weeks of learning will be partly wrong. I plan for that by reviewing it each quarter against the data and saying openly what changed.

---

## Example: Taking Over the Agreement Engine

Two months into my PM career at Microsoft, the senior PM leading our Enterprise Agreement engine moved teams and vouched for me to take it over, with no handover. The engine turns approved quotes into signed licensing deals, about $80B a year of revenue flows through those agreements, and it was the single biggest bottleneck in deal closure. I was new to the role, new to the domain, and did not know my stakeholders. The team was spread across six countries: engineering in the US and India, business in Dublin, and customer reps in Chile, Brazil and China.

**How the process played out:**
- **Learn.** I started with intro calls across every stakeholder group to see who owned what and where it broke. The answer was not a missing feature. An agreement took 8 days because data was captured and re-entered by hand across five tools, each owned by a different team. One contract took 3 hours to create.
- **Attack.** I whiteboarded the flow and deliberately brought in domain experts to pick holes in it. I wanted them attacking the approach, not nodding. That is what got me to the right design.
- **Principle.** The argument produced one rule for the roadmap: automate where the process is predictable, keep flexibility where the business genuinely needs it.
- **Roadmap.** One orchestration entry point to replace the five tools: pull the quote, validate intake, route exceptions, assemble the agreement, send for approval. We ran old and new flows in parallel for two quarters before cutting over, which caught a pricing and compliance issue early.
- **Run the team.** Overlap hours for live decisions, written async updates for everything else.

**Result:** processing went from 8 days to 2, contract creation from 3 hours to 2 minutes, with 4.89 out of 5 user satisfaction. The habit of asking experts to attack the design is something I now do on every new project.

---

## Likely follow-ups

- **"What if leadership wants a roadmap in week one?"** I give them the plan for building one, with a date, plus any obvious fires I would fix in the meantime. Committing to a roadmap before I understand the product is how inherited mistakes get repeated.
- **"How do you get experts to criticize a new PM's plan?"** Ask for it explicitly and show them it is safe: thank them, change the plan in front of them, and credit them. After the first change, the criticism flows.
- **"What do you do with the inherited roadmap?"** Keep its commitments visible, test each of its bets against what I learned, and explain any change I make rather than quietly dropping items.
