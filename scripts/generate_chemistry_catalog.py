"""Deterministic original Chemistry bank. Run with Python 3; no third-party packages."""
import json
import math
import random
from pathlib import Path
from chemistry_lessons import MODULES
from chemistry_questions import THEORY
from chemistry_abcd import QUESTIONS
from chemistry_refresh import refresh

EXERCISES = []
MOCK_CALCULATIONS = []
RNG = random.Random(20261127)


def field(id, label, expected, explanation, kind='numeric', unit='', options=None, points=1):
    return dict(id=id, label=label, kind=kind, unit=unit, options=options or [],
                expected=str(expected), explanation=explanation, points=points)


def exercise(id, n, title, prompt, fields, steps, difficulty='Developing', diagram=None, hint=None):
    visual = dict(kind='chem-' + diagram, title=title, caption='Concept schematic; not to scale.',
                  values={}, samples=[], charts=[]) if diagram else None
    EXERCISES.append(dict(id=id, title=title, topic=MODULES[n-1]['title'], difficulty=difficulty,
                          prompt=prompt, hint=hint or 'Identify the physical quantity, state the relation and keep units consistent.',
                          circuit=None, constants={}, fields=fields, steps=steps, visual=visual))


for n, rows in enumerate(THEORY, 1):
    for i, row in enumerate(rows.splitlines(), 1):
        prompt, correct, *rest = row.split('|')
        options = [correct] + rest[:3]
        RNG.shuffle(options)
        explanation = rest[3]
        exercise(f'chem-theory-{n}-{i}', n, prompt, 'Choose the single best answer.',
                 [field('answer', prompt, correct, explanation, 'choice', options=options)],
                 [explanation], 'Foundation')


def check(n, k, title, prompt, fields, diagram=None):
    exercise(f'chem-check-{n}-{k}', n, title, prompt, fields,
             [f['explanation'] for f in fields], diagram=diagram)


def match(id, label, answer, options, explanation):
    return field(id, label, answer, explanation, 'match', options=options)


def sequence(label, ordered, explanation):
    shuffled = list(ordered)
    RNG.shuffle(shuffled)
    return field('order', label, ' > '.join(ordered), explanation, 'sequence', options=shuffled)


def multi(label, correct, wrong, explanation):
    options = correct + wrong
    RNG.shuffle(options)
    return field('select', label, ' | '.join(correct), explanation, 'multi', options=options)


check(1, 1, 'Classify the samples', 'Classify composition, not appearance.', [
    match('air', 'Dry air', 'Mixture', ['Element', 'Compound', 'Mixture'], 'Air mixes gases in variable proportions.'),
    match('water', 'Pure water', 'Compound', ['Element', 'Compound', 'Mixture'], 'H2O has a fixed chemical composition.'),
    match('oxygen', 'Pure O2', 'Element', ['Element', 'Compound', 'Mixture'], 'Both atoms belong to oxygen.')])
check(1, 2, 'Count an ion from its nucleus', 'A sodium-23 ion has Z = 11 and charge +1. Enter particle counts.', [
    field('neutrons', 'Neutrons', 12, 'A − Z = 23 − 11.'),
    field('electrons', 'Electrons', 10, 'The positive ion has lost one of its 11 electrons.')], 'atom')
check(2, 1, 'Choose materials by their job', 'Match each requirement to the best listed material.', [
    match('gear', 'Precision sliding gear', 'POM', ['POM', 'EPS', 'EPDM'], 'POM combines dimensional stability and low friction.'),
    match('insulation', 'Lightweight thermal insulation', 'EPS', ['POM', 'EPS', 'EPDM'], 'Gas-filled EPS has low thermal conductivity.'),
    match('seal', 'Flexible weather-resistant seal', 'EPDM', ['POM', 'EPS', 'EPDM'], 'EPDM is an elastomer suited to many outdoor sealing applications; fluid compatibility still matters.')])
check(2, 2, 'Diagnose a joint failure', 'Use the terms adhesion and cohesion. A joint detaches cleanly at the substrate; another breaks inside its adhesive.', [
    field('surface', 'Failure at the interface: loss of…', 'adhesion', 'Adhesion acts across the interface.', 'short'),
    field('inside', 'Failure inside the adhesive: loss of…', 'cohesion', 'Cohesion is strength within the layer.', 'short')], 'bond')
