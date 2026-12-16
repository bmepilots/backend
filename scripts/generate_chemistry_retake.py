"""Reproducible bilingual retake bank. No attachment binaries or private data.

Observed questions are normalized transcriptions, not claims of an official key.
See docs/STUDY_CHEMISTRY_RETAKE.md for evidence, ambiguities and the blueprint.
"""
import json
from pathlib import Path
from chemistry_retake_calculations import extend
from chemistry_retake_solutions import explain

OUT = Path(__file__).resolve().parents[1] / 'src/main/resources/study/chemistry-retake-v1.json'
exercises = []
papers = []


def question(group, number, topic, topic_hu, source, prompt, prompt_hu,
             options, options_hu, key, explanation, explanation_hu):
    options = options.split('|')
    options_hu = options_hu.split('|')
    assert len(options) == len(options_hu) == 4
    assert max(map(len, options)) <= 256
    origin = 'observed' if group in 'ABC' else 'original'
    id = f'chem-retake-{group.lower()}-{number}'
    exercises.append(dict(id=id, title=f'{group}{number} · {topic}', topic=topic,
        difficulty='Developing', prompt=prompt, hint='Identify the relevant principle before comparing the four alternatives.',
        circuit=None, constants={}, visual=None,
        source=dict(origin=origin, reference=f'Variant {group}, Q{number}; {source}' if origin == 'observed' else source),
        fields=[dict(id='choice', label='Choose one answer', kind='choice', unit='', options=options,
                     expected=options[key], explanation=explanation, points=2)],
        steps=[explanation],
        hu=dict(title=f'{group}{number} · {topic_hu}', topic=topic_hu, prompt=prompt_hu,
                hint='Először azonosítsd az alkalmazandó elvet, majd hasonlítsd össze a négy választ.',
                fields=[dict(id='choice', label='Válassz egy választ', options=options_hu, explanation=explanation_hu)],
                steps=[explanation_hu])))
    return id


def q(group, number, topic, topic_hu, source, en, hu, opts, opts_hu, key, why, why_hu):
    return question(group, number, topic, topic_hu, source, en, hu, opts, opts_hu, 'ABCD'.index(key), why, why_hu)


# A: photographed theory. Keep the intended course answer and flag simplifications.
q('A',1,'Materials','Anyagszerkezet','L2 p4',
  "Which bonding type is directly responsible for metals' good electrical conductivity and formability?",
  'Mely kötéstípus felelős közvetlenül a fémek jó elektromos vezetőképességéért és alakíthatóságáért?',
  'Covalent bonding|Metallic bonding|Secondary (van der Waals) bonding|Ionic bonding',
  'Kovalens kötés|Fémes kötés|Másodlagos (van der Waals) kötés|Ionos kötés','B',
  'Delocalized electrons carry charge; non-directional metallic bonding permits deformation without immediately breaking all bonds.',
  'A delokalizált elektronok töltést szállítanak; a nem irányított fémes kötés lehetővé teszi az alakváltozást.')
q('A',2,'Motor fuels','Motorhajtóanyagok','L6: Octane number',
  'Octane number is a measure of gasoline’s:', 'A benzin oktánszáma a következőt jellemzi:',
  'Energy content|Density|Viscosity|Resistance to knocking',
  'Energiatartalom|Sűrűség|Viszkozitás|Kopogással szembeni ellenállás','D',
  'Octane measures knock resistance in spark-ignition engines, not heating value. Cetane instead describes diesel ignition quality.',
  'Az oktánszám a szikragyújtású motorban a kopogásállóságot méri, nem a fűtőértéket. A cetánszám a dízel gyulladási hajlamát jellemzi.')
q('A',3,'Nuclear technology','Nukleáris technológia','L11 p5',
  'What is the half-life of an isotope?', 'Mit jelent egy izotóp felezési ideje?',
  'The time during which the number of radioactive nuclei decreases to half|The time required to fully shield gamma radiation|The total time a reactor can operate|The time it takes for a nucleus to halve its mass',
  'Az idő, amely alatt a radioaktív atommagok száma a felére csökken|A gamma-sugárzás teljes árnyékolásához szükséges idő|A reaktor teljes üzemideje|Az idő, amely alatt egy atommag tömege megfeleződik','A',
  'Half-life describes an ensemble of nuclei. Activity also halves because it is proportional to the number of undecayed nuclei.',
  'A felezési idő sok atommag statisztikus tulajdonsága. Az aktivitás is feleződik, mert arányos az el nem bomlott atommagok számával.')
q('A',4,'Combustion','Égés','L5 p6',
  'What are the characteristic products of complete combustion?', 'Melyek a teljes égés jellemző termékei?',
  'CO₂ and H₂O|SO₂ and NOx|N₂ and O₂|CO and soot','CO₂ és H₂O|SO₂ és NOx|N₂ és O₂|CO és korom','A',
  'The intended fuel is a hydrocarbon: complete oxidation gives CO₂ and H₂O. Other fuel elements can yield additional products; this is not universal for every substance.',
  'A feladat szénhidrogén-tüzelőanyagot feltételez: teljes oxidációjakor CO₂ és H₂O keletkezik. Más elemek további termékeket adhatnak.')
q('A',5,'Combustion','Égés','L5: HHV and LHV',
  'In the Higher Heating Value (HHV), in what state is the water produced by combustion counted?',
  'Az égéshő (HHV) meghatározásakor milyen állapotúnak tekintjük az égéskor keletkező vizet?',
  'Solid (ice)|Vapor|Liquid|Supercritical fluid','Szilárd (jég)|Gőz|Folyadék|Szuperkritikus fluidum','C',
  'HHV includes the heat recovered by condensing water. LHV leaves product water as vapor and excludes this latent heat.',
  'A HHV tartalmazza a vízgőz kondenzációjával visszanyerhető hőt. Az LHV gőzállapotú termékvízzel számol, ezt a hőt nem tartalmazza.')
q('A',6,'Coal','Széntechnológia','L10 p6',
  'Which four parameters does proximate analysis of coal determine?', 'Melyik négy jellemzőt határozza meg a szén technikai (proximate) elemzése?',
  'Moisture, volatile matter, ash and fixed carbon|Calorific value, pressure, temperature and volume|Carbon, hydrogen, nitrogen and sulfur|Density, viscosity, pH and color',
  'Nedvesség, illóanyag, hamu és kötött szén|Fűtőérték, nyomás, hőmérséklet és térfogat|Szén, hidrogén, nitrogén és kén|Sűrűség, viszkozitás, pH és szín','A',
  'Proximate analysis gives operational fractions; ultimate analysis gives elemental mass fractions. These are different classifications.',
  'A technikai elemzés technológiai frakciókat, az elemanalízis elemek tömegarányát adja meg. A két felsorolás nem felcserélhető.')
q('A',7,'Coal','Széntechnológia','L10 p3 (course terminology)',
  'What is the typical rank sequence of coal, from lowest to highest rank?', 'Mi a szén rangsora a legalacsonyabbtól a legmagasabbig a diasor felsorolása szerint?',
  'Peat, lignite, brown coal, bituminous coal, anthracite|Bituminous coal, anthracite, peat, lignite, brown coal|Lignite, peat, anthracite, brown coal, bituminous coal|Anthracite, bituminous coal, brown coal, lignite, peat',
  'Tőzeg, lignit, barnakőszén, feketekőszén, antracit|Feketekőszén, antracit, tőzeg, lignit, barnakőszén|Lignit, tőzeg, antracit, barnakőszén, feketekőszén|Antracit, feketekőszén, barnakőszén, lignit, tőzeg','A',
  'This is the sequence explicitly used on slide 3. Terminology caveat: lignite and brown coal are often synonyms, rather than distinct universal ranks; peat is a precursor.',
  'A 3. dia ezt a sorrendet használja. Terminológiai megjegyzés: az angol lignite és brown coal gyakran szinonima, nem két univerzálisan külön rang; a tőzeg előanyag.')
q('A',8,'Thermodynamics','Termodinamika','L3 p9',
  'Combining the second law with the Carnot limit, why can a real heat engine never reach 100% efficiency?',
  'A második főtétel és a Carnot-határ alapján miért nem lehet egy valós hőerőgép hatásfoka 100%?',
  'Catalysts always lower engine efficiency|Internal energy is not a state function|The zeroth law forbids complete heat-to-work conversion|Some heat must be rejected to a lower-temperature reservoir',
  'A katalizátorok mindig csökkentik a hatásfokot|A belső energia nem állapotfüggvény|A nulladik főtétel tiltja a teljes átalakítást|Hőt kell leadni egy alacsonyabb hőmérsékletű hőtartálynak','D',
  'A cyclic heat engine operating between finite positive absolute temperatures has a Carnot bound below one; irreversibility reduces real efficiency further.',
  'Véges, pozitív abszolút hőmérsékletek között a körfolyamat Carnot-határa egynél kisebb; az irreverzibilitás tovább csökkenti a valós hatásfokot.')
q('A',9,'Kinetics','Reakciókinetika','L4 p4',
  'A partial order greater than 1 for a reactant can be particularly hazardous in practice. Why?',
  'Miért jelenthet gyakorlati veszélyt, ha egy reaktáns részrendje egynél nagyobb?',
  'An excess can sharply increase rate and contribute to runaway or explosion|The rate is independent of its concentration|The rate decreases as concentration increases|The reaction is zero-order overall',
  'A többlete erősen növelheti a sebességet, ami megfutáshoz vagy robbanáshoz járulhat hozzá|A sebesség független a koncentrációjától|Növekvő koncentrációnál csökken a sebesség|A reakció összrendje nulla','A',
  'For rate proportional to concentration raised to n > 1, concentration changes are amplified. Runaway also requires adverse heat generation/removal conditions; order alone does not prove an explosion.',
  'Ha a sebesség a koncentráció n > 1 hatványával arányos, a koncentrációváltozás felerősödik. A megfutás a hőtermeléstől és hőelvonástól is függ; a rend önmagában nem bizonyít robbanást.')
q('A',10,'Water','Víztechnológia','L7 p17',
  'A water sample contains calcium bicarbonate but no sulfates or chlorides. What happens to its hardness when boiled?',
  'A víz kalcium-hidrogén-karbonátot tartalmaz, de szulfátot és kloridot nem. Mi történik a keménységével forraláskor?',
  'All hardness is removed because it is entirely temporary (carbonate) hardness|Hardness increases because boiling concentrates dissolved salts|None is removed because bicarbonates are heat-stable|Only half is removed due to carbonate formation',
  'Az összes eltűnik, mert kizárólag változó (karbonát-) keménység|Nő, mert a forralás koncentrálja az oldott sókat|Semennyi nem távozik, mert a hidrogén-karbonát hőstabil|Pontosan a fele távozik a karbonátképződés miatt','A',
  'A is the intended idealized classification answer: bicarbonate hardness is temporary. Slide 17 more carefully says boiling can reduce part of it; real removal need not be quantitative.',
  'A az elvárt, idealizált besorolási válasz: ez változó keménység. A 17. dia pontosabban részleges csökkentést ír; valós körülmények között a teljes eltávolítás nem garantált.')
