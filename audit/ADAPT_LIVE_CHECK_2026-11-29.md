# Live ADAPT check, course 4605 (2026-11-29)

Read live through the ADAPT API (`/api/assignments/{id}/questions/summary`, assignments 223782–223796, Chapters 1–15) and compared with `bank/*.json` at main 3053511. Nothing in ADAPT was changed.

## Totals

- **1,109 questions:** Ch1 114, Ch2 75, Ch3 85, Ch4 64, Ch5 93, Ch6 69, Ch7 57, Ch8 86, Ch9 75, Ch10 80, Ch11 82, Ch12 58, Ch13 58, Ch14 51, Ch15 62. Same as November 13.
- All 1,109 are bank items (titled by bank id), with no duplicates. Every one is public and CC BY 4.0, and none has a pending revision.
- **Answer keys:** every live key matches the bank's right answer (`c[0]`; in this bank `k` is the calculator flag, not the key).
  - 942 text-choice questions: 0 key mismatches, except the 4 rewritten items below.
  - 167 drawn-structure questions: 0 key mismatches.
- **Rule scan of the live text:** no pKa, Henderson–Hasselbalch, "hydride", meso, citrate synthase as a ligase, "nine essential" or "Dr. Dan". The one hit is the outdated fb-3B-2102 below.

## Out of date in ADAPT (bank changed since the November 12–13 syncs): 15 questions

| Id | What changed in the bank | Matters? |
|---|---|---|
| fb-3B-2102 | Fatty acid activation "in the cytosol" → "at the outer mitochondrial membrane" | **Yes: live text has the old fact** |
| fb-3B-0197 | Rewritten: "a statin is a ___ inhibitor" (competitive), live asks what statins do | New question; the live one is still correct |
| fb-3B-0113, 0193, 0205 | Rewritten with a scenario lead-in and new choices | Live versions correct |
| fb-3B-0182, 0186, 0278, 0958, 0155, 0156, 0162, 0117 | Scenario lead-in added to the stem (co-author's "prominent scenario" rule) | Live versions correct |
| fb-3B-0170, 0274 | Feedback or one distractor reworded | Minor |

**Fix:** update these 15 in place with the documented PATCH recipe (`adapt/README.md`, "automatically update"). That needs your go-ahead, since it changes live homework.

## In the bank but not in ADAPT: 79 items

- By chapter: Ch1 8, Ch4 3, Ch5 18, Ch7 1, Ch8 1, Ch10 1, Ch11 3, Ch12 12, Ch13 7, Ch14 5, Ch15 20.
- Most look like the near-duplicate items taken out in the November 12 rebalance: the β-oxidation count series 0302–0344 and the chirality "relationship" series 0781–0823. They are still in the Try It bank and Final Boss.
- No action needed unless you want any of them in homework.