check(3, 1, 'Classify energy quantities', 'Classify each quantity before choosing an energy balance.', [
    match('heat', 'Heat q', 'Path function', ['State function', 'Path function'], 'Heat depends on the process path.'),
    match('enthalpy', 'Enthalpy H', 'State function', ['State function', 'Path function'], 'H is determined by the thermodynamic state.'),
    match('work', 'Work w', 'Path function', ['State function', 'Path function'], 'Work depends on how the change occurs.')])
check(3, 2, 'Audit a Hess solution', 'Select every valid operation.', [multi('Valid operations',
    ['Reverse ΔH when reversing a reaction', 'Multiply ΔH when multiplying a reaction', 'Retain the water phase'],
    ['Use reactants minus products with no sign change', 'Set every compound formation enthalpy to zero'],
    'Hess combinations preserve reaction direction, amount and state; only reference elements have zero standard formation enthalpy.')])
check(4, 1, 'Predict a kinetic change', 'For rate = k[A]²[B], temperature and k are fixed.', [
    field('a', 'Rate factor when only A triples', 9, '3² = 9.'),
    field('both', 'Rate factor when A doubles and B triples', 12, '2² × 3 = 12.')])
check(4, 2, 'Read the energy landscape', 'The diagram shows a lower dashed pathway between the same reactant and product levels. Identify what the catalyst changes.', [multi('Changed by the catalyst',
    ['Activation barrier', 'Time to reach equilibrium'], ['Equilibrium constant', 'Reaction enthalpy', 'Reactant energy level'],
    'A catalyst changes the pathway and rates while leaving equilibrium thermodynamics fixed.')], 'activation')
check(5, 1, 'Balance without answer options', 'Balance complete propane combustion per ONE C3H8: C3H8 + a O2 → b CO2 + c H2O.', [
    field('a', 'a: oxygen coefficient', 5, 'Ten oxygen atoms are needed.'),
    field('b', 'b: carbon dioxide coefficient', 3, 'Three carbon atoms give three CO2.'),
    field('c', 'c: water coefficient', 4, 'Eight hydrogen atoms give four H2O.')])
check(5, 2, 'Repair the heat-value reasoning', 'Select every correct conclusion for a hydrogen-containing fuel, with consistent reference conditions.', [multi('Correct conclusions',
    ['HHV is greater than LHV', 'Condensation can recover additional heat'],
    ['LHV already credits water condensation', 'An LHV efficiency above 100% creates energy'],
    'Condensation explains the difference and the choice of efficiency denominator.')])
check(6, 1, 'Map the refinery operations', 'Match each process to its main job.', [
    match('distil', 'Distillation', 'Separate by boiling behaviour', ['Separate by boiling behaviour', 'Break long molecules', 'Remove sulfur with hydrogen'], 'Distillation is primarily physical separation.'),
    match('crack', 'Cracking', 'Break long molecules', ['Separate by boiling behaviour', 'Break long molecules', 'Remove sulfur with hydrogen'], 'Cracking changes molecular structure.'),
    match('treat', 'Hydrodesulfurisation', 'Remove sulfur with hydrogen', ['Separate by boiling behaviour', 'Break long molecules', 'Remove sulfur with hydrogen'], 'Hydrogen treatment converts sulfur compounds for removal.')])
check(6, 2, 'Untangle the ratings', 'Match the rating to its meaning.', [
    match('octane', 'Octane number', 'Knock resistance', ['Knock resistance', 'Ignition delay behaviour', 'Temperature sensitivity', 'Grease consistency'], 'Octane rates gasoline knock resistance.'),
    match('vi', 'Viscosity index', 'Temperature sensitivity', ['Knock resistance', 'Ignition delay behaviour', 'Temperature sensitivity', 'Grease consistency'], 'VI compares viscosity change with temperature.'),
    match('nlgi', 'NLGI', 'Grease consistency', ['Knock resistance', 'Ignition delay behaviour', 'Temperature sensitivity', 'Grease consistency'], 'NLGI is not directly the base-oil viscosity.')])
