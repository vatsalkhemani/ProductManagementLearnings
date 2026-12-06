# How do you write evals? Give me an example.

**Say first:** "An eval checks whether AI output is good, because AI has no single right answer. I build them in two layers: humans define good, and an AI judge that agrees with the humans scales it. On Record, it held hallucinations under 4%."

**What I do, step by step**
1. **List how it can fail.** For Record: wrong transcript, missed action item, made-up facts, too long.
2. **Write a rubric.** Five things, scored 1 to 5: completeness, accuracy (counted double), relevance, conciseness, and hallucination as a veto (one is enough to block launch).
3. **Build a golden dataset.** 50 to 100 real cases with human-written answers. For Record: consented internal recordings, public talks and podcasts, and clean audio with noise added to test hard conditions.
4. **Humans score first.** A vendor team rated summaries against the rubric. That's the truth.
5. **Calibrate an AI judge.** An LLM scores with the same rubric; trust it only when it agrees with humans 85%+ of the time.
6. **Run on every change** (prompt, model, audio format), read the worst cases, fix the biggest pattern.
7. **Ship only if every gate passes.**

**Example result:** we switched audio from WAV to Opus to make uploads 2.2x faster, and the evals proved accuracy didn't drop.

**Close:** "Humans set the bar, a calibrated judge scales it, and one hallucination blocks the ship."
