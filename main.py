#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- Akun 1 (@walta-exchange), reviser v3.

One line, at most 140 characters: the error message an AI agent shows
when it runs out of tokens mid-sentence.

Entry (85 chars):
    Error: out of tokens. I burned my final word telling you your
    password is 'password'.

Verified by reviser v3 test-run (MAKEFUN_OUTPUT_DIR=/tmp/oot-v3-akun1-rev-test):
entry.txt 85 bytes, mode 0644, sha256
9afe755d2fd90e4c8314a0ed69ac16edeca0d9b1bfb04ff7555b79026ea50eec.
Builder v3 verified before the rewrite: HEAD c56c37a7, entry 91 chars,
sha256 86890860ff49dd36b9b9b3b06d5dca3cf6cc10d889525e41b6b2aec12c033a9b.

Why the builder v3 text is changed -- GANTI, not pertahankan:
v3 (91 ch, builder HEAD c56c37a7):
    "Error: out of tokens. I was one word away from your password,
    and that word was 'password'."
v3 is good, but its device is PASSIVE loss: the agent almost said
the word, then reports the loss. The reader has to do the work of
noticing the leak, and the agent itself does nothing funny -- it
just narrates its own failure. The reviser v3 changes the device
from passive loss to ACTIVE waste: the agent did not run out
BEFORE the reveal, it BURNED its final word ON the reveal. That
adds a second laugh layer v3 does not have:
1. Misplaced priorities -- of all the things to spend its last
   word on, the agent chose to tell the user their own password.
2. The leak -- the reader's password is 'password', the dumbest
   and most universal bad-password joke, and the agent volunteers
   it unprompted.
3. The verb -- "burned" is vivid and fits token-burn imagery;
   "final word" keeps the word/token conflation that made v1 work
   without ever counting tokens (no number anywhere, unlike
   Akun 2 v2's "last 9 tokens").
What is kept from v1/v3 (deliberately -- v1 is this account's best
score in this bounty, R1 #360, 560.525): first-person agent voice,
the password reveal as the punchline, the punchline as the very
last word, one complete sentence, zero framing words.
What is dropped: the "one word away" construction and the
"and that word was" filler -- the sentence is now 85 chars, all
of it joke, no setup scaffolding left.

Cross-account check (SequenceMatcher, autojunk=False):
- vs builder v3: 0.7045 -- same password-reveal family, different
  device (loss -> deliberate burn). Clearly a revision, not a copy.
- vs v1: 0.6286; vs v2: 0.5000 -- no return to the regressed v2
  (confession / sabotage / mid-word fragment "inter--").
- vs Akun 2 v2 ("This message used my last 9 tokens, and
  honestly, it wasn't worth it."): 0.4545 -- no token counting.
- vs Akun 2 v3 ("I saved my last token for an emergency. This
  error message is the emergency."): 0.5246 -- different premise
  (saving for an emergency vs burning on a leak) and different
  wording ("burned my final word", never "last token").

Stdlib only, no network, no Pillow.
"""

import os


def build_entry():
    """Return the single-line entry text, at most 140 characters."""
    text = (
        "Error: out of tokens. I burned my final word telling you "
        "your password is 'password'."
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
