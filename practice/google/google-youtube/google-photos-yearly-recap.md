# You're the PM for Google Photos. Build the Yearly Recap feature.

## The answer in one breath

Google Photos exists to help people relive their memories, and its north star is memories that get relived and shared, not photos stored. A recap built from one camera roll has a blind spot: the person who takes the photos is missing from their own year, and in most families that is one parent. My pick is a Family Recap built across partner-shared libraries, with a "you were there too" chapter that finds the photographer in everyone else's photos, a review step before it goes to grandparents, and a hard-year mode for people who lost someone. The north star is family recaps watched to the end by two or more people.

---

## 1. Clarifying Questions

- **Is this new, or improving what exists?** Google Photos already shows a year-end Recap in Memories, with highlights and fun stats. I will treat this as "build the next version" and say clearly what changes.
- **What is the goal: engagement, sharing, or revenue?** I will assume sharing and reliving first, with Google One storage and prints as the business line underneath.
- **Who is it for?** Open. I will let segmentation pick.
- **Platform?** Mobile first, then the TV, because the family couch over the holidays is where a recap gets watched together.
- **Timing?** It lands once a year, in December. That constraint shapes the launch plan.

---

## 2. Mission and Goal

Google Photos' mission is to help you relive your memories. The goal I am choosing: **make the recap the family's year, not one phone's year,** and make it something people watch together and keep.

**Why Google in particular:** Photos has 1.5B+ monthly users, the best face grouping and photo understanding in consumer software, partner sharing already built in, Gemini to write captions and find moments, and Google TV and Chromecast to put it on the living room screen. Spotify Wrapped proved that a year-end recap can become a cultural moment; Photos has something more emotional than playlists, and right now it treats it like a stats card. Every recap also nudges people toward Google One storage and printed keepsakes.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Young adults | Share their recap on Instagram, like Wrapped | Today's recap already serves them. Shallow upside. |
| **Families with young kids** | **Two parents, one of whom takes most of the photos; grandparents far away** | **Chosen. Photo volume and emotional stakes are highest, and the "missing photographer" problem is sharpest here.** |
| Grandparents | Receive photos, rarely take them | They become the audience of the pick, which is how it spreads. |
| People who had a hard year | Loss, divorce, illness | Not a segment to target, but a group the design must protect. |
| Hobbyist photographers | Care about their best shots | Different need (portfolio). Smaller. |

**Why families with young kids:** most pain times easiest to reach times most likely to spread the word. They take the most photos and curate the least, they are reachable through partner sharing and family groups that already exist, and every recap they send reaches two to four grandparents.

---

## 4. Persona

**Priya, 36, a product designer in Austin,** with her husband Dan and two kids, ages 6 and 2. Priya takes about 90% of the family's photos. Her mom in Pune asks every year for "the year" and gets 200 WhatsApp images in a row.

**The moment it breaks:** mid-December, Photos shows Priya her Recap. It is lovely: the kids, Dan, the dog, the beach trip. She is in 3 of the 40 shots, two of them blurry selfies. The best photo of her all year, laughing with the baby on the beach, is on Dan's phone. Dan's own recap is mostly screenshots and a parking spot. Neither recap is the family's year.

**The need underneath:** being seen and belonging. Priya was there for every moment, and the product that is supposed to celebrate her year quietly erases her from it. That is the kind of small hurt people do not complain about but feel.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Capture** | Both parents take photos all year | The year is split across two phones. The photographer is rarely in the frame. |
| **Curate** | 8,000 photos sit untouched | Nobody has time to pick the best 50. |
| **Relive** | Photos generates a recap | Built from one library, so it shows one point of view, with the photographer missing. |
| **Share** | Wants to send it to grandparents | Screenshots and dumps over WhatsApp. No way to send "the year" as one thing that plays on Grandma's TV. |
| **Keep** | Means to make a photo book | Never happens. The year evaporates into the camera roll. |

**A risk stage to design for:** a recap that resurfaces a person you lost, an ex, or a hospital stay, with a cheerful caption. One of these lands as a gut punch and goes viral for the wrong reason.

---

## 6. Prioritize Pain Points

**Top pain: Relive from a single library.** It is the core of the feature and the thing that makes it feel incomplete for the person who cares most. **Second: Share,** because the recap's value multiplies when it reaches the people who were not there. Keep is the business line and rides on top. The hard-year risk is not a pain to prioritize; it is a requirement for shipping at all.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Family Recap** | Built from both partners' libraries through existing partner sharing (only what each already shares). Face grouping finds Priya in Dan's photos and builds a "You were there too" chapter for whoever took the most photos. Gemini picks milestones (first day of school, first steps, the beach trip) and writes short, factual captions. Each partner reviews and can remove anything before it is shared. | Only works for couples using partner sharing today. Must never pull in photos a partner did not share. |
| 2 | **Send the year** | One link sends the reviewed recap to the family group. It plays as a 90-second story on a phone or casts to Google TV, and grandparents can react or add their own photos from visits. | Grandparents' setup varies. Links must be private by default. |
| 3 | **Recap to keepsake** | The reviewed recap turns into a 20-page photo book or a calendar in one tap, using Photos' existing print store. | Commercial feel if pushed too hard. Should be offered after viewing, never before. |
| 4 | **Gentle Recap (hard-year mode)** | Before generating, Photos checks for signals of a hard year (a person who stops appearing, hidden people, a hospital location) and asks: "Leave this out, or make a separate tribute?" Captions stay neutral, never guessing the event. | Detection is sensitive; asking must be gentle and private. |
| 5 | **Wild card: Step Back Into It** | For the single best moment of the year, Photos builds a short explorable scene from the 20 to 30 photos taken there. Genie 4, Google's world model, turns those photos into a space you can move through on a phone or an Android XR headset: Grandma in Pune can stand in the Austin kitchen where the baby took her first steps. How it would really work: photos already carry location and time, so the clustering is solved; Genie 4 generates the scene, Photos' existing cinematic and photo-to-video tools handle motion, and inference runs as a batch in November on TPU 8i chips so it is ready in December. | The uncanny valley. Worse, a generated detail that never happened inside a real memory feels like a lie. Cost per scene at Photos' scale. |

