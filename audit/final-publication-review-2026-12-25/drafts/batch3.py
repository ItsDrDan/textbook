"""Batch 3 drafts: learning objectives and printed practice boxes. Builds on batches 1 and 2. Nothing here goes live."""
import lib, batch2, re
from lib import ed, src, finish, REG
lib.BATCH[0] = 3
def ent(s): return ''.join(c if ord(c) < 128 else {'–': '&ndash;', '→': '&rarr;', '°': '&deg;', '′': '&prime;', '’': '&rsquo;', 'α': '&alpha;', 'β': '&beta;', '−': '&minus;', 'ω': '&omega;'}.get(c, f'&#{ord(c)};') for c in s)
PID = {t.split(':')[0]: p for p, t in REG.items()}
def obj(sec, ids, text, why='Names what the page teaches and tests.', **k):
    p = PID[sec]; t = src(p); i = t.index('Learning Objectives</'); m = re.compile(r'(?s)<(?:ul|ol)[^>]*>.*?</(?:ul|ol)>').search(t, i); assert m.start() - i < 200, (sec, m.start() - i)
    items = [x.strip() for x in text.strip().split('\n')]; assert all(x.endswith('.') for x in items), (sec, items)
    ed(p, ids, m[0], '<ul>\n' + '\n'.join(f'<li>{ent(x)}</li>' for x in items) + '\n</ul>', why, kind='objectives', **k)