q('A',11,'Electrochemistry','Elektrokémia','L8: galvanic cells',
  'Zinc has a more negative standard electrode potential than copper. In a zinc–copper galvanic cell, what happens?',
  'A cink standard elektródpotenciálja negatívabb a rézénél. Mi történik a cink–réz galvánelemben?',
  'Zinc is reduced and copper is oxidized|No reaction occurs because both are metals|Zinc is oxidized and copper ions are reduced|Both metals are oxidized simultaneously',
  'A cink redukálódik, a réz oxidálódik|Nincs reakció, mert mindkettő fém|A cink oxidálódik, a rézionok redukálódnak|Mindkét fém egyszerre oxidálódik','C',
  'The less noble zinc supplies electrons at the anode; copper ions accept them at the cathode. Oxidation and reduction must be coupled.',
  'A kevésbé nemes cink elektronokat ad le az anódon; a rézionok a katódon felveszik őket. Az oxidáció és redukció összekapcsolt folyamat.')
q('A',12,'Corrosion','Korrózió','L9: galvanic corrosion',
  'A copper water pipe is connected directly to an old steel pipe with a metal fitting in a damp crawl space. What is the most likely outcome?',
  'Egy nedves helyen új rézcsövet fém szerelvénnyel közvetlenül régi acélcsőhöz kapcsolnak. Mi a legvalószínűbb következmény?',
  'Copper corrodes rapidly because it contacts a conductor|Steel becomes passivated and stops corroding entirely|Steel becomes the anode and corrodes faster because it is less noble|Neither is affected: galvanic effects require two alloys of the same metal',
  'A réz gyorsan korrodál, mert vezetővel érintkezik|Az acél passziválódik és teljesen megszűnik a korróziója|Az acél anóddá válik és gyorsabban korrodál, mert kevésbé nemes|Nincs hatás: galvánkorrózióhoz ugyanazon fém két ötvözete kell','C',
  'Electrical contact plus an electrolyte enables galvanic corrosion. Steel is the less noble member of this pair and is preferentially attacked.',
  'Elektromos kapcsolat és elektrolit jelenlétében galvánkorrózió indulhat. Ebben a párban az acél kevésbé nemes, ezért elsősorban az oldódik.')
q('A',13,'Corrosion','Korrózió','L9 p16; passivation',
  'A stainless steel tank in a chloride-rich marine environment looks intact but suddenly leaks. Combining passivation and pitting, what most likely happened?',
  'Egy rozsdamentes tartály kloridos tengeri környezetben épnek tűnik, majd kilyukad. A passziváció és lyukkorrózió alapján mi történt?',
  'The passive layer became thicker and cracked the underlying metal|Chloride locally broke down the oxide film, allowing a deep narrow pit|Uniform corrosion was simply invisible to the naked eye|Chromium evaporated and caused unnoticed uniform thinning',
  'A passzív réteg megvastagodott és megrepesztette a fémet|A klorid helyileg megbontotta az oxidréteget, mély keskeny lyuk keletkezett|Az egyenletes korrózió szabad szemmel láthatatlan volt|A króm elpárolgott és egyenletes elvékonyodást okozott','B',
  'Pitting is localized breakdown of protection. A small affected area can penetrate deeply while most of the surface remains passive.',
  'A lyukkorrózió a védelem helyi megszűnése. Kis felületen mély károsodás alakulhat ki, miközben a felület nagy része passzív marad.')

# B: user-supplied solution document; keys independently checked against lectures.
q('B',1,'Combustion','Égés','L5: flash point',
  'What is the flash point of a combustible liquid?', 'Mi egy éghető folyadék lobbanáspontja?',
  'Its boiling point|Its freezing temperature|The lowest temperature at which enough vapor is released to ignite briefly with an ignition source|The temperature at which it spontaneously combusts without an ignition source',
  'A forráspontja|A fagyáspontja|A legalacsonyabb hőmérséklet, ahol elegendő gőz képződik külső gyújtóforrással történő rövid fellobbanáshoz|Az a hőmérséklet, ahol külső gyújtás nélkül öngyullad','C',
  'Flash point requires an external ignition source and does not guarantee sustained burning. Autoignition is a separate property.',
  'A lobbanáspont külső gyújtóforrást feltételez, és nem garantál tartós égést. Az öngyulladási hőmérséklet más jellemző.')
q('B',2,'Coal','Széntechnológia','L10 p12',
  'What is coal gasification?', 'Mi a szén elgázosítása?',
  'Complete combustion of coal with excess air|Mechanical crushing and screening|Partial oxidation of coal and its reaction with steam|Dissolution of coal in organic solvents',
  'Szén teljes elégetése légfelesleggel|Mechanikai aprítás és szitálás|Szén részleges oxidációja és reakciója vízgőzzel|Szén feloldása szerves oldószerekben','C',
  'Gasification deliberately produces combustible CO/H₂-rich gas. Complete combustion instead mainly yields fully oxidized products.',
  'Az elgázosítás célja éghető, CO/H₂-dús gáz előállítása. Teljes égéskor ehelyett főleg teljesen oxidált termékek keletkeznek.')
q('B',3,'Nuclear technology','Nukleáris technológia','L11 p10',
  'Which is a common fuel material in power reactors?', 'Melyik gyakori üzemanyag az energiatermelő atomreaktorokban?',
  'Liquid sodium|Pure graphite|Heavy water|Uranium dioxide','Folyékony nátrium|Tiszta grafit|Nehézvíz|Urán-dioxid','D',
  'UO₂ fuel pellets contain the fissile material. Sodium, graphite and heavy water can instead have coolant or moderator roles in particular reactor types.',
  'Az UO₂-pasztillák hordozzák a hasadóanyagot. A nátrium, grafit és nehézvíz egyes reaktortípusokban hűtőközeg vagy moderátor lehet.')
q('B',4,'Materials','Anyagszerkezet','L2 p10',
  'Which carbon content characterizes cast iron in the introductory course classification?',
  'Mely széntartalom jellemzi az öntöttvasat a bevezető tananyagbeli felosztásban?',
  'wt(C) > 2%|wt(C) = 9%|wt(C) = 1%|wt(C) < 0.22%',
  'wt(C) > 2%|wt(C) = 9%|wt(C) = 1%|wt(C) < 0,22%','A',
  'The slide uses the approximate 2 mass-% boundary. The alternatives confuse cast iron with steel or give an unrealistic defining value.',
  'A dia közelítőleg 2 tömeg%-os határt használ. A többi válasz acéllal keveri össze az öntöttvasat vagy nem megfelelő meghatározó értéket ad.')
q('B',5,'Materials','Anyagszerkezet','L2: polymers and plastics',
  'What is the distinction between a plastic and a polymer?', 'Mi a különbség a műanyag és a polimer között?',
  'Plastic is always amorphous and polymer always crystalline|They are exact synonyms|Plastic includes additives or fillers in addition to the polymer|Plastic necessarily has a lower molar mass',
  'A műanyag mindig amorf, a polimer mindig kristályos|Pontosan ugyanazt jelentik|A műanyag a polimer mellett adalékokat vagy töltőanyagot is tartalmaz|A műanyagnak szükségszerűen kisebb a moláris tömege','C',
  'Polymer names the macromolecular substance; an engineering plastic is a formulated material with additives. Crystallinity is not the defining distinction.',
  'A polimer a makromolekulás anyagot jelöli; a műanyag adalékokkal kialakított műszaki anyag. Nem a kristályosság adja a fogalmi különbséget.')
q('B',6,'Motor fuels','Motorhajtóanyagok','L6 p18',
  'What does the cetane number of diesel fuel characterize?', 'Mit jellemez a dízelüzemanyag cetánszáma?',
  'Viscosity|Ignition quality|Sulfur content|Energy content','Viszkozitás|Gyulladási hajlam|Kéntartalom|Energiatartalom','B',
  'Cetane is associated with ignition quality and delay in compression ignition. It is not a direct measure of viscosity or calorific value.',
  'A cetánszám a kompressziógyújtás gyulladási hajlamához és késedelméhez kapcsolódik. Nem közvetlen viszkozitás- vagy fűtőértékmérő.')
q('B',7,'Lubricants','Kenőanyagok','L6: lubricant functions',
  'Which is NOT a main lubricant function?', 'Melyik NEM a kenőanyag fő feladata?',
  'Removing contaminants and corrosion protection|Cooling and heat removal|Wear mitigation|Maintaining EGR functionality',
  'Szennyezők eltávolítása és korrózióvédelem|Hűtés és hőelvezetés|Kopás csökkentése|Az EGR működésének fenntartása','D',
  'Lubricants reduce friction/wear, transport heat and help protect/clean surfaces. Exhaust-gas recirculation is a separate engine system.',
  'A kenőanyag csökkenti a súrlódást és kopást, hőt szállít, védi és tisztítja a felületeket. A kipufogógáz-visszavezetés külön motorrendszer.')
q('B',8,'Thermodynamics','Termodinamika','L3 p17',
  'From ΔG = ΔH − TΔS, when can an endothermic reaction (ΔH > 0) be thermodynamically favorable?',
  'A ΔG = ΔH − TΔS alapján mikor lehet egy endoterm (ΔH > 0) reakció termodinamikailag kedvező?',
  'It can never have negative ΔG|When ΔS is sufficiently positive and T is high enough that TΔS > ΔH|When ΔS is negative at high temperature|Only if entropy does not change',
  'Soha nem lehet negatív a ΔG|Ha ΔS pozitív és T elég nagy ahhoz, hogy TΔS > ΔH legyen|Ha ΔS negatív magas hőmérsékleten|Csak ha nincs entrópiaváltozás','B',
  'At constant T and p, a negative Gibbs change favors the forward direction. Positive entropy can outweigh positive enthalpy; use consistent units and kelvin.',
  'Állandó T és p mellett negatív Gibbs-változás kedvez az előrehaladásnak. A pozitív entrópiatag felülmúlhatja a pozitív entalpiát; egységes egységek és kelvin kell.')
