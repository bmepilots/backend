"""November slide revision, explicit TeX and additive lesson practice.

Never rewrite released exercise keys. Source numbers are recalculated, not copied
from rounded/occasionally inconsistent slide solutions. See docs/STUDY_CHEMISTRY_REFRESH.md.
"""
import math

FORMULAS = [
    [r'N=A-Z,\qquad q/e=Z-N_e', r'N_{\mathrm{components}}\ne N_{\mathrm{phases}}',
     r'\begin{array}{c|cc}\text{System}&\text{Matter}&\text{Energy}\\\hline\text{Open}&\checkmark&\checkmark\\\text{Closed}&\times&\checkmark\\\text{Isolated}&\times&\times\end{array}',
     r'n=\frac{m}{M},\qquad \frac{T}{\mathrm K}=\frac{t}{{}^\circ\mathrm C}+273.15'],
    [r'\text{Bonding + structure + environment}\longrightarrow\text{properties}',
     r'm=\rho V,\qquad \text{specific strength}=\frac{\sigma}{\rho}',
     r'\text{Check: load, temperature, fluid, time}', r'w/c=\frac{m_{\mathrm{water}}}{m_{\mathrm{cement}}}'],
    [r'\Delta U=q+w,\quad w=-\int p_{\mathrm{ext}}\,dV,\quad H=U+pV',
     r'\Delta G=\Delta H-T\Delta S,\quad \eta_C=1-\frac{T_c}{T_h},\quad Q=mL',
     r'\Delta_r H^\circ=\sum_{\mathrm{products}}\nu\Delta_f H^\circ-\sum_{\mathrm{reactants}}\nu\Delta_f H^\circ',
     r'\mathrm{N_2+3H_2\rightleftharpoons 2NH_3},\qquad \Delta H<0'],
    [r'v=k[\mathrm A]^a[\mathrm B]^b,\qquad \text{order}=a+b',
     r't=-\frac{\ln([\mathrm A]/[\mathrm A]_0)}{k},\quad t_{1/2}=\frac{\ln2}{k}',
     r'K_c=\frac{(2x)^2}{c_0-x},\qquad \Delta G^\circ=-RT\ln K',
     r'\mathrm{2CO+O_2\to2CO_2},\quad \mathrm{2NO+2CO\to N_2+2CO_2}'],
    [r'\mathrm{C}_x\mathrm{H}_y+\left(x+\frac y4\right)\mathrm{O}_2\to x\mathrm{CO}_2+\frac y2\mathrm{H_2O}',
     r'\mathrm{LHV}=\mathrm{HHV}-2500\frac{9H_{\%}+w_{\%}}{100}\quad[\mathrm{kJ/kg}]',
     r'Q_{\mathrm{useful}}=m_{\mathrm{fuel}}H_u\eta,\qquad Q_{\mathrm{steam}}=m[c_p(T_s-T_i)+L]',
     r'\dot m=\rho Av,\qquad p+\frac{\rho v^2}{2}+\rho gh=\text{constant}'],
    [r'\text{Distillation}\to\text{separation};\quad\text{cracking}\to\text{conversion}',
     r'\text{Octane: knock resistance}\quad\text{Cetane: ignition quality}',
     r'T_{\mathrm{freeze}}\ne T_{\mathrm{flash}}\ne T_{\mathrm{autoignition}}',
     r'\mathrm{VI}=100\frac{L-U}{L-H}\quad(\text{stated classic range})'],
    [r'\text{Appearance}\ne\text{dissolved composition}\ne\text{microbial quality}',
     r'\text{Coagulate}\to\text{flocculate}\to\text{settle}\to\text{filter}\to\text{disinfect}',
     r'c_{\mathrm{CaO,eq}}=56\sum_i\frac{c_i}{M_i}\quad[\mathrm{mg/L}]',
     r'D_{\mathrm{CaO}}=56(\mathrm{CH}+c_{\mathrm{CO_2}})\quad[\mathrm{g/m^3}]'],
    [r'\text{Anode: oxidation}\qquad\text{Cathode: reduction}',
     r'E=E^\circ-\frac{RT}{nF}\ln Q,\qquad\Delta G=-nFE',
     r'Q=It,\qquad m=\frac{ItM}{nF},\qquad F\approx96485\ \mathrm{C/mol}',
     r'E_{\mathrm{Wh}}\approx V C_{\mathrm{Ah}},\quad V_{\mathrm{series}}=\sum_i V_i'],
    [r'\mathrm{Fe\to Fe^{2+}+2e^-},\quad\mathrm{O_2+2H_2O+4e^-\to4OH^-}',
     r'\text{Local damage}\ne\text{average wall loss}',
     r'\text{Sacrificial anode oxidises}\longrightarrow\text{cathodic structure}',
     r'd=\frac{jtM}{nF\rho},\qquad1\ \mathrm{cm}=10\ \mathrm{mm}'],
    [r'\mathrm{FC}_{\%}=100-w_{\%}-\mathrm{VM}_{\%}-\mathrm{ash}_{\%}',
     r'\mathrm{2C+O_2\to2CO},\qquad\mathrm{C+H_2O\to CO+H_2}',
     r'n\mathrm{CO}+(2n+1)\mathrm{H_2}\to\mathrm{C}_n\mathrm{H}_{2n+2}+n\mathrm{H_2O}',
     r'C+R=F,\qquad a_C C+a_R R=a_F F'],
    [r'\frac{N}{N_0}=2^{-t/t_{1/2}},\qquad A=\lambda N',
     r'k_{\mathrm{eff}}<1:\text{decrease};\quad k_{\mathrm{eff}}=1:\text{steady};\quad k_{\mathrm{eff}}>1:\text{increase}',
     r'\text{Reactor heat}\to\text{steam}\to\text{turbine}\to\text{generator}',
     r'1\ \mathrm{Bq}=1\ \mathrm{s^{-1}},\qquad1\ \mathrm{Gy}=1\ \mathrm{J/kg}'],
    [r'\mathrm{BPR}=\frac{\dot m_b}{\dot m_c},\qquad\dot m_{\mathrm{total}}=\dot m_c+\dot m_b',
     r'\dot m=\rho Av,\qquad\dot m_{\mathrm{core,out}}=\dot m_{\mathrm{core,air}}+\dot m_{\mathrm{fuel}}',
     r'\mathrm{C}_x\mathrm{H}_y+\left(x+\frac y4\right)\mathrm O_2\to x\mathrm{CO_2}+\frac y2\mathrm{H_2O}',
     r'F\approx\dot m_c(V_c-V_0)+\dot m_b(V_b-V_0)'],
]