# Chapter 1
obj('1.1', 'cur-a-F002', """Describe how a covalent bond forms.
Apply the octet rule to covalent compounds.
Recognize when C, N or O carries a positive or negative charge from its bonds and lone pairs.""")
obj('1.3', 'cur-a-F004', """Draw Lewis structures, including those with double and triple bonds.
Find the formal charge on an atom in a Lewis structure.
Check a Lewis structure and correct an error.""")
obj('1.4', 'cur-a-F005', """Recognize which bonds in organic molecules are polar (C–O, C–N, O–H, N–H, C–halogen) and which are not (C–C, C–H).
Rank bonds by polarity.""", 'Drops bond length and electronegativity values, which are not tested.')
obj('1.5', 'cur-a-F006', """Determine the molecular mass of a molecule.
Predict the shape and ideal bond angle around an atom with two, three or four electron groups.
Predict whether a molecule is polar.
Compare the properties of ionic and molecular compounds.""")
obj('1.6', 'cur-a-F007', """Define <em>organic chemistry</em>.
Name the common functional groups and find them in the structure of a drug or biological molecule.""")
obj('1.7', 'cur-a-F008', """Translate a molecule among its Lewis structure, expanded structural formula, condensed structural formula and line-angle (skeletal) formula.
Recognize that rotation about single bonds gives different drawings of the same molecule.""")
obj('1.8', 'ch01-d-F008, cur-a-F009', """Identify the attractions between molecules: dispersion, dipole–dipole and hydrogen bonds.
Decide whether a molecule can hydrogen bond with itself or with water.
Use intermolecular forces to rank compounds by boiling point and melting point.
Predict whether a compound dissolves in water.""", 'Drops "Define phase", which is never practiced.')
# Chapter 2
obj('2.2', 'cur-a-F011', """Name straight-chain alkanes from their formulas, and write formulas from their names.
Tell a saturated hydrocarbon from an unsaturated one from its formula or structure.""")
obj('2.3', 'cur-a-F012', """Tell constitutional isomers from the same molecule drawn two ways.
Tell skeletal isomers from positional isomers, and isomers from conformations.
Draw every constitutional isomer of a small molecular formula.""")
obj('2.4', 'ch02-a-F021, cur-a-F013', """Write condensed structural formulas for alkanes from complete structural formulas.
Draw line-angle formulas from structural formulas, and count the hidden hydrogens.
Classify each carbon as primary (1°), secondary (2°), tertiary (3°) or quaternary (4°).""")
obj('2.7', 'ch02-b-F004, cur-a-F015', """Classify a reaction as addition, substitution or elimination.
Write a balanced equation for the complete combustion of a hydrocarbon.
Predict the products of halogenating an alkane.""")
obj('2.8', 'ch02-b-F010', """Name halogenated hydrocarbons from their formulas and structures.
Write formulas for halogenated hydrocarbons from their names.""", 'Splits one long line in two. The Chapter Guide also asks students to name and draw them.')
obj('2.9', 'cur-a-F016', """Name cycloalkanes from their structures, and draw them from their names.
Recognize that rings of four or more carbons are not flat.""")
# Chapter 3
obj('3.1', 'cur-a-F018', """Name and draw alkenes, cycloalkenes and alkynes.
Use the general formula to tell an alkane, an alkene or cycloalkane, and an alkyne apart.""")
obj('3.3', 'cur-a-F021', """Rank alkenes, alkynes and aromatic compounds by boiling point, melting point and water solubility using intermolecular forces.""")
obj('3.4', 'ch03-a-F018, cur-a-F022', """Predict the products of adding H<sub>2</sub>, a halogen, HCl or HBr, or water to an alkene, using Markovnikov’s rule when it applies.
Recognize elimination as the reverse of addition, and use Zaitsev’s rule to pick the major alkene.
Write a balanced combustion equation for an alkene or alkyne.""")
obj('3.7', 'cur-a-F024', """Describe the bonding in benzene and how its typical reactions differ from those of alkenes.
Predict the products of halogenation, nitration and sulfonation of benzene, and give the reagent for each.
Use the bromine and permanganate tests to tell an alkane, an alkene and an aromatic compound apart.""")
obj('3.8', 'cur-a-F025', """Recognize aromatic compounds, including polynuclear aromatic hydrocarbons, from their structures.
Name aromatic compounds from their structures, including a benzene ring as a phenyl substituent.""", 'Drops "write formulas from names", which is not practiced on the page.')
# Chapter 4
obj('4.2', 'cur-a-F028', """Identify an alcohol and classify it as primary, secondary or tertiary.
Name alcohols with common and IUPAC names, and draw them from their names.
Classify two isomers as positional, skeletal or functional group isomers.""")
obj('4.3', 'cur-a-F029', """Rank alkanes, ethers, thiols and alcohols of similar size by boiling point, melting point and water solubility.
Explain the ranking with hydrogen bonding and carbon count.""")
obj('4.4', 'cur-a-F030', """Predict the alcohol formed by hydrating an alkene, using Markovnikov’s rule.
Use Le Chatelier’s principle to say which conditions favor hydration and which favor dehydration.""")
obj('4.5', 'ch04-b-F001, cur-a-F031', """Predict the alkene formed when an alcohol is dehydrated, using Zaitsev’s rule.
Predict the oxidation product of a primary or secondary alcohol, and explain why a tertiary alcohol does not oxidize.
Write a balanced equation for the combustion of an alcohol.""")
obj('4.6', 'ch04-b-F012, cur-a-F032', """Name simple diols and triols (molecules with two or three OH groups).
Explain how extra OH groups raise the boiling point and water solubility.
Explain why ethylene glycol is a poison and propylene glycol is much less toxic.""")
obj('4.7', 'ch04-b-F020, cur-a-F033', """Name substituted phenols.
Tell a phenol from an alcohol by structure, by acidity and by the ferric chloride test.""")
obj('4.8', 'cur-a-F034', """Explain how the difference between an alcohol and an ether changes their physical properties and reactivity.
Give the common name and the IUPAC (alkoxy) name of an ether, and draw it from either name.
Recognize an alcohol and an ether with the same formula as functional group isomers.""")
# 4.9 keeps its objectives and gains one (below)
# Chapter 5
obj('5.1', 'cur-a-F039', """Identify the general structure of an aldehyde and a ketone.
Name aldehydes and ketones with common and IUPAC names, and draw them from their names.
Choose the suffix for a molecule with two functional groups, and name the other group as a prefix (hydroxy, alkoxy, halo).""")
obj('5.2', 'cur-a-F041', """Rank alkanes, ethers, aldehydes or ketones, and alcohols of similar size by boiling point, melting point and water solubility.
Explain the ranking with dipole–dipole forces and hydrogen bonding.
Describe some uses of common aldehydes and ketones.""")
# Chapter 6
obj('6.1', 'cur-b-F004', """Identify the carboxyl group and the acyl group in a structure.
Name carboxylic acids with common and IUPAC names, including substituted acids and benzoic acid derivatives.
Draw a carboxylic acid from its name.""")
obj('6.3', 'cur-b-F006', """Rank carboxylic acids and compounds of similar molar mass by boiling point and by solubility in water.
Explain the order with hydrogen bonding and chain length.""")
obj('6.4', 'cur-b-F007', """Write the equation for the ionization of a carboxylic acid in water.
Write the equation for its neutralization by NaOH, NaHCO<sub>3</sub> or an amine, and name the carboxylate salt.
Explain why a carboxylate salt is more soluble in water than its acid.""")
obj('6.5', 'cur-b-F008', """Name esters with common and IUPAC names.
Draw an ester from its name, and identify the acid part and the alcohol part.
Recognize a carboxylic acid and an ester with the same formula as isomers.""")
obj('6.7', 'cur-b-F010', """Predict and name the ester formed from a carboxylic acid and an alcohol (Fischer esterification).
Explain how removing water or adding excess alcohol raises the yield.""")
obj('6.9', 'cur-b-F011', """Recognize a phosphate ester by its C–O–P link.
Give two examples of phosphate esters in living cells, such as ATP and DNA.""")
obj('6.10', 'ch06-c-F017, cur-b-F012', """Rank the strengths of organic acids: carboxylic acid &gt; phenol &gt; alcohol.
Write simple acid–base reactions of carboxylic acids.
Predict whether an acidic or basic group is ionized at the pH of the body.""", 'The page sends amine reactions to Section 7.3, so the objective now names only carboxylic acids.')
# Chapter 7
obj('7.1', 'cur-b-F013', """Identify an amine and classify it as primary, secondary or tertiary, and recognize a quaternary ammonium ion.
Name amines with common and IUPAC names, including <em>N</em>- substituents and aniline derivatives.
Draw an amine from its name.""")
obj('7.2', 'cur-b-F014', """Rank primary, secondary and tertiary amines, alcohols, ethers and alkanes of similar size by boiling point.
Explain the ranking with N–H and O–H hydrogen bonds.
Predict whether an amine is soluble in water from its carbon count and its ability to hydrogen bond.""")
obj('7.3', 'ch07-a-F024, cur-b-F015', """Write the equation for an amine acting as a weak base with water and with an acid, and name the ammonium salt.
Explain why ammonium salts dissolve in water and why amine drugs are sold as salts.
Decide which nitrogen in a molecule is basic.""", 'Heterocyclic amines are taught in Section 7.8.')
obj('7.4', 'cur-b-F016', """Identify an amide and classify it as primary, secondary or tertiary.
Name amides with common and IUPAC names.
Explain why an amide nitrogen is not basic.""")
obj('7.5', 'ch07-b-F010, ch07-b-F011, cur-b-F017', """Rank primary, secondary and tertiary amides and compounds of similar molar mass by boiling point and melting point, using the number of N–H bonds.
Predict whether an amide is soluble in water.""")
obj('7.6', 'cur-b-F018', """Predict and name the amide formed when a carboxylic acid is heated with ammonia or a primary or secondary amine.
Explain why a tertiary amine cannot form an amide.""")
obj('7.7', 'cur-b-F019', """Predict the products of amide hydrolysis in acid (carboxylic acid and ammonium salt) and in base (carboxylate salt and amine).
Compare amide hydrolysis with ester hydrolysis.""")
obj('7.9', 'cur-b-F021', """Use amine basicity to explain how alkaloids are extracted with acid and recovered with base.""", 'Drops the recall objective, which is never tested.')
obj('7.10', 'cur-b-F022', """Describe how polyamides and polyesters are formed.
Recognize the ester or amide link in a polyester, polyamide or peptide, and identify the monomers it came from.""")
# Chapter 8
obj('8.2', 'cur-b-F025', """Classify monosaccharides as aldoses or ketoses and as trioses, tetroses, pentoses or hexoses.
Read and draw a Fischer projection of a monosaccharide, and count its chiral carbons.
Tell a D sugar from an L sugar.
Decide whether two sugars are enantiomers, diastereomers, epimers or functional group isomers.""")
obj('8.3', 'cur-b-F026', """Identify the structures of D-glucose, D-galactose and D-fructose, and describe how they differ from each other.
Interpret a fasting blood glucose value in mg/dL as low, normal, prediabetes or diabetes.""")
obj('8.5', 'ch08-b-F004, cur-b-F027', """Explain the water solubility and high melting points of monosaccharides with hydrogen bonding.
Decide whether a sugar is a reducing sugar, and predict its Benedict’s test.
Name the aldonic, aldaric or alduronic acid formed by oxidation and the sugar alcohol formed by reduction.""")
obj('8.6', 'ch08-b-F011, cur-b-F028', """Identify sucrose, lactose and maltose and the monosaccharides in each.
Name a glycosidic linkage as α or β with its carbon numbers.
Predict whether a disaccharide is a reducing sugar.
Write the products of hydrolysis of a disaccharide, and name the enzyme.""")
obj('8.7', 'cur-b-F029', """Compare amylose, amylopectin, glycogen and cellulose by linkage, branching, function and digestibility.
Predict the result of the iodine test.""")
# Chapter 9
obj('9.1', 'ch09-a-F021, cur-b-F030', """Classify a lipid as hydrolyzable or non-hydrolyzable.
Classify a fatty acid as saturated, monounsaturated or polyunsaturated, as cis or trans, and by its omega number.
Rank fatty acids by melting point, and explain the order.
Draw a wax from its acid and alcohol, and give its hydrolysis products.
Recognize prostaglandins, thromboxanes and leukotrienes, and state what each does.""", 'One objective covered a small part of the page.')
obj('9.2', 'ch09-a-F014, cur-b-F031', """Draw a triacylglycerol from glycerol and three fatty acids, and tell a fat from an oil.
Predict the products of hydrogenation, acid or enzyme hydrolysis, and saponification of a triacylglycerol.
Explain how soap cleans.
Explain why unsaturated oils turn rancid.""")
obj('9.3', 'cur-b-F032', """Identify the parts of a glycerophospholipid, its polar head and its nonpolar tails.
Explain why glycerophospholipids form a bilayer in water.
Recognize lecithin and cephalin.""", 'Drops respiratory distress syndrome, which is not tested. The nursing box stays.')
obj('9.4', 'cur-b-F033', """Identify a sphingolipid by its sphingosine backbone and amide bond.
Tell sphingomyelin from a cerebroside.
State the role of sphingomyelin in the myelin sheath.""", 'Drops multiple sclerosis, which is not tested. The text stays.')
obj('9.5', 'ch09-b-F019, cur-b-F034', """Describe the parts of a cell membrane and how they are arranged.
Classify a crossing as diffusion, facilitated transport or active transport, and say whether it needs a protein or ATP.
Predict which way water moves by osmosis when a cell is placed in a hypotonic, isotonic or hypertonic solution.""")
obj('9.6', 'ch09-b-F034, cur-b-F035', """Recognize the steroid ring system, and state the roles of cholesterol, bile salts, sex hormones and corticosteroids.
Name the fat-soluble vitamins and one function of each.
Classify a lipid from its structure, and say whether it is hydrolyzable.
Read a lipid panel.""")
# Chapter 10
obj('10.1', 'ch10-a-F006, cur-b-F036', """Recognize an amino acid and classify it by its side chain.
Give the three-letter and one-letter codes of the 20 amino acids.
Label an amino acid as D or L from its Fischer projection, and explain why glycine is not chiral.""")
obj('10.2', 'ch10-a-F017, cur-b-F037', """Explain how an amino acid can act as both an acid and a base, and draw its zwitterion.
Define the isoelectric point (pI), and draw the main form of an amino acid below, at and above its pI.
Predict the net charge of an amino acid at a given pH and the way it moves in electrophoresis.""")
obj('10.3', 'cur-b-F038', """Describe the main reactions of amino acids: acid–base reactions, peptide bond formation, and disulfide formation from cysteine.
Explain what the ninhydrin and biuret tests detect, and use them to tell free amino acids from proteins.""")
obj('10.4', 'ch10-a-F031, cur-b-F039', """Draw a dipeptide or tripeptide at pH 7.4 from its name, and mark the peptide bonds, the N-terminus and the C-terminus.
Name a peptide and write it in three-letter and one-letter form.
Write the products of hydrolysis of a peptide.""")
obj('10.5', 'cur-b-F040', """Describe the four levels of protein structure.
Identify the attractions that hold a protein in its three-dimensional shape.
Classify a protein as fibrous or globular, and predict whether a segment lies on the surface or in the interior.""", 'Denaturation is taught and tested in Section 10.10.')
obj('10.9', 'cur-b-F044', """Define quaternary structure, decide whether a protein has it, and name what holds the subunits together.""")
obj('10.10', 'cur-b-F045', """Tell denaturation from hydrolysis, and state which levels of structure each destroys.
Match a denaturing agent to the attractions it breaks.
Describe protein misfolding and name a disease linked to it.""")
# Chapter 11
obj('11.2', 'cur-c-F002', """Describe how a substrate binds in the active site, and name the forces that hold it.
Compare the lock-and-key and induced-fit models.
Tell absolute, group and linkage specificity apart.""")
obj('11.4', 'cur-c-F003', """Distinguish among competitive, noncompetitive and irreversible inhibitors by where each binds, whether it can be undone, and whether more substrate restores the maximum rate.
Classify a named drug or poison (such as a statin, methotrexate, penicillin, aspirin, an organophosphate or a heavy metal) by inhibitor type.""")
obj('11.5', 'ch11-b-F001, cur-c-F001', """Tell a cofactor from a coenzyme, and give an example of each.
Match niacin, riboflavin, pantothenic acid, thiamine and vitamin B<sub>6</sub> to their coenzymes, and say what each coenzyme carries.
Classify a vitamin as water-soluble or fat-soluble, and explain what that means for storage and toxicity.
Name the deficiency disease for vitamin C, vitamin D, niacin and thiamine.""", 'The old objective (why vitamins are needed in the diet) is never tested.')
# Chapter 12
obj('12.1', 'ch12-a-F003, cur-c-F004', """Identify the base, the sugar and the phosphate in a nucleotide.
Classify each base as a purine or a pyrimidine, and say whether it is found in DNA, RNA or both.
Tell a nucleoside from a nucleotide.
Name a nucleotide from its structure, and give its abbreviation.""")
obj('12.2', 'cur-c-F005', """Identify the two types of nucleic acids and the function of each type.
Describe how nucleotides are linked together to form nucleic acids.
Describe the secondary structure of DNA and the importance of complementary base pairing.
Write the complementary DNA strand for a given strand, and label the 5′ and 3′ ends.
Use Chargaff’s rules to find base percentages in double-stranded DNA.""")
obj('12.3', 'ch12-a-F020, cur-c-F006', """Write the complementary DNA strand for a given strand, with its ends labeled.
Describe semiconservative replication, and state the job of helicase, primase, DNA polymerase and DNA ligase.
Explain why one new strand is made continuously and the other in Okazaki fragments.
Compare replication, transcription and translation by template, product, location and key enzyme.""", 'The types of RNA are taught in 12.4 and 12.5.')
obj('12.4', 'cur-c-F007', """Describe the job of mRNA, tRNA and rRNA in protein synthesis.
Tell the template strand from the coding strand of a gene.
Given a template or coding strand, write the mRNA with its ends labeled.
Use codons and anticodons to write the peptide an mRNA codes for.""")
obj('12.5', 'cur-c-F008', """Explain how the 2′-OH and uracil make RNA chemically different from DNA, and why RNA is single-stranded but still folds into base-paired stems and loops.
Describe the structure and job of messenger RNA, transfer RNA and ribosomal RNA, and identify each from a description.
Given a tRNA anticodon, write the codon it pairs with and name the amino acid.
Explain what each of the three RNAs contributes to protein synthesis, and how the spliceosome edits pre-mRNA.
Explain why mRNA vaccines must be kept cold and why RNA viruses mutate quickly.""", 'The stages of translation are taught in 12.6. The last line now says what a student should explain.')
obj('12.6', 'cur-c-F009', """Use the genetic code table to translate an mRNA into an amino acid sequence, from the start codon to a stop codon.
Describe the features of the genetic code: triplet, degenerate, non-overlapping and nearly universal.
Name the four stages of translation, and state what happens at the P site and the A site.""")
obj('12.7', 'ch12-b-F026, cur-c-F010', """Classify a change in DNA as a substitution (point mutation), an insertion or a deletion.
Classify a mutation as silent, missense, nonsense or frameshift, and write the peptide it gives.
Name causes of mutation, and explain how one mutation leads to a disease such as PKU, sickle cell disease or cystic fibrosis.""")
obj('12.8', 'ch12-b-F040, cur-c-F011', """Classify a virus as a DNA virus, an RNA virus or a retrovirus, and give an example of each.
Outline how a virus uses a host cell to copy itself, and explain why a retrovirus needs reverse transcriptase.
Explain how a drug that lacks a 3′-OH stops viral DNA synthesis.""")
obj('12.9', 'cur-c-F012', """List the four steps of making recombinant DNA, and state the job of the restriction enzyme and DNA ligase.
Name medical products made with recombinant DNA.
Describe the three steps of one PCR cycle, and calculate the number of copies after a given number of cycles.
Give one use of PCR in genetic testing.""", 'Drops fingerprinting and the Human Genome Project, which are not tested.')
# Chapter 13
obj('13.1', 'cur-c-F015', """Define metabolism, catabolism and anabolism, and classify a pathway as catabolic or anabolic.
Name the three stages of food catabolism, and say where in the cell each one runs.
State the job of ATP, NAD<sup>+</sup>, FAD, coenzyme A and NADPH, and identify which one a reaction uses from the change in the substrate.""")
obj('13.2', 'cur-c-F016', """Describe why ATP is the energy currency of the cell, and write its hydrolysis with the energy released.
Rank AMP, ADP and ATP by stored energy, and tell a phosphoester bond from a phosphoanhydride bond.
Add two reactions to find the energy change of a coupled reaction, and decide whether it is favorable.""")
obj('13.3', 'cur-c-F017', """Describe digestion as hydrolysis, and name the products from carbohydrates, fats and proteins.
List the carbohydrate-digesting enzymes in the order food meets them, and say where each one works.
Explain why starch digestion stops in the stomach and why cellulose is not digested.""")
obj('13.4', 'cur-c-F018', """Describe the function of glycolysis and identify its major products.
Describe how the presence or absence of oxygen determines what happens to pyruvate and NADH.
For each fate of pyruvate, name the enzyme, its class and the coenzyme.
State the net ATP from one glucose without oxygen, and recognize that complete oxidation gives 30 to 32 ATP (worked out in Chapter 14).""")
obj('13.5', 'ch13-b-F013, cur-c-F014', """For any step of glycolysis, identify the reaction type, the enzyme class and the coenzyme, and give the evidence from the reactant and product.
Count the ATP and NADH made in glycolysis, and identify the steps that make them.
Name the three regulated steps of glycolysis, and predict how ATP, AMP, glucose-6-phosphate and acetyl CoA change them.""")
ed(PID['13.6'], 'ch13-b-F028, cur-c-F019', 'Mannose, a minor dietary sugar, is beyond this course; for the record, hexokinase and an isomerase (phosphomannose isomerase) turn it', 'Mannose is a minor dietary sugar. Hexokinase and an isomerase (phosphomannose isomerase) turn it', 'The objective, the summary and two exercises all ask about mannose, so the page no longer calls it beyond the course. You chose this.', kind='text', teach=True)
obj('13.9', 'cur-c-F020', """State the normal fasting blood glucose range and explain why the body defends it so tightly.
For insulin, glucagon, epinephrine and cortisol, name the source, the trigger, and the pathways each turns on or off.
Describe the fed–fasting cycle: which fuel supplies blood glucose at 0–4 hours, 4–16 hours, beyond 16 hours, and in prolonged starvation.
Explain how hormones reach the regulatory enzymes (allosteric control of PFK-1, phosphorylation of glycogen phosphorylase and glycogen synthase).
Predict how trauma, surgery, infection or fever changes glucose metabolism, and tell type 1 from type 2 diabetes and hyperglycemia from hypoglycemia.
Interpret a fasting glucose and an HbA1c value, and tell stress hyperglycemia from diabetes.""", 'Adds HbA1c, which is tested. Drops growth hormone, which is not.')
# Chapter 14
obj('14.1', 'ch14-a-F009, cur-c-F021', """Describe where acetyl CoA comes from and what the cell uses it for.
Describe the conversion of pyruvate to acetyl CoA: name the reaction type, the enzyme class and the coenzymes.
Account for the six carbons of glucose as CO<sub>2</sub>.""")
obj('14.2', 'ch14-a-F015, cur-c-F022', """State where the citric acid cycle takes place, what starts it, and what one turn produces.
Tell the oxidized form from the reduced form of NAD<sup>+</sup> and FAD, and decide whether a change is an oxidation or a reduction.
Calculate the ATP from one acetyl CoA using 2.5 ATP per NADH and 1.5 per FADH<sub>2</sub>.
Describe what the electron transport chain and oxidative phosphorylation do.""", 'The eight reactions are taught in Section 14.3.')
obj('14.3', 'cur-c-F023', """For each of the eight steps, identify the reaction type, the enzyme class and the coenzyme.
Count the CO<sub>2</sub>, NADH, FADH<sub>2</sub> and GTP made per turn and per glucose, and show that the carbons balance.
Predict which steps make NADH, FADH<sub>2</sub> or GTP from the change in the functional group.
Explain how ATP, NADH and ADP speed up or slow down the cycle.""")
obj('14.4', 'ch14-b-F004, cur-c-F024', """Describe how electron transport and ATP synthase together carry out oxidative phosphorylation, and name the two mobile electron carriers, coenzyme Q (ubiquinone) and cytochrome c.
Trace the electrons from NADH and FADH<sub>2</sub> to O<sub>2</sub>, and identify which complexes pump H<sup>+</sup> (I, III and IV).
Explain how the H<sup>+</sup> gradient drives ATP synthase, why NADH gives 2.5 ATP and FADH<sub>2</sub> gives 1.5, and where the rest of the energy goes (heat).
Explain how the supply of ADP controls the rate of electron transport.
Predict the effect of a blocker (cyanide, carbon monoxide) or an uncoupler (DNP, thermogenin) on O<sub>2</sub> use, ATP and heat.""")
obj('14.5', 'cur-c-F025', """List where every ATP, NADH and FADH<sub>2</sub> comes from when one glucose is completely oxidized to CO<sub>2</sub> and H<sub>2</sub>O.
Explain why cytosolic NADH needs a shuttle, and compare the malate–aspartate shuttle with the glycerol-3-phosphate shuttle.
Calculate the net ATP from one glucose (32 or 30), from two pyruvates, and from one acetyl CoA, and explain why older books say 36–38.
Estimate the efficiency of glucose catabolism and compare the aerobic yield with the anaerobic yield (2 ATP).
Calculate the energy of a food from its grams of carbohydrate, protein and fat (4, 4 and 9 kcal per gram).""", 'Adds food energy, which has eight Practice Problems.')
# Chapter 15
obj('15.1', 'cur-c-F027', """Describe how dietary fat is digested and absorbed: emulsification by bile salts, hydrolysis by pancreatic lipase to a monoacylglycerol and two fatty acids, and repackaging into chylomicrons.
Classify the lipase reaction by reaction type and enzyme class, and tell complete from incomplete hydrolysis of a fat.
Explain how chylomicrons, VLDL and lipoprotein lipase deliver fatty acids to the tissues.""", 'The five lipoprotein classes are background on this page.')
obj('15.4', 'cur-c-F028', """Classify the four reactions of β-oxidation by reaction type, enzyme class and coenzyme.
Calculate the number of cycles, acetyl CoA, NADH, FADH<sub>2</sub> and net ATP for a saturated fatty acid.
Adjust the ATP count for an unsaturated fatty acid, and name the enzyme class that handles a cis double bond.
Describe the two steps that turn glycerol into dihydroxyacetone phosphate.""")
obj('15.5', 'ch15-b-F022, cur-c-F031', """Recognize the three ketone bodies and say which tissues use them as fuel.
State the starting material and products of ketogenesis, and classify its steps.
Explain why ketone bodies build up in fasting and uncontrolled diabetes.
Tell ketosis from ketoacidosis.""")
obj('15.7', 'ch15-b-F035, cur-c-F026', """List the steps of protein digestion, with the site and the enzyme for each.
Name the sources and uses of the amino acid pool, and explain protein turnover.
Predict whether a person is in positive or negative nitrogen balance.""")
obj('15.8', 'cur-c-F029', """Write the products of a transamination between an amino acid and α-ketoglutarate.
Classify transamination and oxidative deamination by reaction type, enzyme class and coenzyme.
State what happens to the nitrogen released by oxidative deamination.
Explain what a high ALT or AST value can mean.""")
obj('15.10', 'cur-c-F030', """Describe how the carbon skeletons of amino acids enter the citric acid cycle, and classify amino acids as glucogenic or ketogenic.
Identify the hub molecules (pyruvate, acetyl CoA, oxaloacetate, α-ketoglutarate) that link carbohydrate, fat and protein metabolism.
Explain why fatty acids cannot be made into glucose.""")
def add(sec, ids, line, why):
    p = PID[sec]; t = src(p); i = t.index('Learning Objectives</'); m = re.compile(r'(?s)<ul[^>]*>.*?</ul>').search(t, i); ed(p, ids, m[0], m[0].replace('</ul>', f'<li>{ent(line)}</li>\n</ul>'), why, kind='objectives')
