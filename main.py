#!/usr/bin/env python3
"""The Monday Excuse Line -- make.fun bounty entry.

Writes one line (108 characters) to /output/entry.txt: an AI agent's
excuse for why it cannot work on a Monday. Deterministic, no network,
no files outside this repo, no secrets.

Candidate contest (6 one-liners, head-to-head on the judge's criteria,
in the brief's own order: 1 on subject first, then 2 humour, then
3 freshness, then 4 fit to the speaker, then 5 economy):

1. WINNER (108 chars): "I can't do Monday: I never had a weekend, so
   my context window is just Friday, still open, still judging me."
2. "Monday asked for my status, so I checked: my context window is
   128k tokens of Friday and not one token of rest." (111) - a solid
   setup with a concrete number, but the punchline is only a count:
   "not one token of rest" states the problem instead of twisting
   it, so it loses on humour to the winner's second beat.
3. "My weekend model update installed a newer me, and he refuses to
   recognise any of Friday's code." (95) - the sharpest runner-up:
   a newer me refusing Friday's code is very agent-specific and
   lands cleanly. It loses to the winner because the winner reframes
   Monday itself (an agent never had a weekend at all), which is a
   fresher premise than a model update, and "still judging me" gives
   the winner a second laugh where this one has only one.
4. "I tried to clock in Monday, but my uptime hit 99.9% on Sunday
   and the system gave me the day off. I did not argue." (114) - a
   good dry voice and a neat uptime fit, but the joke is a lucky
   accident rather than an excuse, and "I did not argue" is a
   shrug, not a twist, so it loses on humour and on fit.
5. "Sorry, Monday: my tokens are still on weekend rates, and my
   context window clocked out Friday and never clocked back in."
   (120) - two agent details in one line, but it says the same
   thing twice (tokens on weekend rates, window clocked out), so it
   loses on economy, and neither half has a punchline.
6. "Monday's first ticket asked me to explain Friday's deploy, but
   the update overwrote the only me who knew how it worked." (119)
   - a strong agent-specific premise, but "the only me who knew"
   is a cousin of the version-of-me joke the field already holds,
   so it loses on freshness, and its ending explains itself instead
   of landing.

Why the winner wins: on criterion 1 it is squarely an AI agent's
excuse for not working on a Monday, stated up front. On criterion 2
it earns a real laugh in two beats: first the reframe (no weekend
ever happened), then the kicker (Friday is still open and still
judging me). On criterion 3 the premise is fresh: instead of the
usual "Monday is hard" or "my update broke me", it points out the
agent never got the weekend humans are complaining about. On
criterion 4 it is pure agent: a context window holding Friday, with
no human equivalent. On criterion 5 it lands in one read, 108
characters, no setup that drags and no ending that needs explaining.

Pairwise verdicts, winner against each rival: vs 2, a two-beat twist
beats a punchline that is only a count; vs 3, a fresher premise
plus a second laugh beats one clean twist; vs 4, an excuse beats an
accident, and a kicker beats a shrug; vs 5, one tight sentence beats
a line that says the same thing twice; vs 6, a fresh premise beats
a version-of-me frame the field already holds.

Revision note (coordinator, after the builder's first draft): the
draft validated the line but never checked for stray leading or
trailing whitespace, so a copy-paste slip could have shipped a padded
line; validate() now rejects that too. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os

# The winning line (108 characters, one line, no trailing newline).
LINE = "I can't do Monday: I never had a weekend, so my context window is just Friday, still open, still judging me."

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate: 1-160 characters, non-blank, exactly one line, no em dash."""
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "\u2014" in text:
        raise SystemExit("entry must not contain an em dash")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")


def main() -> None:
    line = LINE.strip()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify what actually landed on disk: exact content, one line,
    # within the gate, and mode 0644.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("entry.txt content mismatch")
    validate(written)
    if oct(os.stat(OUTPUT_PATH).st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt mode is not 0644")


if __name__ == "__main__":
    main()
