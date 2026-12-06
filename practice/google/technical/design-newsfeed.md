# Design a newsfeed system.

## The answer in one breath

A newsfeed has two jobs: get each new post to its author's followers, then pick the best 20 things to show when someone opens the app. The hard problem in the first job is celebrities: copying one post into 100 million feeds is expensive, and building every feed on demand is slow, so I'd use a hybrid: push normal accounts' posts into followers' feeds ahead of time, and pull celebrity posts in when someone opens the app. The second job is ranking, and its weights are the real product decision, because they decide whether the feed optimizes for clicks or for things people are glad they saw. The forward angle is a feed people steer in plain language.

---

## 1. Clarify and size it

I'd assume a social app where people follow accounts (think Instagram or a Facebook-style feed):

- **300M daily users**, each opening the feed about 10 times a day.
- Each user follows about **200 accounts**; a few accounts have **100M+ followers**.
- About **10% of users post once a day**, so 30M posts a day.
- Posts are text, photos, and short video. A new post should reach followers within a few seconds, and the feed should load in under half a second.

Back of the envelope: 300M x 10 = 3B feed loads a day, about 35,000 a second on average and 100,000 at peak. Writes: 30M posts x 200 followers = 6B feed entries a day, about 70,000 a second. Reads are spiky and latency-sensitive; writes can lag a few seconds. That shapes everything below.

---

## 2. The boxes it passes through

```
Post service --> Fan-out (queue) --> Feed cache --> Ranking --> Feed API
(save post,      (copy post ID      (per-user list  (score and  (fill in content,
 media to CDN)    to followers)      of post IDs)    order)      send 20 to app)
```

| Box | What it does, plainly |
|---|---|
| **Post service** | Saves the post to the posts database; photos and video go to blob storage and are served from a CDN. |
| **Fan-out** | A queue of background workers that, for each new post, looks up the author's followers and adds the post's ID to each follower's feed list. |
| **Feed cache** | For each user, an in-memory list of the latest few hundred candidate post IDs. Only IDs, not content, so it stays small. |
| **Ranking** | When the user opens the app, score the candidates and order them. |
| **Feed API** | Takes the top 20 IDs, fills in the content, author, and like counts, and sends them with a cursor so scrolling fetches the next page. |

---

## 3. The one hard problem: fan-out with celebrities

| | Fan-out on write (push) | Fan-out on read (pull) |
|---|---|---|
| How it works | When I post, copy the ID into every follower's feed now | When you open the app, fetch recent posts from everyone you follow and merge |
| Reads | Fast: your feed is already built | Slow: 200 lookups per open, 100,000 opens a second |
| Writes | Expensive for big accounts: one celebrity post = 100M writes | Cheap: one write per post |
| Wasted work | Lots: most of those 100M followers won't open the app today | None |

Neither works alone. Pure push melts down every time a celebrity posts. Pure pull makes every feed load slow.

**My design: hybrid.**
- Accounts under a threshold (say 100,000 followers) are pushed into followers' feeds at write time.
- Celebrity accounts are not pushed. At read time, the feed service pulls their recent posts (cached, since millions of people ask for the same ones) and merges them in.
- Only push to followers who have been active recently. Someone who hasn't opened the app in a month gets their feed built on demand when they return.

This keeps writes bounded and reads fast, for a little more complexity at read time.

---

## 4. Ranking: where the product lives

Ranking runs as a funnel, because scoring thousands of posts with a heavy model is too slow:

1. **Gather candidates:** posts from people I follow, plus, in most modern feeds, recommended posts from accounts I don't follow yet.
2. **Light ranker:** a cheap model trims a few thousand candidates to a few hundred.
3. **Heavy ranker:** a model predicts several things for each post: chance I like it, comment, share, watch to the end, or hide it.
4. **Combine:** a weighted score, for example `value = 1 x P(like) + 5 x P(comment) + 10 x P(share) + dwell time - 20 x P(hide)`.
5. **Rules on top:** no more than two posts from the same author in a row, mix formats, demote content flagged by integrity systems, keep some freshness.

The weights in step 4 are a PM decision, not an engineering one. Meta's 2018 shift toward "meaningful social interactions" was literally a change in weights: comments and shares between friends counted for more, passive likes for less. Whatever the weights reward is what creators will make more of.

---

## 5. Trade-offs a PM decides

| Decision | The tension | My call |
|---|---|---|
| Ranked vs chronological | Ranked feels better; chronological feels fair and in control | Ranked by default, with a "Following, newest first" option |
| Engagement vs well-being | Outrage gets comments | Weight "hide" and "see less" heavily, and track a survey metric ("worth your time?") as a guardrail |
| Friends vs recommendations | Recommendations grow time spent; too many and it stops feeling like your feed | Cap the share of recommended posts and tune it per user |
| Speed vs consistency | Show a new post everywhere instantly vs within a few seconds | A few seconds is fine. A feed doesn't need bank-level consistency |

---

## 6. Why it matters to the product

For most social apps the feed is the product: it decides what people see, what creators get rewarded for, and where ads go. A feed that loads in 300ms but ranks badly loses to a slightly slower one that shows better posts. And at 100,000 reads a second, the fan-out choice can't be an afterthought.

---

## 7. Wild card: a feed you steer in plain language

Today the company sets the weights, and the user's only levers are like, hide, and unfollow. With a language model in the loop, the user could say "more from my running club, less politics this week," and that sentence becomes adjustments to their own ranking: boost a set of accounts, down-weight a topic. Same ranking stack, with the user editing a small layer on top. I'd ship it first as a few suggested toggles generated from what someone already hides, then open up free text.

---

## Likely follow-ups

- **How do you pick the celebrity threshold?** Measure it: the follower count where push writes cost more than the extra read-time merging. It's a tuning knob, not a magic number.
- **What happens when someone deletes a post?** The feed API checks each post still exists when it fills in content, so deleted posts drop out even if their IDs are still in feed caches.
- **How do you test a ranking change?** An A/B test on a slice of users, watching the north star (meaningful sessions or time well spent), with guardrails on hides, reports, and creator reach.

## Connect to my shipped work

The closest thing I've worked on is Daily Brief in M365 Copilot mobile, a proactive digest of each user's day. Two lessons carry over. We started with the same brief for everyone and proved the open, get value, come back loop before personalizing, the same order I'd build a feed in. And we rated every part of the brief and cut the weak ones, because one bad item makes people distrust the whole thing. Users coming back three or more days a week went from 17% to 26%.