**Does this exist today?** Partly. Photos already ships a year-end Recap, Memories, partner sharing, shared albums, hiding people and dates from Memories, photo books, and photo-to-video. What does not exist, as far as I know, is a recap that merges two partners' libraries, features the photographer on purpose, has a review-then-send flow to family, or proactively asks about a hard year instead of relying on settings people never find.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Family Recap + Send the year (winner)**: partner sharing, face grouping, and the current recap pipeline exist | Step Back Into It: unforgettable, but costly and risky to get wrong |
| **Low Impact** | Recap to keepsake: easy, mainly revenue | |

**Gentle Recap is not on the matrix because it is not optional.** It ships with whatever we pick.

**Picking Family Recap with Send the year.** It fixes the blind spot at the core of the feature, it is built on permissions people have already granted (partner sharing), and Send the year is how one recap becomes four viewers and a habit. Keepsakes follow right after viewing.

**From the wild card, I would ship one "living photo" first,** not a walkable world: a short, gently moving version of the single best moment, using existing photo-to-video. It tests whether people love seeing a memory move before we spend on Genie-level scenes and face the "did this really happen" problem.

### What the feature looks like

1. **Late November:** recaps are generated in batch, so December traffic does not hit compute live.
2. **Early December:** Priya gets "Your family's year is ready." Opening it shows a 90-second story in chapters: the year in four seasons, three milestones, "You were there too," and a closing grid.
3. **Review:** before sharing, a simple "Looks good?" screen lists every photo, and either partner can remove any of them.
4. **Send:** one tap to the family group; it casts to the TV.
5. **Keep:** after the last frame, "Make this a book?"

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Family recaps watched to the end by 2+ people (North Star)** | Family recaps with completed views from at least 2 distinct accounts / Family recaps generated | It was relived together, which is the point. |
| Completion rate | Recap views reaching the last frame / Recap views started | Is the story worth finishing. |
| Send rate | Recaps sent to at least one family member / Recaps reviewed | The spread loop. |
| Photographer presence | Share of frames featuring the household's main photographer, Family Recap vs single-library recap | Did we fix the blind spot, directly. |
| Keepsake conversion | Books or calendars ordered / Completed views | Revenue line. Also Google One upgrades in the following 30 days. |
| **Guardrails** | | |
| "Don't show me this" rate | Removals or negative feedback on recap items / Recap items shown | Hard-year and bad-pick protection. |
| Cross-library privacy complaints | Reports of a photo appearing that the partner did not share / Family recaps | Must be zero by design. |
| Caption errors | Captions edited or flagged / Captions shown | Gemini must stay factual and conservative. |

---

## 10. Risks and Launch

**Risks:**
- **Hard years.** One recap that cheerfully features a parent who died, or an ex, does real harm and becomes a news story. Mitigate: Gentle Recap check before generation, neutral captions, easy "leave this out," and never auto-share.
- **Partner privacy.** Mitigate: only photos already in partner sharing, and both partners review before anything is sent.
- **One shot a year.** December is too late to learn. Mitigate: run a **Summer Recap** pilot in August with a small share of families to tune selection, captions, and the review flow, then ship the full Family Recap in December.

**Launch:**
- **August:** Summer Recap pilot in the US, families with partner sharing on.
- **December:** Family Recap for all partner-sharing households globally; standard recap stays for everyone else.
- **Next year:** extend beyond partners to opted-in family groups, add keepsakes inline, and try the living photo.

---

## Wrap-Up

I would build the Yearly Recap for families with young kids, because a recap from one camera roll leaves out the person who took the photos, usually one parent. The Family Recap merges partner-shared libraries, adds a "You were there too" chapter for the photographer, lets both partners review, and sends the year to grandparents as one story that plays on the TV, with a keepsake offer at the end. Gentle Recap ships with it to protect people who had a hard year. North star: family recaps watched to the end by two or more people. A Summer Recap pilot de-risks the one-shot December launch, and the long-term bet is stepping back into your best moment with Genie.

---

## Likely follow-ups

- **"How do you pick the best photos?"** Start with Photos' existing quality and dedupe models, weight for people the user has named, then for milestone events Gemini can identify. Measure with the "don't show me this" rate and completion rate, and use the Summer pilot to tune.
- **"What about families who don't use partner sharing?"** They get today's recap plus a prompt: "Some of your year is on Dan's phone. Share with each other?" The recap becomes the reason to turn on partner sharing, which is itself a retention win.
- **"How is this different from Spotify Wrapped?"** Wrapped is about identity and is shared outward to friends. Family Recap is about belonging and is shared inward to the people who were or wished they were there.

## Connect to my shipped work

The launch shape is the one I used for Daily Brief on Copilot mobile. A personalized assistant needed around eight months of new data access and reviews, so I proposed a first version built on existing permissions to prove the loop, and users coming back three or more days a week went from 17% to 26%. Family Recap v1 works the same way: it uses partner sharing people have already turned on, instead of asking for new access across accounts, and the Summer pilot proves the loop before December.
