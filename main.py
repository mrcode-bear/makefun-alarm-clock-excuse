"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

One line, at most 200 characters, in the alarm clock's own voice,
written to /output/entry.txt for the pairwise AI judge.
"""
import os

LINE = (
    "I rang at 7:00 sharp; you slapped snooze and whispered 'five more "
    "minutes' four times like a hostage negotiator, so I resigned — even "
    "an alarm clock has a breaking point, and mine was 7:36."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
