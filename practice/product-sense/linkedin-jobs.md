# How would you improve LinkedIn Jobs?

## 1. Clarifying Questions

- **Which side of the marketplace?** Job seekers or recruiters/employers? I will focus on the job seeker experience -- that is where the most user-facing friction lives.
- **Which part of the job seeker journey?** Search, application, or post-application? I want to look at the full journey end-to-end and identify the biggest drop-off.
- **Geography?** Global, but I will anchor on mature markets (US, India, UK) where LinkedIn has strong adoption and the competitive landscape is most intense.
- **Platform?** Both mobile and web. Mobile is where browsing and notifications happen; web is where deeper research and applications happen.
- **Timeline?** Near-term improvements (0-6 months), not a new product line.

---

## 2. Mission and Goal

LinkedIn's mission is to connect the world's professionals to make them more productive and successful. LinkedIn Jobs sits at the heart of that -- it is the bridge between "I want a new opportunity" and "I got one."

**Goal:** Increase application-to-interview conversion rate. LinkedIn already dominates top-of-funnel (job discovery). The bigger unlock is making applications actually lead somewhere, not just disappear into a black hole.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---------|-------------|----------------|
| Passive browsers | Employed, casually open, checking what is out there | Low urgency -- they browse but rarely convert. Hard to move the needle. |
| **Active job seekers** | **Actively applying, 10-30 applications out, waiting to hear back** | **Chosen: highest intent, most pain, largest volume. They are already doing the work -- the product is failing them downstream.** |
| Career changers | Switching industries, need to reposition | Niche segment, different problem (skills translation), smaller base. |
| New graduates | First job, limited experience | Important but seasonal. Lower year-round impact. |

**Why active job seekers win:** They are LinkedIn Jobs' core users and the ones most frustrated. They apply in volume, hear nothing back, and eventually churn to other platforms or direct outreach. Improving their experience has the highest immediate ROI on engagement and platform trust.

---

## 4. Pain Points

Walking through the active job seeker journey:

| Journey Stage | Pain Point |
|---|---|
| **Search** | Irrelevant recommendations -- "Recommended for you" includes jobs that do not match skills, seniority, or preferences. No way to permanently filter out companies. |
| **Evaluate** | Hard to assess real fit. Job descriptions are vague, salary is often hidden, and there is no way to gauge company responsiveness. |
| **Apply** | Easy Apply is too easy -- low friction means high volume means recruiter fatigue means lower response rates for everyone. No way to stand out. |
| **Wait** | The black hole. Applied, heard nothing. No status updates, no timeline, no way to follow up. This is the most demoralizing stage. |
| **Network** | Know someone at the company but no structured way to ask for a referral without it being socially awkward. Have to craft an individual DM every time. |

---

## 5. Prioritize Pain Points

The **Network** and **Wait** pain points are the highest leverage.

**Network (referral difficulty)** is where LinkedIn has a unique structural advantage. No other job platform has the professional social graph. Referrals are the #1 way people get hired, but LinkedIn makes it surprisingly hard to activate your network for a specific job. Fixing this unlocks LinkedIn's deepest moat.

**Wait (the black hole)** is what kills trust. If users feel like applications go nowhere, they disengage. But this is harder to solve because it depends on employer behavior.

I will lead with the referral problem -- it is the one only LinkedIn can solve.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Referral Request System** | When viewing a job, see which connections work at that company. One-click "Request Referral" sends a structured message (not an awkward DM): "Vatsal applied for PM at Stripe. He highlighted these 3 fit reasons. Would you refer him?" Tracks status: requested, referred, pending, no response. | Social awkwardness if poorly designed. Connection spam risk. Need opt-in from referrers. |
| 2 | **Ask-a-Recruiter** | After applying, option to send a short, template-based message to the recruiter: "I applied for X role. Here is why I am a fit in 2 sentences." Recruiter opts in/out. Not free-form to prevent spam. | Low recruiter adoption if not incentivized. Could increase recruiter noise. |
| 3 | **Mute Companies** | Permanently hide all listings from specific companies. "I would never work at X -- stop showing me their jobs." Simple toggle on any listing or company page. | Minimal downside. Might slightly reduce ad inventory if muted companies are advertisers. |
| 4 | **Match Confidence Score** | Show a score on each listing: "You are an 85% match based on skills, experience, and preferences." Helps seekers prioritize applications instead of spray-and-pray. | Score accuracy is critical -- bad scores erode trust fast. Needs calibration against actual interview rates. |

