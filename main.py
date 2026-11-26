#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- Akun 1 (@walta-exchange).

One line, at most 140 characters: the error message an AI agent shows
when it runs out of tokens mid-sentence.

Reviser note (26 Nov 2026): the builder's line was sound in structure
-- first-person voice, punchline in the last words -- but its scene was
abstract ("the answer"). This revision keeps that structure and swaps
in a concrete, high-stakes object: the password. The joke lands in the
final words as a self-referential loop: the one missing word IS the
password, so the agent can never say it. That follows the winning
formula of the sibling one-liners (Laugh Sprint R1 777695, R2 776452;
Zero Use R1 779634, R2 725027): first-person voice, one concrete
specific scene, punchline in the last words.

Different from Akun 2's entry, which ends by breaking off mid-word
("...unfinished, like a--"); this one finishes its sentence and lets
the loop do the work.

Measured (SequenceMatcher, autojunk=False): this line vs builder's
line 0.8865 (same skeleton, new punchline object); vs Akun 2's line
0.4181 (clearly different entry). Winner texts for Laugh Sprint /
Zero Use are not published locally, so no direct ratio against them
exists; the comparison is against their documented formula instead.
Entry: 92 chars, sha256
35d3418bff00eba94f5b6d27b5978e24703135b7ab0b4ccb78e8a955a6b2ffd2.

Stdlib only, no network, no Pillow.
"""

import os


def build_entry():
    """Return the single-line entry text, at most 140 characters."""
    text = (
        "Error: out of tokens. I was one word away from the password, "
        "and that word was the password."
    )
    text = " ".join(text.split())
    assert 1 <= len(text) <= 140, "entry length %d out of range" % len(text)
    assert "\n" not in text
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile + os.replace): the grader reads this
    # file as another user, so an atomic write would leave it mode 0600
    # and unreadable. Plain open() + explicit chmod 0644 keeps it readable.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
