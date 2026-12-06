# How would you improve YouTube?

## The answer in one breath

YouTube's mission is to give everyone a voice and show them the world, and its north star is satisfied watch time, not raw minutes. I would improve it for "doers": people watching a how-to video while their hands are busy fixing a faucet, cooking, or doing a workout, because the video plays at the creator's pace and they work at their own. My pick is Follow-Along Mode, where Gemini splits any how-to video into steps, pauses at the end of each one, and waits for a voice command like "next" or "show me again." The north star is follow-along tasks completed per week, with creator revenue per view as the guardrail.

---

## 1. Clarifying Questions

- **What does "improve" mean: growth, engagement, revenue, or satisfaction?** I will assume satisfaction and depth of use. YouTube already has 2B+ logged-in monthly users, so the question is where it delivers less value than it could, not how to get more people in the door.
- **Viewer side or creator side?** Viewer side, but any change has to keep creators whole, because they are the supply.
- **Platform?** Mobile phone and smart displays first (a phone propped on the counter, a Nest Hub in the kitchen), then TV.
- **Can I use Gemini?** I will assume yes. Google is shipping Gemini across every surface, and YouTube is the largest video corpus in the world for it to understand.
- **Timeline?** A launchable v1 in 6 to 9 months, with one bolder bet on the horizon.

---

## 2. Mission and Goal

YouTube's mission is to give everyone a voice and show them the world. The goal I am choosing: make YouTube the best place to actually *do* something, not just watch someone else do it.

**Why Google in particular should build this:** how-to is one of YouTube's deepest moats. TikTok and Instagram can compete for an idle 20 minutes, but they cannot compete with a 14-minute plumbing tutorial for a 1990s Moen faucet. Leaning into the job only YouTube does well protects it in the format war, and it is a natural showcase for Gemini's video understanding, which no competitor can run against a library this size.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Lean-back viewers | TV in the living room, long sessions, music and podcasts | Well served. Recommendations and the TV app already work. |
| Shorts scrollers | Teens and young adults, high frequency, low intent | Important for the TikTok fight, but crowded with ideas and already the focus of most of YouTube's energy. |
| Learners | Lectures, explainers, test prep | Partly served by chapters, Courses, and Gemini Notebook for study. |
| **Doers** | **Watching a how-to while doing the task: home repair, cooking, fitness, crafts, car fixes** | **Chosen. The video is great, but the format fights them. Highest pain, easy to reach (they already search "how to"), and they tell friends when a fix works.** |
| Small creators | Under 10K subscribers, trying to grow | Real need, but a different product problem (supply side). |

**Why doers win:** most pain times easiest to reach times most likely to spread the word. Every other segment uses YouTube the way it was designed: sit and watch. Doers are the one group whose hands, eyes, and attention are somewhere else, and nothing in the product changes for them.

---

## 4. Persona

**Rosa, 38, an ER nurse in Columbus.** She rents an old duplex and fixes things herself because a plumber visit costs $200 and her landlord takes two weeks. Saturday morning, the kitchen faucet has been dripping for a month. She finds a 14-minute video from a plumbing channel, props her phone against the cereal box, and starts.

**The moment it breaks:** at 4:10 the creator says "pull the retaining clip." Rosa is under the sink with wet hands. By the time she finds the clip, the video is at 6:30 talking about the cartridge. She wipes her hands on her jeans, Face ID fails because she is lying on her back, she types her passcode, scrubs back, misses, scrubs again. The third time it happens she has half a faucet on the counter and no idea which piece goes where.

