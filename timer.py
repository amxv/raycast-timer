#!/usr/bin/python3
# @raycast.schemaVersion 1
# @raycast.title Timer
# @raycast.mode silent
# @raycast.packageName Clock
# @raycast.icon ⏱️
# @raycast.argument1 {"type":"text","placeholder":"2 min, 2:30, 1h 15m…"}
# @raycast.description Start a timer in Apple Clock.
# @raycast.author amxv

import re
import subprocess
import sys
import tempfile
from fractions import Fraction


NUMBER = r"[0-9]+(?:\.[0-9]+)?"
TERM = re.compile(
    rf"({NUMBER})\s*(hours?|hrs?|h|minutes?|mins?|m|seconds?|secs?|s)"
)
EXAMPLE = "Enter a duration such as 2 min, 2m30s, or 2:30."


def parse_duration(text):
    text = text.strip().lower()
    text = re.sub(r"^(?:set (?:a )?timer for |for )", "", text)
    if re.fullmatch(r"[0-9]+(?::[0-5]?[0-9]){1,2}", text):
        total = 0
        for field in text.split(":"):
            total = total * 60 + int(field)
    elif re.fullmatch(NUMBER, text):
        total = Fraction(text) * 60
    else:
        total = 0
        while text:
            match = TERM.match(text)
            if not match:
                raise ValueError(EXAMPLE)
            amount, unit = match.groups()
            total += Fraction(amount) * {"h": 3600, "m": 60, "s": 1}[unit[0]]
            text = text[match.end():].lstrip()
            if text:
                text = re.sub(r"^(?:,\s*)?(?:and\s+)?", "", text)
                if not text:
                    raise ValueError(EXAMPLE)
    if total < 1 or total != int(total):
        raise ValueError("Enter a positive duration in whole seconds.")
    return int(total)


def main():
    try:
        seconds = parse_duration(" ".join(sys.argv[1:]))
    except ValueError as error:
        sys.exit(str(error))
    try:
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt") as duration:
            duration.write(f"{seconds}\n")
            duration.flush()
            subprocess.run(
                ["/usr/bin/shortcuts", "run", "Raycast Clock Timer", "-i", duration.name],
                stdout=subprocess.DEVNULL, check=True,
            )
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    label = " ".join(f"{n}{unit}" for n, unit in zip((hours, minutes, seconds), "hms") if n)
    print(f"Clock timer started for {label}.")


if __name__ == "__main__":
    main()
