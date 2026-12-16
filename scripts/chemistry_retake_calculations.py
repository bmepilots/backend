"""Bilingual retake calculations. Reuse the reviewed lecture keys and English solutions."""
import json
from pathlib import Path


def extend(calc, exercises, papers, guides):
    # The photo establishes the question structure. Supply explicit practice data
    # because several digits and the formation-energy table are obscured.
    lime = calc('lime-purity', 'Quicklime dose and commercial purity', 'Vízlágyítás és az égetett mész tisztasága', 'lime',
        'For 2,000 m³ of raw water per day, carbonate hardness is 3.5 mmol CaO/L and free CO₂ is 0.5 mmol/L. Each mmol of hardness or free CO₂ requires one mmol of CaO (56 g/mol). Ignore other demands. Commercial quicklime is 80% CaO by mass. Find the pure dose, daily pure mass and daily commercial mass.',
        'Naponta 2000 m³ nyersvizet lágyítunk. A karbonátkeménység 3,5 mmol CaO/l, a szabad CO₂ koncentrációja 0,5 mmol/l. A keménység és a szabad CO₂ minden mmol-jára egy mmol CaO kell (56 g/mol). Egyéb mészigénnyel ne számolj. Az égetett mész 80 tömeg% CaO-t tartalmaz. Mennyi a tiszta adag, a napi tiszta tömeg és a napi kereskedelmi mennyiség?',
        'L7 · 28', 'reconstructed',
        [('dose','Pure CaO dose','Tiszta CaO adagja','g/m³',224,2,'1 mmol/L equals 1 mol/m³. Add both demands before multiplying by 56.','1 mmol/l ugyanannyi, mint 1 mol/m³. Összeadás után szorozz 56-tal.'),
         ('pure','Pure CaO per day','Tiszta CaO naponta','kg',448,2,'Multiply by daily volume and convert grams to kilograms.','Szorozz a napi térfogattal, majd a grammot váltsd kilogrammra.'),
         ('commercial','Commercial quicklime per day','Kereskedelmi égetett mész naponta','kg',560,4,'Only 0.80 kg of each kilogram is active. Divide by 0.80.','Kilogrammonként csak 0,80 kg a hatóanyag. Ossz 0,80-nal.')],
        [r'Both bicarbonate removal and dissolved CO₂ consume lime. \(D=56(3.5+0.5)=224\ \mathrm{g/m^3}\).',
         r'\(m=224\times2000/1000=448\ \mathrm{kg/day}\) of pure CaO.',
         r'\(0.80m_{\rm commercial}=448\), so buy \(448/0.80=560\ \mathrm{kg/day}\). Check that the less pure material weighs more.'],
        [r'A hidrogén-karbonát és a szabad CO₂ is fogyaszt meszet. \(D=56(3{,}5+0{,}5)=224\ \mathrm{g/m^3}\).',
         r'A napi tiszta igény \(224\times2000/1000=448\ \mathrm{kg}\). Az osztás a grammot váltja kilogrammra.',
         r'A kereskedelmi tömeg 80%-a adja a 448 kg hatóanyagot. \(m=448/0{,}80=560\ \mathrm{kg}\) naponta. Ellenőrzésként a kevésbé tiszta anyagból több kell.'], {})
    for gibbs in [True, False]:
        symbol, co, methanol = ('G', -137.2, -162.3) if gibbs else ('H', -110.5, -201.5)
        name = 'Gibbs energy' if gibbs else 'enthalpy'
        name_hu = 'Gibbs-szabadenergia' if gibbs else 'reakcióentalpia'
        reaction = 'CO(g) + 2H₂(g) → CH₃OH(g)'
        data = f'CO(g) {co}, H₂(g) 0, CH₃OH(g) {methanol} kJ/mol.'
        title = 'Methanol synthesis · ΔG°' if gibbs else 'Hess’s law · methanol synthesis ΔH°'
        title_hu = 'Metanolszintézis · ΔG°' if gibbs else 'Hess-törvény · metanolszintézis ΔH°'
        law = fr'\(\Delta_r {symbol}^\circ=\sum_{{p}}\nu\Delta_f {symbol}^\circ-\sum_{{r}}\nu\Delta_f {symbol}^\circ\)'
        step = fr'\({methanol}-({co}+2\times0)={methanol-co:.1f}\ \mathrm{{kJ/mol}}\)'
        task = calc('methanol-'+symbol.lower(), title, title_hu, 'formation',
            f'At 298 K consider {reaction}. Standard formation values Δf{symbol}° are {data} Find the weighted reactant sum and the standard reaction {name} per mole of methanol. Keep the sign.',
            f'298 K-en a reakció {reaction}. A standard képződési értékek (Δf{symbol}°) a következők. {data.replace(".", ",").replace("mol,", "mol.")} Add meg a kiindulási anyagok együtthatókkal súlyozott összegét és a standard reakcióváltozást (Δr{symbol}°) egy mol metanolra, előjellel.',
            'L3 · 20–25', 'reconstructed' if gibbs else 'original',
            [('reactants','Weighted reactant sum','Kiindulási anyagok súlyozott összege','kJ/mol',co,2,'H₂ is an element in its reference state. Its formation value is zero.','A H₂ referenciaállapotú elem, ezért a képződési értéke nulla.'),
             ('reaction','Reaction Δ'+symbol+'°','Reakció Δ'+symbol+'°','kJ/mol',round(methanol-co,1),4,'Subtract the signed reactant sum from the product sum. Use gaseous methanol.','A termékek összegéből vond ki a kiindulási anyagok előjeles összegét. Gázhalmazállapotú metanollal számolj.')],
            [f'Use the {name} column for every species. {law}.',f'CO has coefficient 1 and H₂ has coefficient 2. The reactant sum is {co} + 2 × 0. The product is gaseous methanol.',step+'.',
             'Negative ΔG° favours products under standard conditions. It does not predict speed.' if gibbs else 'Negative ΔH° means the reaction releases heat at constant pressure. It does not determine spontaneity by itself.'],
            [f'A keresett mennyiség a {name_hu}. Minden anyagnál ugyanazt az oszlopot használd. {law}.',f'A CO együtthatója 1, a H₂-é 2. A kiindulási oldal összege {co} + 2 × 0. A termék gázhalmazállapotú metanol.',step+'.',
             'A negatív ΔG° standard körülmények között a termékképződésnek kedvez. A sebességet ebből nem tudjuk meg.' if gibbs else 'A negatív ΔH° állandó nyomáson hőleadást jelent. Önmagában nem dönti el a spontaneitást.'], {})
        if gibbs:
            methanol_g = task

    papers.append(dict(id='retake-f', title='F · Mixed theory and two reconstructed calculations',
        titleHu='F · Vegyes elmélet és két rekonstruált számolás',
        description='45 minutes, 40 points. Thirteen selected questions from A–E and two photo-based calculations with practice data. Each wrong theory answer costs one point.',
        descriptionHu='45 perc, 40 pont. Tizenhárom válogatott kérdés az A–E sorokból, majd két, a fotó alapján készített számolás gyakorlóadatokkal. Hibás elméleti válaszonként egy pont levonás jár.',
        exerciseIds=[f'chem-retake-{letter}-{i}' for i,letter in enumerate('abcdeabcdeabc',1)]+[lime,methanol_g]))
    guides[1:1] = [
        dict(title='Water hardness and lime purity',titleHu='Vízkeménység és a mész tisztasága',
             text='Identify the demand in mmol/L. The revised L7 example uses carbonate hardness plus free CO₂. Multiply by 56 for g CaO/m³, scale by flow and convert g to kg. Divide by the active mass fraction for commercial lime. Add a separate Mg term only if the stated model calls for it.',
             textHu='Az új 7. előadásban a karbonátkeménységhez a szabad CO₂-t kell hozzáadni mmol/l-ben. Az 56-os szorzóval g CaO/m³-t kapsz. Szorozz a napi víztérfogattal, válts kilogrammra és ossz a tisztaság tört alakjával. Külön Mg-tagot csak akkor adj hozzá, ha a feladat modellje kéri.',
             formula=r'm=\frac{56(c_{\rm CH}+c_{\rm CO_2})V}{1000\,w}'),
        dict(title='Read the symbol before choosing the table', titleHu='Először nézd meg, melyik mennyiséget kérik',
             text='The photo asks for Gibbs energy. Use ΔfG° for ΔrG°. For a Hess enthalpy problem use ΔfH° for ΔrH°. Match phases and multiply by the balanced coefficients before subtracting the reactant sum from the product sum. These exercises supply fresh data where the photo is unclear.',
             textHu='A fotó Gibbs-szabadenergiát kér, ehhez ΔfG° adatok kellenek. A Hess-törvényes entalpiafeladathoz ΔfH° értékeket használj. Ellenőrizd a halmazállapotot, szorozz az együtthatókkal, majd a termékek összegéből vond ki a kiindulási anyagokét. Ahol a fotó homályos, gyakorlóadatokat adunk.',
             formula=r'\Delta_r X^\circ=\sum_p\nu\Delta_f X^\circ-\sum_r\nu\Delta_f X^\circ,\quad X=H,G')]
    lecture_tasks(calc)