check(7, 1, 'Build a treatment sequence', 'For this conventional surface-water train, order the specified operations after screening.', [sequence('Treatment order',
    ['Coagulation', 'Flocculation', 'Sedimentation', 'Filtration', 'Final disinfection'],
    'Destabilise colloids, grow flocs, settle, remove remaining particles, then perform final disinfection. Other plants may use different trains.')])
check(7, 2, 'Find the hardness contributors', 'Select all salts that contribute Ca/Mg hardness.', [multi('Hardness contributors',
    ['Ca(HCO3)2', 'MgSO4', 'CaCl2'], ['NaCl', 'KNO3'], 'Only the listed calcium and magnesium salts contribute to this hardness measure.')])
check(8, 1, 'Label a galvanic cell', 'The diagram has a zinc electrode on the left and a copper electrode on the right. Label the processes and carrier.', [
    match('left', 'Zinc electrode', 'Oxidation / anode', ['Oxidation / anode', 'Reduction / cathode'], 'Zinc loses electrons and dissolves.'),
    match('right', 'Copper electrode', 'Reduction / cathode', ['Oxidation / anode', 'Reduction / cathode'], 'Copper ions gain electrons.'),
    field('carrier', 'Charge carriers in the electrolyte (one plural word)', 'ions', 'Ions carry current through electrolyte; electrons travel outside.', 'short')], 'cell')
check(8, 2, 'Follow charge to mass', 'Arrange the steps for 100%-efficient deposition with M in g/mol.', [sequence('Calculation order',
    ['Convert time to seconds', 'Calculate Q = It', 'Calculate electron moles Q/F', 'Divide by electrons per ion', 'Multiply by molar mass'],
    'The electron stoichiometry bridges electrical charge and deposited substance.')])
check(9, 1, 'Identify the corrosion mechanism', 'Match the observation to its mechanism.', [
    match('joint', 'Steel attacks next to wet copper contact', 'Galvanic corrosion', ['Galvanic corrosion', 'Pitting', 'Stress corrosion cracking'], 'Electrical contact plus electrolyte forms a galvanic couple.'),
    match('pit', 'Small deep holes after passive-film breakdown', 'Pitting', ['Galvanic corrosion', 'Pitting', 'Stress corrosion cracking'], 'Local breakdown concentrates penetration.'),
    match('crack', 'Crack under tensile stress in a specific medium', 'Stress corrosion cracking', ['Galvanic corrosion', 'Pitting', 'Stress corrosion cracking'], 'A susceptible material, stress and environment act together.')])
check(9, 2, 'Plan the protection', 'Select every statement that correctly describes protection.', [multi('Correct protection principles',
    ['Zinc can act sacrificially on steel', 'Dielectric separation can interrupt galvanic contact', 'Inspection is still needed with a coating'],
    ['Rust always seals steel completely', 'Cathodic protection makes the structure dissolve anodically'],
    'Protection controls the electrochemical paths or exposure; no coating removes the need to monitor condition.')])
check(10, 1, 'Match coal products to processes', 'Choose the main product sought by each process.', [
    match('coke', 'Coking', 'Solid coke', ['Solid coke', 'CO/H2-rich gas', 'Synthetic hydrocarbons'], 'Heating without air removes volatiles and leaves coke.'),
    match('gas', 'Gasification', 'CO/H2-rich gas', ['Solid coke', 'CO/H2-rich gas', 'Synthetic hydrocarbons'], 'Partial oxidation and steam convert solid feed into gas.'),
    match('ft', 'Fischer–Tropsch', 'Synthetic hydrocarbons', ['Solid coke', 'CO/H2-rich gas', 'Synthetic hydrocarbons'], 'Catalytic synthesis consumes CO and H2.')])
check(10, 2, 'Close a proximate analysis', 'On one as-received basis: moisture 12%, volatile matter 28%, ash 18%.', [
    field('fixed', 'Fixed carbon', 42, '100 − 12 − 28 − 18 = 42%.', unit='%'),
    field('mass', 'Fixed-carbon mass in 250 kg feed', 105, '0.42 × 250 = 105 kg. This is not total elemental carbon.', unit='kg')])
