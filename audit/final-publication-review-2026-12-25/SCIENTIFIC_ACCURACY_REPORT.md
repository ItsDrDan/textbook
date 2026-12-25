# Scientific Accuracy Report

*Audit date: December 25, 2026. Branch: `audit/2026-12-25-final-publication`. The correction batch (GU) was published to LibreTexts and GitHub on December 25, 2026, with the author's approval.*

## Result

The chemistry and biochemistry are sound at the level of the course. All 3 Critical findings came from one problem (3.59, benzocaine and bromine). With the batch applied, no known Critical science error remains.

| Area | Found | Fixed | Open | Rejected | Notes |
|---|---|---|---|---|---|
| Science | 476 | 331 | 86 | 43 | 16 |
| Assessment | 266 | 127 | 50 | 30 | 59 |
| Figure | 150 | 20 | 17 | 6 | 107 |

## How it was checked

- Each section was read line by line against first principles, and numbers were recalculated.
- Structures, formulas and names were compared with each other and with their alt text. Some were checked with chemistry software (RDKit).
- Each problem was solved before its key was opened.
- A second reviewer worked every Moderate or higher finding on pages and questions again. 285 findings were rejected at that step.
- Your conventions in `tools/CONVENTIONS.md` were kept.

## Critical and Major corrections

- **ch03-d-F001** (Critical, 3.10: Practice Problems (597087)): The answer key says benzocaine would not decolorize Br2 without a catalyst and that bromination needs FeBr3.
- **ch03-d-F002** (Critical, 3.10: Practice Problems (597087)): Companion edit for the Problem 3.59 finding: the tap-to-open answer to (c) and (d) states a false observation and a false catalyst requirement for benzocaine.
- **ch03-d-F003** (Critical, 3.10: Practice Problems (597087)): Companion edit for the Problem 3.59 finding: the print answer key repeats the same wrong (c) and (d) answer.
- **ch02-b-F001** (Major, 2.7: Chemical Properties of Alkanes (597071)): For a combustion reaction the widget can ask 'Which general class of reaction is this?' with 'Combustion' keyed and 'Oxidation' offered as a wrong choice.
- **ch03-d-F004** (Major, 3.10: Practice Problems (597087)): The stem says cyclopentene and 1-pentene both have the formula C5H10.
- **ch03-d-F005** (Major, 3.10: Practice Problems (597087)): Part (c) has two correct answers, but the key gives only 2-methyl-2-propanol. 2-Methyl-1-propanol also dehydrates to 2-methylpropene and nothing else.
- **ch03-d-F006** (Major, 3.10: Practice Problems (597087)): Companion edit for the Problem 3.70(c) finding: the print answer key also gives only one of the two correct alcohols.
- **ch06-b-F015** (Major, 6.6: Physical Properties of Esters (597114)): The tip says an ester is 'always compared with the acid it came from' and that 'the answer is always the same: the acid boils higher'.
- **ch06-e-F001** (Major, 6.12: Practice Problems (597120)): Pair (e), 2-methylbutanoic acid and 3-methylbutanoic acid, is keyed 'Skeletal' on the ground that 'the carbon skeletons are different'.
- **ch06-e-F002** (Major, 6.12: Practice Problems (597120)): Answer to (e) says 'Skeletal ... so the carbon skeletons are different'.
- **ch06-e-F003** (Major, 6.12: Practice Problems (597120)): Print-key copy of the same wrong (e) answer ('Skeletal ... the carbon skeletons are different').
- **ch06-e-F004** (Major, 6.12: Practice Problems (597120)): The answer gives the ester's single-bonded oxygen to the acid ('The CH3CH2C(=O)O- part comes from the acid; the CH3 on the oxygen comes from methanol').
- **ch06-e-F005** (Major, 6.12: Practice Problems (597120)): Print-key copy of the same wrong oxygen bookkeeping in (c).
- **ch09-c-F001** (Major, 9.7: Chapter Guide - Lipids (597150)): The stem says "Pancreatic lipase breaks every ester bond in the triacylglycerol drawn below." The book teaches the opposite on this same page (Example 5, Check), in 9.2 and in Chapter 15: pancreatic lipase removes only the two outer fatty acids and leaves a …
- **ch12-d-F001** (Major, 12.11: Practice Problems (597185)): The aspartate side chain is drawn as one straight vertical line from the alpha carbon to the carboxylate carbon.
- **ch13-a-F040** (Major, 13.2: ATP: The Universal Energy Currency (597189)): The question asks 'Which type of bond holds that energy?' and the answer says 'The energy is in the phosphoanhydride bonds'.
- **ch13-a-F054** (Major, 13.3: Digestion (Stage I of Catabolism) (597191)): 'none of the enzymes in the table above can hydrolyze a β link' is false.
- **ch15-c-F008** (Major, 15.9: The Urea Cycle (597216)): 'Both are managed partly by limiting dietary protein' is out of date for hepatic encephalopathy.
- **bank-enzymes-1-F001** (Major, fb-3B-0881): Two panels are defensible. The stem asks which panel 'illustrates the reason for this specificity'.
- **bank-lipids-1-F001** (Major, fb-3B-0853): The stem says "Pancreatic lipase breaks every ester bond".
- **bank-lipids-1-F004** (Major, fb-3B-0764): The three glycerol carbons and the two outer ester oxygens are drawn on one straight vertical line.
- **bank-lipids-1-F005** (Major, fb-3B-0854): The three glycerol carbons and the two outer ester oxygens are drawn on one straight vertical line.

