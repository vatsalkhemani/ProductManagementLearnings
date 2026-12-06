# How would you build any product using GenAI?

## The answer in one breath

I start from a person and a job, not from the model: find a moment where the input is messy and unbounded (language, photos, voice), put AI there, and keep plain software and the human wherever the input is bounded or a mistake is expensive. Then I set the quality bar before building, turn it into evals that gate the launch, and ramp autonomy as the evals and real usage earn it. To make that concrete, I'll walk one product end to end: an assistant for small business owners on Google Maps that keeps their listing accurate and answers customers' questions only from facts the owner has verified. North star: the share of customer questions about a business answered correctly from owner-verified facts.

---

## 1. My general approach, in six steps

1. **Person and job.** Who is stuck, at what moment, and what are they trying to get done?
2. **AI or not.** Use AI where inputs are unbounded and no rules could cover them. Use plain software where rules work. Keep humans where judgment, ownership or high stakes live.
3. **Quality bar first.** Write down what a good output is and what must never happen, before building.
4. **Evals that gate.** Turn the bar into test sets and hard gates. If quality can't be measured, it can't ship.
5. **Ramp autonomy.** Start with suggestions the human approves, and move toward acting alone only where the track record earns it.
6. **Learn in production.** Sample real outputs, add every failure to the test set, and let the worst failures set the roadmap.

Now the concrete walk-through.

---

## 2. Clarifying Questions

- **Who's building it?** Google, inside Google Business Profile and Maps. Businesses already manage their listing there for free.
- **Which businesses?** Independent local businesses in the US first, with restaurants as the starting category. There are more than 36 million small businesses in the US (SBA, 2025), and restaurants are among the most searched on Maps.
- **Goal?** Accurate, up-to-date local information for the 2B+ people who use Maps, and a reason for owners to keep their listing alive. Not direct revenue at first.
- **Constraint?** Owners have almost no time. Anything that needs a weekly hour of setup will fail.

---

## 3. Mission and why Google

Google's mission is to organize the world's information and make it useful, and local information is some of the most-used and most-stale information Google has. Hours, menus, prices and amenities change all the time, and owners rarely update them.

**Why Google in particular:** AI Mode (over 1B monthly users) and AI Overviews now answer local questions directly ("is this place open late, do they have vegan options"). When those answers are wrong, a customer drives to a closed door and blames both Google and the business. Google has the listing, the owner relationship, customer photos and reviews, and Gemini. Nobody else has all four.

---

## 4. Segments

| Segment | Description | Prioritization |
|---|---|---|
| **Owner-operated restaurants** | Owner cooks, manages and does the books. Customers ask a lot of questions (hours, diet, parking). Info changes often. | **Chosen. Highest question volume, most stale info, and owners with the least time.** |
| Service businesses (plumbers, salons) | Fewer questions, more booking and pricing | Strong second; needs booking flows first |
| Multi-location chains | Have marketing staff and tools already | Least underserved |
| Brand-new businesses | No reviews or history yet | Small, and nothing to learn from yet |

---

## 5. Persona

**Rosa, 46, owns a taqueria in San Antonio.** She opens at 7 a.m., works the line through lunch, and does inventory at night. Her listing still shows the Sunday hours from before she cut them last spring. On a Sunday evening, an AI answer told a family the restaurant was open until 10. They arrived to a dark window and left a one-star review: "Google said open, they weren't, rude." Rosa sees it at 11 p.m. on her phone, furious, because it wasn't her fault and it now sits at the top of her listing.

The emotional need is **control over how her business is described.** She doesn't want to become a marketer. She wants what Google says about her to be true, without it costing her evenings.

---

## 6. Pain points by journey stage

| Stage | What breaks |
|---|---|
| **Keeping info current** | Hours, menu, prices change; updating the listing is a chore she forgets |
| **Customer questions** | The same questions every day ("gluten-free?", "parking?", "big groups?") go unanswered on Maps or get guessed by AI |
| **Reviews** | Dozens unanswered; negative ones sting and she doesn't know what to say |
| **Fixing mistakes** | When Google shows something wrong, she doesn't know where it came from or how to fix it |