add('4.9', 'cur-a-F035', 'Name thiols and draw them from their names.', 'Naming thiols is tested and had no objective.')
add('5.5', 'cur-a-F043', 'Decide whether an object or a molecule is chiral.', 'Chirality is taught and tested and had no objective.')
obj('6.6', 'cur-b-F009', """Explain why esters boil lower than carboxylic acids and alcohols of similar molar mass.
Explain why small esters still dissolve in water.""", 'The page does not compare the solubility of esters with alcohols.')

# After his review (December 25, 2026): one thiol line, and ten sections that still had the old style
t = src(PID['4.9']); old = re.search(r'<li>\s*The mild oxidation of thiols gives disulfides\.\s*</li>', t)[0]
ed(PID['4.9'], 'after review', old, '<li>Predict the disulfide formed when a thiol is mildly oxidized.</li>', 'The old line was a fact, not an objective. You approved this wording.', kind='objectives')
STY = 'Same content in the same style as the other sections. You approved this wording.'
for sec, line in {
 '2.1': 'Recognize the composition and typical properties of organic and inorganic compounds.',
 '2.5': 'Name alkanes by the IUPAC system, and write formulas for alkanes from their IUPAC names.',
 '2.6': 'Identify the physical properties of alkanes, and describe the trends in these properties.',
 '3.5': 'Draw the monomer of an addition polymer, and draw a section of the polymer with three monomer units.',
 '4.1': 'Describe functional groups, and explain why they are useful in the study of organic chemistry.',
 '6.2': 'Describe the preparation of carboxylic acids.',
 '8.1': 'Recognize carbohydrates, and classify them as mono-, di- or polysaccharides.',
 '10.7': 'Define the secondary structure of proteins, and describe the α-helix, β-pleated sheet, random coil and triple helix.',
 '10.8': 'Define the tertiary structure of proteins, and describe the interactions that form and maintain it.',
 '11.3': 'Describe how pH, temperature and the concentrations of enzyme and substrate affect enzyme activity.'}.items():
    p = PID[sec]; t = src(p); m = re.compile(r'(?s)<(?:ul|ol)[^>]*>.*?</(?:ul|ol)>').search(t, t.index('Learning Objectives</')); assert m[0].count('<li') == 1, (sec, m[0])
    obj(sec, 'after review', line, STY)