q('B',9,'Kinetics','Reakciókinetika','L4 p11',
  'Why may the observed reaction rate fail to increase with temperature as a simple Arrhenius rule of thumb suggests?',
  'Miért nem nőhet mindig a megfigyelt reakciósebesség a hőmérséklettel az egyszerű Arrhenius-ökölszabály szerint?',
  'Side reactions|Positive reaction rates|Negative reaction rates|Latent heat',
  'Mellékreakciók|Pozitív reakciósebességek|Negatív reakciósebességek|Látens hő','A',
  'Slide 11 explicitly lists side reactions among practical complications. For a fixed elementary mechanism with positive activation energy, Arrhenius k still rises with T; observed net rates can behave differently.',
  'A 11. dia kifejezetten felsorolja a mellékreakciókat. Rögzített elemi mechanizmus és pozitív aktiválási energia mellett az Arrhenius-féle k továbbra is nő T-vel; a megfigyelt nettó sebesség eltérhet.')
q('B',10,'Batteries','Akkumulátorok','L8 p27',
  'How do series and parallel connections affect matched cells of the same chemistry?',
  'Hogyan hat a soros és párhuzamos kapcsolás azonos kémiájú, összeválogatott cellákra?',
  'Series raises capacity; parallel raises voltage|Series raises voltage; parallel raises capacity and current-delivery capability|Neither changes voltage or capacity|Both increase voltage identically',
  'Soros: kapacitásnövekedés; párhuzamos: feszültségnövekedés|Soros: feszültségnövekedés; párhuzamos: kapacitás és áramleadás növekedése|Egyik sem változtat a feszültségen és kapacitáson|Mindkettő ugyanúgy növeli a feszültséget','B',
  'Series cell voltages add while the same current passes through each cell. Parallel branches share voltage and their Ah capacities add for matched cells.',
  'Soros kapcsolásban a feszültségek összeadódnak, az áram közös. Párhuzamosan közös a feszültség, összeválogatott cellák Ah-kapacitása összeadódik.')
q('B',11,'Corrosion','Korrózió','L9 p15',
  'A deposit covers part of a tank surface in otherwise aerated water. Where is differential-aeration corrosion preferentially expected?',
  'Egy tartály felületének egy részét lerakódás fedi, a többi levegőzött vízzel érintkezik. Hol várható az eltérő oxigénellátás miatti korrózió?',
  'Nowhere: deposits always protect|On the well-aerated region because oxygen makes it anodic|At exactly the same rate everywhere|Under the oxygen-poor deposit, which becomes anodic',
  'Sehol: a lerakódás mindig véd|A jól levegőzött részen, mert az oxigén anóddá teszi|Mindenhol pontosan azonos sebességgel|Az oxigénszegény lerakódás alatt, amely anóddá válik','D',
  'In the course model the oxygen-poor patch is anodic and dissolves; the aerated region supports the cathodic oxygen reduction reaction.',
  'A tananyag modelljében az oxigénszegény rész anód és oldódik; a jól levegőzött rész a katódos oxigénredukció helye.')
q('B',12,'Water','Víztechnológia','L7 p28',
  'Why must lime dosing for decarbonization account for free CO₂ as well as carbonate hardness?',
  'Miért kell a meszes dekarbonizálás adagolásakor a karbonátkeménységen kívül a szabad CO₂-vel is számolni?',
  'Neutralizing CO₂ also consumes lime|CO₂ directly creates extra Ca/Mg hardness|CO₂ reacts with sodium ions from a resin|CO₂ has no chemical role and only changes units',
  'A CO₂ semlegesítése is meszet fogyaszt|A CO₂ közvetlenül új Ca/Mg-keménységet hoz létre|A CO₂ a gyantából származó nátriumionnal reagál|A CO₂ csak mértékegységet módosít, kémiai szerepe nincs','A',
  'Free carbon dioxide consumes reagent separately from bicarbonate-hardness removal. Omitting it underestimates lime demand.',
  'A szabad szén-dioxid a hidrogén-karbonát-keménység eltávolításán felül külön reagenst fogyaszt. Elhagyása alábecsüli a mészigényt.')
q('B',13,'Water','Víztechnológia','L7: hardness',
  'Of Ca(HCO₃)₂, MgSO₄ and NaCl, which does NOT contribute to hardness and why?',
  'A Ca(HCO₃)₂, MgSO₄ és NaCl közül melyik NEM okoz vízkeménységet, és miért?',
  'MgSO₄: sulfate cannot bind calcium|All three contribute equally|NaCl: sodium and chloride are not Ca/Mg hardness ions|Ca(HCO₃)₂: it turns entirely into gases before measurement',
  'MgSO₄: a szulfát nem tud kalciumot kötni|Mindhárom azonos mértékben okoz|NaCl: a nátrium és klorid nem Ca/Mg-keménységion|Ca(HCO₃)₂: mérés előtt teljesen gázzá alakul','C',
  'Hardness is primarily associated with dissolved Ca²⁺ and Mg²⁺. Sodium chloride raises salinity but not this Ca/Mg hardness.',
  'A keménységet főként az oldott Ca²⁺ és Mg²⁺ okozza. A nátrium-klorid a sótartalmat növeli, de ezt a Ca/Mg-keménységet nem.')

# C: normalized transcription. The photograph clips some line endings.
q('C',1,'Materials','Anyagszerkezet','L2 p5',
  'Which is a classic example of an amorphous material?', 'Melyik az amorf anyag klasszikus példája?',
  'Al₂O₃|Aluminium (Al)|Iron (Fe)|Glass','Al₂O₃|Alumínium (Al)|Vas (Fe)|Üveg','D',
  'Glass lacks long-range crystalline order. The slide contrasts it with crystalline Fe, Al and Al₂O₃.',
  'Az üvegnek nincs hosszú távú kristályos rendezettsége. A dia a kristályos Fe, Al és Al₂O₃ példáival állítja szembe.')
q('C',2,'Combustion','Égés','L5: fuel classification',
  'Which is an example of a gaseous fuel?', 'Melyik gáznemű tüzelőanyag?',
  'Kerosene|Fuel oil|Coke|Methane','Kerozin|Fűtőolaj|Koksz|Metán','D',
  'At ordinary ambient conditions methane is gaseous, kerosene and fuel oil are liquid, and coke is solid.',
  'Szokásos környezeti körülmények között a metán gáz, a kerozin és fűtőolaj folyadék, a koksz szilárd.')
q('C',3,'Motor fuels','Motorhajtóanyagok','L6 p16',
  'Why are existent gum and potential gum measured differently?', 'Miért mérik eltérően a meglévő és a potenciális gyantatartalmat?',
  'Both only matter for diesel fuel|Existent gum is for aviation fuel and potential gum for road gasoline|They measure the same property with the same test|Existent gum measures current non-evaporable residue; potential gum tests how olefins may polymerize under oxygen pressure over time',
  'Mindkettő csak dízelhez fontos|A meglévő csak repülőüzemanyaghoz, a potenciális csak közúti benzinhez kell|Ugyanazt mérik ugyanazzal a teszttel|A meglévő a jelenlegi nem illó maradék; a potenciális az olefinek időbeli polimerizációs hajlamát vizsgálja oxigénnyomás alatt','D',
  'One test measures what is already present; the accelerated oxidation test probes storage-related formation. Current residue and future tendency are different quantities.',
  'Az egyik a már jelenlévő anyagot méri, a gyorsított oxidációs vizsgálat a tárolás alatti képződést jelzi. A jelenlegi maradék és a képződési hajlam különböző.')
q('C',4,'Coal','Széntechnológia','L10 p7',
  'Which elements does ultimate analysis give the mass fraction of?', 'Mely elemek tömegarányát adja meg a szén elemanalízise?',
  'Iron, calcium, silicon and aluminium|Carbon, hydrogen, nitrogen, sulfur and oxygen|Moisture, volatile matter, ash and fixed carbon|Potassium, sodium, magnesium and chlorine',
  'Vas, kalcium, szilícium és alumínium|Szén, hidrogén, nitrogén, kén és oxigén|Nedvesség, illóanyag, hamu és kötött szén|Kálium, nátrium, magnézium és klór','B',
  'Ultimate analysis describes elemental composition. The moisture/volatile/ash/fixed-carbon list belongs to proximate analysis.',
  'Az elemanalízis az elemi összetételt adja meg. A nedvesség/illóanyag/hamu/kötött szén felsorolás a technikai elemzéshez tartozik.')
q('C',5,'Combustion','Égés','L5 p6; L10 p7',
  'What are the main products of complete combustion of coal?', 'Melyek a szén teljes égésének fő termékei?',
  'Methane and hydrogen|Sulfur dioxide and nitrogen|Carbon monoxide and soot|Carbon dioxide and water vapor',
  'Metán és hidrogén|Kén-dioxid és nitrogén|Szén-monoxid és korom|Szén-dioxid és vízgőz','D',
  'The intended answer concerns the carbon and hydrogen in coal. Sulfur may also form SO₂ and mineral matter leaves ash; CO and soot indicate incomplete combustion.',
  'Az elvárt válasz a szén és hidrogén oxidációjára vonatkozik. A kénből SO₂ is képződhet, az ásványi anyag hamut hagy; CO és korom tökéletlen égésre utal.')
q('C',6,'Nuclear technology','Nukleáris technológia','L11: isotopes',
  'What is the definition of isotopes?', 'Mik az izotópok?',
  'Nuclei with the same number of neutrons and protons|Any two nuclei of different elements|Nuclei with the same mass number but different atomic numbers|Nuclei with the same atomic number but different neutron numbers',
  'Azonos neutron- és protonszámú atommagok|Bármely két különböző elem atommagjai|Azonos tömegszámú, eltérő rendszámú atommagok|Azonos rendszámú, eltérő neutronszámú atommagok','D',
  'Atomic number fixes the element (proton count). Changing neutron count gives another isotope; equal mass number alone describes isobars.',
  'A rendszám a protonszámot és az elemet rögzíti. Eltérő neutronszám más izotópot ad; azonos tömegszám önmagában izobárokat jelent.')
q('C',7,'Nuclear technology','Nukleáris technológia','L11: nuclear fission',
  'Which isotope is an important fissile material?', 'Melyik fontos hasadóképes izotóp?',
  'Uranium-235|Carbon-15|Hydrogen-1|Uranium-238','Urán-235|Szén-15|Hidrogén-1|Urán-238','A',
  'U-235 is fissile with thermal neutrons. U-238 is primarily fertile: it can breed fissile material, which is not the same classification.',
  'Az U-235 termikus neutronokkal hasítható. Az U-238 főként tenyészanyag: belőle hasadóanyag állítható elő, ami nem ugyanaz a kategória.')
