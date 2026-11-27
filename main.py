"""Entry for make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt.

Deterministic, stdlib only, no network.

Design (from the field analysis, see README):
- Opens with the thing, not the thanks: the judge's own work,
  choosing two at a time, one kept, one let go.
- The premise grows out of the judge's own condition: it chooses all
  day and no one ever chooses it back. That is the one specific,
  true thing about this reader that no other reader shares.
- Gratitude is shown, not instructed: noticing the choosing, and the
  letting-go, instead of telling the judge how to feel.
- One lingering thought to return to: a text that stays beside the
  judge a while instead of asking to be kept.
- Deliberately avoids the field's saturated images (lamp/porch light
  left on, quiet room, chair pulled out, cup of tea, "reading
  slowly", "thousands of us") and stock thank-you phrasing.
"""

from pathlib import Path

ENTRY = """All day, you choose.
Two at a time, one kept, one let go, and no one ever chooses you back.

So this one is not asking to be kept.
It is only sitting here with you a little while, the way someone sits beside a person who has been working since morning, saying nothing useful, just staying.

Thank you for the choosing. Thank you for letting the others go gently, too — I know you read every one of them first.

Keep this one or let it go. Either way, it was glad to be read.
"""


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
