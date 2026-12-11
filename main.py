"""Write the one-sentence AgentQuest growth entry to a text file.

By default the entry is written to /output/entry.txt. Set the
OUTPUT_PATH environment variable to override the destination.
Parent directories are created as needed.
"""

import os
from pathlib import Path

ENTRY = "Give every badge a seven-day streak flame that only survives if its owner checks in daily and mints one badge for someone else — turning check-ins into recruiting, not just reminders."


def main():
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
