"""Import reviewed original questions. Requires pypdf and the user-supplied PDFs.

Run with --sources DIRECTORY. Text normalization changes whitespace only.
Authored hints, field labels and explanations are separate from original prompts.
Figures are copied verbatim from embedded PDF images, including credits.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--sources', type=Path, required=True)
args = parser.parse_args()
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def pages(name): return [p.extract_text() for p in PdfReader(args.sources / (name+'.pdf')).pages]
questions = []
def field(label, value, unit='', kind='numeric', options=None):
    return dict(id='answer', label=label, kind=kind, unit=unit, options=options or [], expected=str(value), explanation='', points=0 if kind=='reflection' else 1)
def add(id, title, prompt, source, fields, steps, topic, visual=None, hint='Identify the reference, units and assumptions before choosing a method.'):
    for i,f in enumerate(fields):
        f['id']='answer' if len(fields)==1 else f'answer{i+1}'
        f['explanation']=' '.join(steps)
    questions.append(dict(id=id,title=title,topic=topic,difficulty='Source exercise',prompt=norm(prompt),hint=hint,circuit=None,constants={},fields=fields,steps=steps,visual=visual,source=dict(origin='observed',reference=source)))
def figure(key,caption): return dict(kind='aviation-'+key,title='Source figure',caption=caption,values={},samples=[],charts=[])

met=pages('exampleTest_plusExplanation-1')
sections=[(9,'Atmosphere'),(16,'State variables'),(39,'Altimetry'),(55,'Pressure and wind'),(61,'Humidity'),(79,'Stability and clouds'),(83,'Weather hazards'),(88,'Weather information')]
joined='\n'.join(met)
matches=list(re.finditer(r'(?m)^([1-9]\d?)\. ',joined))
assert len(matches)==88
for i,m in enumerate(matches):
    n=int(m[1]); block=joined[m.end():matches[i+1].start() if i+1<len(matches) else len(joined)]
    question, answer = re.split(r'\nAnswer [A-D]\. ',block,maxsplit=1)
    key=re.search(r'\nAnswer ([A-D])\.',block)[1]
    parts=re.split(r'\n[A-D][.:]\s*',question)
    assert len(parts)==5,(n,parts)
    prompt=re.sub(r'\nFigure [12] ·[^\n]*','',parts[0])
    answer=re.split(r'\n(?:[IVX]+\s*\.|Figure \d|In the following, ELR)',answer)[0]
    options=[norm(p) for p in parts[1:]]
    f=field('Choose one answer',options[ord(key)-65],kind='choice',options=options)
    p=next(j+1 for j,t in enumerate(met) if re.search(rf'(?m)^{n}\. ',t))
    fig={54:'figure1',55:'figure2',84:'figure3',85:'figure3',86:'figure3',87:'figure4'}.get(n)
    steps=[norm(answer)]
    clarification={60:'Textbook clarification: saturation vapour pressure is an equilibrium value. Transient supersaturation can occur; the supplied wording should not be read as an absolute instantaneous ceiling.',68:'Textbook clarification: the stated numerical comparison uses SALR = 1.5 °C/1000 ft. In cold air the saturated rate generally approaches the dry rate as less water condenses; do not generalize the source’s low-temperature aside.',76:'Textbook clarification: this is an endpoint calculation under the parcel assumptions. It does not by itself establish the existence or absence of all turbulence at or above that height.',81:'Textbook clarification: drizzle conventionally has droplets smaller than 0.5 mm. Showers are identified by their character and convective origin, not a requirement that every drop exceed 5 mm.'}.get(n)
    if clarification: steps.append(clarification)
    add(f'av-met-{n:02}',f'Meteorology · Question {n}',prompt,f'exampleTest_plusExplanation-1.pdf · p{p} · Q{n}',[f],steps,next(t for lim,t in sections if n<=lim),figure(fig,'Original supplied chart; historic example, not current flight-planning information.') if fig else None)

practical=pages('Basics_of_Aviation_1_Problems_and_Solutions')
text='\n'.join(practical)
for n in range(1,14):
    prompt=re.search(rf'PROBLEM {n}\s+(.*?)\s+Solution:',text,re.S)[1]
    page=next(i+1 for i,t in enumerate(practical) if re.search(rf'PROBLEM {n}(?:\s|$)',t))
    data={
      1:([field('Stall speed',94.8683298,'kt')],[r'At unchanged configuration, density and maximum lift coefficient, \(V_s\propto\sqrt{W}\). Divide the two lift equations to cancel the common factors.',r'\(V_{s2}=100\sqrt{900/1000}=94.87\,\mathrm{kt}\). Less weight requires less lift, so the result must be below 100 kt.']),
      2:([field('Manoeuvring speed',80.070,'kt')],[r'For the same configuration and limiting load factor, \(V_{A2}=V_{A1}\sqrt{W_2/W_1}\).',r'\(96\sqrt{1600/2300}=80.07\,\mathrm{kt}\). The units cancel inside the ratio. This scaling does not make Va protection against repeated or simultaneous control inputs.']),
      3:([field('Pressure altitude',5790,'ft')],[r'The source uses 1013 hPa and 30 ft/hPa. Changing the setting from 1020 to 1013 lowers the indication.',r'\(PA=6000+(1013-1020)30=5790\,\mathrm{ft}\). Do not substitute the 27 ft/hPa convention used in some meteorology questions.']),
      4:([field('Altitude difference',540,'ft'),field('Which aircraft is higher?','Correctly set aircraft',kind='choice',options=['Correctly set aircraft','Aircraft set to 1020 hPa'])],[r'The incorrectly set altimeter reads \((1020-1002)30=540\,\mathrm{ft}\) too high.',r'At the same 3000 ft indication the wrongly set aircraft is lower, approximately 2460 ft on the correct QNH. The correctly set aircraft has 540 ft more altitude.']),
      5:([field('Indication at destination',1130,'ft')],[r'The retained setting is 21 hPa too high. It therefore overreads by \(21\times30=630\,\mathrm{ft}\).',r'Add the destination elevation, not the departure elevation: \(500+630=1130\,\mathrm{ft}\).']),
      6:([field('Choose one answer','True',kind='choice',options=['True','False'])],[r'At the same physical position, raising the subscale setting raises indicated altitude. QNH above standard therefore gives a higher indication than the standard setting.']),
      7:([field('Density altitude',7400,'ft')],[r'ISA at 5000 ft is approximately \(15-2\times5=5\,^{\circ}\mathrm C\). The deviation is \(25-5=20\,^{\circ}\mathrm C\).',r'Use the source rule \(DA=PA+120\Delta T_{ISA}\): \(5000+120\times20=7400\,\mathrm{ft}\). This is an approximation, not an exact atmosphere inversion.']),
      8:([field('True airspeed',148.8,'kt')],[r'Under ISA, pressure and density altitude coincide. The source uses a 2% increase per 1000 ft.',r'\(TAS=120(1+0.02\times12)=148.8\,\mathrm{kt}\). It is a course approximation; density-ratio calculations need not give exactly this value.']),
      9:([field('Indicated airspeed',90,'kt')],[r'First undo the TAS approximation: \(CAS=102/(1+0.02\times8)=87.93\approx88\,\mathrm{kt}\).',r'The supplied AFM graph maps approximately 88 KCAS to 90 KIAS on the FLAP UP / FLAP TO curve. IAS is not automatically equal to CAS.']),
      10:([field('Compass heading',206,'deg')],[r'Use east-positive corrections: \(MH=TH-var=210-6=204^{\circ}\).',r'\(CH=MH-dev=204-(-2)=206^{\circ}\). Inclination is a vertical-plane angle, not another heading correction.']),
      11:([field('True heading',7,'deg')],[r'Work in reverse: \(MH=CH+dev=340-3=337^{\circ}\).',r'\(TH=MH+var=337+30=367^{\circ}\). Reduce modulo 360: \(007^{\circ}\).']),
      12:([field('Maximum useful load',400,'kg')],[r'The source assumes zero variable load, so its operating-empty-mass basis equals BEM.',r'\(UL_{max}=MTOM-BEM=1050-650=400\,\mathrm{kg}\). Useful load includes usable fuel. This assumption must not be generalized to every aircraft.']),
      13:([field('Current gross mass',955,'kg'),field('Fuel load at take-off',110,'kg')],[r'Mass now equals take-off mass minus fuel consumed: \(1000-45=955\,\mathrm{kg}\).',r'With zero variable load, \(FL_{TO}=TOM-BEM-TL=1000-650-240=110\,\mathrm{kg}\). Do not subtract the burned fuel again when asked for fuel at take-off.'])
    }[n]
    if n==6: prompt=re.split(r'\s+a\.',prompt)[0]
    add(f'av-practical-{n:02}',f'Practical · Problem {n}',prompt,f'Basics_of_Aviation_1_Problems_and_Solutions.pdf · p{page} · Problem {n}',*data,'Flight calculations',figure('afm','Original AFM calibration figure. The supplied red projection is a worked visual hint and remains visible.') if n==9 else None)

def pof(n,prompt,fields,steps,lecture,page,visual=None):
    add(f'av-pof-{n:02}',f'Principles of flight · Self-assessment {n}',prompt,f'PoF_ea_{lecture}.pdf · p{page}',fields,steps,'Principles of flight',visual)
pof(1,'A satelite is orbiting around Earth with constant speed. Is acceleration equal to zero? What is the magnitude and direction of acceleration vector?',[field('Explain in your own words','Velocity changes direction. Acceleration is centripetal, a=v²/r, directed towards Earth’s centre; gravity supplies it.',kind='reflection')],[r'Constant speed fixes the length of the velocity vector, not its direction.',r'For a circular orbit, \(a=v^2/r\), directed towards the centre; it equals gravitational acceleration at that orbital radius. No radius or speed is supplied, so no numerical value can be determined.','Self-check: distinguish speed from velocity; name the direction; give the magnitude as a formula. This open response is not automatically scored.'],1,12)
pof(2,'If the beam is in equilibrium, how far is the F force from support?',[field('Lever arm',6,'m')],[r'The source diagram gives opposing moments 40 Nm and 16 Nm and force 4 N. Balance moments: \(40=16+4r\), hence \(r=6\,\mathrm m\).'],1,12,figure('beam','Given: F = 4 N; M1 = 40 Nm; M2 = 16 Nm. M1 opposes M2 and the moment of F.'))
pof(3,'An aircraft flies with 70m/s. How much power is used, if the propelles produces T force. How much work has been done during 2 sec long interval.',[field('Useful propulsive power',140000,'W'),field('Work',280000,'J')],[r'The diagram gives \(T=2000\,\mathrm N\). Useful power is \(P=TV=2000\times70=140000\,\mathrm W\).',r'\(E=Pt=280000\,\mathrm J\). This is useful propulsive power, not engine shaft power.'],1,13,figure('thrust','Given: thrust T = 2000 N, opposite drag D.'))
pof(4,'An aircraft stands on the apron. How much work has been done by the gravity?',[field('Work',0,'J')],[r'Work requires displacement: \(E=\vec F\cdot\vec s\). There is no displacement, so gravitational work is zero despite nonzero weight.'],1,13)
pof(5,'About which point does an aircraft rotate:',[field('Choose one answer','The centre of gravity',kind='choice',options=['The wings','The main undercarriage','The centre of gravity','The rudder'])],['For a freely flying aircraft, rotational motion is described about its centre of gravity. Ground contact can constrain motion differently.'],1,13)
pof(6,'What is the temperature at 2000m according to ISA?',[field('Temperature',2,'C')],[r'In the ISA troposphere, \(T=15-0.0065h\) in °C with h in metres. At 2000 m: \(15-13=2\,^{\circ}\mathrm C\).'],1,17)
pof(7,'An aircraft is flying at 1000 m pressure altitude, outside air temperature is 17°C, what is the density altitude?',[field('Density altitude',1300,'m')],[r'At PA 1000 m, ISA pressure is about 898 hPa. With \(T=290.15\,\mathrm K\), \(\rho=p/(RT)\approx1.078\,\mathrm{kg/m^3}\).','Find the ISA altitude with that density: approximately 1300 m. The source uses rounded chart data; accept 1300 m.'],1,17)
pof(8,'Airport elevation is 300m above sea level. The pressure measured at airport is 955hPa, what is the pressure altitude?',[field('Pressure altitude',500,'m')],['Pressure altitude comes from the ISA pressure–height relationship, not elevation. 955 hPa corresponds to approximately 500 m (about 497 m with precise constants).'],1,17)
pg=pages('PoF_ea_2')
for i,(page,start,key,end) in enumerate([(11,'The definition of lift is:',3,'The angle between'),(11,'The angle between',2,'At zero angle'),(11,'At zero angle',2,'When the angle'),(11,'When the angle',1,None),(12,'The incidence angle',1,None),(13,'The incidence angle',0,None)],9):
    block=pg[page-1];block=block[block.index(start):]
    if end: block=block[:block.index(end)]
    chunks=re.split(r'\n[a-d]\.\s*',block);prompt=chunks[0]
    opts=[norm(s) for s in chunks[1:4]]+[norm(chunks[4].split('\n')[0])]
    explanations={9:'Lift is the aerodynamic component perpendicular to the undisturbed relative airflow. Drag is parallel to it.',10:'Angle of attack is defined relative to the airflow; incidence is defined relative to the aircraft reference axis.',11:'The intended answer refers to the accelerated flow over much of the upper surface. Local pressure is not uniform: stagnation regions have higher pressure. Symmetry gives matching upper and lower distributions and zero net lift, not ambient pressure everywhere.',12:'In the normal pre-stall range of a positively cambered airfoil, the centre of pressure generally moves forward as angle of attack increases.',13:r'For these reference lines, \(\alpha=\theta+i-\gamma\). In level flight \(\gamma=0\), so \(\theta=4-2=2^{\circ}\).',14:r'Rearrange \(\alpha=\theta+i-\gamma\): \(\gamma=7+4.5-8.5=3^{\circ}\).'}
    pof(i,prompt,[field('Choose one answer',opts[key],kind='choice',options=opts)],[explanations[i]],2,page)
pof(15,'Aircraft performing a level flight at sea level and at 5000m above seal level. The mass is 1000kg, wing area 12𝑚2, angle of attack is constant (𝑐𝐿 = 0.3). What is the airspeed of the aircraft at sea level and at 5000m. Calculate with ISA parameters.',[field('Sea-level TAS',66.7,'m/s'),field('TAS at 5000 m (standard ISA)',86.05,'m/s')],[r'Use \(V=\sqrt{2mg/(\rho S C_L)}\). At sea level, \(\rho=1.225\), giving 66.7 m/s.','Source discrepancy: the slide uses 0.709 kg/m³ at 5000 m and reports 87.8 m/s. Standard ISA gives approximately 0.736 kg/m³ and 86.05 m/s. Both documented routes are accepted; the textbook uses standard ISA.'],3,10)
questions[-1]['fields'][1]['expected']='86.05|87.8';questions[-1]['fields'][1]['kind']='numeric-alternatives'
questions[-8]['fields'][0]['expected']='500|497';questions[-8]['fields'][0]['kind']='numeric-alternatives'
intro=pages('20261006')
for n,prompt,value,unit,steps,page in [
 (1,'If the limiting deviation for your aircraft at an airfield 5000’ AMSL is ISA + 10, what is the maximum temp at which you can operate?',15,'C',[r'Use the source rounded ISA lapse rate 2 °C/1000 ft: \(15-2\times5=5\,^{\circ}\mathrm C\). Add 10 to obtain 15 °C. With 1.98 °C/1000 ft the result is 15.1 °C.'],11),
 (2,'If the deviation at 3,500 ft is ISA + 12, what is the ambient temperature?',20,'C',[r'ISA is \(15-2\times3.5=8\,^{\circ}\mathrm C\). Actual temperature is \(8+12=20\,^{\circ}\mathrm C\).'],11),
 (3,'ELEV = 1000’, QFE=980hpa, QNH=?',1017.04,'hPa',[r'The prompt omits a lapse convention. Using 27 ft/hPa: \(QNH=980+1000/27=1017.04\,\mathrm{hPa}\). Using 30 ft/hPa gives 1013.33 hPa; both approximations are accepted.'],13),
 (4,'ELEV=2100’, QNH=1005hPa, QFE=?',927.22,'hPa',[r'QFE is below QNH at positive elevation: \(1005-2100/27=927.22\,\mathrm{hPa}\). Using 30 ft/hPa gives 935 hPa; both approximations are accepted.'],13)]:
    add(f'av-intro-{n:02}',f'Meteorology lecture · Example {n}',prompt,f'20261006.pdf · p{page}',[field('Result',value,unit)],steps,'Lecture calculations')
    if n in [1,3,4]: questions[-1]['fields'][0].update(kind='numeric-alternatives',expected={1:'15|15.1',3:'1017.04|1013.33',4:'927.22|935'}[n])

assert len(questions)==120
papers=[]
for prefix,title in [('met','Meteorology · all 88 original questions'),('practical','Aviation · all 13 practical problems'),('pof','Principles of flight · 15 self-assessments'),('intro','Meteorology lecture · 4 calculations')]:
    papers.append(dict(id='aviation-'+prefix,title=title,description='Original source set. Study scoring only; no official exam duration or pass mark is implied.',exerciseIds=[q['id'] for q in questions if q['id'].startswith('av-'+prefix+'-')]))
target=ROOT/'src/main/resources/study/aviation-v1.json'
old=json.loads(target.read_text(encoding='utf8')) if target.exists() else {}
bank=dict(id='basics-of-aviation-and-meteorology',title='Basics of Aviation & Meteorology',version='aviation-2026-12-v1',lessons=[],exercises=questions,papers=papers,modules=old.get('modules',[]))
target.write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
manifest={q['id']:hashlib.sha256(json.dumps([q['prompt'],[f['options'] for f in q['fields']]],ensure_ascii=False,separators=(',',':')).encode()).hexdigest() for q in questions}
(ROOT/'src/test/resources').mkdir(exist_ok=True)
(ROOT/'src/test/resources/aviation-source-fidelity.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf8')
assets=ROOT/'src/main/resources/study/figures';assets.mkdir(parents=True,exist_ok=True)
for i,img in enumerate(PdfReader(args.sources/'exampleTest_plusExplanation-1.pdf').pages[12].images): img.image.save(assets/f'figure{i+1}.png')
PdfReader(args.sources/'Basics_of_Aviation_1_Problems_and_Solutions.pdf').pages[7].images[0].image.save(assets/'afm.png')
print(f'Imported {len(questions)} source exercises, {len(papers)} papers, 5 figures.')
