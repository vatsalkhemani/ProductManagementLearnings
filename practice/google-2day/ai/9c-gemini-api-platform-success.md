# You're PM for a model API platform (like the Gemini API). How do you grow it and measure success?

*Likely for an AI Core or platform team: the customers are developers and internal teams, not end users.*

**Say first:** "A model platform wins when developers get to a working product fast, ship it, and keep scaling on it. So I'd measure apps in production, not sign-ups."

- **Customers:** solo developers and startups (speed, free tier, docs), enterprises (security, reliability, cost), internal Google teams (models inside products).
- **Funnel:** sign up, first successful call, working prototype, production app, scaling usage.
- **North star:** weekly active production apps (apps with real end-user traffic), with spend or tokens per app as the depth signal.
- **Inputs:** time to first successful call, prototype-to-production rate, retention of developers after 30 days.
- **Quality and trust:** latency, error rate, uptime, cost per task, and regressions after model updates.
- **Growth levers:** a generous free tier, great docs and examples, an easy path from AI Studio to production, the right model for each job (fast and cheap vs most capable), and clear pricing.
- **Guardrails:** safety incidents and abuse, cost per token served.

**Close:** "Developers don't stay for the best benchmark. They stay for the platform where their app keeps working and gets cheaper."
