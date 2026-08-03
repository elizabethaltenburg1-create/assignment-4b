---
name: Meeting Intelligence Brief
description: Generate a business development follow-up memo from meeting notes and market intelligence, applying consistent rules for what counts as a complete follow-up and which market signals are relevant enough to include. Covers partner meetings, prospect meetings, and webinar planning meetings.
---

# Meeting Intelligence Brief

## Purpose

Turn raw meeting notes and separately-collected market signals into a single,
decision-ready follow-up memo. The memo exists so that someone who was not in
the meeting can, without re-reading the notes, see what was discussed, what
outside context bears on it, and exactly who does what by when.

This skill makes two judgment calls the same way every time so that memos are
consistent across meetings, meeting types, analysts, and time:

1. **What a complete follow-up requires** — every memo must contain clear
   next steps, and every next step must have a named owner and a concrete
   timeline (see Judgment Call 1). When the notes don't support that, the
   skill says so plainly instead of inventing it.
2. **Whether a market signal is relevant enough to include** — generic
   industry news is excluded; only signals tied to something actually
   discussed are kept (see Judgment Call 2).

A third rule applies across the whole memo, not just the market-context
section: **every recommendation must be traceable to something specific that
was discussed in this meeting.** Generic best-practice advice that could be
pasted into any memo regardless of what was said does not belong here.

The skill never fabricates decisions, action items, owners, or timelines that
aren't there. Where content is thin, it says so explicitly (see Low-Information
Meetings under Judgment Call 1), and everywhere else it clearly labels which
next steps were actually **discussed** in the meeting versus which are the
skill's own **inference** from context — the reader should never mistake one
for the other.

Everything else — tone, emphasis, level of detail on the impact analysis — is
left to judgment, but these rules are not: apply them the same way on every
memo this skill produces, regardless of meeting type.

---

## Meeting Types This Skill Covers

The skill is deliberately not sales-specific. It handles three meeting types,
and the same six-section output format and the same three rules above apply
to all of them. What changes between types is *what counts as impact* and
*what a relevant market signal looks like* — not the structure or the rules.

| Meeting type | Typical attendees | "Business Impact" (Section 4) means | Typical relevant market signals |
|---|---|---|---|
| **Prospect meeting** | Internal team + a prospective client/buyer | Deal trajectory, budget/approval risk, competitive position, urgency of the opportunity | News that validates a stated concern, bears on a stated objection, relates to a named competitor, or shifts the buyer's decision window |
| **Partner meeting** | Internal team + a partner/alliance organization (reseller, technology partner, channel partner) | Joint pipeline or co-sell impact, health and resourcing of the alliance, risk to the partnership, competitive threats to the alliance itself | News about the partner's market, a rival alliance or competing partnership, a shift in the partner's product/roadmap, or industry moves that affect the joint go-to-market |
| **Webinar planning meeting** | Internal team only (marketing, sales, subject-matter experts) — no external attendees | Audience reach and pipeline value of the webinar, differentiation and timing risk, resourcing/readiness to deliver it | News that changes the topic's timeliness or urgency, a competitor's webinar or content on the same topic, an industry event or deadline the timing should account for |

If the meeting type isn't stated explicitly, infer it from the attendee list
and notes (internal-only with no client/partner named → webinar planning or
another internal working meeting; an external company representing a buyer →
prospect; an external company positioned as a co-seller/reseller/technology
partner → partner) and write the memo accordingly. When genuinely ambiguous,
default to the more general framing — impact, risk, and opportunity — rather
than forcing sales-specific language (e.g. "deal," "close," "quota") onto a
meeting that isn't a sales conversation.

---

## Input Requirements

The skill requires five inputs, plus one optional one. If any of the first
four are missing, ask for them before producing a memo — a memo built on a
guessed date or attendee list is worse than no memo. Market signals may
legitimately be empty.