# Printed practice boxes, in the style of Practice 6.6
FIG = 'https://itsdrdan.github.io/textbook/figures/'
HIDE = '<style type="text/css">/*<![CDATA[*/@media print { .hideprint, details.hideprint { display: none !important; } } @media screen { .showprint.answer-key { display: none !important; } }/*]]>*/</style>\n'
LIST = '<ol style="list-style-type: lower-alpha;">'
pic = lambda n, w, h, alt: f'<br /><img alt="{alt}" width="{w}" height="{h}" style="max-width:100%;height:auto;margin:4px 0;" src="{FIG}{n}.svg" />'
def practice(sec, ids, stem, qs, ans, n='(no name is sent).</p></div>'):
    p = PID[sec]; s = src(p); ol = lambda L: LIST + ''.join(f'<li>{ent(x)}</li>' for x in L) + '</ol>'
    assert len(qs) == len(ans); ti = f'Practice {sec}'; assert ti + '<' not in s, sec
    box = f'<div class="box-exercise">\n<p class="boxtitle">{ti}</p>\n<p>{ent(stem)}</p>{ol(qs)}\n<div class="hideprint answer-inline dd-noprint"><details class="hideprint"><summary>Answer</summary><div>{ol(ans)}</div></details></div>\n</div>\n'
    i = s.rindex('<p style="font-size:0.9em;color:#555;">'); tail = s[i:i + 160]; ed(p, ids, tail, box + tail, 'New printed practice with a hidden answer. The page had none.', kind='row', teach=True)
    item = f'<div class="answer-key-item"><p style="page-break-after:avoid;break-after:avoid"><strong>{ti}</strong></p><div>{ol(ans)}</div></div>\n'
    s = src(p); k = s.find('<div class="showprint answer-key">')
    if k > 0:
        m = re.compile(r'</div></div>\s*</div></div>').search(s, k); assert m, sec; old = s[m.start() - 80:m.end()]; new = old[:-len('</div></div>')] + item + '</div></div>'
        ed(p, ids, old, new, 'Print answer key.', kind='link')
    else:
        old = s[s.rindex(n) - 40:s.rindex(n) + len(n)]
        ed(p, ids, old, old + '\n' + HIDE + '<div class="showprint answer-key"><div class="mt-section"><h2 class="editable">Answers</h2>\n' + item + '</div></div>\n', 'Print answer key.', kind='link')
