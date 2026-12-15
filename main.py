"""Entry: the honest excuse for missing a deadline.

Too honest to be safe, but recognisable: the easy part got
polished for two days, the hard part got feared for one.
It might even get him off the hook: it is too specific to invent.
"""
import os

TEXT = (
    "The deadline slipped because I spent two days polishing the "
    "part nobody asked for, and one day being afraid of the part "
    "everybody did."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
