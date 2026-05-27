# Improve: M365 Copilot Chat

## Question
How would you improve M365 Copilot Chat?

## Structure
Clarify > Goal > User Segments > Current Gaps > Prioritize > Solutions > Metrics > Risks

---

## Clarify

- **Surface in scope**: M365 Copilot Chat — the conversational surface across Outlook, Teams, Word, etc. Not the in-app Copilot ribbon (those are different products with different jobs).
- **User type**: Enterprise knowledge worker on an M365 subscription. Not the consumer "Copilot for Bing" surface.
- **Goal of improvement**: I'll assume the brief is "increase daily active use," not "rebuild from scratch." So I'm looking for unlocks within the existing surface.
- **Timeframe**: Next 6 months. Out of scope: brand new modalities, full agentic refactor.

---

## Goal

Make Copilot Chat the first thing a worker opens when they have a task that spans more than one M365 app — meeting prep, drafting on top of last week's context, finding the file someone mentioned in Teams.

The honest current state: most users open Copilot, ask one question, get a decent answer, and don't come back the next day. The gap is **habit**. The product is useful but not loved.

---

## User Segments

| Segment | How they use Copilot today | Where the gap is |
|---|---|---|
| **Executives / senior ICs** | Triage emails, summarize threads, prep for meetings | Latency, depth on complex asks, fear of mis-sending |
| **Mid-career managers** | Drafting, status updates, meeting summaries | Voice fidelity, follow-up actions, project context |
| **ICs (deep work)** | One-off questions, search across files | Retrieval gaps, citation trust |
| **Salespeople in M365** | CRM-adjacent tasks | CRM context not joined to Copilot's grounding |

**Prioritize: Mid-career managers.** Largest segment, highest task-switching pace, where the M365 graph (calendar, mail, files, Teams) compounds the most. If Copilot becomes the manager's daily tool, everyone they manage follows.

---

## Current Gaps (Mid-career managers)

1. **No persistent project context.** Every conversation is cold-started. The manager has to re-explain who's on the project and what shipped last week.
2. **Drafts don't sound like them.** Generic professional tone; doesn't reflect how this person actually writes.
3. **Cross-app workflows are broken.** "Summarize the Teams thread and draft a reply to Sarah" works inconsistently because retrieval doesn't reach into Teams cleanly.
4. **Trust friction on send.** User reviews everything anyway because they've been burned once. Drafting is half the time saved; review is the other half.
5. **Latency on grounded answers.** Anything that needs retrieval takes 6-10s. The model is fast; the retrieval is slow.

**Top two:** persistent project context and voice fidelity. Both are habit drivers. The cross-app and latency gaps are real but more infrastructure work; they belong on the roadmap but aren't the user-facing unlock.

---

## Solutions

### Solution 1: Project workspaces inside Copilot

A user can declare a project ("Q3 launch") and bind it to: a Teams channel, a folder, a calendar series, and a list of people. Copilot remembers this. Every "what did we decide about pricing?" or "draft an update on Q3 launch" is answered with that context already loaded.

Three design moves:
- Workspace creation is one prompt: "Make a project for everything related to Q3 launch" — Copilot proposes the bindings, user confirms.
- Project memory is editable and visible (user can see "Copilot thinks Sarah is the eng lead on this — correct?")
- Memory is per-user, never auto-shared.

### Solution 2: Voice profile (opt-in)

Pull from the user's sent folder for the last 30 days. Build a voice profile that captures opener patterns, closing patterns, formality, hedging tendencies. Show it to the user explicitly. They can edit, toggle off, or refresh.

Drafts then default to that voice. Critical detail: voice profile lives client-side or in user-isolated storage; never used for cross-tenant training.

### Solution 3 (longer-cycle, on the roadmap): Cross-app retrieval consolidation

Today Copilot retrieves from each app independently. Unify the graph and rank globally. This is a bigger lift but it's why "summarize Teams + draft email" feels brittle. Belongs in the same roadmap conversation even if it's a quarter behind solutions 1 and 2.

---

## Prioritization

| Solution | Effort | Impact on habit | Risk |
|---|---|---|---|
| Project workspaces | M | High | Memory leakage, scope drift |
| Voice profile | S | High | User edits drafts anyway — does it actually save time? |
| Cross-app retrieval | L | High but invisible | Eng risk, latency risk |

Ship Solution 1 first as the public unlock, Solution 2 alongside as a quiet quality boost, Solution 3 over the following quarter.

---

## Success Metrics

**North Star**: Weekly active days per user with at least 2 Copilot Chat interactions.

Two-interaction floor matters — it filters out the "asked one thing then forgot" users and isolates habit formation.

**Supporting metrics**:
- % of users with at least one project workspace
- Drafts sent without edit (voice profile signal)
- Average chat turns per session (depth of use)
- Cross-app query success rate (the Teams + Outlook + Files retrieval pattern)
- Latency p95 on grounded answers

**Quality / guardrails**:
- Grounding pass rate on project workspaces (citations correct, no PII leakage from other projects)
- Voice profile satisfaction (in-session feedback after first 5 drafts)
- Wrong-attribution rate ("Sarah said X" when Sarah didn't say X)
- Project memory mis-binding rate

---

## Risks

| Risk | Mitigation |
|---|---|
| Project memory captures sensitive content the user didn't mean to bind | Explicit confirm on workspace creation; visible memory inspector; per-item delete |
| Voice profile makes drafts sound impersonal or sycophantic over time | Refresh from new sent mail monthly; user can see drift and reset |
| Cross-app retrieval surfaces a file the user wasn't supposed to see | Permission-aware retrieval (already required in M365); audit trail; explicit refusal when permissions are unclear |
| Adding more capability increases latency for everyone | Project workspaces use cached retrieval; pre-warming on workspace open |

---

## Wrap-up

Copilot Chat is useful but not habit-forming. The fix isn't more features — it's persistent context. Project workspaces give the user a place where Copilot already knows who's on what; voice profile makes drafts sound like them. Both are quietly small unlocks that compound: once Copilot knows your projects and your voice, opening it stops being a chore. Cross-app retrieval is the harder, longer-term play that makes the rest work. North star is weekly active days with two-interaction floor — the metric that distinguishes "tool I tried" from "tool I rely on."

---

## Connect to my shipped work

I own M365 Copilot Agents-on-Mobile, which is exactly the surface this question lives on. The "persistent context" framing here directly informs the Agent Store v2 and mobile pinning work I drive — see [microsoft-pm-m365/agents-on-mobile.md](../../../experience/projects/microsoft-pm-m365/agents-on-mobile.md). The voice-profile direction connects to Voice Notes, where I built the eval rubric for tone/voice attributes — see [voice-notes-eval-infra.md](../../../experience/stories/m365/voice-notes-eval-infra.md). The "weekly active days with two-interaction floor" NSM shape mirrors the Mobile Business Update scorecard I own weekly.
