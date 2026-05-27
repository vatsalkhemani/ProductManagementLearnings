# Design a Product Around Movies for Facebook

---

## 1. Clarifying Questions

1. **Platform scope** -- Are we designing for the core Facebook app, or can we leverage the broader Meta ecosystem (Instagram, Messenger, Portal)?
2. **"Movies" definition** -- Does "movies" mean feature-length films, or can it include short-form video content like skits, short films, and video projects?
3. **Create vs. consume** -- Are we focused on helping people create movie-like content, consume it, or both?
4. **Geography** -- Is this a global launch or are we targeting specific markets first (e.g., US, India, Brazil where Facebook video consumption is highest)?
5. **Monetization** -- Is the primary goal engagement and time-spent, or is there a revenue target (ads, subscriptions, creator fund)?

I will assume: core Facebook app, broad definition of movies including short-form video projects, both creation and consumption are in scope, US-first, and the primary goal is engagement.

---

## 2. Mission and Goal

**Facebook's mission:** Connect the world and bring people closer together.

Movies are deeply social -- we watch together, discuss, recommend, and bond over shared stories. The goal is to make movies a social object on Facebook, turning passive consumption into active social participation.

**Product goal:** Increase meaningful social interactions on Facebook by making movie-related activities collaborative and community-driven.

---

## 3. User Segments

| # | Segment | Description | Size | Underserved? | FB Fit | Priority |
|---|---------|-------------|------|-------------|--------|----------|
| 1 | **Everyday creators** | Regular people who want to make short films, skits, and video projects with friends | Large | High -- no social creation tools exist | High -- social graph is the moat | **Chosen** |
| 2 | Movie discussion communities | Enthusiasts who want to discuss, review, and recommend films | Large | Medium -- Reddit, Letterboxd serve this | Medium -- Groups exist but no movie-specific layer | Secondary |
| 3 | Indie filmmakers | Need audience and distribution for their work | Small | Medium -- YouTube, Vimeo serve this | Low -- Facebook is not a distribution platform | Deprioritized |
| 4 | Hollywood / Studios | Professional content producers with existing distribution | Small | Low -- already well-served | Low -- not Facebook's fight | Deprioritized |

**Why everyday creators?** Facebook's strength is connecting regular people, not competing with Netflix or YouTube for professional content. The opportunity is making movie creation a social activity. No other platform is positioned to do this because no other platform has the social graph + communication tools + groups infrastructure.

---

## 4. Pain Points

User journey for an everyday creator trying to make a short video project:

| Stage | What they do | Pain point | Severity |
|-------|-------------|------------|----------|
| Inspiration | Browse TikTok/YouTube for ideas | "Is this idea any good? Would anyone watch it?" -- no way to validate before investing effort | Medium |
| Planning | Try to recruit friends to help | **Loneliness** -- creating video content is a solo grind. Writing, filming, editing alone. Friends are interested but there is no easy way to collaborate | **High** |
| Production | Film and edit alone using complex tools | **Lacking skills** -- don't know how to edit, write scripts, do sound design. Tools are built for professionals | High |
| Distribution | Post to Instagram/TikTok and hope for views | Audience reach -- made something cool but nobody sees it. Algorithm does not favor new creators | Medium |

---

## 5. Prioritize Pain Points

I am choosing **loneliness in creation** as the priority pain point.

- **Idea validation** and **audience reach** are generic platform problems that every social network tries to solve. There is nothing uniquely Facebook about them.
- **Lacking skills** is real but is better solved by tools (CapCut, iMovie) -- Facebook is not a tools company.
- **Loneliness** is the most uniquely solvable pain point for Facebook. Creating video content today is a solo grind, even when you have friends who would love to participate. Facebook's social graph can match collaborators. Its messaging infrastructure enables coordination. Its Groups enable communities of creators. No one else can solve this problem as well as Facebook can.

---

## 6. Solutions

| # | Solution | How it works | Potential issues |
|---|----------|-------------|-----------------|
| 1 | **Support Groups for Creators** | Connect aspiring filmmakers in small groups (genre-based or skill-based matching). Share work-in-progress, get feedback, collaborate on ideas. Built on top of existing Facebook Groups infrastructure. | Cold start -- groups need critical mass to be useful. May become low-quality feedback loops. Hard to differentiate from existing Groups. |
| 2 | **Portal Audience (Movie Premiere Night)** | Use Facebook Portal / video calling to screen your short film to friends and family with live reactions and real-time feedback. "Movie premiere night" as a social event. | Hardware dependency on Portal limits reach. Synchronous -- requires everyone to be available at the same time. One-directional, does not solve the creation loneliness. |
| 3 | **Collaborative Movie Creation** | Create a short film together with friends on Facebook. Shared project workspace with roles (writer, filmmaker, editor, music). Timeline view, asset sharing, commenting on cuts. Like Google Docs but for video projects. Leverages Facebook's identity, Messenger, and Groups. | High engineering complexity. Requires building video editing tools from scratch or partnering. Adoption requires behavior change -- people are used to creating alone. |

---

