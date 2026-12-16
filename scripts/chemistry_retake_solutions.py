"""Bilingual post-grading derivations. One row pairs the rationale with shared TeX."""


def explain(exercises):
    pending = {e["id"].removeprefix("chem-retake-"): e for e in exercises
               if e["fields"][0]["kind"] == "numeric"}

    def solve(key, *rows):
        task = pending.pop(key)
        assert len(rows) >= 3
        for index, target in enumerate((task, task["hu"])):
            target["steps"] = [row[index] + (r" \(" + row[2] + r"\)" if len(row) == 3 else "")
                               for row in rows]

    for key, j, M, z, rho in [
        ("iron", .8, 55.8, 2, 7.87), ("zinc", .35, 65.4, 2, 7.14),
        ("review-slide-9-penetration", 1, 27, 3, 2.70)
    ]:
        q = j * 31536
        m = q * M / (z * 96500)
        solve(key,
            ("Take a patch of one square centimetre. Multiply by its area and convert milliamps to amps.",
             "Válassz egy négyzetcentiméteres felületet. Szorozd meg vele az áramsűrűséget, majd a milliampert váltsd amperre.",
             rf"I=jS/1000={j}\cdot1/1000={j/1000:g}\ \mathrm A"),
            ("An ampere is a coulomb per second. Count the seconds of exposure.",
             "Egy amper másodpercenként egy coulomb töltést jelent. Ezért kell az évet másodpercre átváltani.",
             r"t=365\cdot24\cdot3600=31\,536\,000\ \mathrm s"),
            ("At constant current, add up the charge over the whole year.",
             "Állandó áramnál az idővel szorozva kapod meg az egy év alatt átment töltést.",
             rf"Q=It={j/1000:g}\cdot31536000={q:g}\ \mathrm C"),
            ("Divide by F for moles of electrons and by z for moles of metal. Multiply by the molar mass.",
             "F-fel osztva az elektronok mólszámát kapod. Egy fématom z elektront ad le, ezért ossz z-vel is, majd szorozz a moláris tömeggel.",
             rf"m=\frac{{{q:g}\cdot {M}}}{{{z}\cdot96500}}\approx {m:.6g}\ \mathrm g"),
            ("Mass divided by density gives volume. Spread that loss evenly over the patch to obtain depth.",
             "A tömeget a sűrűséggel osztva térfogatot kapsz. Oszd el a felülettel, így a hiányzó réteg vastagsága marad.",
             rf"d=\frac{{m}}{{\rho S}}\approx\frac{{{m:.6g}}}{{{rho}\cdot1}}\approx {m/rho:.6g}\ \mathrm{{cm}}"),
            ("Convert centimetres to millimetres. This is the average loss in one year. Local pits can be deeper.",
             "Egy centiméter tíz milliméter. Ez az éves átlagos veszteség, a helyi korróziós gödrök mélyebbek is lehetnek.",
             rf"d\approx {m/rho*10:.6g}\ \mathrm{{mm}}"))

    for key, p, a, b in [("cylinder",15,25,150), ("cylinder-new",12,20,80),
                        ("review-calc-new-gas-pressure",10,20,100)]:
        t, u = a + 273.15, b + 273.15
        solve(key,
            ("Celsius zero is arbitrary. Convert the initial temperature to the absolute scale before forming a ratio.",
             "A Celsius-skála nullája nem az abszolút nulla. Hányadoshoz először a kezdőhőmérsékletet váltsd kelvinre.",
             rf"T_1={a}+273.15={t}\ \mathrm K"),
            ("Convert the final temperature on the same scale.",
             "A végső hőmérséklethez is add hozzá ugyanazt az eltolást.",
             rf"T_2={b}+273.15={u}\ \mathrm K"),
            ("The pressure is already absolute. Multiply by the temperature ratio, with the hotter state on top.",
             "A nyomás már abszolút. Szorozd meg a hőmérsékletek arányával. A végállapot kerüljön a számlálóba.",
             rf"p_2={p}\frac{{{u}}}{{{t}}}\approx {p*u/t:.6g}\ \mathrm{{bar}}"),
            ("The kelvins cancel. Heating at fixed volume must raise the pressure, so a lower result signals an inverted ratio.",
             "A kelvin kiesik, így bar marad. Melegítéskor merev palackban nő a nyomás. Ha kisebb értéket kaptál, ellenőrizd a tört sorrendjét."))

    for key, a, t, half, unit in [("decay-two",800,10.54,5.27,"MBq"),
                                  ("decay-three",960,15.81,5.27,"MBq"),
                                  ("review-calc-11-1",1600,12,4,"Bq")]:
        n = round(t/half)
        f = 2**(-n)
        rows = [
            ("Use the same time unit above and below. The quotient counts half-lives.",
             "Az időket azonos egységben oszd el egymással. A hányados az eltelt felezési idők száma.",
             rf"n={t}/{half}={n}"),
            ("Each interval halves what remains. Multiply by one half repeatedly.",
             "Minden időszakban a még meglévő aktivitás feleződik. Ezért kell többször egyketteddel szorozni.",
             rf"f=(1/2)^{n}={f}"),
            ("Scale the initial activity by the remaining fraction. The activity unit stays the same.",
             "A kezdeti aktivitást a megmaradt hányaddal szorozd. Az aktivitás egysége változatlan.",
             rf"A={a}\cdot {f}={a*f:g}\ \mathrm{{{unit}}}")]
        if unit == "Bq":
            rows.append(("For the second question, start again at the initial activity. A quarter means two halvings.",
                         "A második kérdésben ismét a kezdőállapotból indulj. A negyedrész két felezést jelent.",
                         r"t=4\log_2(1/0.25)=4\cdot2=8\ \mathrm h"))
        solve(key, *rows)

    for key, nitrogen, oxygen in [("air-wet",73.075,1.925), ("air-second",72.68,3.32),
                                  ("review-calc-new-excess-air",73.48,1.77)]:
        supplied = nitrogen * 21 / 79
        used = supplied - oxygen
        ratio = supplied / used
        solve(key,
            ("Read both wet percentages as proportional mole amounts. A common rescaling cancels in their ratio.",
             "A két nedves térfogatszázalékot a mólszámokkal arányos értékként használd. A közös átskálázás az arányból kiesik.",
             rf"N_2:O_2={nitrogen}:{oxygen}"),
            ("Every 79 parts of nitrogen came with 21 parts of oxygen. Recover the oxygen originally supplied.",
             "A levegőben 79 rész nitrogénnel 21 rész oxigén érkezett. A megmaradt nitrogénből így számítható vissza a bevitt oxigén.",
             rf"n_{{\rm in}}={nitrogen}\cdot21/79\approx {supplied:.7g}"),
            ("The measured free oxygen did not react. Subtract it to recover the theoretical demand for complete combustion.",
             "A füstgázban mért szabad oxigén nem reagált. Vond le a bevittből, így megkapod a teljes égés elméleti oxigénigényét.",
             rf"n_{{\rm used}}=n_{{\rm in}}-{oxygen}\approx {used:.7g}"),
            ("The oxygen fraction of the incoming air is fixed. The same ratio therefore applies to air. Keep unrounded amounts.",
             "A levegő oxigénaránya állandó, így a két oxigénmennyiség aránya a levegő arányát is megadja. Használd a kerekítetlen értékeket.",
             rf"\lambda=n_{{\rm in}}/n_{{\rm used}}\approx {ratio:.7g}"),
            ("One represents exactly the air required. Convert only the part above one to percent.",
             "Az 1 a pontosan szükséges levegőt jelenti. Csak az ezen felüli részt váltsd százalékra.",
             rf"E=100(\lambda-1)\approx {100*(ratio-1):.6g}\%"))

    for copper in (True, False):
        i, seconds, M, z, F = (2.5,2400,63.5,2,96500) if copper else (10000,7200,23,1,96487)
        q = i * seconds
        m = q*M/(z*F)
        solve("copper" if copper else "review-slide-8-sodium",
            ("Convert the operating time to seconds so that amperes times seconds give coulombs.",
             "Az időt másodpercre váltsd, mert az amper és a másodperc szorzata ad coulombot.",
             r"t=40\cdot60=2400\ \mathrm s" if copper else r"t=2\cdot3600=7200\ \mathrm s"),
            ("Accumulate the charge carried by the steady current.",
             "Szorozd az állandó áramot az idővel, így megkapod a teljes áthaladt töltést.",
             rf"Q={i}\cdot {seconds}={q:g}\ \mathrm C" if copper else r"Q=10000\cdot7200=72\,000\,000\ \mathrm C"),
            ("Balance the ion charge with electrons. The electron coefficient determines the divisor z.",
             "Annyi elektront adj az ionhoz, hogy semleges atom keletkezzen. Az elektron együtthatója lesz a z osztó.",
             r"\mathrm{Cu^{2+}+2e^-\to Cu},\quad z=2" if copper else r"\mathrm{Na^++e^-\to Na},\quad z=1"),
            ("Q/F gives moles of electrons. Divide by z and multiply by grams per mole of metal.",
             "Q/F az elektronok mólszáma. Ezt z-vel osztva a fém mólszámát kapod, majd a moláris tömegével szorozva grammot.",
             rf"m_{{\rm th}}=\frac{{{int(q)}\cdot {M}}}{{{z}\cdot {F}}}\approx {m:.7g}\ \mathrm g"),
            ("Only 90% of the charge deposits copper. The actual mass must be smaller.",
             "A töltés 90%-a választ le rezet, ezért a tényleges tömeg az elméletinél kisebb.",
             r"m=0.90\,m_{\rm th}\approx1.77668\ \mathrm g") if copper else
            ("At 100% efficiency the full theoretical mass is obtained. Convert grams to kilograms.",
             "100% áramhatásfoknál a teljes elméleti tömeget megkapod. A grammot oszd ezerrel a kilogrammhoz.",
             r"m=1\cdot m_{\rm th}\approx17.1629\ \mathrm{kg}"))

    solve("gibbs",
        ("Match the enthalpy unit before subtracting. Divide joules by 1000.",
         "Kivonás előtt hozd az entrópiát az entalpiával összhangban kJ alapra. A joule értékét oszd ezerrel.",
         r"\Delta S=150/1000=0.150\ \mathrm{kJ/(mol\,K)}"),
        ("At the crossover the two terms cancel. Solve for temperature.",
         "A határhőmérsékleten a két tag kiegyenlíti egymást. Rendezd az egyenletet T-re.",
         r"0=45-T_0(0.150)\Rightarrow T_0=45/0.150=300\ \mathrm K"),
        ("Evaluate the entropy contribution at the requested temperature, which is already in kelvin.",
         "Számold ki az entrópiás tagot a kérdezett hőmérsékleten. Ez már kelvinben adott.",
         r"T\Delta S=350\cdot0.150=52.5\ \mathrm{kJ/mol}"),
        ("Subtract it from enthalpy. Above the crossover this positive entropy change favours the forward direction. Speed is a separate question.",
         "Vond le az entalpiából. A pozitív entrópiaváltozás miatt a határ felett az előrehaladás kedvező. A sebesség ebből nem derül ki.",
         r"\Delta G=45-52.5=-7.5\ \mathrm{kJ/mol}"))

    for key, terms, total, V in [("lime-purity","3.5+0.5",4,2000),
                                 ("review-slide-7-lime-new","2.2+0.3",2.5,1000),
                                 ("lime-magnesium","1.8+0.4+0.3",2.5,1000)]:
        dose = int(total*56)
        rows = [
            ("Include the extra magnesium demand because this model lists it separately.",
             "Ebben a modellben a magnézium külön mészigényt okoz. Ezt is add a karbonátkeménységhez és a szabad CO₂-hoz.")
            if key == "lime-magnesium" else
            ("Both carbonate hardness and free carbon dioxide consume lime. Add their demands in the same unit.",
             "A karbonátkeménység és a szabad szén-dioxid is fogyaszt meszet. Add össze a két igényt azonos egységben."),
            ("The two factors of 1000 cancel when converting millimoles per litre to moles per cubic metre.",
             "Egy köbméter ezer liter, egy mol ezer millimol. A két ezres tényező kiesik.",
             rf"{terms}={total}\ \mathrm{{mmol/L}}={total}\ \mathrm{{mol/m^3}}"),
            ("Each mole requires 56 g of pure CaO. Multiplying gives the dose per cubic metre.",
             "Minden mol igényhez 56 g tiszta CaO kell. A szorzat az egy köbméterre jutó adag.",
             rf"D=56\cdot {total}={dose}\ \mathrm{{g/m^3}}"),
            ("Multiply by the daily water volume and convert grams to kilograms.",
             "Szorozd az adagot a napi víztérfogattal. A köbméter kiesik, a maradó grammot váltsd kilogrammra.",
             rf"m_{{\rm CaO}}={dose}\cdot {V}/1000={dose*V//1000}\ \mathrm{{kg}}")]
        if key == "lime-purity":
            rows.append(("Only 0.80 kg of each kilogram is active. Divide by the fraction and multiply back to check.",
                         "Minden kilogrammban 0,80 kg a hatóanyag. Oszd el a tiszta igényt ezzel a törttel. Visszaszorzással ellenőrizd a napi adagot.",
                         r"m_{\rm mix}=448/0.80=560\ \mathrm{kg},\quad560\cdot0.80=448"))
        solve(key, *rows)

    for g in (True, False):
        name, co, methanol = ("G",-137.2,-162.3) if g else ("H",-110.5,-201.5)
        solve("methanol-g" if g else "methanol-h",
            ("Use the formation Gibbs energies throughout. Count molecules from the balanced reaction.",
             "Végig a képződési Gibbs-energiákat használd. Olvasd le a rendezett reakció együtthatóit.",
             r"\mathrm{CO(g)+2H_2(g)\to CH_3OH(g)}") if g else
            ("Use formation enthalpies throughout. Count molecules from the balanced reaction.",
             "Végig a képződési entalpiákat használd. Olvasd le a rendezett reakció együtthatóit.",
             r"\mathrm{CO(g)+2H_2(g)\to CH_3OH(g)}"),
            ("One CO and two H₂ are consumed. Hydrogen is an element in its reference state, so its formation value is zero.",
             "Egy mol CO és két mol H₂ fogy. A hidrogén referenciaállapotú elem, ezért a képződési értéke nulla.",
             rf"\sum_r\nu_i\Delta_f {name}_i^\circ=1({co})+2(0)={co}\ \mathrm{{kJ/mol}}"),
            ("One mole of gaseous methanol forms. The liquid would have a different table entry.",
             "Egy mol gázhalmazállapotú metanol keletkezik. A folyadékhoz más táblázati érték tartozna.",
             rf"\sum_p\nu_i\Delta_f {name}_i^\circ=1({methanol})={methanol}\ \mathrm{{kJ/mol}}"),
            ("Subtract the entire reactant sum. Subtracting a negative number adds its magnitude.",
             "A teljes kiindulási összeget vond ki. A zárójel fontos, mert negatív szám kivonásakor annak abszolút értékét hozzáadod.",
             rf"\Delta_r {name}^\circ={methanol}-({co})={methanol-co:.1f}\ \mathrm{{kJ/mol}}"),
            ("Negative standard Gibbs energy favours products under standard conditions. It does not predict speed.",
             "A negatív standard Gibbs-energia standard körülmények között a termékeknek kedvez. A sebességet ebből nem tudjuk meg.") if g else
            ("The negative sign means heat is released at constant pressure. Keep the sign for reaction enthalpy.",
             "A negatív előjel állandó nyomáson hőleadást jelent. A reakcióentalpia válaszában tartsd meg az előjelet."))

    solve("review-calc-1-1",
        ("One mole of water weighs 18 g. Divide the sample mass by that mass per mole.",
         "Egy mol víz 18 gramm. Oszd el a mintatömeget az egy molra jutó tömeggel.",
         r"n=54/18=3\ \mathrm{mol}"),
        ("Only H has a subscript of two. Each molecule contains one oxygen atom.",
         "A kettes index csak a hidrogénhez tartozik. Egy vízmolekulában egy oxigénatom van.",
         r"n_{\rm O}=1\cdot3=3\ \mathrm{mol}"),
        ("Use the atomic mass of oxygen. The remaining 6 g belongs to hydrogen.",
         "Az oxigénatom moláris tömegével szorozz. A maradék 6 gramm a hidrogén tömege.",
         r"m_{\rm O}=3\cdot16=48\ \mathrm g"))
    solve("review-calc-2-1",
        ("The ratio gives kilograms of water per kilogram of cement. Scale up to the batch.",
         "Az arány megadja, hány kg víz kell egy kg cementhez. Szorozd a teljes cementtömeggel.",
         r"W=0.48\cdot300=144\ \mathrm{kg}"),
        ("Only water was added, so only the numerator changes.",
         "Csak vizet adtunk hozzá, így csak a számláló változik.",
         r"W+\Delta W=144+15=159\ \mathrm{kg}"),
        ("Divide by the unchanged cement mass. Kilograms cancel and the ratio increases.",
         "Oszd el a változatlan cementtömeggel. A kg kiesik, és az arány a tervezettnél nagyobb.",
         r"r'=159/300=0.53"))
    solve("review-slide-3-gibbs",
        ("For each balanced reaction sum products and reactants separately in kJ/mol. Elemental O₂ and H₂ contribute zero.",
         "Minden rendezett egyenletnél külön összegezd a termékeket és a kiindulási anyagokat kJ/mol-ban. Az elemi O₂ és H₂ tagja nulla."),
        ("Glucose needs six CO₂ and six water molecules. Multiply both negative values by six.",
         "A glükózhoz hat CO₂ és hat vízmolekula kell. Mindkét negatív értéket szorozd hattal.",
         r"6(-394)+6(-228)=-3732"),
        ("Subtract this from the glucose value. The positive change means the standard forward reaction is uphill.",
         "Ezt vond ki a glükóz adatából. A pozitív eredmény standard körülmények között szabadenergia-növekedést jelent.",
         r"-910-(-3732)=+2822\ \mathrm{kJ/mol}"),
        ("For methylamine each coefficient is one. Preserve both minus signs in the reactant sum.",
         "A metil-aminnál minden együttható egy. Őrizd meg mindkét negatív előjelet a kiindulási összegben.",
         r"32+0-[(-16)+(-50)]=+98\ \mathrm{kJ/mol}"),
        ("For glycine the balanced reaction produces two waters. Include them on the product side.",
         "A glicin rendezett egyenletében két vízmolekula keletkezik. Ezeket a termékoldalon számold el.",
         r"-370+2(-228)=-826"),
        ("Two CO₂ molecules are consumed. Subtract the reactants once. Only this reaction has a negative result.",
         "Két CO₂ fogy. A kiindulási összeget egyszer vond ki. Csak ennél a reakciónál negatív az eredmény.",
         r"-826-[(-16)+2(-394)+3(0)]=-22\ \mathrm{kJ/mol}"))
    solve("review-slide-3-propane",
        ("Balance carbon and hydrogen first. The ten oxygen atoms on the right require five O₂ molecules.",
         "Előbb a szén- és a hidrogénatomokat egyenlítsd ki. A jobb oldali tíz oxigénatomhoz öt O₂ kell.",
         r"\mathrm{C_3H_8+5O_2\to3CO_2+4H_2O(l)}"),
        ("Use the liquid water entry. Multiply each formation enthalpy by its coefficient.",
         "A folyékony víz adatát válaszd. Mindegyik képződéshőt szorozd a saját együtthatójával.",
         r"3(-393.5)+4(-285.8)=-2323.7\ \mathrm{kJ/mol}"),
        ("Subtract the propane and oxygen terms. Reference oxygen adds zero.",
         "Vond ki a propán és az oxigén tagját. Az oxigén referenciaállapotban nulla értékkel szerepel.",
         r"\Delta_rH^\circ=-2323.7-(-103.8+5\cdot0)=-2219.9\ \mathrm{kJ/mol}"),
        ("Convert one kilogram to grams to match the molar mass. This gives the number of reaction units in moles.",
         "Az egy kilogrammot váltsd grammra, hogy illeszkedjen a moláris tömeghez. Így megkapod az elégett propán mólszámát.",
         r"1000/44.09\approx22.681\ \mathrm{mol}"),
        ("The question asks for a positive heat release. Use the unrounded amount and divide kJ by 1000 for MJ.",
         "A felszabaduló hő nagyságát pozitívan add meg. A kerekítetlen mólszámmal számolj, majd a kJ-t oszd ezerrel.",
         r"Q_{\rm out}=\frac{1000}{44.09}\frac{2219.9}{1000}\approx50.3493\ \mathrm{MJ}"))
    solve("review-slide-3-diamond",
        ("Combustion releases heat. Give both quoted magnitudes a negative sign in kJ/mol.",
         "Égéskor hő szabadul fel. A megadott pozitív nagyságokból negatív égéshők lesznek kJ/mol-ban.",
         r"\Delta_cH_A=-393.5,\quad\Delta_cH_B=-395.4"),
        ("Keep graphite combustion forward. Reverse diamond combustion so that diamond appears on the right. Reverse its sign too.",
         "A grafit égését hagyd meg. A gyémánt égését fordítsd meg, hogy a gyémánt a jobb oldalra kerüljön. Az előjelet is fordítsd meg.",
         r"-\Delta_cH_B=+395.4\ \mathrm{kJ/mol}"),
        ("Add the steps. Oxygen and carbon dioxide cancel. The positive remainder is energy absorbed.",
         "Add össze a két lépést. Az oxigén és a szén-dioxid kiesik. A pozitív maradék hőfelvétel.",
         r"\Delta H_{A\to B}=-393.5+395.4=+1.9\ \mathrm{kJ/mol}"))

    solve("review-slide-4-first-order",
        ("The rate constant already applies at 450 °C. Convert the remaining percentage to a fraction. If 80% had decomposed, the same 20% would remain.",
         "A sebességi állandó már 450 °C-ra vonatkozik. A megmaradt százalékot váltsd törtté. Ha 80% elbomlott volna, ugyanígy 20% maradna.",
         r"f=[A]/[A]_0=20/100=0.20"),
        ("Take the natural logarithm to bring the unknown time down from the exponent.",
         "Vedd mindkét oldal természetes logaritmusát, hogy az ismeretlen idő kikerüljön a kitevőből.",
         r"f=e^{-kt}\Rightarrow \ln f=-kt"),
        ("Divide by the negative rate constant. The logarithm is negative, so elapsed time is positive.",
         "Ossz a sebességi állandó ellentettjével. A logaritmus negatív, így az eltelt idő pozitív lesz.",
         r"t=\frac{-\ln(0.20)}{8.2\cdot10^{-3}}\approx196.273\ \mathrm s"),
        ("Sixty seconds make one minute. Divide the unrounded time by 60.",
         "Egy perc hatvan másodperc. A kerekítetlen időt oszd el hatvannal.",
         r"196.273/60\approx3.2712\ \mathrm{min}"))

    solve("review-slide-4-ice",
        ("Let x be moles per litre of N₂O₄ consumed. Each unit lost gives two NO₂ units, starting from zero.",
         "Legyen x a literenként elbomlott N₂O₄ mólszáma. Minden elbomló molekulából két NO₂ keletkezik, kezdetben ebből nulla volt.",
         r"[\mathrm{N_2O_4}]=1-x,\quad [\mathrm{NO_2}]=2x"),
        ("The two in the balanced equation also becomes the exponent on the product concentration.",
         "Az egyenletben a NO₂ kettes együtthatója az egyensúlyi kifejezésben kitevő is lesz.",
         r"K_c=\frac{(2x)^2}{1-x}=0.00463"),
        ("Multiply by the denominator and collect powers of x. This is quadratic, so keep both terms involving x.",
         "Szorozz a nevezővel, majd rendezd egy oldalra az összes tagot. Ez másodfokú egyenlet, ezért az x-es tagot is tartsd meg.",
         r"4x^2+0.00463x-0.00463=0"),
        ("Only the positive root lies between zero and the initial concentration.",
         "A két gyök közül csak a pozitív esik nulla és a kezdeti koncentráció közé.",
         r"x=\frac{\sqrt{0.00463^2+16(0.00463)}-0.00463}{8}\approx0.0334482\ \mathrm{mol/L}"),
        ("Subtract the loss once and count the product twice. Use full precision before rounding.",
         "A fogyást egyszer vond le, a terméket kétszer számold. Csak az eredményeket kerekítsd.",
         r"1-x\approx0.966552\ \mathrm{mol/L},\quad2x\approx0.0668964\ \mathrm{mol/L}"))

    solve("review-slide-5-lhv",
        ("Take one kilogram of fuel. Change both mass percentages to fractions.",
         "Válassz egy kg tüzelőanyagot. Mindkét tömegszázalékot oszd százzal.",
         r"h=0.047,\quad w=0.145"),
        ("Two grams of hydrogen yield 18 grams of water. Add this newly formed water to the initial moisture.",
         "Két gramm hidrogénből 18 gramm víz lesz, ezért a szorzó kilenc. Az így keletkező vízhez add hozzá a kezdeti nedvességet.",
         r"W=9\cdot0.047+0.145=0.568\ \mathrm{kg/kg}"),
        ("Find the heat retained by water vapour per kilogram of fuel.",
         "Számold ki, mennyi párolgáshőt visz el a vízgőz egy kg tüzelőanyagra vetítve.",
         r"2500\cdot0.568=1420\ \mathrm{kJ/kg}"),
        ("Without condensation that heat cannot be recovered. The lower heating value must be smaller.",
         "Kondenzáció nélkül ezt a hőt nem nyerjük vissza. A fűtőérték ezért kisebb az égéshőnél.",
         r"\mathrm{LHV}=22600-1420=21180\ \mathrm{kJ/kg}"))

    solve("review-calc-new-boiler",
        ("Use the specified boiling temperature and latent heat. No pressure lookup is needed. A degree of temperature rise equals one kelvin.",
         "A forráspont és a párolgáshő adott, ezért nem kell nyomásból táblázatot keresni. Egy Celsius-foknyi változás egy kelvin.",
         r"\Delta T=168-15=153\ \mathrm K"),
        ("Heating liquid water requires its mass times specific heat times temperature rise. Convert kJ to MJ.",
         "A folyékony víz felmelegítéséhez szorozd össze a tömeget, a fajhőt és a hőmérséklet-változást. A kJ-t váltsd MJ-ra.",
         r"Q_s=2000\cdot4.181\cdot153/1000=1279.386\ \mathrm{MJ}"),
        ("Boiling needs additional heat even at constant temperature. Add that energy to the heating stage.",
         "Forráskor a hőmérséklet már állandó, de a halmazállapot-változás még hőt igényel. Ezt add a melegítéshez.",
         r"Q=1279.386+2000\cdot2048/1000=5375.386\ \mathrm{MJ}"),
        ("Only 68% of each kilogram’s heating value reaches the water. Calculate useful energy per kilogram.",
         "Egy kilogramm szén fűtőértékének csak 68%-a jut a vízbe. Először az egy kilogrammból hasznosuló energiát számold ki.",
         r"\eta H=0.68\cdot15=10.2\ \mathrm{MJ/kg}"),
        ("Divide total useful demand by that yield. MJ cancels and the result is coal consumed in one hour.",
         "A teljes hasznos hőigényt oszd az egy kg-ból nyert hővel. Az MJ kiesik, az egy óra alatt elfogyó szén tömege marad.",
         r"B=5375.386/10.2\approx526.999\ \mathrm{kg}"))
    solve("review-calc-new-bernoulli",
        ("The same volume crosses each section per second. Twice the speed requires half the area.",
         "Másodpercenként ugyanannyi víz halad át a két keresztmetszeten. Kétszeres sebességhez feleakkora terület kell.",
         r"A_1v_1=A_2v_2\Rightarrow A_2/A_1=5/10=0.5"),
        ("The faster flow uses part of the static pressure to gain kinetic energy. Square both speeds before subtracting.",
         "A gyorsuló víz mozgási energiája a statikus nyomás rovására nő. A sebességeket külön emeld négyzetre.",
         r"\frac{1000}{2}(5^2-10^2)=-37500\ \mathrm{Pa}"),
        ("Lifting water also consumes pressure energy. The height term is negative because point two is higher.",
         "A víz emelése is energiát igényel. A második pont magasabban van, ezért a magassági tag negatív.",
         r"1000\cdot9.8(0-2)=-19600\ \mathrm{Pa}"),
        ("Add both signed changes. The decrease agrees with both physical effects.",
         "Add az induló nyomáshoz a két előjeles változást. Mindkét hatás csökkentette a nyomást.",
         r"p_2=150000-37500-19600=92900\ \mathrm{Pa}"))
    solve("review-slide-6-vi",
        ("The 100 °C measurement selects the references. Compare the sample with them at 40 °C.",
         "A 100 °C-os mérés a referenciaolajok kiválasztásához kellett. A mintát 40 °C-on hasonlítsd össze velük.",
         r"U=126,\quad L=166,\quad H=119.5\quad(\mathrm{mm^2/s})"),
        ("Measure the sample’s distance from the zero-index reference.",
         "Számold ki, mennyire tér el a minta a nulla indexű referenciaolajtól.",
         r"L-U=166-126=40\ \mathrm{mm^2/s}"),
        ("Divide by the full reference span and scale to 100. The units cancel and the result lies between the references.",
         "Ossz a két referencia különbségével, majd szorozz százzal. Az egységek kiesnek, az index a két referencia közé esik.",
         r"\mathrm{VI}=100\cdot40/(166-119.5)\approx86.02"))

    solve("review-slide-7-hardness",
        ("Each bicarbonate formula unit contains one calcium ion. Dividing mg/L by g/mol gives the numerical amount in mmol/L.",
         "A hidrogén-karbonát képletegységében egy kalciumion van. A mg/l számértékét g/mol értékkel osztva mmol/l-t kapsz.",
         r"243/162=1.5\ \mathrm{mmol/L}"),
        ("Express that temporary hardness as equivalent CaO. One millimole corresponds to 56 mg.",
         "A változó keménységet egyenértékű CaO-tömegként add meg. Egy millimol 56 mg-nak felel meg.",
         r"H_{\rm CH}=1.5\cdot56=84\ \mathrm{mg/L}"),
        ("The sulfate contributes permanent hardness through its one magnesium ion. Convert on the same basis.",
         "A szulfát egy magnéziumionja állandó keménységet okoz. Ugyanarra a CaO-alapra válts.",
         r"H_{\rm NCH}=(90/120)\cdot56=42\ \mathrm{mg/L}"),
        ("NaCl contains neither calcium nor magnesium. Add only the two CaO equivalents.",
         "A NaCl-ban nincs sem kalcium, sem magnézium. Csak a két CaO-egyenértéket add össze.",
         r"H_{\rm total}=84+42=126\ \mathrm{mg/L}"))
    solve("review-slide-9-nernst",
        ("Copper ions accept electrons. Subtract the zinc reduction potential from the copper value. The double negative adds.",
         "A rézionok vesznek fel elektront. A réz redukciós potenciáljából vond ki a cinkét. Negatív szám kivonásakor hozzáadsz.",
         r"E^\circ=0.34-(-0.76)=1.10\ \mathrm V"),
        ("Zinc ions are produced and copper ions consumed. Pure solids have unit activity, so only the ion ratio remains.",
         "Cinkion keletkezik, rézion fogy. A tiszta szilárd fémek aktivitása egy, így csak az ionok aránya marad.",
         r"Q=0.50/0.15\approx3.33333"),
        ("Two electrons are transferred. Use the base-ten logarithm with the given 25 °C coefficient.",
         "Két elektron megy át. A megadott 25 °C-os tényezőhöz tízes alapú logaritmus tartozik.",
         r"(0.059/2)\log_{10}(0.50/0.15)\approx0.015425\ \mathrm V"),
        ("Q exceeds one, so the positive correction lowers the cell voltage.",
         "Q nagyobb egynél, ezért pozitív értéket vonunk le. A cellafeszültség a standard érték alatt lesz.",
         r"E\approx1.10-0.015425=1.084575\ \mathrm V"))
    solve("review-slide-10-wash",
        ("All feed exits in two streams. Express clean coal in terms of reject mass.",
         "A teljes betáplált tömeg két termékben távozik. Fejezd ki a mosott szén tömegét a meddő tömegével.",
         r"C+R=1000\Rightarrow C=1000-R"),
        ("The feed contains 250 kg of ash. Multiply each product mass by its own ash fraction and add.",
         "A betáplálásban 250 kg hamu van. Mindkét termék tömegét a saját hamuhányadával szorozd, majd add össze őket.",
         r"0.10(1000-R)+0.65R=0.25\cdot1000"),
        ("Collect the terms containing R. The difference in ash fractions determines how much must be rejected.",
         "Vond össze az R-es tagokat. A hamuhányadok különbsége határozza meg, mennyi meddőt kell eltávolítani.",
         r"R=(250-100)/(0.65-0.10)\approx272.727\ \mathrm{kg}"),
        ("The rest is clean coal. Check that the two masses add back to the feed.",
         "A maradék a mosott szén. A két tömeg összege adja vissza a kiindulási tömeget.",
         r"C=1000-R\approx727.273\ \mathrm{kg}"))

    carbon = [
        ("Convert tonnes to kilograms. Only the carbon fraction reacts.",
         "Váltsd a tonnát kilogrammra. Csak az elemi szén vesz részt a reakcióban.",
         r"mw=10\cdot1000\cdot0.55=5500\ \mathrm{kg}"),
        ("The molar mass is given per kilomole. Divide by it to use the reaction coefficients.",
         "A moláris tömeg kilomolra vonatkozik. Oszd el vele a tömeget, hogy a reakció mólarányaival dolgozhass.",
         r"n_C=5500/12\approx458.3333\ \mathrm{kmol}")]
    solve("review-slide-10-producer", *carbon,
        ("Two carbons form two CO molecules. Multiply the equal amount of CO by the normal molar volume.",
         "Két szénatomból két CO-molekula lesz. Az azonos mólszámú CO-t szorozd a normál moláris térfogattal.",
         r"V_{\rm CO}=(5500/12)\cdot22.41=10271.25\ \mathrm{Nm^3}"),
        ("Two CO require one O₂. Divide its volume by 0.21 because oxygen is only 21% of air.",
         "Két CO-hoz egy O₂ kell. Az oxigén térfogatát oszd 0,21-gyel, mert a levegőnek csak 21%-a oxigén.",
         r"V_{\rm air}=10271.25/(2\cdot0.21)\approx24455.36\ \mathrm{Nm^3}"),
        ("The oxygen is already in CO. Add only the nitrogen carried in with the air.",
         "Az oxigén már a CO része. Csak a levegővel érkező nitrogént add a CO térfogatához.",
         r"V_{\rm gas}=10271.25+0.79V_{\rm air}\approx29590.98\ \mathrm{Nm^3}"))
    solve("review-slide-10-watergas", *carbon,
        ("One carbon reacts with steam to give one CO and one H₂. Both count towards dry gas.",
         "Egy szénatom vízgőzzel reagálva egy CO- és egy H₂-molekulát ad. Mindkettő beleszámít a száraz gázba.",
         r"2n_C=2(5500/12)\approx916.667\ \mathrm{kmol}"),
        ("Use the unrounded amount and normal molar volume. No air entered, so there is no nitrogen term.",
         "A kerekítetlen anyagmennyiséget szorozd a normál moláris térfogattal. Nincs levegőbevitel, így nitrogént sem kell hozzáadni.",
         r"V=2(5500/12)\cdot22.41=20542.5\ \mathrm{Nm^3}"))
    solve("review-slide-10-mixedgas",
        ("Take one mole of oxygen. Its heat release must supply all the heat needed by the steam reaction.",
         "Indulj egy mol oxigénből. A felszabaduló hő teljes egészében a vízgőzös reakció hőigényét fedezi.",
         r"246=118.6\,r\Rightarrow r=246/118.6\approx2.0742"),
        ("The ratio is unchanged in kilomoles. For one kilomole of oxygen, convert steam to kilograms.",
         "A mólarány kilomolban is ugyanaz. Egy kilomol oxigénre számolva váltsd át a gőzt kilogrammra.",
         r"m_{\rm steam}=18r\approx37.3356\ \mathrm{kg}"),
        ("Only 21% of air is oxygen. Find the volume of air that carries that one kilomole.",
         "A levegő 21%-a oxigén. Számold ki, mekkora levegőtérfogat tartalmazza ezt az egy kilomolt.",
         r"V_{\rm air}=22.41/0.21\approx106.7143\ \mathrm{Nm^3}"),
        ("Divide the steam mass by the full air volume using unrounded quantities.",
         "A gőz tömegét a teljes levegőtérfogattal oszd el. A kerekítetlen értékeket használd.",
         r"m_{\rm steam}/V_{\rm air}=18r\cdot0.21/22.41\approx0.349865\ \mathrm{kg/Nm^3}"))
    solve("review-calc-12-1",
        ("One part goes through the core for every five bypass parts. Divide the total into six equal parts.",
         "Egy rész jut a belső áramra, öt a külsőre. Az összes tömegáramot ezért hat egyenlő részre oszd.",
         r"\dot m_c=180/(1+5)=30\ \mathrm{kg/s}"),
        ("Multiply the core flow by the bypass ratio. Check that the flows sum to 180 kg/s.",
         "Szorozd a belső tömegáramot a kétáramúsági fokkal. A két áram összege 180 kg/s legyen.",
         r"\dot m_b=5\cdot30=150\ \mathrm{kg/s}"),
        ("Subtract flight speed from each exit speed to obtain the velocity gains in metres per second.",
         "Mindkét kilépő sebességből vond ki a repülés sebességét. Így a sebességnövekményeket kapod m/s-ban.",
         r"v_c-v_0=500-200=300,\quad v_b-v_0=260-200=60"),
        ("Multiply each flow by its own gain and add. The larger bypass flow offsets its smaller velocity gain.",
         "Mindkét tömegáramot a saját sebességnövekményével szorozd, majd add össze. A külső áram kisebb gyorsítását a nagyobb tömegárama ellensúlyozza.",
         r"F=30\cdot300+150\cdot60=18000\ \mathrm N"))
    assert not pending, f"Missing worked solutions for {list(pending)}"