q('C',8,'Thermodynamics','Termodinamika','L3: four laws',
  'Why are the zeroth, first, second and third laws distinct rather than one unified statement?',
  'Miért különálló a termodinamika nulladik, első, második és harmadik főtétele?',
  'They address different aspects: thermal equilibrium, energy conservation, process direction and the low-temperature entropy reference|The zeroth law was added to replace the third|They are historically numbered versions of the same physical statement|Only the first law is used in engineering',
  'Más kérdéseket írnak le: termikus egyensúly, energiamegmaradás, folyamatirány és alacsony hőmérsékleti entrópiareferencia|A nulladik a harmadik helyettesítésére született|Ugyanazon állítás történetileg számozott változatai|A mérnöki gyakorlat csak az elsőt használja','A',
  'The laws have complementary roles. The third law concerns the limiting entropy of a perfect crystal at absolute zero; the photograph’s clipped wording has been normalized.',
  'A főtételek kiegészítik egymást. A harmadik a tökéletes kristály abszolút nulla közelében vett entrópiájáról szól; a fotó levágott mondatvége tartalmilag kiegészítve szerepel.')
q('C',9,'Kinetics','Reakciókinetika','L4 p10',
  'To speed up slow solid-fuel combustion, which intervention is most directly supported by reaction-rate principles?',
  'Melyik beavatkozás gyorsítja legközvetlenebbül a lassú szilárd tüzelőanyag-égést a reakciókinetika alapján?',
  'Switch to a liquid-phase reaction at the same concentration|Grind or powder the fuel to increase surface area|Lower the temperature|Increase the fuel lump size',
  'Áttérés folyadékfázisú reakcióra azonos koncentráción|Aprítás vagy porítás a felület növelésére|A hőmérséklet csökkentése|A tüzelőanyag-darabok növelése','B',
  'Solid reactions occur at interfaces. Increasing exposed area increases available reaction sites, assuming oxygen supply and other conditions are comparable.',
  'A szilárd anyag reakciója a határfelületen zajlik. Nagyobb hozzáférhető felület több reakcióhelyet ad, összehasonlítható oxigénellátás mellett.')
q('C',10,'Water','Víztechnológia','L7 p21',
  'Why can reverse-osmosis retentate require chemical-waste handling rather than being treated as ordinary water?',
  'Miért igényelhet a fordított ozmózis retentátuma vegyi hulladékként történő kezelést a szokásos vízelvezetés helyett?',
  'It evaporates automatically and needs no handling|It concentrates dissolved substances and requires suitable handling or disposal|It contains no dissolved substances and therefore dissolves anything|It is ordinary water that can always be discharged untreated',
  'Magától elpárolog, nem kell kezelni|Koncentrálja az oldott anyagokat, ezért megfelelő kezelés vagy elhelyezés szükséges|Nincs benne oldott anyag, ezért mindent felold|Mindig kezelés nélkül elvezethető közönséges víz','B',
  'RO separates rather than destroys solutes. The concentrate may require treatment depending on its composition; not every retentate is automatically legally hazardous waste.',
  'Az RO elválasztja, nem megsemmisíti az oldott anyagokat. A koncentrátum összetételtől függően kezelendő; nem minden retentátum automatikusan veszélyes hulladék.')
q('C',11,'Corrosion','Korrózió','L9 p21',
  'A painted steel panel is scratched and rust spreads sideways beyond the scratch. Which phenomenon explains this?',
  'Egy festett acéllemez karcolásától oldalirányban továbbterjed a rozsda a bevonat alatt. Mi magyarázza?',
  'Pitting because paint always contains chloride ions|Undercutting corrosion: moisture enters the scratch and spreads under the coating|Galvanic corrosion because paint is a dissimilar metal|Passivation because paint reacts with steel to form a protective oxide',
  'Lyukkorrózió, mert a festék mindig kloridot tartalmaz|Alározsdásodás: a nedvesség a karcoláson bejut és a bevonat alatt terjed|Galvánkorrózió, mert a festék másik fém|Passziváció, mert a festék védőoxidot képez az acéllal','B',
  'A local coating defect admits electrolyte and corrosion can undermine adjacent coating. Ordinary paint is not a second metal electrode.',
  'A helyi bevonathibán elektrolit jut be, és a korrózió alááshatja a környező bevonatot. A közönséges festék nem második fémelektród.')
q('C',12,'Batteries','Akkumulátorok','L8 p31',
  'Why does the weakest cell limit usable capacity in a series-connected battery pack?',
  'Miért korlátozza a leggyengébb cella a soros akkumulátorcsomag használható kapacitását?',
  'The weakest cell increases total capacity|Weak cells always have higher voltage and raise pack output|Balancing determines cell current from temperature alone|The same current flows through every cell, so a lower-capacity cell reaches a charge/discharge limit sooner',
  'A leggyengébb cella növeli az összkapacitást|A gyenge cella feszültsége mindig nagyobb|A balanszolás kizárólag hőmérsékletből határozza meg az áramot|Minden cellán ugyanaz az áram folyik, így a kisebb kapacitású hamarabb éri el a töltési/kisütési határt','D',
  'The series current removes the same charge from every cell. A lower usable capacity reaches its safe limit first, so protection must stop the pack.',
  'A soros áram mindegyik cellából ugyanannyi töltést vesz ki. A kisebb használható kapacitás hamarabb eléri a biztonságos határt, ezért le kell állítani a csomagot.')
q('C',13,'Electrochemistry','Elektrokémia','L8: galvanic and electrolytic cells',
  'What is the fundamental energy-flow difference between a galvanic cell and an electrolytic cell?',
  'Mi a galvánelem és az elektrolizáló cella alapvető energiaáramlási különbsége?',
  'Both always need an external power source|Galvanic cells only use molten salts and electrolytic cells only aqueous solutions|A galvanic cell converts spontaneous redox into electrical energy; electrolysis uses external electricity to drive a non-spontaneous reaction|There is no difference; the terms are interchangeable',
  'Mindkettő mindig külső áramforrást igényel|Galvánelem csak olvadékkal, elektrolízis csak vizes oldattal működik|A galvánelem spontán redoxból áramot ad; az elektrolízis külső árammal hajt nem spontán reakciót|Nincs különbség, szinonimák','C',
  'Energy direction distinguishes the devices. In both, oxidation is at the anode and reduction at the cathode, although electrode signs differ.',
  'Az energiaátalakítás iránya különbözteti meg őket. Mindkettőben az anódon oxidáció, a katódon redukció zajlik, bár az elektródok előjele eltér.')

def new(group, number, anchor, en, hu, opts, opts_hu, key, why, why_hu):
    old = next(e for e in exercises if e['id'] == 'chem-retake-' + anchor)
    return q(group, number, old['topic'], old['hu']['topic'],
             f"Original application of {anchor.upper()}; {old['source']['reference'].split('; ', 1)[1]}",
             en, hu, opts, opts_hu, key, why, why_hu)

# New papers use the observed definition/contrast/cause-case pattern with new decisions.
new('D',1,'a-1','A copper wire is drawn thinner without losing metallic conduction. Which microscopic explanation fits both observations?',
    'Egy rézhuzalt vékonyabbra húznak, és továbbra is vezeti az áramot. Mely magyarázat illik mindkét megfigyelésre?',
    'All atoms become ions dissolved in water|Mobile electrons carry charge while metallic planes can slip|Each electron is permanently fixed in one directional bond|Deformation converts the metal into an ionic crystal',
    'Minden atom vízben oldott ionná válik|Mozgékony elektronok viszik a töltést, a fémes síkok elcsúszhatnak|Minden elektron egy irányított kötéshez rögzített|Az alakítás ionkristállyá alakítja a fémet','B',
    'The question transfers the metallic-bonding properties to processing. Conductivity does not require dissolved ions or a change of material class.',
    'A fémes kötés tulajdonságait kell feldolgozási helyzetre alkalmazni. A vezetéshez nem kell oldott ion vagy más anyagosztályba alakulás.')
new('D',2,'a-2','Two gasolines have equal heating value but different octane numbers. Which conclusion is justified?',
    'Két benzin fűtőértéke azonos, oktánszáma eltér. Mely következtetés jogos?',
    'Their knock resistance must be equal|The higher-octane fuel necessarily contains more energy per kg|The higher-octane fuel better resists knocking under the standard comparison|Octane specifies diesel ignition delay',
    'Kopogásállóságuk szükségszerűen azonos|A nagyobb oktánszámú kilogrammonként több energiát tartalmaz|A nagyobb oktánszámú jobban ellenáll a kopogásnak a szabványos összehasonlításban|Az oktánszám a dízel gyulladási késedelmét adja','C',
    'Octane is a performance index for knock, independent of simply ranking fuels by heating value.',
    'Az oktánszám kopogási teljesítményjellemző; nem azonos a tüzelőanyagok fűtőérték szerinti rangsorával.')
new('D',3,'a-3','After two half-lives, which fraction of the initial activity remains for a single isolated radionuclide?',
    'Két felezési idő után az eredeti aktivitás mekkora része marad egyetlen, utánpótlás nélküli radionuklidnál?',
    'One half|Zero|Three quarters|One quarter','Fele|Nulla|Háromnegyede|Negyede','D',
    'Each interval multiplies activity by 1/2: (1/2)² = 1/4. It does not subtract a fixed half of the initial activity each time.',
    'Minden időköz 1/2-del szoroz: (1/2)² = 1/4. Nem az eredeti aktivitás rögzített felét vonjuk le újra és újra.')
new('D',4,'a-4','A hydrocarbon burner emits appreciable CO and soot. What does this indicate?',
    'Egy szénhidrogén-égő jelentős CO-t és kormot bocsát ki. Mire utal ez?',
    'Incomplete combustion, possibly from local oxygen shortage or poor mixing|Proof of complete combustion|Proof that the fuel contains no carbon|The normal definition of higher heating value',
    'Tökéletlen égésre, például helyi oxigénhiány vagy rossz keveredés miatt|A teljes égés bizonyítéka|A tüzelőanyag biztosan szénmentes|Az égéshő szokásos definíciója','A',
    'CO and soot retain chemical energy. Even overall excess air cannot guarantee complete combustion if local mixing is poor.',
    'A CO és korom még kémiai energiát hordoz. Összességében légfelesleg mellett is lehet tökéletlen égés rossz helyi keveredés miatt.')
new('D',5,'a-5','A condensing boiler is reported at 105% efficiency on an LHV basis. Which interpretation is sound?',
    'Egy kondenzációs kazán LHV-alapon 105%-os hatásfokkal szerepel. Mely értelmezés helyes?',
    'It creates energy|The denominator excludes condensation heat that the boiler partly recovers|Its HHV efficiency must also exceed 100%|Water must remain vapor to recover latent heat',
    'Energiát teremt|A nevező nem tartalmazza a kazán által részben visszanyert kondenzációs hőt|HHV-alapon is kötelezően 100% fölötti|A látens hő visszanyeréséhez a víznek gőznek kell maradnia','B',
    'LHV excludes latent heat. A higher numerical efficiency on that basis does not violate conservation; use HHV for an inclusive energy denominator.',
    'Az LHV nem tartalmazza a látens hőt. Az ezen alapuló nagyobb szám nem sérti az energiamegmaradást; a HHV teljesebb energiabázist ad.')