check(11, 1, 'Separate reactor functions', 'Match the component to its primary function.', [
    match('mod', 'Moderator', 'Slow neutrons', ['Slow neutrons', 'Absorb neutrons', 'Remove heat'], 'Moderation lowers neutron energy.'),
    match('rod', 'Control rods', 'Absorb neutrons', ['Slow neutrons', 'Absorb neutrons', 'Remove heat'], 'Absorption controls the chain reaction.'),
    match('cool', 'Coolant', 'Remove heat', ['Slow neutrons', 'Absorb neutrons', 'Remove heat'], 'Cooling remains necessary after shutdown.')])
check(11, 2, 'Trace electrical generation', 'Start at released reactor heat and order the energy-conversion chain.', [sequence('Energy path',
    ['Heat transferred to water', 'Steam produced', 'Turbine turns', 'Generator produces electricity'],
    'Nuclear heat drives a conventional turbine-generator conversion path.')])
check(12, 1, 'Rebuild the core flow', 'Order the core components after the inlet/fan split.', [sequence('Core flow order',
    ['Compressor', 'Combustor', 'Turbine', 'Core nozzle'],
    'Compress first, add heat, extract shaft work, then accelerate the remaining exhaust.')])
check(12, 2, 'Audit a turbofan model', 'Select every correct modelling statement.', [multi('Correct statements',
    ['Bypass ratio is bypass flow divided by core flow', 'Compressor shaft work adds energy', 'Fuel mass must be included unless neglected explicitly'],
    ['The nozzle creates energy', 'Volume flow is always constant in a compressible stream'],
    'Use conventional BPR, a complete energy balance and clearly stated mass-flow assumptions.')])


def calc(n, slug, title, prompt, values, steps, challenge=False, eligible=True):
    id = f'chem-calc-{n}-{slug}'
    exercise(id, n, title, prompt, [field(*v) for v in values], steps,
             'Challenge' if challenge else 'Developing', hint=steps[0])
    if eligible:
        MOCK_CALCULATIONS.append(id)


# Independent numeric prompts: each explicitly states conventions and necessary constants.
for i, mass in enumerate([54, 90], 1):
    calc(1, str(i), f'Mass to amount · {i}', f'Original foundation extension: {mass} g water, M = 18.0 g/mol. Find amount and mass of oxygen atoms in this sample (O = 16.0 g/mol).',
         [('amount', 'Amount of water', mass/18, 'Divide mass by molar mass.', 'numeric', 'mol'),
          ('oxygen', 'Mass of oxygen', mass/18*16, 'One mole H2O contains one mole oxygen atoms.', 'numeric', 'g')],
         ['Convert mass to mol using 18.0 g/mol.', f'n = {mass/18:g} mol; oxygen mass = n × 16 = {mass/18*16:g} g.'], eligible=False)
for i, cement in enumerate([300, 450], 1):
    calc(2, str(i), f'Concrete mix audit · {i}', f'Original materials extension: {cement} kg cement, target w/c = 0.48. An extra 15 kg water is then added. Find target water mass and actual w/c.',
         [('water', 'Target water mass', cement*.48, 'Multiply cement mass by target ratio.', 'numeric', 'kg'),
          ('ratio', 'Actual w/c after adding water', .48+15/cement, 'Include all water in the mass ratio.')],
         ['Use a mass ratio, not a volume ratio.', f'Target water = {cement*.48:g} kg; actual ratio = ({cement*.48:g} + 15)/{cement}.'], eligible=False)
for i, mass in enumerate([.250, .800], 1):
    dh = 3*(-393.5)+4*(-285.8)-(-103.8)
    calc(3, str(i), f'Propane Hess balance · {i}', f'Burn {mass:.3f} kg propane completely to CO2(g) and H2O(l). M(C3H8) = 44.09 g/mol. Formation enthalpies in kJ/mol: C3H8(g) −103.8, CO2(g) −393.5, H2O(l) −285.8, O2(g) 0. Enter signed reaction enthalpy and positive heat released.',
         [('molar', 'Molar reaction enthalpy', dh, 'Products minus reactants: 3(−393.5) + 4(−285.8) − (−103.8).', 'numeric', 'kJ/mol'),
          ('amount', 'Amount burned', mass*1000/44.09, 'Convert kg to g before dividing by M.', 'numeric', 'mol'),
          ('heat', 'Heat released (positive)', -dh*mass/44.09, 'Take the magnitude and convert kJ to MJ.', 'numeric', 'MJ')],
         ['Balance C3H8 + 5O2 → 3CO2 + 4H2O.', f'ΔrH = {dh:g} kJ/mol.', f'n = {mass*1000:g}/44.09 mol; heat released = {(-dh*mass/44.09):.6g} MJ.'])
