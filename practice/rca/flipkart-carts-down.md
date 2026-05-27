# Flipkart: 15% Drop in Carts

Flipkart sees a 15% decline in carts. What is going on?

First, I want to clarify what "carts" means here. Carts down could mean fewer items added OR fewer cart sessions -- these are very different problems. I will assume we are talking about fewer add-to-cart actions across the platform.

---

## 1. Decompose the Metric

Carts = Browse sessions x Add-to-cart rate.

So either fewer people are browsing, or people who browse are not adding items to their carts. I would pull both numbers to narrow the search.

If browse sessions are stable but add-to-cart rate dropped, the problem is in the cart action itself -- something is preventing or discouraging users from hitting that button. If browse sessions dropped, the problem is upstream (fewer people coming to the app at all), and carts are just a downstream casualty.

I can also cut by: platform (iOS, Android, web), user type (new vs returning), geography, and category. Any of these might isolate the drop.

---

## 2. Sanity Check the Data

Before diagnosing, I want to make sure the signal is real.

- **Sudden or gradual?** A 15% drop overnight points to a deployment or outage. A slow decline over weeks suggests something behavioral or competitive.
- **Statistically significant?** Is 15% within normal variance for this metric, or is it clearly outside the band?
- **Measurement changes?** Did we change how we track add-to-cart events? A logging or analytics change could create a phantom drop.
- **Time range?** Is this week-over-week, month-over-month? Does it coincide with a known event (sale ending, holiday)?

Let's say the data confirms: this is a real, sudden drop that started 3 days ago. That immediately makes me suspect a deployment.

---

## 3. External Factors

- **Seasonality:** Did a major sale (Big Billion Days, Republic Day sale) just end? Post-sale periods always see cart declines as pent-up demand was already served.
- **Competitors:** Did Amazon, Meesho, or JioMart launch a competing sale or promo that is pulling traffic?
- **Macro events:** Any regulatory changes (import duties on electronics, for example) or economic shifts affecting consumer spending?
- **Partner outages:** Payment gateway issues or logistics partner problems that might discourage purchases?

In this case, none of these explain a sudden 15% drop concentrated in the last 3 days.

---

## 4. Internal Factors

This is where I dig in.

- **Recent releases:** Were there any app updates or backend deployments in the last few days? This is the first thing I ask -- always check the deployment log immediately.
- **Platform segmentation:** When I cut by platform, the drop is concentrated entirely on Android. iOS and web are flat. That is a huge signal.
- **Version segmentation:** Specifically, users on the latest Android app version (pushed 3 days ago) show zero add-to-cart completions. Older Android versions are fine.
- **UX funnel:** The new Android version changed the checkout flow UX. Users can browse, search, view products -- but the add-to-cart button tap does not register. The action is broken.
- **Other metrics:** Search volume on Android is normal. Page views are normal. The drop is isolated to the cart action itself.

---

## 5. Synthesize

**Most likely root cause:** The latest Android app update broke the add-to-cart functionality. Users on the new version literally cannot add items to their carts.

**Why this over alternatives:**
- The timing matches perfectly -- drop started the day the update rolled out
- The drop is entirely on Android, entirely on the new version
- Other Android metrics (search, browse) are unaffected, so it is not a traffic issue
- No external factors explain a platform-specific, version-specific drop
- The UX change to checkout flow is the direct code change that introduced the bug

**To confirm:** Pull add-to-cart completion rates segmented by app version. Compare the new version vs previous version on Android. If new version shows near-zero completions while old version is normal, the case is closed.

---

## 6. Fix and Prevent

**This week (immediate):**
- Roll back the Android update or push a hotfix that reverts the checkout flow change
- If rollback is not instant, consider a server-side feature flag to disable the broken flow for new-version users
- Communicate with customer support -- they are probably getting tickets already

**This sprint (investigation):**
- Post-mortem on how this shipped: was there no QA on the add-to-cart flow? Was it tested on the new build?
- Review the testing checklist for Android releases -- add-to-cart is a P0 flow and should have been caught

**Ongoing (monitoring and prevention):**
- Add automated end-to-end tests for critical user flows: search > browse > add-to-cart > checkout. These run on every build before release
- Set up real-time alerts on add-to-cart rate by platform and app version. A sudden drop on a single version should trigger an alert within hours, not days
- Implement staged rollouts (5% > 25% > 100%) for Android updates so a broken build does not hit the entire user base at once