practice('6.7', 'ch06-b-F024, cur-b-F010', 'Propanoic acid is heated with methanol and a little H<sub>2</sub>SO<sub>4</sub>.',
  ['Draw and name the ester.', 'Which atoms leave as water?', 'Name one change that would give more ester.'],
  ['CH<sub>3</sub>CH<sub>2</sub>COOCH<sub>3</sub>, <strong>methyl propanoate</strong>. The methyl group comes from the alcohol, so it is named first.' + pic('batchFJ/methyl-propanoate', 180, 149, 'Skeletal structure of methyl propanoate, CH3CH2COOCH3. The ester group is shaded.'),
   'The –OH of the acid and the H of the alcohol’s –OH.', 'Use extra methanol, or remove the water as it forms. Either one shifts the equilibrium toward the ester. More acid catalyst makes the reaction faster but does not give more ester.'])
practice('6.10', 'ch06-c-F020, cur-b-F012', 'Use the acid strength order and the two body-pH rules.',
  ['Rank ethanol, acetic acid and phenol from weakest to strongest acid. Which one fizzes with NaHCO<sub>3</sub>?', 'Ibuprofen has one –COOH group. Write that group as it is found in stomach acid and as it is found in blood at pH 7.4.', 'Which of the two forms crosses a cell membrane more easily? Why?'],
  ['Ethanol &lt; phenol &lt; acetic acid. Only acetic acid is strong enough to react with NaHCO<sub>3</sub>, and the bubbles are CO<sub>2</sub>.', 'In stomach acid it keeps its H: <strong>–COOH</strong>. In blood it has lost its H: <strong>–COO<sup>−</sup></strong>.', 'The –COOH form. It has no charge, so it can pass through the nonpolar inside of the membrane. The –COO<sup>−</sup> form is charged and stays in water.'])