for i, k in enumerate([.008, .015], 1):
    calc(4, str(i), f'First-order process · {i}', f'A first-order loss has k = {k} s⁻¹ and initial concentration 0.80 mol/L. Find half-life, time until 30% remains, and concentration at that time.',
         [('half', 'Half-life', math.log(2)/k, 't_half = ln(2)/k.', 'numeric', 's'),
          ('time', 'Time until 30% remains', -math.log(.3)/k, 'Use ln(0.30), not ln(30).', 'numeric', 's'),
          ('remaining', 'Final concentration', .24, '0.30 × 0.80 = 0.24 mol/L.', 'numeric', 'mol/L')],
         ['Use the first-order integrated rate law with the remaining fraction.', f't_half = {math.log(2)/k:.6g} s; t = {-math.log(.3)/k:.6g} s; concentration = 0.24 mol/L.'])
calc(4, 'ice', 'Equilibrium from an ICE table', 'For N2O4 ⇌ 2NO2, initial [N2O4] = 0.500 mol/L and [NO2] = 0. Kc = 0.0200 using these concentration units. Find the positive reaction extent x and both equilibrium concentrations.',
     [('x', 'Extent x', (-.02+math.sqrt(.02**2+16*.02*.5))/8, 'Solve 4x² + 0.02x − 0.010 = 0 and retain 0 ≤ x ≤ 0.500.', 'numeric', 'mol/L'),
      ('n2o4', 'Equilibrium N2O4', .5-(-.02+math.sqrt(.1604))/8, 'Remaining reactant is 0.500 − x.', 'numeric', 'mol/L'),
      ('no2', 'Equilibrium NO2', 2*(-.02+math.sqrt(.1604))/8, 'The product change is 2x.', 'numeric', 'mol/L')],
     ['Set equilibrium concentrations to 0.500 − x and 2x.', 'Kc = 4x²/(0.500 − x) = 0.0200.', 'x = 0.0475625, [N2O4] = 0.452438 and [NO2] = 0.0951249 mol/L.'], True)
for i, (hhv,h,moisture) in enumerate([(25000,5.2,12),(21000,4.4,18)],1):
    correction=2500*(9*h+moisture)/100
    calc(5, str(i), f'Fuel heating-value audit · {i}', f'HHV = {hhv} kJ/kg, hydrogen {h} mass%, moisture {moisture} mass%. Use LHV = HHV − 2500(9H% + moisture%)/100. A boiler burns 3 kg at 82% efficiency on an LHV basis.',
         [('loss', 'HHV–LHV correction', correction, 'Convert the water-equivalent percentage to a fraction.', 'numeric', 'kJ/kg'),
          ('lhv', 'LHV', hhv-correction, 'Subtract the condensation/vaporisation correction.', 'numeric', 'kJ/kg'),
          ('useful', 'Useful heat', 3*(hhv-correction)*.82/1000, 'Multiply LHV by fuel mass and efficiency, then convert to MJ.', 'numeric', 'MJ')],
         ['Find water per kg fuel from hydrogen and moisture.', f'Correction = {correction:g} kJ/kg; LHV = {hhv-correction:g} kJ/kg.', f'Useful heat = {3*(hhv-correction)*.82/1000:g} MJ.'])
for i,(L,H,U) in enumerate([(180,120,138),(150,100,115)],1):
    calc(6, str(i), f'Viscosity index and target · {i}', f'Use the classic VI relation in its 0–100 range. Reference viscosities L = {L}, H = {H}, measured U = {U} mm²/s, all at 40°C for the same 100°C viscosity. Find VI and U required for target VI = 80.',
         [('vi', 'Current viscosity index', (L-U)/(L-H)*100, 'VI = 100(L − U)/(L − H).'),
          ('target', 'U for VI 80', L-.8*(L-H), 'Rearrange U = L − (VI/100)(L − H).', 'numeric', 'mm2/s')],
         ['Check that L > H and H ≤ U ≤ L for this classic relation.', f'VI = {(L-U)/(L-H)*100:g}; target U = {L-.8*(L-H):g} mm²/s.'])