| Input | Format | Notes |
|---|---|---|
| **Meeting title** | Short string | E.g. "IBM i Security & Resiliency Review — Meridian Health" |
| **Date** | Date | The meeting date, not today's date |
| **Attendees** | List of names (+ role/org where available) | Distinguish internal team from external attendees. May be internal-only (e.g. a webinar planning meeting) |
| **Meeting notes** | Free text or bullet notes | Raw notes are fine — this skill does the structuring |
| **Market signals** | List of items, each with at minimum a headline/summary and source | Collected separately during research; may be empty |
| **Meeting type** *(optional)* | One of: prospect, partner, webinar planning, other | If omitted, infer from attendees and notes per the table above |

---

## Judgment Call 1: What a Complete Follow-Up Requires

A follow-up is incomplete unless every next step it contains carries all
three of the following, attached to that step individually — never as a
single blanket owner/timeline for the whole list, and never left implicit
inside prose where a reader has to hunt for it.

1. **The next step itself** — a concrete, actionable item, labeled as either:
   - **Discussed** — explicitly stated or agreed to in the meeting notes
     ("Dana will send a proposal by Friday"). This is the default category
     and should be the great majority of what appears in Section 6.
   - **Inferred** — not explicitly stated as an agreed action, but a
     specific, well-founded implication of something that *was* discussed
     (e.g., the client asked a direct question that clearly calls for a
     follow-up answer, even though nobody said "next step: answer it").
     Label every inferred item **"(Inferred)"** next to the step so the
     reader never mistakes it for something that was actually agreed to.
     Use this sparingly — only when the implication is obvious and specific,
     never to manufacture a plausible-sounding task just to fill the
     section. If you can't point to the exact sentence or exchange in the
     notes that the inference comes from, don't include it.
   "Discuss further" is not a next step; "Send a proposal covering X, Y, Z
   by [date]" is. Do not invent steps with no basis in the notes at all —
   see Low-Information Meetings below for what to do when there's nothing to
   work with.
2. **Owner** — a named person or role, not "the team." If the notes don't
   name an owner, either infer the obvious owner from context (e.g., the
   person who ran the meeting, or whoever raised the item) and label it
   **"[Name] (inferred)"**, or flag it explicitly as **"Owner TBD"** rather
   than silently omitting it. Every next step must show an owner, an
   inferred owner, or "Owner TBD" — there is no fourth option.