def lecture_tasks(calc):
    """Match every lesson-end card to the stable source ID, including extensions."""
    bank = json.loads((Path(__file__).resolve().parents[1] / 'src/main/resources/study/chemistry-v1.json').read_text(encoding='utf-8'))
    remaining = {key: int(m['id'].split('-')[-1]) for m in bank['modules'] for key in m['practiceIds']}
    source = {e['id']: e for e in bank['exercises']}

    def add(key, page, kind, title, prompt, labels, feedback, *steps):
        item = source['chem-'+key]
        lecture = remaining.pop(item['id'])
        labels, feedback = labels.split('|'), feedback.split('|')
        weights = {1:[6], 2:[2,4], 3:[2,2,4]}[len(item['fields'])]
        fields = [(f['id'], f['label'], label, f['unit'], f['expected'], weight, f['explanation'], note)
                  for f, label, note, weight in zip(item['fields'], labels, feedback, weights, strict=True)]
        reference = f'L{lecture}' + (f' · {page}' if page else '')
        calc('review-'+key, item['title'].removesuffix(' · 1'), title, kind, item['prompt'], prompt,
             reference, 'lecture' if page else 'extension', fields, item['steps'], list(steps), {})

    add('calc-1-1', None, 'amount', 'Anyagmennyiség és oxigéntömeg',
        '54 g vízben mennyi a víz anyagmennyisége és az oxigénatomok össztömege? M(H₂O) = 18,0 g/mol, M(O) = 16,0 g/mol.',
        'Víz anyagmennyisége|Oxigén tömege','A tömeget oszd a moláris tömeggel.|Minden vízmolekulában egy oxigénatom van.',
        r'\(n=54/18=3\ \mathrm{mol}\).',r'Az oxigénatomok anyagmennyisége ugyanennyi, ezért \(m_O=3\times16=48\ \mathrm g\).')
    add('calc-2-1', None, 'ratio', 'Víz–cement arány',
        '300 kg cementhez a tervezett víz–cement tömegarány 0,48. Keveréskor még 15 kg víz kerül bele. Mennyi volt a tervezett víztömeg, és mekkora lett a tényleges arány?',
        'Tervezett víztömeg|Tényleges víz–cement arány','A cement tömegét szorozd a tervezett aránnyal.|Az összes víz tömegét oszd a cementével.',
        r'\(m=0{,}48\times300=144\ \mathrm{kg}\).',r'A cement tömege változatlan. \(w/c=(144+15)/300=0{,}53\).')
    add('slide-3-gibbs', 24, 'formation', 'Három reakció Gibbs-szabadenergiája',
        'A megadott képződési szabadenergiák kJ/mol-ban adottak. CO₂ −394, H₂O −228, glükóz −910, NH₃ −16, CH₄ −50, metil-amin +32, glicin −370, H₂ és O₂ 0. Számítsd ki a ΔG értékeket a rendezett egyenletekre. ① 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂. ② NH₃ + CH₄ → CH₃NH₂ + H₂. ③ NH₃ + 2CO₂ + 3H₂ → NH₂CH₂COOH + 2H₂O. A harmadik egyenlet a dia javított változata.',
        'Glükóz ΔG|Metil-amin ΔG|Glicin ΔG','Mindkét kiindulási anyag együtthatója hat.|A H₂ képződési értéke nulla.|Két CO₂ és két termékoldali víz kell az atommérleghez.',
        r'Összegezd az együtthatóval szorzott értékeket oldalanként. A termékekéből vond ki a kiindulási oldalét.',
        r'Glükózra \(-910-6(-394)-6(-228)=2822\ \mathrm{kJ/mol}\).',
        r'Metil-aminra \(32-(-16)-(-50)=98\ \mathrm{kJ/mol}\).',
        r'Glicinre \(-370+2(-228)-(-16)-2(-394)=-22\ \mathrm{kJ/mol}\). A dián szereplő +40 rendezetlen egyenletből adódik.')
    add('slide-3-propane', 25, 'formation', 'Hess-törvény egy kilogramm propánra',
        '1,000 kg propán (44,09 g/mol) tökéletesen elég CO₂(g) és H₂O(l) keletkezésével. A képződéshők kJ/mol-ban rendre propán −103,8, CO₂ −393,5, folyékony víz −285,8 és O₂ 0. Számítsd ki a moláris reakcióentalpiát és a felszabaduló hő pozitív nagyságát.',
        'Moláris reakcióentalpia|Felszabaduló hő','A CO₂ együtthatója 3, a vízé 4.|A tömeget grammban használd, a kJ-t váltsd MJ-ra.',
        r'\(\mathrm{C_3H_8+5O_2\to3CO_2+4H_2O(l)}\). A folyékony víz adatát válaszd.',
        r'\(\Delta_r H=3(-393.5)+4(-285.8)-(-103.8)=-2219.9\ \mathrm{kJ/mol}\).',
        r'\(Q=-(1000/44.09)\Delta_r H/1000=50.3493\ \mathrm{MJ}\). A hőleadás nagysága pozitív.')
    add('slide-3-diamond', '36 (I)', 'hess', 'Hess-törvény grafitra és gyémántra',
        'A korábbi diasorban a grafit és a gyémánt égése ugyanahhoz a CO₂ végállapothoz vezet. A felszabaduló hő rendre 393,5 és 395,4 kJ/mol. Mennyi a grafit → gyémánt átalakulás ΔH értéke?',
        'Átalakulási entalpia','Fordítsd meg a gyémánt égését, és az előjelét is váltsd át.',
        'A grafit égését hagyd meg, a gyémántét fordítsd meg. A CO₂ és az O₂ a két oldalról kiesik.',
        r'\(\Delta H=-393.5+395.4=+1.9\ \mathrm{kJ/mol}\). A pozitív előjel hőfelvételt jelent.')
    add('calc-new-gas-pressure', 8, 'gas', 'Zárt gázpalack nyomása',
        'Egy merev, zárt palackban 20 °C-on 10,0 bar az abszolút nyomás. A gázt 100 °C-ra melegítjük. Ideális gázt feltételezve add meg a két abszolút hőmérsékletet és a végső abszolút nyomást.',
        'Kezdeti hőmérséklet|Végső hőmérséklet|Végső nyomás','Adj hozzá 273,15-öt.|A második hőmérsékletet is kelvinre váltsd.|Állandó térfogat és anyagmennyiség mellett p/T állandó.',
        r'\(T_1=293.15\ \mathrm K,\quad T_2=373.15\ \mathrm K\).',r'Az ideális gáztörvényből \(p_2=p_1T_2/T_1=12.729\ \mathrm{bar}\). Celsius-fokokból nem képezhető ilyen arány.')
    add('slide-4-first-order', 21, 'kinetics', 'A ciklobután bomlása',
        '450 °C-on az elsőrendű bomlás sebességi állandója 8,2 × 10⁻³ s⁻¹. Mikor marad a kezdeti ciklobután-koncentráció 20%-a? Add meg másodpercben és percben.',
        'Eltelt idő másodpercben|Eltelt idő percben','A megmaradt hányad 0,20.|A másodpercek számát oszd 60-nal.',
        r'\([A]/[A]_0=e^{-kt}=0.20\). Vedd mindkét oldal természetes logaritmusát.',
        r'\(t=-\ln(0.20)/0.0082=196.273\ \mathrm s=3.2712\ \mathrm{min}\).')
    add('slide-4-ice', 22, 'ice', 'Egyensúlyi koncentrációk ICE-táblával',
        'N₂O₄ ⇌ 2NO₂ esetén 25 °C-on Kc = 4,63 × 10⁻³, a koncentrációkat mol/l-ben mérjük. Kezdetben [N₂O₄] = 1,00 mol/l, [NO₂] = 0. Mennyi N₂O₄ bomlik el literenként, és mekkora a két egyensúlyi koncentráció? Tarts meg legalább négy értékes jegyet.',
        'Elbomlott N₂O₄|Egyensúlyi N₂O₄|Egyensúlyi NO₂','A pozitív gyököt válaszd.|Az induló értékből vond ki x-et.|Minden elbomló molekulából kettő keletkezik.',
        r'Ha x bomlik el, az egyensúlyi értékek \(1-x\) és \(2x\).',r'\(K_c=(2x)^2/(1-x)\), így \(4x^2+0.00463x-0.00463=0\).',
        r'A negatív gyök nem fizikai. \(x=0.0334482\), így a két koncentráció 0,966552 és 0,0668964 mol/l. Csak a végén kerekíts.')
    add('slide-5-lhv', 35, 'lhv', 'Tatabányai szén fűtőértéke',
        'Az égéshő 22 600 kJ/kg, a hidrogéntartalom 4,70 tömeg%, a nedvességtartalom 14,5 tömeg%. A párolgási korrekció 2500 kJ/kg víz. Mennyi víz jut egy kilogramm tüzelőanyagra, és mekkora a fűtőérték?',
        'Összes víz kilogrammonként|Fűtőérték','A hidrogén tömegének kilencszerese a keletkező vízé.|Az égéshőből vond le a víz párolgási hőjét.',
        r'1 kg szénre \(m_w=9(0.047)+0.145=0.568\ \mathrm{kg}\). A kilences szorzó a víz és a benne lévő hidrogén tömegaránya.',
        r'\(\mathrm{LHV}=22600-2500(0.568)=21180\ \mathrm{kJ/kg}\).')
    add('calc-new-boiler', 36, 'boiler', 'Kazán óránkénti szénigénye',
        'Egy óra alatt 2000 kg telített gőzt állítunk elő 15 °C-os vízből 168 °C-on, 6,5 bar túlnyomáson. A fajhő 4,181 kJ/(kg·K), a párolgáshő 2048 kJ/kg, a szén fűtőértéke 15 MJ/kg, a hatásfok 68%. Mennyi hő kell a melegítéshez, mennyi a teljes hasznos hő és mennyi szén fogy egy óra alatt?',
        'Melegítési hő|Összes hasznos hő|Egy óra szénigénye','A tömeget, a fajhőt és a hőmérséklet-változást szorozd össze.|Add hozzá az elpárologtatás hőjét.|Ossz a hatásfokkal és a fűtőértékkel.',
        r'\(Q_1=2000(4.181)(168-15)/1000=1279.386\ \mathrm{MJ}\).',
        r'\(Q_2=2000(2048)/1000=4096\ \mathrm{MJ}\). Így \(Q=5375.386\ \mathrm{MJ}\).',
        r'Csak a bevitt energia 68%-a hasznosul. \(m=5375.386/(0.68\times15)\approx527\ \mathrm{kg}\).')
    add('calc-new-excess-air', 37, 'air', 'Légfelesleg nedves füstgázból',
        'A nedves füstgáz térfogatszázalékai CO₂ 10,78%, H₂O 13,55%, N₂ 73,48%, O₂ 1,77%. A levegő 21% O₂-t és 79% N₂-t tartalmaz. Teljes égést és nitrogénmentes tüzelőanyagot feltételezve az O₂/N₂ arányból számítsd ki a légtényezőt és a légfelesleget. A dián a százalékok összege 99,58%, az arány így is használható.',
        'Légtényező|Légfelesleg','A nitrogénből következtess a bevitt oxigénre.|Az 1 fölötti részt szorozd százzal.',
        r'A bevitt oxigén \(73.48\times21/79\). Ebből vonj le 1,77-et az elfogyott oxigénhez.',
        r'\(\lambda=\frac{21}{21-79(1.77/73.48)}=1.09965\), tehát \(100(\lambda-1)\approx9.965\%\).',
        r'A dia rövid közelítése \(\lambda\approx21/(21-O_2\%)\). A nedves értékkel ez 9,2% légfelesleget ad. A feladat a pontosabb, nitrogénes módszert kéri.')
    add('calc-new-bernoulli', 28, 'flow', 'Nyomás emelkedő csőben',
        'Állandósult, veszteségmentes, összenyomhatatlan vízáramlásnál p₁ = 150 000 Pa, v₁ = 5 m/s, h₁ = 0, v₂ = 10 m/s, h₂ = 2 m. A sűrűség 1000 kg/m³, g = 9,8 m/s². Mekkora az A₂/A₁ arány és a második pont nyomása azonos vonatkoztatási alapon?',
        'A₂/A₁ keresztmetszetarány|Kilépő nyomás','Állandó térfogatáramnál a terület és a sebesség fordítottan arányos.|A gyorsulás és az emelkedés is csökkenti a nyomást.',
        r'\(A_2/A_1=v_1/v_2=5/10=0.5\).',r'\(p_2=p_1+\rho(v_1^2-v_2^2)/2+\rho g(h_1-h_2)\).',r'\(150000-37500-19600=92900\ \mathrm{Pa}\).')
    add('slide-6-vi', 32, 'viscosity', 'Az olaj viszkozitási indexe',
        'Az olaj kinematikai viszkozitása 40 °C-on 126 mm²/s, 100 °C-on 11,6 mm²/s. A hozzá illő referenciaolajok 40 °C-os értékei L = 166 és H = 119,5 mm²/s. Mennyi a klasszikus viszkozitási index?',
        'Viszkozitási index','U az olaj 40 °C-on mért értéke.',
        'A 100 °C-os adat alapján választjuk ki a referenciaolajokat. A képletbe a három 40 °C-os érték kerül.',
        r'\(\mathrm{VI}=100\frac{L-U}{L-H}=100\frac{166-126}{166-119.5}=86.02\). Az index dimenzió nélküli.')
    add('slide-7-hardness', 27, 'hardness', 'Karbonát-, nemkarbonát- és összes keménység',
        'Egy liter vízben 243 mg Ca(HCO₃)₂, 90 mg MgSO₄ és 120 mg NaCl van. A két keménységet okozó só moláris tömege rendre 162 és 120 g/mol, a CaO-é 56 g/mol. Add meg a változó, az állandó és az összes keménységet mg CaO/l egységben.',
        'Változó keménység|Állandó keménység|Összes keménység','A hidrogén-karbonátot számítsd át CaO-egyenértékre.|A magnézium-szulfát egy móljára egy mol CaO-egyenérték jut.|A NaCl egyik keménységhez sem járul hozzá.',
        r'Az első só \(243/162=1.5\ \mathrm{mmol/L}\). A karbonátkeménység \(1.5\times56=84\ \mathrm{mg/L}\) CaO-ban.',
        r'A szulfátból \(90/120=0.75\ \mathrm{mmol/L}\), így \(0.75\times56=42\ \mathrm{mg/L}\).',
        r'Összesen \(84+42=126\ \mathrm{mg/L}\) CaO-egyenérték. A nátrium nem Ca²⁺ vagy Mg²⁺ ion.')
    add('slide-7-lime-new', 28, 'lime', 'A vízlágyításhoz szükséges tiszta CaO',
        'A karbonátkeménység 2,2 mmol CaO/l, a szabad CO₂ 0,3 mmol/l, a napi víztérfogat 1000 m³. A dia egyszerűsített modelljében D = 56(CH + CO₂) g/m³. Számold ki az adagot és a napi tiszta CaO-tömeget. Nincs külön magnéziumkorrekció.',
        'Tiszta CaO adagja|Napi tiszta CaO-tömeg','Az összeget szorozd a CaO moláris tömegével.|Az adag és a térfogat szorzatát váltsd grammról kilogrammra.',
        r'\(D=56(2.2+0.3)=140\ \mathrm{g/m^3}\). Az 1 mg/l és az 1 g/m³ azonos.',
        r'\(m=140(1000)/1000=140\ \mathrm{kg}\) naponta. Kereskedelmi mésznél ezt még osztani kellene a tisztaság tört alakjával.')
    calc('lime-magnesium', 'Earlier lime model with magnesium', 'Korábbi mészadagolási modell magnéziummal', 'lime',
         'In the earlier L7 model use D = 56(KK + MgK + CO₂) g/m³. Carbonate hardness KK is 1.8, the separate magnesium term MgK is 0.4 and free CO₂ is 0.3, all in mmol/L. For 1000 m³/day, find the pure dose and daily pure CaO mass.',
         'A korábbi modellben D = 56(KK + MgK + CO₂) g/m³. A karbonátkeménység 1,8, a külön magnéziumtag 0,4, a szabad CO₂ 0,3 mmol/l. A víztérfogat 1000 m³ naponta. Mennyi a tiszta adag és a napi tiszta CaO-tömeg?',
         'L7 · 23 (I)', 'lecture',
         [('dose','Pure CaO dose','Tiszta CaO adagja','g/m³',140,2,'Include the explicitly given Mg term.','A feladat előírja a külön Mg-tagot.'),
          ('daily','Pure CaO per day','Tiszta CaO naponta','kg',140,4,'Convert g to kg after scaling by volume.','A térfogattal való szorzás után válts kilogrammra.')],
         [r'\(D=56(1.8+0.4+0.3)=140\ \mathrm{g/m^3}\). This version explicitly adds magnesium.',r'\(m=140\times1000/1000=140\ \mathrm{kg/day}\).'],
         [r'\(D=56(1.8+0.4+0.3)=140\ \mathrm{g/m^3}\). Ez a változat külön megadja a magnéziumtagot.',r'\(m=140\times1000/1000=140\ \mathrm{kg}\) naponta.'], {})
    add('slide-8-sodium', 12, 'faraday', 'Nátrium előállítása olvadékból',
        'Olvadt NaCl elektrolízise során 10 000 A folyik 2 órán át. Az áramhatásfok 100%, M(Na) = 23 g/mol, F = 96 487 C/mol. Mennyi töltés halad át, és hány kg nátrium keletkezik?',
        'Áthaladt töltés|Nátrium tömege','Az idő másodpercben kell.|Egy Na⁺ ion egy elektront vesz fel.',
        r'\(Q=It=10000\times2\times3600=72000000\ \mathrm C\).',
        r'\(\mathrm{Na^++e^-\to Na}\), tehát \(z=1\).',r'\(m=QM/(zF)=17162.93\ \mathrm g=17.163\ \mathrm{kg}\).')
    add('slide-9-penetration', 30, 'corrosion', 'Az alumínium éves vastagságvesztesége',
        'Az alumínium egyenletes oldódásánál j = 1,00 mA/cm², ρ = 2,70 g/cm³, M = 27,0 g/mol, z = 3, F = 96 500 C/mol. Számolj 1 cm² felülettel, 365 nappal és 100% áramhatásfokkal. Mennyi az éves töltés, tömegveszteség és vastagságveszteség?',
        'Éves töltés 1 cm²-en|Éves tömegveszteség|Éves vastagságveszteség','1 cm²-en az áram 0,001 A.|Az alumínium atomonként három elektront ad le.|Ossz a sűrűséggel és a felülettel, majd válts milliméterre.',
        r'\(Q=0.001(365)(24)(3600)=31536\ \mathrm C\).',
        r'\(m=31536(27)/(3\times96500)=2.94118\ \mathrm g\).',
        r'\(d=m/(\rho A)=1.08933\ \mathrm{cm}=10.8933\ \mathrm{mm}\). Ez egyenletes anyagveszteség.')
    add('slide-9-nernst', 31, 'nernst', 'Réz–cink cella és a Nernst-egyenlet',
        '25 °C-on E°Cu = +0,34 V, E°Zn = −0,76 V. A Zn²⁺ koncentrációja 0,50, a Cu²⁺ koncentrációja 0,15 mol/l. Ideális oldatban Zn + Cu²⁺ → Zn²⁺ + Cu. Az E = E° − (0,059/2) log₁₀(Q) összefüggéssel határozd meg E°, Q és E értékét.',
        'Standard cellafeszültség|Reakcióhányados|Cellafeszültség','A katód redukciós potenciáljából vond ki az anódét.|A tiszta szilárd fémek aktivitása egy.|Tízes alapú logaritmust használj.',
        r'\(E^\circ=0.34-(-0.76)=1.10\ \mathrm V\).',r'\(Q=0.50/0.15=3.33333\). A termékion kerül a számlálóba.',
        r'\(E=1.10-(0.059/2)\log_{10}(3.33333)=1.08458\ \mathrm V\).')
    add('slide-10-wash', 23, 'wash', 'Szénmosás és hamumérleg',
        '1000 kg, 25% hamut tartalmazó szenet szétválasztunk 10% hamutartalmú mosott szénre és 65% hamutartalmú meddőre. Más tömegáram nincs. Mekkora a két termék tömege?',
        'Mosott szén|Meddő','A teljes tömeg és a hamu tömege is megmarad.|A meddő hamutartalma a nagyobb.',
        r'Jelölje C a mosott szén és R a meddő tömegét. \(C+R=1000\) és \(0.10C+0.65R=250\).',
        r'Behelyettesítve \(0.55R=150\), tehát \(R=272.727\ \mathrm{kg}\) és \(C=727.273\ \mathrm{kg}\).')
    add('slide-10-producer', 24, 'producer', 'Generátorgáz térfogata',
        '10,0 tonna szén 55 tömeg% elemi szenet tartalmaz. Ez teljesen átalakul a 2C + O₂ → 2CO reakcióban, a többi összetevő közömbös. A száraz levegő 21% O₂ és 79% N₂. M(C) = 12 kg/kmol, a normál moláris térfogat 22,41 Nm³/kmol. Mennyi a CO, a szükséges levegő és a száraz CO + N₂ térfogata?',
        'CO térfogata|Szükséges levegő|Száraz generátorgáz','Minden mol szénből egy mol CO lesz.|A szén felének megfelelő anyagmennyiségű O₂ kell, a levegőnek csak 21%-a O₂.|A CO-hoz csak a levegő nitrogénjét add.',
        r'\(n_C=10000(0.55)/12=458.3333\ \mathrm{kmol}\).',
        r'\(V_{CO}=n_C(22.41)=10271.25\ \mathrm{Nm^3}\), \(V_{air}=V_{CO}/(2\times0.21)=24455.36\ \mathrm{Nm^3}\).',
        r'\(V=V_{CO}+0.79V_{air}=29590.98\ \mathrm{Nm^3}\). Az eredeti adatokkal számolj, közben ne kerekíts.')
    add('slide-10-watergas', 25, 'watergas', 'Vízgáz térfogata',
        '10,0 tonna szén 55 tömeg% elemi szenet tartalmaz. Minden elemi szén reagál a C + H₂O → CO + H₂ egyenlet szerint. A többi összetevő közömbös. M(C) = 12 kg/kmol, a normál moláris térfogat 22,41 Nm³/kmol. Mennyi az elemi szén anyagmennyisége és a száraz vízgáz térfogata?',
        'Elemi szén anyagmennyisége|CO és H₂ együttes térfogata','A szén tömegét oszd a moláris tömegével.|Egy mol szénből két mol gáz lesz.',
        r'\(n_C=10000(0.55)/12=458.3333\ \mathrm{kmol}\).',
        r'A CO és a H₂ térfogata azonos. \(V=2n_C(22.41)=20542.5\ \mathrm{Nm^3}\). Nincs levegőből származó nitrogén.')
    add('slide-10-mixedgas', 26, 'mixedgas', 'Kevert gáz hőmérlege',
        'A dia közelítésében 2C + O₂ → 2CO esetén mol O₂-enként 246 kJ szabadul fel. A C + H₂O → CO + H₂ reakció mol vízgőzönként 118,6 kJ-t igényel. Más hőigény vagy veszteség nincs. A levegő 21% O₂, a normál moláris térfogat 22,41 Nm³/kmol, M(H₂O) = 18 kg/kmol. Hőegyensúlyban mennyi a gőz/O₂ mólarány és a gőz tömege normál köbméter levegőnként?',
        'Gőz és O₂ mólaránya|Gőztömeg egységnyi levegőtérfogatra','Tedd egyenlővé a leadott és felvett hőt.|Egy kmol oxigénhez 1/0,21 kmol levegő kell.',
        r'\(246n_{O_2}=118.6n_{H_2O}\), így \(r=246/118.6=2.0742\).',
        r'1 kmol O₂-re \(m=18r\ \mathrm{kg}\), a levegő térfogata \(22.41/0.21\ \mathrm{Nm^3}\).',
        r'\(m/V=18r(0.21)/22.41=0.349865\ \mathrm{kg/Nm^3}\).')
    add('calc-11-1', None, 'decay', 'Az anyaizotóp aktivitása',
        'Az anyaizotóp kezdeti aktivitása 1600 Bq, felezési ideje 4 óra. A leányelemek aktivitását hagyd figyelmen kívül. Mennyi marad 12 óra után, és mikor marad 25%?',
        'Megmaradt aktivitás|A 25%-ig eltelt idő','12 óra három felezési idő.|Negyedrészhez kétszer kell felezni.',
        r'\(A=1600\times2^{-12/4}=200\ \mathrm{Bq}\).',r'\(0.25=2^{-2}\), ezért \(t=2\times4=8\ \mathrm h\).')
    add('calc-12-1', None, 'thrust', 'Kétáramú hajtómű tolóereje',
        'A hajtómű teljes légárama 180 kg/s. A külső és belső tömegáram aránya 5. A repülés sebessége 200 m/s, a belső kilépő sebesség 500 m/s, a külső 260 m/s. A tüzelőanyag tömegét és a nyomásból eredő tolóerőt hanyagold el. Add meg a két tömegáramot és a teljes tolóerőt.',
        'Belső tömegáram|Külső tömegáram|Teljes tolóerő','Az összesen hat rész közül egy a belső áram.|Ötszörözd a belső áramot.|Mindkét tömegáramot a saját sebességváltozásával szorozd.',
        r'\(\dot m_c=180/(1+5)=30\ \mathrm{kg/s}\).',r'\(\dot m_b=5\times30=150\ \mathrm{kg/s}\).',
        r'\(F=30(500-200)+150(260-200)=18000\ \mathrm N\).')
    assert not remaining, f'Missing bilingual end calculations: {remaining}'
