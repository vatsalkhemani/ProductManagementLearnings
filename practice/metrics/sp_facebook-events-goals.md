# Metrics: Set Goals and Metrics for Facebook Events

*Source: StellarPeers (Medium)*

## Question
You are the PM of Facebook Events. What goals would you set for the product? How would you set those goals?

## Structure
Clarify > Company Goal + Product Goal > Product Stage > User Segmentation > User Journey + Funnel Metrics > North Star > Supporting Metrics > Guardrails

---

## Clarify

Facebook Events lets users create, discover, and RSVP to events. I want to confirm: are we covering both private events (birthday parties, dinners) and public events (concerts, conferences)? I will assume both, since they serve different user needs and would have different goal structures.

**What is a "goal" here?** A goal = metric + target + timeframe. Example: "Increase public event RSVPs by 10% next quarter."

---

## Company Goal + Product Goal

**Company goal**: Increase user engagement on Facebook. Engagement drives time-on-platform, which drives ad revenue.

**Product goal**: Make Facebook the default place people go to organize social gatherings (private) and discover things to do (public).

---

## Product Stage

**Growth stage.** Facebook Events has existed for 7+ years and is expanding usage. Focus is on deepening engagement and broadening adoption, not just launching.

---

## User Segmentation

Two distinct use cases:

**Private Events:**
- Event organizers (planning a party, dinner, trip)
- Invitees (RSVPing, communicating, coordinating)

**Public Events:**
- Event promoters (venues, brands, organizations listing events)
- Attendees (discovering and RSVPing to local events)

I will set goals for both, since they drive engagement through different mechanisms.

---

## User Journey + Funnel Metrics

### Private Events

| Stage | Metric |
|---|---|
| **Acquisition** | Total users creating private events; Total events created per week |
| **Activation** | % of created events with at least 1 RSVP |
| **Engagement** | Communications per event (comments, wall posts, reactions); % of invitees who RSVP |
| **Retention** | Repeat event creators (monthly); Returning RSVP users |

### Public Events

| Stage | Metric |
|---|---|
| **Acquisition** | Total users viewing public events; Event page visits from discovery surfaces (News Feed, search, notifications) |
| **Conversion** | % of viewed public events with at least 1 RSVP; RSVP-to-view ratio |
| **Engagement** | RSVPs per public event; Shares of public events |
| **Retention** | Repeat public event attendees (monthly) |

---

## North Star Metric

**Private Events**: Fraction of friends RSVPing and communicating about events.

This captures the core value: Events makes social coordination easy. If friends are RSVPing and talking on the event page, the product is working. Pure event creation count means nothing if nobody responds.

**Public Events**: Number of users RSVPing per public event.

This captures discovery working and intent converting to action. A high RSVP count means the matching between events and interested users is effective.

---

## Supporting Metrics

1. **Total events created** (private + public) -- supply-side health
2. **RSVP rate** = RSVPs / Invites sent -- conversion efficiency
3. **Communications per event** -- engagement depth; are people using the event page or just RSVPing and leaving?
4. **Event page views from News Feed** -- discovery effectiveness
5. **Repeat event creation rate** -- are organizers coming back?

---

## Guardrail Metrics

- **Notification opt-out rate** -- Events can spam users with updates; rising opt-outs signal over-notification
- **Spam event reports** -- public events attract spam; must not degrade discovery quality
- **RSVP-to-attendance gap** -- if RSVPs are high but actual attendance is low, the metric is vanity; though Facebook cannot directly measure attendance, post-event engagement (photos, check-ins) can proxy it

---

## Critique

RSVPs do not guarantee attendance. Someone can RSVP "Going" and never show up. This is a known limitation. However, RSVPs are the strongest behavioral signal Facebook can capture, and they correlate with organizer satisfaction (organizers see RSVPs as validation and use them for planning). The real measure of success is whether organizers keep coming back to create events, which is why repeat creation rate is a key supporting metric.

---

## Wrap-Up

Goals center on engagement (not just creation). Private events succeed when friends actively coordinate through the event page. Public events succeed when discovery drives meaningful RSVPs. Guardrails protect against notification fatigue and spam. The product is in growth stage, so expanding habitual usage among both organizers and attendees is the priority.