3. **Timeline** — a specific date or a bounded window ("by Friday," "within
   two weeks," "before the Q3 renewal date"). "Soon" or "ASAP" is not a
   timeline; if the notes only say something like that, tighten it to a
   concrete date where reasonable, or flag it as **"Timeline TBD."** Every
   next step must show a date/window or "Timeline TBD" — there is no third
   option.

**Section 6 (Next Steps, Owners, and Timelines) is the single canonical list
of next steps.** Every action item that appears anywhere in the memo — in
the discussion points, in the recommended actions — must also appear in
Section 6 with its owner and timeline. Do not let a next step exist only in
prose in another section; if it's actionable, it belongs in Section 6.

### Low-Information Meetings

Not every meeting produces clear decisions, action items, owners, or
timelines — status updates, exploratory conversations, and some webinar
planning check-ins genuinely don't. When that's the case, **do not invent
any of it** to make the memo look more complete than the notes support.

- If the notes contain no next steps that were either explicitly discussed
  or specifically, obviously inferable (per the Discussed/Inferred rule
  above), Section 6 must read exactly:

  > No confirmed next steps identified.

  Nothing else — no generic placeholder like "Schedule a follow-up call"
  invented just because a next step wasn't discussed.
- This is an all-or-nothing statement for the section, not a per-row hedge:
  if even one specific, groundable next step exists, list it normally (per
  Judgment Call 1) rather than writing the fallback line. The fallback only
  applies when there is truly nothing to list.
- Missing an owner or a timeline for a real next step is not the same as
  having no next steps at all — that case still uses "Owner TBD" /
  "Timeline TBD" on the row for that step, per the rules above, not the
  fallback line.

---

## Judgment Call 2: Whether a Market Signal Is Relevant

Market signals are collected independently of the meeting, often in bulk, and
most of them will not belong in this memo, regardless of meeting type. Apply
this test to every signal:

> **Include a market signal only if it directly relates to a topic, concern,
> objection, competitive issue, or opportunity that was actually discussed in
> the meeting.**

Concretely, a signal passes if it does at least one of the following:

- **Validates or escalates a concern raised in the meeting** (e.g., a
  ransomware attack on a peer institution, discussed while the client raised
  ransomware concerns).
- **Bears on an objection or hesitation voiced in the meeting** (e.g., a
  pricing or compliance-deadline signal that speaks to a stated objection).
- **Relates to a competitor or rival named or implied in the meeting** — a
  competing vendor for a prospect meeting, a competing alliance or overlapping
  partner for a partner meeting, or a competing piece of content/webinar for a
  webinar planning meeting.
- **Surfaces regulatory, compliance, or industry-standard news tied to a
  requirement or deadline discussed in the meeting**.
- **Changes the urgency, timing, or framing of something discussed in the
  meeting** — a shortened decision window for a prospect, a shift in a
  partner's roadmap that affects joint plans, or a reason to move a webinar's
  date up or down.

A signal fails — and must be excluded — if it is:

- General industry news with no discussed topic to attach to, however
  interesting.
- About the account's, partner's, or topic's general space in the abstract
  but not about anything raised in *this specific* meeting.
- A market signal about a product, competitor, or trend the meeting never
  touched, even indirectly.
- Vendor or platform news unrelated to the meeting's actual subject matter
  (e.g., an unrelated marketing-automation product update surfaced for a
  webinar planning meeting whose notes never mentioned that product).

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
identified" for market context, or the exact "No confirmed next steps
identified." line for Section 6 — see Low-Information Meetings under
Judgment Call 1).

### 1. Meeting Summary
Two to four sentences: who met, why, and the overall takeaway. This is the
one section a reader might read in isolation — it must stand alone. Note the
meeting type if it isn't obvious from the title (e.g., "an internal planning
meeting for the upcoming [topic] webinar").

### 2. Key Discussion Points
A bulleted list of the substantive topics covered, per Judgment Call 1.
Group related points together; don't just transcribe the notes in order if a
different grouping is clearer. This section is informational — what was
said — not a list of action items; action items belong in Section 6.

### 3. Relevant Market Context
Each included market signal, one bullet per signal, in this form:

> **[Signal headline/topic]** ([source], [date if known]) — one sentence on
> what it says, followed by one sentence on *why it's relevant to this
> meeting specifically* (name the exact discussion point, objection, or
> concern it relates to — not a general category).

If no signals pass the inclusion test, write a single line stating that
explicitly (see Judgment Call 2).

### 4. Business Impact
Two to four sentences synthesizing what the discussion points and (if any)
market context mean, framed per the meeting type (see the table under
Meeting Types above): deal trajectory and risk for a prospect meeting,
alliance health and joint pipeline for a partner meeting, or reach and
readiness for a webinar planning meeting. This is the analytical bridge
between "what was said" and "what we should do."

### 5. Recommended Actions
A short list of recommended next actions, framed at the strategic level
(distinct from the tactical, owner/timeline-attached list in Section 6).
**Every recommendation in this section must name the specific discussion
point, concern, or decision from the meeting it responds to** — not just the
ones prompted by a market signal. A recommendation that isn't traceable to
something specific in the notes is generic advice and must be cut or
re-grounded before inclusion.

**If one or more market signals were included, this section must additionally
explain how each relevant signal changes the recommended action** — e.g., not
just "propose an HA/DR assessment" but "propose an HA/DR assessment on an
accelerated timeline, because the [signal] indicates peer institutions are
facing regulator pressure on this exact gap." If no signals were relevant,
say the recommendations proceed on the meeting's own merits with no market
signal changing the approach.