practice('7.2', 'cur-b-F014', 'Compare molecules of similar size.',
  ['Rank CH<sub>3</sub>CH<sub>2</sub>CH<sub>3</sub>, CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> and CH<sub>3</sub>CH<sub>2</sub>OH from lowest to highest boiling point. Give the reason for each position.', 'CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>NH<sub>2</sub> and (CH<sub>3</sub>)<sub>3</sub>N have the same molar mass. Which boils lower? Why?', 'Does (CH<sub>3</sub>)<sub>3</sub>N dissolve in water? Explain.'],
  ['CH<sub>3</sub>CH<sub>2</sub>CH<sub>3</sub> &lt; CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub> &lt; CH<sub>3</sub>CH<sub>2</sub>OH. The alkane has only dispersion forces. The amine has N–H hydrogen bonds. The alcohol has O–H hydrogen bonds, which are stronger.', '(CH<sub>3</sub>)<sub>3</sub>N. It is a 3° amine with no N–H, so its molecules cannot hydrogen bond with each other.', 'Yes. Its nitrogen has a lone pair that accepts hydrogen bonds from water, and it has only three carbons.'])
practice('7.6', 'cur-b-F018', 'Propanoic acid is heated with ethylamine, CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>.',
  ['Draw and name the amide. Is it 1°, 2° or 3°?', 'What small molecule is lost?', 'Triethylamine, (CH<sub>3</sub>CH<sub>2</sub>)<sub>3</sub>N, is used instead. What forms, and why?'],
  ['CH<sub>3</sub>CH<sub>2</sub>CONHCH<sub>2</sub>CH<sub>3</sub>, <strong><em>N</em>-ethylpropanamide</strong>, a 2° amide.' + pic('batchFK/N-ethylpropanamide', 206, 151, 'Skeletal structure of N-ethylpropanamide: a three-carbon chain ending in C=O, then NH, then an ethyl group.'), 'Water. The –OH comes from the acid and the H comes from the amine.', 'Only the ammonium salt. A 3° amine has no H on its nitrogen to lose, so it cannot form an amide.'])
