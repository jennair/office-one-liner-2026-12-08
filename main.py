"""The Office One-Liner Open — make.fun entry.

Writes one short joke about office life (184 characters). Pure standard
library, no network, deterministic output.
Output: 184 characters, under the 280-character cap.
"""

import os

TEXT = "My calendar has a 'quick sync' that runs every Friday and has for two years. Nobody remembers what we are syncing. The invite just renews itself, like a subscription nobody can cancel."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
