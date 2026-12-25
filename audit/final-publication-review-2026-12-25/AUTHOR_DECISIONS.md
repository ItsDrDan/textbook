# Decisions for Dr. Dan

*Audit date: December 25, 2026. Branch: `audit/2026-12-25-final-publication`. The correction batch (GU) was published to LibreTexts and GitHub on December 25, 2026, with the author's approval.*

533 findings need your judgment. They were not changed. The 306 Major and Moderate ones are listed here by chapter. The 227 Minor ones are in `MASTER_AUDIT_LOG.csv` (filter "Open: author decision"). Suggested wording is in the "Proposed fix" column.

## Decide these first

1. **CK-12 text in 7.10** and **OpenStax credits** (back-b-F004, back-b-F001, ch01-d-F001).
2. **Figure 7.5.1**: the hydrogen bond is drawn from oxygen to oxygen, with no hydrogen. **Figure 7.6.1**: the equation leaves out water.
3. **Page summaries**: approve the drafts in `corrections/page_summaries.json`. The ones for 14.1 and 15.1 are wrong on the live site.
4. **Accessibility statement and report** (front-a-F001, F002, F005).
5. **Soap and urine labs** (cur-b-F001).
6. **One value for each**: ether oxygen angle (105° or 109°), aspartic acid pI (3.0 or 2.8), and whether vitamin K is listed as a coenzyme.
7. **Learning objectives**: name the skills you already teach and test, such as Markovnikov's rule.

## Front matter

- **front-a-F001** (Major, Front Matter: Accessibility Conformance Report): The report says "The book has no audio-only media." That is no longer true: all 125 section pages now open with a "Listen to this section" recording (an audio-only file in a framed player).
- **front-a-F002** (Major, Front Matter: Accessibility Conformance Report): The report describes tests of an older book.
- **front-a-F005** (Major, Front Matter: About This Book): The statement says the Try It widgets "and games ... work from the keyboard" and that the games have no required timed mode.
- **back-b-F021** (Moderate, Front Matter): The Accessibility Conformance Report says "The book has no audio-only media", but the section pages now have read-aloud audio recordings. (Outside my packet; found while checking media credits.)
- **cur-c-F032** (Moderate, Course Outline Alignment (Laboratory); 9.2): The Alignment page says only one outline lab topic is missing from the lab manual.
- **front-a-F003** (Moderate, Front Matter: Accessibility Conformance Report): Several "Supports" ratings rest on less evidence than the word suggests, and two remarks are contradicted by the front matter itself.
- **front-a-F006** (Moderate, Front Matter: About This Book): "Every figure ... carries a text description for screen readers and a visible caption" is not true for captions: about half of the pictures in the chapters are inline drawings with alt text but no visible caption. "Built to meet WCAG 2.1 …
- **front-a-F007** (Moderate, Front Matter: About This Book): The sentence implies the published version was scanned.
- **front-a-F009** (Moderate, Front Matter: About This Book): The box states as fact that sections using the book "qualify as zero-textbook-cost sections under California Education Code section 66406.9".
- **front-a-F010** (Moderate, Front Matter: About This Book): "All practice problems and examples are original" is too broad.
- **front-a-F012** (Moderate, Front Matter: About This Book): The licensing statement does not say what license applies to (a) the roughly 1,160 uncaptioned inline pictures, and (b) figures the author redrew from a source-book figure on a CC BY-NC-SA page.
- **front-a-F013** (Moderate, Front Matter: About This Book): The book was supported by a state-funded OER award, yet the Try It widget code and the study games built for it are "all rights reserved", and 95 pages are CC BY-NC-SA. Many California OER and ZTC grants require new work to be released CC …
- **front-a-F016** (Moderate, Front Matter: About This Book): The "Listen to this section" recordings on all 125 section pages are not mentioned anywhere in the front matter, and the AI statement does not say the narration is a computer voice.
- **front-a-F020** (Moderate, Front Matter: About This Book): The only ways given to report an error or a barrier are "tell your instructor" and a GitHub issue.
- **front-a-F029** (Moderate, Front Matter: Course Outline Alignment): The page says one outline lab topic is not yet in the lab manual (urine analysis).
- **front-a-F037** (Moderate, Front Matter: TitlePage): The title-page QR code is hard-coded to the book's /Workbench/ address, and every page of the book lives under /Workbench/. If the book is moved to its permanent LibreTexts location for release, the printed QR code will break.

## Chapter 1

- **ch01-d-F001** (Major, 1.8): The attribution names only Ball, Hill and Scott as the text source, but a large share of the adapted text comes from OpenStax Chemistry 2e, Section 10.1, which is not credited for text anywhere on the page (only for five figures).
- **back-b-F007** (Moderate, 1.4): Three figures credited "Figure from The Basics of General, Organic, and Biological Chemistry by Ball, Hill and Scott, CC BY-NC-SA 3.0" are OpenStax Chemistry 2e figures.
- **back-b-F018** (Moderate, 1.4): The foot of the page says "Written by Daniel Kwasniewski, Fresno City College, with text adapted from ...", but most of the page is the adapted text.
- **ch01-a-F002** (Moderate, 1): Box titles are plain paragraphs (<p class="boxtitle">), not headings.
- **ch01-a-F012** (Moderate, 1.2): The caption credits this figure to Ball, Hill and Scott (CC BY-NC-SA 3.0), but the image is a CK-12 Foundation graphic that was dropped into the LibreTexts copy of the Ball page without credit.
- **ch01-a-F026** (Moderate, 1.4): Both captions credit Ball, Hill and Scott, but both images come from a CK-12 FlexBook.
- **ch01-a-F028** (Moderate, 1.4): The page carries two different credit and license statements.
- **ch01-b-F003** (Moderate, 1.5): The table gives about 105° for the O of an alcohol or ether. 105° is the water angle.
- **ch01-b-F009** (Moderate, 1.5): The sentence 'CCl4 is said to have a tetrahedral shape:' ends with a colon but no picture follows.
- **ch01-b-F012** (Moderate, 1.5): Both figures are third-party raster images credited to 'The Basics of General, Organic, and Biological Chemistry by Ball, Hill and Scott, CC BY-NC-SA 3.0'.
- **ch01-c-F012** (Moderate, 1.7): The page gives two rules for a Lewis structure.
- **ch01-d-F008** (Moderate, 1.8): The two objectives ('Define phase' and 'Identify the types of interactions between molecules') do not cover what the page teaches and tests: deciding whether a molecule can hydrogen bond with itself or with water, and using IMFs to compare …
- **ch01-d-F009** (Moderate, 1.8): The heading levels give a wrong outline. 'London Dispersion Forces' (h3) sits under 'Hydrogen Bonding and DNA' (h2), so the third IMF reads as a sub-topic of DNA. The three IMF sections are not at one level with their neighbours, Example 4 …
- **ch01-d-F010** (Moderate, 1.8): The answer names the O of the OH and the carbonyl O as the only acceptors.
- **cur-a-F001** (Moderate, Chapters 1 to 5): Each chapter has two sets of objectives that do not agree.
- **cur-a-F002** (Moderate, 1.1): A tested skill has no objective: reading a charge on C, N or O from its bonds and lone pairs.
- **cur-a-F004** (Moderate, 1.3): Two tested skills have no objective: formal charge, and finding the error in a Lewis structure.
- **cur-a-F005** (Moderate, 1.4): Objective 1 names bond length, which is taught but never practiced.
- **cur-a-F006** (Moderate, 1.5): Bond angles are a COR item and are tested, but the objective says only "general shape".
- **cur-a-F007** (Moderate, 1.6): The objective lists five families, but the page teaches and the problems test the whole functional group table.
- **cur-a-F008** (Moderate, 1.7): Objective 1 does not use the COR names for the structures the page teaches.
- **cur-a-F009** (Moderate, 1.8): The most tested skills on this page have no objective: ranking boiling and melting points by intermolecular forces and predicting water solubility.

