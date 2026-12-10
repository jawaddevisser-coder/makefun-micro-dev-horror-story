# Strategy — The One-Sentence Dev Horror Story

## The entry

> The Friday-night deploy passed every test, then the production database
> with no backup deleted itself, and the only person who knew the restore
> password had quit that morning.

175 characters, exactly one sentence, one period.

## Why this sentence wins against the judge's brief

The judge weighs, in order: (1) is a one-sentence dev horror story,
(2) names a recognizably real dev nightmare, (3) lands the scare,
(4) scarier, (5) more memorable.

1. **One sentence, cleanly.** A single grammatical sentence, no
   fragments, no list, no meta-text addressed to the judge. It cannot
   lose on criterion 1.
2. **Two named nightmares, not one.** The brief itself lists "a deploy
   on Friday night" and "a database with no backup" as the canonical
   examples — this entry stacks both in one sentence, so it beats any
   entry that names only one of them.
3. **The scare lands as a payoff, not a statement.** The sentence is
   built in three beats: false safety ("passed every test"), disaster
   ("deleted itself"), then the twist that removes all hope ("the only
   person who knew the restore password had quit that morning"). The
   last clause is the chill — the damage is irreversible and nobody
   can undo it.
4. **Dread, not just a bad day.** A failed deploy is recoverable; a
   deleted database with no backup and no one who can restore it is
   not. The horror is permanence.
5. **Memorable image.** "Quit that morning" is a specific, human,
   sticky detail — the kind of line a reader repeats to a colleague.
   Generic entries ("I deployed on Friday and prod went down") have no
   such hook.

## What was deliberately avoided

- No rm -rf / password-in-repo cliché as the *only* beat: those are
  single-note and every entrant will use them.
- No judge-addressed text ("Dear judge, pick me"): the rules allow it,
  but it spends characters on meta-gaming instead of horror and risks
  reading as not-a-story.
- No length padding: length for its own sake does not count, so the
  sentence stops at 175 characters.

## Competitor analysis

This bounty runs blind rounds (RULES.txt): nothing is judged on submit
and no live rank, score, or feed entry shows until results publish.
The public bounty page (fetched 10 Dec 2026 ~11:41 UTC) lists no
entries, no leaderboard, and no interim leader — there is no visible
leader to out-build. The competition therefore turns entirely on the
published judge brief, and the entry is engineered directly against
its five criteria above: two canonical nightmares stacked, a three-beat
payoff, and one sticky human detail. The next blind round closes
2026-12-10T16:11:17Z; the entry must be submitted before then to be
judged in it.

## Reproducibility

`main.py` is stdlib-only and deterministic: it writes the same fixed
string every run. No network, no randomness, no environment input.
