"""Add reviewed Hungarian content to the canonical Aviation bank without altering grading."""
from pathlib import Path
import json

DATA = Path(__file__).parent / "aviation_hu"
TOPICS = {
    "Atmosphere": "Légkör", "State variables": "Állapotjelzők",
    "Altimetry": "Magasságmérés", "Pressure and wind": "Nyomás és szél",
    "Humidity": "Nedvesség", "Stability and clouds": "Stabilitás és felhők",
    "Weather hazards": "Időjárási veszélyek", "Weather information": "Időjárási információk",
    "Flight calculations": "Repülési számítások", "Principles of flight": "Repüléselmélet",
    "Lecture calculations": "Előadási számítások",
}
PAPERS = {
    "met": ("Meteorológia", "kérdés"),
    "practical": ("Repülési gyakorlat", "feladat"),
    "pof": ("Repüléselmélet", "önellenőrző kérdés"),
    "intro": ("Meteorológiai előadás", "számítás"),
}
FORMULAS = {
    "constant": "const", "at trim": "trimmelt állapotban", "deformation": "alakváltozás",
    "force change": "erőváltozás", "stall + yaw": "átesés + legyezés", "autorotation": "önforgás",
    "unequal blade loading": "eltérő lapátterhelés", "off-centre thrust": "eltolt vonóerő",
    "for static pitch stability": "statikus hosszstabilitásnál",
    "static margin": "statikus tartalék", "lapse rate": "hőmérsékleti gradiens",
    "for an isothermal layer": "izoterm rétegben",
    "pressure-gradient force": "nyomási gradiensből eredő erő", "Coriolis effect": "Coriolis-hatás",
    "(source sea rule)": "(tengeri becslés)", "ice": "jég", "liquid": "folyadék", "vapour": "gőz",
    "conditional instability": "feltételes labilitás", "supercooled droplets + impact": "túlhűlt csepp + ütközés",
    "airframe icing risk": "jegesedés veszélye", "time": "idő", "location": "hely",
    "level": "szint", "feature": "jelenség", "inference": "következtetés",
    r"\mathrm{ft\ above\ aerodrome}": r"\mathrm{ft}\ \text{a repülőtér felett}",
    "fuel\\ used": "burn", "neutral": "NP", "surface": "s", "thermal": "T",
    "upper": "2", "lower": "1", "blade": "b", "shaft": "t", "dry": "d",
}


def formula(tex):
    for en, hu in FORMULAS.items():
        if en.startswith("\\"):
            tex = tex.replace(en, hu)
        else:
            tex = tex.replace("{" + en + "}", "{" + hu + "}")
    return tex


def translate_questions(bank):
    pending = {q["id"]: q for q in bank["exercises"]}
    for filename in ("meteorology", "problems"):
        for line in (DATA / (filename + ".txt")).read_text(encoding="utf8").splitlines():
            key, prompt, *options, solution = line.split("|")
            if filename == "meteorology":
                key = f"met-{int(key):02d}"
                labels = ["Jelöld meg a helyes választ"]
            else:
                labels = options.pop(0).split(";")
            q = pending.pop("av-" + key)
            group, number = key.split("-")
            name, noun = PAPERS[group]
            fields = []
            for field, label in zip(q["fields"], labels, strict=True):
                count = len(field["options"])
                choices = []
                if count:
                    if options == ["="]:
                        choices = field["options"].copy()
                        options.clear()
                    else:
                        choices, options = options[:count], options[count:]
                    assert len(set(choices)) == count, key
                fields.append(dict(id=field["id"], label=label, options=choices, explanation=None))
            assert not options and prompt and solution, key
            q["hu"] = dict(title=f"{name} · {int(number)}. {noun}", topic=TOPICS[q["topic"]],
                           prompt=prompt, hint="A módszer kiválasztása előtt azonosítsd a viszonyítási alapot, a mértékegységeket és a feltételezéseket.",
                           fields=fields, steps=solution.split("~"))
    assert not pending, list(pending)
    for paper in bank["papers"]:
        name, noun = PAPERS[paper["id"].removeprefix("aviation-")]
        paper["titleHu"] = f"{name} · {len(paper['exerciseIds'])} {noun}"
        paper["descriptionHu"] = "Az eredeti feladatsor magyar fordítása. A gyakorló pontszám tájékoztató jellegű. A hivatalos időkeret és ponthatár nem ismert."


def translate_book(bank):
    pending = {m["id"]: m for m in bank["modules"]}
    for chapter in (DATA / "book.txt").read_text(encoding="utf8").strip().split("\n\n"):
        intro, *pages, example, summary = chapter.splitlines()
        key, title, overview, prerequisites = intro.split("|")
        module = pending.pop(key)
        originals = module["sections"]
        assert len(originals) == 6 and len(pages) == 3, key
        translated = [dict(originals[0], title="Mielőtt elkezded",
                           paragraphs=[overview, "Szükséges előismeretek – " + prerequisites,
                                       "Az ábra csúszkájának mozgatása előtt jósolj eredményt. Először emlékezetből válaszolj, majd vesd össze a magyarázattal. Az angol eredetit nyelvváltással érheted el."],
                           recall="Mit tudsz már erről? Írj le egy feltevést, amelyet később ellenőrizhetsz.",
                           modelAnswer="A példák megoldása után vesd össze a feltevésedet a fejezet összefoglalójával.")]
        for page, source in zip(pages, originals[1:4], strict=True):
            heading, prose, recall, model, *quiz = page.split("|")
            check = source["check"]
            assert bool(check) == bool(quiz), heading
            if check:
                prompt, *options, explanation = quiz
                labels = dict(zip(check["options"], options, strict=True))
                assert len(set(options)) == len(options)
                answer = check["answer"]
                if options:
                    answer = " > ".join(labels[item] for item in answer.split(" > "))
                check = dict(check, prompt=prompt, options=options, explanation=explanation, answer=answer)
            translated.append(dict(source, title=heading, paragraphs=prose.split("~"),
                                   formulaTex=formula(source["formulaTex"]), recall=recall,
                                   modelAnswer=model, check=check))
        problem, solution, transfer, model = example.split("|")
        translated.append(dict(originals[4], title="Kidolgozott példa", paragraphs=[problem, *solution.split("~")],
                               recall=transfer, modelAnswer=model))
        translated.append(dict(originals[5], title="Összefoglalás és gyakorlás", paragraphs=summary.split("|"),
                               recall="Mondd el emlékezetből az ok-okozati láncot. Melyik feltétel megváltozásakor nem működne a példa megoldása?",
                               modelAnswer="Nevezd meg a fizikai mennyiséget, a viszonyítási alapot, az összefüggést, az egységeket és a korlátokat. Térj vissza ahhoz az oldalhoz, amelyet még nehéz elmagyaráznod."))
        module.update(titleHu=title, sectionsHu=translated)
    assert not pending, list(pending)


def translate(bank):
    translate_questions(bank)
    translate_book(bank)


if __name__ == "__main__":
    path = DATA.parents[1] / "src/main/resources/study/aviation-v1.json"
    bank = json.loads(path.read_text(encoding="utf8"))
    translate(bank)
    path.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
