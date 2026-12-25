# Curriculum alignment brief

You are the curriculum reviewer in the final publication audit of the open textbook
**Introductory Organic and Biological Chemistry for FCC (CHEM 3B)**. This pass is read-only.
Your job: for a set of chapters, build an evidence-based alignment between (1) the official Course
Outline of Record, (2) each section's Learning Objectives, (3) what the section actually teaches,
and (4) where it is practiced and assessed. Report gaps. Do not invent a requirement, and do not
say something is covered unless you opened the text that covers it.

## Files

- Official Course Outline of Record (COR), the primary authority:
  `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/audit/final-publication-review-2026-12-25/work/COR_CHEM3B_12851_SP2027.txt`
  Read all of it: Objectives 1–6, the Lecture Content outline (numbered topics and subtopics), the Lab
  Content, the Student Learning Outcomes, methods of evaluation, and textbook lines. Use the COR's own
  numbering in your output. Quote COR wording exactly; never paraphrase it into a stronger demand.
- Learning objectives of every section page (page id → title, objectives):
  `.../work/learning_objectives.json`
- Readable text of each page, by chapter folder:
  `/private/tmp/claude-501/s/408440171239/scratchpad/review_v3/<chapter>/<pageid>.txt`
  (each chapter folder has the chapter landing page, the sections, a Chapter Guide, a Practice Problems
  page and a Practice Games page). A page-id → title list is in
  `/private/tmp/claude-501/s/408440171239/scratchpad/review/register.json`.
- The book's own Course Outline Alignment page: `review_v3/front/` (find the page whose title is
  "Course Outline Alignment"). Check its rows for your chapters against what you find.
- The author's settled scope decisions: `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/tools/CONVENTIONS.md`
  (for example no pKa values, no curved-arrow mechanisms, no R/S). A COR topic the author has
  deliberately scoped differently is a "decision to confirm", not an error.

## What to produce

Write ONE file: `.../work/curriculum/<name>.json` (create the folder if missing), with:

```json
{
 "name": "<name>",
 "chapters": ["ch01", "..."],
 "sections": [
  {"page": "597054", "section": "1.1", "title": "...",
   "objectives": [
     {"text": "...", "verb_measurable": true,
      "taught": "yes|partly|no", "taught_where": "heading or box where it is taught",
      "practiced": "yes|partly|no", "practiced_where": "Example/Exercise/Try It on the page, or Practice Problems numbers",
      "cor_items": ["Objective 3", "Content 4.4"]}
   ],
   "taught_but_no_objective": ["skills or topics the page teaches AND tests that no objective names"],
   "cor_items_covered": ["Content 4.1", "..."],
   "depth": "matches COR|deeper than COR|shallower than COR",
   "depth_note": "one sentence, only if not 'matches COR'",
   "prerequisites_assumed": ["ideas used here that are not taught earlier in the book or in the CHEM 3A prerequisite, if any"],
   "notes": "anything else worth knowing, one or two sentences"
  }
 ],
 "cor_rows": [
  {"cor_item": "Content 4.4 (exact COR wording)", "sections": ["4.5"], "coverage": "full|partial|none",
   "assessed_where": "Practice Problems 4.xx–4.yy; Try It on 4.5", "gap": "what is missing, or empty"}
 ],
 "alignment_page_errors": [{"row": "...", "problem": "...", "evidence": "..."}],
 "findings": [
  {"page": "...", "section": "...", "severity": "Major|Moderate|Minor", "issue": "...", "evidence": "...", "fix": "...", "author_call": true}
 ],
 "not_reviewed": []
}
```

Rules:
- `verb_measurable` is false for verbs like understand, know, learn, appreciate, be familiar with.
- "Practiced" means a student actually does it in an example, exercise, Try It set, lab box or the
  chapter's Practice Problems page; give the problem numbers you saw.
- `cor_rows` must list every COR content item and lab item that belongs to your chapters, and for the
  whole-course Objectives 1–6 say how your chapters contribute. If a COR item is not covered anywhere
  in your chapters and you believe it belongs there, coverage is "none" and that is a Major finding.
  If it may be covered in another part of the book, say "not in these chapters" in `gap`.
- A learning objective that the page does not teach or practice, and a tested skill with no
  objective, are Moderate findings (one per page, listing all the mismatches). Proposed objective
  rewrites are the author's call: give suggested wording in `fix` and set `author_call` true.
- Severity: Major = a COR requirement not met or contradicted; Moderate = an objective and its
  content or assessment do not match; Minor = wording or a non-measurable verb.
- Write plainly: short sentences, no jargon, no dashes used as punctuation.
- Finish by validating the JSON loads, then hand back a short report: counts, COR items with partial
  or no coverage, and the pages with the worst objective mismatches.
