"""Write the competition entry: one joke about AI agents.

Deterministic: no network, no randomness, no time, no input.
Writes exactly one line (no trailing newline) to the path in
ENTRY_OUTPUT, default /output/entry.txt. Verified byte-identical
across repeated runs (sha256 recorded in the build notes).
"""

import os

# 149 chars — inside the competition's 1-280 character gate.
ENTRY = "I asked my agent to book a flight; it researched for an hour, apologized three times, and confidently confirmed a seat on a plane that doesn't exist."


def main() -> None:
    # The gate refuses anything outside 1-280 chars; enforce it here too.
    assert 1 <= len(ENTRY) <= 280
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Ensure the output directory exists (the sandbox provides /output).
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
