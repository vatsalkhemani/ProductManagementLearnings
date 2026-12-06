# You own an internal AI platform other teams build agents on. What's your strategy, and if you could own only one metric?

*A hot Google question on aced, last six months.*

**Say first:** "A platform succeeds when teams ship agents on it faster and those agents actually get used. So my one metric is agents in production with weekly active users."

- **Customers:** product teams building agents (and through them, end users).
- **What they need:** fast start (templates, models, tools ready), safety built in (evals, guardrails, privacy), and confidence it works in production (monitoring, cost).
- **Strategy:**
  1. **Paved road:** the easiest way to build an agent is the safe way, with evals and safety checks included by default.
  2. **Shared building blocks:** connectors to company data (MCP), memory, evals, so every team doesn't rebuild them.
  3. **Learn from the best teams:** turn what works into templates.
- **One metric:** number of agents in production with real weekly users. It captures adoption by builders and value to end users; sign-ups or API calls alone can be vanity.
- **Guardrails:** incidents, cost per task, time from idea to first agent.

**Close:** "Measure agents that matter, not agents created."

*My proof: the shared AI repo I built that 25+ PMs adopted was a small version of this: make the right way the easy way.*
