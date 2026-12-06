# RCA: High Acquisition but Low Retention After New Signup Flow

*Source: StellarPeers (Medium)*

## Question
You launched a new signup flow designed to encourage users to complete additional profile information. The A/B test shows that users who added additional profile information increased by 8%. However, 7-day retention decreased by 20%. What happened?

## Structure
Decompose > Sanity Check > External Factors > Internal Factors > Synthesize > Fix/Prevent

---

## Decompose

Two metrics moved in opposite directions:
- **Profile completion**: +8% (good -- the new flow is working as designed)
- **7-day retention**: -20% (bad -- users are not coming back)

Retention is defined as logged-in sessions per week. Signups = completion of all required questions. After signup, users are redirected to the application start page.

The contradiction suggests: the new flow successfully gets more people to fill in profile info, but something about the experience is driving them away before they form a habit.

---

## Sanity Check

Before hypothesizing, confirm:
- Is the retention drop statistically significant? (20% is large, likely yes)
- Is the drop across all user segments or concentrated in a specific group (e.g., mobile vs. desktop, specific demographics)?
- Did anything else change during the test period? (other feature launches, marketing campaign changes, seasonal effects)
- How long has the test been running? (need sufficient time for 7-day retention to stabilize)

---

## Internal Factors (Primary Focus -- This Is an A/B Test)

Since this is a controlled experiment, external factors should be balanced across test and control groups. The issue is almost certainly in the new signup flow itself.

### Hypothesis 1: Question Overload / Fatigue

The signup has 4 required and 10 optional questions. The new flow encourages completing optional questions. Users may be:
- Exhausted by the time they finish -- entering the app with negative sentiment
- Feeling like the signup itself WAS the experience, reducing motivation to explore the actual product

**How to test**: Analyze dropout patterns within the signup flow. Where do users slow down? Is there a specific question where completion rate drops sharply? Compare time-to-complete between test and control groups.

### Hypothesis 2: Privacy Concerns

The additional profile questions may ask for sensitive information (age, phone number, location, social connections). Users who provide this info may feel uncomfortable and choose not to return.

**How to test**: Check which specific questions correlate most with non-retention. Do users who skip sensitive questions retain better? Survey churned users about their experience.

**Fix**: Explain why each piece of data is needed and how it will be used. Apply the principle of progressive disclosure -- collect sensitive info later, after the user has experienced product value.

### Hypothesis 3: Poor Post-Signup Experience

After completing the extended signup, users land on the application start page. If that page does not immediately demonstrate the product's value or give a clear next action, users leave and do not come back.

The new flow may have inadvertently raised expectations ("this app really wants to know about me, it must be personalized") that the post-signup experience fails to meet.

**How to test**: Compare first-session engagement (actions taken, time spent, features used) between test and control. If test users take fewer actions in their first session, the landing experience is the bottleneck.

**Fix**: Redesign the post-signup landing to immediately show personalized value based on the information just collected. "Based on what you told us, here is what we recommend."

### Hypothesis 4: Technical Issues

The new signup flow may have UI bugs or performance issues that frustrate users. Slow loading, broken form controls, confusing navigation.

**How to test**: Check error logs, crash reports, and session recordings for the new flow. Look at completion time distribution -- a long tail suggests technical friction.

**Fix**: Implement visible feedback mechanisms. Add in-flow support options. Fix any identified bugs.

---

## Synthesize

**Most likely root cause**: A combination of Hypotheses 1 and 3. The extended signup creates fatigue, and the post-signup experience fails to convert that investment into immediate value. Users feel like they gave a lot (personal info, time) and got nothing back (generic landing page).

**The 8% increase in profile completion is a vanity win if it comes at the cost of 20% retention.** The signup flow optimized for the wrong metric.

---

## Fix and Prevent

**Quick fix (this week):**
- Reduce optional questions to 3-4 most impactful ones
- A/B test a "progressive profiling" approach: collect 2-3 optional questions after signup, spread across the first week as contextual prompts

**Investigation (this sprint):**
- Deep-dive into which optional questions correlate with retention drop
- User research: interview churned test-group users about their signup experience
- Analyze whether users who completed more optional questions have WORSE retention than those who completed fewer (confirming fatigue hypothesis)

**Monitoring:**
- Track both profile completion AND 7-day retention as coupled metrics -- never optimize one without watching the other
- Set up an alert: if any A/B test shows engagement metric improving while retention drops by more than 5%, flag for review

**Prevention:**
- Establish a policy: any experiment that touches the onboarding funnel must include retention as a guardrail metric, not just funnel completion
- Use composite success metrics for signup experiments (e.g., "profile completion rate x D7 retention") to prevent single-metric optimization traps
