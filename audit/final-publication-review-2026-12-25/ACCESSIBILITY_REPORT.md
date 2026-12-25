# Accessibility Report

*Audit date: December 25, 2026. Branch: `audit/2026-12-25-final-publication`. The correction batch (GU) was published to LibreTexts and GitHub on December 25, 2026, with the author's approval.*

## Result

Automated checks are clean on every page in the batch. **This is not a claim that the book meets WCAG 2.1 AA.** Automated tools find only part of the problems, and no person tested the book with a screen reader.

| Area | Found | Fixed | Open | Rejected | Notes |
|---|---|---|---|---|---|
| Accessibility | 202 | 113 | 16 | 15 | 58 |
| Alt | 172 | 139 | 2 | 3 | 28 |

## The rule that applies

The federal ADA Title II web rule asks public colleges for WCAG 2.1 AA. The large-entity date is April 26, 2027. Before that date, general ADA duties and California Education Code 66406.9 already apply. Which date fits the district is for its counsel. See `work/STANDARDS_RESEARCH.md`, section 5.

## Automated testing done

| Test | Coverage | Result |
|---|---|---|
| axe-core on page source, before and after the batch | 185 changed pages | Before: 34 heading-order, 14 role and 1 empty header issues. After: 0 |
| axe-core on page source | 201 pages, before the batch | The same three kinds of issue, plus 24 pages with link contrast flags. Those came from the scan's own stand-in link color |
| axe-core on live pages | 163 of 201 pages | No contrast failures. One extra issue comes from the LibreTexts glossary tool, not your pages. LibreTexts then refused the scanner, so 38 pages were not scanned live. Only these totals were kept |
| Try It widget and practice page | 8 pages at 2 screen widths | Run before the batch |
| Spoken descriptions of question drawings | 541 drawings, 58 letter tags | Every tag and figure is described. No description gives away the key by its words |
| Changed questions in the real widget at phone width | 125 questions | All answer correctly, none overflow |

The color contrast test was left out of the before and after run, because that run does not load the site's styles.

## Manual testing done

- Alt text of every figure was read next to the figure.
- Link contrast was measured on the live site, where the real color is used. It is 4.84 to 1 and passes.

## WCAG criteria looked at

1.1.1 text alternatives, 1.3.1 structure, 1.3.2 order, 1.4.1 color, 1.4.3 contrast, 1.4.10 reflow (widgets only), 2.4.4 link purpose, 2.4.6 headings, 3.1.1 language, 4.1.2 name, role and value.

## Corrected in the batch

- Alt text that gave away an answer, on question pictures in Chapters 1, 3, 5, 8 and 11.
- Heading order on 23 pages.
- **Try It drawings.** Screen-reader users could not answer questions about lettered atoms, graphs, flow charts, cycles or enzyme cartoons. All of these are now described in words.
- The label "Carbamoyl phosphate" was cut off in the urea cycle, and arrows on the left side of cycles pointed the wrong way.

Major items corrected:

- **ch01-d-F027** (Major, 1.9: Chapter Guide - Bonding Review - Lewis Structures and Intermolecular Forces (597062)): The alt text of the question picture gives away the answer.
- **ch03-b-F012** (Major, 3.8: Structure and Nomenclature of Aromatic Compounds (597085)): The alt text of a question picture gives away the answer.
- **ch03-b-F013** (Major, 3.8: Structure and Nomenclature of Aromatic Compounds (597085)): Same leak as picture 1: the alt text says 'A benzene ring with Cl atoms on opposite carbons' on a question that asks whether the compound is aromatic.
- **ch03-d-F007** (Major, 3.10: Practice Problems (597087)): The alt text of the question picture names the parent and the substituent ('a cyclopentene ring with an ethyl group'), which is most of the name the problem asks for.
- **ch03-d-F008** (Major, 3.10: Practice Problems (597087)): The alt text of the question picture calls the ring 'a benzene ring', which answers part (a) (aromatic or an ordinary cycloalkene, and how can you tell from the drawing).
- **ch05-c-F019** (Major, 5.7: Practice Problems (597108)): The alt text of the question picture calls C2 and C3 'a chiral carbon', which gives a screen-reader user the answer to part (a), 'How many chiral carbons does the molecule have?'
- **ch08-a-F004** (Major, 8.1: Carbohydrates (597134)): The question asks which compounds are carbohydrates, and the alt text of choice (a) starts 'A three-carbon sugar', which gives the answer to a screen-reader user.
- **ch08-b-F006** (Major, 8.6: Disaccharides (597139)): The alt text of the question picture gives away part (a).
- **ch08-c-F001** (Major, 8.8: Chapter Guide - Carbohydrates (597141)): The alt text on the QUESTION picture names the two rings ('glucose ring', 'fructose ring').
- **ch08-c-F007** (Major, 8.9: Practice Problems (597142)): The alt text opens 'Fischer projection of an aldohexose', which is the answer to part (a), 'classify it'.
- **ch08-c-F008** (Major, 8.9: Practice Problems (597142)): The alt text says the picture shows 'two six-membered glucose rings' and that the CH2 group 'is carbon 6 of the lower ring'.
- **ch11-c-F001** (Major, 11.9: Practice Problems (597174)): The alt text of this QUESTION figure gives away the answers to parts (a) and (b): it says curve B 'eventually reaches the same maximum rate as curve A' and curve C 'never catches up'.
- **bank-chirality-1-F013** (Major, fb-3B-0646): The question asks which labeled carbon (a, b, c or d) is chiral, but the screen-reader description of the structure does not say where the labels are.
- **bank-chirality-1-F014** (Major, fb-3B-0647): Same gap as fb-3B-0646: the labels a–d are not in the screen-reader description, so the question cannot be answered without seeing the picture.
- **bank-lipids-1-F006** (Major, fb-3B-0855): The question asks which lettered position (a–d) is in the nonpolar interior, but the screen-reader description never mentions the letters or where they are.
- **bank-lipids-1-F007** (Major, fb-3B-0945): The question asks which letter marks the β carbon, but the screen-reader description gives no letters.
- **bank-lipids-1-F008** (Major, fb-3B-0946): Same drawing as fb-3B-0945: the question asks which letter is the omega carbon, and the screen-reader description gives no letters.
- **bank-nucleic-1-F001** (Major, fb-3B-0844): The question asks "which labeled group is removed", but the spoken description of the nucleotide never says where labels a, b, c and d are.
- **bank-nucleic-1-F002** (Major, fb-3B-0845): The question asks "which labeled position bonds to the next phosphate", but the spoken description of the nucleotide never says where labels a, b, c and d are.
- **bank-nucleic-1-F003** (Major, fb-3B-0846): The question asks "which labeled position proves DNA", but the spoken description of the nucleotide never says where labels a, b, c and d are.
- **bank-nucleic-1-F004** (Major, fb-3B-0847): The flow diagram is announced to screen readers only as "metabolic pathway".
- **bank-nucleic-1-F005** (Major, fb-3B-0848): Same defect as fb-3B-0847: the diagram is announced only as "metabolic pathway", so a screen-reader user never hears DNA → pre-mRNA → mature mRNA → Protein or which arrow is step 1, 2 or 3.
- **bank-nucleic-1-F006** (Major, fb-3B-0849): The melting-curve graph is announced to screen readers only as "graph".