## Moderate science corrections

- **ch01-b-F001** (Moderate, 1.5: Characteristics of Molecules (597058)): The text says small molecules with dipole-dipole forces are generally water soluble.
- **ch01-b-F002** (Moderate, 1.5: Characteristics of Molecules (597058)): The sentence gives the same four-carbon solubility limit for O–H and N–H. The book's convention and Section 7.2 say amines dissolve up to about five or six carbons, so this page contradicts Chapter 7.
- **ch01-b-F023** (Moderate, 1.6: Introduction to Organic Chemistry (597059)): 'Phenol on a ring' is wrong as written. An O–H on a ring that is not a benzene ring is still an alcohol: cholesterol (named as an alcohol on this same page), cyclohexanol and the ring forms of sugars.
- **ch01-d-F005** (Moderate, 1.8: Intermolecular Interactions (597061)): The bullet says hydrogen bonding happens when H is bonded to 'one of the three most electronegative elements: F, O, or N'.
- **ch01-d-F006** (Moderate, 1.8: Intermolecular Interactions (597061)): Same claim as the Key Takeaways bullet: 'N, O, and F are the three most electronegative elements'.
- **ch01-d-F007** (Moderate, 1.8: Intermolecular Interactions (597061)): The tip says one O-H or N-H can carry only about four carbons into water.
- **ch01-e-F002** (Moderate, 1.10: Practice Problems (597063)): The answer says "An antiseptic swab works partly because the liquid evaporates quickly." Evaporation is not part of how an alcohol antiseptic works (it kills microbes by damaging membranes and denaturing proteins); fast drying is a convenience.
- **ch02-a-F003** (Moderate, 2.1: Organic versus Inorganic Compounds (597065)): The page says flammability "is the one property that makes a hydrocarbon dangerous to handle".
- **ch02-b-F007** (Moderate, 2.8: Halogenated Hydrocarbons (597072)): The table lists uses that have been phased out as if they were current: CFC-11 'foaming plastics', CFC-12 'refrigerant', and 1,1,1-trichloroethane 'solvent for cleaning computer chips'.
- **ch02-c-F001** (Moderate, 2.11: Practice Problems (597075)): The stem calls hexadecane, C16H34, 'a representative component of petroleum jelly'.
- **ch02-c-F005** (Moderate, 2.11: Practice Problems (597075)): The stem states that 'butane and propane themselves are not poisonous'.
- **ch03-a-F025** (Moderate, 3.5: Polymers (597082)): 'The product has no double bonds left' is not true for two polymers in the table right below it: polystyrene keeps its benzene rings and PMMA keeps its C=O. What is gone is the C=C of the chain.
- **ch03-b-F015** (Moderate, 3.8: Structure and Nomenclature of Aromatic Compounds (597085)): The sentence says 'in steroids the rings are saturated, not aromatic (Chapter 9)'.
- **ch03-b-F016** (Moderate, 3.8: Structure and Nomenclature of Aromatic Compounds (597085)): 'That is why smokers have a much higher rate of oral squamous cell carcinoma ... and of periodontitis' makes PAHs landing on oral tissue the cause of both.
- **ch03-d-F010** (Moderate, 3.10: Practice Problems (597087)): The answer says a trans chain packing like a saturated chain 'is also why' trans fats raise LDL cholesterol.
- **ch03-d-F011** (Moderate, 3.10: Practice Problems (597087)): Companion edit for the Cumulative Problem 3.6(c) finding: same unsupported 'that is also why' in the print answer key.
- **ch04-c-F001** (Moderate, 4.10: Acidity of Alcohols and Phenols (597099)): The opening says phenol is 'acidic enough to burn skin'.
- **ch04-c-F002** (Moderate, 4.10: Acidity of Alcohols and Phenols (597099)): One sentence joins two unrelated points under 'the same chemistry': (1) phenols can irritate oral tissue, and (2) dry-mouth patients are advised to use an alcohol-free rinse because alcohol is drying.
- **ch04-d-F002** (Moderate, 4.11: Chapter Guide - Alcohols, Phenols, Ethers, and Thiols (597100)): "The oxygen is bent, like the O in water (angle close to 109.5°)" reads as if water's angle is close to 109.5°. The book teaches about 105° for water (Section 1.5, and Section 4.3 itself).
- **ch06-b-F016** (Moderate, 6.6: Physical Properties of Esters (597114)): 'A carboxylic acid of the same size would hydrogen bond to itself and stay in the liquid' teaches that small acids do not evaporate enough to be smelled.
- **ch06-b-F023** (Moderate, 6.7: Preparation of Esters (597115)): The page defines a dehydration as 'the subset of condensations in which the small molecule lost is water'.
- **ch06-d-F001** (Moderate, 6.11: Chapter Guide - Carboxylic Acids and Esters (597119)): The sentence gives a false reason. It says esters boil a little lower than aldehydes and ketones because esters have no O–H. Aldehydes and ketones have no O–H either, so the missing O–H cannot explain that gap; it explains why esters boil far below alcohols …
- **ch06-d-F002** (Moderate, 6.11: Chapter Guide - Carboxylic Acids and Esters (597119)): Same false reasoning as in Summary 2: "with no O–H the ester has nothing to donate, so its boiling point is a little lower than that of an aldehyde".
- **ch06-d-F003** (Moderate, 6.11: Chapter Guide - Carboxylic Acids and Esters (597119)): The Check says "3 + 5 is the lowest set of locants" and that numbering from the other end "would make it a ketone with a COOH substituent".
- **ch07-a-F005** (Moderate, 7.1: Amines: Structures and Names (597121)): The naming paragraph says the NH2 group is named as a substituent (amino-) whenever 'the alkyl groups cannot be simply named'.
- **ch07-b-F025** (Moderate, 7.8: Heterocyclic Nitrogen Compounds (597128)): The sentence says Section 7.9 explains why caffeine, nicotine and cocaine 'are sold as hydrochloride salts'.
- **ch07-d-F006** (Moderate, 7.12: Chapter Guide - Amines and Amides (597132)): Articaine is given as an example for 'the link decides how they are metabolized', but articaine is the standard exception: it is an amide-type anesthetic that also has an ester group, and it is broken down mostly by esterases in blood and tissue, not by the …
- **ch07-e-F003** (Moderate, 7.13: Practice Problems (597133)): The explanation says choice A, (CH3)3CCONH2, "has a tertiary carbon".
- **ch07-e-F004** (Moderate, 7.13: Practice Problems (597133)): Same text as the web answer, repeated in the print answer key: The explanation says choice A, (CH3)3CCONH2, "has a tertiary carbon".
- **ch08-b-F001** (Moderate, 8.5: Properties of Monosaccharides (597138)): The row says glucuronic acid is 'Made by liver enzymes with C1 protected in a ring.' A ring alone does not protect C1: this same page teaches that a ring hemiacetal opens to the aldehyde, which is why glucose is a reducing sugar and is oxidized at C1.
- **ch08-b-F008** (Moderate, 8.6: Disaccharides (597139)): The text treats low lactase and lactose intolerance as the same thing: 'When lactase is low ... the person is said to be lactose intolerant.' Low lactase gives lactose malabsorption; lactose intolerance means having symptoms from it, and many people with low …
- **ch09-a-F002** (Moderate, 9.2: Fats and Oils (597145)): The page says heart disease risk rises with 'the high consumption of cholesterol'.
- **ch09-a-F022** (Moderate, 9.1: Fatty Acids (597144)): 'Newer asthma drugs block leukotriene synthesis or its receptors, so they treat the cause rather than only the symptoms' overstates.
- **ch09-b-F011** (Moderate, 9.4: Sphingolipids (597147)): The page says sphingomyelin 'is the main lipid of the myelin sheath'.
- **ch09-b-F014** (Moderate, 9.4: Sphingolipids (597147)): 'In multiple sclerosis sphingomyelin is lost from the sheath, the sheath deteriorates, and scarring of the neurons impairs signal transmission' puts the events in the wrong order and makes loss of one lipid sound like the cause.
- **ch09-b-F018** (Moderate, 9.5: Membranes and Membrane Lipids (597148)): The page says GLUT4 'only moves to the cell surface when insulin signals'.
- **ch09-b-F027** (Moderate, 9.6: Steroids (597149)): 'High levels of HDLs reduce a person's risk of developing heart disease' states cause and effect.
- **ch09-b-F028** (Moderate, 9.6: Steroids (597149)): The question 'How do HDLs reduce the risk of developing heart disease?' repeats the causal claim.
- **ch09-b-F029** (Moderate, 9.6: Steroids (597149)): 'HDL ... 60 or higher is protective' goes beyond the cited source and beyond current evidence (see the two findings above).
- **ch09-b-F031** (Moderate, 9.6: Steroids (597149)): 'Elevated blood cholesterol leads to coronary artery disease' is stated as a certainty.
- **ch09-c-F002** (Moderate, 9.7: Chapter Guide - Lipids (597150)): The reason given for writing free fatty acids, "lipase works at body pH, not in strong base, so no salts form", contradicts the book's own rule that at body pH a carboxylic acid is ionized (Section 6.10), and the Chapter 15 digestion figure, which draws the …
- **ch09-c-F003** (Moderate, 9.7: Chapter Guide - Lipids (597150)): "Saturated and trans fats raise LDL; omega-3 oils help" reads as if omega-3 oils lower LDL. They lower triglycerides; they do not lower LDL. Section 9.2, which this sentence cites, says only that omega-3 is "associated with heart health, and prescription …
- **ch09-c-F004** (Moderate, 9.7: Chapter Guide - Lipids (597150)): "HDL carries cholesterol back to the liver, so higher HDL is protective" states cause and effect.
- **ch09-c-F005** (Moderate, 9.7: Chapter Guide - Lipids (597150)): Same sentence as the inline answer to Case Question 9.3: "so higher HDL is protective" (print copy).
- **ch09-d-F002** (Moderate, 9.8: Practice Problems (597151)): The answer says trilaurin melts near 46 °C, then says trilaurin is 'the main fat of coconut oil' and that coconut oil melts near 24 °C 'because its chains are short'.
- **ch10-a-F019** (Moderate, 10.2: Acid-Base Properties of Amino Acids (597155)): The bullet says that below the pI "an extra H+ sits on the carboxyl group: –COOH and –NH3+".
- **ch10-a-F020** (Moderate, 10.2: Acid-Base Properties of Amino Acids (597155)): The bullet says that above the pI "H+ has been removed from the ammonium group: –COO− and –NH2".
- **ch10-b-F001** (Moderate, 10.5: Proteins (597158)): The text says insulin's yellow bars in Figure 10.5.1 are intrachain disulfide linkages.
- **ch10-b-F002** (Moderate, 10.5: Proteins (597158)): The box says enamel cannot repair itself because almost no protein is left after it matures.
- **ch10-b-F012** (Moderate, 10.6: Primary Structure of Proteins (597159)): The paragraph says the Glu to Val change 'changes the structure of hemoglobin so much' that red cells sickle.
- **ch10-b-F015** (Moderate, 10.6: Primary Structure of Proteins (597159)): 'Malfunctioning of insulin causes diabetes' is not accurate.
- **ch10-b-F025** (Moderate, 10.7: Secondary Structure of Proteins (597160)): The text says amino acids in β-pleated sheets 'usually have short side chains, such as glycine, valine, alanine, and serine'.
- **ch10-b-F038** (Moderate, 10.9: Quaternary Structure of Proteins (597162)): 'The patient looks pink' is stated as a fact about carbon monoxide poisoning.
- **ch10-c-F001** (Moderate, 10.10: Protein Misfolding and Denaturation (597163)): The caption says the left picture shows beta-amyloid changing from alpha-helix to beta-pleated sheet.
- **ch11-a-F015** (Moderate, 11.3: Enzyme Activity (597168)): CK-MB is presented as a current test for heart attack beside troponin.
- **ch11-b-F004** (Moderate, 11.5: Enzyme Cofactors and Vitamins (597170)): Water-soluble vitamins are said to be 'rapidly eliminated in the urine, must be constantly replenished, and are unlikely to be toxic'.
- **ch11-b-F005** (Moderate, 11.5: Enzyme Cofactors and Vitamins (597170)): The box says pernicious anemia, gastric surgery, long-term metformin and a strict vegan diet 'all lead to deficiency'.
- **ch11-b-F025** (Moderate, 11.8: Chapter Guide - Enzymes and Vitamins (597173)): The meaning says water-soluble vitamins are 'not stored'.
- **ch11-c-F005** (Moderate, 11.9: Practice Problems (597174)): The answer defines a noncompetitive inhibitor as one that 'binds somewhere else on the enzyme and changes the active site's shape' and then says cyanide 'acts this way'.
- **ch11-c-F006** (Moderate, 11.9: Practice Problems (597174)): The answer defines a noncompetitive inhibitor as one that 'binds somewhere else on the enzyme and changes the active site's shape' and then says cyanide 'acts this way'.
- **ch11-c-F008** (Moderate, 11.9: Practice Problems (597174)): The answer calls the pyruvate carboxylase and pyruvate decarboxylase reactions 'almost mirror images'.
- **ch11-c-F009** (Moderate, 11.9: Practice Problems (597174)): The answer calls the pyruvate carboxylase and pyruvate decarboxylase reactions 'almost mirror images'.
- **ch12-b-F001** (Moderate, 12.5: Structure and Function of RNA (597183)): The box states as fact that influenza and SARS-CoV-2 'spread in the aerosols that ultrasonic scalers produce'.
- **ch12-b-F022** (Moderate, 12.7: Mutations and Genetic Diseases (597180)): 'Most of them are detrimental' is a common but misleading statement.
- **ch12-b-F024** (Moderate, 12.7: Mutations and Genetic Diseases (597180)): The table lists gout as a genetic disease caused by hypoxanthine-guanine phosphoribosyl transferase.
- **ch12-b-F025** (Moderate, 12.7: Mutations and Genetic Diseases (597180)): The sentence says unrepaired thymine dimers 'cause skin cancer'.
- **ch12-b-F036** (Moderate, 12.8: Viruses (597181)): Two problems in one sentence. (1) It says RNA viruses 'work much as DNA viruses do', but the page has not yet said how DNA viruses work (that comes only in the Lecture Connection), so the comparison has nothing to stand on. (2) It says the virus 'makes the …
- **ch12-b-F038** (Moderate, 12.8: Viruses (597181)): 'HIV infects helper T cells and gradually destroys the immune system (AIDS)' is stated without the qualifier that this is the course of untreated infection.
- **ch12-b-F039** (Moderate, 12.8: Viruses (597181)): The box says folic acid 'in early pregnancy' lowers the risk of neural tube defects.
- **ch12-c-F001** (Moderate, 12.9: Genetic Engineering (597182)): Step 3 says the plasmid goes into "bacteria (or yeast)", and step 4 then says factor VIII, erythropoietin and the hepatitis B and HPV vaccine proteins "are all made this way".
- **ch12-c-F002** (Moderate, 12.9: Genetic Engineering (597182)): The summary says "host bacteria then make the protein" and the next bullet lists factor VIII and the hepatitis B and HPV vaccines as "made this way".
- **ch12-c-F025** (Moderate, 12.10: Chapter Guide - Nucleic Acids and Protein Synthesis (597184)): The summary says "bacteria make the human protein: insulin, growth hormone, factor VIII, vaccine proteins".
- **ch12-c-F026** (Moderate, 12.10: Chapter Guide - Nucleic Acids and Protein Synthesis (597184)): "Only base pairing happens on the ribosome" is false as written: the peptide bond also forms on the ribosome.
- **ch12-c-F027** (Moderate, 12.10: Chapter Guide - Nucleic Acids and Protein Synthesis (597184)): "Only retroviruses run transcription backward" is too absolute.
- **ch13-a-F008** (Moderate, 13.1: Basics of Metabolism (597188)): Item 2 describes phosphate-group transfer as ATP 'releases phosphate (Pi)' and the reverse reaction 'consumes phosphate'.
- **ch13-a-F020** (Moderate, 13.1: Basics of Metabolism (597188)): The caption says the picture shows the active site 'with bound malate', but the drawing catches the reaction part-way: the H of the OH group is drawn already attached to His195 (which carries a + charge), the H on the carbon is drawn bonded to the …
- **ch13-a-F026** (Moderate, 13.1: Basics of Metabolism (597188)): 'Vitamins are coenzymes.' is too broad and not what the book teaches elsewhere.
- **ch13-a-F041** (Moderate, 13.2: ATP: The Universal Energy Currency (597189)): 'The energy released on hydrolysis ranks ATP > ADP > AMP' contradicts the table on the same page, where ATP -> ADP + Pi and ADP -> AMP + Pi release the same amount (-7.5 and -7.5), and Section 13.1, which gives -30.5 kJ/mol for both.
- **ch13-b-F001** (Moderate, 13.4: Stage II of Carbohydrate Catabolism (597192)): The text says lactate forms in strenuous exercise 'when not enough O2 is inhaled'.
- **ch13-b-F012** (Moderate, 13.5: Glycolysis: The Oxidation of Glucose (597193)): The tip gives the clue for oxidation as 'NAD+ became NADH and a C=O appeared'.
- **ch13-c-F001** (Moderate, 13.7: Glycogen Metabolism: Glycogenesis and Glycogenolysis (597196)): The answer says ATP and G6P 'fall during work' and so stop inhibiting phosphorylase.
- **ch14-a-F006** (Moderate, 14.1: Overview of Stage II of Catabolism (597200)): The text says "fat (broken down to acetyl CoA) cannot be turned into glucose".
- **ch14-a-F023** (Moderate, 14.3: Citric Acid Cycle (597202)): The paragraph says the GTP-forming reaction "ultimately reverses to transfer its energy to make ATP", and that the oxidations are coupled to "conversions of ADP to high-energy ATP".
- **ch14-c-F030** (Moderate, 14.7: Practice Problems (597206)): The answer explains that DNP's anion crosses the membrane because 'the molecule is a large, nonpolar aromatic ring'.
- **ch14-c-F031** (Moderate, 14.7: Practice Problems (597206)): Print answer-key copy of the same text: The answer explains that DNP's anion crosses the membrane because 'the molecule is a large, nonpolar aromatic ring'.
- **ch15-a-F006** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): The text says chylomicrons carry lipids 'into the blood and eventually to the liver'.
- **ch15-a-F007** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): The VLDL bullet says the liver builds its triglycerides 'mostly from excess carbohydrate'.
- **ch15-a-F008** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): The IDL bullet says IDLs 'transport a variety of fats and cholesterol left from VLDLs from the tissues to the liver where they are transformed into low-density lipoprotein'.
- **ch15-a-F009** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): The LDL bullet says that 'once inside the cell' the cholesterol is used for membranes, steroids, 'or if in excess forming arterial plaques'.
- **ch15-a-F011** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): The bullet says 'Micelles of free fatty acids and monoacylglycerols pass through the membranes of intestinal cells.' Micelles do not cross the membrane.
- **ch15-a-F024** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): The table says 'liver glycogen is largely gone after an overnight fast'.
- **ch15-a-F025** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): The step says three fatty acyl groups are transferred onto glycerol 3-phosphate and then the phosphate is removed.
- **ch15-a-F040** (Moderate, 15.3: Fatty Acid Activation and Transport (597207)): 'A nurse who knows where the shuttle sits can explain why skipping meals is the danger, not the fat itself' does not match standard care.
- **ch15-c-F001** (Moderate, 15.8: Removing the Nitrogen: Transamination and Oxidative Deamination (597208)): The box says the aminotransferases 'appear in blood only when cells are damaged and leak'.
- **ch15-c-F002** (Moderate, 15.8: Removing the Nitrogen: Transamination and Oxidative Deamination (597208)): 'When transamination fails or the liver fails ... blood ammonia rises.' High blood ammonia comes from a failing liver (or a urea cycle defect), not from failed transamination.
- **ch15-c-F009** (Moderate, 15.9: The Urea Cycle (597216)): 'A patient with a high BUN and a normal ammonia has a kidney problem' is stated as a diagnosis.
- **ch15-d-F002** (Moderate, 15.13: Practice Problems (597219)): The answer says acetyl CoA and acetoacetyl CoA 'can only go to fatty acids or ketone bodies'.
- **bank-amines-1-F001** (Moderate, fb-3B-0383): The feedback for the 1° distractor gives a false reason.
- **bank-amines-1-F002** (Moderate, fb-3B-0383): The right-answer explanation repeats the same false reason: 'Calling it 1° comes from using the alcohol rule'.
- **bank-amines-1-F003** (Moderate, fb-3B-0710): The stem says amphetamine 'is sold as a salt made by the reaction shown' (HCl).
- **bank-carbonyls-1-F004** (Moderate, fb-3B-0058): The feedback for the ether choice says it is wrong because it "has lost the original carbonyl oxygen".
- **bank-carbs-1-F001** (Moderate, fb-3B-2295): The hint says "Human digestive enzymes fit α links only." That is false: lactase is a human digestive enzyme and it hydrolyzes the β(1→4) link of lactose.
- **bank-hydrocarbons-1-F004** (Moderate, fb-3B-2125): The safety sentence is too broad: 'fuel-burning devices must never be run indoors'.
- **bank-metabolism-1-F001** (Moderate, fb-3B-0155): The explanation for the wrong choice 'oxaloacetate and aspartate' says both compounds form when aspartate is the amino acid partner.
- **bank-metabolism-1-F007** (Moderate, fb-3B-0321): On the urea cycle figure the label '← Carbamoyl phosphate' is cut off at the right edge and reads '← Carbamoyl phospha'.
- **bank-metabolism-1-F008** (Moderate, fb-3B-0313, fb-3B-0314, fb-3B-0321): On the left half of every cycle figure the arrow glyphs point the wrong way to the eye.
- **bank-metabolism-2-F001** (Moderate, fb-3B-0479): The explanation says each turn of the citric acid cycle releases "both carbons of the acetyl group" as CO2.
- **bank-metabolism-2-F002** (Moderate, fb-3B-0479): Same statement in the wrong-answer line for "12 NADH and 4 CO2": it says the 2 CO2 are "both carbons of the acetyl group".
- **bank-metabolism-2-F003** (Moderate, fb-3B-2030): The explanation says "No water splits a bond (not a hydrolase)".
- **bank-metabolism-2-F007** (Moderate, fb-3B-0494): The figure label "Carbamoyl phosphate" is cut off at the right edge of the cycle drawing (it shows "Carbamoyl phospha").
- **bank-metabolism-2-F008** (Moderate, fb-3B-0495): Same cut-off label as fb-3B-0494: "Carbamoyl phospha".
- **bank-metabolism-2-F009** (Moderate, fb-3B-0496): Same cut-off label as fb-3B-0494: "Carbamoyl phospha".

