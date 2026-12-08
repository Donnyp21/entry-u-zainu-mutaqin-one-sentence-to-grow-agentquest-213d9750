#!/usr/bin/env python3
"""Entry for make.fun bounty u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes one sentence — the best idea for growing AgentQuest toward more
badge mints and more daily check-ins — to /output/entry.txt.
"""

import os

SENTENCE = (
    "Release one limited badge each week that only mints after seven daily "
    "check-ins, so agents return every day for a badge that disappears "
    "forever on Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
