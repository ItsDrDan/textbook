"""Builds page_edits_2026-12-10.json and checks every edit against pages/live.
Run from the textbook repo root:  python3 -I audit/final-review-2026-12/patches/build_page_edits.py
Each edit: page id, finding id, exact old HTML, new HTML, expected count (replace all).
Nothing here touches LibreTexts. Paste the 'new' text in the LibreTexts editor's
source view, or apply with the authors' own publishing tool after review."""
import json, os, sys
E = []
def e(fid, pid, old, new, n=1, decision='fix'):
    E.append(dict(finding=fid, page=pid, old=old, new=new, expected=n, decision=decision))

# ---------- Chapter 1-5 ----------
e('CH-A-001', '597056', '<p>For unlimited drawing practice, open the <strong>Lewis Structure Studio</strong>',
  '<div class="box-note">\n<p class="boxtitle">Formal charge in one line</p>\n'
  '<p>After you draw a Lewis structure, check each atom: <strong>formal charge = valence electrons &minus; lone-pair electrons &minus; bonds</strong>. '
  'Count every electron in a lone pair (a lone pair is 2) and each bond line once (a double bond is 2). '
  '<em>Worked step:</em> the N in NH<sub>4</sub><sup>+</sup> has 5 valence electrons, 0 lone-pair electrons and 4 bonds: 5 &minus; 0 &minus; 4 = <strong>+1</strong>. '
  'Shortcuts: C is neutral with 4 bonds, +1 with 3 bonds and no lone pair, &minus;1 with 3 bonds and one lone pair; '
  'N is neutral with 3 bonds and one lone pair, +1 with 4 bonds; O is neutral with 2 bonds and two lone pairs, +1 with 3 bonds and one lone pair, &minus;1 with 1 bond and three lone pairs.</p>\n'
  '<p><strong>Try it.</strong> What is the formal charge on O in H<sub>3</sub>O<sup>+</sup>, and on C and O in carbon monoxide, :C&equiv;O:?</p>\n'
  '<div class="hideprint answer-inline"><details class="hideprint"><summary>Answer</summary><div>H<sub>3</sub>O<sup>+</sup>: O is 6 &minus; 2 &minus; 3 = +1. CO: C is 4 &minus; 2 &minus; 3 = &minus;1 and O is 6 &minus; 2 &minus; 3 = +1; the charges add to zero, so CO is neutral. If you got 0 for the O in H<sub>3</sub>O<sup>+</sup>, you counted a lone pair as 1 electron instead of 2.</div></details></div>\n'
  '</div>\n<p>For unlimited drawing practice, open the <strong>Lewis Structure Studio</strong>')
e('CH-A-014', '597079',
  'alt="Line structure of sorbic acid: a six-carbon chain with double bonds between carbons 2 and 3 and between carbons 4 and 5, ending in a carboxylic acid group drawn as C(=O)OH"',
  'alt="Line structure of sorbic acid: a six-carbon zigzag chain ending in a carboxylic acid group, C(=O)OH. It has double bonds between carbons 2 and 3 and between carbons 4 and 5. At each double bond the chain continues on opposite sides of the double bond."')
e('CH-A-016', '597082', 'More than half the compounds produced by the chemical industry are synthetic polymers.',
  'Synthetic polymers (plastics, fibers, rubbers and coatings) are among the largest-volume products of the chemical industry.')
e('CH-A-021', '597094', 'with an OH above and a CH3 below the third carbon: 3-methyl-3-hexanol, a tertiary alcohol."',
  'with an OH above and a CH3 below the third carbon."')
e('CH-A-021', '597094', 'with an OH above the second carbon and a CH3 below the third carbon: 3-methyl-2-hexanol, a secondary alcohol."',
  'with an OH above the second carbon and a CH3 below the third carbon."')
e('CH-A-023', '597097', 'alt="A cyclobutane ring (square) bonded to an OCH2CH3 group: cyclobutyl ethyl ether."',
  'alt="A cyclobutane ring (square) bonded through an oxygen atom to a CH2CH3 group: ring&ndash;O&ndash;CH2CH3."')
