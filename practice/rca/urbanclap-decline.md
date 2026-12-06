# UrbanClap: 8% Decline in Bookings

UrbanClap (now Urban Company) bookings have declined 8% over the past month. I need to diagnose the root cause.

---

## 1. Decompose the Metric

Bookings can be broken down two ways:

**By funnel:**
- Bookings = Sessions x Booking Rate
- Booking Rate = Browse-to-Service-Page Rate x Schedule Rate x Confirm Rate x Payment Success Rate

**By user type:**
- Bookings = New User Bookings + Repeat User Bookings

I would pull both splits immediately. If the decline is concentrated in new users, this is an acquisition or activation problem. If it is repeat users, it is a retention or experience problem.

**What the data shows:** The 8% decline is almost entirely in repeat user bookings. New user bookings are flat. Repeat booking frequency dropped from 1.8x/month to 1.5x/month. This tells me something changed in the experience for existing users, not in top-of-funnel acquisition.

**By geography:** The decline is concentrated in the top 5 metro cities (Delhi NCR, Mumbai, Bangalore, Hyderabad, Chennai). Tier 2 cities are unaffected.

---

## 2. Sanity Check the Data

Before investigating further, I need to confirm the signal is real.

- **Is the data accurate?** Any recent changes to the analytics pipeline, tracking SDK, or event definitions? No -- the tracking has been stable for 6+ months.
- **Sudden or gradual?** Gradual decline over 4 weeks, not a cliff. This points to a systemic issue, not a one-time bug or outage.
- **Platform-specific?** The decline is consistent across Android and iOS, so this is not a platform bug.
- **Statistically significant?** 8% on UrbanClap's volume in top metros is well beyond noise. This is real.
- **Seasonal?** Checking the same period last year -- no comparable dip. Not a seasonal pattern.

The signal is confirmed: a real, gradual, metro-concentrated decline in repeat user bookings.

---

## 3. External Factors

- **Competitor activity:** Housejoy and other local players have not launched major promotions in these cities during this period. No unusual spike in competitor app downloads or social media buzz.
- **Macro/regulation:** No new labor regulations, licensing requirements, or gig economy laws that would affect supply.
- **Seasonal demand:** No major holidays or monsoon onset in this window that would reduce home services demand.
- **Economic conditions:** No significant macro shift in consumer spending in these metros.

External factors do not explain this. The cause is likely internal.

---

## 4. Internal Factors

- **Recent releases:** The team shipped a payment gateway migration 5 weeks ago -- switching from the legacy Razorpay integration to a new Juspay-based checkout. This went live for all users in the top 5 metros first (phased rollout by city tier). Tier 2 cities have not been migrated yet.

This timing and geography match the decline perfectly.

- **Funnel analysis:** Pulling the conversion funnel for repeat users in affected metros:
  - Browse-to-Service-Page: unchanged
  - Service-Page-to-Schedule: unchanged
  - Schedule-to-Confirm: unchanged
  - **Confirm-to-Payment-Success: dropped from 92% to 78%**

The dropoff is at the payment step. Users are reaching checkout but failing to complete payment.

- **Payment failure breakdown:**
  - UPI success rate dropped from 95% to 82% (UPI is ~60% of transactions in these metros)
  - Card payments are unchanged
  - Net banking is unchanged
  - The new gateway has a different UPI intent flow that redirects users to their UPI app differently -- some users on older UPI app versions are seeing timeout errors

- **Other metrics:** Customer support tickets related to "payment failed" are up 3x in the same period. NPS for the checkout experience dropped 12 points.

- **User behavior:** Repeat users who hit a payment failure are not retrying. They are abandoning the session. Some are rebooking 2-3 days later (suggesting they still want the service but the friction broke the habit loop).

---

## 5. Synthesize

**Most likely root cause:** The Juspay payment gateway migration introduced a UPI intent flow that is incompatible with older versions of popular UPI apps (Google Pay, PhonePe, Paytm). This causes timeout errors for a significant chunk of UPI transactions, dropping payment success rate from 92% to 78%. Since UPI is the dominant payment method in top metros and the migration only rolled out there, the decline is geographically concentrated and affects repeat users (who have established payment habits and are more likely to use saved UPI as their default method).

**Why this over alternatives:**
- Geography match: The decline maps exactly to cities where the new gateway went live. Tier 2 cities (still on old gateway) are unaffected.
- Timing match: The decline started within a week of the gateway migration.
- Funnel match: Every step before payment is healthy. The dropoff is specifically at payment completion.
- External factors are ruled out -- no competitor, seasonal, or regulatory explanation fits this pattern.

**Data needed to fully confirm:**
- UPI app version distribution of users experiencing failures vs. successes
- Juspay's own error logs showing timeout rates by UPI app version
- A/B comparison of payment success rates between old gateway (Tier 2) and new gateway (Top 5) for the same time period

---

## 6. Fix and Prevent

**Immediate fix (this week):**
- Roll back the UPI intent flow to the legacy Razorpay UPI flow for affected metros while the Juspay integration is fixed. This should restore payment success rates immediately.
- If full rollback is not feasible, add a fallback: if UPI intent fails, automatically offer UPI collect (where the user enters their UPI ID manually). This bypasses the app version issue.

**Investigation (next 2 weeks):**
- Work with Juspay to identify the exact UPI app versions causing timeouts and ship a compatible intent flow.
- Audit the migration testing process -- this should have been caught in staged rollout with payment success rate as a gating metric.

**Monitoring:**
- Set up real-time alerts on payment success rate by gateway, by payment method, by city. A 2%+ drop should trigger an automatic page to the payments team.
- Add payment method fallback success tracking -- how often does the fallback path recover a failed transaction?

**Prevention:**
- For any future payment gateway migration, gate city-tier rollout on payment success rate parity (new gateway must match old gateway within 1% for 7 days before expanding).
- Require UPI intent testing across the top 5 UPI app versions (covering 95%+ of users) as part of the QA checklist before any payment flow ships.

---

**Key takeaways:**
- Always validate the data source first before diving into product investigation
- New vs repeat user split is critical -- it tells you if this is a growth problem or a retention problem
- Geography segmentation matters especially for marketplace businesses with city-level dynamics and phased rollouts
- Payment success rate should be a top-line monitored metric for any transactional marketplace, not buried in funnel dashboards
