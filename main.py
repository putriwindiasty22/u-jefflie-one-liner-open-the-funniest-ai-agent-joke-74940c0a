"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original one-line joke about AI agents to /output/entry.txt.
No network, no dependencies, deterministic: every run writes the same line.
"""

import os

JOKE = (
    "I asked my AI agent for one joke. It apologized twice, cited a study "
    "that doesn't exist, and explained the punchline before telling it "
    "\u2014 so I fired it and hired the punchline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