**Priority: Customer questions, rooted in stale info.** That's where AI answers are already talking about her business, and where being wrong costs her customers. Reviews matter, but a lot of bad reviews start with wrong information.

---

## 7. Solutions

| # | Solution | How it works | Watch out for |
|---|---|---|---|
| 1 | **Verified fact sheet that powers every answer** | Gemini drafts a fact sheet for the business from what Google already has (listing, menu photos, website, reviews), and Rosa confirms it in a two-minute swipe flow: true, false, or fix. When customers ask questions in Maps or AI Mode, Gemini answers only from verified facts, says "the owner hasn't said" when a fact is missing, and sends Rosa the unanswered question; her one-word reply becomes a new fact. | Owners who never verify. Start with the 10 facts customers ask about most. |
| 2 | **Review replies in her voice** | Gemini drafts a reply to every review, learning her voice from the replies she edits. Rosa approves with one tap. For the Sunday-hours review, it drafts a calm reply and flags that the hours on file are wrong. | Generic, robotic replies. Owners must always approve negative ones. |
| 3 | **Wild card: walk the shop** | Rosa opens Gemini Live and walks her restaurant for 60 seconds. Gemini sees the menu board, the hours sign on the door, the "cash only" note, the wheelchair ramp, the high chairs, and builds her fact sheet from what it sees and hears. Then it keeps it fresh from the outside: when a customer uploads a menu photo to Maps showing the burrito at $11.50 and the listing says $10, Gemini asks Rosa, "A customer photo from Tuesday shows a new price. Update?" | Misreading photos. Every extracted fact still goes through her one-tap confirm. |

---

## 8. Prioritize and pick

| | Lower complexity | Higher complexity |
|---|---|---|
| **High impact** | Review replies in her voice | **Verified fact sheet plus answers (pick)** |
| **Lower impact** | | Wild card: walk the shop |

**My pick: the verified fact sheet that powers customer answers.** It fixes the root cause of Rosa's worst night, it improves the answers 2B Maps users get, and it gives Google something it doesn't have today: owner-confirmed truth to ground AI answers about local places. Review replies ship as the second feature, because they're the habit that brings Rosa back weekly.

**What I'd ship first from the wild card:** the photo freshness check. Customers already upload menu and storefront photos to Maps; using them to ask owners "is this still true?" is cheap and keeps the fact sheet from going stale.

---

## 9. Where AI goes, and where it doesn't

| Part of the product | AI? | Why |
|---|---|---|
| Drafting the fact sheet from photos, website, reviews | **Yes** | Messy, unstructured input; Gemini reads images and text |
| Understanding customer questions | **Yes** | Endless phrasings of "can I bring my dog" |
| Answering from verified facts | **Yes, grounded only** | Language is AI's job; facts come from the sheet, never from the model's memory |
| Storing hours, prices, facts | **No, plain database** | Bounded data; it must be exact |
| Allergy and safety answers | **No definitive answer** | Says what the owner stated and tells the customer to confirm with the restaurant. A wrong "nut-free" can hurt someone. |
| Posting replies to negative reviews | **No, owner approves** | Her reputation and her voice are hers |
| Changing hours or prices on the listing | **No, owner confirms** | Wrong hours caused the problem in the first place |

---

## 10. Quality bar and evals

**The bar:**
- **Never invent a fact about a business.** Hard gate. If the fact isn't verified, the answer says so.
- At least 95% correct answers on questions where a verified fact exists.
- At least 95% correct "don't know" on questions where no fact exists.
- Replies the owner approves without edits at least 70% of the time before we suggest auto-posting positive ones.