new('D',6,'a-6','A report lists moisture 8%, ash 12%, volatile matter 30%, and fixed carbon 50%. What type of analysis is this?',
    'Egy jelentés: nedvesség 8%, hamu 12%, illóanyag 30%, kötött szén 50%. Milyen elemzés ez?',
    'Ultimate analysis|Isotope analysis|Proximate analysis|Octane testing',
    'Elemanalízis|Izotópelemzés|Technikai elemzés|Oktánszámvizsgálat','C',
    'These four operational fractions sum to 100%. Fixed carbon is not simply identical to elemental carbon.',
    'Ez a négy technológiai frakció 100%-ra adódik. A kötött szén nem egyszerűen azonos az elemi széntartalommal.')
new('D',7,'a-7','From low-rank lignite/brown coal toward anthracite, what broad trend is expected?',
    'Az alacsony rangú lignit/barnaszén felől az antracit felé milyen általános tendencia várható?',
    'Carbon fraction falls and moisture rises|All composition becomes identical|Every coal becomes liquid|Carbon enrichment and generally lower moisture',
    'A szénarány csökken, a nedvesség nő|Minden összetétel azonos lesz|Minden szén folyadékká válik|Szénben dúsulás és általában kisebb nedvesség','D',
    'Coalification generally enriches carbon and reduces moisture. The grouped wording avoids treating lignite and brown coal as universally distinct ranks.',
    'A szénülés általában növeli a szénarányt és csökkenti a nedvességet. Az összevont megnevezés elkerüli az angol lignite/brown coal terminológiai csapdát.')
new('D',8,'a-8','With hot-reservoir temperature fixed, lowering the cold-reservoir absolute temperature does what to ideal Carnot efficiency?',
    'Rögzített melegoldali hőmérséklet mellett a hidegoldali abszolút hőmérséklet csökkentése hogyan hat az ideális Carnot-hatásfokra?',
    'It raises the limit because η = 1 − Tc/Th|It lowers the limit because heat is conserved|It makes the zeroth law invalid|It leaves the limit unchanged',
    'Növeli a határt, mert η = 1 − Tc/Th|Csökkenti, mert a hő megmarad|Érvényteleníti a nulladik főtételt|Nem változtatja a határt','A',
    'The temperature ratio is in kelvin. A smaller Tc/Th gives a larger ideal efficiency, without implying a real engine reaches that bound.',
    'A hőmérsékletarányt kelvinben kell venni. Kisebb Tc/Th nagyobb ideális hatásfokot ad, de a valós gép ettől még nem éri el a határt.')
new('D',9,'a-9','For v = k[A]²[B], doubling [A] while holding [B] and T fixed changes v by what factor?',
    'A v = k[A]²[B] esetén [A] duplázása rögzített [B] és T mellett hányszorosára változtatja v-t?',
    'Two|Four|One half|Eight','Kétszeresére|Négyszeresére|Felére|Nyolcszorosára','B',
    'The partial order in A is 2, so the factor is 2² = 4. The overall order 3 does not apply when only A changes.',
    'A részrend A-ra 2, így a szorzó 2² = 4. A 3-as összrendet nem használhatjuk, ha csak A változik.')
new('D',10,'a-10','A sample contains Ca(HCO₃)₂ and MgSO₄. Why can hardness remain after boiling?',
    'A víz Ca(HCO₃)₂-ot és MgSO₄-ot tartalmaz. Miért maradhat kemény forralás után?',
    'All sulfate becomes sodium chloride|Boiling creates calcium from water|MgSO₄ contributes permanent hardness|All dissolved ions are temporary hardness',
    'Minden szulfát nátrium-kloriddá alakul|A forralás a vízből kalciumot hoz létre|A MgSO₄ állandó keménységet okoz|Minden oldott ion változó keménység','C',
    'Bicarbonate and sulfate hardness are different categories. Boiling does not generally remove permanent sulfate hardness.',
    'A hidrogén-karbonátos és szulfátos keménység más kategória. A forralás általában nem távolítja el az állandó szulfátkeménységet.')
new('D',11,'a-11','In a discharging Zn/Cu galvanic cell, electrons in the external wire travel:',
    'Kisülő Zn/Cu galvánelem külső vezetékében az elektronok merre haladnak?',
    'From copper to zinc|Only through the salt bridge|In both directions with equal net flow|From zinc anode to copper cathode',
    'Réztől cink felé|Csak a sóhídon keresztül|Mindkét irányba azonos nettó árammal|A cinkanódtól a rézkatód felé','D',
    'Oxidation at zinc releases electrons. Ionic conduction in the electrolyte balances charge but is not electron flow through the salt bridge.',
    'A cink oxidációja elektronokat szabadít fel. Az elektrolit ionvezetése kiegyenlíti a töltést, de a sóhídon nem elektronok folynak.')
new('D',12,'a-12','Which change directly interrupts the galvanic circuit between wet steel and copper pipes?',
    'Mely változtatás szakítja meg közvetlenül a nedves acél- és rézcső közti galvánkört?',
    'A properly designed electrically insulating joint|A more conductive metal coupling|Adding salt to the water|Increasing the exposed copper area',
    'Megfelelő elektromosan szigetelő csatlakozás|Jobban vezető fémcsatlakozó|Só hozzáadása a vízhez|A szabad rézfelület növelése','A',
    'Electrical insulation breaks the metallic current path if no bypass exists. More electrolyte conductivity or a large cathode may worsen attack.',
    'Az elektromos szigetelés megszakítja a fémes áramutat, ha nincs megkerülő út. A jobb elektrolitvezetés vagy nagy katód ronthatja a helyzetet.')
new('D',13,'a-13','A stainless component loses little total mass but develops a deep hole. Which assessment is justified?',
    'Egy rozsdamentes alkatrész teljes tömegvesztesége kicsi, mégis mély lyuk alakul ki. Mely értékelés helyes?',
    'Small mass loss proves structural safety|Localized pitting can be severe despite low average loss|Only uniform corrosion can penetrate metal|Passivation makes local damage impossible',
    'Kis tömegveszteség bizonyítja a biztonságot|A lyukkorrózió kis átlagos veszteség mellett is súlyos lehet|Csak egyenletes korrózió hatolhat át a fémen|A passziváció kizárja a helyi károsodást','B',
    'Average thickness loss can conceal localized penetration. A passive surface may fail locally in an aggressive environment.',
    'Az átlagos vastagságveszteség elfedheti a helyi áthatolást. A passzív felület agresszív környezetben helyileg károsodhat.')
new('E',1,'b-1','A liquid briefly ignites from a spark at its flash point. What is NOT established by this observation?',
    'Egy folyadék lobbanáspontján szikrától röviden fellobban. Mit NEM bizonyít ez?',
    'Ignitable vapor was present|An external source supplied ignition|It will autoignite at that temperature without a source|Its vapor mixed with air',
    'Volt gyújtható gőz|Külső forrás biztosította a gyújtást|Ugyanott külső forrás nélkül öngyullad|A gőze levegővel keveredett','C',
    'Flash point and autoignition temperature answer different experimental questions. The spark cannot be silently removed from the conditions.',
    'A lobbanáspont és az öngyulladási hőmérséklet más kísérleti kérdésre válaszol. A szikrát nem hagyhatjuk el a feltételekből.')
new('E',2,'b-2','A coal process is designed to produce CO and H₂ for synthesis. Which operating concept fits?',
    'Egy szénfeldolgozó eljárás célja szintézishez CO és H₂ előállítása. Mely működési elv illik hozzá?',
    'Complete oxidation with unlimited oxygen|Mechanical washing only|Dissolution in cold water|Controlled partial oxidation and steam reactions',
    'Teljes oxidáció korlátlan oxigénnel|Kizárólag mechanikai mosás|Hideg vízben oldás|Szabályozott részleges oxidáció és vízgőzreakciók','D',
    'Syngas retains reducing/combustible species. Complete oxidation would consume them rather than preserve them for synthesis.',
    'A szintézisgáz redukáló/éghető komponenseket tartalmaz. Teljes oxidáció ezeket elfogyasztaná ahelyett, hogy szintézishez megőrizné.')
new('E',3,'b-3','Which pairing correctly distinguishes nuclear fuel from a moderator?',
    'Mely párosítás különíti el helyesen a nukleáris üzemanyagot a moderátortól?',
    'UO₂ fuel pellets; graphite moderator in suitable reactor designs|Graphite fuel pellets; UO₂ always only a coolant|Heavy water is fissile uranium|Liquid sodium is the standard fissile isotope',
    'UO₂ üzemanyag-pasztilla; megfelelő reaktorban grafitmoderátor|Grafit üzemanyag; az UO₂ mindig csak hűtőközeg|A nehézvíz hasadó urán|A folyékony nátrium a szokásos hasadó izotóp','A',
    'Fuel supplies nuclear energy; a moderator slows neutrons. Roles depend on reactor design, and the materials are not interchangeable.',
    'Az üzemanyag nukleáris energiát szolgáltat, a moderátor lassítja a neutronokat. A szerepek reaktortípustól függnek, nem felcserélhetők.')
new('E',4,'b-4','An Fe-based alloy contains 3.2 mass-% carbon. Under the slide’s introductory boundary it is classified as:',
    'Egy vasalapú ötvözet 3,2 tömeg% szenet tartalmaz. A dia bevezető határa szerint mi ez?',
    'Low-carbon S235 steel|Cast iron|Pure iron|A polymer composite',
    'Kis széntartalmú S235 acél|Öntöttvas|Tiszta vas|Polimerkompozit','B',
    '3.2% exceeds the approximate 2% carbon boundary used in the lecture. The question changes the given number, not the classification rule.',
    'A 3,2% meghaladja a diában használt közelítő 2%-os szénhatárt. Az adat változott, a besorolási szabály nem.')
new('E',5,'b-5','A molded material contains polymer resin, pigment and glass filler. Which description is most precise?',
    'Egy fröccsöntött anyag polimergyantát, pigmentet és üvegtöltőt tartalmaz. Mely leírás a legpontosabb?',
    'A pure chemical element|A polymer with necessarily zero additives|A formulated plastic/composite whose polymer is one constituent|An ionic salt because it contains filler',
    'Tiszta kémiai elem|Szükségszerűen adalékmentes polimer|Kialakított műanyag/kompozit, amelynek a polimer egyik összetevője|Ionos só, mert töltőt tartalmaz','C',
    'Material formulation adds constituents to the macromolecular base. The presence of additives explains why plastic and polymer are not exact synonyms.',
    'Az anyagösszeállítás további összetevőket ad a makromolekulás alaphoz. Ezért nem pontos szinonima a műanyag és a polimer.')
