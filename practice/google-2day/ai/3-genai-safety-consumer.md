# How do you approach GenAI safety in consumer products?

**Say first:** "I treat safety as product quality, not a legal review at the end: decide what can go wrong, design against it, test it before launch, and watch it after."

1. **Map the harms for this product:** made-up facts, harmful content, privacy leaks, misuse, and harm to vulnerable users like teens.
2. **Design guardrails at three points:** before (block risky requests, limit what data the AI can see), during (safety filters), after (check answers are grounded, label AI content).
3. **Eval before launch:** red-team the product, measure against a safety set, block launch on serious failures.
4. **Launch small, monitor:** staged rollout, user reporting, fast rollback.
5. **Keep humans in the loop where it's high stakes:** suggest before acting.

**My example:** on Partner AI, leaders wanted to use internal documents to ship two months faster. They held pricing details that could leak to partners, so I pushed back, we used only partner-facing documents, and built that set in two weeks. 35% of tickets answered by AI, zero incidents.

**Close:** "The safest launch is the one where safety was a feature from day one."