GUIDED_STEPS = [
    [r'Use matching units: \(n=m/M=36.0/18.0=2.00\ \mathrm{mol}\).', 'Grams cancel; the answer is amount, not mass or molecule count.'],
    [r'\(m_w=0.50(320)=160\ \mathrm{kg}\). The ratio is by mass.', r'After adding 32 kg: \(w/c=(160+32)/320=0.60\). This changes porosity and workability.'],
    [r'Balance \(\mathrm{C_3H_8+5O_2\to3CO_2+4H_2O(l)}\).', r'\(\Delta_rH=3(-393.5)+4(-285.8)-(-103.8)=-2219.9\ \mathrm{kJ/mol}\).', r'\(n=500/44.09=11.3404\ \mathrm{mol}\). Total \(\Delta H=-25.1746\ \mathrm{MJ}\); the positive released-heat magnitude is 25.1746 MJ.'],
    [r'Use the remaining fraction: \(t=-\ln(0.25)/0.0100=138.629\ \mathrm s\).', r'Check: \(t_{1/2}=\ln(2)/0.0100=69.3147\ \mathrm s\). Two half-lives leave one quarter.'],
    [r'Water per kg fuel: \((9\times5+10)/100=0.55\ \mathrm{kg/kg}\).', r'Condensation correction: \(2500(0.55)=1375\ \mathrm{kJ/kg}\).', r'\(\mathrm{LHV}=24000-1375=22625\ \mathrm{kJ/kg}\). For 2 kg, \(Q=45250\ \mathrm{kJ}=45.25\ \mathrm{MJ}\) before losses.'],
    [r'\(\mathrm{VI}=100\frac{160-125}{160-110}=70\).', 'The index is dimensionless, not a viscosity or a percentage of oil composition.'],
    [r'Temporary hardness: \((162/162)56=56\ \mathrm{mg\ CaO/L}\).', r'Permanent hardness: \((60/120)56=28\ \mathrm{mg\ CaO/L}\).', r'NaCl contributes no hardness: \(H=56+28=84\ \mathrm{mg\ CaO/L}\).'],
    [r'\(\mathrm{Cu^{2+}+2e^-\to Cu}\) requires two electrons per atom.', r'\(t=30(60)=1800\ \mathrm s\); \(Q=2(1800)=3600\ \mathrm C\).', r'\(m=\frac{3600(63.55)}{2(96485)}=1.18557\ \mathrm g\). At 90% efficiency, multiply by 0.90 to obtain 1.06702 g.'],
    [r'\(j=0.000100\ \mathrm{A/cm^2}\); \(t=31536000\ \mathrm s\).', r'\(Q/A=jt=3153.6\ \mathrm{C/cm^2}\).', r'\(m/A=\frac{3153.6(27)}{3(96500)}=0.294118\ \mathrm{g/cm^2}\).', r'\(d=0.294118/2.70=0.108933\ \mathrm{cm}=1.08933\ \mathrm{mm}\) in one year.'],
    [r'\(C+R=1500\) and \(0.08C+0.68R=360\).', r'Substitute \(C=1500-R\): \(0.60R=240\), so \(R=400\ \mathrm{kg}\), \(C=1100\ \mathrm{kg}\).', r'Ash check: \(88+272=360\ \mathrm{kg}\).'],
    [r'Number of half-lives: \(18/6=3\).', r'\(A=800\times2^{-3}=100\ \mathrm{Bq}\). Under the stated assumptions, parent activity follows parent population.'],
    [r'\(\dot m_c=120/(1+5)=20\ \mathrm{kg/s}\), \(\dot m_b=100\ \mathrm{kg/s}\).', r'Core thrust: \(20(500-200)=6000\ \mathrm N\). Bypass thrust: \(100(260-200)=6000\ \mathrm N\).', r'\(F=12000\ \mathrm N\). Equal thrust contributions need not imply equal mass flow.'],
]