calc(7, 'hardness', 'Hardness with a spectator salt', 'A litre contains 324 mg Ca(HCO3)2, 120 mg MgSO4 and 200 mg NaCl. Use molar masses 162, 120 and CaO 56 g/mol. Express hardness as mg CaO per litre; enter the numerical values in mg/L on that basis.',
     [('temporary', 'Temporary hardness as CaO',112,'324/162 × 56 = 112.', 'numeric','mg/L'),
      ('permanent','Permanent hardness as CaO',56,'120/120 × 56 = 56.', 'numeric','mg/L'),
      ('total','Total hardness as CaO',168,'NaCl adds no hardness; sum 112 and 56.', 'numeric','mg/L')],
     ['Convert each Ca/Mg salt to mmol/L.', 'Use 56 mg CaO per mmol of hardness cation.', 'Temporary 112, permanent 56, total 168 mg CaO/L.'])
calc(7, 'lime', 'Lime dosing with purity', 'KK = 2.0, MgK = 0.5 and free CO2 = 0.25 mmol/L. Use pure CaO dose = 56(KK + MgK + CO2) g/m³. Treat 800 m³/day with 88%-pure quicklime. Find pure dose, daily pure mass and commercial mass.',
     [('dose','Pure dose',154,'56 × 2.75 = 154.', 'numeric','g/m3'),
      ('pure','Pure CaO per day',123.2,'154 × 800/1000 = 123.2 kg.', 'numeric','kg'),
      ('commercial','Commercial quicklime per day',140,'123.2/0.88 = 140 kg.', 'numeric','kg')],
     ['Add the given equivalent concentrations before multiplying by 56.', 'Dose = 154 g/m³; daily pure mass = 123.2 kg.', 'Divide by 0.88 to get 140 kg/day commercial reagent.'], True)
for i,(current,minutes,eff) in enumerate([(3,40,1),(4,25,.92)],1):
    q=current*minutes*60; ideal=q*63.55/(2*96485)
    calc(8,str(i),f'Copper electrodeposition · {i}',f'Cu2+ is reduced to Cu at {current} A for {minutes} min. M = 63.55 g/mol, F = 96485 C/mol; current efficiency = {eff*100:g}%. Find charge, ideal deposited mass and actual mass.',
         [('charge','Passed charge',q,'Convert minutes to seconds; Q = It.', 'numeric','C'),
          ('ideal','Ideal copper mass',ideal,'Two electrons per Cu ion: m = QM/(2F).', 'numeric','g'),
          ('actual','Actual copper mass',ideal*eff,'Multiply the ideal mass by the efficiency fraction.', 'numeric','g')],
         ['Balance Cu2+ + 2e− → Cu to identify n = 2.', f'Q = {q} C; ideal mass = {ideal:.6g} g; actual = {ideal*eff:.6g} g.'], i==2)
calc(8,'sodium','Sodium from molten salt','Molten NaCl is electrolysed at 8000 A for 1.5 h at 95% current efficiency. M(Na) = 23.0 g/mol; F = 96485 C/mol. Find charge and actual sodium mass. This is molten-salt electrolysis, not aqueous chlor-alkali.',
     [('charge','Passed charge',43200000,'8000 × 1.5 × 3600.', 'numeric','C'),
      ('mass','Actual sodium',43200000*23/96485*.95/1000,'Na+ needs one electron; multiply ideal mass by 0.95 and convert g to kg.', 'numeric','kg')],
     ['Na+ + e− → Na, so n = 1.', 'Q = 4.32 × 10^7 C.', 'm = Q × 23/(96485) × 0.95 /1000 kg.'],True)
calc(9,'rate','Corrosion penetration from current','Uniform aluminium dissolution: j = 0.200 mA/cm², M = 27.0 g/mol, n = 3, density = 2.70 g/cm³, F = 96500 C/mol. Assume 100% dissolution efficiency and 365 days/year. Use a 1 cm² area.',
     [('charge','Annual charge per 1 cm²',.0002*31536000,'Convert mA to A and days to seconds.', 'numeric','C'),
      ('mass','Annual mass lost per 1 cm²',.0002*31536000*27/(3*96500),'Apply Faraday’s law.', 'numeric','g'),
      ('thickness','Annual thickness loss',.0002*31536000*27/(3*96500*2.7)*10,'Mass divided by density and area gives cm; multiply by 10 for mm.', 'numeric','mm')],
     ['Choose one square centimetre as the area basis.', 'Q = 6307.2 C; mass = 0.588237 g.', 'Thickness = 2.17866 mm/year under the uniform-loss model.'],True)
