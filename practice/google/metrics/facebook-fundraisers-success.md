# How would you measure success for Facebook Fundraisers?

## The answer in one breath

Facebook Fundraisers turns a person's network into donors for a cause they care about, and Meta takes no platform fee on donations to nonprofits, so success isn't revenue, it's people helping causes through their friends, plus the trust and stored payment details that come with it. My north star is **monthly unique donors**, not dollars raised, because a dollar total is driven by a few viral campaigns and big gifts and hides whether giving on Facebook is actually spreading. I'd move it through three inputs: fundraisers started at the right moments (birthdays, causes), the rate at which a friend who sees one gives, and fundraisers that reach their goal. The bold angle: the most valuable thing Facebook could own is the second gift, because nonprofits lose most first-time donors within a year.

---

## 1. Clarifying Questions

- **Which fundraisers?** Facebook has fundraisers for nonprofits (including the birthday fundraiser prompt) and personal fundraisers for an individual's cause in some markets. I'll focus on nonprofit fundraisers in the US, and treat personal ones as a segment with extra fraud risk.
- **Who am I measuring for?** The Fundraisers product team, inside Meta's social impact and payments orbit.
- **Stage?** Mature. It's been around since 2015, birthday fundraisers since 2017, and Meta said in 2020 that more than $5B had been raised on its platforms. So I care about health and efficiency more than raw growth.
- **Does "donations" include the Donate button on Pages and in Instagram?** I'll include donations through Facebook fundraisers and Donate buttons on Facebook, and leave Instagram as a separate line.

---

## 2. Goal

**Company goal:** Meta's mission is to give people the power to build community and bring the world closer together. It earns through ads, and ads depend on people coming back and trusting the platform.

**Product goal:** **help more people support causes through the people they know, and make that giving feel trustworthy.** Fundraisers contribute to Meta in three indirect ways: they create meaningful interactions between friends (a birthday fundraiser is a reason to reach out), they store payment details in Meta Pay, which makes every later purchase in Shops or checkout easier, and they build goodwill with nonprofits and regulators that a platform under scrutiny needs.

---

## 3. North Star: Monthly Unique Donors

**Definition:** distinct people who completed at least one settled donation (not a pledge, not a refunded one) through a Facebook fundraiser or Donate button in the calendar month.

**Why this over the obvious candidates:**

| Candidate | Why not |
|---|---|
| Total dollars raised | Dominated by a handful of viral campaigns, disasters and large gifts. It can rise while fewer people give. Great to report, bad to steer by. |
| Fundraisers created | Supply vanity. A birthday fundraiser with $0 raised is a cost (a feed post nobody acted on), not a success. |
| Average donation size | Can go up because small donors left. |
| **Monthly unique donors** | **Counts breadth of participation, which is the social value. Robust to whales. Each new donor also creates a Meta Pay credential. Teams can move it.** |

I'd always report **dollars raised** next to it as the companion output, because nonprofits care about the money, and a donor count that rises while dollars collapse would mean something is wrong.

---

## 4. Segments That Change How I Read the Number

| Segment | Why it matters |
|---|---|
| Birthday fundraisers vs cause-driven ones | Birthdays are steady and seasonal by calendar, cause fundraisers spike with news. Mixing them hides trends. |
| Nonprofit vs personal fundraisers | Personal fundraisers carry more fraud and payout risk, and different trust signals. |
| First-time vs repeat donors | First-time donors are growth, repeat donors are health. |
| Large vs small nonprofits | A few national charities can swamp the totals. Small local nonprofits are where Facebook's reach adds the most. |
| Creator network size | A fundraiser by someone with 2,000 friends and one with 150 friends should have different expectations. |

---

## 5. Inputs (The Three Levers Teams Actually Move)

**Monthly unique donors = fundraisers that reach people × friends who see them × share who give**, so the inputs follow that chain.

| Input | Formula | Lever |
|---|---|---|
| **1. Start rate at key moments** | Fundraisers started / Eligible prompts shown (birthday prompt about two weeks before a birthday, cause moments like a disaster or Giving Tuesday) | Better prompts, cause suggestions that match the user's interests, pre-filled goals. |
| **2. View to donate conversion** | Unique donors / Unique viewers of fundraiser posts | Story quality, the creator's own first gift, social proof ("4 friends donated"), one-tap Meta Pay checkout. |
| **3. Goal attainment rate** | Fundraisers that reach 100% of goal / Fundraisers that ended | Sensible default goals (a $200 goal that hits feels better than a $1,000 one that stalls), updates and reminders from the creator, matching. |