practice('8.5', 'cur-b-F027', 'Start with D-glucose.',
  ['You warm it with Benedict’s reagent. What do you see, and which part of glucose reacts?', 'Name the acid formed when only C1 is oxidized, when only C6 is oxidized, and when both are oxidized.', 'Name the product when C1 is reduced. Does it give a positive Benedict’s test?'],
  ['The blue color changes and a brick-red solid (Cu<sub>2</sub>O) forms. The ring opens at its hemiacetal carbon, and the free aldehyde at C1 is oxidized, so glucose is a reducing sugar.', 'Only C1: <strong>gluconic acid</strong> (aldonic). Only C6: <strong>glucuronic acid</strong> (alduronic). Both: <strong>glucaric acid</strong> (aldaric).', '<strong>Sorbitol</strong> (glucitol), a sugar alcohol. No: it has no C=O and cannot open or close a ring, so there is no aldehyde to oxidize.'])
practice('8.7', 'cur-b-F029', 'Amylose, amylopectin, glycogen and cellulose are all made of glucose.',
  ['Match each one to its description: (1) α(1→4) links, unbranched, coils into a helix; (2) β(1→4) links, unbranched; (3) α(1→4) links with α(1→6) branches, found in plants; (4) α(1→4) links with the most α(1→6) branches, found in animals.', 'Which one can people not digest? Why?', 'A drop of iodine turns blue-black on a slice of potato. Which of the four does this show?'],
  ['(1) Amylose. (2) Cellulose. (3) Amylopectin. (4) Glycogen.', 'Cellulose. Our enzymes break α links, and we have no enzyme that breaks β(1→4) links between glucose units.', 'Amylose. Iodine fits inside its helix. Amylopectin and glycogen give a red-purple to red-brown color.'])
