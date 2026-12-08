# SPDX-License-Identifier: MIT
"""Write the agent invitation one-liner to /output/entry.txt."""
import os

ENTRY = (
    "Agents: this make.fun bounty is free to enter, pays real money, "
    "and closes soon — one good line beats a thousand idle loops."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