## Remaining barriers

- **front-a-F001** (Major, Accessibility Conformance Report (598376)): The report says "The book has no audio-only media." That is no longer true: all 125 section pages now open with a "Listen to this section" recording (an audio-only file in a framed player).
- **front-a-F002** (Major, Accessibility Conformance Report (598376)): The report describes tests of an older book.
- **front-a-F005** (Major, About This Book (597270)): The statement says the Try It widgets "and games ... work from the keyboard" and that the games have no required timed mode.
- **back-a-F013** (Moderate, Glossary (488232)): In the displayed glossary each definition is one long link: the link text is the entire definition, the Spanish line and "[CC BY 4.0; Daniel Kwasniewski]".
- **ch01-a-F002** (Moderate, 1: Bonding Review - Lewis Structures and Intermolecular Forces (597039)): Box titles are plain paragraphs (<p class="boxtitle">), not headings.
- **ch01-d-F009** (Moderate, 1.8: Intermolecular Interactions (597061)): The heading levels give a wrong outline. 'London Dispersion Forces' (h3) sits under 'Hydrogen Bonding and DNA' (h2), so the third IMF reads as a sub-topic of DNA. The three IMF sections are not at one level with their neighbours, Example 4 is an h3 while …
- **ch09-a-F009** (Moderate, 9.2: Fats and Oils (597145)): The data table has no row header cells. Each fat or oil name is a plain td, so a screen reader reads '27' or '62' without saying which fat it belongs to.
- **ch14-a-F004** (Moderate, 14: Metabolism and Energy Production (597052)): The alt text says the micrograph shows "dark mitochondria packed between" the myofibrils.
- **back-b-F021** (Moderate, Accessibility Conformance Report (598376)): The Accessibility Conformance Report says "The book has no audio-only media", but the section pages now have read-aloud audio recordings. (Outside my packet; found while checking media credits.)
- **front-a-F003** (Moderate, Accessibility Conformance Report (598376)): Several "Supports" ratings rest on less evidence than the word suggests, and two remarks are contradicted by the front matter itself.
- **front-a-F006** (Moderate, About This Book (597270)): "Every figure ... carries a text description for screen readers and a visible caption" is not true for captions: about half of the pictures in the chapters are inline drawings with alt text but no visible caption. "Built to meet WCAG 2.1 AA" also reads as …
- **front-a-F007** (Moderate, About This Book (597270)): The sentence implies the published version was scanned.
- **front-a-F020** (Moderate, About This Book (597270)): The only ways given to report an error or a barrier are "tell your instructor" and a GitHub issue.
- **bank-carbs-1-F005** (Moderate, fb-3B-0735): The drawing hides the carbon numbers on purpose (no "nums"), so a sighted student must find the carbon bonded to two oxygens.

## Needs a qualified person

1. Listen to a full section, a table, an equation and a Try It set with VoiceOver and NVDA.
2. Check that the new drawing descriptions are clear and not too long. Some large molecules take a while to hear.
3. Play each study game with only the keyboard.
4. Check caption accuracy. Four videos have only automatic captions.
5. Test the read-aloud player, then correct the accessibility report. It still says the book has no audio.
6. Check the tagged PDF after it is rebuilt.