def refresh(modules, exercise, field, mock_ids):
    for n, module in enumerate(modules, 1):
        module['worked']['walkthrough'] = GUIDED_STEPS[n-1]
        module['source'] = (f'Lecture {n} · Slideshows_New.zip (November revision)' if n < 12 else
                            'Lecture 12 · retained from Slideshows(1).zip; not included in the new archive')
        module['practiceIds'] = []
        for i, section in enumerate(module['sections']):
            section['formulaTex'] = FORMULAS[n-1][i]
            section['exerciseIds'] = [f'chem-abcd-{n}-1'] if i == 0 else []
            if i == 2:
                section['exerciseIds'].append(f'chem-quick-{n}')

    modules[9]['worked']['prompt'] = 'Guided variant: wash 1500 kg coal containing 24% ash into clean coal with 8% ash and reject with 68% ash.'

    def paragraph(n, i, text):
        modules[n-1]['sections'][i]['paragraphs'].append(text)

    paragraph(3, 0, r'For variable external pressure, use the work integral shown below; the shortcut \(w=-p_{\mathrm{ext}}\Delta V\) assumes constant external pressure. A cycle has \(\Delta U=0\), so net work out equals net heat in. The Rankine sequence is pump → boiler → turbine → condenser.')
    paragraph(3, 2, 'Source check: page 24 contains three Gibbs-energy examples. Balance atoms first. The glucose example needs 6 O2; the glycine line is not balanced and its printed +40 kJ/mol is not a valid reaction Gibbs energy. The end exercise uses a clearly stated, balanced correction and the supplied illustrative formation values.')
    paragraph(4, 0, r'The revised lecture adds gas pressure: \(pV=nRT\). For a sealed rigid vessel, \(p_2/p_1=T_2/T_1\), using absolute pressure and kelvin. For an ideal gas, concentration is \([\mathrm A]=p_A/(RT)\), not numerically identical to partial pressure. Surface area, diffusion and mixing can limit observed rates; gas reactions are not universally faster than liquid reactions.')
    paragraph(5, 1, 'Source check: pages 11 and 13 interchange HHV/LHV labels. Page 14 gives the consistent definition: HHV credits liquid-water condensation; LHV leaves water as vapour.')
    paragraph(5, 2, r'For steam production, add sensible heating and latent heat before dividing by efficiency and fuel heating value. The revised lecture adds a full boiler example. Excess air is \(100(\lambda-1)\%\); \(\lambda\) is a ratio, not a percentage. With fuel nitrogen neglected and complete combustion, flue-gas oxygen and nitrogen on the same basis give \(\lambda=21/(21-79y_{O_2}/y_{N_2})\). The oxygen-only shortcut assumes dry gas and is less accurate.')
    paragraph(5, 3, r'Continuity conserves \(\rho Av\). For steady incompressible flow, area times speed is constant. Bernoulli applies along a streamline without pump work or losses. An ideal incompressible Pitot tube uses \(v=\sqrt{2(p_0-p)/\rho}\). The lecture also adds slag: low-melting deposits can obstruct a grate and impair heat transfer; ash composition matters as well as quantity.')
    paragraph(6, 0, 'The revised opening distinguishes sweet and sour crude by sulfur content. Vacuum distillation lowers the boiling temperature of heavy fractions to limit thermal cracking. Hydrotreatment removes heteroatoms; catalytic reforming, isomerisation and alkylation improve gasoline blending components in different ways. Bioethanol comes from fermentation; biodiesel typically comes from transesterification of oils/fats. Bio-origin alone does not establish compatibility or lifecycle emissions.')
    modules[6]['sections'][3]['paragraphs'][1] = r'The revised lecture uses a simplified pure-CaO dosing model with carbonate hardness CH and free carbon dioxide in mmol/L. Multiply their sum by 56 to obtain g/m³ of CaO equivalent. Multiply by treated volume and divide by active reagent fraction for a commercial mass. The earlier additional magnesium correction is retained only in exercises that explicitly state it; real treatment also needs water chemistry and process control.'
    modules[6]['sections'][3]['formula'] = 'CaO dose = 56(CH + free CO2) g/m³, for the revised example'
    paragraph(7, 3, 'Updated page 28 uses CH = 2.2 mmol CaO/L and free CO2 = 0.3 mmol/L, with no separate magnesium correction in its simplified model. Use D = 56(CH + CO2). Earlier practice with an explicit MgK term remains a separate assumption set. The requested dose is pure CaO equivalent; lime milk is a Ca(OH)2 suspension, so actual slurry mass additionally needs composition and purity.')
    paragraph(9, 3, r'The revised worked solution makes the units explicit: \(1\ \mathrm{A\,h}=3600\ \mathrm C\). Current density must be multiplied by the selected area to obtain current. A penetration rate from Faraday’s law assumes uniform attack and a stated dissolution efficiency; it cannot predict the deepest pit.')

    def task(n, suffix, title, prompt, rows, steps, diagram, source=None, eligible=False):
        id = (f'chem-calc-new-{suffix}' if eligible else f'chem-slide-{n}-{suffix}') if source else f'chem-quick-{n}'
        fields = [field(key, label, value, explanation, unit=unit) for key, label, value, unit, explanation in rows]
        exercise(id, n, title, (source + ' ' if source else 'Original quick calculation. ') + prompt,
                 fields, steps, diagram=diagram)
        if source:
            modules[n-1]['practiceIds'].append(id)
        if eligible:
            mock_ids.append(id)

    quick = [
        (1, 'Convert mass to amount', 'A water sample has mass 27.0 g and molar mass 18.0 g/mol. Find the amount.', 'amount', 'Amount', 1.5, 'mol', r'\(n=m/M=27/18=1.50\ \mathrm{mol}\). Mass units cancel.', 'atom'),
        (2, 'A concrete mix by mass', 'Use 240 kg cement at a water/cement mass ratio of 0.45. Find the water mass.', 'water', 'Water mass', 108, 'kg', r'\(m_w=0.45\times240=108\ \mathrm{kg}\). A mass ratio is dimensionless.', 'materials'),
        (3, 'Heat and expansion work', 'A gas absorbs 180 J and does 65 J of work on its surroundings. Find its internal-energy change using the chemistry sign convention.', 'energy', 'Change in internal energy', 115, 'J', r'\(\Delta U=q+w=180-65=115\ \mathrm J\). Work on the system is negative here.', 'energy'),
        (4, 'Absolute temperature matters', 'A sealed rigid ideal-gas vessel is at 2.00 bar absolute and 300 K. It warms to 360 K. Find the final pressure.', 'pressure', 'Final absolute pressure', 2.4, 'bar', r'\(p_2=p_1T_2/T_1=2\times360/300=2.40\ \mathrm{bar}\).', 'gas-pressure'),
        (5, 'Useful heat, not fuel energy', 'A heater burns 0.50 kg fuel of LHV 40 MJ/kg at 80% efficiency. Find useful heat.', 'heat', 'Useful heat', 16, 'MJ', r'\(Q=0.50\times40\times0.80=16.0\ \mathrm{MJ}\). The remaining input is lost.', 'boiler'),
        (6, 'Read a viscosity index', 'Use the classic VI relation with L = 150, H = 100 and U = 120 mm²/s at 40°C for matched 100°C viscosity. Find VI.', 'vi', 'Viscosity index', 60, '', r'\(\mathrm{VI}=100(150-120)/(150-100)=60\). VI has no viscosity unit.', 'viscosity'),
        (7, 'Hardness equivalent', 'A water contains 0.75 mmol Ca2+/L and no other hardness ions. Express hardness as mg CaO/L. Use M(CaO) = 56 mg/mmol.', 'hardness', 'CaO-equivalent hardness', 42, 'mg/L', r'\(c_{eq}=0.75\times56=42\ \mathrm{mg/L}\). This is an equivalent, not dissolved CaO.', 'hardness'),
        (8, 'Charge before mass', 'An electrolytic cell carries 2.5 A for 12 minutes. Find the passed charge.', 'charge', 'Charge', 1800, 'C', r'\(Q=It=2.5\times(12\times60)=1800\ \mathrm C\).', 'cell'),
        (9, 'Current from a surface', 'Uniform corrosion current density is 0.40 mA/cm² over 25 cm². Find total current in A.', 'current', 'Total current', .01, 'A', r'\(I=jA=0.40\times25=10\ \mathrm{mA}=0.010\ \mathrm A\).', 'corrosion'),
        (10, 'Close a coal analysis', 'On the same mass basis: moisture 12%, volatile matter 28%, ash 15%. Find fixed carbon by difference.', 'carbon', 'Fixed carbon', 45, '%', r'\(\mathrm{FC}=100-12-28-15=45\%\). Do not mix dry and as-received bases.', 'coal'),
        (11, 'Two half-lives', 'Parent activity is initially 960 Bq. Half-life is 3 h. Ignore daughters. Find activity after 6 h.', 'activity', 'Remaining activity', 240, 'Bq', r'\(A=960\times2^{-6/3}=240\ \mathrm{Bq}\).', 'decay'),
        (12, 'Split a turbofan stream', 'Total airflow is 120 kg/s and bypass/core ratio is 5. Find core airflow.', 'core', 'Core airflow', 20, 'kg/s', r'\(\dot m_c=120/(1+5)=20\ \mathrm{kg/s}\).', 'turbofan'),
    ]
    for n, title, prompt, key, label, value, unit, explanation, diagram in quick:
        task(n, '', title, prompt, [(key,label,value,unit,explanation)], [explanation, 'Check the unit and explain which quantity was held fixed before moving on.'], diagram)

    task(3, 'gibbs', 'Audit three Gibbs-energy examples',
         'Use illustrative formation Gibbs energies in kJ/mol: CO2 −394, H2O −228, glucose −910, NH3 −16, CH4 −50, methylamine +32, glycine −370; H2 and O2 zero. Find reaction Gibbs energies for the BALANCED reactions: 6CO2 + 6H2O → C6H12O6 + 6O2; NH3 + CH4 → CH3NH2 + H2; NH3 + 2CO2 + 3H2 → NH2CH2COOH + 2H2O. Use these supplied values consistently, without inferring unspecified phases. The last reaction corrects an unbalanced source line.',
         [('glucose','Glucose reaction ΔG',2822,'kJ/mol','Products minus reactants; include six waters and six carbon dioxides.'),
          ('amine','Methylamine reaction ΔG',98,'kJ/mol','32 − (−16 − 50).'),
          ('glycine','Corrected glycine reaction ΔG',-22,'kJ/mol','The balanced correction needs two CO2 and two product waters. The printed +40 is for an unbalanced line.')],
         [r'First conserve C, H, O and N. Only then use \(\Delta_rG^\circ=\sum\nu\Delta_fG^\circ(\mathrm{products})-\sum\nu\Delta_fG^\circ(\mathrm{reactants})\).',
          r'Glucose: \(-910-6(-394)-6(-228)=2822\ \mathrm{kJ/mol}\). Positive means non-spontaneous under the stated standard model; external energy can drive it.',
          r'Methylamine: \(32-(-16)-(-50)=98\ \mathrm{kJ/mol}\).',
          r'Corrected glycine: \(-370+2(-228)-(-16)-2(-394)=-22\ \mathrm{kJ/mol}\). This is a corrected teaching exercise, not endorsement of the slide’s unbalanced +40 result.'], 'hess', 'Revised lecture 3, page 24 (balance corrections).')
    dh = 3*(-393.5)+4*(-285.8)-(-103.8)
    task(3, 'propane', 'One kilogram of propane',
         'Completely burn 1.000 kg propane (M = 44.09 g/mol) to CO2(g) and H2O(l). Formation enthalpies: propane −103.8, CO2 −393.5, H2O(l) −285.8, O2 zero kJ/mol. Find molar reaction enthalpy and the positive magnitude of heat released.',
         [('enthalpy','Molar reaction enthalpy',dh,'kJ/mol','Balance C3H8 + 5O2 → 3CO2 + 4H2O(l).'),('heat','Heat released',-dh/44.09,'MJ','Convert 1 kg to 1000 g, then kJ to MJ.')],
         [r'\(\mathrm{C_3H_8+5O_2\to3CO_2+4H_2O(l)}\). The water phase determines the answer.',
          r'\(\Delta_rH=3(-393.5)+4(-285.8)-(-103.8)=-2219.9\ \mathrm{kJ/mol}\).',
          r'\(n=1000/44.09=22.6809\ \mathrm{mol}\); \(Q_{\mathrm{released}}=-n\Delta_rH=50.3493\ \mathrm{MJ}\). A released-heat magnitude is positive; the reaction enthalpy is negative.'], 'hess', 'Revised lecture 3, page 25.')
    task(3, 'diamond', 'Keep the earlier Hess example',
         'Combustion to the same CO2 product releases 393.5 kJ/mol from graphite and 395.4 kJ/mol from diamond. Find ΔH for graphite → diamond.',
         [('enthalpy','Graphite to diamond ΔH',1.9,'kJ/mol','Reverse diamond combustion and add graphite combustion.')],
         [r'Write \(\mathrm{C_{graphite}+O_2\to CO_2}\), \(\Delta H=-393.5\). Reverse diamond combustion: \(\mathrm{CO_2\to C_{diamond}+O_2}\), \(\Delta H=+395.4\).',r'Cancel identical species: \(\Delta H=-393.5+395.4=+1.9\ \mathrm{kJ/mol}\).'], 'hess', 'Earlier lecture 3, page 36; retained extra practice.')

    task(4, 'gas-pressure', 'Heating a sealed gas cylinder',
         'A sealed rigid ideal-gas cylinder starts at 10.0 bar ABSOLUTE and 20°C. It warms to 100°C. Find both absolute temperatures and final pressure. Interpret the source pressure as absolute; a gauge reading would require adding atmospheric pressure first.',
         [('t1','Initial absolute temperature',293.15,'K','Add 273.15.'),('t2','Final absolute temperature',373.15,'K','Add 273.15.'),('pressure','Final absolute pressure',10*373.15/293.15,'bar','Fixed amount and volume: p/T is constant.')],
         [r'Convert first: \(T_1=293.15\ \mathrm K\), \(T_2=373.15\ \mathrm K\).',r'\(p_1V=nRT_1\), \(p_2V=nRT_2\). Divide to cancel n, R and V.',r'\(p_2=10\frac{373.15}{293.15}=12.7290\ \mathrm{bar}\). Using 100/20 would incorrectly predict five times the pressure.'], 'gas-pressure', 'Revised lecture 4, page 8.', True)
    task(4, 'first-order', 'Cyclobutane decomposition',
         'At 450°C a first-order reaction has k = 8.2 × 10⁻³ s⁻¹. Find the time for cyclobutane to reach 20% of its initial concentration, in seconds and minutes.',
         [('seconds','Time',-math.log(.2)/.0082,'s','Use the remaining fraction, not the decomposed 80%.'),('minutes','Time in minutes',-math.log(.2)/.0082/60,'min','Divide seconds by 60.')],
         [r'\([A]/[A]_0=e^{-kt}\), hence \(t=-\ln(0.20)/0.0082\).',r'\(t=196.273\ \mathrm s=3.27122\ \mathrm{min}\). The units of k determine the time unit. Temperature is already accounted for in the given k.'], 'decay', 'Revised lecture 4, page 21.')
    k=.00463; x=(-k+math.sqrt(k*k+16*k))/8
    task(4, 'ice', 'Build an equilibrium ICE table',
         'N2O4 ⇌ 2NO2 has Kc = 4.63 × 10⁻³ at 25°C, using concentrations in mol/L. Initially [N2O4] = 1.00 mol/L and [NO2] = 0. Find x (N2O4 dissociated), and both equilibrium concentrations. Keep at least four significant figures: the slide rounds x too early.',
         [('x','Dissociated N2O4',x,'mol/L','Solve 4x²/(1−x) = 0.00463 using the positive physical root.'),('n2o4','Equilibrium N2O4',1-x,'mol/L','Subtract x from the initial 1.00.'),('no2','Equilibrium NO2',2*x,'mol/L','Stoichiometry produces 2x.')],
         [r'\(\begin{array}{c|cc}&\mathrm{N_2O_4}&\mathrm{NO_2}\\\hline I&1&0\\ C&-x&+2x\\ E&1-x&2x\end{array}\)',r'\(K_c=(2x)^2/(1-x)\), so \(4x^2+0.00463x-0.00463=0\).',f'The physical root is x = {x:.8f} mol/L; N2O4 = {1-x:.8f}, NO2 = {2*x:.8f} mol/L. Reject the negative root. Substitute the unrounded values back into Kc; the source’s 0.066 NO2 is prematurely rounded.'], 'equilibrium', 'Revised lecture 4, page 22.')

    task(5, 'lhv', 'Tatabánya coal: from HHV to LHV',
         'Use the stated HHV = 22,600 kJ/kg, hydrogen 4.70 mass%, moisture 14.5 mass%, and vaporisation correction 2500 kJ/kg water. Find total water per kg fuel and LHV. Keep the supplied heating-value basis consistent.',
         [('water','Water per kg fuel',.568,'kg/kg','Hydrogen yields 9 × 0.047 kg water; add 0.145 moisture.'),('lhv','Lower heating value',21180,'kJ/kg','Subtract 2500 × 0.568 from 22600.')],
         [r'On a 1 kg fuel basis, \(m_w=9(0.047)+0.145=0.568\ \mathrm{kg}\).',r'\(\Delta H=2500(0.568)=1420\ \mathrm{kJ/kg}\); \(\mathrm{LHV}=22600-1420=21180\ \mathrm{kJ/kg}\).', 'LHV omits condensation recovery. The subtraction is about 6.3% of HHV for this fuel; it is not a universal percentage.'], 'heating', 'Revised lecture 5, page 35.')
    heat=2000*(4.181*(168-15)+2048)/1000
    task(5, 'boiler', 'Fuel for hourly steam production',
         'Produce 2000 kg/h saturated steam at 168°C (6.5 bar gauge) from water at 15°C. Use average cp = 4.181 kJ/(kg K), latent heat 2048 kJ/kg, coal heating value 15.0 MJ/kg and overall efficiency 68%. Find hourly sensible heat, total useful heat and coal consumption. Use the supplied steam data; no steam-table lookup is needed.',
         [('sensible','Sensible heat per hour',2000*4.181*153/1000,'MJ','m cp ΔT, converted from kJ to MJ.'),('useful','Total useful heat per hour',heat,'MJ','Add sensible and latent heat.'),('coal','Hourly coal mass',heat/.68/15,'kg','Divide useful heat by efficiency and heating value.')],
         [r'\(Q_s=2000(4.181)(168-15)=1279386\ \mathrm{kJ}=1279.386\ \mathrm{MJ}\).',r'\(Q_L=2000(2048)=4096\ \mathrm{MJ}\). Add: \(Q=5375.386\ \mathrm{MJ}\).',r'\(Q_{\mathrm{fuel}}=5375.386/0.68=7904.9794\ \mathrm{MJ}\). Then \(m=7904.9794/15=526.9986\ \mathrm{kg/h}\).', 'The source rounds intermediate heat values (and has a small multiplication discrepancy); using its stated constants gives about 527 kg/h. Dividing by efficiency increases the required input.'], 'boiler', 'Revised lecture 5, page 36.', True)
    lam=21/(21-1.77*79/73.48)
    task(5, 'excess-air', 'Excess air from wet flue gas',
         'Wet flue-gas volume percentages: CO2 10.78%, H2O 13.55%, N2 73.48%, O2 1.77%. Assume complete combustion, no fuel nitrogen, and air with 21% O2 / 79% N2. Use the exact oxygen/nitrogen ratio method to find lambda and percentage excess air. The reported components sum to 99.58% due to source rounding; their O2/N2 ratio is sufficient.',
         [('lambda','Excess-air factor',lam,'','λ = 21/(21 − 79 × O2/N2), with both gases on the same basis.'),('excess','Excess air',100*(lam-1),'%','Percentage above stoichiometric is 100(λ − 1), not 100λ.')],
         [r'From nitrogen, incoming oxygen is \(y_{N_2}(21/79)\). Subtract residual oxygen to obtain oxygen consumed.',r'\(\lambda=\frac{21}{21-79(1.77/73.48)}\approx1.09965\). Hence excess air is about \(9.965\%\).', 'Do not insert wet-gas oxygen directly into the dry oxygen-only shortcut. The slide’s direct shortcut gives about 9.2%, rounded there to 10%; the exact ratio method is the requested answer.'], 'excess-air', 'Revised lecture 5, page 37.', True)
    task(5, 'bernoulli', 'Pressure in a rising pipe',
         'Steady incompressible lossless water flow: p1 = 150000 Pa, v1 = 5.0 m/s, h1 = 0; v2 = 10 m/s, h2 = 2.0 m; density 1000 kg/m³ and g = 9.8 m/s². Find A2/A1 from continuity and p2 from Bernoulli. Use the same pressure reference at both stations.',
         [('ratio','Area ratio A2/A1',.5,'','A1 v1 = A2 v2.'),('pressure','Downstream pressure',92900,'Pa','p2 = p1 + ρ(v1²−v2²)/2 + ρg(h1−h2).')],
         [r'\(A_2/A_1=v_1/v_2=5/10=0.50\).',r'\(p_2=150000+\frac{1000}{2}(25-100)+1000(9.8)(0-2)=92900\ \mathrm{Pa}\).', 'Both acceleration and increased elevation reduce static pressure here. Real friction would cause an additional pressure loss.'], 'pipe', 'Revised lecture 5, page 28 (numerical diagram).', True)

    task(6, 'vi', 'The lecture oil’s viscosity index',
         'Oil viscosity is 126 mm²/s at 40°C and 11.6 mm²/s at 100°C. Matching reference oils have L = 166 and H = 119.5 mm²/s at 40°C. Use the classic VI formula to find the index.',
         [('vi','Viscosity index',100*40/46.5,'','Use U = 126, not the 100°C viscosity.')],
         [r'\(U=126\), \(L=166\), \(H=119.5\); the 100°C value selects the matching references.',r'\(\mathrm{VI}=100\frac{166-126}{166-119.5}=86.0215\). It is dimensionless and is not an SAE grade.'], 'viscosity', 'Revised lecture 6, page 32.')
    task(7, 'hardness', 'Separate temporary and permanent hardness',
         'Water contains Ca(HCO3)2 243 mg/L, MgSO4 90 mg/L and NaCl 120 mg/L. Use molar masses 162, 120 and CaO 56 g/mol. Find temporary, permanent and total hardness as mg CaO/L.',
         [('temporary','Temporary hardness',84,'mg/L','243/162 = 1.5 mmol/L; multiply by 56.'),('permanent','Permanent hardness',42,'mg/L','90/120 = 0.75 mmol/L; multiply by 56.'),('total','Total hardness',126,'mg/L','Add calcium and magnesium equivalents; NaCl does not cause hardness.')],
         [r'\(c_{\mathrm{Ca}}=243/162=1.50\ \mathrm{mmol/L}\); \(H_T=1.50(56)=84\ \mathrm{mg\ CaO/L}\).',r'\(c_{\mathrm{Mg}}=90/120=0.75\ \mathrm{mmol/L}\); \(H_P=42\ \mathrm{mg\ CaO/L}\).',r'\(H=84+42=126\ \mathrm{mg\ CaO/L}\). Sodium chloride changes dissolved salts but not Ca/Mg hardness.'], 'hardness', 'Revised lecture 7, page 27.')
    task(7, 'lime-new', 'The revised decarbonisation example',
         'Use the lecture’s simplified pure-CaO-equivalent model: D = 56(CH + free CO2) g/m³. CH = 2.2 mmol CaO/L; free CO2 = 0.3 mmol/L; flow = 1000 m³/day. Find dose and daily pure CaO mass. No separate Mg correction is specified in this version.',
         [('dose','Pure CaO-equivalent dose',140,'g/m3','56 × (2.2 + 0.3).'),('daily','Daily pure CaO equivalent',140,'kg','140 g/m³ × 1000 m³/day ÷ 1000 g/kg.')],
         [r'\(D=56(2.2+0.3)=140\ \mathrm{g/m^3}\). Numerically, 1 mg/L equals 1 g/m³.',r'\(m=140(1000)/1000=140\ \mathrm{kg/day}\).', 'This is pure CaO equivalent, not wet slurry mass. For commercial reagent divide by the active mass fraction; lime milk contains slaked Ca(OH)2 and water. The older MgK exercise uses different stated assumptions.'], 'hardness', 'Revised lecture 7, page 28.')
    task(8, 'sodium', 'Sodium from the lecture electrolyser',
         'Molten NaCl is electrolysed at 10000 A for 2.00 h with 100% current efficiency. Use M(Na) = 23 g/mol, F = 96487 C/mol. Find total charge and sodium mass in kg.',
         [('charge','Passed charge',72000000,'C','10000 × 2 × 3600.'),('mass','Sodium mass',72000000*23/96487/1000,'kg','One electron per Na; convert grams to kg.')],
         [r'\(\mathrm{Na^++e^-\to Na}\), so \(n=1\).',r'\(Q=10000(2)(3600)=72000000\ \mathrm C\).',r'\(m=\frac{QM}{nF}=\frac{72000000(23)}{96487}=17162.934\ \mathrm g\approx17.163\ \mathrm{kg}\). This model is molten salt, not aqueous electrolysis.'], 'cell', 'Unchanged lecture 8, page 12.')
    task(9, 'penetration', 'Annual aluminium penetration',
         'Uniform aluminium dissolution: j = 1.00 mA/cm², density 2.70 g/cm³, M = 27.0 g/mol, n = 3, F = 96500 C/mol, 365 days/year, 100% dissolution efficiency. Use 1 cm². Find annual charge, mass loss and penetration.',
         [('charge','Annual charge per 1 cm²',31536,'C','0.001 A × 365 × 24 × 3600 s.'),('mass','Annual mass per 1 cm²',31536*27/(3*96500),'g','Apply m = QM/(nF).'),('depth','Annual penetration',31536*27/(3*96500*2.7)*10,'mm','Divide mass by density and area; cm to mm.')],
         [r'\(Q=0.001(365)(24)(3600)=31536\ \mathrm C\).',r'\(m=31536(27)/(3\times96500)=2.94118\ \mathrm g\).',r'\(d=\frac{2.94118}{2.70(1)}=1.08933\ \mathrm{cm}=10.8933\ \mathrm{mm/year}\). This average model does not bound local pit depth.'], 'corrosion', 'Revised lecture 9, page 30.')
    task(9, 'nernst', 'Nonstandard copper–zinc cell',
         'At 25°C: E°Cu = +0.34 V, E°Zn = −0.76 V; [Zn2+] = 0.50, [Cu2+] = 0.15 mol/L. Treat activities ideally. Use E = E° − (0.059/2) log10(Q) for Zn + Cu2+ → Zn2+ + Cu. Find E°, Q and E.',
         [('standard','Standard cell voltage',1.1,'V','Cathode reduction potential minus anode reduction potential.'),('quotient','Reaction quotient',.5/.15,'','Omit pure solids.'),('voltage','Cell voltage',1.1-.059/2*math.log10(.5/.15),'V','Use base-10 logarithm and the given constant.')],
         [r'\(E^\circ=0.34-(-0.76)=1.10\ \mathrm V\).',r'\(Q=[\mathrm{Zn^{2+}}]/[\mathrm{Cu^{2+}}]=0.50/0.15=3.33333\).',r'\(E=1.10-\frac{0.059}{2}\log_{10}(3.33333)=1.08458\ \mathrm V\). This equilibrium voltage does not specify corrosion rate.'], 'cell', 'Revised lecture 9, page 31.')
    task(10, 'wash', 'Wash the lecture coal sample',
         'Separate 1000 kg coal containing 25.0% ash into clean coal with 10.0% ash and reject with 65.0% ash. No other mass streams. Find both product masses.',
         [('clean','Clean coal mass',1000*(.65-.25)/(.65-.10),'kg','Use total mass and ash balances.'),('reject','Reject mass',1000*(.25-.10)/(.65-.10),'kg','Reject carries the excess ash.')],
         [r'\(C+R=1000\), \(0.10C+0.65R=250\).',r'Substitute \(C=1000-R\): \(0.55R=150\), so \(R=272.727\ \mathrm{kg}\) and \(C=727.273\ \mathrm{kg}\).',r'Check ash: \(0.10(727.273)+0.65(272.727)=250\ \mathrm{kg}\).'], 'coal-wash', 'Lecture 10, page 23 (same example in both archives).')
    nc=10000*.55/12
    task(10, 'producer', 'Producer gas from ten tonnes',
         'Coal mass 10.0 tonnes, carbon 55.0 mass%. Convert carbon completely using 2C + O2 → 2CO; other coal matter is inert. Dry air is 21% O2 and 79% N2; M(C) = 12 kg/kmol; normal molar volume 22.41 Nm³/kmol. Find CO, required air and total CO + N2 volumes. Keep full precision until the end.',
         [('co','CO volume',nc*22.41,'Nm3','One kmol carbon gives one kmol CO.'),('air','Required air',nc/2/.21*22.41,'Nm3','Half as many kmol O2 as carbon; divide by 0.21.'),('total','Total dry producer gas',(nc+nc/2*.79/.21)*22.41,'Nm3','CO plus nitrogen from the supplied air.')],
         [r'\(m_C=10000(0.55)=5500\ \mathrm{kg}\); \(n_C=5500/12=458.3333\ \mathrm{kmol}\).',r'\(V_{CO}=458.3333(22.41)=10271.25\ \mathrm{Nm^3}\); \(V_{air}=24455.3571\ \mathrm{Nm^3}\).',f'Inert nitrogen = {nc/2*.79/.21*22.41:.4f} Nm³; total = {(nc+nc/2*.79/.21)*22.41:.4f} Nm³. The slide changes rounded CO values in its final line; compute from the original givens, not the printed 2.98 × 10⁴ shortcut.'], 'gasification', 'Lecture 10, page 24 (rounding corrected).')
    task(10, 'watergas', 'Water gas from ten tonnes',
         'Use 10.0 tonnes coal containing 55.0% carbon; other matter is inert. Reaction C + H2O → CO + H2; all carbon reacts. M(C) = 12 kg/kmol and normal molar volume 22.41 Nm³/kmol. Find carbon amount and total dry water-gas volume.',
         [('carbon','Carbon amount',nc,'kmol','5500 kg divided by 12 kg/kmol.'),('gas','Total CO + H2',2*nc*22.41,'Nm3','Two kmol product per kmol carbon.')],
         [r'\(n_C=10000(0.55)/12=458.3333\ \mathrm{kmol}\).',r'\(V_{CO}=V_{H_2}=10271.25\ \mathrm{Nm^3}\); total \(20542.5\ \mathrm{Nm^3}\). Unlike producer gas with air, this ideal steam-only product has no added nitrogen.'], 'gasification', 'Lecture 10, page 25.')
    task(10, 'mixedgas', 'Balance the gasifier heat',
         'Use the lecture’s simplified heat values on consistent bases: 2C + O2 → 2CO releases 246 kJ per mol O2; C + H2O → CO + H2 consumes 118.6 kJ per mol steam. Ignore heat losses and sensible heat. Air is 21% O2; normal molar volume 22.41 Nm³/kmol; M(H2O) = 18 kg/kmol. Find steam/O2 molar ratio and steam mass per normal cubic metre of air.',
         [('ratio','Steam per mol O2',246/118.6,'','Equate released and absorbed heat.'),('steam','Steam per normal air volume',246/118.6*18*.21/22.41,'kg/Nm3','Use matching kmol bases for mass and gas volume.')],
         [r'\(246n_{O_2}=118.6n_{H_2O}\), hence \(n_{H_2O}/n_{O_2}=2.07420\).',r'For 1 kmol oxygen: steam mass \(=2.07420(18)\ \mathrm{kg}\); air volume \(=22.41/0.21\ \mathrm{Nm^3}\).',r'\(m_{steam}/V_{air}=\frac{246}{118.6}\frac{18(0.21)}{22.41}=0.349865\ \mathrm{kg/Nm^3}\). These are the specified teaching heat values, not a full gasifier design balance.'], 'gasification', 'Lecture 10, page 26 (reaction bases made explicit).')

    # These decks contain no numerical end-of-lecture example: identify extensions honestly.
    for n, ids in {1:['chem-calc-1-1'], 2:['chem-calc-2-1'], 11:['chem-calc-11-1'], 12:['chem-calc-12-1']}.items():
        modules[n-1]['practiceIds'] = ids
