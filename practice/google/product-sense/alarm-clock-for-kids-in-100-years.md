# Design an alarm clock for children 100 years in the future.

## The answer in one breath

In 2126, sensing will be invisible and nearly free, and the daily schedule will be more flexible, but kids will still have body clocks, and teenagers' clocks will still run late. So I would design for kids 12 to 16, whose biology says sleep at 1 a.m. and wake at 9 while school says be up at 6:45, and the core pain is being ripped out of deep sleep into an hour of grogginess and a fight with a parent. My pick is an alarm that moves the world instead of the child: it senses sleep stage without touching you, wakes you at the end of a sleep cycle inside a window, and nudges your first commitments (the autonomous ride, the first class block) by a few minutes when it can, while shifting your body clock earlier with light the week before. North star: share of school-day wakes that come from light sleep after enough total sleep.

---

## 1. Clarifying Questions

For a 100-year question I would first say what I assume stays the same and what changes, because that is the real clarifying question.

- **What stays true in 2126?** Kids still have circadian rhythms. They still need a lot of sleep (today's guidance is 9 to 12 hours for ages 6 to 12 and 8 to 10 for teens). Being woken in deep sleep still feels terrible. Parents still need kids out the door.
- **What changes?** Sensing is everywhere and invisible (walls, beds, light). Transport is autonomous and can flex by minutes. More school is a mix of in-person blocks and self-paced work. Many kids live in dense cities with less natural light, or even in places with no sunrise at all.
- **Who is building this?** Google. I will also say what version 1 would look like with today's Google products, so this is not pure science fiction.
- **Age?** I will segment and pick.
- **Goal?** Kids' health and families' mornings. For Google, it is a long bet on ambient computing that knows when to stay quiet.

---

## 2. Mission and Goal

Mission: help kids wake up rested and in a good mood, on a schedule that respects their biology. Goal: make every school-day wake a gentle one, after enough sleep, without the parent playing alarm.

**Why Google specifically:** Google has already shipped contactless sleep sensing with Soli radar in the Nest Hub, runs Calendar and Classroom that hold kids' schedules, and sits under Alphabet with Waymo, which can flex a pickup by minutes, so it is one of the few companies that can sense the sleep and also move the schedule.

---

## 3. User Segments

| Segment | Description | Prioritization |
|---|---|---|
| Young kids (3 to 7) | The alarm problem is backwards: they wake the parents at 5 a.m. Need "it's not time yet" more than "wake up." | Real and fun, but mostly solved by simple light cues even today. |
| Middle kids (8 to 11) | Sleep fairly well, usually wake on their own. | Lowest pain. |
| **Teens (12 to 16)** | Puberty pushes their body clock about 2 hours later. School and commitments still start early. Chronic sleep debt. | **Chosen. Biggest gap between biology and schedule, biggest health stakes (mood, focus, driving age).** |
| Kids in off-world or no-sunrise settings | Born in orbital habitats or polar cities. No natural light cues at all. | Fascinating edge case. My design helps them most because it creates the light cues they lack. |

---

## 4. Persona

**Nia, 14, lives on the 61st floor of a residential tower in Chicago in 2126.** Her bedroom window faces another tower, so she gets very little morning sun. She does her best thinking at 11 p.m. Her school runs in-person studio blocks starting at 8:00, and her autonomous shuttle picks her up at 7:20.

**The moment it breaks:** It is 6:45 a.m. Nia fell asleep at 12:50. The home system wakes her on schedule, right in the middle of deep sleep. She is foggy and furious for an hour, snaps at her dad, skips breakfast, and sleeps through the first studio block with her eyes open. Her dad feels like the bad guy every single morning.

**What she needs underneath:** to feel understood, not managed. She is not lazy, her body clock is just later, and she wants a morning that does not start with a fight. **Her dad needs** to stop being the alarm.

---

## 5. Pain Points by Journey Stage

| Stage | What happens | Pain point |
|---|---|---|
| **Wind down** | Evening, still alert. | Body clock says not tired yet. Screens and bright light push it even later. |
| **Sleep** | Falls asleep late. | Not enough total sleep before a fixed wake time. |
| **Wake** | Alarm fires at a fixed time. | Woken in deep sleep. Heavy grogginess (sleep inertia) for 30 to 60 minutes. |
| **Get going** | Has to be ready by a set time. | Rushed, conflict with parents, skipped breakfast. |
| **The day** | School, activities. | Poor focus and mood, sleep debt that builds through the week. |

---

## 6. Prioritize Pain Points

**Top pain: the wake moment.** It is the one moment we can change every single day, and the gap between a deep-sleep wake and a light-sleep wake is something kids feel immediately.

**Second: the underlying mismatch** between body clock and schedule. That is the root cause, so my pick has to attack it from both sides: shift her body clock a little earlier, and shift her morning a little later where the world allows.

---

## 7. Solutions

| # | Solution | How it works | Potential issues |
|---|---|---|---|
| 1 | **Wake window, not wake time** | Radar or room sensing (no wearable, nothing on the body) tracks sleep stage all night. Instead of 6:45 sharp, Nia sets "wake me between 6:30 and 7:00," and the room wakes her at the end of a sleep cycle in that window. The wake is light, warm sound, and a temperature change, not a buzzer. | If she is in deep sleep the whole window, it still has to wake her. Needs very accurate sensing. |
| 2 | **The alarm that moves the world** | The alarm is connected to her first commitments. If she is in deep sleep at 6:45 and the shuttle route is clear, it asks the shuttle (a Waymo-style autonomous ride) to come at 7:32 instead of 7:20, and shifts her self-paced first block to start 10 minutes later. At the same time, the week before a schedule change, her room's lighting shifts her body clock earlier: bright, blue-rich light at wake, warm dim light from 9 p.m. | Schools and other riders need to accept small flexing. Needs rules so this does not become "always late." Data sharing with school must be minimal. |
| 3 | **Wild card: learning while you sleep** | There is real neuroscience called targeted memory reactivation: playing a quiet sound cue during deep sleep that was paired with something you learned that day can strengthen the memory. The room could pair a soft tone with yesterday's vocabulary practice and replay it during deep sleep, then wake Nia with a 60-second recall game. | Messing with children's sleep is an ethics minefield. Effects in studies are modest. Parents may love it for the wrong reasons. |

---

## 8. Prioritize and Pick

| | Low complexity | High complexity |
|---|---|---|
| **High impact** | Wake window (sensing exists even today) | **The alarm that moves the world (winner, built on the wake window)** |
| **Low impact** | | Sleep learning (wild card, high risk, unclear benefit) |

**Picking the alarm that moves the world, with the wake window as its base.** Why:

- **It is the only idea that attacks the root cause.** Every alarm since the 1800s has moved the child to fit the schedule. This one moves the schedule a little and the child's clock a little, and meets in the middle.
- **It is only possible in the future, and only for someone who owns the pieces.** Sensing, the schedule, and autonomous transport all have to talk. That is exactly the Google combination.
- **It ends the morning fight.** Her dad stops being the alarm, because the system already handled it.

**What I would ship first from the wild card:** none of the in-sleep cueing. I would only ship the morning recall game, because it is harmless and kids might like it, and leave anything that acts during a child's sleep to proper research.

**What version 1 looks like today:** a Nest Hub with Soli sleep sensing doing the wake window, Google Calendar holding the schedule, and a simple rule: if your first event is flexible, the alarm can push it by up to 15 minutes. Waymo pickups come later.

---

## 9. Success Metrics

| Metric | Formula | What it captures |
|---|---|---|
| **Good wakes share (North Star)** | School-day wakes from light sleep, with total sleep of at least 8 hours / All school-day wakes | Rested and gently woken. Both halves matter: a gentle wake after 5 hours of sleep is not a win. |
| Average total sleep, school nights | Mean hours asleep on nights before school | Whether light shifting and schedule flex actually add sleep. |
| Wake-window hit rate | Wakes at a cycle boundary inside the window / All wakes | Sensing and timing quality. |
| Schedule flex used | Mornings where the system moved a commitment / School mornings | Whether the "move the world" part is doing work, or never needed. |
| Parent wake interventions | Mornings where a parent had to wake the kid / School mornings | The morning fight, measured. Should fall. |
| **Guardrails** | | |
| Late arrivals | First-commitment late arrivals per month vs before | The system must not make kids late. |
| Total flex per week | Minutes the schedule was pushed per week | Cap it. If it keeps growing, we are enabling later bedtimes, not helping. |
| Weekend drift | Difference between weekend and weekday sleep midpoint | A big gap means the body clock is not shifting, we are just hiding the problem. |

---

## 10. Risks and Launch

**Risks:**
- **It enables later bedtimes.** If the morning flexes, maybe Nia just stays up later. Mitigate: the flex budget is capped and shrinks if bedtime drifts, and the light shifting works on the evening side too.
- **Surveillance of kids' sleep.** Mitigate: sleep data stays in the home on device, the school only ever sees "starts 10 minutes later," never why, and the teen owns her own data with a parent view she can see.
- **The world will not flex.** Many commitments are fixed. Mitigate: the wake window and light shifting still deliver most of the value alone; schedule flex is the bonus where allowed.

**Launch (in the future, and the path to it):**
- **Now:** wake window plus light cues on Nest Hub, with Calendar flex for self-paced first blocks. Pilot with 500 families with teens.
- **Next:** partner with schools that already run flexible first blocks, and with Waymo in cities where it operates for school rides.
- **2126:** built into homes and transport by default, one less thing families argue about.

---

## Wrap-Up

For a 100-year question, I anchored on what will not change: kids still have body clocks, and teens' clocks still run late. I designed for teens like Nia, whose biology and schedule are two hours apart, and whose mornings start with a deep-sleep alarm and a fight. The pick is an alarm that moves the world: contactless sleep sensing for a wake window, light that shifts her clock earlier, and small, capped flexes to her ride and first class. The wild card is learning during sleep, and I would ship only the harmless morning recall part. North star: share of school-day wakes from light sleep after at least 8 hours, with late arrivals and weekly flex as guardrails.

---

## Likely follow-ups

- **"Isn't this just a sleep-cycle alarm? Those exist today."** The wake window exists. What does not exist is an alarm that changes the schedule and the body clock. That is the part that becomes possible when transport, schedules and the home all talk.
- **"Why would a school agree?"** Many already move start times later because of research on teen sleep. A 10-minute flex on a self-paced block costs them nothing, and they get students who are awake.
- **"What about a kid in a space habitat with no sunrise?"** That is the best case for this design. The room becomes the sun: it creates the morning light cue they never get, and keeps their clock steady.
