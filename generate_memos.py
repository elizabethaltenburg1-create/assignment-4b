#!/usr/bin/env python3
"""Batch-generate Meeting Intelligence Brief memos from meeting note files.

Reads one JSON file per meeting from an input directory, sends each one to
Claude with the Meeting Intelligence Brief skill instructions as the system
prompt, and writes one Markdown memo per meeting to an output directory.

Usage:
    export ANTHROPIC_API_KEY=sk-ant-...
    python generate_memos.py --input-dir meeting_notes --output-dir memos

Each input file must be a JSON object shaped like:

    {
      "meeting_title": "IBM i Security & Resiliency Review — Meridian Health",
      "date": "2026-07-28",
      "attendees": ["Dana Whitfield (Account Lead)", "Priya Nandakumar (VP Infrastructure, Meridian Health)"],
      "meeting_notes": "Free text or bullet notes from the meeting...",
      "market_signals": [
        {
          "headline": "Ransomware attack on a peer regional hospital system",
          "summary": "Attackers reached backup infrastructure because backups were not immutable...",
          "source": "Healthcare IT Security Bulletin",
          "date": "2026-07-15"
        }
      ]
    }

"market_signals" may be an empty list — the skill decides relevance itself.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import anthropic

DEFAULT_MODEL = "claude-opus-5"
DEFAULT_MAX_TOKENS = 4096


def load_skill_instructions(skill_file: Path) -> str:
    if not skill_file.exists():
        raise FileNotFoundError(
            f"Skill instructions file not found: {skill_file}. "
            "Pass --skill-file to point at meeting_intelligence_skill.md."
        )
    return skill_file.read_text(encoding="utf-8")


def load_meeting(input_file: Path) -> dict:
    with open(input_file, encoding="utf-8") as f:
        data = json.load(f)

    missing = [
        key
        for key in ("meeting_title", "date", "attendees", "meeting_notes")
        if not data.get(key)
    ]
    if missing:
        raise ValueError(f"{input_file.name} is missing required field(s): {', '.join(missing)}")

    data.setdefault("market_signals", [])
    return data


def format_market_signals(signals: list) -> str:
    if not signals:
        return "(none collected for this meeting)"
    lines = []
    for i, signal in enumerate(signals, start=1):
        headline = signal.get("headline") or signal.get("title") or "(untitled signal)"
        summary = signal.get("summary", "")
        source = signal.get("source", "unknown source")
        date = signal.get("date", "date unknown")
        lines.append(f"{i}. {headline} ({source}, {date})\n   {summary}")
    return "\n".join(lines)


def format_attendees(attendees) -> str:
    if isinstance(attendees, list):
        return "\n".join(f"- {a}" for a in attendees)
    return str(attendees)


def build_user_message(meeting: dict) -> str:
    return f"""Generate a Meeting Intelligence Brief follow-up memo for the meeting below.
Apply the skill's inclusion rules for market signals and its requirements for
a complete follow-up (key discussion points, next steps, owners, timelines)
exactly as specified. Follow the six-section output format exactly.

MEETING TITLE:
{meeting['meeting_title']}

DATE:
{meeting['date']}

ATTENDEES:
{format_attendees(meeting['attendees'])}

MEETING NOTES:
{meeting['meeting_notes']}

MARKET SIGNALS COLLECTED DURING RESEARCH:
{format_market_signals(meeting['market_signals'])}
"""


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "meeting"


def generate_memo(client: anthropic.Anthropic, model: str, skill_instructions: str, meeting: dict) -> str:
    response = client.messages.create(
        model=model,
        max_tokens=DEFAULT_MAX_TOKENS,
        system=skill_instructions,
        messages=[{"role": "user", "content": build_user_message(meeting)}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input-dir", type=Path, default=Path("meeting_notes"), help="Directory of meeting note JSON files (default: meeting_notes)")
    parser.add_argument("--output-dir", type=Path, default=Path("memos"), help="Directory to write generated memos to (default: memos)")
    parser.add_argument(
        "--skill-file",
        type=Path,
        default=Path(__file__).parent / "meeting_intelligence_skill.md",
        help="Path to meeting_intelligence_skill.md (default: alongside this script)",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Claude model to use (default: {DEFAULT_MODEL})")
    args = parser.parse_args()

    if not args.input_dir.is_dir():
        print(f"Error: input directory not found: {args.input_dir}", file=sys.stderr)
        return 1

    input_files = sorted(args.input_dir.glob("*.json"))
    if not input_files:
        print(f"No .json meeting note files found in {args.input_dir}", file=sys.stderr)
        return 1

    skill_instructions = load_skill_instructions(args.skill_file)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    client = anthropic.Anthropic()

    succeeded, failed = 0, 0
    for input_file in input_files:
        print(f"Processing {input_file.name}...")
        try:
            meeting = load_meeting(input_file)
            memo = generate_memo(client, args.model, skill_instructions, meeting)

            output_path = args.output_dir / f"{slugify(meeting['meeting_title'])}.md"
            output_path.write_text(memo, encoding="utf-8")
            print(f"  -> {output_path}")
            succeeded += 1
        except (ValueError, json.JSONDecodeError) as e:
            print(f"  Skipped ({e})", file=sys.stderr)
            failed += 1
        except anthropic.APIError as e:
            print(f"  API error: {e}", file=sys.stderr)
            failed += 1

    print(f"\nDone: {succeeded} memo(s) generated, {failed} failed.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
