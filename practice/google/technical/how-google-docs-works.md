# How does Google Docs work?

## The answer in one breath

When I type a letter in Google Docs, it shows up on my screen instantly, goes to a server that owns that document, and the server puts every person's edits into one agreed order and sends them out to everyone else. The hard problem is two people editing the same sentence at once, and Docs solves it with operational transformation: when two edits collide, the server adjusts one so it still means what its author intended. The PM calls are speed versus certainty, how much offline editing to allow, and what an AI co-author may touch, because Gemini is now the slowest, biggest editor in the room.

---

## 1. What the user does

Priya and Sam have the same doc open on different laptops. Priya types "!" at the end of "Hello world" while Sam types "big " in the middle. Both expect their change to appear instantly, and both expect to end up with the same document.

---

## 2. The boxes it passes through

```
Priya's browser --> Docs front end --> Collaboration server --> Storage
 (applies edit       (keeps an open     (one per document:      (log of every
  locally first)      connection)        orders + transforms)    edit + snapshots)
                                                |
                                                v
                                         Sam's browser
                                  (receives the edit, adjusts it
                                   against his own pending edits)
```

| Box | What it does, plainly |
|---|---|
| **The browser** | Holds a full copy of the document. Applies my keystroke immediately, then sends a small instruction: "insert '!' at position 11, based on version 42." |
| **The open connection** | A long-lived connection, so edits flow both ways in a fraction of a second. |
| **Collaboration server** | One authority per document. It orders everyone's edits, fixes any that collided, stamps each with a version number, and broadcasts them. |
| **Storage** | Saves the list of edits, plus snapshots now and then so opening the file doesn't mean replaying a year of edits. That list is why Version History comes almost for free. |

One practitioner detail: each browser keeps at most one batch of edits in flight and buffers new keystrokes until the server confirms it. Only one unconfirmed batch ever needs reconciling.

---

## 3. The one hard problem: two people, one sentence

The document says `Hello world` (11 characters). Both edits start from that same version.

- Priya: insert "!" at position 11 (the end).
- Sam: insert "big " at position 6.

Say Sam's edit reaches the server first. The document is now `Hello big world`, which is 15 characters. If the server applies Priya's edit as written, "!" lands at position 11, and we get `Hello big w!orld`. Priya's intent was "end of the sentence," and the naive version breaks it.

**Operational transformation (what Docs uses).** The server sees Priya's edit was based on an older version, checks what happened since (Sam inserted 4 characters before her spot), and shifts her edit from 11 to 15: `Hello big world!`. Sam's browser does the mirror-image math. Everyone converges, and both intents survive. Deletes, formatting, and comments each need their own transform rules, and getting every pair right is the notoriously fiddly part.

**CRDTs (the alternative).** Every character gets a permanent unique ID, and an insert says "put '!' after character x." Because edits point at IDs, not shifting positions, they can be applied in any order and land in the same place, with no central server. Libraries like Yjs and Automerge work this way.

| | Operational transformation | CRDTs |
|---|---|---|
| Needs a central server? | Yes, it decides the order | No, works peer to peer and offline |
| Memory cost | Low, plain text | Higher, every character carries an ID, and deleted ones often linger as markers |
| Fit for Google | Strong. Google has servers everywhere, and a server is the authority anyway for sharing and permissions | Better for local-first apps and long offline edits |

The line I'd say in the room: neither one understands meaning. If Priya and Sam each rewrite the same sentence, both algorithms will merge them into something nobody wrote. Docs' real defense is social: colored cursors and name flags show where others are typing, which prevents most collisions before the algorithm has to fix them.

---

## 4. Trade-offs a PM decides

| Decision | Option A | Option B | My default |
|---|---|---|---|
| Speed vs certainty | Show my edit instantly, fix later if it collides | Wait for the server before showing it | Instant. Typing lag kills the product |
| Offline editing | Allow long offline sessions | Short offline only | Allow it, but flag a long offline gap because the merge may read oddly |
| Document size | Let docs grow without limit | Cap it | Cap it. Docs caps around 1 million characters because replaying and transforming gets slow |
| Editors at once | Unlimited | Cap live editors | Cap (Docs allows about 100 at once), since every editor adds edits each browser must reconcile |

---

## 5. Why it matters to the product

The algorithm is the product. Before Docs, collaboration meant emailing `plan_v3_final_FINAL.docx`. Real-time editing that never loses a keystroke is why teams moved to Workspace. If a merge ever silently eats someone's paragraph, trust in the whole category is gone.

---

## 6. Wild card: Gemini as a third collaborator

Gemini in Docs breaks an assumption the system was built on: that editors type a few characters at a time. A model rewriting a section takes seconds and produces hundreds of characters, based on a version that is stale by the time it finishes, because the humans kept typing.

How I'd design for it:
- **AI edits land as suggestions, never direct edits.** Suggestion mode already exists, so the human stays the author.
- **Anchor the AI's work to a range, not positions.** If Sam types above the paragraph mid-rewrite, the range shifts with his edits, using the same transform logic.
- **Give the AI a visible cursor.** "Gemini is editing this paragraph" reuses the social trick that prevents human collisions.

The bolder version: Gemini streams its edits live like a person typing, so you can watch it work and grab the wheel mid-sentence. I'd ship suggestions first, since they're safe with today's system, and test the live cursor with power users.

---

## Likely follow-ups

- **Why not CRDTs, since they're newer?** Docs needs a central server anyway for permissions, sharing, and comments, so the main CRDT advantage buys little, and OT is lighter on memory. Figma, by comparison, uses a CRDT-inspired design that still keeps a central server.
- **What if I edit offline for a day?** My edits queue locally and replay on reconnect, transformed against everything that happened meanwhile. It converges but may not read well, so I'd show a "review what changed" view after a long gap.

## Connect to my shipped work

The offline half is close to a call I made on Record in M365 Copilot: recording works with no connection, saves locally, and uploads when the phone reconnects. It was an enterprise requirement for field and transit use, and a real difference from ChatGPT and Granola, which needed a live connection at capture. Same principle as Docs: never make the user wait on the network to do what they came to do.