## Chapter 2

- **ch02-a-F010** (Moderate, 2.3): The page gives a naming shortcut that contradicts its own definition.
- **ch02-a-F021** (Moderate, 2.4): The two objectives cover only condensed and line-angle formulas.
- **ch02-a-F027** (Moderate, 2.5): The recipe has no rule for two chains that tie for longest.
- **ch02-a-F036** (Moderate, 2.6): This photo is not the author's. Its caption names the source (NASA Goddard / MODIS Rapid Response Team, with a link) but gives no license or public-domain statement, which the book's own rule requires for every third-party captioned figure.
- **ch02-a-F040** (Moderate, 2.6): The cited paper does not support the first half of the sentence it is attached to.
- **ch02-b-F002** (Moderate, 2.7): The Section 2.7 widget asks for things the book has not taught yet at this point: IUPAC names of haloalkanes such as chloromethane and bromoethane (taught in 2.8), cyclohexane, chlorocyclohexane and bromocyclohexane (rings are 2.9), and …
- **ch02-b-F004** (Moderate, 2.7): The only learning objective is 'To identify the main chemical properties of alkanes.' The page also teaches and practices three more skills that the Chapter Guide lists as chapter objectives: balancing combustion equations, writing …
- **ch02-b-F010** (Moderate, 2.8): The objective says students will 'write formulas for these compounds given names', but every example and exercise on the page goes the other way (formula or structure → name).
- **ch02-b-F033** (Moderate, 2.10): The Chapter 2 Try It set includes fb-3B-0789, whose answer choices are 'constitutional isomers, enantiomers, diastereomers, identical' and whose two ring drawings use wedge bonds.
- **cur-a-F011** (Moderate, 2.2): The on-page practice does not practice the objective, and a COR item taught here has no objective.
- **cur-a-F012** (Moderate, 2.3): Three tested skills have no objective, two of them COR items.
- **cur-a-F013** (Moderate, 2.4): A whole COR item, classifying carbons, is taught and tested here with no objective on any section page.
- **cur-a-F015** (Moderate, 2.7): The objective is too general. Three tested skills, covering two COR items, have no objective.
- **cur-a-F016** (Moderate, 2.9): A COR item taught here has no objective: rings are not flat.

## Chapter 3

- **ch03-a-F008** (Moderate, 3.2): The embedded lab teaches E/Z naming, which the book's conventions exclude ('no E/Z').
- **ch03-a-F018** (Moderate, 3.4): The single objective names only addition of hydrogen, halogens and water.
- **ch03-a-F019** (Moderate, 3.4): The model equations leave the catalyst off the arrow.
- **ch03-c-F001** (Moderate, 3.9): The table says it lists "Every reaction in this chapter that you are expected to write," but it has no row for elimination.
- **cur-a-F018** (Moderate, 3.1): Three tested skills have no objective on this page: the general formulas of unsaturated hydrocarbons, naming cycloalkenes, and naming alkynes.
- **cur-a-F021** (Moderate, 3.3): The page carries the whole COR item on physical properties of aromatic compounds, and ranks alkynes too, but its title and objective name only alkenes.
- **cur-a-F022** (Moderate, 3.4): The objective names three additions. The page also teaches and tests hydrohalogenation, Markovnikov’s rule, elimination with Zaitsev’s rule and combustion, none of which has an objective.
- **cur-a-F024** (Moderate, 3.7): A whole COR item, the three substitution reactions of benzene, is taught and tested here with no objective.
- **cur-a-F025** (Moderate, 3.8): Objective 3 (write formulas from names) is not practiced anywhere.

## Chapter 4

