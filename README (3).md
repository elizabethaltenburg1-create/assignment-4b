# Meeting Intelligence Brief

A Claude Skill that turns raw meeting notes and separately-collected market
intelligence into a consistent, decision-ready business development
follow-up memo.

## What the Skill Does

Given a meeting title, date, attendees, meeting notes, and a list of market
signals gathered during research, the skill produces one Markdown memo with
six fixed sections: Meeting Summary, Key Discussion Points, Relevant Market
Context, Business Impact, Recommended Actions, and Owners and Timelines.

It makes two judgment calls the same way on every memo, so output is
consistent across meetings and analysts:

1. **What counts as a complete follow-up** — every next step must have a
   named owner and a concrete timeline, not just a description. Missing
   fields are marked "TBD" rather than silently dropped.
2. **Which market signals belong in the memo** — a signal is included only if
   it directly relates to a topic, concern, objection, competitive issue, or
   opportunity that was actually discussed in the meeting. Unrelated industry
   news is excluded, even if it's about the client's industry in general.

Where a market signal is included, the memo's Recommended Actions section
explicitly explains how that signal changes the recommended next step (e.g.
why it justifies a faster timeline, a different scope, or a different
framing) rather than just listing the signal as background color.

The full rules — inclusion criteria, output format, and what makes a
follow-up complete — are defined in [`meeting_intelligence_skill.md`](meeting_intelligence_skill.md).
See [`sample_output.md`](sample_output.md) for a worked example based on an
IBM i security, ransomware-preparedness, and HA/DR planning meeting.

## Files

| File | Purpose |
|---|---|
| `meeting_intelligence_skill.md` | The skill definition: input requirements, judgment-call rules, and output format. This is the system prompt used by the batch script, and the reference for anyone running the skill manually. |
| `generate_memos.py` | Batch script that reads meeting note files and produces one memo per meeting. |
| `sample_output.md` | An example memo, showing the expected structure and how a relevant market signal changes a recommendation. |
| `README.md` | This file. |

## Running the Batch Script

### Requirements

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...
```

### Input format

Create a directory of meeting note files, one JSON file per meeting:

```json
{
  "meeting_title": "IBM i Security & Resiliency Review — Meridian Health",
  "date": "2026-07-28",
  "attendees": [
    "Dana Whitfield (Account Lead, us)",
    "Priya Nandakumar (VP Infrastructure, Meridian Health)"
  ],
  "meeting_notes": "Free text or bullet-point notes from the meeting...",
  "market_signals": [
    {
      "headline": "Ransomware attack on a peer regional hospital system",
      "summary": "Attackers reached backup infrastructure because backups were not immutable...",
      "source": "Healthcare IT Security Bulletin",
      "date": "2026-07-15"
    }
  ]
}
```

`meeting_title`, `date`, `attendees`, and `meeting_notes` are required.
`market_signals` may be an empty list — the skill decides on its own whether
any of them are relevant enough to include.

### Run it

```bash
python generate_memos.py --input-dir meeting_notes --output-dir memos
```

Optional flags:

| Flag | Default | Purpose |
|---|---|---|
| `--input-dir` | `meeting_notes` | Directory containing one `.json` file per meeting |
| `--output-dir` | `memos` | Directory the generated `.md` memos are written to |
| `--skill-file` | `meeting_intelligence_skill.md` (next to the script) | Path to the skill instructions used as the system prompt |
| `--model` | `claude-opus-5` | Claude model to use |

The script processes every `.json` file in the input directory, writes one
Markdown memo per meeting (named after a slugified version of the meeting
title), and prints a summary of how many memos succeeded and failed. A
malformed or incomplete input file is skipped with an error message rather
than stopping the whole batch.

## Output Format

Every memo follows the same structure, defined in
`meeting_intelligence_skill.md`:

1. **Meeting Summary** — a short, standalone summary of who met, why, and the
   overall takeaway.
2. **Key Discussion Points** — the substantive topics actually covered.
3. **Relevant Market Context** — only market signals that pass the inclusion
   test, each tied explicitly back to the discussion point it relates to. If
   none qualify, the section says so rather than being omitted.
4. **Business Impact** — what the discussion and (if any) market context mean
   for the account: risk, opportunity, urgency, or competitive position.
5. **Recommended Actions** — strategic next actions. If a market signal was
   included, this section explains how that signal specifically changed the
   recommendation.
6. **Owners and Timelines** — every next step restated with a named owner and
   a concrete timeline (or explicitly marked TBD).

Output files are plain Markdown, so they render cleanly in most note tools,
wikis, and CRMs, and are easy to diff or template into email.