**The need underneath:** confidence and competence. Rosa wants to be the kind of person who can fix her own faucet. When the video outruns her, she does not just lose time, she feels like she is not handy enough, and next time she calls the plumber.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Find** | Searches "fix dripping single handle faucet" | Ten videos, different faucet models. Hard to tell which one matches hers until minute 3. |
| **Prepare** | Starts the video | The tool list arrives mid-video ("you'll need a 3/32 hex key"). She stops to go find one. |
| **Follow** | Works along with the video | The video's pace is not her pace. Wet or greasy hands cannot touch a screen. Scrubbing back to a step is clumsy. |
| **Get stuck** | Her part looks different from the creator's | The help desk is the comments section, sorted by likes, not by her problem. |
| **Finish and return** | Done, or gave up | No memory of what she did. The creator never learns which step lost people. |

---

## 6. Prioritize Pain Points

**Top pain: Follow.** It happens in every single doer session, it is where people abandon the task (not just the video), and it is where YouTube's design is actively working against the user. **Second: Get stuck.** Less frequent, but it is the moment of highest frustration and the moment someone closes the app and calls a professional. Find and Prepare are real but smaller, and Prepare folds neatly into the Follow solution.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Follow-Along Mode** | One tap ("Follow along") turns a how-to video into steps. Gemini reads the transcript and frames to find step boundaries, builds a tools-and-parts list up front, plays one step, then pauses and waits. Voice commands without a wake word while the mode is on: "next," "again," "slower," "what size was that?" Big step card readable from two meters. Creators can review and edit the step breaks. | Step segmentation errors on unstructured videos. Always-on mic needs on-device processing. Creators may worry about their video being cut up. |
| 2 | **Stuck Help** | "Mine looks different." Rosa snaps a photo or describes it. Gemini answers grounded in this video, its top comments, and other videos, and jumps her to the 20-second clip in *another* creator's video that shows her exact variant. | Grounding across videos is harder. Must cite and link the source video so creators get the view. |
| 3 | **Parts list to cart** | The auto-built tools list links to a hardware store or Google Shopping, with "pickup nearby" from Maps. | Commercial bias. Viewers will distrust it if it feels like an ad. Better as an add-on than the hero. |
| 4 | **Wild card: Show Me (live camera coach)** | Rosa points her phone camera, or Android XR glasses, at the sink. Gemini Live compares her live view with the creator's frame for the current step and says "the washer is upside down" or "that's the hot side." In glasses, the creator's hands are ghosted as an overlay on her actual faucet. How it would really work: the Follow-Along step index tells the model which reference frames matter, so it is matching against 5 frames, not 14 minutes; on-device Gemini Nano handles the frame match for latency, and the cloud model handles the explanation. This is Project Astra pointed at YouTube's library. | Latency, battery, and liability if it gives wrong advice on gas or electrical work. Glasses adoption is still small. |

**Does this exist today?** Partly. YouTube has chapters (creator-made or auto-generated), an "Ask" button that answers questions about the video you are watching, Ask YouTube conversational search across videos (in Labs for US Premium users since 2026), and voice control on TV. Nest Hub once offered step-by-step recipes. None of these pace the video to the person. Chapters tell you where steps are; Follow-Along stops at each one and waits for you. Ask answers about one video and Ask YouTube finds videos; Stuck Help starts from a photo of your part and jumps to the clip that shows your exact variant.

---

## 8. Prioritize and Pick

| | Low Complexity | High Complexity |
|---|---|---|
| **High Impact** | **Follow-Along Mode (winner)**: auto chapters and voice already exist, so this is new orchestration, not new science | Show Me: transformative, but needs live multimodal at low latency and hardware adoption |
| **Low Impact** | Parts list to cart: easy, but a monetization feature more than a user win | Stuck Help: high value per use, lower frequency, harder grounding |

**Picking Follow-Along Mode.** It hits the most frequent pain in every session, it is buildable on pieces YouTube already has (auto chapters, transcripts, on-device voice), and it works on the screens doers already use: a propped phone and a kitchen Nest Hub. The parts list ships inside it as the "Prepare" step, which quietly opens a Shopping revenue line.

