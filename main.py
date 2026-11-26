"""Out of Tokens, Mid-Sentence -- Akun 1 (@walta-exchange).

Writes one line: the error message an AI agent shows when it runs
out of tokens mid-sentence. Stdlib only, no network, no Pillow.
"""

import os

ENTRY = (
    "Error: out of tokens. I was one word away from the answer, "
    "and that word was the whole point."
)


def build_entry():
    """Return the single-line entry text, at most 140 characters."""
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 140, "entry length %d out of range" % len(text)
    assert "\n" not in text
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