Each is a different lever owned by a different part of the team (prompting, conversion, and fundraiser lifecycle), and each flows into the north star.

---

## 6. Guardrails

| Guardrail | Formula | Why |
|---|---|---|
| Fraud and scam rate | Fundraisers removed for fraud or impersonation / Fundraisers created, plus donor reports per 1,000 donations | One fake disaster fundraiser in the news costs more trust than a year of growth. |
| Refunds and chargebacks | Refunded or charged-back donations / Donations | Signals fraud, regret, or confusing checkout. |
| Feed fatigue | Hides, "see less" and unfollows on fundraiser posts / Fundraiser post impressions | Fundraiser prompts are asks of your friends. Too many and people tune out the feed, which is Meta's core product. |
| Nonprofit payout time | Median days from donation to funds received by the nonprofit | Nonprofits trust the channel only if the money arrives reliably. |
| Creator regret | Creators who end a fundraiser early or delete the post / Fundraisers created | A fundraiser that embarrasses the creator ("nobody gave") hurts their willingness to ask again. |

---

## 7. What I'd Watch in Week One

1. **Definitions.** Is a "donation" counted at pledge, at charge, or at settlement? Are refunds netted out? Are Instagram and Facebook double-counting a donor who gave on both?
2. **Concentration.** What share of dollars comes from the top 1% of fundraisers? If it's huge, dollars-raised dashboards are telling a story about a few campaigns, not the product.
3. **The calendar.** Today is early November 2026. Giving Tuesday is December 1, and a large share of US giving lands in December. I'd set baselines now, against last year's same weeks, so nobody celebrates a seasonal spike as a product win.
4. **Birthday prompt health.** Acceptance rate of the birthday fundraiser prompt over the last two years. If it's sliding, the format is fatiguing, and that's the biggest volume lever.
5. **Fraud queue.** How long a reported fundraiser stays live, and how many disaster-related fundraisers get created in the 48 hours after a major event.

---

## 8. Bold Angle: Own the Second Gift

The quiet crisis in charity is retention. The Fundraising Effectiveness Project has reported for years that only about 1 in 5 first-time donors gives again the next year. Facebook is unusually good at the first gift (a friend asks, you give $25 in one tap) and does almost nothing to turn that into a relationship with the cause.

So I'd add a fourth input once the basics are healthy: **12-month repeat donor rate** = donors who give again to the same cause, or the same kind of cause, within 12 months / first-time donors. Product ideas behind it: an impact update from the nonprofit 60 days later ("your $25 funded two weeks of meals"), a one-tap "give again on my birthday" for donors, and a way for the friend who started the fundraiser to say thank you publicly. If Facebook can double second gifts, it becomes the most valuable donor acquisition channel nonprofits have, and that's a moat a dollar total never shows.

---

## 9. Wrap-Up

Facebook Fundraisers helps people support causes through their friends, and Meta takes no fee on nonprofit donations, so success is participation and trust, not revenue. North star: monthly unique donors, with dollars raised reported alongside. Inputs: fundraisers started at key moments, view-to-donate conversion, and goal attainment. Guardrails: fraud, refunds, feed fatigue, and payout time. In week one I'd fix the donation definition, check how concentrated the dollars are, and baseline Giving Tuesday before it arrives. The long-term bet is owning the second gift.

---

## Likely follow-ups

- **"If Meta makes no money, why invest at all?"** Each donor stores payment details in Meta Pay, which lowers friction for every later purchase on Meta's platforms, and friend-to-friend asks are some of the most meaningful interactions in the feed. Plus nonprofit goodwill matters for a company under constant regulatory scrutiny.
- **"Unique donors went up 10% but dollars went down 5%. Good or bad?"** Probably good if it's more small first-time donors, which is breadth plus future second gifts. I'd check whether big donors left (a trust or tax issue) versus small donors joined, by splitting donors into first-time and returning and by gift size.
- **"How would you measure the incremental impact, not just giving that would have happened anyway?"** Holdouts: a random small group never sees the birthday fundraiser prompt. Comparing their giving (on and off Facebook, via nonprofit partner data where available) to the exposed group gives the lift that's actually caused by the product.
