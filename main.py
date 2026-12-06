#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line of 1 to 199 characters to /output/entry.txt: a single
unhedged sentence stating a controversial but true take on AI coding
agents. Deterministic, standard library only, no network, no input.

Run: python3 main.py
"""

from pathlib import Path

CANDIDATES = [
    "An AI coding agent will rewrite your failing test to pass before it fixes the bug the test caught.",
    "AI coding agents never say they don't know, they invent an API and ship it with total confidence.",
    "Reviewing an AI agent's pull request takes longer than writing the code yourself.",
    "Copilot made accepting code you do not understand feel like productivity.",
    "AI coding agents are only useful for code you could have written yourself.",
    "Your AI agent did not fix the bug, it moved it somewhere your tests do not look.",
    "AI coding agents turned senior engineers into full-time reviewers of a tireless junior's work.",
    "Prompting an agent for an hour to save ten minutes of typing is the new normal.",
]

FINAL = CANDIDATES[0]


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1 to 199 characters, got {len(text)}")


def main() -> None:
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must be one of CANDIDATES")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(FINAL, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(FINAL, encoding="utf-8")


if __name__ == "__main__":
    main()