e('CH-A-028', '597103', 'Urine ketone strips detect the ketone bodies; details come in Chapter 15.',
  'Urine ketone strips detect acetoacetate (and, weakly, acetone) but not &beta;-hydroxybutyrate, the most abundant ketone body in DKA, so a strip can under-read DKA; details come in Chapter 15.')
e('CH-A-031', '597105', 'The bottom row is a lecture practice set: decide which structures would give a mirror. (Figure: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>',
  'The bottom row is a lecture practice set: decide which structures would give a mirror. (Figure: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>\n'
  '<div class="hideprint answer-inline"><details class="hideprint"><summary>Answer</summary><div>Ethanal and 3-oxobutanal give a silver mirror: each has a CHO group, with an H on the carbonyl carbon. Butanone and 3-pentanone are ketones and acetyl-CoA is a thioester; none has an H on its C=O carbon, so none gives a mirror.</div></details></div>')
e('CH-A-033', '597105', 'glucose meters and dipsticks use the enzyme glucose oxidase and respond to glucose only (Chapter 8).',
  'urine glucose dipsticks use the enzyme glucose oxidase and respond to glucose only (Chapter 8). Blood glucose meters use glucose oxidase or glucose dehydrogenase; some glucose dehydrogenase meters also read maltose, galactose or xylose as glucose, so the meter type matters for patients receiving some peritoneal dialysis solutions or maltose-containing IV products.')
# ---------- Chapter 6-10 ----------
e('CH-B-202', '597132', 'periodontal odor is diamines (Section',
  'putrescine and cadaverine, diamines made by bacteria in periodontal pockets, add to periodontal odor (Section')
e('CH-B-301', '597138',
  'They taste sweet but have no carbonyl, so cariogenic bacteria ferment them to acid poorly: sorbitol slowly, xylitol almost not at all. (The chemistry of caries is in Section 8.6.) Xylitol also enters <em>Streptococcus mutans</em> and slows its growth. Chewing raises the flow of saliva, which buffers plaque acid. Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not.',
  'They taste sweet, but most plaque bacteria ferment them to acid poorly: sorbitol slowly, xylitol almost not at all, because the bacteria lack fast enzymes for them. (Missing the C=O is why sugar alcohols give a negative Benedict&rsquo;s test; whether bacteria can ferment a molecule depends on the enzymes they have. The chemistry of caries is in Section 8.6.) Xylitol also enters <em>Streptococcus mutans</em> and slows its growth. Chewing raises the flow of saliva, which buffers plaque acid.')
e('CH-B-301', '597142', 'it has OH groups but no aldehyde or ketone, so bacteria cannot ferment it to acid, and it even inhibits <em>S. mutans</em>.',
  'plaque bacteria ferment it to acid hardly at all (<em>S. mutans</em> lacks a fast pathway for it), and it even inhibits <em>S. mutans</em>.', n=2)
e('CH-B-301', '597142', 'so it cannot form a ring, is not a reducing sugar, and the bacterial enzymes that handle sugars cannot use it.',
  'so it cannot form a ring and is not a reducing sugar; separately, most plaque bacteria have no fast enzymes for it, so they make little acid from it.', n=2)
e('CH-B-401', '597145', 'A <strong>fat</strong> is solid at room temperature because most of its fatty acids are saturated (beef tallow, butter, lard).',
  'A <strong>fat</strong> is solid at room temperature because it has a much higher proportion of saturated fatty acids than an oil (lard is about 40% saturated, olive oil about 16%; see Table 1), so its chains pack better (beef tallow, butter, lard).')
e('CH-B-401', '597144', 'Saturated fatty acids are solids at room temperature (butter, lard, coconut oil).',
  'Saturated fatty acids are solids at room temperature, and fats rich in them are solid too (butter, lard, coconut oil).')
e('CH-B-401', '597150', 'Fat = solid (mostly saturated chains); oil = liquid (mostly cis-unsaturated).',
  'Fat = solid (more saturated chains); oil = liquid (more cis-unsaturated chains).')