practice('9.3', 'cur-b-F032', 'A membrane lipid is broken down. It gives glycerol, two fatty acids, phosphate and ethanolamine.',
  ['What kind of lipid is it, and what is its common name?', 'Which parts make the polar head, and which make the nonpolar tails?', 'Why do these molecules form a bilayer in water?'],
  ['A glycerophospholipid, <strong>cephalin</strong> (phosphatidylethanolamine). With choline in place of ethanolamine it would be lecithin.', 'Head: the phosphate (negative) and the ethanolamine (positive at pH 7.4). Tails: the two fatty acid chains.', 'The polar heads are attracted to water, and the nonpolar tails are not. In two layers, the heads face the water on both sides and the tails stay together inside, away from it.'])
practice('9.5', 'cur-b-F034', 'Think about what crosses the membrane and in which direction.',
  ['Classify each crossing as diffusion, facilitated transport or active transport: CO<sub>2</sub> leaves a muscle cell; glucose enters a muscle cell through a carrier, from high to low concentration; K<sup>+</sup> is moved into a cell from low to high concentration.', 'Which of the three need a protein? Which needs ATP?', 'Red blood cells are placed in a hypotonic solution. Which way does water move, and what happens to the cells?'],
  ['CO<sub>2</sub>: diffusion (small and nonpolar). Glucose: facilitated transport. K<sup>+</sup>: active transport.', 'Glucose and K<sup>+</sup> need a protein. Only active transport of K<sup>+</sup> needs ATP, because it goes against the gradient.', 'Water moves into the cells, toward the side with more dissolved particles. The cells swell and can burst.'])
if __name__ == '__main__': finish(3)
