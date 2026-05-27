# Product Sense: Design Netflix for Senior Citizens

*Source: Medium (Agile Insider)*

## Question
Design Netflix for senior citizens.

## Structure
Clarify > Mission/Goal > User Segments > Pain Points > Solutions > Prioritize > Metrics > Risks

---

## Clarify

- **Age group**: Seniors 60+ years old
- **Product goal**: Increase engagement (time spent, sessions, return visits)
- **Disabilities**: Should we address accessibility (low vision, hearing loss)? Yes.
- **Product type**: Modify existing Netflix or build a separate app?
- **Platform**: Mobile, TV, tablet, or all?

I will assume: design for seniors 60+, potentially with disabilities, focus on engagement, modify existing Netflix (not a separate app), platform-flexible but prioritize TV and tablet (larger screens).

**Key assumption**: Senior users possess basic smart device literacy.

---

## Mission and Goal

**Netflix's mission**: Entertain the world.

Seniors are a growing, underserved segment with significant free time. They have substantial disposable income and often pay for family plans. Increasing engagement among seniors strengthens household retention and unlocks a demographic that competitors have not specifically targeted.

---

## User Segments

Three types of senior Netflix users:

| Segment | Description | Engagement Level |
|---|---|---|
| **New joiners** | Recently discovering Netflix, unfamiliar with the interface | Low |
| **Daily watchers** | Regular viewers with established preferences (e.g., Uncle John, 63, loves comedy) | High |
| **Occasional watchers** | Watch infrequently, no habit formed (e.g., Aunt Bella, watches cooking shows sometimes) | Medium |

**Focus: New joiners.** Solving onboarding and discovery for new joiners creates benefits that cascade to other segments. If new users can find content they love quickly, they become daily watchers.

---

## User Journey

Senior starts their day > Feels free, nothing to do > Feels bored, wants to watch something > Opens Netflix > Chooses language > Signs in > Pays > Browses or searches for content > Plays video > Finishes (or doesn't) > Comes back (or doesn't) > Needs to remember which show they were watching > Resumes

---

## Pain Points

1. **Difficult onboarding** -- sign-up flow and profile creation are confusing
2. **Uncertainty about what to watch** -- overwhelmed by the catalog, no clear guidance
3. **Reading difficulty** -- small text, low-contrast UI, hard to read titles and descriptions
4. **Poor retention memory** -- forget which episode they were on, what happened last
5. **Forget to come back** -- no reminder to continue a series
6. **Confusion after finishing a show** -- "now what?" with no guided next step
7. **Boredom while watching** -- passive experience, no social element

**MVP focus: Problems 2, 3, 4, and 5.** These are the core engagement blockers. Problem 2 prevents content discovery. Problem 3 is an accessibility barrier. Problems 4 and 5 break the return habit.

---

## Solutions

| Problem | Solution | Priority |
|---|---|---|
| **What to watch** | AI-driven recommendations tuned for senior preferences; genre-based browsing with large visual tiles; "Because your friends watched" social recs | Must Have |
| **Reading difficulty** | Larger fonts throughout UI; audio descriptions on all content; voice control for navigation ("Play my show"); high-contrast mode | Must Have |
| **Episode memory** | Enhanced "Continue Watching" with visual recaps ("Last time: Sarah discovered the letter"); episode summary cards before each episode | Must Have |
| **Forgetting to come back** | Gentle push notifications ("Ready to continue The Crown? You left off at Season 3, Episode 4"); scheduled viewing reminders | Must Have |
| **Post-show confusion** | "What to watch next" flow after finishing a series, curated by genre similarity and viewing history | Nice to Have |
| **Passive experience** | Watch-together feature for remote family viewing; reaction sharing | Nice to Have |

---

## Platform Decision

**Modify existing Netflix** rather than building a separate app.

**Pros**: Lower development cost, no separate user acquisition needed, seniors benefit from family helping them navigate an app they already know

**Cons**: Risk of cluttering the interface for existing users; need careful feature-flagging by user profile

**Approach**: Senior-friendly features activated via an "Accessibility" profile setting, similar to how Netflix already has kids profiles.

---

## Success Metrics

**Activation**:
- Total downloads/signups from 60+ demographic
- Onboarding completion rate for senior profiles

**Engagement** (North Star area):
- % of seniors using accessibility features (text size, voice control)
- Content discovery method (recommendations vs. search) -- recs winning = good
- % of users viewing episode recaps before resuming
- Return rate after push notifications
- Average session duration
- Sessions per user per week

**Retention and Revenue**:
- D7/D30 retention for 60+ users
- Revenue per senior user (ARPU)

**Guardrails**:
- Screen time health: if a user watches more than 2 hours continuously, prompt a rest notification ("Time to take a break -- we will save your spot!")
- Notification opt-out rate (do not over-notify)
- Accessibility feature adoption rate (if low, the features are not discoverable enough)

---

## Ethical Consideration

Seniors are vulnerable to excessive screen time. Unlike younger demographics, continuous watching can have more pronounced health effects. Build in responsible viewing nudges -- not just to protect users, but because it builds trust and long-term engagement (users who take breaks come back more consistently than users who binge and burn out).