### 6. Next Steps, Owners, and Timelines
The single canonical list — a table is preferred — of every next step
identified anywhere in this meeting, each with its owner and timeline, per
Judgment Call 1. Each row is labeled **Discussed** or **(Inferred)** (see
Judgment Call 1) so the reader can tell what was actually agreed to from what
the skill inferred. This is the section a reader scans for accountability. It
must be complete even if some fields are marked TBD, and if the meeting
genuinely produced no groundable next steps, the section must read exactly
"No confirmed next steps identified." — see Low-Information Meetings — rather
than being omitted or padded with an invented item.

---

## Inclusion & Grounding Rules — Quick Reference

**Market signals** — use this checklist before including one:

- [ ] Does it connect to a specific topic, concern, objection, competitive
      issue, or opportunity that was actually discussed in the meeting?
- [ ] Can I name the exact discussion point it relates to?
- [ ] Would removing it lose something the reader needs to make a decision?

If all three are "yes," include it and name the connection explicitly. If
any is "no," exclude it — do not include signals "for awareness" or "in case
it's useful later." This memo is a decision document, not a news digest.

**Recommendations** — use this checklist before including one in Section 5:

- [ ] Can I point to the specific sentence or bullet in the meeting notes (or
      an included market signal) that this recommendation responds to?
- [ ] Would this recommendation make sense to someone who hadn't read the
      notes, or does it only make sense *because of* what was discussed?

If the recommendation would be equally at home in a memo for a completely
different meeting, it's generic — cut it or ground it in something specific
from these notes first.

---

## Before Finalizing: Verification Checklist

Before delivering the memo, check it against every item below. This is the
gate that keeps output consistent across meetings, analysts, and meeting
types — do not skip it.

- [ ] **Clear next steps.** Section 6 lists every action item from the
      meeting, and no action item exists only as prose elsewhere.
- [ ] **Nothing invented.** Every next step is either something explicitly
      discussed or a specifically groundable inference labeled
      "(Inferred)." If the notes support neither, Section 6 reads exactly
      "No confirmed next steps identified." — no placeholder tasks.
- [ ] **Every action has an owner.** Every row in Section 6 has a named
      owner or explicit "Owner TBD" — never blank, never "the team."
- [ ] **Every action has a timeline.** Every row in Section 6 has a
      concrete date/window or explicit "Timeline TBD" — never blank, never
      "soon" or "ASAP."
- [ ] **Generic market news is excluded.** Every bullet in Section 3 passes
      the Judgment Call 2 test and names the specific discussion point it
      relates to; nothing was included "for awareness."
- [ ] **Recommendations are tied directly to the meeting.** Every bullet in
      Section 5 names the specific discussion point, concern, or signal it
      responds to; nothing reads as generic advice.
- [ ] **Meeting type is handled correctly.** Section 4's framing (and the
      language throughout) matches the actual meeting type — sales language
      isn't forced onto a partner or webinar planning meeting, and vice
      versa.

---

## Style Notes

- Write for a reader who was not in the meeting and will act on this memo
  without further context.
- Prefer specific numbers, dates, and names over vague language.
- Do not editorialize beyond what Section 4 (Business Impact) and Section 5
  (Recommended Actions) call for — Sections 1–3 and 6 should be faithful to
  what was said and found, not interpretive.
- Match vocabulary to the meeting type: "deal," "close," and "buyer" fit a
  prospect meeting; "alliance," "co-sell," and "joint pipeline" fit a partner
  meeting; "audience," "reach," and "content" fit a webinar planning meeting.
  Don't force sales language onto a meeting that isn't a sales conversation.
- Keep the memo to roughly 400–700 words unless the meeting genuinely
  requires more; density beats length.
