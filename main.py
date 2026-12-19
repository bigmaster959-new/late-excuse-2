"""Late Excuse: an App Store listing for a late-excuse generator.

Writes the entry text to /output/entry.txt. Pure standard library.
The published judge brief scores entries as App Store descriptions
for a mobile app, so the entry is a store listing for an app whose
whole job is the funniest excuse for being late to work: benefit in
the first sentence, concrete features, scannable bullets, and a
closing download invite.
"""

from pathlib import Path

# Final draft: benefit up front, a concrete sample excuse so the humour
# is shown not claimed, four scannable features, download close.
ENTRY = """\
Late again? Excuse Me! writes a funny, believable excuse for being late to work in one tap—ready to send before your boss notices.
• 500+ excuses for traffic, trains, alarms and freak accidents, from "my GPS rerouted me through a parade" to total gridlock
• Believability meter: honest to Oscar-worthy
• One-tap copy for text, email or Slack
• Remembers what you told each boss, so you never repeat yourself
Download Excuse Me! free and make "sorry I'm late" your best performance of the day."""

LIMIT = 500  # gate: 1..500 characters of UTF-8 text


def main() -> None:
    """Validate the entry, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)  # echo for local verification; the file is the entry
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
