# Written practice boxes. {..} = formula (digits become subscripts, ^x becomes a superscript).
# sec: (page id, intro, [(question, answer), ...], check line)
BOX = {
'1.7': ('597060', 'Move between the ways of writing a structure.', [
  ('Write the molecular formula of {CH3CH(OH)CH2CH3}.', '{C4H10O}. Count every C, H and O, including the ones in parentheses.'),
  ('A skeletal formula is a zigzag of four line segments with an OH on the first corner after the left end. Write its condensed formula.', '{CH3CH(OH)CH2CH2CH3}. Four segments make five carbons, and the first corner is carbon 2.'),
  ('Draw the skeletal formula of {(CH3)2CHCH2CH3}. How many carbons does it have, and how many lines (C–C bonds)?', 'A zigzag of three segments with one short line added at the second carbon: five carbons and four lines.'),
  ('Which of these are hydrocarbons: {CH3CH=CH2}, {CH3OH}, {CH3C≡CH}, {CH3CH2NH2}? Name the type of each hydrocarbon.', '{CH3CH=CH2} is an alkene and {CH3C≡CH} is an alkyne. The other two contain a heteroatom (O or N), so they are not hydrocarbons.')],
  'In every structure you wrote, count four bonds at each carbon. A missing or extra H is the most common error.'),
'2.1': ('597065', 'Use “molecular” and “ionic” to explain the properties.', [
  ('Compound A melts at 801 °C, dissolves in water, and its solution conducts electricity. Compound B melts at −95 °C, does not dissolve in water, and burns. Which one is ionic and which one is molecular?', 'A is ionic (it is NaCl). B is molecular (it is hexane).'),
  ('Water is inorganic. Is it ionic or molecular? Which fact about its melting point fits your answer?', 'Molecular. Water melts at 0 °C, a low temperature compared with hundreds of degrees for an ionic compound such as NaCl.'),
  ('Classify each as organic or inorganic: {C6H14}, NaCl, {NH2CONH2} (urea), {NH3}.', 'Organic: {C6H14} and urea, which are carbon compounds. Inorganic: NaCl and {NH3}.')],
  '“Organic” tells you what a compound is made of. “Molecular” or “ionic” tells you how it behaves.'),
'2.2': ('597066', 'Use {C_nH_2n+2} for an open-chain alkane and {C_nH_2n} for a cycloalkane.', [
  ('Write the formula of an open-chain alkane with 9 carbons and of a cycloalkane with 6 carbons.', '{C9H20} and {C6H12}.'),
  ('An open-chain hydrocarbon has the formula {C5H10}. Is it saturated? What must it contain?', 'No. Five carbons would need 12 H to be saturated, so it is two H short. An open chain has no ring, so it must have one C=C.'),
  ('An alkane has 18 hydrogen atoms and no rings. How many carbons does it have?', '8 carbons: 2(8) + 2 = 18. The formula is {C8H18}.')],
  'The number of H atoms in a hydrocarbon is always even. An odd number means a counting error.'),
'2.4': ('597068', 'Read and write condensed and line-angle formulas.', [
  ('Write the condensed formula of 2,3-dimethylbutane, a four-carbon chain with a {CH3} on carbon 2 and on carbon 3.', '{CH3CH(CH3)CH(CH3)CH3}, also written {(CH3)2CHCH(CH3)2}.'),
  ('In a line-angle drawing, how many hydrogens are on a carbon where one, two, three or four lines meet?', '3, 2, 1 and 0. Subtract the number of lines from 4.'),
  ('How many 1°, 2°, 3° and 4° carbons are in {CH3CH(CH3)CH2CH3}?', 'Three 1° (the {CH3} groups), one 2° (the {CH2}), one 3° (the CH) and no 4°.'),
  ('Describe the line-angle drawing of {CH3CH2CH(CH3)CH2CH3}.', 'A zigzag of four segments (five carbons) with one short line on the middle carbon. It is 3-methylpentane.')],
  'The 1°, 2°, 3° and 4° carbons must add up to all the carbons in the formula: 3 + 1 + 1 = 5 in part (c).'),
'3.3': ('597080', 'All of these compounds are nonpolar hydrocarbons.', [
  ('Rank from lowest to highest boiling point: toluene, 1-pentene, naphthalene, benzene.', '1-Pentene (30 °C) &lt; benzene (80 °C) &lt; toluene (111 °C) &lt; naphthalene (218 °C). The carbon counts are 5, 6, 7 and 10, and more carbons mean stronger dispersion forces.'),
  ('Which of the four dissolve in water?', 'None. They cannot hydrogen bond with water.'),
  ('Toluene melts at −95 °C, benzene at 5.5 °C and naphthalene at 80 °C. Which is a solid at room temperature (about 25 °C)?', 'Naphthalene. It is the only one that melts above 25 °C.'),
  ('Benzene is smaller than toluene, but it melts about 100 °C higher. Suggest a reason.', 'Benzene is a flat, regular hexagon, so its molecules pack closely in a solid. The {CH3} group of toluene gets in the way of that packing. Melting point depends on shape as well as size.')],
  'For boiling points, count carbons first. For melting points, also ask how well the shapes pack.'),
'3.6': ('597083', 'Name alkynes, draw them, and predict what they form.', [
  ('Name {HC≡CCH2CH(CH3)CH3}.', '4-Methyl-1-pentyne. The chain has five carbons, and numbering from the left gives the triple bond number 1.'),
  ('Write the condensed formula of 4-methyl-2-pentyne. Which carbons lie in a straight line?', '{CH3C≡CCH(CH3)CH3}. Carbons 1 to 4 lie in a straight line, because the two triple-bond carbons are linear (180°).'),
  ('What forms when 1-butyne reacts with 2 {H2} over Pt?', 'Butane, {CH3CH2CH2CH3}. The first {H2} gives an alkene and the second gives the alkane.'),
  ('Can 2-pentyne exist as cis and trans isomers? Explain.', 'No. Each triple-bond carbon holds only one other group, so there are no “same side” and “opposite side” arrangements.')],
  'An alkyne with one triple bond and no ring fits {C_nH_2n−2}. In part (a), {C6H10} fits.'),
'3.7': ('597084', 'Benzene reacts by substitution: a group replaces one ring H.', [
  ('Give the reagent and catalyst that turn benzene into (i) chlorobenzene, (ii) nitrobenzene and (iii) benzenesulfonic acid.', '(i) {Cl2} with {FeCl3}. (ii) {HNO3} with {H2SO4}. (iii) {SO3} in {H2SO4}.'),
  ('Two of the three reactions in part (a) also release a small molecule. Which reactions, and which molecules?', 'Chlorination releases HCl and nitration releases {H2O}. In sulfonation, all the atoms of {SO3} and the H that leaves the ring end up in the {–SO3H} group, so no small molecule is released.'),
  ('A student writes that benzene + {Br2} ({FeBr3}) gives {C6H6Br2}. What is the error? Give the correct products.', 'The student added {Br2} as if the ring were an alkene. Benzene substitutes: the products are bromobenzene, {C6H5Br}, and HBr.'),
  ('Cyclohexene and benzene are each mixed with {Br2} and no catalyst. What do you see in each tube?', 'The red-orange color disappears with cyclohexene, because {Br2} adds to its C=C. The color stays with benzene, because benzene does not react without a catalyst.')],
  'Every product in part (a) still has the benzene ring and five ring H atoms: one H was replaced.'),
'4.3': ('597092', 'Melting points follow the same forces as boiling points.', [
  ('Propane, dimethyl ether and ethanol have nearly the same molar mass. Their melting points are −188 °C, −141 °C and −114 °C. Explain the order.', 'The forces get stronger in that order: dispersion only (propane), then dipole–dipole (dimethyl ether), then hydrogen bonding (ethanol). Stronger forces mean a higher melting point.'),
  ('Phenol melts at 41 °C and 1-hexanol at about −45 °C. Both have six carbons and one OH. Which is a solid at room temperature, and why does it melt higher?', 'Phenol. Both can hydrogen bond, but the flat ring of phenol packs more closely in a solid than the flexible chain of 1-hexanol.'),
  ('Rank from lowest to highest boiling point: 1-butanol, pentane, 1-methoxypropane.', 'Pentane (36 °C) &lt; 1-methoxypropane (39 °C) &lt; 1-butanol (118 °C). Only the alcohol can hydrogen bond with itself.')],
  'Name the strongest force in each compound before you rank. When the forces match, compare size and then shape.'),
'4.6': ('597095', 'Count the O–H groups first.', [
  ('Rank from lowest to highest boiling point: glycerol, 1-propanol, ethylene glycol.', '1-Propanol (97 °C) &lt; ethylene glycol (198 °C) &lt; glycerol (290 °C). They have one, two and three O–H groups, so the hydrogen bonding gets stronger.'),
  ('Which would be more soluble in water, 1-hexanol or 1,6-hexanediol? Explain.', '1,6-Hexanediol. Both have six carbons, but it has two OH groups that hydrogen bond with water.'),
  ('Ethylene glycol and propylene glycol are both oxidized in the liver. Why is only ethylene glycol a poison?', 'Ethylene glycol is oxidized to toxic acids, including oxalic acid, which forms calcium oxalate crystals in the kidneys. Propylene glycol is oxidized to lactic and pyruvic acids, which the body makes and uses normally.')],
  'In parts (a) and (b), the compound with more O–H groups wins.'),
'4.7': ('597096', 'Phenol is the parent name, and the OH carbon is C1.', [
  ('Name a benzene ring with an OH and a Br on the very next carbon.', '2-Bromophenol (or <em>o</em>-bromophenol).'),
  ('Name a benzene ring with an OH and an ethyl group on each carbon next to it.', '2,6-Diethylphenol. The two neighbors of C1 are C2 and C6.'),
  ('Name a benzene ring with OH on C1, Cl on C3 and {CH3} on C4.', '3-Chloro-4-methylphenol. List chloro before methyl (alphabetical order).'),
  ('Is {C6H5CH2OH} a phenol? What do you see when it is mixed with {FeCl3}?', 'No. Its OH is on a {CH2}, not on the ring, so it is an alcohol (benzyl alcohol). The {FeCl3} stays yellow, because alcohols give no colored complex.')],
  'Put your finger on the OH carbon and call it C1. Then number toward the nearer group.'),
'5.1': ('597102', 'The highest-priority group gets the suffix. Every other group is a prefix.', [
  ('Name {CH3OCH2CH2CHO}.', '3-Methoxypropanal. The CHO carbon is C1, and an ether group is always a prefix.'),
  ('Name {CH3COCH2OCH2CH3}.', '1-Ethoxy-2-propanone. The ketone gives the suffix. Its carbon is C2 from either end, so number from the end that gives the ethoxy group the lower number.'),
  ('Name {CH3CH(OH)CH2CH2CHO}.', '4-Hydroxypentanal. An aldehyde outranks an alcohol, so OH becomes hydroxy-.'),
  ('A molecule has an –OH, an {–NH2} and a ketone C=O. Which suffix does its name use, and what are the other two groups called?', 'The suffix is -one (ketone). The –OH becomes hydroxy- and the {–NH2} becomes amino-.')],
  'Choose the suffix first and then number. For an aldehyde, the numbering is already decided: the CHO carbon is C1.'),
'6.2': ('597110', 'Use the ladder: 1° alcohol → aldehyde → carboxylic acid.', [
  ('Which carboxylic acid forms when 1-pentanol is oxidized with excess [O]? Name the aldehyde on the way.', 'Pentanoic acid. The aldehyde is pentanal.'),
  ('Which alcohol would you oxidize to make 2-methylpropanoic acid, {(CH3)2CHCOOH}?', '2-Methyl-1-propanol, {(CH3)2CHCH2OH}. Keep every carbon and turn the COOH into {CH2OH}.'),
  ('Four compounds are treated with excess [O]: 1-butanol, 2-butanol, butanal and 2-methyl-2-propanol. Which ones form butanoic acid?', '1-Butanol and butanal. 2-Butanol stops at the ketone butanone. 2-Methyl-2-propanol is a 3° alcohol and does not react.'),
  ('Name the two enzymes that turn ethanol into acetic acid in the liver, in order, and the compound made in between.', 'Alcohol dehydrogenase makes acetaldehyde (ethanal). Then aldehyde dehydrogenase makes acetic acid.')],
  'The number of carbons is the same on every step of the ladder.'),
'6.3': ('597111', 'Ask which molecules can hydrogen bond, and how strongly.', [
  ('Rank from lowest to highest boiling point: 1-propanol, acetic acid, butane, propanal. Their molar masses are 58 to 60 g/mol.', 'Butane (−1 °C) &lt; propanal (49 °C) &lt; 1-propanol (97 °C) &lt; acetic acid (118 °C). The strongest forces are dispersion, dipole–dipole, hydrogen bonding, and a pair of hydrogen bonds (a dimer).'),
  ('Which is more soluble in water, butanoic acid or octanoic acid? Explain.', 'Butanoic acid. Four carbons is under the limit of about five. The long chain of octanoic acid makes it mostly nonpolar.'),
  ('Benzoic acid melts at 122 °C and acetic acid at 17 °C. Which one is a solid in a 25 °C lab?', 'Benzoic acid. Acetic acid is a liquid at 25 °C because it has already melted at 17 °C.')],
  'A solid is below its melting point. A liquid is above its melting point and below its boiling point.'),
'7.5': ('597125', 'Count the N–H bonds.', [
  ('Rank from lowest to highest boiling point: propanamide, N-methylethanamide, N,N-dimethylmethanamide. Each has a molar mass of 73 g/mol.', 'N,N-Dimethylmethanamide (no N–H) &lt; N-methylethanamide (one N–H) &lt; propanamide (two N–H). More N–H bonds mean more hydrogen bonding.'),
  ('Ethanamide and propylamine both have a molar mass of 59 g/mol. Which is a solid at room temperature? Explain.', 'Ethanamide (melting point 82 °C). Its C=O makes the N–H bonds more polar and accepts hydrogen bonds, so its molecules attract each other much more strongly than those of the amine.'),
  ('Which dissolves better in water, butanamide or octanamide?', 'Butanamide. It has four carbons, which is within the limit of about five. The long chain of octanamide keeps it out of water.')],
  '1° amides have two N–H bonds, 2° amides have one and 3° amides have none.'),
'7.9': ('597129', 'Crushed plant material that contains codeine, a 3° amine, is stirred with dilute HCl. The liquid is poured off and made basic with NaOH.', [
  ('What form is codeine in after the HCl step? Why does it dissolve in the water?', 'It is an ammonium salt, {R3NH^+} {Cl^−}. The amine accepted an {H^+}. The salt is ionic, so it dissolves in water.'),
  ('What happens to the codeine when NaOH is added? Write the equation with {R3NH^+}.', '{R3NH^+} + {OH^−} → {R3N} + {H2O}. The {OH^−} removes the {H^+}, and the free amine, which is much less soluble in water, is recovered.'),
  ('Morphine is given by injection as morphine sulfate. Why is the salt used and not the free amine?', 'The salt is ionic and dissolves in water, so it can be made into a solution for injection. The free amine does not dissolve well.')],
  'Acid puts {H^+} on the nitrogen (dissolves). Base takes it off (does not dissolve).'),
'7.10': ('597130', 'Find each C=O and look at the atom on its other side.', [
  ('A polymer has the repeating unit –C(=O)–{C6H4}–C(=O)–O–{CH2CH2}–O–. Is it a polyester or a polyamide? Give its two monomers.', 'A polyester: each C=O is bonded to O. The monomers are the diacid {HOOC–C6H4–COOH} and the diol {HOCH2CH2OH}.'),
  ('A polymer has the repeating unit –C(=O)–{(CH2)4}–C(=O)–NH–{(CH2)6}–NH–. Answer the same questions.', 'A polyamide (nylon-6,6): each C=O is bonded to N. The monomers are the diacid {HOOC–(CH2)4–COOH} and the diamine {H2N–(CH2)6–NH2}.'),
  ('Which small molecule is released each time a new link forms? What type of reaction breaks the links?', 'Water is released (condensation). Hydrolysis breaks the links by adding the water back.'),
  ('One suture is polyglycolic acid, a polyester, and one is nylon. Which one is absorbed by the body? Explain.', 'Polyglycolic acid. Water in tissue fluid hydrolyzes its ester bonds. The amide bonds of nylon are much harder to hydrolyze, so nylon stays until it is removed. (Not every polyester is absorbed: PET hydrolyzes very slowly.)')],
  'To find the monomers, cut each link, put –OH on each C=O and put H on each O or N.'),
'8.4': ('597137', 'Pure α-D-glucose has a specific rotation of +112°. Pure β-D-glucose has a specific rotation of +18.7°.', [
  ('Pure α-D-glucose is dissolved in water. Its rotation slowly falls to +52.7° and stays there. What is happening?', 'Mutarotation. The rings open to the aldehyde form and close again as either α or β until the mixture reaches equilibrium.'),
  ('Pure β-D-glucose is dissolved in a second beaker. What rotation does it reach? Does it rise or fall?', 'It rises to the same value, +52.7°. Both beakers reach the same equilibrium mixture.'),
  ('At equilibrium the solution is about 36% α and 64% β. Which carbon differs between the two forms, and how?', 'C1, the anomeric carbon. Its OH points down in α-D-glucose and up in β-D-glucose.'),
  ('Would methyl α-D-glucoside, in which C1 is an acetal, show mutarotation in water? Explain.', 'No. An acetal does not open in water unless acid or an enzyme is present, so it cannot change between α and β.')],
  'Test the numbers in part (c): 0.36(112) + 0.64(18.7) = 52.3, close to the measured +52.7.'),
'10.3': ('597156', 'Sort each change into acid–base, condensation or oxidation.', [
  ('Two cysteines become joined by an –S–S– bond. What type of reaction is this, and what is the new bond called?', 'Oxidation. The new bond is a disulfide bond.'),
  ('Glycine and alanine join and release {H2O}. What type of reaction is this, and what is the new bond called?', 'Condensation. The new bond is a peptide bond, which is an amide.'),
  ('Acid is added to a solution of alanine. Which group accepts the {H^+}?', 'The carboxylate group, {–COO^−}, which becomes –COOH.'),
  ('A clear solution turns purple with ninhydrin but stays blue with biuret reagent. Does it contain free amino acids or a protein?', 'Free amino acids. Ninhydrin reacts with free amino groups. Biuret turns violet only when there are two or more peptide bonds.')],
  'Only condensation and oxidation make a new bond between two amino acids. Acid–base reactions change the charge.'),
'10.5': ('597158', 'Match each level of structure with what holds it together.', [
  ('Name the level: (i) the order of the amino acids; (ii) an α-helix; (iii) four chains packed together in hemoglobin; (iv) the overall fold of one chain.', '(i) Primary. (ii) Secondary. (iii) Quaternary. (iv) Tertiary.'),
  ('Which level is held together by hydrogen bonds between backbone C=O and N–H groups?', 'Secondary structure.'),
  ('Is each protein fibrous or globular: collagen, albumin, keratin, an enzyme?', 'Fibrous: collagen and keratin. Globular: albumin and the enzyme.'),
  ('Would the segment Lys-Glu-Ser more likely be on the surface or in the interior of a protein in water?', 'On the surface. Lys and Glu are charged and Ser is polar, so all three attract water.')],
  'Primary structure is the only level held by peptide bonds, so only hydrolysis breaks it.'),
'10.8': ('597161', 'Classify each side chain first. Then name the interaction.', [
  ('Name the interaction between the side chains in each pair: (i) Leu and Ile; (ii) Asp and Arg; (iii) Cys and Cys; (iv) Thr and Gln.', '(i) Hydrophobic interaction. (ii) Salt bridge. (iii) Disulfide bond (after oxidation). (iv) Hydrogen bond.'),
  ('Which of the four interactions is covalent? What kind of chemical can break it?', 'The disulfide bond. A reducing agent breaks it; so do heavy-metal ions.'),
  ('A mutation replaces a Lys with Glu, and the salt bridge to a nearby Asp is lost. Why?', 'Lys is positive, so it attracted the negative Asp. Glu is negative, so the two side chains now repel each other.'),
  ('In a globular protein, where would you expect to find Val and Phe? Explain.', 'In the interior. Their side chains are nonpolar and pack together away from water.')],
  'A salt bridge needs one acidic (−) and one basic (+) side chain. Two of the same charge repel.'),
'11.4': ('597169', 'An enzyme is tested with a large excess of substrate. Its rate is 100 units with no inhibitor, 100 with inhibitor P, 45 with inhibitor Q and 10 with inhibitor R. When the inhibitors are washed away, the enzyme treated with Q works normally again. The enzyme treated with R does not.', [
  ('Classify P, Q and R as competitive, noncompetitive or irreversible.', 'P is competitive: excess substrate restores the maximum rate. Q is noncompetitive: excess substrate does not help, but activity returns when Q leaves. R is irreversible: activity does not return.'),
  ('Which one most likely resembles the substrate?', 'P. A competitive inhibitor fits the active site because its shape is like the substrate’s.'),
  ('Which one most likely forms a covalent bond with the enzyme?', 'R. A covalent bond in or near the active site is not undone by washing.'),
  ('Classify each: methotrexate at dihydrofolate reductase, and penicillin at transpeptidase.', 'Methotrexate is competitive (it looks like folate). Penicillin is irreversible (it bonds covalently to the enzyme).')],
  'Ask two questions in order. Does more substrate restore the maximum rate? If not, does activity return when the inhibitor is removed?'),
'12.8': ('597181', 'Sort viruses by the nucleic acid they carry.', [
  ('Classify each as a DNA virus, an RNA virus or a retrovirus: herpes simplex, influenza, HIV, HPV.', 'DNA viruses: herpes simplex and HPV. RNA virus: influenza. Retrovirus: HIV.'),
  ('Which of the four needs reverse transcriptase? What does the enzyme make?', 'HIV. Reverse transcriptase uses the viral RNA as a template to make DNA, which is then inserted into a host chromosome.'),
  ('AZT looks like thymidine but has no 3′-OH. Why does the DNA chain stop when AZT is added?', 'The next nucleotide must bond to a 3′-OH. AZT does not have one, so no more nucleotides can be added.'),
  ('Why can a virus not copy itself outside a cell?', 'It has no ribosomes and cannot make ATP. It needs the host cell’s ribosomes, building blocks and energy.')],
  'HIV and influenza both carry RNA. Only the retrovirus copies its RNA into DNA.'),
'12.9': ('597182', 'Follow a gene from human DNA to a bacterial cell, then copy DNA by PCR.', [
  ('Put the steps in order: paste, express, cut, copy. Name the enzyme and its class for the first two steps.', 'Cut, paste, copy, express. A restriction enzyme (a hydrolase) cuts. DNA ligase (a ligase) pastes.'),
  ('What holds two sticky ends together before DNA ligase acts? What new bonds does the ligase form?', 'Hydrogen bonds between complementary bases hold them first. DNA ligase then forms phosphodiester bonds in the backbone.'),
  ('A sample has 5 copies of a DNA segment. How many copies are there after 10 cycles of PCR?', '5 × {2^10} = 5 × 1024 = 5120 copies. Each cycle doubles the DNA.'),
  ('Name two medical products made with recombinant DNA.', 'Any two of these: human insulin, human growth hormone, clotting factor VIII, and the hepatitis B and HPV vaccines.')],
  'Check part (c) by doubling: 5, 10, 20, 40, 80, 160, 320, 640, 1280, 2560, 5120. That is ten doublings.'),
'14.3': ('597202', 'The cell runs the citric acid cycle faster or slower to match its need for ATP.', [
  ('A runner starts to sprint, and ADP builds up in the muscle. Does the citric acid cycle speed up or slow down? Name one enzyme that responds.', 'It speeds up. ADP activates isocitrate dehydrogenase (step 3) and citrate synthase (step 1).'),
  ('A cell at rest has plenty of ATP and NADH. In this course, which enzyme does each one inhibit?', 'ATP inhibits citrate synthase (step 1). NADH inhibits isocitrate dehydrogenase (step 3).'),
  ('Why does it make sense for NADH to slow the cycle?', 'A high NADH level means the electron transport chain already has plenty of reduced coenzyme waiting. Making more would waste fuel.')],
  'High ATP and NADH mean “enough energy,” so the cycle slows. High ADP means “more energy needed,” so it speeds up.'),
'14.4': ('597203', 'ADP has the strongest control over the electron transport chain.', [
  ('A resting cell has little ADP. What happens to the rate of electron transport? Explain, starting with ATP synthase.', 'It slows. With little ADP, ATP synthase makes little ATP, so few {H^+} flow back through it. The {H^+} gradient stays high, and it becomes harder for the chain to pump more {H^+}.'),
  ('What happens to {O2} use when the cell starts working hard and ADP rises?', '{O2} use rises. ATP synthase runs faster, {H^+} flows back, and the chain speeds up to keep the gradient, so more {O2} is reduced to water.'),
  ('An uncoupler is added. What happens to electron transport, to ATP production and to the energy released?', 'Electron transport continues, but {H^+} returns to the matrix without passing through ATP synthase. Little ATP is made, and the energy is released as heat.')],
  'Electron transport and ATP synthesis are linked by the {H^+} gradient. Follow the {H^+} to predict what happens.'),
'15.1': ('597211', 'Follow a triacylglycerol from a meal to a cell.', [
  ('Why must bile salts act before pancreatic lipase can work well? Are any bonds broken?', 'Lipase dissolves in water and can reach only the surface of a fat droplet. Bile salts break large droplets into many small ones, which have much more surface. This is a physical change, so no covalent bonds are broken.'),
  ('Name the products when pancreatic lipase digests one triacylglycerol. How many ester bonds are hydrolyzed?', 'Two fatty acids and one monoacylglycerol. Two ester bonds are hydrolyzed, using two water molecules.'),
  ('Put these in the order that dietary fat meets them: chylomicron, micelle, lipoprotein lipase, bile salts.', 'Bile salts, micelle, chylomicron, lipoprotein lipase.'),
  ('How does the hydrolysis of stored fat in adipose tissue differ from digestion in the intestine?', 'In adipose tissue the hydrolysis is complete: glycerol and three fatty acids. In the intestine it stops at a monoacylglycerol and two fatty acids.')],
  'Each ester bond that breaks uses one water molecule and frees one fatty acid.'),
'15.3': ('597207', 'A fatty acid must be activated and then carried into the matrix.', [
  ('Where is a fatty acid activated? What is it joined to, and what does activation cost?', 'On the outer mitochondrial membrane. It is joined to coenzyme A to make a fatty acyl CoA, at a cost equal to 2 ATP.'),
  ('Put these in order: acyl-carnitine crosses the inner membrane; acyl CoA forms again in the matrix; the acyl group moves from CoA to carnitine.', 'The acyl group moves from CoA to carnitine; acyl-carnitine crosses the inner membrane; acyl CoA forms again in the matrix.'),
  ('A person cannot make enough carnitine. Which fuel can their muscles not use well? Which step can still happen, activation or β-oxidation?', 'Long-chain fatty acids. Activation still works, but the acyl groups cannot enter the matrix, so β-oxidation has nothing to work on.'),
  ('Does activating an 18-carbon fatty acid cost more ATP than activating a 12-carbon one?', 'No. Activation happens once per fatty acid, whatever the length of the chain, so each costs 2 ATP.')],
  'Carnitine carries the acyl group. Coenzyme A does not cross the inner membrane with it.'),
'15.4': ('597209', 'Palmitic acid (16:0) gives 106 ATP. Palmitoleic acid (16:1) has the same 16 carbons and one C=C.', [
  ('How many repetitions of β-oxidation and how many acetyl CoA does each one give?', 'The same for both: 7 repetitions and 8 acetyl CoA. These depend only on the number of carbons.'),
  ('How many {FADH2} does palmitoleic acid give? Why?', '6, one fewer than palmitic acid. In the repetition that meets the C=C, the step that uses FAD is skipped, because the double bond is already there.'),
  ('How many ATP does palmitoleic acid give?', '106 − 1.5 = 104.5 ATP.'),
  ('Natural fatty acids have cis double bonds. What kind of enzyme is needed before the hydration step, and why?', 'An isomerase. The hydration step works only on a trans double bond between the α and β carbons, so the cis bond must be changed first.')],
  'Full count for part (c): 8 acetyl CoA (80) + 7 NADH (17.5) + 6 {FADH2} (9) − 2 = 104.5.'),
}