e('CH-B-502', '597155', 'The particular pH at which a given amino acid exists in solution as a zwitterion is called the isoelectric point (pI).',
  'The pH at which an amino acid has no net charge is called its isoelectric point (pI); at the pI nearly all the molecules are zwitterions, and the zwitterion is also the main form over a wide range of pH on either side of it.')
e('CH-B-502', '597155', 'The pH at which a given amino acid exists in solution as a zwitterion is called the <em>isoelectric point</em> (pI).',
  'The pH at which an amino acid has no net charge is called the <em>isoelectric point</em> (pI).')
e('CH-B-502', '597164', 'The pI is the pH at which the net charge is zero (pure zwitterion).',
  'The pI is the pH at which the net charge is zero (the zwitterion is at its maximum).')
e('CH-B-501', '597155', 'Low pH: everything that <em>can</em> be protonated is. High pH: everything that <em>can</em> lose an H<sup>+</sup> has.',
  'In strong acid (well below the pI) everything that <em>can</em> be protonated is; in strong base (well above the pI) everything that <em>can</em> lose an H<sup>+</sup> has. Within a couple of pH units of the pI, draw the zwitterion.',
  decision='author: lecture rule')
e('CH-B-503', '597165',
  'alt="Expanded structure of a tripeptide: an ammonium group on the left, then alanine (CH3 side chain), a peptide bond, cysteine (CH2SH side chain), a second peptide bond, and glycine ending in a carboxylate on the right"',
  'alt="Expanded structure of a tripeptide drawn at pH 7.4, left to right: an H3N-plus group on the first alpha carbon, which carries a CH3 side chain; a peptide bond C(=O)-NH; a second alpha carbon carrying a CH2-SH side chain; a second peptide bond; and a third alpha carbon carrying only H, ending in COO-minus."')
# ---------- Chapter 11-15 ----------
e('CH-C-001', '597166',
  'As a general rule, &quot;synthase&quot; (no ATP) is a lyase and &quot;synthetase&quot; (ATP) is a ligase. The one exception you will meet is <strong>citrate synthase</strong> (Chapter 14): it is a <strong>transferase</strong>. It moves the acetyl group from acetyl CoA onto oxaloacetate (CoA&ndash;SH leaves), and it spends no ATP, so it is not a ligase.',
  'Do not classify a &quot;synthase&quot; by its name. The synthases in this course move a group onto another molecule without spending ATP, so they are <strong>transferases</strong>: <strong>citrate synthase</strong> (acetyl group from acetyl CoA onto oxaloacetate, CoA&ndash;SH leaves; Chapter 14), glycogen synthase (glucose from UDP-glucose onto glycogen; Chapter 13) and the condensing enzyme of fatty acid synthase (Chapter 15). ATP synthase (Chapter 14) is a special case: it makes ATP from ADP + P<sub>i</sub> using the flow of H<sup>+</sup>. A &quot;synthetase&quot; spends ATP to join two molecules and is a <strong>ligase</strong>.')
e('CH-C-002', '597173', 'aldolase, most synthases), ', 'aldolase), ')
e('CH-C-002', '597173', 'Citrate synthase is the one synthase that is not a lyase: it is a transferase that moves an acetyl group onto oxaloacetate.',
  'Classify a synthase by what it does, not by its name: citrate synthase, glycogen synthase and the condensing step of fatty acid synthase each move a group onto another molecule without ATP (transferases); synthetases spend ATP to join two molecules (ligases).')
e('CH-C-003', '597169', 'about 10% of U.S. patients report a penicillin allergy, and fewer than 1% of them are truly allergic when evaluated',
  'about 10% of U.S. patients report a penicillin allergy, but fewer than 1% of the whole population is truly allergic; when evaluated, more than 9 in 10 people with the label can take penicillin safely')
e('CH-C-006', '597169', 'Cyanide, which binds the iron of cytochrome oxidase tightly but not covalently (Chapter 14)',
  'Cyanide, which binds tightly (but not covalently) to the iron at cytochrome oxidase&rsquo;s O<sub>2</sub> site; adding more O<sub>2</sub> does not reverse it, so it behaves like a noncompetitive inhibitor (Chapter 14)',
  decision='fix; author may prefer another example')
