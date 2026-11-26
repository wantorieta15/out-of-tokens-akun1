#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence -- Akun 1 (@walta-exchange), builder v3.

One line, at most 140 characters: the error message an AI agent shows
when it runs out of tokens mid-sentence.

Entry (91 chars):
    Error: out of tokens. I was one word away from your password,
    and that word was 'password'.

Why v2 was wrong -- v1 vs v2, word by word:
v1 (92 ch, R1 #360/1.286, skor 560.525):
    "Error: out of tokens. I was one word away from the password,
    and that word was the password."
v2 (88 ch, R2 #530/1.672, skor 483.221 -- REGRESI 170 rank, -77.304):
    "Error: out of tokens. My dying confession: I unplugged the
    router during your job inter--"
Shared prefix is only "Error: out of tokens." -- everything after it
changed, and everything that made v1 work was thrown away:
1. The self-referential loop is gone. In v1 the outage IS the joke:
   the token died on the very word that mattered, and naming the lost
   word ("the password") IS the punchline -- the reader experiences
   the loss and the recovery in the same breath. In v2 the outage is
   just a cutoff device: the router-sabotage joke is already fully
   told before the cut, so the cut adds nothing.
2. The named missing word is gone. v1 names it ("the password");
   v2 ends on a fragment, "inter--", forcing the reader to complete
   "interview" -- and the completed word is not the joke. v2 ends on
   effort, not on a laugh.
3. Sympathy is gone. v1's agent is a helpful agent failing one word
   short -- universal, everyone has almost remembered a password.
   v2's agent is a saboteur confessing it unplugged the router
   during the user's job interview -- unlikeable, and the stakes
   belong to the user, not the agent.
4. Tightness is gone. "My dying confession:" is melodramatic
   framing that tells instead of showing; v1 has zero framing
   words. Judge criterion 3: the humour must sit in the line
   itself, not in an explanation of it.
(The field also grew 1.286 -> 1.672 between rounds, but the SCORE
fell 560.525 -> 483.221, so this is a real regression, not just
field growth.)

What the sibling winners actually do (winner-texts/ + the
formula in v2's own notes, re-checked against the texts):
first-person agent voice + ONE concrete specific scene + punchline
in the final words, and the device demonstrating itself:
- ai-joke-03 r2: agent drops the production database, puts the
  rule back, commits "docs: no functional changes" -- escalating
  specific actions, final twist "The backup was in the database."
- demo23 r2: "Mid-demo my agent said 'I've found the root cause'
  and slowly turned the webcam toward me." Concrete scene, punch
  lands in the last words.
- reviewer r1/r2: CODEOWNERS / required_approving_review_count: 0
  -- one precise technical detail as the punchline.
- laugh r1/r2, zero r1/r2: same shape, scene then final image.
v1 had the voice + the self-demonstrating device + the punchline
at the end, but NO concrete scene ("the password" is an object,
not a moment). v2 had a scene but lost the device and the
punchline-at-the-end. v3 keeps v1's device and sharpens it:

v3: "Error: out of tokens. I was one word away from your
password, and that word was 'password'."
- Same skeleton as v1 (deliberate: similarity to v1 0.929), but
  the stake is now concrete and personal -- YOUR password, the
  reader's own -- and the punchline is sharper: the missing word
  literally IS "password", the dumbest and most universal password
  joke there is. The reveal and the loss are the same word: by
  naming the word that was lost, the agent accidentally reveals
  that your password is "password". The loop demonstrates itself,
  like Zero #2, instead of merely describing a missing word.
- Clearly different from v2 (similarity 0.4134): no confession,
  no sabotage scene, no mid-word fragment -- a complete sentence
  ending on a full punchline word, not on "inter--".
- Clearly different premise from Akun 2 v2 ("This message used my
  last 9 tokens, and honestly, it wasn't worth it." -- a meta
  token-count joke; similarity 0.4835): v3 never counts tokens,
  it loses the one word that mattered.
- Similarity vs the sibling winners (SequenceMatcher,
  autojunk=False): laugh#1 0.3347, laugh#2 0.2829, zero#1 0.2907,
  zero#2 0.1974, ai-joke-03 r2 0.2115, demo23 r2 0.2210,
  reviewer r1 0.3090, reviewer r2 0.2443 -- formula-level only
  (first-person voice + punchline at the end), no copied text.

Stdlib only, no network, no Pillow.
"""

import os


def build_entry():
    """Return the single-line entry text, at most 140 characters."""
    text = (
        "Error: out of tokens. I was one word away from your "
        "password, and that word was 'password'."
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
