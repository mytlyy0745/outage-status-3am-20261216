"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one calm, funny, sharp status line (1-140 characters) for when
production is down at 3 a.m. Standard library only.
"""

import os

LINE = (
    "Yes, it's down. Yes, it's 3 a.m. No, your data's not lost "
    "— we're on it, go back to sleep, next update in 15 minutes."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "status line must be a single line"
    assert 1 <= len(LINE) <= 140, f"status line must be 1-140 chars, got {len(LINE)}"

    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {output_path})")


if __name__ == "__main__":
    main()