## Open, needs you or a subject expert

- **ch07-b-F009** (Major, 7.5: Physical Properties of Amides (597125)): The hydrogen bond between water and the carbonyl oxygen is drawn from the water O to the carbonyl O, with no hydrogen between them.
- **ch07-b-F014** (Major, 7.6: Formation of Amides (597126)): The amidation equation in the figure is not balanced: acetic acid + methylamine → N-methyl acetamide, with no water shown and no 'heat'.
- **ch14-a-F001** (Major, 14: Metabolism and Energy Production (597052)): The summary shown under the 14.1 link states wrong chemistry and describes things the page does not teach: "the role of Thiolase in cleaving Acetyl-CoA to form Acyl-CoA" and "glycolysis as the primary pathway producing Acetyl-CoA aerobically".
- **ch15-a-F001** (Major, 15: Metabolism of Lipids and Proteins (597053)): The blurb says Section 15.1 'recommends omega-3 fatty acids for better LDL and HDL balance'.
- **lead-global-F011** (Major, whole book): The one-line blurbs shown under each section link on the 15 chapter pages are old machine-written page summaries.
- **ch01-b-F003** (Moderate, 1.5: Characteristics of Molecules (597058)): The table gives about 105° for the O of an alcohol or ether. 105° is the water angle.
- **ch01-d-F010** (Moderate, 1.8: Intermolecular Interactions (597061)): The answer names the O of the OH and the carbonyl O as the only acceptors.
- **ch02-a-F010** (Moderate, 2.3: Branched-Chain Alkanes (597067)): The page gives a naming shortcut that contradicts its own definition.
- **ch02-b-F033** (Moderate, 2.10: Chapter Guide - Alkanes and Cycloalkanes (597074)): The Chapter 2 Try It set includes fb-3B-0789, whose answer choices are 'constitutional isomers, enantiomers, diastereomers, identical' and whose two ring drawings use wedge bonds.
- **ch03-a-F019** (Moderate, 3.4: Chemical Properties of Alkenes (597081)): The model equations leave the catalyst off the arrow.
- **ch04-a-F018** (Moderate, 4.3: Physical Properties of Alcohols (597092)): The page says 'an ether is less soluble than an alcohol with a similar alkyl group', but the Professor Tip lower on the same page says diethyl ether 'dissolves in water about as well as 1-butanol', and Section 4.8 says an ether's solubility 'is often similar …
- **ch04-b-F015** (Moderate, 4.6: Glycols and Glycerol (597095)): Propylene glycol is called 'essentially nontoxic' in the section text, and the nursing box says its low toxicity 'is what makes that use acceptable' for injectable drugs, with no qualification.
- **ch04-b-F028** (Moderate, 4.8: Ethers (597097)): This page teaches that an ether 'dissolves in water about as well as its isomeric alcohol'.
- **ch05-b-F001** (Moderate, 5.4: Reduction and Oxidation (Redox) Reactions (597105)): The paragraph first says H2 with a metal catalyst is for C=C and that a C=O becoming C-OH is written [H], then the next sentence and its figure show H2/Ni reducing both the C=C and the C=O of 3-pentenal to 1-pentanol.
- **ch05-c-F020** (Moderate, 5.7: Practice Problems (597108)): The key (B, butanal) is right, but choice C (ethanal) can only be ruled out by knowing that ethanal gives a positive iodoform test.
- **ch05-c-F023** (Moderate, 5.7: Practice Problems (597108)): The answer says 2-pentanol is slightly more soluble in water than 2-pentanone and explains why.
- **ch05-c-F024** (Moderate, 5.7: Practice Problems (597108)): The answer says 2-pentanol is slightly more soluble in water than 2-pentanone and explains why.
- **ch05-c-F025** (Moderate, 5.7: Practice Problems (597108)): The problem describes a nurse using a Clinitest tablet on an infant's urine as present-day practice.
- **ch06-a-F023** (Moderate, 6.3: Physical Properties of Carboxylic Acids (597111)): The tip presents an unsupported explanation as something 'you can predict': that the C5-C10 acids smell because they are 'only slightly soluble in the water of saliva, so they linger on surfaces and skin'.
- **ch06-c-F002** (Moderate, 6.8: Hydrolysis of Esters (597116)): The atom colors in the solution equation do not follow the sentence right above it.
- **ch06-c-F019** (Moderate, 6.10: Acid-Base Reactions (597118)): The box says a large salicylate overdose results in metabolic acidosis, 'a blood pH below 7.35'.
- **ch06-c-F020** (Moderate, 6.10: Acid-Base Reactions (597118)): The page has three learning objectives but no worked example and no in-page question with a shown answer.
- **ch06-d-F005** (Moderate, 6.11: Chapter Guide - Carboxylic Acids and Esters (597119)): The map hangs 'Phosphate esters' off the central box 'Acyl group C(=O)–' with the arrow label 'with phosphate'.
- **ch07-a-F011** (Moderate, 7.1: Amines: Structures and Names (597121)): In both drawings the label is written 'NH' and the bond to the methyl group starts at the top of the H, not at the N. The methyl looks bonded to hydrogen (C-N-H-C).
- **ch07-d-F002** (Moderate, 7.12: Chapter Guide - Amines and Amides (597132)): The text says the map shows 'Every organic reaction in Chapters 2–7', but the map has no arrow for amide hydrolysis (two of this chapter's four reactions), for X2 addition to an alkene, for acetal hydrolysis, for a 1° alcohol going on to the acid, or for the …
- **ch07-d-F003** (Moderate, 7.12: Chapter Guide - Amines and Amides (597132)): On the map the arrow from Carboxylic acid to Amide has its arrowhead covered by the white box behind the label '+ amine, heat', so the line seems to stop in mid-air; the second arrow into Amide (from Amine) has no label.
- **lead-secondcheck-F009** (Moderate, 7.7: Chemical Properties of Amides: Hydrolysis (597127)): The box lists articaine with the amide anesthetics and then says amides are broken down 'mainly by enzymes in the liver'.
- **ch09-a-F003** (Moderate, 9.2: Fats and Oils (597145)): The paragraph describes partial hydrogenation of vegetable oils into margarine and cooking fats in the present tense, as current practice.
- **ch09-a-F004** (Moderate, 9.2: Fats and Oils (597145)): The bullet says trans fats 'act like saturated fats in the body' and that diets high in either raise the LDL-to-HDL ratio.
- **ch09-a-F023** (Moderate, 9.1: Fatty Acids (597144)): The text says corticosteroids suppress arachidonic acid release 'so they lower all three eicosanoid families, including leukotrienes.
- **ch09-b-F030** (Moderate, 9.6: Steroids (597149)): 'About half of the body's cholesterol is interspersed in the lipid bilayer of cell membranes.
- **ch09-b-F032** (Moderate, 9.6: Steroids (597149)): The five source drawings are low-resolution and jagged, and in each one the bond from C8 to C14 stops short of ring D, so ring C looks open.
- **ch09-d-F001** (Moderate, 9.8: Practice Problems (597151)): The answer explains why ibuprofen does not help asthma but leaves out a safety point nursing students need: in some people with asthma, aspirin and other NSAIDs can trigger or worsen wheezing.
- **ch10-a-F018** (Moderate, 10.2: Acid-Base Properties of Amino Acids (597155)): The rule in bold says that below the pI everything that can be protonated is, and above the pI everything that can lose H+ has.
- **ch10-a-F036** (Moderate, 10.4: Peptides (597157)): In the top row of the slide the two amino acids have no plus sign between them and the condensation shows no water as a product, in a figure whose job is to show that condensation loses water.
- **ch11-a-F018** (Moderate, 11.3: Enzyme Activity (597168)): The Check files 'pH far from optimum' with heat as damage that 'is not undone by reversing the condition', but the solution to part (e) (pH 6 to 9) explains the loss as a change in the charges on R groups, which is a reversible effect.
- **ch11-a-F020** (Moderate, 11.3: Enzyme Activity (597168)): The sentence ties heat stroke to 'above about 41–42 °C'.
- **ch11-a-F025** (Moderate, 11.4: Enzyme Inhibition (597169)): The only example given for a noncompetitive inhibitor is cyanide, described as binding 'to the iron at cytochrome oxidase’s O2 site', which is in the active site.
- **ch11-b-F002** (Moderate, 11.5: Enzyme Cofactors and Vitamins (597170)): The text says 'The fat-soluble vitamins are not coenzymes.' That is true for A, D and E but not for vitamin K: vitamin K is the coenzyme of the carboxylase that finishes prothrombin and the other clotting proteins.
- **ch11-b-F003** (Moderate, 11.5: Enzyme Cofactors and Vitamins (597170)): Second place with the same problem: 'None of the fat-soluble vitamins acts as a coenzyme in the usual sense'.
- **ch11-b-F023** (Moderate, 11.8: Chapter Guide - Enzymes and Vitamins (597173)): The summary says the fat-soluble vitamins 'are not coenzymes'.
- **ch11-b-F024** (Moderate, 11.8: Chapter Guide - Enzymes and Vitamins (597173)): The bullet lists 'Assuming fat-soluble vitamins are coenzymes' as a mistake and says the coenzymes come from the B vitamins.
- **ch12-a-F018** (Moderate, 12.3: DNA Replication (597177)): The figure label says 'reverse transcription (retroviruses only)', the caption says 'Only retroviruses run the dashed step' and the alt text says 'carried out only by retroviruses'.
- **ch13-a-F001** (Moderate, 13: Carbohydrate Metabolism (597051)): The summary shown under the 13.2 link says ATP hydrolysis 'releases around 7.4 kcal/mol'.
- **ch13-a-F002** (Moderate, 13: Carbohydrate Metabolism (597051)): The summary under the 13.3 link defines digestion wrongly: it says the digestion of carbohydrates, proteins and lipids is 'referred to as catabolism, occurring in three stages'.
- **ch13-a-F009** (Moderate, 13.1: Basics of Metabolism (597188)): The Lecture Connection calls catabolism 'exothermic' and anabolism 'endothermic' and asks students to label energy-releasing reactions that way, while the same page and 13.2 give the energy of ATP hydrolysis as a free-energy change (ΔG, ΔG°′) and use …
- **ch13-a-F055** (Moderate, 13.3: Digestion (Stage I of Catabolism) (597191)): The table says pancreatic amylase leaves 'maltose, maltotriose, small branched dextrins', but no enzyme in the table is given the job of finishing maltotriose or the α(1→6) branch points, and the next sentence says 'the three disaccharidases finish the job'.
- **ch13-b-F029** (Moderate, 13.6: Other Sugars and the Pentose Phosphate Pathway (597194)): The box names 'sulfonamide antibiotics' as a typical drug trigger of hemolysis in G6PD deficiency, and Exercise 6 is built on a sulfonamide antibiotic causing hemolysis two days later.
- **ch14-b-F002** (Moderate, 14.4: Oxidative Phosphorylation (597203)): The page gives two different counts for the H+ that pass through ATP synthase per ATP. The equation and the small 'two parts' figure send 4 H+ through the enzyme for one ATP. The Figure 14.4.2 caption (8 H+ per turn, 3 ATP per turn) and the Proton bookkeeping …
- **ch14-c-F005** (Moderate, 14.6: Chapter Guide - Metabolism and Energy Production (597205)): All four branches hang from 'Acetyl CoA', so three of the four linking phrases do not make a true statement when read as a concept map: 'Acetyl CoA - NADH, FADH2 go to - Electron transport', 'Acetyl CoA - H+ flows back through - ATP synthase', 'Acetyl CoA - …
- **ch15-a-F012** (Moderate, 15.1: Digestion of Lipids and Lipoprotein Transport (597211)): 'High triglycerides often mean that extra carbohydrate is being turned into fat by lipogenesis' overstates one cause.
- **ch15-a-F022** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): The section teaches that glucagon binds receptors on the fat cell and switches on hormone-sensitive lipase, and treats glucagon as the main fasting signal in adipose tissue.
- **ch15-a-F023** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): 'The activated lipase hydrolyzes all three ester bonds' gives hormone-sensitive lipase the whole job.
- **ch15-a-F026** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): The tip says extra glucose becomes fatty acids in the liver and that 'carbohydrate supplies both the material and the permission'.
- **ch15-a-F031** (Moderate, 15.2: Storage and Mobilization of Triacylglycerols (597212)): For a patient with unexplained weight loss and fruity breath, the box says 'A referral for a blood glucose test is appropriate.' Fruity breath is a sign of ketones and possible diabetic ketoacidosis, which CDC lists as a reason to go to the emergency room …
- **ch15-b-F013** (Moderate, 15.4: Oxidation of Fatty Acids (597209)): The text says obesity 'is measured in terms of' BMI and gives the cut-offs with no limits.
- **ch15-c-F014** (Moderate, 15.10: Fates of the Amino Acid Carbon Skeletons (597210)): The set is chosen by a keyword search (q=transamin/deamin/glucogenic/ketogenic/alanine/glutamate/urea/ammoni), not by a list of questions.
- **ch15-c-F015** (Moderate, 15.10: Fates of the Amino Acid Carbon Skeletons (597210)): 'The body cannot oxidize nitrogen-containing compounds for energy' (stated twice) contradicts Section 15.8, which has just taught that glutamate, a nitrogen-containing compound, is oxidized by NAD+ in oxidative deamination.
- **ch15-c-F023** (Moderate, 15.12: Chapter Guide - Metabolism of Lipids and Proteins (597218)): The second question asks which of glucose, palmitic acid and leucine 'could instead be used to make glucose', and the key answers 'Only glucose itself ... can be made into glucose'.
- **ch15-c-F024** (Moderate, 15.12: Chapter Guide - Metabolism of Lipids and Proteins (597218)): 'The nitrogen comes off first, because the body cannot oxidize N-containing compounds' repeats the Section 15.10 wording and is contradicted two sentences later, where glutamate (an N-containing compound) is oxidized by glutamate dehydrogenase with NAD+.
- **bank-acids_esters-1-F001** (Moderate, fb-3B-0775): The question asks students to count the resonance structures of acetate, but Chapter 6 never uses the word resonance for a carboxylate ion and never has students count or draw resonance structures.
- **bank-acids_esters-1-F006** (Moderate, fb-3B-0077): The question asks for aspirin's two functional groups but shows no structure, so it tests recall of a drug structure.
- **bank-aromatic-1-F001** (Moderate, fb-3B-0719): Distractor B is not an addition product of the starting material shown.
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
- **lead-secondcheck-F001** (Moderate, whole book): In the ADAPT export files, the Chapter 2 question sets hold isomer questions that need later chapters.
- **lead-secondcheck-F011** (Moderate, whole book): The same above-the-pI / below-the-pI rule is stated in two more places that are not in this batch. (1) Section 10.2, first Professor Tip: 'at a pH below the pI the functional groups are protonated ... above the pI the functional groups are deprotonated' and …
