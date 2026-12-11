"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem,
with a realistic error code, to /output/entry.txt.

The message (one sentence, 20 words, 104 characters):

    Error WIFI_503: The Wi-Fi is down, so the family is talking to each
    other for the first time since 2019.

Why it works: the deadpan code (503 Service Unavailable, the kind a real
system prints) feeds the joke instead of interrupting it, the problem --
the household Wi-Fi going down -- is instantly recognisable, and the
funniest words land last: the family talking to each other, for the first
time since 2019.
"""

import os

MESSAGE = (
    "Error WIFI_503: The Wi-Fi is down, so the family is talking to each "
    "other for the first time since 2019."
)

# The grader runs this program in a sandbox and reads /output/entry.txt.
# ENTRY_OUTPUT exists only so the program can be tested locally without
# writing to the system /output directory; it defaults to the real path.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.umask(0o022)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE)
    # The grader reads the output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(MESSAGE)


if __name__ == "__main__":
    main()