e('CH-C-004', '597189', 'and these are the high-energy ones. More phosphoanhydride bonds means more stored energy, so <strong>ATP &gt; ADP &gt; AMP</strong>.',
  'and biochemists call these the &ldquo;high-energy&rdquo; bonds, shorthand for &ldquo;hydrolysis releases a lot of energy.&rdquo; Breaking the bond itself costs energy; the overall reaction releases energy because ADP + P<sub>i</sub> are much more stable than ATP + H<sub>2</sub>O. The energy released on hydrolysis ranks <strong>ATP &gt; ADP &gt; AMP</strong>.')
e('CH-C-005', '597202',
  'Exceptions include phosphate ester or thioester group, which are high-energy groups. The addition or removal of phosphate ester or thioester groups without redox reaction is usually coupled with \\(\\ce{ATP}\\)/ \\(\\ce{ADP}\\) conversion. Two reactions, i.e., reactions 1 and 3 in glycolysis (Section 13.5) add phosphate ester bond and consume \\(\\ce{ATP}\\), and two reactions, i.e., reactions 7 and 10, remove phosphate ester and produce \\(\\ce{ATP}\\).',
  'Exceptions involve phosphate and thioester groups. Making an ordinary phosphate ester from ATP spends ATP: reactions 1 and 3 in glycolysis (Section 13.5) consume \\(\\ce{ATP}\\). The &ldquo;high-energy&rdquo; groups are thioesters (acetyl CoA, succinyl CoA), acyl phosphates (1,3-bisphosphoglycerate) and enol phosphates (PEP): handing the phosphate of an acyl phosphate or enol phosphate to ADP makes ATP (reactions 7 and 10).')
e('CH-C-009', '597203', 'Water movement from the direction of higher to lower concentration across a semipermeable membrane is called <strong>osmosis. </strong>',
  'In <strong>osmosis</strong>, water moves across a semipermeable membrane from the side where water is more concentrated (the more dilute solution) to the side where it is less concentrated. In chemiosmosis it is an ion, H<sup>+</sup>, that moves from higher to lower H<sup>+</sup> concentration. ')
e('CH-C-007', '597211', 'are made in the liver from remnants of chylomicrons and transport triglycerides from the liver to various tissues in the body for energy or storage.',
  'are made in the liver and carry the triglycerides the liver has built (mostly from excess carbohydrate) to tissues in the body for energy or storage.')
e('CH-C-008', '597219', '(c) The brain cannot use fatty acids, so the liver converts excess acetyl CoA into <strong>ketone bodies</strong>, which the brain burns instead of glucose, sparing muscle protein.',
  '(c) The brain still runs mostly on glucose, now made by gluconeogenesis, but it begins taking up <strong>ketone bodies</strong> made in the liver from excess acetyl CoA; their share grows over days to weeks of fasting, which lowers the brain&rsquo;s glucose demand and spares muscle protein.', n=2)

# ---------- Claim ledger (contradicted) ----------
e('CL-A-037', '597099', 'The rinse is formulated near neutral pH, so the phenol stays mostly un-ionized and able to cross bacterial membranes.',
  'The rinse is acidic (essential-oil rinses measure about pH 3.4&ndash;4.0). Phenol is a very weak acid, so in an acidic rinse it keeps its H and stays un-ionized, able to cross bacterial membranes.')
e('CL-C-044', '597180', 'digital sensors, collimation, thyroid collars, and radiographs only when they change the treatment plan.',
  'digital sensors, rectangular collimation, and radiographs only when they change the treatment plan. (Since 2024 the ADA no longer recommends routine thyroid collars or lead aprons, though some states still require them.)')

root = os.getcwd()
bad = 0
for x in E:
    t = open(os.path.join(root, 'pages/live/%s.html' % x['page']), encoding='utf-8').read()
    c = t.count(x['old'])
    x['found'] = c
    if c != x['expected']:
        bad += 1; print('MISMATCH', x['finding'], x['page'], 'found', c, 'expected', x['expected'])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_edits_2026-12-10.json')
json.dump(E, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(E), 'edits,', len({x['page'] for x in E}), 'pages,', bad, 'mismatches ->', out)
sys.exit(1 if bad else 0)
