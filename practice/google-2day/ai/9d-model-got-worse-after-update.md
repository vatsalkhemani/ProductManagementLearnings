# Developers say the model got worse after an update. What do you do?

**Say first:** "First prove it with data, because 'worse' is often a few loud examples. Then find which tasks got worse, protect the developers affected, and close the gap in evals so it can't happen silently again."

1. **Reproduce:** collect the examples, run them on the old and new versions side by side.
2. **Size it:** check our eval sets and production signals (error rates, retries, thumbs down, developers pinning the old version) by task type.
3. **Find the pattern:** which tasks regressed: formatting, following instructions, a language, long inputs? Often a model improves on average and gets worse on a slice.
4. **Protect developers now:** let them pin the previous version, and communicate clearly what changed and the timeline.
5. **Fix and prevent:** add the failing cases to the regression suite so every future release is checked against them, and give developers a way to run their own evals before upgrading.

**Close:** "A platform's promise is that your app doesn't break when we improve. Version pinning plus regression evals keeps that promise."
