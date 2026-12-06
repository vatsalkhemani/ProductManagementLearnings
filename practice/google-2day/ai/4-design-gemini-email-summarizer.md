# Design a Gemini email summarizer.

**Say first:** "Gmail already summarizes single threads, so I'd design for the person a thread summary fails worst: someone back from a week away who doesn't need what was *said* in 600 emails, but what the *state* is."

- **Pick user:** the returning traveler (Workspace first: that's where a missed email costs most, and where Gemini fights Copilot in Outlook).
- **Pick: Welcome Back.** Triggered by your out-of-office end date, prepared overnight, sorted into three buckets: **Needs you**, **Resolved without you**, **Decided**. Every line cites the email it came from.
- **Can it act?** It can draft replies, never send.
- **Why Google:** it knows your out-of-office dates, Calendar, who's in which thread, and which emails you usually answer.
- **North star:** returns where the person is fully caught up in under 30 minutes.
- **Quality gates:** high recall on "Needs you", and near zero false "resolved" calls.

**The AI risk to name:** the worst failure isn't a clumsy summary, it's telling someone a problem is handled when it isn't. That's why "resolved" needs the strictest bar.

**Close:** "Summarize the state, not the conversation."