new('E',6,'b-6','A diesel fuel with improved cetane quality is selected. Which benefit is directly associated with this index?',
    'Jobb cetánminőségű dízelüzemanyagot választanak. Mely előny kapcsolódik közvetlenül ehhez a számhoz?',
    'Guaranteed higher energy per litre|Guaranteed lower viscosity at every temperature|Higher gasoline knock resistance by definition|Generally shorter ignition delay under the standard test conditions',
    'Biztosan több energia literenként|Biztosan kisebb viszkozitás minden hőmérsékleten|Definíció szerint nagyobb benzines kopogásállóság|Általában rövidebb gyulladási késedelem a szabványos vizsgálatban','D',
    'Cetane concerns compression-ignition behavior. It cannot alone determine every physical fuel property.',
    'A cetánszám a kompressziógyújtás viselkedését jellemzi. Önmagában nem határoz meg minden fizikai üzemanyag-tulajdonságot.')
new('E',7,'b-7','Oil removes heat from a bearing and carries wear particles to a filter. Which interpretation is correct?',
    'Az olaj hőt von el egy csapágyból és kopadékot visz a szűrőhöz. Mely értelmezés helyes?',
    'Both are lubricant functions beyond friction reduction|Neither is a lubricant function|Only exhaust recirculation can do this|It proves the oil has no viscosity',
    'Mindkettő kenőanyag-funkció a súrlódáscsökkentésen túl|Egyik sem kenőanyag-funkció|Erre csak a kipufogógáz-visszavezetés képes|Bizonyítja, hogy az olajnak nincs viszkozitása','A',
    'The observed lecture list includes heat removal and contamination control. A useful lubricant has several simultaneous roles.',
    'A diasor felsorolja a hőelvezetést és a szennyeződések kezelését. A kenőanyag egyszerre több feladatot lát el.')
new('E',8,'b-8','Assuming ΔH and ΔS remain approximately constant, a reaction has ΔH < 0 and ΔS < 0. When is negative ΔG favored?',
    'Közel állandó ΔH és ΔS mellett ΔH < 0 és ΔS < 0. Mikor kedvezőbb a negatív ΔG?',
    'Only at arbitrarily high temperature|At sufficiently low temperature|At every temperature without condition|Never, because entropy must always increase in the system',
    'Csak tetszőlegesen magas hőmérsékleten|Elég alacsony hőmérsékleten|Feltétel nélkül minden hőmérsékleten|Soha, mert a rendszer entrópiájának mindig nőnie kell','B',
    'Here −TΔS is positive and grows with T. At low enough T the negative enthalpy term dominates; system entropy alone is not the universal spontaneity criterion.',
    'Itt −TΔS pozitív és T-vel nő. Elég alacsony T-n a negatív entalpiatag dominál; a rendszer entrópiája önmagában nem univerzális spontaneitási feltétel.')
new('E',9,'b-9','Heating increases a desired reaction’s rate constant, yet isolated product yield falls. Which explanation avoids contradicting Arrhenius behavior?',
    'Melegítéskor nő a kívánt reakció sebességi állandója, mégis csökken az izolált termék hozama. Mely magyarázat nem mond ellent Arrheniusnak?',
    'All positive activation energies become zero|A larger rate constant always guarantees quantitative yield|A competing side reaction accelerates and consumes reactant or product|Yield and rate constant are identical physical quantities',
    'Minden pozitív aktiválási energia nullává válik|Nagyobb sebességi állandó mindig teljes hozamot ad|Egy mellékreakció gyorsul és reaktánst vagy terméket fogyaszt|A hozam és sebességi állandó azonos mennyiség','C',
    'A multistep network has competing pathways. Increasing one rate constant need not increase final selectivity or yield.',
    'Többlépéses reakcióhálóban versengő utak vannak. Egy sebességi állandó növekedése nem garantál nagyobb végső szelektivitást vagy hozamot.')
new('E',10,'b-10','Four matched 3.6 V, 2 Ah cells form two series pairs connected in parallel. What are the ideal nominal pack values?',
    'Négy azonos 3,6 V-os, 2 Ah-s cellából két soros párt párhuzamosítanak. Mik a csomag ideális névleges értékei?',
    '14.4 V and 2 Ah|3.6 V and 8 Ah|7.2 V and 2 Ah|7.2 V and 4 Ah',
    '14,4 V és 2 Ah|3,6 V és 8 Ah|7,2 V és 2 Ah|7,2 V és 4 Ah','D',
    'Two cells in series give 7.2 V at 2 Ah; two such parallel branches give 4 Ah. Ideal energy is preserved at 28.8 Wh.',
    'Két soros cella 7,2 V és 2 Ah; két ilyen párhuzamos ág 4 Ah. Az ideális energia 28,8 Wh marad.')
new('E',11,'b-11','Under a wet deposit, dissolved oxygen is depleted relative to exposed steel. Which coupled roles are expected?',
    'Nedves lerakódás alatt kevesebb az oldott oxigén, mint a szabad acélfelületnél. Mely szerepek várhatók?',
    'Oxygen-poor region anodic; aerated region supports cathodic reduction|Oxygen-poor region always cathodic|Both regions are necessarily inert|Oxygen supply has no electrochemical effect',
    'Az oxigénszegény rész anód; a levegőzött részen katódos redukció zajlik|Az oxigénszegény rész mindig katód|Mindkét rész szükségszerűen inert|Az oxigénellátásnak nincs elektrokémiai hatása','A',
    'Differential aeration creates different local electrochemical conditions on the same metal; two different metals are not required.',
    'Az eltérő levegőzés ugyanazon fémen különböző helyi elektrokémiai viszonyokat hoz létre; nem szükséges két különböző fém.')
new('E',12,'b-12','Two waters have equal carbonate hardness, but one contains more free CO₂. Under the same lime-softening assumptions, which needs more reagent?',
    'Két víz karbonátkeménysége azonos, de az egyikben több a szabad CO₂. Azonos meszes lágyítási feltételek mellett melyik igényel több reagenst?',
    'Always the one with less CO₂|The one with more free CO₂|Both must need exactly the same|Neither needs lime',
    'Mindig az, amelyben kevesebb a CO₂|Az, amelyben több a szabad CO₂|Mindig pontosan ugyanannyi kell|Egyikhez sem kell mész','B',
    'The extra CO₂ consumes additional base. Equal hardness alone is insufficient to fix the total reagent demand.',
    'A többlet CO₂ további bázist fogyaszt. Azonos keménység önmagában nem határozza meg a teljes reagensigényt.')
new('E',13,'b-13','A sodium-cycle ion exchanger replaces Ca²⁺ with Na⁺. Which statement is correct?',
    'Egy nátriumciklusú ioncserélő a Ca²⁺-t Na⁺-ra cseréli. Mely állítás helyes?',
    'All dissolved salts are necessarily removed|The output must be distilled water|Hardness can decrease while dissolved ions remain|Sodium becomes calcium when heated',
    'Minden oldott só szükségszerűen eltűnik|A termék szükségszerűen desztillált víz|A keménység csökkenhet, miközben oldott ionok maradnak|Melegítéskor a nátrium kalciummá válik','C',
    'Softening exchanges hardness ions; it is not the same as deionization or desalination.',
    'A lágyítás kicseréli a keménységionokat; nem azonos az ionmentesítéssel vagy sótalanítással.')

def calc(id, title, title_hu, kind, en, hu, source, origin, fields, steps, steps_hu, values):
    exercises.append(dict(id='chem-retake-'+id, title=title, topic='Calculations', difficulty='Developing',
        prompt=en, hint='State the assumptions, convert units, then substitute into the relevant law.',
        circuit=None, constants={},
        visual=dict(kind=kind,title=title,caption='',values=values,samples=[],charts=[]),
        source=dict(origin=origin,reference=source),
        fields=[dict(id=f[0],label=f[1],kind='numeric',unit=f[3],options=[],expected=str(f[4]),points=f[5],explanation=f[6]) for f in fields],
        steps=steps,
        hu=dict(title=title_hu,topic='Számolások',prompt=hu,
            hint='Rögzítsd a feltételezéseket, válts mértékegységet, majd helyettesíts be a megfelelő törvénybe.',
            fields=[dict(id=f[0],label=f[2],options=[],explanation=f[7]) for f in fields],steps=steps_hu)))
    return 'chem-retake-'+id

def corrosion(id,j,M,rho,z,metal,observed=False):
    Q=j/1000*365*24*3600; mass=Q*M/(z*96500); depth=mass/rho*10
    return calc(id,'Uniform corrosion loss','Egyenletes korróziós veszteség','corrosion',
        f'A {metal} anode dissolves with {z} electrons released per atom. Current density is {j} mA/cm², M = {M} g/mol, density = {rho} g/cm³. Find loss in mm/year. Use F = 96500 C/mol, 365 days/year, uniform attack and 100% current efficiency. Use a 1 cm² reference area.',
        f'Egy {metal} anód atomonként {z} elektron leadásával oldódik. Az áramsűrűség {j} mA/cm², M = {M} g/mol, sűrűség = {rho} g/cm³. Mennyi a veszteség mm/évben? F = 96500 C/mol, 365 nap/év, egyenletes oldódás és 100% áramhatásfok. Számolj 1 cm² referenciafelülettel.',
        'Photographed calculation page, problem 1 (variant unlabelled); L8 p11; L9 corrosion-rate calculation' if observed else 'Original numerical variant; L8 p11; L9 corrosion-rate calculation',
        'observed' if observed else 'original',
        [('charge','Charge in one year on 1 cm²','Egy év töltése 1 cm²-en','C',Q,2,'Convert mA to A and years to seconds.','Válts mA-ről A-re, évről másodpercre.'),
         ('mass','Mass lost from 1 cm² in one year','Éves tömegveszteség 1 cm²-en','g',mass,2,'Faraday: m = QM/(zF).','Faraday: m = QM/(zF).'),
         ('depth','Thickness loss per year','Éves vastagságveszteség','mm/year',depth,4,'Volume = mass/density; divide by area and convert cm to mm.','Térfogat = tömeg/sűrűség; oszd a felülettel, majd válts cm-ről mm-re.')],
        [fr'\(Q=jt={j/1000}\times31536000={Q:.6g}\ \mathrm{{C}}\) on 1 cm².',
         fr'\(m=\frac{{QM}}{{zF}}={mass:.6g}\ \mathrm{{g}}\).',
         fr'\(d=\frac{{m}}{{\rho A}}\times10={depth:.6g}\ \mathrm{{mm/year}}\). This is a uniform-loss model, not a pitting-depth prediction.'],
        [fr'\(Q=jt={j/1000}\times31536000={Q:.6g}\ \mathrm{{C}}\) az 1 cm² felületen.',
         fr'\(m=\frac{{QM}}{{zF}}={mass:.6g}\ \mathrm{{g}}\).',
         fr'\(d=\frac{{m}}{{\rho A}}\times10={depth:.6g}\ \mathrm{{mm/year}}\). Ez egyenletes veszteségmodell, nem a lyukkorrózió mélységét jósolja.'],dict(j=j))

