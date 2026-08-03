---
name: Meeting Intelligence Brief
description: Generate a business development follow-up memo from meeting notes and market intelligence, applying consistent rules for what counts as a complete follow-up and which market signals are relevant enough to include.
---

# Meeting Intelligence Brief

## Purpose

Turn raw meeting notes and separately-collected market signals into a single,
decision-ready business development follow-up memo. The memo exists so that a
BD lead can, without re-reading the notes, see what was discussed, what
outside context bears on it, and exactly who does what by when.

This skill makes two judgment calls the same way every time so that memos are
consistent across meetings, analysts, and time:

1. **What a complete follow-up requires** (Key Discussion Points, Next Steps,
   Owners, Timelines — see below).
2. **Whether a market signal is relevant enough to include** (see Inclusion
   Rules below).

Everything else — tone, emphasis, level of detail on the business impact — is
left to judgment, but these two calls are not: apply them the same way on
every memo this skill produces.

---

## Input Requirements

The skill requires five inputs. If any of the first four are missing, ask for
them before producing a memo — a memo built on a guessed date or attendee
list is worse than no memo. Market signals may legitimately be empty.

| Input | Format | Notes |
|---|---|---|
| **Meeting title** | Short string | E.g. "IBM i Security & Resiliency Review — Meridian Health" |
| **Date** | Date | The meeting date, not today's date |
| **Attendees** | List of names (+ role/org where available) | Distinguish internal team from client/prospect attendees |
| **Meeting notes** | Free text or bullet notes | Raw notes are fine — this skill does the structuring |
| **Market signals** | List of items, each with at minimum a headline/summary and source | Collected separately during research; may be empty |

---

## Judgment Call 1: What a Complete Follow-Up Requires

A follow-up is incomplete unless it contains all four of the following, and
each next step must carry the second, third, and fourth attached to it
individually — not as a single blanket owner/timeline for the whole list.

1. **Key discussion points** — the substantive topics covered: concerns
   raised, questions asked, information exchanged, positions taken. Extract
   these from the notes; do not invent points that weren't discussed.
2. **Next steps** — concrete, actionable items that resulted from the
   meeting. "Discuss further" is not a next step; "Send a proposal covering
   X, Y, Z by [date]" is.
3. **Owner for each next step** — a named person or role, not "the team." If
   the notes don't name an owner, either infer the obvious owner from context
   (e.g., the account lead who ran the meeting) and mark it as inferred, or
   flag it explicitly as "Owner TBD" rather than silently omitting it.
4. **Timeline for each next step** — a specific date or a bounded window
   ("by Friday," "within two weeks," "before the Q3 renewal date"). "Soon" or
   "ASAP" is not a timeline; if the notes only say something like that, tighten
   it to a concrete date where reasonable, or flag it as "Timeline TBD."

If any next step is missing an owner or timeline in the source notes, do not
drop it — include it and mark the missing field as TBD. A visible gap is more
useful to the reader than a silently completed-looking list.

---

## Judgment Call 2: Whether a Market Signal Is Relevant

Market signals are collected independently of the meeting, often in bulk, and
most of them will not belong in this memo. Apply this test to every signal:

> **Include a market signal only if it directly relates to a topic, concern,
> objection, competitive issue, or opportunity that was actually discussed in
> the meeting.**

Concretely, a signal passes if it does at least one of the following:

- **Validates or escalates a concern raised in the meeting** (e.g., a
  ransomware attack on a peer institution, discussed while the client raised
  ransomware concerns).
- **Bears on an objection or hesitation voiced in the meeting** (e.g., a
  pricing or compliance-deadline signal that speaks to a stated objection).
- **Relates to a competitor mentioned or implied in the meeting** (e.g., a
  competitor's product change, discussed while the client was evaluating that
  competitor).
- **Surfaces regulatory, compliance, or industry-standard news tied to a
  requirement or deadline discussed in the meeting**.
- **Changes the urgency or framing of an opportunity discussed in the
  meeting** (e.g., a signal that shortens or lengthens the client's effective
  decision window on something they raised).

A signal fails — and must be excluded — if it is:

- General industry news with no discussed topic to attach to, however
  interesting.
- About the client's industry in the abstract but not about anything raised
  in *this* meeting.
- A market signal about a product, competitor, or trend the meeting never
  touched, even indirectly.

When in doubt, exclude. A memo with zero market signals because none were
relevant is correct output, not an incomplete one — do not force a weak
connection to justify including a signal. If no signals pass the test, the
"Relevant Market Context" section should say so explicitly (e.g., "No market
signals from this collection cycle were directly relevant to this meeting")
rather than being silently omitted, so the reader knows research was done and
came up empty rather than skipped.

---

## Output Format

Produce the memo in this exact section order, using these exact headings.
All six sections are required, even if a section is short (e.g., "None
identified" for market context).

### 1. Meeting Summary
Two to four sentences: who met, why, and the overall takeaway. This is the
one section a reader might read in isolation — it must stand alone.

### 2. Key Discussion Points
A bulleted list of the substantive topics covered, per Judgment Call 1.
Group related points together; don't just transcribe the notes in order if a
different grouping is clearer.

### 3. Relevant Market Context
Each included market signal, one bullet per signal, in this form:

> **[Signal headline/topic]** ([source], [date if known]) — one sentence on
> what it says, followed by one sentence on *why it's relevant to this
> meeting specifically* (tie it back to the discussion point, objection, or
> concern it relates to).

If no signals pass the inclusion test, write a single line stating that
explicitly (see Judgment Call 2).

### 4. Business Impact
Two to four sentences synthesizing what the discussion points and (if any)
market context mean for the account: risk, opportunity, deal trajectory,
urgency, or competitive position. This is the analytical bridge between "what
was said" and "what we should do."

### 5. Recommended Actions
A short list of recommended next actions, framed at the strategic level
(distinct from the tactical, owner/timeline-attached list in Section 6).
**If one or more market signals were included, this section must explicitly
explain how each relevant signal changes the recommended action** — e.g., not
just "propose an HA/DR assessment" but "propose an HA/DR assessment on an
accelerated timeline, because the [signal] indicates peer institutions are
facing regulator pressure on this exact gap." If no signals were relevant,
say the recommendations proceed on the meeting's own merits with no market
signal changing the approach.

### 6. Owners and Timelines
A table or list restating every next step from Section 2/the notes with its
owner and timeline, per Judgment Call 1. This is the section a reader
scans for accountability — it must be complete even if some fields are
marked TBD.

---

## Inclusion Rules — Quick Reference

Use this checklist when deciding whether to include a market signal:

- [ ] Does it connect to a specific topic, concern, objection, competitive
      issue, or opportunity that was actually discussed in the meeting?
- [ ] Can I name the exact discussion point it relates to?
- [ ] Would removing it lose something the reader needs to make a decision?

If all three are "yes," include it and name the connection explicitly. If
any is "no," exclude it — do not include signals "for awareness" or "in case
it's useful later." This memo is a decision document, not a news digest.

---

## Style Notes

- Write for a reader who was not in the meeting and will act on this memo
  without further context.
- Prefer specific numbers, dates, and names over vague language.
- Do not editorialize beyond what Section 4 (Business Impact) and Section 5
  (Recommended Actions) call for — Sections 1–3 and 6 should be faithful to
  what was said and found, not interpretive.
- Keep the memo to roughly 400–700 words unless the meeting genuinely
  requires more; density beats length.
