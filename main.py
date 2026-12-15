"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line an alarm clock could text its owner at 5 A.M.
to /output/entry.txt (the competition gate: UTF-8, 1-140 characters).
Standard library only, deterministic: every run writes the same line.
"""

import os
import sys

# Candidate lines considered against the judge brief (fresh surprise,
# cheerful faintly smug appliance voice, lands on first read, one text
# ending with a period, no tired snooze-button material):
CANDIDATES = [
    # Winner after revision: the shortest clean punch. A smug appliance
    # announcing a custody ruling against the blanket is fresher than
    # pillow gossip, lands instantly half-asleep, and the joke word
    # ("custody of you") is the last thing read.
    "It's 5 A.M., and your blanket has just lost custody of you.",
    "It's 5 A.M., your pillow told me everything, and we have decided you are getting up.",
    "Good morning, the moon clocked out and left me in charge of you.",
    "It's 5 A.M., I negotiated with your blanket and it has agreed to release you unharmed.",
    "Good morning, I told the sunrise you were coming and now it feels stood up.",
    "It's 5 A.M., and I have brought receipts from every promise you made last night.",
    "Wake up, your pillow just whispered that it needs some space.",
    "Good morning, I have put your excuses on airplane mode.",
    "It's 5 A.M., recalculating your route from horizontal to vertical.",
]

LINE = CANDIDATES[0]


def output_path() -> str:
    # The grader reads /output/entry.txt. Fall back to a local output
    # folder only when /output is not writable (local test runs).
    if os.access("/output", os.W_OK) or not os.path.exists("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output/entry.txt"
        except OSError:
            pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert text.endswith("."), text
    assert "\n" not in text, text
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