- **ch04-a-F001** (Moderate, 4): The chapter page blurb for 4.10 says the section covers "the pKa scale".
- **ch04-a-F018** (Moderate, 4.3): The page says 'an ether is less soluble than an alcohol with a similar alkyl group', but the Professor Tip lower on the same page says diethyl ether 'dissolves in water about as well as 1-butanol', and Section 4.8 says an ether's …
- **ch04-b-F001** (Moderate, 4.5): The three learning objectives cover only 'two types of reactions' and the oxidation of 1° and 2° alcohols.
- **ch04-b-F010** (Moderate, 4.5): The box makes toxicology and treatment statements with no source on this page: fomepizole and ethanol as antidotes, isopropyl alcohol giving acetone and ketones 'usually without the acidosis', ethylene glycol ending in oxalic acid, and how …
- **ch04-b-F012** (Moderate, 4.6): The single objective uses the word 'polyhydric', which is never defined or used again on the page, and it does not cover what the page teaches and tests: more OH groups raise boiling point and solubility, and why ethylene glycol is a …
- **ch04-b-F015** (Moderate, 4.6): Propylene glycol is called 'essentially nontoxic' in the section text, and the nursing box says its low toxicity 'is what makes that use acceptable' for injectable drugs, with no qualification.
- **ch04-b-F018** (Moderate, 4.6): The page gives no source for any of its health or reference statements: ethylene glycol poisoning through oxalate and kidney failure, propylene glycol being 'essentially nontoxic' and metabolized to lactate and pyruvate, xylitol and …
- **ch04-b-F020** (Moderate, 4.7): The single objective ('describe the structure and uses of some phenols') does not cover the two things the Lecture Connection says are tested: naming phenols and the acidity difference between phenols and alcohols (with the ferric chloride …
- **ch04-b-F028** (Moderate, 4.8): This page teaches that an ether 'dissolves in water about as well as its isomeric alcohol'.
- **ch04-d-F001** (Moderate, 4.11): The table says it lists "Every reaction in this chapter that you are expected to write," but it leaves out the neutralization of a phenol (or thiol) with NaOH. Section 4.10 tells students to write that equation, and Exercise 6 on this same …
- **cur-a-F028** (Moderate, 4.2): A COR item taught here has no objective and no practice on the page: sorting constitutional isomers as skeletal, positional or functional.
- **cur-a-F029** (Moderate, 4.3): The COR and the practice ask students to rank.
- **cur-a-F030** (Moderate, 4.4): The COR item on reversibility is taught only here, has no objective and has no practice on the page.
- **cur-a-F031** (Moderate, 4.5): The objectives cover oxidation only. Dehydration and Zaitsev’s rule, two COR items, are taught at length and heavily tested with no objective.
- **cur-a-F032** (Moderate, 4.6): The practice tests ranking and naming, which the objective does not name.
- **cur-a-F033** (Moderate, 4.7): Naming phenols is a COR item and is what the page practices, but the objective does not name it.
- **cur-a-F034** (Moderate, 4.8): IUPAC alkoxy names and functional group isomers are taught and tested, but the objectives say only "Name simple ethers".
- **cur-a-F035** (Moderate, 4.9): Naming thiols is a COR item and is taught and tested here with no objective.

## Chapter 5

- **ch05-a-F001** (Moderate, 5): The summary printed under the 5.3 link is left over from the source book and does not describe the page students open.
- **ch05-a-F022** (Moderate, 5.3): The only exercise for the objective 'Recognize hemiacetals and acetals, including cyclic ones, in a structure' gives no structures.
- **ch05-b-F001** (Moderate, 5.4): The paragraph first says H2 with a metal catalyst is for C=C and that a C=O becoming C-OH is written [H], then the next sentence and its figure show H2/Ni reducing both the C=C and the C=O of 3-pentenal to 1-pentanol.
- **ch05-b-F003** (Moderate, 5.4): Several clinical statements have no source, although the page cites sources for two neighbouring claims (lactate, disulfiram).
- **ch05-b-F015** (Moderate, 5.5): Fischer projections and D/L labels are used (Figure 5.5.6, the three bullets, and the worked example) before the page explains what a Fischer projection is or how D and L are read; that explanation comes in the next subsection.
- **ch05-c-F001** (Moderate, 5.6): The Chapter Guide never mentions the iodoform test, but Section 5.7 tests it three times (Problems 5.7, 5.36, 5.55) and the lab uses it.
- **ch05-c-F020** (Moderate, 5.7): The key (B, butanal) is right, but choice C (ethanal) can only be ruled out by knowing that ethanal gives a positive iodoform test.
- **ch05-c-F023** (Moderate, 5.7): The answer says 2-pentanol is slightly more soluble in water than 2-pentanone and explains why.
- **ch05-c-F024** (Moderate, 5.7): The answer says 2-pentanol is slightly more soluble in water than 2-pentanone and explains why.
- **ch05-c-F025** (Moderate, 5.7): The problem describes a nurse using a Clinitest tablet on an infant's urine as present-day practice.
- **cur-a-F039** (Moderate, 5.1): A COR item, priority of functional groups, is taught and tested here with no objective.
- **cur-a-F041** (Moderate, 5.2): Objective 3 is only partly taught on this page and not practiced here.
- **cur-a-F043** (Moderate, 5.5): Objectives 1 and 2 (sorting isomers) are taught but have no practice on this page or in the Chapter 5 Practice Problems.
- **cur-a-F044** (Moderate, 5 (chapter landing page)): Two section summaries on the chapter landing page describe content the pages do not teach, and one has the chemistry backward.

## Chapter 6

- **ch06-a-F002** (Moderate, 6): The summary shown to students under the 6.10 link says the page covers 'direction of acid-base equilibrium based on the pKa of acids involved, and some simple organic acid-base elementary reaction steps'.
- **ch06-a-F023** (Moderate, 6.3): The tip presents an unsupported explanation as something 'you can predict': that the C5-C10 acids smell because they are 'only slightly soluble in the water of saliva, so they linger on surfaces and skin'.
- **ch06-b-F024** (Moderate, 6.7): Section 6.7 teaches the chapter's main reaction but has no worked example and no exercise with an answer on the page.
- **ch06-c-F002** (Moderate, 6.8): The atom colors in the solution equation do not follow the sentence right above it.
- **ch06-c-F017** (Moderate, 6.10): Learning Objective 2 says students will write acid-base reactions of carboxylic acids and amines, and the Summary says 'amines react with acids to form ammonium salts'.
- **ch06-c-F018** (Moderate, 6.10): Two statements a few lines apart look like a contradiction to a first-time student, and the page does not connect them: 'in water only a small fraction of the molecules give up their proton' (How weak is weak?) and 'more than 99% ... exist …
- **ch06-c-F019** (Moderate, 6.10): The box says a large salicylate overdose results in metabolic acidosis, 'a blood pH below 7.35'.
- **ch06-c-F020** (Moderate, 6.10): The page has three learning objectives but no worked example and no in-page question with a shown answer.
- **ch06-d-F004** (Moderate, 6.11): The table is introduced as "Every reaction in this chapter that you are expected to write" but lists only four.
- **ch06-d-F005** (Moderate, 6.11): The map hangs 'Phosphate esters' off the central box 'Acyl group C(=O)–' with the arrow label 'with phosphate'.
- **cur-b-F002** (Moderate, 6.3): COR partial coverage: ranking by melting point is missing for carboxylic acids, esters and amines.
- **cur-b-F004** (Moderate, 6.1): Objectives cover naming only. Three tested skills have no objective: the acyl group (the one COR item under Structures), drawing a structure from a name, and naming with hydroxy, alkoxy and oxo substituents and benzoic acid derivatives.
- **cur-b-F006** (Moderate, 6.3): The solubility objective names comparisons the page does not make or practice.
- **cur-b-F007** (Moderate, 6.4): The objectives say 'name' and 'describe', but the page tests writing equations, naming salts and explaining salt solubility.
- **cur-b-F008** (Moderate, 6.5): Three tested skills have no objective: drawing an ester from its name, finding the acid and alcohol parts of an ester, and classifying isomers of acids and esters.
- **cur-b-F009** (Moderate, 6.6): The solubility objective names comparisons with alcohols that the page does not teach or practice.
- **cur-b-F010** (Moderate, 6.7): The objective is vague and the main tested skill, predicting the ester, has no objective.
- **cur-b-F011** (Moderate, 6.9): One objective uses 'Understand' and is never practiced.
- **cur-b-F012** (Moderate, 6.10): One objective promises amine reactions that the page defers to Chapter 7.

## Chapter 7

- **back-b-F004** (Major, 7.10): Most of the adapted text of this section is CK-12 Foundation text, credited here to "LibreTexts" and released as CC BY-NC-SA. LibreTexts itself labels the same text "CK-12 license", which is not a Creative Commons license: it requires …
- **ch07-b-F009** (Major, 7.5): The hydrogen bond between water and the carbonyl oxygen is drawn from the water O to the carbonyl O, with no hydrogen between them.
- **ch07-b-F014** (Major, 7.6): The amidation equation in the figure is not balanced: acetic acid + methylamine → N-methyl acetamide, with no water shown and no 'heat'.
- **ch07-a-F011** (Moderate, 7.1): In both drawings the label is written 'NH' and the bond to the methyl group starts at the top of the H, not at the N. The methyl looks bonded to hydrogen (C-N-H-C).
- **ch07-a-F024** (Moderate, 7.3): The two objectives ('Name the typical reactions that take place with amines'; 'Describe heterocyclic amines') do not match what the page teaches and tests: writing the reaction of an amine with water and with an acid, naming the ammonium …
- **ch07-a-F027** (Moderate, 7.3): 'After the binge, dopamine is depleted in less than an hour' is an unsupported claim carried over from the source text; the NIDA page cited in the box does not say it. 'This leaves the user...' also labels the person by the drug use; …
- **ch07-a-F031** (Moderate, 7.3): The three checks do not cover a ring nitrogen that is part of a C=N (pyridine type).
- **ch07-b-F010** (Moderate, 7.5): The objectives do not match the page. They ask for comparison with alcohols (boiling point) and with alkanes and alcohols (solubility), but the page gives no alcohol or alkane data and never makes those comparisons.
- **ch07-b-F011** (Moderate, 7.5): Second half of the objective mismatch above: the solubility objective names alkanes and alcohols, which the page does not compare.
- **ch07-b-F016** (Moderate, 7.6): The course outline (COR 8.6) names this reaction type 'nucleophilic acyl substitution – amidation'.
- **ch07-b-F029** (Moderate, 7.9): Both figures are credited only to 'Fundamentals of General, Organic, and Biological Chemistry (LibreTexts), CC BY-NC-SA 3.0'.
- **ch07-c-F005** (Moderate, 7.11): These two boxes make about ten drug and clinical statements (EpiPen contents and use, antihistamines, SSRI mechanism and time course, cholinergic crisis signs, lidocaine mechanism, 1:100,000 epinephrine, sulfite in cartridges, …
- **ch07-d-F002** (Moderate, 7.12): The text says the map shows 'Every organic reaction in Chapters 2–7', but the map has no arrow for amide hydrolysis (two of this chapter's four reactions), for X2 addition to an alkene, for acetal hydrolysis, for a 1° alcohol going on to …
- **ch07-d-F003** (Moderate, 7.12): On the map the arrow from Carboxylic acid to Amide has its arrowhead covered by the white box behind the label '+ amine, heat', so the line seems to stop in mid-air; the second arrow into Amide (from Amine) has no label.
- **ch07-d-F004** (Moderate, 7.12): The table is introduced as 'Every reaction in this chapter that you are expected to write', but it has only the amine + acid reaction for basicity.
- **ch07-d-F005** (Moderate, 7.12): Companion edit to the finding above: the all-chapters table repeats the Chapter 7 rows, so it lacks the same two reactions (amine in water; strong base freeing the amine from its salt).
- **cur-b-F003** (Moderate, 7.6): Decision to confirm: the COR item 'Nucleophilic acyl Substitution' is not named anywhere in the book.
- **cur-b-F013** (Moderate, 7.1): The first two objectives say the same thing, the naming objective is vague, and three tested skills have no objective.
- **cur-b-F014** (Moderate, 7.2): The page has no worked example and no printed exercise, and the solubility objective names a comparison with alkanes that the page does not make.
- **cur-b-F015** (Moderate, 7.3): Weakest objective match in the chapter. One objective is vague, one belongs to another section, and four tested skills (two of them COR items) have no objective.
- **cur-b-F016** (Moderate, 7.4): The first two objectives repeat each other.
- **cur-b-F017** (Moderate, 7.5): Both objectives name comparisons (with alcohols and alkanes) that the page now barely teaches and never practices.
- **cur-b-F018** (Moderate, 7.6): The objective says 'describe the preparation procedure', but the tested skill is predicting the amide.
- **cur-b-F019** (Moderate, 7.7): The one objective asks only that students identify the reaction.
- **cur-b-F021** (Moderate, 7.9): The first objective is never practiced or assessed.
- **cur-b-F022** (Moderate, 7.10): The objective is about how the polymers form.
- **cur-b-F023** (Moderate, 7.13): A Practice Problem tests a skill that no Chapter 7 section teaches.
- **lead-secondcheck-F009** (Moderate, 7.7): The box lists articaine with the amide anesthetics and then says amides are broken down 'mainly by enzymes in the liver'.

## Chapter 8

- **ch08-a-F027** (Moderate, 8.4): Figure 8.4.3 is covered only by the page line 'Captioned figures: Daniel Kwasniewski, CC BY 4.0, unless noted', but it does not look like the author's other drawings: serif type, small-capital D, italic Greek letters and wedge/hash ring …
- **ch08-b-F004** (Moderate, 8.5): The single objective ('To identify the physical and chemical properties of monosaccharides') does not name what the page teaches and tests: predicting reducing sugars, the Benedict's test, the three sugar acids and sugar alcohols.
- **ch08-b-F005** (Moderate, 8.5): Several health and reference claims have no source on the page: xylitol 'enters Streptococcus mutans and slows its growth'; sorbitol fermented slowly and xylitol almost not at all; Clinitest color scale (green = very little, brick-red = …
- **ch08-b-F011** (Moderate, 8.6): The two objectives cover only the structures and the monosaccharides of the three disaccharides.
- **ch08-b-F012** (Moderate, 8.6): Clinical claims with no source on the page: critical pH about 5.5 and 20 to 60 minutes for saliva to restore pH (Stephan curve); bedtime bottles and sucrose-sweetened liquid medicines 'cause' early childhood caries; lactulose mechanism and …
- **ch08-b-F033** (Moderate, 8.7): Health and reference claims with no source on the page: heparin structure and why it is not given by mouth; glycogen keeps blood glucose normal 'for most of a day'; alginate and carboxymethylcellulose uses in dentistry; starch 'more than …
- **cur-b-F025** (Moderate, 8.2): Most of COR item 9.2 is taught and tested on this page with no objective: Fischer projections and the four kinds of isomer.
- **cur-b-F026** (Moderate, 8.3): The only printed exercise tests a skill with no objective (blood glucose units and ranges).
- **cur-b-F027** (Moderate, 8.5): One broad objective sits over two COR items and at least three separately tested skills.
- **cur-b-F028** (Moderate, 8.6): The idea the page calls 'the single most-tested idea in the chapter' has no objective.
- **cur-b-F029** (Moderate, 8.7): The page has no printed worked example or exercise.

## Chapter 9

- **cur-b-F001** (Major, 9.2): The COR lab item 'Lipids: Saponification - Making Soaps; Properties of soaps' is not met by the lab the book points to.
- **ch09-a-F003** (Moderate, 9.2): The paragraph describes partial hydrogenation of vegetable oils into margarine and cooking fats in the present tense, as current practice.
- **ch09-a-F004** (Moderate, 9.2): The bullet says trans fats 'act like saturated fats in the body' and that diets high in either raise the LDL-to-HDL ratio.
- **ch09-a-F009** (Moderate, 9.2): The data table has no row header cells. Each fat or oil name is a plain td, so a screen reader reads '27' or '62' without saying which fat it belongs to.
- **ch09-a-F014** (Moderate, 9.2): The three objectives are the 2011 source's ('Explain why...', 'Describe the importance of key reactions...').
- **ch09-a-F021** (Moderate, 9.1): The page has one objective (recognize and classify fatty acids).
- **ch09-a-F023** (Moderate, 9.1): The text says corticosteroids suppress arachidonic acid release 'so they lower all three eicosanoid families, including leukotrienes.
- **ch09-a-F033** (Moderate, 9): The automatic summary shown under '9.2: Fats and Oils' is wrong or dated in three ways: it says 'saturated fats are animal-based and unsaturated oils are plant-based' (coconut and palm oil, and fish oil, are the exceptions the section …
- **ch09-b-F015** (Moderate, 9.4): 'Studies indicate that vitamin D may lessen the severity of the disease' has no source and is stronger than the evidence.
- **ch09-b-F019** (Moderate, 9.5): The objectives cover only membrane lipids and how the parts are arranged.
- **ch09-b-F030** (Moderate, 9.6): 'About half of the body's cholesterol is interspersed in the lipid bilayer of cell membranes.
- **ch09-b-F032** (Moderate, 9.6): The five source drawings are low-resolution and jagged, and in each one the bond from C8 to C14 stops short of ring D, so ring C looks open.
- **ch09-b-F033** (Moderate, 9.6): The lipoprotein drawing has no caption, no figure number and no credit, and the text never points to it.
- **ch09-b-F034** (Moderate, 9.6): The page has one objective ('To identify the functions of steroids produced in mammals').
- **ch09-c-F006** (Moderate, 9.7): The table leaves out several terms that the Learning Objectives and the sections' Professor Tips say students must know: hydrolyzable and non-hydrolyzable lipid (the first sort in Objective 1 and Summary 4), sphingomyelin and cerebroside …
- **ch09-d-F001** (Moderate, 9.8): The answer explains why ibuprofen does not help asthma but leaves out a safety point nursing students need: in some people with asthma, aspirin and other NSAIDs can trigger or worsen wheezing.
- **cur-b-F030** (Moderate, 9.1): Worst objective mismatch in these chapters.
- **cur-b-F031** (Moderate, 9.2): The reaction objective asks students to 'describe the importance' of the reactions, but the page and the problems ask them to predict and draw products.
- **cur-b-F032** (Moderate, 9.3): Both objectives use 'understand'. The part about infant respiratory distress syndrome is never practiced or assessed.
- **cur-b-F033** (Moderate, 9.4): Both objectives use 'understand'. The multiple sclerosis objective is never practiced or assessed.
- **cur-b-F034** (Moderate, 9.5): The COR item on membrane transport is taught and tested here with no objective.
- **cur-b-F035** (Moderate, 9.6): One objective about steroid functions sits on a page that also holds a COR item (fat-soluble vitamins), the lipid recognition table and a lipid panel calculation.

## Chapter 10

- **back-b-F019** (Moderate, 10.7): The credits for three panels exist only as small text inside the images, so a screen reader cannot read them and they cannot be checked.
- **ch10-a-F001** (Moderate, 10): The chapter page blurb for 10.4 says "proteins or polypeptides typically include 50 or more amino acids".
- **ch10-a-F003** (Moderate, 10): The blurb for 10.8 lists "coordinate covalent bonds" among the interactions that hold tertiary structure.
- **ch10-a-F006** (Moderate, 10.1): The single objective covers only classifying side chains.
- **ch10-a-F017** (Moderate, 10.2): The single objective does not mention the isoelectric point, drawing the forms at different pH, or net charge, which are the skills the page teaches and tests.
- **ch10-a-F018** (Moderate, 10.2): The rule in bold says that below the pI everything that can be protonated is, and above the pI everything that can lose H+ has.
- **ch10-a-F031** (Moderate, 10.4): The two objectives do not mention naming peptides, drawing them, counting peptide bonds, or hydrolysis, which the Lecture Connection calls "the lecture skills" and which the course outline lists.
- **ch10-a-F036** (Moderate, 10.4): In the top row of the slide the two amino acids have no plus sign between them and the condensation shows no water as a product, in a figure whose job is to show that condensation loses water.
- **ch10-c-F022** (Moderate, 10.11): The short rule ('below the pI, protonated; at the pI, zwitterion; above the pI, deprotonated') contradicts the sentence before it for the commonest case.
- **cur-b-F036** (Moderate, 10.1): Two of the three COR sub-items for this page are taught and tested with no objective: abbreviations and D/L.
- **cur-b-F037** (Moderate, 10.2): The one objective does not mention the isoelectric point or drawing the forms at different pH values, which are two COR sub-items and most of the practice.
- **cur-b-F038** (Moderate, 10.3): The biuret test is taught and tested with no objective.
- **cur-b-F039** (Moderate, 10.4): The skills the page names as its own (draw, name, count peptide bonds) and two COR items (naming peptides, hydrolysis) have no objective.
- **cur-b-F040** (Moderate, 10.5): Two of the four objectives (denaturation) are not practiced on this page and repeat the objectives of 10.10.
- **cur-b-F044** (Moderate, 10.9): The second half of the objective is not taught or practiced.
- **cur-b-F045** (Moderate, 10.10): Misfolding has an objective but no practice or assessment.

## Chapter 11

- **ch11-a-F018** (Moderate, 11.3): The Check files 'pH far from optimum' with heat as damage that 'is not undone by reversing the condition', but the solution to part (e) (pH 6 to 9) explains the loss as a change in the charges on R groups, which is a reversible effect.
- **ch11-a-F020** (Moderate, 11.3): The sentence ties heat stroke to 'above about 41–42 °C'.
- **ch11-a-F024** (Moderate, 11.1–11.3): These three figures come from lecture slides and are covered only by the page-bottom line 'Captioned figures: Daniel Kwasniewski, CC BY 4.0'.
- **ch11-a-F025** (Moderate, 11.4): The only example given for a noncompetitive inhibitor is cyanide, described as binding 'to the iron at cytochrome oxidase’s O2 site', which is in the active site.
- **ch11-b-F001** (Moderate, 11.5): The page has one learning objective, 'To explain why vitamins are necessary in the diet', left from the source text.
- **ch11-b-F002** (Moderate, 11.5): The text says 'The fat-soluble vitamins are not coenzymes.' That is true for A, D and E but not for vitamin K: vitamin K is the coenzyme of the carboxylase that finishes prothrombin and the other clotting proteins.
- **ch11-b-F003** (Moderate, 11.5): Second place with the same problem: 'None of the fat-soluble vitamins acts as a coenzyme in the usual sense'.
- **ch11-b-F011** (Moderate, 11.6): The shoe analogy mixes up the two sites it is meant to separate.
- **ch11-b-F023** (Moderate, 11.8): The summary says the fat-soluble vitamins 'are not coenzymes'.
- **ch11-b-F024** (Moderate, 11.8): The bullet lists 'Assuming fat-soluble vitamins are coenzymes' as a mistake and says the coenzymes come from the B vitamins.
- **cur-c-F001** (Moderate, 11.5): The page has one objective, and it covers a small part of what the page teaches and tests.
- **cur-c-F002** (Moderate, 11.2): Two tested skills have no objective, and both are named COR sub-items ('Specificity of enzymes' and 'Models of enzyme action').
- **cur-c-F003** (Moderate, 11.4): One tested skill has no objective: naming the inhibitor type of a given drug or poison.

## Chapter 12

- **ch12-a-F003** (Moderate, 12.1): The page has one objective (identify the molecules that make a nucleotide), but the only worked example and all of Practice 12.1 assess naming nucleosides and nucleotides and telling purine from pyrimidine, ribose from deoxyribose, and …
- **ch12-a-F018** (Moderate, 12.3): The figure label says 'reverse transcription (retroviruses only)', the caption says 'Only retroviruses run the dashed step' and the alt text says 'carried out only by retroviruses'.
- **ch12-a-F020** (Moderate, 12.3): The Professor Tip tells students that for exams they must know four enzymes (helicase, primase, DNA polymerase, DNA ligase) and the terms semiconservative, replication fork, leading and lagging strand and Okazaki fragments.
- **ch12-b-F026** (Moderate, 12.7): The single objective does not cover what the page mainly teaches and what the Lecture Connection says will be asked in class: classifying a mutation (substitution, insertion, deletion; silent, missense, nonsense, frameshift) and predicting …
- **ch12-b-F040** (Moderate, 12.8): The single objective ('To explain how viruses reproduce in cells') does not cover what the Professor Tip says students must be able to do: name the three groups of viruses with an example of each and explain why a retrovirus needs reverse …
- **cur-c-F004** (Moderate, 12.1): The page has one objective, about the parts of a nucleotide.
- **cur-c-F005** (Moderate, 12.2): The three objectives are taught and practiced.
- **cur-c-F006** (Moderate, 12.3): Two of the three objectives belong to other sections.
- **cur-c-F007** (Moderate, 12.4): The tested skills on this page are not named in its objectives.
- **cur-c-F008** (Moderate, 12.5): Two exercises test ideas the book has not taught yet.
- **cur-c-F009** (Moderate, 12.6): Both objectives say 'describe', but the page's tested skill is to use the code table to translate an mRNA. The Professor Tip tells students they must name the four stages of translation and the P and A sites, yet no objective says so and …
- **cur-c-F010** (Moderate, 12.7): The one objective covers causes of mutation and genetic diseases.
- **cur-c-F011** (Moderate, 12.8): The objective (how viruses reproduce) is taught and practiced.
- **cur-c-F012** (Moderate, 12.9): The second objective names fingerprinting and the Human Genome Project.
- **cur-c-F013** (Moderate, 12.11): Some taught or stated objectives have no problem on the Practice Problems page: the job of rRNA, splicing of pre-mRNA, causes of mutation (one case set question only), the named features of the genetic code, DNA fingerprinting, and the DNA …

## Chapter 13

- **ch13-a-F001** (Moderate, 13): The summary shown under the 13.2 link says ATP hydrolysis 'releases around 7.4 kcal/mol'.
- **ch13-a-F002** (Moderate, 13): The summary under the 13.3 link defines digestion wrongly: it says the digestion of carbohydrates, proteins and lipids is 'referred to as catabolism, occurring in three stages'.
- **ch13-a-F009** (Moderate, 13.1): The Lecture Connection calls catabolism 'exothermic' and anabolism 'endothermic' and asks students to label energy-releasing reactions that way, while the same page and 13.2 give the energy of ATP hydrolysis as a free-energy change (ΔG, …
- **ch13-a-F055** (Moderate, 13.3): The table says pancreatic amylase leaves 'maltose, maltotriose, small branched dextrins', but no enzyme in the table is given the job of finishing maltotriose or the α(1→6) branch points, and the next sentence says 'the three …
- **ch13-b-F013** (Moderate, 13.5): The objectives do not match what the page teaches and tests.
- **ch13-b-F028** (Moderate, 13.6): The text says mannose 'is beyond this course; for the record...', but Learning Objective 1 asks students to 'Trace fructose, galactose, and mannose into glycolysis', the Summary has a mannose bullet, and Exercise 1(b) and Exercise 7(c) …
- **ch13-b-F029** (Moderate, 13.6): The box names 'sulfonamide antibiotics' as a typical drug trigger of hemolysis in G6PD deficiency, and Exercise 6 is built on a sulfonamide antibiotic causing hemolysis two days later.
- **ch13-c-F025** (Moderate, 13.8): The box cites 'current American Diabetes Association guidance' with no document name, year or link, and 'current' will go out of date.
- **cur-c-F014** (Moderate, 13.5): The objectives do not name the two things this page is built to teach and that the COR stresses. (1) No objective asks the student to identify the reaction type, enzyme class and coenzyme of a step, although the COR says "Emphasis on …
- **cur-c-F015** (Moderate, 13.1): Objectives and content do not match in four ways. (1) Three of the four objectives start with "Understand". (2) Objective 4, on the structural features of enzymes, is taught in one note box and is not practiced on this page or in 13.11. …
- **cur-c-F016** (Moderate, 13.2): The single objective is broad and does not name what the page tests.
- **cur-c-F017** (Moderate, 13.3): Objective 1 promises more than the page gives.
- **cur-c-F018** (Moderate, 13.4): Objective 3 is only half met in this chapter.
- **cur-c-F019** (Moderate, 13.6): Mannose is treated three different ways on one page.
- **cur-c-F020** (Moderate, 13.9): Two mismatches. (1) Reading an HbA1c value is tested several times (Example 2, Exercises 5 and 8, Practice Problems 13.50) but no objective names HbA1c or glycation. (2) Objective 2 lists growth hormone, which is taught in one table row …

## Chapter 14

- **ch14-a-F001** (Major, 14): The summary shown under the 14.1 link states wrong chemistry and describes things the page does not teach: "the role of Thiolase in cleaving Acetyl-CoA to form Acyl-CoA" and "glycolysis as the primary pathway producing Acetyl-CoA …
- **ch14-a-F002** (Moderate, 14): The summary under the 14.2 link says "Each NADH can yield approximately 2.5–3 ATP, while FADH₂ yields 1.5–2 ATP".
- **ch14-a-F004** (Moderate, 14): The alt text says the micrograph shows "dark mitochondria packed between" the myofibrils.
- **ch14-a-F009** (Moderate, 14.1): The one objective ("To describe the role of acetyl-CoA in metabolism") does not cover what most of the page teaches and tests: the pyruvate → acetyl CoA step, its coenzymes, and the carbon count for glucose (Example 1, both practice items, …
- **ch14-a-F010** (Moderate, 14.1): The box makes several clinical statements (who gets thiamine deficiency, Wernicke encephalopathy signs, thiamine with or before IV dextrose, raised resting lactate as a clue) and gives no source.
- **ch14-a-F015** (Moderate, 14.2): The first objective, "Describe the reactions of the citric acid cycle", is not taught on this page; the page says the eight steps "are taught in Section 14.3".
- **ch14-b-F002** (Moderate, 14.4): The page gives two different counts for the H+ that pass through ATP synthase per ATP. The equation and the small 'two parts' figure send 4 H+ through the enzyme for one ATP. The Figure 14.4.2 caption (8 H+ per turn, 3 ATP per turn) and …
- **ch14-b-F004** (Moderate, 14.4): Two of the three objectives start with 'Understand', which a student cannot check.
- **ch14-c-F005** (Moderate, 14.6): All four branches hang from 'Acetyl CoA', so three of the four linking phrases do not make a true statement when read as a concept map: 'Acetyl CoA - NADH, FADH2 go to - Electron transport', 'Acetyl CoA - H+ flows back through - ATP …
- **ch14-c-F025** (Moderate, 14.7): Part (c) asks why exposing plaque to oxygen favors less acid-producing species, and the answer says that many of the most acid-tolerant plaque organisms are anaerobes and that aerobic species then compete and make less acid.
- **cur-c-F021** (Moderate, 14.1): The one objective names only the role of acetyl CoA. The page also teaches and practices two skills that no objective names: the pyruvate to acetyl CoA step (reaction type, enzyme class, coenzymes) and the carbon balance of one glucose.
- **cur-c-F022** (Moderate, 14.2): Objective 1 asks students to describe the reactions of the cycle, but this page no longer teaches them and sends the reader to 14.3.
- **cur-c-F023** (Moderate, 14.3): The page has a single objective and its verb, 'Understand', cannot be measured.
- **cur-c-F024** (Moderate, 14.4): Objectives 2 and 3 use 'Understand', which cannot be measured.
- **cur-c-F025** (Moderate, 14.5): Food energy calculations (4, 4 and 9 kcal per gram) are taught on this page and tested in eight Practice Problems (14.7, 14.11, 14.30 to 14.35), but no objective on this page or anywhere in Chapter 14 names the skill.

## Chapter 15

- **ch15-a-F001** (Major, 15): The blurb says Section 15.1 'recommends omega-3 fatty acids for better LDL and HDL balance'.
- **ch15-a-F002** (Moderate, 15): Several section blurbs on the chapter page are left over from the source pages.
- **ch15-a-F012** (Moderate, 15.1): 'High triglycerides often mean that extra carbohydrate is being turned into fat by lipogenesis' overstates one cause.
- **ch15-a-F022** (Moderate, 15.2): The section teaches that glucagon binds receptors on the fat cell and switches on hormone-sensitive lipase, and treats glucagon as the main fasting signal in adipose tissue.
- **ch15-a-F023** (Moderate, 15.2): 'The activated lipase hydrolyzes all three ester bonds' gives hormone-sensitive lipase the whole job.
- **ch15-a-F026** (Moderate, 15.2): The tip says extra glucose becomes fatty acids in the liver and that 'carbohydrate supplies both the material and the permission'.
- **ch15-a-F030** (Moderate, 15.2): 'Body fat is the running total of calories in minus calories out ... (obesity is this store grown large enough to harm health)' presents body size as simple arithmetic.
- **ch15-a-F031** (Moderate, 15.2): For a patient with unexplained weight loss and fruity breath, the box says 'A referral for a blood glucose test is appropriate.' Fruity breath is a sign of ketones and possible diabetic ketoacidosis, which CDC lists as a reason to go to …
- **ch15-a-F044** (Moderate, 15.3): The only objective is to describe activation and the carnitine shuttle, and the practice asks students to order the shuttle steps, but the shuttle is described in words only.
- **ch15-b-F012** (Moderate, 15.4): Obesity is called simply 'a preventable condition'.
- **ch15-b-F013** (Moderate, 15.4): The text says obesity 'is measured in terms of' BMI and gives the cut-offs with no limits.
- **ch15-b-F022** (Moderate, 15.5): The single objective ('Describe the structure and function of ketone bodies') does not cover what the page mainly teaches and tests: why ketone bodies form, the steps of ketogenesis, and ketosis versus ketoacidosis (the section title and …
- **ch15-b-F030** (Moderate, 15.5): Several clinical statements have no source: urine strips detect acetoacetate but not β-hydroxybutyrate and can look worse during recovery; euglycemic DKA with SGLT2 inhibitors; the two-way link between diabetes and periodontitis; the …
- **ch15-b-F035** (Moderate, 15.7): The single objective ('List the steps of protein digestion') leaves out half the page: the amino acid pool and nitrogen balance, which the page says 'show up on every exam', the worked example is about, and the course outline lists (COR …
- **ch15-b-F040** (Moderate, 15.7): The clinical statements in these boxes have no source: negative nitrogen balance in burns, sepsis and ICU stays; total parenteral nutrition and 24-hour urine urea nitrogen; vitamin B12 and folate deficiency showing as glossitis and angular …
- **ch15-c-F014** (Moderate, 15.10): The set is chosen by a keyword search (q=transamin/deamin/glucogenic/ketogenic/alanine/glutamate/urea/ammoni), not by a list of questions.
- **ch15-c-F015** (Moderate, 15.10): 'The body cannot oxidize nitrogen-containing compounds for energy' (stated twice) contradicts Section 15.8, which has just taught that glutamate, a nitrogen-containing compound, is oxidized by NAD+ in oxidative deamination.
- **ch15-c-F023** (Moderate, 15.12): The second question asks which of glucose, palmitic acid and leucine 'could instead be used to make glucose', and the key answers 'Only glucose itself ... can be made into glucose'.
- **ch15-c-F024** (Moderate, 15.12): 'The nitrogen comes off first, because the body cannot oxidize N-containing compounds' repeats the Section 15.10 wording and is contradicted two sentences later, where glutamate (an N-containing compound) is oxidized by glutamate …
- **cur-c-F026** (Moderate, 15.7): The one objective covers only digestion. The page also teaches and tests the amino acid pool, protein turnover and nitrogen balance, which are COR item 17.2 and its sub-item, and no objective names them.
- **cur-c-F027** (Moderate, 15.1): Objective 2 asks students to describe all five lipoprotein classes, but the page says the five classes are background and are not assessed, the chapter Practice Problems have no question on them, and lipoproteins are not in the COR. Three …
- **cur-c-F028** (Moderate, 15.4): Objective 1 starts with "Understand", which cannot be measured, and packs four skills into one line.
- **cur-c-F029** (Moderate, 15.8): The one objective is vague and wider than the page.
- **cur-c-F030** (Moderate, 15.10): COR item 17.5, the overlap of molecules between the metabolic pathways, is taught on this page and tested in the Practice Problems, but no objective names it.
- **cur-c-F031** (Moderate, 15.5): The one objective covers structure and function only.

## Back matter

- **back-b-F001** (Major, Back Matter): The list names only the LibreTexts copy as the source of each section, but the adapted text of at least four sections is, in part or mostly, verbatim text from other works that are not named on this page or on the section pages: OpenStax …
- **back-a-F006** (Moderate, Glossary): Several terms that the book defines as course conventions, and tests, have no glossary entry of their own: "protein" (only fibrous/globular protein are entered), "oligopeptide" (appears only inside the polypeptide entry and is hidden from …
- **back-a-F011** (Moderate, Glossary): The live glossary shows only the FIRST term of each row. 85 rows carry one or more extra terms after a comma, and readers never see them in the alphabetical list: for example triglyceride (under triacylglycerol), Krebs cycle and …
- **back-a-F013** (Moderate, Glossary): In the displayed glossary each definition is one long link: the link text is the entire definition, the Spanish line and "[CC BY 4.0; Daniel Kwasniewski]".
- **back-b-F008** (Moderate, Back Matter): The "Fundamentals" book on LibreTexts is a compilation with no named authors, and its pages reuse other works without credit.
- **back-b-F010** (Moderate, Back Matter): The LibreTexts copy that every row links to does not name these authors: it lists the author as "Anonymous"/"Staff", and its stated source is the 2012 Book Archive, where the publisher asked for the author, publisher and title credit to be …
- **back-b-F020** (Moderate, Back Matter): The list does not mention the "Listen to this section" recordings that now sit at the top of the section pages.

## Question bank

- **bank-acids_esters-1-F001** (Moderate, fb-3B-0775): The question asks students to count the resonance structures of acetate, but Chapter 6 never uses the word resonance for a carboxylate ion and never has students count or draw resonance structures.
- **bank-acids_esters-1-F006** (Moderate, fb-3B-0077): The question asks for aspirin's two functional groups but shows no structure, so it tests recall of a drug structure.
- **bank-aromatic-1-F001** (Moderate, fb-3B-0719): Distractor B is not an addition product of the starting material shown.
- **bank-carbs-1-F005** (Moderate, fb-3B-0735): The drawing hides the carbon numbers on purpose (no "nums"), so a sighted student must find the carbon bonded to two oxygens.
- **bank-chirality-1-F001** (Moderate, fb-3B-0780): Drawings I and II are the same picture, pixel for pixel.
- **bank-chirality-1-F002** (Moderate, fb-3B-0815): The question cannot be answered from the book at section 5.5: it needs the rule that enantiomers rotate plane-polarized light by equal amounts in opposite directions, which 5.5 never mentions and no page states in its text.
- **bank-chirality-1-F003** (Moderate, fb-3B-0062): The keyed answer is the rotation of plane-polarized light, a topic section 5.5 does not teach (it first appears in 8.2).
- **bank-chirality-1-F004** (Moderate, fb-3B-0814): The keyed answer is the rotation of plane-polarized light, a topic section 5.5 does not teach (it first appears in 8.2).
- **bank-chirality-1-F005** (Moderate, fb-3B-0818): The keyed answer is the rotation of plane-polarized light, a topic section 5.5 does not teach (it first appears in 8.2).
- **bank-enzymes-1-F002** (Moderate, fb-3B-0456): The item tests the term 'apoenzyme' (and its explanation uses 'holoenzyme'), but neither word is taught anywhere in the book.
- **bank-enzymes-1-F011** (Moderate, fb-3B-0893): Curve 2 (keyed as 'not catalyzed by an enzyme') crosses above the enzyme curve at high substrate.
- **bank-hydrocarbons-1-F001** (Moderate, fb-3B-0659): A second choice is also a correct answer in real chemistry.
- **bank-hydrocarbons-1-F002** (Moderate, fb-3B-0659): The explanation states that vinylcyclohexane gives (1-chloroethyl)cyclohexane with HCl.
- **bank-isomers-1-F001** (Moderate, fb-3B-0789): The question is tagged to Section 2.9 and is served in the Chapter 2 Try It sets, but two of its four choices are 'enantiomers' and 'diastereomers', which the book first teaches in Section 5.5.
- **bank-lipids-1-F014** (Moderate, fb-3B-0433): The item is tagged 9.6 and sits in the 9.6 Try It, but two of its choices (chylomicron, VLDL) are first taught in Section 15.1.
- **bank-metabolism-1-F002** (Moderate, fb-3B-0159): The question asks for the names of the three ketone bodies but is tagged 15.4 and is in the Try It set on the 15.4 page.
- **bank-metabolism-1-F003** (Moderate, fb-3B-0179): The ketoacidosis question (which ketone bodies are acids) is tagged 15.4 and served on the 15.4 page, but ketoacidosis and the ketone body structures are taught in 15.5.
- **bank-metabolism-1-F010** (Moderate, fb-3B-0177, fb-3B-0303, fb-3B-0317, fb-3B-0465 (pattern also in 0175, 0304, 0467)): In all four fatty-acid ATP questions the key is the smallest number and the first two distractors are always key + 2 and key + 4 (106/108/110, 134/136/138, 162/164/166, 64/66/68).
- **bank-properties-1-F001** (Moderate, fb-3B-0903): The item asks what 'amphoteric' means, but the book never uses or defines that word, so it tests a term students have not been taught in this text.
- **bank-proteins-1-F006** (Moderate, fb-3B-0872): The item depends on reading a shift in the hemoglobin oxygen-binding curve, and the feedback names 'the Bohr effect'.
- **bank-structure-1-F010** (Moderate, fb-3B-0581): In all eight molar-mass items (fb-3B-0581 to 0588) the correct answer is the largest of the four values, because every distractor is an undercount (H left out, one C left out, atomic numbers).
- **bank-structure-1-F012** (Moderate, fb-3B-0558): The explanation says the real C–O–C angle is 'a bit larger' than 109.5°. Section 1.5 (table and Professor Tip) and the answer to Problem 1.29 teach the opposite for an ether oxygen: about 105°, 'a bit less than 109.5°'.

## whole book

- **lead-global-F011** (Major, whole book): The one-line blurbs shown under each section link on the 15 chapter pages are old machine-written page summaries.
- **lead-global-F001** (Moderate, whole book): The public download page still says "Version 1.3, November 2026" and "1,386 pp", with chapter page ranges from the old PDF. The book is version 1.4 and the current full PDF has 1,627 pages.
- **lead-global-F002** (Moderate, whole book): The 17 chapter PDFs were cut from an older full PDF (commit of 2026-12-11).
- **lead-secondcheck-F001** (Moderate, whole book): In the ADAPT export files, the Chapter 2 question sets hold isomer questions that need later chapters.
- **lead-secondcheck-F011** (Moderate, whole book): The same above-the-pI / below-the-pI rule is stated in two more places that are not in this batch. (1) Section 10.2, first Professor Tip: 'at a pH below the pI the functional groups are protonated ... above the pI the functional groups are …