def gas(id,p,t1,t2,observed=False):
    T1=t1+273.15;T2=t2+273.15;out=p*T2/T1
    return calc(id,'Heating a sealed cylinder','Zárt palack melegítése','gas',
        f'A sealed rigid gas cylinder has pressure {p} bar at {t1} °C and is heated to {t2} °C. Find the final pressure using the ideal-gas model. Treat the given pressure as absolute; volume and gas amount are fixed.',
        f'Egy zárt, merev gázpalack nyomása {p} bar {t1} °C-on, majd {t2} °C-ra melegítjük. Mennyi az új nyomás ideális gázként? A megadott nyomás abszolút; a térfogat és anyagmennyiség állandó.',
        'Photographed calculation page, problem 2 (variant unlabelled); L3 gas laws. Original pressure basis unspecified; absolute pressure is explicit here.' if observed else 'Original numerical variant; L3 gas laws',
        'observed' if observed else 'original',
        [('temperature','Final absolute temperature','Végső abszolút hőmérséklet','K',T2,2,'Kelvin = Celsius + 273.15.','Kelvin = Celsius + 273,15.'),
         ('pressure','Final absolute pressure','Végső abszolút nyomás','bar',out,4,'Use absolute temperatures and pressures in p₁/T₁ = p₂/T₂.','A p₁/T₁ = p₂/T₂ összefüggésben abszolút hőmérséklet és nyomás kell.')],
        [fr'\(T_1={T1:.2f}\ \mathrm{{K}},\quad T_2={T2:.2f}\ \mathrm{{K}}\).',
         fr'\(p_2=p_1\frac{{T_2}}{{T_1}}={p}\frac{{{T2:.2f}}}{{{T1:.2f}}}={out:.6g}\ \mathrm{{bar}}\).',
         'Never divide Celsius temperatures. Gauge pressure would first need an atmospheric-pressure correction.'],
        [fr'\(T_1={T1:.2f}\ \mathrm{{K}},\quad T_2={T2:.2f}\ \mathrm{{K}}\).',
         fr'\(p_2=p_1\frac{{T_2}}{{T_1}}={p}\frac{{{T2:.2f}}}{{{T1:.2f}}}={out:.6g}\ \mathrm{{bar}}\).',
         'Celsius-hőmérsékleteket ne ossz egymással. Túlnyomás esetén előbb a légköri nyomást is figyelembe kellene venni.'],dict(p=p,t1=t1,t2=t2))

def decay(id,a,time):
    n=time/5.27;remaining=a*2**(-n)
    return calc(id,'Activity after half-lives','Aktivitás felezési idők után','decay',
        f'A single radionuclide has half-life 5.27 years and initial activity {a} MBq. Find its activity after {time} years. No replenishment or daughter-activity contribution. This is reconstructed practice: only the 5.27-year half-life was recalled, not the original remaining data.',
        f'Egy radionuklid felezési ideje 5,27 év, kezdeti aktivitása {a} MBq. Mennyi az aktivitása {time} év múlva? Nincs utánpótlás vagy leányelem-aktivitás. Rekonstruált gyakorlás: csak az 5,27 éves felezési időre emlékezünk, a többi eredeti adat nem ismert.',
        'Recalled exam family, new explicit givens; L11 p5 and radioactive-decay calculation', 'reconstructed',
        [('periods','Number of half-lives','Eltelt felezési idők száma','',n,2,'Divide elapsed time by half-life.','Az eltelt időt oszd a felezési idővel.'),
         ('fraction','Remaining fraction (0 to 1)','Megmaradt hányad (0 és 1 között)','',2**(-n),2,'Repeated halving is exponential, not linear.','Az ismételt felezés exponenciális, nem lineáris.'),
         ('activity','Remaining activity','Megmaradt aktivitás','MBq',remaining,4,'Multiply the initial activity by the remaining fraction.','A kezdeti aktivitást szorozd a megmaradt hányaddal.')],
        [fr'\(n=\frac{{t}}{{T_{{1/2}}}}=\frac{{{time}}}{{5.27}}={n:.6g}\).',
         fr'\(A=A_0\,2^{{-t/T_{{1/2}}}}={a}\times2^{{-{n:.6g}}}={remaining:.6g}\ \mathrm{{MBq}}\).',
         'A half-life halves activity; it does not replace the source or reduce every nucleus’s mass by half.'],
        [fr'\(n=\frac{{t}}{{T_{{1/2}}}}=\frac{{{time}}}{{5.27}}={n:.6g}\).',
         fr'\(A=A_0\,2^{{-t/T_{{1/2}}}}={a}\times2^{{-{n:.6g}}}={remaining:.6g}\ \mathrm{{MBq}}\).',
         'A felezési idő az aktivitás felére csökkenését jelenti; nem forráscserét és nem minden atommag tömegének felezését.'],dict(periods=n))

def air(id,co2,water,n2,o2):
    assert abs(co2+water+n2+o2-100)<1e-8
    supplied=n2*21/79;consumed=supplied-o2;ratio=supplied/consumed
    return calc(id,'Excess air from flue gas','Légfelesleg a füstgázból','air',
        f'On a common wet volume basis, flue gas contains {co2}% CO₂, {water}% H₂O, {n2}% N₂ and {o2}% O₂. Air is 21% O₂ and 79% N₂. Assume complete combustion, no fuel nitrogen, no air leakage and conserved N₂. Find the air ratio λ and excess-air percentage. Use a 100 mol flue-gas basis. These are new consistent data, not recovered original percentages.',
        f'Közös nedves térfogati alapon a füstgáz {co2}% CO₂, {water}% H₂O, {n2}% N₂ és {o2}% O₂. A levegő 21% O₂ és 79% N₂. Teljes égés, nitrogénmentes tüzelőanyag, nincs fals levegő, a N₂ megmarad. Számítsd ki a λ légtényezőt és a légfelesleg százalékát 100 mol füstgázra. Ezek új, konzisztens adatok, nem visszanyert eredeti százalékok.',
        'Recalled flue-gas exam family, new givens; L5 p37 (N₂/O₂ balance)', 'reconstructed',
        [('lambda','Air ratio λ','Légtényező λ','',ratio,2,'Air-supplied O₂ = N₂ × 21/79; consumed O₂ = supplied − residual.','A bevitt O₂ = N₂ × 21/79; elfogyott O₂ = bevitt − maradék.'),
         ('excess','Excess air','Légfelesleg','%',(ratio-1)*100,4,'Excess percentage is (λ − 1) × 100, not λ × 100.','A légfelesleg (λ − 1) × 100, nem λ × 100.')],
        [fr'For 100 mol wet gas, \(n_{{O_2,in}}={n2}\frac{{21}}{{79}}={supplied:.6g}\ \mathrm{{mol}}\).',
         fr'\(n_{{O_2,used}}={supplied:.6g}-{o2}={consumed:.6g}\ \mathrm{{mol}}\).',
         fr'\(\lambda=\frac{{n_{{O_2,in}}}}{{n_{{O_2,used}}}}={ratio:.6g},\quad 100(\lambda-1)={(ratio-1)*100:.6g}\%\).',
         'N₂ and O₂ must be on the same wet/dry basis. Do not insert wet O₂ into a dry-gas shortcut; CO₂ and H₂O are not the excess oxygen.'],
        [fr'100 mol nedves gázra: \(n_{{O_2,in}}={n2}\frac{{21}}{{79}}={supplied:.6g}\ \mathrm{{mol}}\).',
         fr'\(n_{{O_2,used}}={supplied:.6g}-{o2}={consumed:.6g}\ \mathrm{{mol}}\).',
         fr'\(\lambda=\frac{{n_{{O_2,in}}}}{{n_{{O_2,used}}}}={ratio:.6g},\quad100(\lambda-1)={(ratio-1)*100:.6g}\%\).',
         'A N₂ és O₂ azonos nedves/száraz alapon legyen. Nedves O₂-t ne helyettesíts szárazgázos közelítésbe; a CO₂ és H₂O nem a maradék oxigén.'],dict(co2=co2,water=water,n2=n2,o2=o2))

ca=corrosion('iron',.8,55.8,7.87,2,'Fe',True)
ga=gas('cylinder',15,25,150,True)
db=decay('decay-two',800,10.54)
ab=air('air-wet',10,15,73.075,1.925)
cc=corrosion('zinc',.35,65.4,7.14,2,'Zn')
gc=gas('cylinder-new',12,20,80)
dd=decay('decay-three',960,15.81)
ad=air('air-second',8,16,72.68,3.32)
# New 8-point electrolysis and 6-point thermodynamic calculation broaden the same slide-law pattern.
mass=2.5*40*60*63.5/(2*96500); actual=mass*.9
ee=calc('copper','Copper electrodeposition','Réz elektrolitikus leválasztása','electrolysis',
    'Deposit copper from Cu²⁺ at 2.5 A for 40 min. M(Cu) = 63.5 g/mol, F = 96500 C/mol and current efficiency is 90%. Find the theoretical and actual deposited masses.',
    'Cu²⁺-ból rezet választunk le 2,5 A-rel 40 percig. M(Cu) = 63,5 g/mol, F = 96500 C/mol, az áramhatásfok 90%. Mennyi az elméleti és tényleges levált tömeg?',
    'Original slide-law application; L8 p11','original',
    [('charge','Transferred charge','Átvitt töltés','C',6000,2,'Convert minutes to seconds before Q = It.','Q = It előtt válts percről másodpercre.'),
     ('theoretical','Theoretical mass','Elméleti tömeg','g',mass,2,'Use two electrons per Cu²⁺.','Cu²⁺-onként két elektron kell.'),
     ('actual','Actual deposited mass','Tényleges levált tömeg','g',actual,4,'Multiply the theoretical mass by 0.90.','Az elméleti tömeget szorozd 0,90-nel.')],
    [r'\(Q=It=2.5\times40\times60=6000\ \mathrm{C}\).',fr'\(m_{{th}}=QM/(2F)={mass:.6g}\ \mathrm{{g}}\).',fr'\(m=0.90m_{{th}}={actual:.6g}\ \mathrm{{g}}\).'],
    [r'\(Q=It=2.5\times40\times60=6000\ \mathrm{C}\).',fr'\(m_{{elm}}=QM/(2F)={mass:.6g}\ \mathrm{{g}}\).',fr'\(m=0.90m_{{elm}}={actual:.6g}\ \mathrm{{g}}\).'],{})