**From the wild card, I would ship the photo check first.** "Snap a photo, compare to this step" needs no live video stream and no glasses, and it teaches us whether people want visual feedback before we spend on Astra-level latency.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Follow-along tasks completed per week (North Star)** | Follow-along sessions that reach the final step / Weeks, tracked per active doer | Did the person finish the job, not just the video. |
| Activation rate | How-to sessions where Follow-Along is turned on / Eligible how-to sessions | Is the entry point discoverable and appealing. |
| Step progression rate | Steps advanced / Steps started, by step index | Where people get stuck. Also gives creators a drop-off map per step. |
| Voice command success | Commands executed correctly / Commands issued | Hands-free has to just work or people go back to wet hands on glass. |
| 30-day return rate | Users who use Follow-Along again within 30 days / First-time users | Is this becoming the way they use YouTube for tasks. |
| **Guardrails** | | |
| Creator revenue per view (how-to) | Ad revenue on Follow-Along views / Normal views of the same videos | Pausing must not cut ad impressions. Ads can sit at step boundaries, which may be better placements. |
| Wrong-step rate | User "go back" commands within 5 seconds of an auto-pause / Auto-pauses | Segmentation quality. |
| Creator opt-out rate | Channels opting out / Eligible channels | Whether creators feel this helps or hijacks their content. |

---

## 10. Risks and Launch

**Risks:**
- **Creators feel their content is being chopped up.** Mitigate: creators can edit or lock step breaks, every step credits and plays from their original video, and they get a new step-level analytics view. That last part turns a fear into a feature.
- **Safety.** Gas, electrical, and car brake videos carry real risk. Mitigate: Follow-Along never adds instructions the creator did not give, and Stuck Help shows safety notes and suggests a professional on high-risk categories.
- **Privacy of an always-listening mic.** Mitigate: voice commands are recognized on device, only while the mode is on, with a visible indicator.
- **Watch time could drop** if people skip filler. I would accept that. A finished task is the satisfaction signal YouTube says it optimizes for, and these viewers come back.

**Launch:**
- **Phase 1:** cooking and home repair, US English, Android phones and Nest Hub, with 200 to 500 opted-in how-to channels whose step breaks we review.
- **Phase 2:** A/B test on eligible how-to sessions for 6 weeks. Ship decision: tasks completed goes up, creator revenue per view holds flat or better.
- **Phase 3:** auto-segmentation for all how-to videos, iOS and TV, then fitness and crafts. Photo check from the wild card ships here.

---

## Wrap-Up

I would improve YouTube for doers: people watching a how-to with their hands busy. The core pain is that the video moves at the creator's pace and the person works at their own, so they scrub back with wet hands and often give up on the task. Follow-Along Mode turns any how-to into steps that pause and wait for a voice command, with the tools list up front. It leans into the one job TikTok cannot do and is a showcase for Gemini's video understanding. North star: follow-along tasks completed per week, with creator revenue per view as the guardrail. The long-term bet is Show Me, a live camera coach on phones and Android XR glasses.

---

## Likely follow-ups

- **"Won't pausing kill watch time and ad revenue?"** Ads move to step boundaries, which are natural breaks where a viewer is not mid-action, so I would expect completion of ads to hold or rise. If the A/B shows revenue per view dropping, that blocks the launch.
- **"How do you find step boundaries reliably?"** Start with creator chapters where they exist, add Gemini segmentation on transcript plus visual change, and measure the wrong-step rate. Opted-in creators review breaks in phase 1, which also builds our labeled eval set.
- **"Why is this better than just improving Ask?"** Ask is a question box; doers do not have free hands to type questions. The pain is pace, not missing information.

## Connect to my shipped work

This is the same call I made on Copilot mobile. I was told to grow agent usage by adding more agents, but the data showed the agents people already had were buried on a small screen. Fixing access (pinning, sharing, widgets) took weekly agent users from 8,000 to 45,000. YouTube's how-to library is the supply, and it is already the best in the world. Follow-Along is the access fix.
