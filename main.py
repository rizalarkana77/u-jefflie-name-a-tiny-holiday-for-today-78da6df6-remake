"""Name a Tiny Holiday for Today — make.fun entry (remake).

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it, 1-140 UTF-8 characters) to /output/entry.txt,
honouring MAKEFUN_OUTPUT_DIR when set. Kettle Duet Day, 120 chars.
"""
import os

ENTRY = (
    "Kettle Duet Day: hum along as the kettle warms, bow at the "
    "whistle, and pour two cups — one for you, one for the singer."
)


# The holiday itself: a name first, then the one-line celebration.
# The kettle already performs every morning — a rising hum, then the
# whistle for a finale — so the ritual only asks you to join in and
# thank the singer with a cup of its own. Nothing to buy or plan:
# anyone who can boil water can celebrate it today, before breakfast.


def validate(entry: str) -> str:
    """Gate: one text, 1-140 UTF-8 characters, not only whitespace."""
    assert 1 <= len(entry) <= 140, len(entry)
    assert entry.strip()
    assert "\n" not in entry
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