---

## 7. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Referral Request System (winner)** -- leverages existing social graph data, structured messaging is buildable, directly drives interview conversions | Match Confidence Score -- requires ML calibration, data validation against outcomes |
| **Low Impact** | Mute Companies -- high satisfaction, low strategic value | Ask-a-Recruiter -- depends entirely on recruiter opt-in, which is uncertain |

**Picking the Referral Request System.** It directly addresses the highest-leverage pain point (network activation) and is something only LinkedIn can build because of the professional social graph. It benefits all sides: job seekers get referrals, referrers get referral bonuses, companies get better-qualified candidates through trusted channels. This is LinkedIn's moat turned into a feature.

---

## 8. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Referral-to-interview conversion (North Star)** | Applications with a completed referral that reach interview stage / Total applications with a completed referral | Whether referrals actually translate to better outcomes |
| Referral request rate | Referral requests sent / Job views by users with connections at the company | Feature adoption -- are seekers using it? |
| Referral completion rate | Referrals completed by connections / Referral requests sent | Whether the social mechanic works -- are connections willing to refer? |
| Application-to-interview rate (overall) | Applications reaching interview / Total applications (compare referred vs non-referred) | Whether the feature lifts the broader goal |
| **Guardrail: Connection spam rate** | Connections who block/mute referral requests / Total referral requests received | Ensure the feature does not degrade the social graph or annoy connections |
| **Guardrail: Recruiter satisfaction** | Recruiter NPS or satisfaction score (survey) pre vs post launch | Ensure referred candidates are actually higher quality, not just higher volume |

---

## 9. Risks and Launch Approach

**Risks:**
- **Social awkwardness and spam.** If poorly designed, referral requests become the new "can you endorse me?" -- annoying and low-value. Mitigation: limit requests per user per week, require the seeker to write a brief fit statement, let connections set availability ("open to referral requests" toggle).
- **Employer/recruiter pushback.** Companies may not want to formalize referral channels outside their own ATS. Mitigation: position this as a signal booster, not a replacement for internal referral programs. Referred candidates still go through normal application flow.
- **Low referral completion.** Connections may ignore requests. Mitigation: show referrers the impact ("3 of your referrals got interviews this quarter"), gamify lightly with a referral badge, and surface referral bonuses when the company offers them.

**Launch approach:**
- Beta with 5,000 active job seekers in the US, limited to roles at companies where they have 2+ connections
- A/B test: seekers with referral request feature vs control group (standard apply flow)
- Run 8 weeks to capture full application-to-interview cycle
- Ship broadly if referral-to-interview conversion is meaningfully higher than baseline, and connection spam rate stays below 5%

---

## Wrap-Up

Goal: improve LinkedIn Jobs for active job seekers by increasing application-to-interview conversion. Core insight: LinkedIn has the professional social graph but does not make it easy to activate for job searching. The Referral Request System turns LinkedIn's deepest moat into a concrete feature -- structured, low-friction referral requests that benefit seekers, referrers, and employers. North Star metric: referral-to-interview conversion rate. Launch via A/B test with US beta users.

Future iterations worth exploring: Match Confidence Score (helps seekers prioritize which jobs to apply to) and Application Status Tracker (reduces the black hole anxiety). Both layer well on top of the referral system.