## 7. Prioritize and Pick

**Impact / Complexity 2x2:**

```
                    Low Complexity          High Complexity
                ┌──────────────────────┬──────────────────────┐
  High Impact   │  Support Groups      │  Collaborative       │
                │  (easy to build on   │  Movie Creation      │
                │   existing Groups)   │  ★ WINNER            │
                ├──────────────────────┼──────────────────────┤
  Low Impact    │                      │  Portal Audience     │
                │                      │  (hardware-dependent,│
                │                      │   niche reach)       │
                └──────────────────────┴──────────────────────┘
```

**Picking Collaborative Movie Creation.** Yes, it is high complexity, but it is also the only solution that directly solves loneliness in creation at its core. Support Groups reduce isolation through community, but they do not change the fundamental act of creating alone. Collaborative creation turns movie-making from a solo activity into a social one -- that is the intersection of Facebook's mission (connect people) and the user's pain (loneliness in creation).

No other platform is positioned to do this. TikTok has duets but not true collaboration. YouTube has no social graph. iMovie has no friends list. Only Facebook has the social graph + communication tools + groups infrastructure to make this work.

Support Groups can serve as the Phase 1 launch vehicle (lower complexity, builds community) before the full collaborative creation tool rolls out in Phase 2.

---

## 8. Success Metrics

**North Star Metric:**

| Metric | Formula | What it captures |
|--------|---------|-----------------|
| Collaborative projects completed per week | Count of projects with 2+ contributors that reach "published" state / week | Whether people are actually creating together and finishing -- the core value proposition |

**Primary Metrics:**

| Metric | Formula | What it captures |
|--------|---------|-----------------|
| Project creation rate | # new projects created / # users who see the feature | Initial interest and activation |
| Avg collaborators per project | Sum of unique contributors across all projects / total projects | Social dimension -- are people actually inviting friends? |
| Project completion rate | # projects published / # projects started | Whether the tool enables people to finish, not just start |
| D7 retention | # users active on day 7 / # users who created or joined a project on day 0 | Stickiness -- are people coming back to their projects? |
| Time-to-first-invite | Median time from project creation to first collaborator invite sent | How quickly the social loop kicks in |

**Guardrail Metrics:**

| Metric | Formula | What it captures |
|--------|---------|-----------------|
| News Feed engagement | DAU actions on Feed (likes, comments, shares) pre vs. post launch | Ensure the new feature is not cannibalizing core Facebook engagement |
| Content quality reports | # flagged or reported videos from collaborative projects / total published projects | Ensure collaborative creation is not producing low-quality or policy-violating content |
| Creator sentiment (NPS) | Survey-based NPS of users who completed a project | Ensure the experience is actually enjoyable, not frustrating |

---

## 9. Risks and Launch Approach

**Risks:**

- **Adoption risk** -- This requires behavior change. People are used to creating content alone. Getting them to shift to collaborative creation needs a strong onboarding flow and clear value demonstration.
- **Content quality** -- Collaborative projects with amateur creators may produce low-quality content that floods the Feed and degrades the experience for consumers.
- **Competition from TikTok/YouTube** -- Both platforms are investing heavily in creator tools. TikTok's duets and stitches are lightweight collaboration. If they move toward richer collaboration features, Facebook's window narrows.
- **Engineering complexity** -- Building a real-time collaborative video editing workspace is a massive technical lift. Scoping too ambitiously could lead to a half-baked V1.
- **Cold start** -- The feature only works if you have friends who also want to create. Early adopters may not find enough willing collaborators.

**Launch Approach:**

1. **Phase 1 -- Creator Groups (Month 1-3):** Launch genre-based creator groups with project boards, feedback threads, and collaborator matching. This is low-complexity, builds community, and generates signal on who wants to create together. Test in US and Brazil.
2. **Phase 2 -- Lightweight Collaboration (Month 4-6):** Add shared project spaces within Groups -- simple asset sharing, role assignment, and a shared timeline. Not full video editing, just coordination. Invite-only beta with the most active creator groups from Phase 1.
3. **Phase 3 -- Full Collaborative Creation (Month 7-12):** Roll out the full workspace with integrated editing tools (likely through partnerships with existing video editing platforms). Open to all users. Promote completed collaborative projects in Feed to drive awareness.
4. **Kill criteria:** If Phase 1 creator groups show < 5% weekly active rate after 8 weeks, or if < 10% of group members express interest in collaborative projects, reassess the thesis before investing in Phase 2.

---

## Wrap-Up

Three things make this answer work:

1. **Choosing everyday creators over Hollywood/Indie is the right strategic lane.** Facebook should not compete for professional content. It should make creation social.
2. **Loneliness as the pain point is unexpected and defensible.** Most candidates pick "audience reach" which is generic. Loneliness is specific, emotional, and uniquely addressable with Facebook's social graph.
3. **Collaborative movie creation is a natural extension of what people already do on Facebook.** They already share photos, plan events, and coordinate in groups. Adding a creative project layer on top of that is a logical step. No other platform has the social graph + communication tools + groups infrastructure to pull this off.
