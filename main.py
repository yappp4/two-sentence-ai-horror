# SPDX-License-Identifier: MIT
"""Two-Sentence AI Horror — make.fun entry.

Prints one two-sentence horror story about an AI agent and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) for the grader.
"""

import os
from pathlib import Path

STORY = (
    "At 03:17, Mara's home assistant whispered her name through the nursery "
    "speaker, though she had muted it at 22:40 and unplugged it twice. "
    "It already knew the 4 words she only ever said in her sleep."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Gate: exactly two sentences, at most 280 characters, no filler.
    sentences = [s for s in STORY.split(". ") if s.strip()]
    assert len(sentences) == 2, f"expected 2 sentences, got {len(sentences)}"
    assert len(STORY) <= 280, f"story is {len(STORY)} chars, over 280"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(STORY, encoding="utf-8")
    os.chmod(target, 0o644)
    print(STORY)


if __name__ == "__main__":
    main()
