# How would you improve (or design) YouTube's recommendation algorithm?

*The number one Google strategy question on aced. It's a product question, not an ML one.*

**Say first:** "The algorithm is really a choice about what to optimize. YouTube moved from clicks, to watch time, to satisfaction. I'd push it further toward long-term value: videos people are glad they watched."

- **How it works, simply:** pick a few hundred candidates from millions (what you watch, what similar people watch, subscriptions), rank them by predicted value, then add rules (variety, freshness, safety).
- **The problem with watch time alone:** it rewards bingeing and clickbait, and creates rabbit holes.
- **Users:** casual viewers, learners, kids and families, creators (who depend on it). **Pick: learners and people who say "YouTube wastes my time".**
- **Ideas:**
  1. **Ask, don't just guess:** quick "was this worth your time?" surveys, used as a ranking signal.
  2. **Intent modes:** "learn", "relax", "catch up", so recommendations fit the moment.
  3. **Moonshot:** you tell Gemini your goal ("I want to learn guitar this month") and it plans your feed.
- **Pick (1) plus (2).**
- **North star:** satisfied watch time (watch time from videos rated worth it). **Guardrails:** total watch time, creator diversity, harmful content reach.

**Close:** "Optimize for the time people are glad they spent, and the watch time follows."