calc(9,'nernst','A nonstandard zinc–copper cell','At 25°C use E°Cu = +0.34 V, E°Zn = −0.76 V. Reaction: Zn + Cu2+ → Zn2+ + Cu. Ideal activities use [Zn2+] = 0.80 and [Cu2+] = 0.20 mol/L. Use E = E° − (0.0592/n)log10(Q), n = 2.',
     [('standard','Standard cell voltage',1.10,'0.34 − (−0.76) = 1.10 V.', 'numeric','V'),
      ('quotient','Reaction quotient Q',4,'Q = [Zn2+]/[Cu2+] = 0.80/0.20.'),
      ('actual','Corrected cell voltage',1.1-.0592/2*math.log10(4),'Use base-10 log with the supplied 0.0592 constant.', 'numeric','V')],
     ['Use reduction potentials consistently; solid metals are omitted from Q.', 'E° = 1.10 V and Q = 4.', f'E = {1.1-.0296*math.log10(4):.6g} V. This is an equilibrium potential, not loaded terminal voltage.'],True)
calc(10,'wash','Coal washing mass balance','Wash 1500 kg coal with 24% ash into clean coal with 8% ash and reject with 68% ash. No other streams or losses. Find both product masses and ash mass in the clean product.',
     [('clean','Clean coal',1100,'Reject = 1500(0.24 − 0.08)/(0.68 − 0.08) = 400 kg.', 'numeric','kg'),
      ('reject','Reject',400,'Total mass is conserved.', 'numeric','kg'),
      ('ash','Ash in clean product',88,'0.08 × 1100 = 88 kg.', 'numeric','kg')],
     ['Write total mass and ash balances independently.', 'C + R = 1500; 0.08C + 0.68R = 360.', 'R = 400 kg; C = 1100 kg. Ash check: 88 + 272 = 360 kg.'])
calc(10,'watergas','Theoretical water-gas yield','React the carbon in 2.4 tonnes of 60 mass% carbon coal completely by C + H2O → CO + H2. Other constituents are inert. M(C) = 12 kg/kmol. Normal molar volume = 22.41 Nm³/kmol (0°C, approximately 1 atm). Find carbon amount, each CO volume and total dry product volume.',
     [('carbon','Carbon amount',120,'2400 × 0.60/12 = 120 kmol.', 'numeric','kmol'),
      ('co','CO normal volume',2689.2,'One kmol C produces one kmol CO.', 'numeric','Nm3'),
      ('total','Total CO + H2 normal volume',5378.4,'Equal CO and H2 amounts double the CO volume.', 'numeric','Nm3')],
     ['Calculate elemental carbon mass, then kmol.', 'Carbon = 1440 kg = 120 kmol.', 'CO = H2 = 2689.2 Nm³; total = 5378.4 Nm³.'])
calc(10,'producer','Producer gas including nitrogen','Convert 120 kg pure carbon to CO using dry air containing 21 mol% O2 and 79 mol% N2. Reaction: 2C + O2 → 2CO. Use M(C) = 12 kg/kmol and 22.41 Nm³/kmol. All O2 reacts; N2 is inert. Find air and total dry producer gas volumes.',
     [('air','Air normal volume',5/.21*22.41,'10 kmol C needs 5 kmol O2, hence 5/0.21 kmol air.', 'numeric','Nm3'),
      ('gas','Dry CO + N2 normal volume',(10+5/.21*.79)*22.41,'Add 10 kmol CO and air’s nitrogen.', 'numeric','Nm3')],
     ['Balance oxygen demand, then add inert nitrogen to products.', 'Air = (5/0.21) × 22.41 Nm³.', 'Product = (10 + 5 × 0.79/0.21) × 22.41 Nm³.'],True)
