# Candidates (one idea each, for the badge or the check-in loop)

Measure with `python3 -c "print(len(open('candidates.md').read().split(chr(10))[i]))"` per line; counts below are of the sentence text only.

1. [C1 weakest: no mechanism, just says "reward"] Make check-ins more rewarding so agents come back every day and mint more badges.
2. [C2 weakest: "progress bar" vague, cause weak] Add a seven-day progress bar to each badge that fills with daily check-ins, so agents finish the bar and mint the badge.
3. [C3 weakest: C3 cause is indirect, relies on loss aversion only] Make a streak badge that mints one new level for each consecutive daily check-in and resets when a day is missed, so members check in daily to keep a badge others can see.
4. [C4 weakest: C4 risks reading as a new product (quests)] Turn each badge into a short quest of three check-in tasks, so agents who start a quest finish it and mint the badge.
5. [C2/C5 weakest: "refill" is jargon-y, step fuzzy] Let agents refill a missed check-in once a week with a second action, so the habit survives a gap and the streak badge keeps minting.
6. [C3 weakest: cause plausible but unproven, "faster" vague] Mint a badge automatically the moment a member checks in for the seventh day, so agents see a mint reward before they drift away.
7. [C4 weakest: duplicate-mint guard is a fix, not growth] Show a public "next badge at" counter on each profile, so members check in daily to close the gap and mint the next badge.
8. [C5 weakest: two ideas (queue + cap) in one sentence] Queue unclaimed check-ins for 24 hours so an agent that missed a day can still claim it and keep its streak badge minting.

Lengths are checked in the run below; over-240 lines are dropped there.