**The evals:**
- **Test set:** 200 real restaurants who agree to help, each with a verified fact sheet, and about 2,000 real customer questions sampled from Maps, including tricky ones ("open on the 4th of July?", "OK for a 12-person birthday?").
- **Scoring:** deterministic check of the answer against the fact sheet where possible; an AI judge for tone and helpfulness, calibrated against human raters to at least 85% agreement before we trust it.
- **Adversarial set:** questions designed to tempt invention ("what's the chef's name?" when no one said), and reviews or uploads with injected instructions.
- **Regression:** every wrong answer found in production joins the set.

---

## 11. Metrics

| Metric | Formula | Why |
|---|---|---|
| **Verified answer rate (North Star)** | Customer questions about participating businesses answered correctly from owner-verified facts / all customer questions about those businesses | Accuracy and coverage in one number, the value to both customers and owners |
| Owner verification rate | Businesses with at least 10 verified facts / businesses invited | Whether the cheap swipe flow works |
| Fact freshness | Share of facts confirmed in the last 90 days | Fights decay |
| Owner weekly actives | Owners who confirmed a fact or approved a reply this week / participating owners | The habit |
| Review response rate | Reviews replied to within 48 hours / reviews | The second feature |
| **Guardrails** | | |
| Invented-fact rate | Answers with a claim not on the fact sheet / answers (sampled) | Hard gate, target zero |
| Wasted trip reports | "Closed when Google said open" and similar reports per 1,000 directions requests | The real-world harm we set out to fix |
| Owner time | Median minutes per week owners spend in the product | Must stay under about 5 |

---

## 12. Risks and Launch

**Risks:**
- **Owners don't verify.** Ask for 10 facts, not 50, through notifications timed for slow hours, and show "customers asked this 14 times this week."
- **Competitors or trolls feed false info.** Only the verified owner can confirm facts; customer photos only trigger a question to the owner.
- **Answers sound like the owner speaking.** Label them clearly as "From the business's verified info," so nobody thinks Rosa typed it.

**Launch:**
- **Phase 1:** 500 owner-operated restaurants in three cities, suggest-only (every answer and reply visible to the owner). 8 weeks, gated on the evals above.
- **Phase 2:** Answers go live in Maps and AI Mode for verified facts; replies still owner-approved.
- **Phase 3:** More categories (salons, repair shops), photo freshness checks, and optional auto-posting for positive review replies once approve-without-edit stays high.

---

## Wrap-Up

My approach to any GenAI product: start from a person and a job, put AI only where input is unbounded, keep rules and humans where things must be exact or are personal, set the bar before building, gate on evals, and ramp autonomy. Applied here: a verified fact sheet for owner-operated restaurants that grounds every answer Google gives about them, with review replies in the owner's voice as the weekly habit. North star: verified answer rate. Hard gate: never invent a fact about a business.

---

## Likely follow-ups

- **"Why not just let Gemini answer from reviews and the web?"** That's what produced Rosa's wrong Sunday hours. Reviews are old and contradictory. The owner is the only source of truth for hours and prices, so the product makes it cheap for her to be that source.
- **"How does Google make money?"** Not directly at first. Better local answers keep people using Maps and AI Mode for local intent, which is where local ads live. Later, verified businesses are natural candidates for paid features like booking.
- **"What if the owner lies, say claiming they're 'the best-rated in town'?"** Facts are factual fields (hours, prices, amenities), not marketing copy. Claims like ratings come from Google's own data, not the fact sheet.

## Connect to my shipped work

On Seller AI at Microsoft, our first version wrote complete quotes for enterprise sellers, and adoption sat under 10% even though the quotes were good, because a quote is a seller's negotiation and we'd automated the part they owned. Flipping it so sellers drive and AI assists took adoption to 65% of sellers. That's why Rosa approves every negative reply here. And on Partner AI, the assistant answered only from a curated partner-safe corpus and routed everything else to a human, which deflected 35%+ of tickets with zero incidents. Same shape as answering only from the verified fact sheet and sending the rest to the owner.