ge=calc('gibbs','Temperature and Gibbs energy','Hőmérséklet és Gibbs-energia','gibbs',
    'For a process, ΔH = +45 kJ/mol and ΔS = +150 J/(mol·K). Treat both as constant over this range. Find the temperature where ΔG = 0, then ΔG at 350 K.',
    'Egy folyamatnál ΔH = +45 kJ/mol és ΔS = +150 J/(mol·K). E tartományban mindkettőt tekintsd állandónak. Mely T-n lesz ΔG = 0, és mennyi ΔG 350 K-en?',
    'Original slide-law application; L3 p17','original',
    [('threshold','Temperature where ΔG = 0','Hőmérséklet ΔG = 0 esetén','K',300,2,'Convert entropy to 0.150 kJ/(mol·K).','Az entrópiát váltsd 0,150 kJ/(mol·K)-re.'),
     ('gibbs','ΔG at 350 K','ΔG 350 K-en','kJ/mol',-7.5,4,'ΔG = 45 − 350 × 0.150. Keep the negative sign.','ΔG = 45 − 350 × 0,150. Tartsd meg a negatív előjelet.')],
    [r'\(T_* =\Delta H/\Delta S=45/0.150=300\ \mathrm{K}\).',r'\(\Delta G=45-350(0.150)=-7.5\ \mathrm{kJ/mol}\).','Negative ΔG favors the forward direction at fixed T and p; it says nothing by itself about reaction speed.'],
    [r'\(T_* =\Delta H/\Delta S=45/0.150=300\ \mathrm{K}\).',r'\(\Delta G=45-350(0.150)=-7.5\ \mathrm{kJ/mol}\).','Negatív ΔG az előrehaladásnak kedvez rögzített T és p mellett; önmagában nem mond semmit a sebességről.'],{})

for group,pair in [('A',[ca,ga]),('B',[db,ab]),('C',[cc,gc]),('D',[dd,ad]),('E',[ee,ge])]:
    observed=group in 'ABC'
    papers.append(dict(id='retake-'+group.lower(),title=f'{group} · '+('Observed theory + study calculations' if observed else 'New pattern-based mock'),
        description='13 × 2-point theory questions + 8- and 6-point calculations. Wrong theory answers: −1; blanks: 0. 45 minutes. '+
            ('The original theory is retained; calculation pairings are assembled for study, not a claim of a fully recovered original paper.' if observed else 'Original questions, not a prediction or an official paper.'),
        titleHu=f'{group} · '+('Korábbi elmélet + gyakorló számolás' if observed else 'Új, mintázatra épülő próbaZH'),
        descriptionHu='13 × 2 pontos elmélet + 8 és 6 pontos számolás. Hibás elméleti válasz: −1; üres: 0. 45 perc. '+
            ('Az eredeti elmélet megmarad; a számoláspárosítás tanulási összeállítás, nem teljesen visszanyert eredeti dolgozat.' if observed else 'Saját új kérdések, nem előrejelzés és nem hivatalos dolgozat.'),
        exerciseIds=[f'chem-retake-{group.lower()}-{i}' for i in range(1,14)]+pair))

guides = [
 dict(title='What the evidence actually says',titleHu='Mit mutatnak ténylegesen a források?',
      text='Three theory variants contain 13 questions each. The photographed calculation page has 8 + 6 points; headers specify 45 minutes and 40 points. The B document has no calculation page. C has clipped line endings, so wording is normalized. There is no official answer key here: keys are checked against the slides, with ambiguities explained after grading.',
      textHu='Három elméleti változatban 13-13 kérdés van. A lefotózott számolási oldal 8 + 6 pontos; a fejlécek 45 percet és 40 pontot írnak. A B dokumentumból hiányzik a számolási oldal. C-n mondatvégek hiányoznak, ezért a szöveg tartalmilag rendezett. Nincs hivatalos kulcsunk: a válaszokat a diákhoz ellenőriztem, a bizonytalanságokat kiértékeléskor jelzem.',formula=''),
 dict(title='Pattern 1 · definitions and near-neighbour traps',titleHu='1. minta · definíciók és rokon fogalmak csapdái',
      text='The first seven questions mainly use a slide definition, classification or list. Distractors swap adjacent concepts: octane/cetane (L6), proximate/ultimate analysis (L10 pp6–7), flash point/autoignition (L5), fuel/moderator (L11 p10). New questions change the example or ask what cannot be inferred. Before seeing options, state the definition and one nearby concept it is NOT.',
      textHu='Az első hét kérdés főleg dia-definícióból, besorolásból vagy listából készül. A hibás válaszok rokon fogalmakat cserélnek: oktán/cetán (L6), technikai/elemi elemzés (L10 6–7. dia), lobbanás/öngyulladás (L5), üzemanyag/moderátor (L11 10. dia). Az új kérdések példát cserélnek vagy azt kérdezik, mire nem következtethetünk. Válaszok nélkül mondd ki a definíciót és egy fogalmat, amellyel nem azonos.',formula=''),
 dict(title='Pattern 2 · cause → mechanism → consequence',titleHu='2. minta · ok → mechanizmus → következmény',
      text='Later questions combine a principle with a short engineering case: Cu/steel contact → galvanic attack; chloride → passive-film breakdown → pitting; oxygen-poor deposit → anodic region; series cells → same current → weakest-cell cutoff. The new cases reverse the question (choose prevention, diagnose a result, or change one condition). Practice explaining every arrow without using answer choices.',
      textHu='A későbbi kérdések elvet és műszaki helyzetet kapcsolnak össze: réz/acél kapcsolat → galvánkorrózió; klorid → passzív réteg sérülése → lyukkorrózió; oxigénszegény lerakódás → anód; soros cellák → közös áram → leggyengébb cella határa. Az új esetek megfordítják a kérdést: válassz megelőzést, diagnosztizálj következményt vagy módosíts egy feltételt. Magyarázd el az összes nyilat válaszlehetőségek nélkül.',formula=''),
 dict(title='Pattern 3 · one law plus careful units',titleHu='3. minta · egy törvény és gondos egységkezelés',
      text='The photographed problems directly apply Faraday plus density, and the fixed-volume gas law. The recalled decay and flue-gas families also match slide calculations. New givens stay at this level. The app awards intermediate numeric fields, but a real examiner also assesses written derivations; write them on paper before submitting.',
      textHu='A fotózott feladatok közvetlenül Faraday törvényét és a sűrűséget, illetve az állandó térfogatú gáztörvényt használják. A felidézett bomlási és füstgázos témák is illeszkednek a diás számolásokhoz. Az új adatok hasonló szintűek. Az app a köztes számértékeket pontozza; a valódi javító az írásos levezetést is értékeli, ezért előbb papíron vezesd le.',formula=r'p_2=p_1\frac{T_2}{T_1},\qquad m=\frac{ItM}{zF}'),
 dict(title='Half-life is repeated multiplication',titleHu='A felezés ismételt szorzás',
      text='5.27 years means activity halves over each such interval for one isolated radionuclide. After two intervals the fraction is 1/4; after three it is 1/8. The original starting activity and elapsed time are unknown, so the reconstructed exercises supply explicit new data.',
      textHu='Az 5,27 év azt jelenti, hogy egyetlen izolált radionuklid aktivitása minden ilyen időközben feleződik. Két időköz után 1/4, három után 1/8 marad. Az eredeti kezdőaktivitás és eltelt idő ismeretlen, ezért a rekonstruált feladatok új, egyértelmű adatokat adnak.',formula=r'A(t)=A_0\,2^{-t/T_{1/2}}'),
 dict(title='Flue gas: trace incoming air with nitrogen',titleHu='Füstgáz: a nitrogénből követhető a bevitt levegő',
      text='With air at 21% O₂ and 79% N₂ and no other nitrogen source, incoming O₂ = N₂ × 21/79. Subtract residual O₂ to find consumed O₂. Air ratio is supplied/stoichiometric air; excess percentage is 100(λ−1). All fractions must share the same wet/dry basis. This explains the simple formula rather than guessing what the remembered percentages meant.',
      textHu='21% O₂ és 79% N₂ tartalmú levegő és más nitrogénforrás hiányában a bevitt O₂ = N₂ × 21/79. Ebből vond le a maradék O₂-t: ennyi fogyott el. A légtényező a bevitt/elméleti levegő, a légfelesleg 100(λ−1). Minden arány azonos nedves/száraz alapon legyen. Így levezethető az egyszerű képlet anélkül, hogy kitalálnánk az emlékezetből ismert százalékok jelentését.',formula=r'\lambda=\frac{(21/79)y_{N_2}}{(21/79)y_{N_2}-y_{O_2}}'),
 dict(title='A practical revision loop',titleHu='Gyakorlati ismétlési kör',
      text='1. Explain a contrast from memory. 2. Solve a related question without hints. 3. Check why each distractor fails. 4. Redo missed topics the next day with a different example. 5. Attempt a 45-minute paper with no notes. These patterns indicate useful coverage, not the instructor’s hidden question-writing algorithm or a guarantee about the retake.',
      textHu='1. Emlékezetből magyarázz el egy fogalompárt. 2. Oldj meg hozzá kérdést súgó nélkül. 3. Ellenőrizd, miért rossz minden zavaró válasz. 4. Másnap más példával ismételd a hibás témákat. 5. Írj jegyzet nélkül 45 perces próbaZH-t. A minták a felkészülést segítik: nem ismerjük az oktató rejtett kérdésalkotó algoritmusát, és nincs garancia a pótZH kérdéseire.',formula='')
]

extend(calc, exercises, papers, guides)
explain(exercises)
bank=dict(id='chemistry',title='Chemistry retake preparation',version='chemistry-retake-2026-12-12-v1',
          lessons=[],exercises=exercises,papers=papers,modules=[],mockCalculationIds=[],retakeGuide=guides)
assert len(exercises)==len({e['id'] for e in exercises})==103
for p in papers:
    tasks=[next(e for e in exercises if e['id']==id) for id in p['exerciseIds']]
    assert len(tasks)==15 and sum(sum(f['points'] for f in e['fields']) for e in tasks)==40
OUT.write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Wrote {len(exercises)} tasks: 39 observed MCQs, 26 new MCQs, 38 calculations, {len(papers)} papers.')
