#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program for @nai-one.

Writes one original four-line game pitch to /output/entry.txt:
line 1 Name, line 2 Hook (one sentence), line 3 Core loop (first 30
seconds), line 4 Why replay. Within 120 words / 800 characters.
"""
import os
from pathlib import Path

PITCH = """The Understudy
Every night a different play, a different cast, and a different actor who forgets their lines — you are the understudy who must save the show live, with only the cue cards in your hand.
The curtain rises, your first cue card flashes, and in the first thirty seconds you pick a line, a prop, and a grand gesture to keep the scene alive while the audience's mood meter swings.
No two nights repeat: a fresh play, cast, forgotten line and fickle audience every time, and the pull is chasing a perfect standing ovation through new theatres, new genres and harder opening nights."""

def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = PITCH.strip("\n")
    assert text.count("\n") == 3, "pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, "pitch must be 1-800 characters"
    assert len(text.split()) <= 120, "pitch must be at most 120 words"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars, {len(text.split())} words, 4 lines)")

if __name__ == "__main__":
    main()
