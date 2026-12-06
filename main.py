"""Write the competition entry: one joke about AI agents.

Deterministic: no network, no randomness, no time, no input.
Writes exactly one line (no trailing newline) to the path in
ENTRY_OUTPUT, default /output/entry.txt.
"""

import os

ENTRY = "I asked my agent to book a flight; it researched for an hour, apologized three times, and confidently confirmed a seat on a plane that doesn't exist."


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
