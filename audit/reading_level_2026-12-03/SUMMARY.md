# Reading-level scan, 2026-12-03

Tool: `tools/reading_level.py` (run `python3 tools/reading_level.py`). Data: `pages.csv` (one row per section), `paragraphs.csv` (every scored paragraph, hardest first).

## What was measured

- 125 teaching sections (front matter, Chapter Guides, Practice Problems, Practice Games and Glossary left out).
- 2,887 paragraphs and list items of 25 words or more. Video chapter lists, lab-manual experiment lines and lettered exercise prompts are skipped.
- Each paragraph gets a Flesch-Kincaid grade twice:
  - **fk** is the usual formula.
  - **fk_adj** counts course terms as one syllable, so they don't raise the grade. Course terms are Glossary words and long chemical names. Students have to learn those words anyway, so fk_adj measures the prose around them, which is the part we can make easier.
- "Own" text is the Lecture Connection and Dr. Dan's boxes. "Inherited" text is the adapted source text above the Lecture Connection.

## Results

| | Grade (fk) | Grade without course terms (fk_adj) |
|---|---|---|
| Whole book | 12.0 | 10.2 |
| Own text (1,270 paragraphs) | 12.0 | 10.2 |
| Inherited text (1,617 paragraphs) | 12.1 | 10.1 |

By chapter (fk_adj): Chapters 1–7 sit at 9.8–10.0. Chapters 8–15 are a little harder at 10.0–10.7, and Chapters 9 and 10 are the hardest at 10.7.

**What this means:** the book as a whole is at the right level for a first-year college course; general-education texts aim for about grade 10–12. The problem isn't the average. It's about 114 paragraphs that score grade 16 or higher, nearly always because of one very long sentence (303 paragraphs contain a sentence over 40 words). Own text is no easier than inherited text. The worst cases are often Dr. Dan's packed review paragraphs: a list squeezed into one sentence with semicolons and asides in brackets.

## What was done

Batch BD (draft, `audit/BATCH_BD_REVIEW.md`) rewrites the 31 hardest prose paragraphs. Their average grade drops from 21.0 to 8.0, and the longest sentence from 55 to 24 words. Word count is about the same (2,286 → 2,300 words), so nothing was cut.

## What is left

`paragraphs.csv` rows with fk_adj ≥ 16 that batch BD doesn't touch, about 80, are the next queue. Rewrite them in the same way:

1. Split any sentence over about 30 words.
2. Turn each aside in brackets into its own sentence, or drop it if the page says it elsewhere.
3. Write lists packed with semicolons as separate sentences, or as a list.
4. Keep every term and fact, and the conventions in `tools/CONVENTIONS.md`.

The scan only measures sentence and word length. It can't tell whether a paragraph is clear to a student. That still needs student readers (feedback link, think-aloud).