calc(10,'heat','Autothermal gasification balance','Use consistent reaction bases: 2C + O2 → 2CO releases 246 kJ per mol O2; C + H2O → CO + H2 consumes 118.6 kJ per mol H2O. Ignore all other heat terms. Air has 21 mol% O2. Normal molar volume is 22.41 Nm³/kmol; M(H2O) = 18 kg/kmol. Find steam per mol O2 and kg steam per Nm³ air.',
     [('ratio','mol steam per mol O2',246/118.6,'Heat released divided by heat consumed per mole.'),
      ('steam','Steam per normal air volume',246/118.6*18*.21/22.41,'Per kmol O2, steam mass is ratio × 18 kg and air volume is 22.41/0.21 Nm³.', 'numeric','kg/Nm3')],
     ['Equate exothermic and endothermic heat on matching molar bases.', 'Steam/O2 = 246/118.6 = 2.07420.', 'Steam per air = (246/118.6) × 18 × 0.21/22.41 = 0.349856 kg/Nm³.'],True)
for i,half in enumerate([4,6],1):
    calc(11,str(i),f'Parent-isotope decay · {i}',f'Original nuclear extension: parent activity starts at 1600 Bq, half-life {half} h. Ignore daughter activity. Find activity after {3*half} h and time until 25% remains.',
         [('activity','Remaining parent activity',200,'Three half-lives leave 1600/8 = 200 Bq.', 'numeric','Bq'),
          ('time','Time until 25% remains',2*half,'One quarter corresponds to two half-lives.', 'numeric','h')],
         ['Use A/A0 = 2^(−t/t_half).', f'After {3*half} h, A = 200 Bq. One quarter remains after {2*half} h.'],eligible=False)
for i,(total,bpr) in enumerate([(180,5),(240,7)],1):
    core=total/(1+bpr); bypass=total-core; thrust=core*300+bypass*60
    calc(12,str(i),f'Two-stream thrust · {i}',f'Original jet extension: total air flow {total} kg/s, bypass ratio {bpr} (bypass/core), flight speed 200 m/s, core exit 500 m/s, bypass exit 260 m/s. Neglect fuel mass and pressure thrust. Find both mass flows and total thrust.',
         [('core','Core mass flow',core,'Total flow equals (1 + BPR) times core flow.', 'numeric','kg/s'),
          ('bypass','Bypass mass flow',bypass,'Bypass flow = BPR × core flow.', 'numeric','kg/s'),
          ('thrust','Total thrust',thrust,'Sum both mass flow × velocity-change terms.', 'numeric','N')],
         ['Split the air using the conventional bypass/core definition.', f'Core = {core:g} kg/s; bypass = {bypass:g} kg/s.', f'Thrust = {core:g} × 300 + {bypass:g} × 60 = {thrust:g} N.'],True,False)


abcd_rng = random.Random(20261128)
assert len(QUESTIONS) == 12
for n, block in enumerate(QUESTIONS, 1):
    rows = block.splitlines()
    assert len(rows) == 5
    for i, row in enumerate(rows, 1):
        prompt, correct, a, b, c, explanation = row.split('|')
        options = [correct, a, b, c]
        assert len(set(options)) == 4
        abcd_rng.shuffle(options)
        exercise(f'chem-abcd-{n}-{i}', n, prompt, 'Choose the single best answer.',
                 [field('answer', prompt, correct, explanation, 'choice', options=options)],
                 [explanation], 'Developing')

refresh(MODULES, exercise, field, MOCK_CALCULATIONS)

bank = dict(id='chemistry', title='Chemistry', version='chemistry-2026-v1', lessons=[],
            modules=MODULES, exercises=EXERCISES, papers=[], mockCalculationIds=MOCK_CALCULATIONS)
assert len(MODULES) == 12 and len(THEORY) == 12
assert len(EXERCISES) == len({e['id'] for e in EXERCISES})
for e in EXERCISES:
    for f in e['fields']:
        assert len(f['expected']) <= 256, e['id']
        if f['kind'] == 'numeric':
            assert math.isfinite(float(f['expected']))
out = Path(__file__).resolve().parents[1] / 'src/main/resources/study/chemistry-v1.json'
out.write_text(json.dumps(bank, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'{len(MODULES)} modules; {len(EXERCISES)} tasks; {len(MOCK_CALCULATIONS)} mock calculations')
