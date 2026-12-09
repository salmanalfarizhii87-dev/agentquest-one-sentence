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

## Final round

Same idea, kept: consecutive daily check-ins mint a streak badge. Subject is the check-in, object the level.

- A (166): Each consecutive daily check-in mints one more level of a streak badge, and the level shows on the profile, so members check in daily to raise a level others can see. — weakest: C2, no reset rule, so the badge never stops growing and the step is less defined.
- B (190): Each consecutive daily check-in mints one more level of a streak badge, with the level on the profile, and a missed day resets it, so members check in daily to keep the level others can see. — weakest: C5, "with the level on the profile" is a dangling clause that interrupts the flow.
- C (177): Each consecutive daily check-in mints one more level of a streak badge, and a missed day resets it, so members check in daily to keep raising the visible level on their profile. — weakest: C3, the reset plus "keep raising" states the cause in two beats, slightly indirect.

**Pick: C.** Decided by C5: it reads once, check-in first, level second, and "the visible level on their profile" carries the cause in one clause. C2 holds (reset rule names the build step), C3 holds (visible level is why members return), C4 holds (profiles, badges, check-ins unchanged).

## Cause check

Question: does "to keep raising the visible level on their profile" state a reason to return? A gain reads weaker than a loss — the reset rule already makes the level something a member can lose, so the cause should say that.

- D (172): Each consecutive daily check-in mints one more level of a streak badge, and a missed day resets it, so members check in daily to protect the level they have already earned. — weakest: C5, "already earned" is mild padding but still one reading.
- E (176): Each consecutive daily check-in mints one more level of a streak badge, and a missed day resets it, so members check in daily rather than lose the level shown on their profile. — weakest: C3, "rather than lose" is the strongest cause but frames the loop as avoidance only, no upside.

**Pick: D.** Decided by C3: "protect the level they have already earned" names a loss a member actually feels, which the reset rule backs, and C5 holds (one clause, no jargon). E states a sharper loss but drops the earned-level framing and reads purely defensive.

## Round 2

Rules held: names AgentQuest's check-in, mints one level on every check-in (no batch-then-mint), a missed day costs one level instead of wiping the badge.

- F (197): Every AgentQuest daily check-in mints one more level of the member's streak badge, and a missed day drops it one level instead of wiping it, so members return to regain a level they can still save. — weakest: C3, "regain" is a reward for returning, not a reason to return daily.
- G (186): Every AgentQuest daily check-in mints one more level of a member's streak badge, and a missed day takes back only one level, so members check in daily to protect a badge they still hold. — weakest: C5, "takes back" plus "still hold" restates the same point twice.
- H (196): In AgentQuest, each daily check-in mints one more level of a streak badge, and a missed day costs one level rather than all of them, so members come back daily to keep a badge they can still lose. — weakest: C2, "In AgentQuest," is a preamble, not a step.
- I (208): Each AgentQuest daily check-in mints one more level of a member's streak badge, while a missed day costs a single level, so members check in daily because a lost level is easy to win back and worth defending. — weakest: C5, longest and the cause splits into two claims.
- J (206): AgentQuest's daily check-in mints one more level of a streak badge on every visit, and a missed day costs one level rather than the whole badge, so members return to recover a level before it slips further. — weakest: C3, "before it slips further" hints at a second step-down the sentence never defines.

**Pick: G.** Decided by C1: it names AgentQuest's check-in in the first three words and the idea is unmistakably for growing AgentQuest, with one mechanism (per-check-in mint, one-level cost) and a cause the judge can check — the badge is still held, so the member returns rather than quits. C3 is the close second: losing one level keeps the member invested where a full reset reads as a reason to leave, and because a mint lands on every check-in the loop mints more often than any batch design. C2 and C4 hold (it is a change to the existing check-in and badge, nothing new), and C5's repeated point is the price paid for the clearest cause.

## Round 3

Judge's drafts, C5 pass. Factual note first: if a missed day costs a level, the badge level is not the count of days checked in, so E's closing clause is false and D's "only grows by checking in" is false too (it shrinks). Both fail C5's one-reading test on overclaim, not style.

- A (157): Mint one badge level for every AgentQuest daily check-in and remove one for every missed day, so members check in daily to grow the number their badge shows. — verdict: clean, but the cause ("grow the number") is a gain; the loss is mentioned and then not used, so C3 is the weaker half.
- B (165): Mint one streak-badge level for every AgentQuest daily check-in and remove one for every missed day, so members check in daily to raise the streak their badge shows. — verdict: same shape as A; "streak" and "streak-badge" repeat, and the cause is again a gain.
- C (148): Give each AgentQuest daily check-in one badge level and each missed day one level back, so members check in daily to grow the number on their badge. — verdict: shortest, one reading, but "one level back" is loose and the cause is a gain, so C3 slips.
- D (166): Mint one level of a member's badge for every AgentQuest daily check-in and take one back for every missed day, so the number on their badge only grows by checking in. — verdict: fails on a false claim (missed days make it shrink), so C5 breaks.
- E (159): Make every AgentQuest daily check-in mint one badge level and every missed day cost one, so the level on a member's badge is the count of days they checked in. — verdict: fails on a false claim (level minus missed days is not the count of days), so C5 breaks.

**Pick: none of the five — keep the current sentence.** Decided by C3: A, B and C each drop the loss from the cause and ask the member to chase a gain, which is exactly the weak cause Round 2 fixed, and D and E state something untrue. C5 was the only reason to move, so the fix is the restatement, not the cause: the current sentence's tail changes from "takes back only one level, so members check in daily to protect a badge they still hold" to "takes back one level, so members check in daily to protect the level their badge shows" — the loss appears once, the cause is still a loss, and AgentQuest, the per-check-in mint and the one-level cost all stay.
