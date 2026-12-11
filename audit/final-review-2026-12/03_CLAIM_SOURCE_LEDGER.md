# 03 Claim-to-source ledger

**Scope.** Every factual claim the chapter reviewers listed (dates, statistics, regional facts, drug and dose statements, clinical numbers, professional rules), 407 in all: Ch 1–5 (43), Ch 6–10 (233), Ch 11–15 (131). Full rows, with the source checked, the locator and a proposed revision for each partial or contradicted claim, are in `work/ledger_1-5.csv`, `work/ledger_6-10.csv` and `work/ledger_11-15.csv`.

**Method.** Each claim was compared with the source cited on the page or, if none, the most authoritative current source (CDC, CDPH, CDFA, USDA, FDA labels, NHGRI, ADA, professional bodies). Support classes: *direct* (source states it), *partial* (right idea, wrong number/denominator/date/scope), *contradicted*, *unverifiable* (no source found), *previously verified* (confirmed in the 2026-11-18 source audit and the wording has not changed), *not checked*. No citation was invented. Rows checked only from a search snippet or an abstract say so in `source_checked`.

**Access limits.** Fresno County 2024 crop report (over 10 MB), Census QuickFacts (403), NIH ODS, NCBI/StatPearls, leginfo, nobelprize.org and Cochrane blocked automated reading. The web-search quota ran out near the end of the Ch 11–15 pass. Ch 6–10 priority-4 claims were mostly left unchecked (130 rows).

## Counts

| Support | Ch 1–5 | Ch 6–10 | Ch 11–15 | Total |
|---|---|---|---|---|
| direct | 21 | 28 | 73 | **122** |
| previously verified | 2 | 53 | 23 | **78** |
| partial | 16 | 20 | 31 | **67** |
| contradicted | 1 | 0 | 2 | **3** |
| unverifiable | 3 | 2 | 2 | **7** |
| not checked | 0 | 130 | 0 | **130** |
| **Total** | 43 | 233 | 131 | **407** |

Denominator for "checked" = all rows minus *not checked*: 277 of 407 (68%). Every priority-1 (regional) claim in all three ledgers was checked; none is contradicted.

## Contradicted (3)

| Claim | Page | Text | Finding | Status |
|---|---|---|---|---|
| CL-A-037 | 4.10 (597099) | "The rinse is formulated near neutral pH, so the phenol stays mostly un-ionized" | Essential-oil rinses measure about pH 3.4–4.0 (Delgado et al., *Gen Dent* 2018, PMID 29714705). The conclusion (phenol un-ionized) still holds. | Paste-ready edit |
| CL-C-044 | 12.7 (597180) | ALARA list includes "thyroid collars" | ADA (2024) and AAOMR (2023) no longer recommend thyroid collars or lead aprons; some states still require them | Paste-ready edit |
| CL-C-033 | 11.9 (597174) and every chapter's ADAPT box | "50 questions drawn from a bank of 76" | The 2026-11-29 ADAPT live check lists 82 for Ch 11. None of the 15 chapter boxes matches the 11-29 counts (e.g., Ch 1 box 101 vs ADAPT 114; Ch 5 box 121 vs 93). The boxes may count a different pool, so this is a conflict between internal records, not a chemistry error. | Open: author re-reads each assignment in ADAPT and corrects the 15 boxes (06 PUB-04) |

## Partial and unverifiable claims to fix first

| Claim | Page / topic | Issue | Proposed (from ledger) |
|---|---|---|---|
| CL-C-015 / CH-C-003 | 11.4 penicillin allergy | Copies the CDC Key Points ("less than 1% of those patients"), but CDC's own fact sheet and Shenoy (JAMA 2019) use the whole population as the denominator; under 5% of labeled patients are allergic | Paste-ready edit: "fewer than 1% of the whole population is truly allergic; when evaluated, more than 9 in 10 people with the label can take penicillin safely" |
| CL-C-070, CL-C-069 | metformin | "first-line drug" is out of date (ADA Standards of Care 2026 individualize the first choice); the hypoglycemia reason conflicts with the FDA label | Ledger revision |
| CL-C-026 | normal fasting glucose | "70–110 mg/dL" overlaps prediabetes; normal is 70–99 | Ledger revision |
| CL-C-036 | DNA replication error rate | "1 in 10 billion" → about 1 in 1 billion | Ledger revision |
| CL-C-039, CL-C-049 | rRNA share; protein-coding DNA | 65% rRNA is bacterial (human ≈ half); "about 1.5%" → NHGRI "less than 2%" | Ledger revision |
| CL-C-066, CL-C-115, CL-C-121 | fasting metabolism | kidney 40% share is from overnight-fast studies; brain ≈ 60% ketones in starvation, not 70%; protein ≈ 15–16% of Calories, not 10% | Ledger revision |
| CL-C-130 | articaine | broken down mostly in blood, so liver disease does not slow its clearance | Ledger revision |
| CL-A-027 | 70% vs pure alcohol | reason is that proteins denature faster with water present (CDC), not evaporation | Ledger revision |
| CL-A-031, CL-A-042 | sugar alcohols; glucose meters | same as CH-B-301 and CH-A-033 | Paste-ready edits |
| CL-A-017 | polymers "more than half" | unverifiable; same as CH-A-016 | Paste-ready edit |
| CLM-7-06 | caffeine | the cited FDA page has no "effective dose" or 200 mg, and gives 113–247 mg per 12 oz coffee | Ledger revision (EFSA 2015 + FDA 400 mg/day) |
| CLM-7-09, CLM-9-52, CL-C-011, CL-C-086, CL-A-008, CL-A-012 | dopamine depletion; 35 g body cholesterol; denaturation 45–55 °C; 100–5,000 mitochondria; "take with food"; orthodontic wax | no adequate source found | Reword without the number, or cite a primary source |
| CLM-6-17, CLM-9-20, CLM-9-21 | Valley peaches and almonds | mixed years; "farms" should be "farmers"; Fresno share is by pounds, not value; $1.46 B vs reported $1.45 B | Ledger revisions; the 2025 Fresno crop report (Nov 2026) is now out and could replace the 2024 figures |
| CLM-8-37, CLM-8-19, CLM-9-43, CLM-6-19, CLM-7-18, CLM-10-31, CLM-8-33 | small numeric drifts | muscle glycogen 70% → 75–80%; human-milk lactose 7.5% → about 7%; MS 2.8 → 2.9 million (Atlas 2023); etch depth ≈ 10 µm; cartridge pH 3.3–6.8; "unfold just above 41 °C" unsourced; plaque recovery 20–40 min | Ledger revisions |

The other partial rows are listed with revisions in the CSVs. They are S3: none changes a key or a core chemistry idea.
