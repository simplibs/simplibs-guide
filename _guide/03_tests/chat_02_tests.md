# Dotaz:

Ahojky :-)

je večer a já asi tu chci udělat jen takto malou přípravu na zítra tak aby kredit který je potřeba pro čtení souborů se zpotřeboval dnes a do zítra se obnovil, a tedy zítra pak budeme moci začít rovnou s prací, kdy toto vše už budeš mít načtené :-)

A ted ypracujeme na guidu pro vytváření simpibs knihoven - tedy něco z čeho budeme moci těžit v dalších knihovnách které budeme ještě dělat .-)

A tedy už jsme začali s částí pro readme,  tedy z toho vlákna mám handout a pak i ukázku jednoho zpracovnýní guidu prohlavní readme. A tedy krom toho ti předám předchozí podklady které jsme vytvářeli když jsem se do toho pustili popravé, a nakonec všechny hlavní readme knihoven co máme - to jen na doplnění kontextu ab yjsi věděl o čem všem je řeč :-)

A tedy dneska si to vše jen načti a nějak si vntřně zpracuj a zítra na to navážeme :-)

# Claude:

Ahoj! Jasně, pojďme to načíst. Nejdřív se podívám, co všechno v souborech je.

Ještě pokračuju v načítání: guide, šablony a nástroje mám přečtené. Teď si projdu starší chaty a hlavní README knihoven.

Ahoj! Mám načteno, můžeš to nechat do zítřka. Jedna důležitá věc ale napřed: **ať zítra navážeš tady ve stejném vlákně**. Paměť mám vypnutou, takže v novém vlákně bych z toho nic neměl a musel bys soubory nahrát znovu.

**Co jsem četl celé:**
- `HANDOUT_1_TESTY.md`
- guide k hlavnímu README (a jeho šablonu, `ABOUT_SIMPLIBS.md` a `AUDIT_MAIN_READMES.md`)
- `README_GUIDE_PROJECT.md` a `README_GUIDE_TESTS.md`
- obě `section_testing_*.md`
- `konvence kodu.md`
- všechny šablony

**Co jsem četl jen zčásti:**
- `check_docs.py`, jen prvních 80 řádků
- čtyři starší chaty (ChatGPT a Mistral), jen začátky a konce
- hlavní README knihoven, jen titulky, slib a seznam sekcí. Čtyři zlaté příklady jsou stejné soubory jako `style`, `cli`, `text` a `extractor-python` v `READMES.zip`, takže jsem je zvlášť nečetl.

**Stav podle toho, co jsem viděl:**
- Handout je pro vlákno TESTY a první navržený krok je zapracovat sedm úprav do `README_GUIDE_TESTS.md`. V nahrané verzi opravdu **nejsou zapracované**: sekce o testovacích nástrojích je pořád kostra s 🟡 a o raiserech nic není.
- Guide hlavního README mám v zipu dvakrát, ve dvou složkách. Soubory jsou identické, liší se jen časem.
- `README_GUIDE_PROJECT.md` odkazuje na `README_GUIDE.md` a `README_GUIDE_DOCS.md`, které neexistují.
- Starší šablona `README_MAIN.template.md` ve složce `SIMPLIPS_GUIDE/templates/` odkazuje na `README_GUIDE_DOCS.md`. Platná je až nová verze v `main_readmes/`.
- `check_docs.py` je v `tools/`, ale guide ho zmiňuje jako `templates/check_docs.py`. `check_links.py`, o kterém se mluví, v zipech není.
- V zipech nejsou `README_GUIDE_CODE.md`, žádné skutečné testy ani `conftest.py` nějaké knihovny. Handout je zmiňuje v oddílu „Co přiložit“, takže pro práci na testech je budeme potřebovat.
- V `READMES.zip` jsou dvě README s číslem `03-01` a jedno se jmenuje `….md.md`.

Až zítra navážeš, stačí říct, kam chceš. Podle handoutu bych začal sedmi úpravami v `README_GUIDE_TESTS.md` a pak posudkem skutečných testů. Chceš jít touto cestou, nebo zítra rozpracovat jiné téma?

# Dotaz:

Super a díky :-)

a tedy ještě ti předám nějaké ukázky testů a pak i pár kodu s testovacími nástroji z různých knihven které do guidu budeme zahrnovat také, takže je dobré abychom so je také načetli takto dopředu a zítra už je měli k dispozici :-)
A tedy nejprve nástroje:
Zde pak ukázky testů z pár knihoven:
A tedy ještě i ukázky kodu aby jsi viděl co testy testují:

A tedy ještě si toto vše načti s tím že ty testovací nástroje budeme popisovat kde asi nejdůležitější je ten pro výjimkové funkce. akce a rules, ostatní jsou spíše do počtu - a ted yudělej si předběžnou analízu i testů jak děláme, tak aby zítra se nám s tím dobře pracovalo a dokázali jsem to dobře uchopit :-)

# Claude:

Pokračuju: testovací nástroje pro výjimky, akce a rules mám načtené, teď projdu zbylé nástroje (validate, regex, extractor) a pak vlastní testy.

Mám načteno všechno, včetně nových zipů. Z ukázek testů jsem prošel struktury a statistiky a přečetl vybrané soubory. Zdrojáky v `text`, `path`, `file` a `extractor` jsem jen přeskočil (počty souborů, ne obsah), protože testy čtou samy. Nic jsem nespouštěl: pytest a simplibs v sandboxu nejsou, takže čísla níže jsou ze statického rozboru a `grep`ů.

## Co je v balíčcích

| Balíček | Soubory | Řádky Pythonu | Testů (funkcí) |
|---|---|---|---|
| `test_tools` | 78 | 5 012 | – |
| `tests_text` | 91 | 4 715 | 472 |
| `tests_path` | 107 | 6 026 | 578 |
| `tests_file` | 101 | 11 597 | 896 |
| `tests_extractor` | 124 | 10 112 | 991 |

- **Nástroje** (`test_tools`) jsou pro `exception`, `actions`, `rules`, `validate`, `regex` a `extractor`. Pro `object` v zipu nic není, i když handout `object` zmiňuje.
- **README nástrojů** mají `exception`, `actions`, `rules`, `validate` a `regex`. Pro `extractor` (`assert_profile`) README chybí.
- **Zdrojáky** `text`, `path`, `file` a `extractor` jsou v dalších čtyřech zipech.

## Co nástroje dělají

Nástroje pro výjimkové funkce, akce a rules jsou pojaté stejně:

- **Fasáda** nad malými assert funkcemi: `assert_exception_function`, `assert_action`, `assert_rule_contract`.
- **Společný tvar:** `subtests` jako první argument, volby jen jako klíčové, `verbose`, `intro`, `deep_check`.
- **`UNSET`** znamená „nekontroluj".
- **Dvě pravidla navíc:** mechanické kontroly jsou automatické, byznys logiku dodává volající. Fasáda začíná `assert isinstance`.

Rozdíly mezi nástroji:

- **`assert_exception_function`:** jádro je `invalid_params`, `exception_type` a pole karty. Vrací zachycenou výjimku.
- **`assert_action`:** jádro je `valid_values` s `expected_outputs` a `invalid_values`. Konstruktor a typy se kontrolují jen s `deep_check`. Umí async.
- **`assert_rule_contract`:** šest kontrol (`is_valid`, `validate`, `build_exception`, `describe`, `__slots__`, konstruktor).
- **Mimo hlavní trojici:** `assert_pattern` je jiný tvar (data v argumentech, žádné `deep_check`). `assert_validate_wrapper` je nejjednodušší a zřetelně starší. `assert_type_contract` rozloží typ na rule a deleguje na `assert_rule_contract`.

## Nesrovnalosti v nástrojích (k rozhodnutí)

1. **Pojmenování dat:** exception používá `valid_params` a `invalid_params`, akce a rules používají `valid_values`, `invalid_values` a `expected_*`.
2. **Výchozí `deep_check`:** je `True` u `assert_exception_function`, ale `False` u `exceptions_bulk_test`. Tuple položka v bulk testu ho navíc ignoruje (natvrdo `False`) a nepředává `valid_params`.
3. **`assert_action` dělá víc, než říká jeho README:** kód kontroluje i „sync-misuse guard" (async akce volaná synchronně musí vyhodit `ParamError`), ale „Execution Flow" v README to neuvádí.
4. **Výchozí typ výjimky v konstruktoru:** `assert_action` dává `ValidationError`, `assert_rule_contract` dává `ParamError`. Může to být záměr, ale v guide je potřeba to vysvětlit.
5. **`assert_validate_wrapper`** nemá `intro` ani `deep_check`. Místo `pytest.raises` používá `try/except Exception`, takže nekontroluje typ výjimky.
6. **Odkazy:** `README_TESTING.md` odkazuje na `asserts/README_ASSERTS_*.md` a `tools/README_MAYBE_SUBSET.md`, přitom se soubor jmenuje `…SUBSET` (překlep u SUBTEST už je v handoutu).

## Jak se testy skutečně píšou

Naměřeno v `text`, `path`, `file`, `extractor`:

- **`assert_action`:** tool používají všude. Kontrakt je vždy jedna funkce `test_<akce>_contract` s `verbose=False`, k tomu test „akce dává, co dává funkce". **`verbose=True` jsem nenašel nikde.**
- **Raiser přes wrapper:** u raiseru s víc argumenty se používá lokální `raising_wrapper` a `assert_exception_function`. V guide je jen příklad s jedním argumentem.
- **Rules:** `assert_rule_contract` s `check_value=False` tam, kde karta patří obalenému pravidlu.
- **Souhrnné testy:** `test_package.py` (`text`) a `test_public_api.py` (`extractor`) hlídají `__all__` a počty. `test_argument_validation.py` (`text`, `file`) je velká tabulka „každá funkce odmítne špatný text" (`FUNCTIONS` × špatné typy). `test_architecture.py` (`extractor`) přes `ast` kontroluje vrstvy zleva doprava, název souboru podle věci, `_DESIGN_NOTES` jako poslední příkaz a zrcadlení testů. **Tohle je mechanická kontrola guide přímo v testech, přesně ta myšlenka z oddílu 8 handoutu.**
- **Náhodné porovnání:** `random.Random(31)` se semenem, 300 vstupů, porovnává chain s funkcí (`text`).
- **Testy samotných nástrojů** (`extractor/testing`): falešný `Recorder` místo fixture `subtests` (zapisuje, co prošlo a co selhalo) plus `make_profile`. Test se skutečným `subtests` je u každého nástroje také. Tohle odpovídá „neprobranému tématu 7" z handoutu.
- **Systémy:** `file/conftest.py` má markery `posix_only`, `windows_only`, `revocable_permissions` a fixtury `symlink_or_skip`, `hardlink_or_skip`, `lock_file` (ctypes na Windows). Používá se `tmp_path`, `monkeypatch` (stovky použití).

## Kde se praxe liší od guide

| Pravidlo v guide | Skutečnost |
|---|---|
| Chyby: `error_name`, zabalený built-in, `label` | `error_name` kontroluje hlavně `file` (105×). V `text` je 0×, v `path` 6×, v `extractor` 5×. Většina volajících testů je jen `pytest.raises(ParamError)` nebo `ValidationError`. |
| Test = jedno chování, jméno je věta | Souhlasí. Guide ale mlčí o **docstringu u každého testu**: `text` ho má u 471 z 472, `file` u 632 z 896, `path` u 171 z 578, `extractor` u 252 z 991. |
| `pytest.param(..., id=…)` | Nikde (0×). Používá se `ids=` (35, 24, 28). V `path` ani to ne. |
| Zrcadlení 1:1, bez `__init__.py` | Platí. U akcí je vlastní soubor na akci (`test_RemoveSpans.py`). |
| `conftest.py` v kořeni `tests/` | `text` a `path` ho nemají (`file` a `extractor` ano, `extractor` i v podsložkách). |
| Sdílený modul s `FakeStream` | Nenašel jsem ho. `FakeStream` je v `cli/conftest.py`, `FakeLogger` a `Fake` jsou přímo v testech. |

## Drobnosti v souborech

- V `tests_text` jsou 6 míst s kosmetickou chybou formátování (`verbose=False,    )` na konci volání).
- 10 souborů v `tests_path`, 8 v `tests_extractor` a 1 v `tests_file` nemá koncový newline.
- CRLF jsem v těchto souborech nenašel (0).
- Konvence v `test_architecture.py` (soubor pojmenovaný podle věci, `_DESIGN_NOTES` jako poslední příkaz) odpovídá `konvence kodu.md`.

## Co by guide měl nově zachytit

- **Čtyři druhy souhrnných testů:** `__all__` / veřejné API, počty, argument validation napříč funkcemi, architektura (vrstvy).
- **Akce:** „kontrakt + akce dává, co funkce" jako dvojice, a pro async nástroj `acall`.
- **Raisery s více argumenty:** wrapper přes `assert_exception_function`.
- **Platformy:** markery a `*_or_skip` fixtury z `file/conftest.py`.
- **Test nástroje:** `Recorder` a `make_*` fixtury, plus verze se skutečným `subtests`.
- **Pravidla pro docstringy testů** a to, jestli se `error_name` vyžaduje všude, nebo jen v raiseru.

## Co zítra navrhuji

Začal bych tím, co handout označuje jako nerozhodnuté a co mi z rozboru vychází nejvíc: **souhrnné testy** a **jak se testuje nástroj**. Nástroje pro výjimkové funkce, akce a rules bych popsal podle jednoho vzoru (mapa, společný kontrakt, pravidla použití) a ostatní nechal jen v tabulce.

Chceš na tom dál stavět, nebo máš z rozboru něco, co chceš rozhodnout hned zítra ráno?

# Dotaz:

Super a díky moc :-)

A tedy pro mě je nový de a tedy jako první bych začel takovou polemizací o tom jak to vše uchopit - a tedy jak už jsem uvedl tak kromě assert_exception_function, assert_action, assert_rule_contract je vštšina dalších assert funkcí v mém kodu spíše nevyužita - a ted yje otázka jak k tomu přistoupit, zda guid pro testování vést spíše směrem, kde popíšeme hlavně tyto tří a ostatní jen uvedeme jako že jsou to další možnosti a odkážeme na jejich readme v knihovnách a nebo si to rozepíšeme vše. S tím že co se týká ostatních testů, tak ty mi bez toho abych ti říkal jak, tvoříš ty , takže tady bto bude na tobě aby jsi si byl schopný předat to jak testy píšeš. S tím že určitě budeme i zmiňovat že jdeme po plném pokytí (tedy tam kde to jde), takže používáme pytes-cov:


```
[project.optional-dependencies]
dev = [
    "pytest>=9.0",          # the `subtests` fixture is built in since pytest 9.0
    "pytest-cov>=5.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
addopts = "-v -rs"                                # -rs lists every skipped test with its reason

[tool.coverage.run]
branch = true
source = ["simplibs.text"]

[tool.coverage.report]
show_missing = true
skip_empty = true

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
"simplibs.text" = ["py.typed"]               # without this section py.typed is NOT in the wheel
```

A tedy i py.typed a akce na github které vše také testují a tedy vytvářejí mi dzndnáček na hlavním readme.

A tedy toco bychom v prvním dotaze mohl udělat že bychom si nejprve načrtly směr jak to celé uchopit, jaké soubory budeme vytvářet a co by v nich mělo být, tak aby byl guide užitečný jak pro mě tak i pro tebe a případně někoho dalšího - ale hlavně pro mě a ro tebe  - tedy z pohledu že až budeme dělat nějakou další knihovnu tak tijen předám pro testy tyto podklady a nebude třeba abych cokoliv dalšího vysvětloval a ty bueš přesně vědět co a jak, a budeš shpný vytvořit komplení testy.

A tedy jen takto ještě k testům - ty tedy vytváříme v kořenové složce tests, ale mají zrcadlovou struktur ke kodu, a pro vytváření používáme skript:

```

from pathlib import Path
import re


MARKER = re.compile(r"^# >>> (.+?)\s*$", re.MULTILINE)


def create_files() -> None:
    root = Path(__file__).resolve().parent
    source = root / "markdown_batch.txt"

    text = source.read_text(encoding="utf-8")
    matches = list(MARKER.finditer(text))

    if not matches:
        raise ValueError("No '# >>> path' markers found.")

    for index, match in enumerate(matches):
        relative_path = Path(match.group(1))

        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ValueError(f"Invalid relative path: {relative_path}")

        # if relative_path.parts and relative_path.parts[0] != "src":
        #     raise ValueError(f"Path must start with 'src': {relative_path}")

        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        content = text[start:end].strip("\r\n")

        destination = root / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content + "\n", encoding="utf-8", newline="\n")

        print(f"Created: {relative_path}")

    print(f"\nFinished: {len(matches)} files processed.")


if __name__ == "__main__":
    create_files()
```

A tedy ty mi pak testy předáváš v takovéto podobě:
(Ukázka testů z knihovny loger) a tedy toto cse velmi osvětšilo jak pro tebe tak pro mě, kde mě se jedním klinutím vytváří celá struktura a pro tebe stačí psát jeden soubor kde jen soubory rozděluješ značkami s cestou.

S tím že když testy opravujeme a nebo doplňujeme tak pak tě nechávám vytvářet skritp tkterý dělá tyto změny také hromadně, ale už nepřepisuje celé soubory ale jen v nich mění to co je třeba - a tedy podobě pak postupujeme i pro vytváření kodu.

A tedy protože tento guid není jen o to zachytit všechny pravidla na kterých stavíme ale i zachytit to jak stavíme, tak aby když ti pak dám podklady pro testy byl jsi plně samostatný - tak podle mě i toto by mělo být nějak zpracovaná aje jen otázka zda to mít mezi testy a nebo pak v složce spopisující rozhraní knihovny a styla naší práce a tedy pak by to bylo něco co bychom dělali až na konec.

Ale píšu to sem aby jsi měl větší rozhled :-)

a tdy jako první můžeme začít právě takovým brainstormingem kde si rozvrhneme struktur a jak to uchopit, a tedy až pak se vrhneme na vytváření podkladů pro tests guide :-)

# Claude:

Nejdřív se podívám na ukázky z loggeru, ať vidím formát, v jakém ti testy předávám.

Tohle je přesně to, co mi chybělo: teď vím, v jakém formátu testy předávám (a že dávky se překrývají, třeba `test_create_logger.py` je ve dvou, takže script jednu verzi tiše přepíše druhou). Jedna věc k tomu, co jsem viděl v dávkách: logger používá `assert_simple_object` (10×) a ve `test_tools` ho nemám, ani jeho README.

## Tvoje otázka: tři nástroje, nebo všechny?

Navrhuji **střední cestu ve dvou patrech**.

**Patro A: celá kapitola** pro `assert_exception_function`, `assert_action`, `assert_rule_contract`. Mapa, kontrakt, pravidla použití a recepty. Jsou to nástroje, které potkám v každé knihovně.

**Patro B: karta v guide**, ne odkaz „viz README". Karta by měla:
- jednu větu „co kontroluje",
- jednu větu „kdy sáhnout po ní, a kdy ne",
- jeden minimální příklad,
- odkaz na README v knihovně pro parametry.

Patří sem `assert_simple_object`, `assert_type_contract`, `assert_pattern`, `assert_profile`, `assert_validate_wrapper`, `assert_exception_class` a `exceptions_bulk_test`.

Důvody:
- „Málo používané" neznamená „nepotřebné". Jsou to nástroje podle **druhu testované věci**: konstanta nebo enum → `assert_simple_object`, anotace → `assert_type_contract`, regex term → `assert_pattern`, profil → `assert_profile`. U další knihovny si musím vybrat správný sám, a k tomu potřebuji tabulku „co testuju → čím", ne jen odkaz.
- Parametry do guide kopírovat nechceme, jinak se rozcházejí s README v knihovně. Pravidlo: **guide vlastní „kdy a jak to používáme", README v knihovně vlastní „jaké jsou parametry"**.

## Jaké soubory

Stávající `README_GUIDE_TESTS.md` zůstane jako hlavní vstup. Kolem něj navrhuji:

| Soubor | Obsah |
|---|---|
| `README_GUIDE_TESTS.md` | Zásady, zrcadlová struktura, pojmenování, pokrytí 100 %, **rozhodovací tabulka „co testuju → čím"**, odkazy |
| `section_testing_tools.md` | Patro A (3 kapitoly) a patro B (karty). Tohle už existuje jako kostra |
| `section_testing_validation_raisers.md` | Raisery (existuje), doplnit o wrapper pro víc argumentů |
| `section_testing_recipes.md` | **Nové:** po jednom receptu na druh jednotky (funkce, akce, rule, anotace, konstanta/enum, třída, kořen balíčku, argument validation, architektura, souborový systém a platformy) |
| `section_testing_setup.md` | **Nové:** `pyproject` (pytest, pytest-cov, `py.typed`), `conftest.py` pravidla, GitHub Actions a odznáčky |
| `README_GUIDE_WORKFLOW.md` | **Nové:** jak testy a kód vzniknou a mění se (dávka se značkami, `create_files`, patch script). Platí pro testy i kód, takže nepatří jen do testů |
| `TESTS_BRIEF.template.md` | **Nové:** co mi pro novou knihovnu předáš a co vrátím |

K tvé otázce, kam dát pracovní postup: doporučuji **samostatný dokument** (řádek `WORKFLOW` výše), protože stejný mechanismus používáš pro kód. V guide testů by na něj stačil odkaz. Napsali bychom ho jako poslední, ale kostru bych vytvořil hned, ať se nezapomene.

## Co musí guide obsahovat, abych byl samostatný

Nejdůležitější je **`TESTS_BRIEF.template.md`**. Je to jeden soubor, který pro novou knihovnu vyplníš (nebo vyplním já z README) a skládá se z:
- seznamu veřejné plochy a typů jednotek (co je funkce, akce, rule, anotace, konstanta…),
- požadavků na platformy a závislosti,
- případných výjimek z pravidel.

K tomu ke každé knihovně dostanu zdrojáky a README. Z toho podle rozhodovací tabulky sestavím strom testů a vrátím dávku ve tvém formátu.

Tady bych zítra přidal i **kontrolní seznam před odevzdáním** (pokrytí, jména souborů zrcadlově, každý raiser má test, souhrnné testy), ať se dá ověřit mechanicky.

## Rozdíly v praxi, které je třeba zítra rozhodnout

Z loggeru a ostatních knihoven vidím, že se pravidla zatím liší, a guide musí vybrat jedno:

1. **Docstring v testech.** `text` ho má skoro všude, logger vůbec. Navrhuji **bez docstringu**, jméno testu je věta. Docstring jen tam, kde jméno nepovede důvod.
2. **Raiser.** Logger testuje `raise_log_file_open_error` přes `pytest.raises` a `in str(...)`, novější knihovny přes `assert_exception_function`. Navrhuji **vždy `assert_exception_function`** (a wrapper pro víc argumentů) a volající testuje jen třídu výjimky.
3. **`error_name` u volajících.** Navrhuji jen v testu raiseru, u volajících třída stačí.
4. **`verbose=False`** v nástrojích ve všech testech. Navrhuji zapsat jako výchozí pravidlo, protože `True` jsem nenašel nikde.
5. **Pokrytí.** Navrhuji `fail_under = 100` s `branch = true` a pravidlo pro `# pragma: no cover` (v loggeru žádné nepoužíváš, takže by byl výslovný zákaz nebo seznam povolených případů).

## Co ode mě zítra potřebuji

- Workflow GitHub Actions (YAML) a kód odznáčků z README, ať je můžu popsat přesně.
- README a kód `assert_simple_object` (a případně dalších nástrojů z `object`).
- Jestli jsou dávky loggeru poslední verze testů, nebo se ještě mění.

Souhlasíš s dvoupatrovým uchopením (3 nástroje celé, zbytek jako karty podle „co testuju → čím") a s tím rozdělením do souborů?

# Dotaz:

SUper a díky moc :-)

a ted yjen takto na okraj aby to nezapadlo, nevytváříme přesný popsi toho jak tjsme to dělali ale spíše se nsnaží definovat ideální cestup pro všechn y nové případy a případné opravy těch straých, takže to co si nyní spolu vymyslíme budeme pak aplikovat na nové a opravované knihovny protože ti vždy budu předávat tyto podklady - takže vlastně to o jsem ti předal je spíše jen skyca podklady abychom se měli od čeho odrazit, a ted y vše u čeho si nebudeš jistý, tak s emě ptej - ideálně stylem, otázka > možnosti > a co bys doporučil a proč, a já to odpsouhlasím a nebo nevrhnu něco jiné - to je ideální flow které je nejvíce efektivní :-)

Takže to co jsemti nahrál bezr jen jako základ pro další diskuzi a rozvíjení a inspirace, a rozhodně ne jako nějaký zákon podle kterého se musíme řídit :-)

Přidávám ti zde ještě readme pro testing funce objekt knihovny - ale tedy toto patří rozhodně do té sady okrajových testovacích nástroju a loger je v tomto ohledu velmi specifický, protže je jedniná knihovna ze všech která tyto nástroje používá - a tedy nejvíce používaný nástroj `assert_exception_function` tomu by mělo být věnováno nejvíce prostoru, protože v každý knihovně je několik validačních funkcí a ted ytento nástroj je nejvíce používaný předpřipravený nástroj a možná by zasloužil vlastní spracování a tedy pak testování rules a aciton by mohli být jedněmi z těch prvků v těch doplňkových a jen uvedené na začátku s tím že u ostatních vždy pak může být že pro více informací odkázat na readme knihovny  - a ted ytyto odkazy jsou pak v hlavních readme které jsem ti předal (tedy alespoň mylsím že jsem ti předával havní reamde všech knihoven - takže v ich máš všechny odkazy na pomocné readme a ted yi testovací nástroje .-)

A TEDY NENÍ NUTNÉ BRÁT TO CO JSEM TI PŘEDAL JAKO ZÁKON - JE TO JEN ISPIRACE VHLED DO TOH JAK JSEM TO DĚLALI - ALE TO NEZNAMENÁ ŽE OD TED TO NEMŮŽEME DĚLAT NĚJAK TROCHU JIAK A LÍP - BUDELI TO VHODNÉ :-)

A k tomuto bodu:
Workflow GitHub Actions (YAML) a kód odznáčků z README, ať je můžu popsat přesně.

Zd epřesně nevím co po mě chceš, ale zde je obsah test.yml z knihovny extractor:

```
name: tests

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

jobs:
  test:
    name: ${{ matrix.os }} / Python ${{ matrix.python }}
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python: ["3.11", "3.12", "3.13"]

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
          cache: pip
          cache-dependency-path: pyproject.toml

      - name: Install the package with its dev dependencies
        run: |
          python -m pip install --upgrade pip
          python -m pip install -e ".[dev]"

      # -rs lists every skipped test with its reason, so a skip that should not be there is visible
      - name: Run the tests with coverage
        run: python -m pytest -q -rs --cov=simplibs.extractor --cov-branch --cov-report=term-missing

```

S tím že tento kod se kopírueje do všech a jen se mění odkaz na knihovnu.

A pak v hlavním readme mám tyto 4 odznáčky:

```
# 🗂️ `simplibs-extractor`

[![PyPI](https://img.shields.io/pypi/v/simplibs-extractor)](https://pypi.org/project/simplibs-extractor/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-extractor/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-extractor/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-extractor/actions)

**Many files in, one document out — and a clear report of what happened to every one of them.**
```

Kde tedy ten poslední se vztahuje k tomuto souuboru :-)

A tedy snad jsem ti předal vše co jsi chtěl, kdyby tey jsi potřeboval ješě něco dalšího napiš :-)

A tedy navrhni kroky v kterých budeme generovat jednotlivé soubory a nebo zda to chceš udělat vše najednou a rovnou mi to předat jako zip - a pomalu se tedy už můžeme vrhnout do práce :-)

# Claude:

Všechny čtyři soubory jsou v pořádku, `README_OBJECT_TESTING.md` jsem prošel (orchestrátor `assert_simple_object` s fázemi shallow → parametry → deep). Vím, že je to inspirace a ne zákon, takže níže jsou návrhy, které ti předkládám ve formátu otázka → možnosti → doporučení.

## Co přebírám z tvých odpovědí

- **`assert_exception_function` je vlajková loď.** Má vlastní dokument s nejvíc prostoru. Testování raiserů (dnešní `section_testing_validation_raisers.md`) do něj slučuji, protože je to 90 % jeho použití.
- **Doplňkové nástroje:** `assert_rule_contract`, `assert_action` a ostatní jdou do katalogu. `assert_rule_contract` a `assert_action` jsou na začátku, u každého jedna věta „co kontroluje / kdy ho použít" a odkaz na README knihovny. Do stejného katalogu patří `object` (`assert_simple_object`, `assert_simple_mixin`, `bulk_test`) s poznámkou, že zatím ho používá jen logger. Odkazy na README nástrojů vytáhnu z hlavních README, která už mám.
- **Zásada pro nové a opravované knihovny:** guide popisuje **ideální postup**, ne přesný popis toho, co jsme dělali.

## Připomínky k CI (to jsi po mně chtěl)

Dostal jsem workflow i odznáčky, díky. K workflow mám dvě poznámky, které by guide měl říct:

- **`--cov=simplibs.extractor` v příkazu je zbytečné** a je to jediné místo, které se mění v každé knihovně. Pokud je v `pyproject.toml` `[tool.coverage.run] source = [...]`, stačí `--cov`. **Pak je `tests.yml` ve všech knihovnách identický** a mění se jen odznáčky v README. `--cov-branch` je také nadbytečné (je `branch = true`). `-q` ruší `-v` z `addopts`, takže bych ho vynechal.
- **Pokrytí se nikde nevynucuje.** Příkaz jen vypíše tabulku, 100 % tedy nic nehlídá. Odznáček „tests" ukazuje jen to, že testy prošly.

## Otázky

**1. Jak vyrábět soubory: po krocích, nebo najednou?**
- A) Vše najednou (zip).
- B) Čtyři kola, v každém schválíš, než pokračuji.
- C) Každý soubor zvlášť.

Doporučuji **B**. Většina souborů závisí na rozhodnutích o pravidlech (docstringy, `error_name`, pokrytí) a nechci je psát, dokud nejsou potvrzená. Návrh kol:
1. **Hub + pravidla:** `README_GUIDE_TESTS.md` (zásady, zrcadlová struktura, pojmenování, rozhodovací tabulka „co testuju → čím") a seznam schválených pravidel.
2. **Vlajková loď:** `README_GUIDE_TESTS_EXCEPTION_FUNCTION.md` (včetně raiserů a wrapperu pro víc argumentů).
3. **Katalog a recepty:** `section_testing_tools.md` (nástroje) a `section_testing_recipes.md`.
4. **Setup a postup:** `section_testing_setup.md` (pyproject, `conftest.py`, `tests.yml`, odznáčky), `README_GUIDE_WORKFLOW.md` a `TESTS_BRIEF.template.md`.

**2. V jakém formátu ti to předávat?**
- A) Dávka `# >>> cesta` v `.txt` pro tvůj `create_files`.
- B) Zip se hotovou strukturou.

Doporučuji **A**. Pozdější opravy půjdou stejným mechanismem (patch script) a nebudeš mít dvě cesty. Zip dává smysl jen pro jednorázový první import.

**3. Pokrytí a CI.**
- A) Nechat tak (`tests` odznáček, žádné vynucení).
- B) `fail_under = 100` v `pyproject.toml` (build spadne pod 100 %).
- C) B plus odznáček s procenty pokrytí (potřebuje externí službu, např. Codecov).

Doporučuji **B**. Vynucení dostaneš zadarmo bez externí služby a odpovídá to tvému „plné pokrytí, kde to jde". Případné výjimky pak řeší pravidlo pro `# pragma: no cover`.

**4. Matice CI.** Máš 3 systémy × Pythony 3.11, 3.12 a 3.13. Chceš do matice přidat 3.14, nebo ji nechat jako vzor? Doporučuji nechat a rozšiřovat až s `requires-python` knihoven, aby se šablona neměnila zbytečně.

K pravidlům z minulé zprávy (docstring v testech, `error_name` jen v raiseru, `verbose=False`, výjimky pro `no cover`) nepotřebuji samostatnou odpověď. Dám je jako seznam návrhů do kola 1 a schválíš je tam.

Řekni mi odpovědi na 1 až 4 (stačí „1B, 2A, 3B, 4 nechat") a začnu kolem 1.

# Dotaz:

Super a díky moc :-)

A tedy ktěm dotazům - zde tedy souhlas s navrhnovaným řešením - takže se klidně pust do první várky :-)

# Claude:

Kolo 1 je v dávce `guide_tests_batch_1.txt`. Obsahuje jediný soubor, `readmes/README_GUIDE_TESTS.md`, který se stává nadřazeným rozcestníkem. Odkazy na dokumenty z dalších kol (⏳) budou do jejich vzniku mrtvé. Kotvy uvnitř souboru jsem ověřil skriptem (25 kotev, žádná špatná), pytest jsem nespouštěl.

**Co je v rozcestníku:**
- účel a čtenáři (ty, AI, kontrola před 1.0.0),
- mapa dokumentů guide se stavem,
- layout `tests/` a „co dostane testovací soubor" (každý raiser má vlastní soubor),
- 10 zásad,
- tabulka konvencí C1–C8,
- tabulka „co testuju → čím" (přehled všech nástrojů),
- sekce o pokrytí (`fail_under = 100`),
- kontrolní seznam a otevřené otázky.

Z původního guide jsem sem nepřevzal recepty (druhy kódu, prostředí, vlákna, definiční složky, test veřejného API). Přesunou se do `section_testing_recipes.md` v kole 3. Starý `README_GUIDE_TESTS.md` proto neztrácej, mám ho a vezmu z něj obsah. Po kole 2 můžeš smazat `section_testing_validation_raisers.md`, protože ho slučuji do dokumentu o `assert_exception_function`.

**Konvence ke schválení** (když nic nenamítneš, platí):

| # | Pravidlo |
|---|---|
| C1 | Jméno testu je věta, **bez docstringu**. |
| C2 | Testy mají anotace (`-> None`, typované parametry). Vycházím z toho, že ji má 4 z 5 sad (logger žádnou), proto jsem anotace zachoval. |
| C3 | Každé volání nástroje s `verbose=False`. |
| C4 | Raiser se testuje celou kartou jednou. Volající kód kontroluje třídu výjimky + `error_name`, nikdy text zprávy. |
| C5 | Jeden testovací soubor na raiser. Dělají to všechny čtyři knihovny, které jsem viděl. |
| C6 | 100 % řádků i větví, vynuceno. |
| C7 | `# pragma: no cover` je zakázáno, výjimka jen pro kód nespustitelný na dané platformě CI nebo nedosažitelný defenzivní řádek, vždy s důvodem na řádku. |
| C8 | Čekání mají timeout a uvolnění ve `finally`. |

**Dvě změny oproti minulé zprávě, ať to nezapadne:**
- **C4 jsem změnil.** Minule jsem navrhoval, že volající testuje jen třídu výjimky. Po přečtení handoutu a testů `file` (105 kontrol `error_name` u volajících) to beru zpět: jen `error_name` dokazuje, **který** raiser zasáhl. Karta samotná je pinnutá v testu raiseru.
- **C7 jsem upřesnil.** V žádné z četných knihoven není jediný `pragma`. S maticí 3 systémů ale `fail_under = 100` shodí build u kódu, který na daném systému nemůže běžet (třeba větev jen pro Windows), proto ta úzká výjimka.

Potřebuji od tebe jen odpověď na C1–C8 (stačí „OK" nebo číslo, které chceš změnit). Pak začnu kolo 2, dokument o `assert_exception_function`, a zeptám se tě tam na to, co ve zdrojích a README nástroje nebude jasné.

# Dotaz:

Super a díky moc :-)

A tedy se vším souhlas a můžeš pokračovat dál :-)

A tedy jen ještě k těm podkladům které jsem ti předal - tedy myslím tím ty z toho prvotního pokusu vytvořit guide - tak není to tak, že je rozšiřujeme - ale vytváříme vše znova v nové složce a tyto všechny staréíé mám ve složce _old a po vytvoření guidu neplánuji je využívat, takže když bys byl v situaci že něco z toho by se ti hoditilo i pro novou verzy guidu, tak mi to musíš napasat - tak abych si je tam přesunul, prootže jinak nebudou jeho součátí :-)

Tedy až nyní vytváříme giude - to vše ty starší soubory ajesou jen podklady pro současnou práci ale pokud vyloženě neřekeneš, toto použij ze staré verze guidu tak jak to je, tak nejsou součástí nového guideu :-)

To jan aby to bylo jasné :-)

A ted ys výsledkem sjsem spokojený a ptedy poprosím pokračuj dále :-)

# Claude:

Rozumím: staré podklady jsou jen inspirace. Všechno, co z nich chci mít v novém guide, ti předem napíšu, abys to přesunul. Teď kolo 2, nejdřív si znovu načtu detaily nástroje a skutečné testy raiserů.

# Dotaz:

Super a díky  moc :-)

A ted yúspěšně se nám povedlo vyčerpat kredit, který je už zase obovený - a ted ypoprosím tě zda by jsi mohl navázat tam kde jsi skončil a plynule pokračovat dál :-)

# Claude:

Navazuju: dokument kola 2 je hotový, jen ho ještě složím do dávky a ověřím odkazy.

Kolo 2 je v dávce `guide_tests_batch_2.txt`. Ověřil jsem 24 kotev v dokumentu (žádná špatná) a vyzkoušel jsem, že patch v dávce na první dávce najde přesně dvě místa. Pytest jsem nespouštěl.

Dávka vytvoří dva soubory:
- `readmes/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md` je nový dokument o `assert_exception_function`.
- `patch_round_2.py` oprava rozcestníku z kola 1: stav „round 2 of 4" a řádek o tomto dokumentu v tabulce (✅, bez zmínky o wrapperu). Spusť ho po `create_files`; při nenalezení textu spadne s chybou, nic tiše nepřepíše.

**Co je v dokumentu:**
- čtyři kroky jednoho volání, jména subtestů a co vrací,
- zlatý tvar testu raiseru (z `simplibs-extractor`, bez docstringu podle C1),
- pravidla R1–R8,
- tabulka „jak se zapisují argumenty" (tuple, `Kwargs`, wrapper),
- co porovnání doopravdy dělá a pasti, které z toho plynou,
- co patří do tabulky případů,
- použití pro funkce, které odmítají vstup,
- jak číst selhání a kontrolní seznam.

**Důležité opravy mých dřívějších závěrů:**
- Tvrdil jsem, že raiser s víc argumenty potřebuje wrapper. **To je chyba**: `invalid_params=(a, b, c)` funguje přímo a pro pojmenované argumenty je `Kwargs`. Wrapper definuje 34 z 61 testů raiserů a hodně z nich jen přeposílá argumenty. R6 ho omezuje na vázání konstant.
- Dřív jsem psal, že `valid_params` používají všechny testy raiserů. Spletl jsem se (hledal jsem text `valid_params`, který obsahuje i `invalid_params`). V testech raiserů se nepoužívá nikde, používá se u funkcí, které odmítají vstup (např. `get_profile`).
- `SimpleError` se kontroluje ve 23 souborech. Je redundantní: `exception_type=ParamError` ho už zaručuje, takže v R5 zůstává jen kontrola zabaleného vestavěného typu.

**Pasti porovnání, které stojí za pozornost** (vyčteno z kódu `compare_strings`):
- Výchozí režim je podřetězec, takže `error_name="RULE_PARAM"` projde i pro `RULE_PARAM_INVALID`.
- `label=None` se normalizuje na `""` a `""` je obsažen v čemkoliv, takže **tvrzení „žádný label" bez `exact_match` nic nekontroluje**.
- `exact_match` platí pro všechna textová pole najednou.

**Rozhodnutí k potvrzení: R7, `exact_match=True` v testech raiserů.** Žádná ze čtyř sad ho zatím nepoužívá.
- A) Nechat podřetězec (stav dnes).
- B) `exact_match=True` všude.
- C) Podřetězec a navíc řádek `assert exc.error_name == "…"` pro přesný název.

Doporučuji **B**. Návrh nástroje počítá s přesným porovnáním hlavně u `error_name` a pokrývá i „žádný label". Je ale **neověřený během běhu**, protože v sandboxu nemám `simplibs`. V dokumentu je proto označen 🟡 a první knihovna, kde ho zkusíš, ho potvrdí nebo zruší.

Zbylá pravidla R1–R6 a R8 beru za schválená, pokud nenamítneš. Jaká je tvoje volba u R7 (A/B/C)? Potom začnu kolo 3 (katalog nástrojů a recepty). Do něj budu potřebovat `README` k `assert_simple_object` (už ho mám) a případně zdrojáky z `object`, které ve `test_tools` zatím nejsou.

# Dotaz:

Super a tedy exact_match=True nepoužívám záměrně protože v základu mi to dává svobodu takm kde nechci vytvářet třeba pomocné dumy metod y a chci jen ověřit text třeba podle začátku, tam mohu odmazat ty části s proměnými hodnotami - a zároveň když zapíšu celý obsah výýjimkové funkce, tak se defakto z toho stane přirozený exact_match=True protože se kotrolují celé předané řetěce vůči nalezeným a když sou předané celíé tak musí celé sedět.

a ted yje to spíše tkové zjendoušení - ale na druhou stranu s tím jsem ten assert i psal aby nepotřebuoval nutně zadávat všechny data  - ale aby tu byla ta možnost, ale aby v základu fungoval jen tak že se mu přepíše obsah výjimové funkce tak jak je v ní - protě zkopírovat z výjimkové funkce a vliožit do testu a dopsat potřebné pomocné výpočty ab správně zobrazil proměné a to je celé - a tedy z toho pohledu pak přestává exact_match=True mít nějaký význam a je spíše deklarací že takto testujeme a ple není něším co by vytvářelo rozdíl a tedy v testech ho nepoužívám - ale zase o to více použávam verbose=False, a zapínaám si je jen když chci identigikovat co přesně neprošlo. Ale na to si se nepptal :-D

Ated ynpiš zda takto stačí a nebo ještě k tomu něco chceš, a ted yzda můžeme pokračovat dál :)

# Claude:

Díky, to dává smysl a je to konzistentní s C3. Podívám se, co z toho plyne pro guide, a pak pokračuju kolem 3. Nejdřív dohledám, kde které README nástrojů leží.

# Dotaz:

Super a díky  moc :-)

A ted yúspěšně se nám povedlo vyčerpat kredit, který je už zase obovený - a ted ypoprosím tě zda by jsi mohl navázat tam kde jsi skončil a plynule pokračovat dál :-)

# Claude:

Navazuju: kolo 3 (katalog nástrojů) je v dávce `guide_tests_batch_3.txt`.

Dávka obsahuje dva soubory:
- `readmes/section_testing_tools.md`
- `patch_round_3.py`, který přepíše dokument o `assert_exception_function` a rozcestník.

Patch spusť až po `patch_round_2.py`, protože navazuje na jeho změny. Zkušebně jsem ho spustil nad texty z dávek 1 a 2 a všech 12 náhrad sedí přesně jednou. Kotvy v katalogu jsem ověřil (žádná špatná). Pytest jsem nespouštěl.

**K `exact_match`:** tvé vysvětlení stačí a beru ho. Plně vložený text se chová jako rovnost a výchozí režim ti dává volnost zkontrolovat jen začátek. Patch proto přepíše R7 na pravidlo „vlož celý text karty z raiseru a vynech jen proměnné části, `exact_match` se nepoužívá". Zároveň odstraňuje otevřenou otázku o `exact_match` z obou dokumentů. Jediné, co si výchozí režim nevšimne, je text navíc přidaný do karty a `label=None`. U těchto dvou případů dokument radí použít `exact_match=True` jen v tom jednom volání. Že `verbose=False` vypínáš a zapínáš při hledání chyby, odpovídá C3.

**Co je v katalogu:**
- společný kontrakt nástrojů,
- tabulka rozdílů, na kterých se dá splést (parametry případů, výjimka konstruktoru, výchozí `deep_check`),
- karty pro `assert_rule_contract`, `assert_action` a alias, `assert_type_contract`, `assert_validate_wrapper`, `assert_pattern`, třídu výjimky a bulk test, `assert_profile` a rodinu `object`.

Každá karta má co testuje, kdy ji použít, kdy ne, příklad, pasti a odkaz na README knihovny. Příklady u rules, akcí a typů jsou ze skutečných testů (`IsEmptyDir`, `ToPascalCase`, `ByteCount`).

**Co jsem při čtení zjistil a stojí za pozornost:**
- **Nástroje, které jsem ve vašich testech neviděl:** `assert_pattern`, `assert_validate_wrapper`, `assert_exception_class` a `exceptions_bulk_test` jsem četl jen z README. `assert_profile` se v nahraných testech používá jen v testech samotného nástroje a nemá README. Karty to výslovně uvádějí.
- **Neobsažený nástroj:** hlavní README odkazuje na `simplibs-serialize` s `README_SERIALIZE_TESTING.md`, který jsem nedostal, takže karta pro něj chybí. Jeden soubor s README (a případně kód) bys mohl poslat před kolem 5.
- **Chybějící odkazy:** u `assert_exception_class` a bulk testu výjimek jsem použil ověřený odkaz na `README_TESTING.md`. Přesné URL jejich README v `orchestrators/` jsem neviděl, takže je jen jmenuji.
- **Past:** `exceptions_bulk_test` má výchozí `deep_check=False`, kdežto `assert_exception_function` má `True`. Je to v tabulce rozdílů.

**Změna plánu:** recepty (`section_testing_recipes.md`) jsem odsunul na kolo 4, protože jsou rozsáhlé a chci je s tebou projít zvlášť. Setup, workflow a brief se tím posouvají na kolo 5. Patch to promítne do tabulky v rozcestníku (stav „round 3 of 5").

Do kola 4 (recepty) mi stačí, že potvrdíš zbytek tohoto kola a případně pošleš README k serialize. Z původního guide testů budu přebírat obsah receptů (druhy kódu, prostředí, vlákna, definiční složky, test veřejného API) a přepíšu ho znovu podle nových pravidel, nic přímo. Pokud chceš, aby tam byl nějaký konkrétní starý soubor beze změny, řekni mi to.

# Dotaz:

SUper a díky moc :-)

A tedy pro mě je už nový den a teprve ráno, kdy se rokoukávám, a tedy poprosil bych tě aby jsi mi uděalal nejprve takový přehled toho co už máme a co nás ještě čeká - tak abych měl přehled, a pak jen vyhjmenovat soubory které by se ti hodilo poslat - a ted yzda raději soubory a nebo jejich readme :-)

# Claude:

Dobré ráno! Všechno z předchozích dní mám k dispozici, nic z toho znovu posílat nemusíš. Tady je přehled.

## Co už máme

| Soubor | Co v něm je | Stav |
|---|---|---|
| `README_GUIDE_TESTS.md` | rozcestník: účel, layout `tests/`, 10 zásad, konvence C1–C8, tabulka „co testuju → čím", pokrytí, kontrolní seznam | ✅ dávka 1 |
| `README_GUIDE_TESTS_EXCEPTION_FUNCTION.md` | vlajková loď `assert_exception_function`, pravidla R1–R8, pasti porovnání | ✅ dávka 2 (+ úprava R7 v dávce 3) |
| `section_testing_tools.md` | katalog ostatních nástrojů, kdy co použít, rozdíly mezi nimi | ✅ dávka 3 |
| `patch_round_2.py`, `patch_round_3.py` | opravy rozcestníku a dokumentu o výjimkové funkci | ✅ spustit v tomto pořadí |

Pořadí u tebe: `create_files` pro dávky 1, 2 a 3, pak `patch_round_2.py`, pak `patch_round_3.py` (druhý patch předpokládá, že první proběhl). V rozcestníku zůstanou odkazy na ještě nenapsané dokumenty.

## Co nás ještě čeká

| Kolo | Soubor | Obsah |
|---|---|---|
| **4** | `section_testing_recipes.md` | recepty po druzích kódu (funkce, akce, rule, anotace, konstanta, třída, kořen balíčku), prostředí a globální stav, vlákna a async, definiční složky, souhrnné testy (veřejné API, počty, argument validation, architektura), testy samotných nástrojů |
| **5** | `section_testing_setup.md` | `pyproject.toml` (pytest, coverage, `py.typed`), `conftest.py`, `tests.yml`, odznáčky |
| **5** | `README_GUIDE_WORKFLOW.md` | předávání dávek, `create_files`, patch skripty (testy i kód) |
| **5** | `templates/TESTS_BRIEF.template.md` | co mi pro novou knihovnu předáš a co vrátím |
| **5** | `templates/conftest.template.py` | nový `conftest` do nové složky `templates` |

Na konci bych navrhl **pilotní zkoušku**: vezmeme knihovnu, která ještě nemá testy, a napíšu je jen podle guide a briefu. Ukáže se, co guide chybí.

Otevřené otázky z textů (nic neblokuje, rozhodneme je při psaní odpovídajících kol): jestli přepisovat staré testy s forwardovacím wrapperem, jak se píšou testy samotných nástrojů, a zda a jak popsat vytváření nového testovacího nástroje.

## Co by se hodilo poslat

Obecné pravidlo: **README posílej u nástrojů, které popisuju** (z nich popisuju, kód mi stačí jen tam, kde README chybí nebo je nejasné), a **skutečné soubory testů u receptů** (z nich se učím, jak se opravdu píše).

**Pro kolo 4 (recepty), soubory:**
- 3–5 testů z knihovny **regex**: `assert_pattern` jsem viděl jen v README, ne v praxi.
- 3–5 testů z knihovny **validate**: `assert_type_contract` a `assert_validate_wrapper`.
- jeden nebo dva testy ukazující **dekorátor nebo funkci mimo třídu** (otevřená otázka „kind tools"), pokud nějaké máš.
- jeden nebo dva testy ze **`simplibs-exception`** s `exceptions_bulk_test` nebo `assert_exception_class`.
- 2–3 testy **profilů z extractoru**, pokud existují mimo test nástroje (`assert_profile` nemá README).

**Pro kolo 4, README:**
- `README_SERIALIZE_TESTING.md` (a teprve potom případně kód nástroje), hlavní README na něj odkazuje a já nemám co popsat.

**Pro kolo 5:**
- celý **`pyproject.toml`** jedné hotové knihovny (soubory), ne jen výřez; z něj uvidím `requires-python`, metadata a `package-data`.
- všechny **další workflow z `.github/`**, pokud mají víc než `tests.yml` (například publikaci na PyPI).
- **strom jedné hotové knihovny** (`src` + `tests`) jako příklad pro brief.
- **knihovna bez testů** na pilotní zkoušku: její README a zdrojáky (soubory).

Nic z toho není nutné poslat naráz. Pro start kola 4 stačí regex a validate testy plus serialize README. Zbytek může přijít později. Jak se ráno rozkoukáš, napiš, co máš po ruce, a podle toho začnu.

# Dotaz:

Suuper a díky moc :-)

A tedy nejprve bych tě poprosil zdy by jsi mi mohl ještě jednou poslat `patch_round_2.py`, `patch_round_3.py` protože se ke mě nedostali a tedy, potřeboval bych je doposlat tak abych je mohl spustit :-)

A te yk souborům které jsi ode mě chtěl:
1) 3–5 testů z knihovny regex: `assert_pattern` jsem viděl jen v README, ne v praxi.
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\tests\presets\test_anchors.py
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\tests\presets\test_any_character.py
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\tests\presets\test_character_classes.py
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\tests\presets\test_character_types.py
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\tests\presets\test_groups.py

2) 3–5 testů z knihovny validate: `assert_type_contract` a `assert_validate_wrapper`.
Zde tedy pošlu pár ukázek testů z knihovny types která je postavena na logice rules a používá asserty z knihovny validate:
G:\!!!PYTHON\simplibs\LIBS\01-05__TYPES\simplibs-types\tests\colections\list\direct\test_list_not_empty.py
G:\!!!PYTHON\simplibs\LIBS\01-05__TYPES\simplibs-types\tests\colections\list\direct\test_list_unique.py
G:\!!!PYTHON\simplibs\LIBS\01-05__TYPES\simplibs-types\tests\colections\list\direct\test_list_unique_not_empty.py
G:\!!!PYTHON\simplibs\LIBS\01-05__TYPES\simplibs-types\tests\colections\list\parametrized\test_list_length.py
G:\!!!PYTHON\simplibs\LIBS\01-05__TYPES\simplibs-types\tests\colections\list\parametrized\test_list_max_length.py
++
Pár příkladu použití validate warperu:
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\tests\validators\test_validate_bool.py
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\tests\validators\test_validate_container.py
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\tests\validators\test_validate_float.py
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\tests\validators\test_validate_int.py
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\tests\validators\test_validate_mapping.py

3) jeden nebo dva testy ukazující dekorátor nebo funkci mimo třídu (otevřená otázka „kind tools“), pokud nějaké máš.
Tady bych potřeboval více vysvětlit co jsi tím měl na mysli a pak tedy ještě dopošlu :-)

4) jeden nebo dva testy ze `simplibs-exception` s `exceptions_bulk_test` nebo `assert_exception_class`.
Tady tedy k `exceptions_bulk_test` nemám žádný příklad, protože jsem ho zatím nikde nepoužil a tedy všechny testy řeším separátně a toto zde bylo jen pro to že by se mohlo hodit v nějakém dávkovém režimu, ale osobně tedy pro to testykteré by používali tento assert nemám.
A pro assert_exception_class jsou ukázky zde:
file:/G:/!!!PYTHON/simplibs/LIBS/01-02__EXCEPTION/simplibs-exception/tests/exceptions/base_error/test_simple_error.py
file:/G:/!!!PYTHON/simplibs/LIBS/01-02__EXCEPTION/simplibs-exception/tests/exceptions/conversion_errors/test_conversion_error.py
file:/G:/!!!PYTHON/simplibs/LIBS/01-02__EXCEPTION/simplibs-exception/tests/exceptions/dependency_errors/test_dependency_error.py

5) 2–3 testy profilů z extractoru, pokud existují mimo test nástroje (`assert_profile` nemá README).
Zde jsem tedy nedohledal žádné testy a tedy také jsem to zatím takto samostatně nepoužil :-)

To je tedy vše pro kolo 3 a pro kolo 4 píšeš:
`README_SERIALIZE_TESTING.md` (a teprve potom případně kód nástroje), hlavní README na něj odkazuje a já nemám co popsat.
file:/G:/!!!PYTHON/simplibs/LIBS/02-06__SERIALIZE/simplibs-serialize/docs/README_SERIALIZE_TESTING.md

A tedy kdyby bylo ještě něco třeba tak mi napiš :-)

s tím že kolo 5 zatím neřeším a znovu mi to vše připomeň až bude na řadě :-)

# Claude:

Oba patche jsou teď samostatné soubory: `patch_round_2.py` a `patch_round_3.py`. V dávkách byly jen jako sekce za značkou, proto se k tobě nedostaly. Ulož je do složky, ve které leží `readmes/` s rozcestníkem. Spouštěj je v tomto pořadí a oba jen jednou; při nenalezení textu spadnou, takže nic tiše nepřepíšou. Zkompiloval jsem je a dřív jsem je vyzkoušel nad texty z dávek 1 a 2.

## Co jsem se z nových souborů dozvěděl

Všech 19 souborů jsem prošel.

**Testy regexu (`assert_pattern`):**
- Skutečné použití má volbu `flags=` (v README jsem ji neviděl) a pro nulově široké kotvy `matches=[""]`.
- Dobrý vzor pro recepty: tabulka presetů (`CASES` + `parametrize`) a vedle ní zvláštní testy chování (`$` toleruje koncový newline, `\Z` ne; atomická skupina nebacktrackuje).
- Atomická skupina a flagy ukazují, že ověřuju i chování skrz `RegexPattern`, ne jen vykreslený text.

**Testy typů a validate:**
- `assert_type_contract` se píše jedním voláním. Parametrizovaný typ se sestaví v testu (`list_length(2)`).
- `expected_error_name` lze předat jako seznam po indexech, s komentářem u každé neplatné hodnoty, které pravidlo selže (`list_unique_not_empty`). Dobrý vzor.
- `assert_validate_wrapper` je skutečně použit s `sample_params`. Moje ilustrativní karta (`validate_string`, `string_rule`) byla vymyšlená, takže ji nahradím skutečným příkladem `validate_int`.

**`assert_exception_class`:** skutečné použití je minimální: `assert_exception_class(subtests, SimpleError)` nebo s `expected_parents=SimpleError`.

**`assert_round_trip` ze serialize** je jiný tvar, než většina nástrojů:
- Nemá `verbose`, `intro` ani `deep_check`; selhání nahlásí jako subtest a nevyhazuje výjimku.
- Má vlastní parametry `annotation`, `compare`, `strict`, `check_json`.
- README popisuje i důležitý vzor: registrovaný typ se registruje ve fixture a po testu se odregistruje, jinak „uniká" do ostatních testů. To patří do receptů (globální stav).

## Které z konvencí se v těchto knihovnách liší od schválených C1–C8

Nic nového nenavrhuju, jsou to „knihovny k dorovnání":

- `verbose=False` (C3) mají jen testy `validate`. `regex` a `types` ho vynechávají.
- Docstring u testu (C1) mají všechny; na úrovni modulu navíc `types` a `validate`. Navrhuji C1 doplnit: **ani modul nemá docstring**, název souboru říká dost.
- Anotace (C2) chybí u části testů (`test_character_classes_compose_with_quantifiers`, všechny `test_validate_*`).

## K tvým odpovědím

- **Bod 3, „kind tools":** nebyl to můj výmysl, je to z tvého handoutu v seznamu otevřených věcí. Myslel jsem testy kódu, který není `Rule`, `Action` ani validovaný typ, tedy funkce a dekorátory mimo třídu (například `create_simple_object` a `randomize_value` z knihovny `object`). Pokud takový kód v nějaké knihovně máš, jeden dva testy by se hodily, pokud ne, zapíšu v receptech jen pravidlo „plain pytest" a otázku ponechám otevřenou.
- **Bod 4 a 5:** `exceptions_bulk_test` jsi nikdy nepoužil a `assert_profile` také ne. Na to se hodí rozhodnutí níže.

## Dvě otázky (stačí číslo možnosti)

**1. Jak anotovat parametr `subtests` v testech?**
- A) `Any` (tak to dělá `regex`).
- B) `pytest.Item`: tak to dělá `types`, ale **je to špatný typ** (subtests není testovací položka).
- C) typ, který pytest 9 případně exportuje; v sandboxu pytest nemám, takže nemůžu ověřit, jestli ho exportuje.

Doporučuji **A**: `Any` je správně a jednoduché; pokud C existuje, přejdeme na něj později jednou změnou.

**2. Co s nástroji, které nikdo nepoužívá (`exceptions_bulk_test`, `assert_profile`)?**
- A) Nechat karty, jak jsou (s poznámkou „v praxi nepoužito").
- B) Stáhnout je na jednořádkovou zmínku s odkazem na README, bez příkladu a pastí.

Doporučuji **B**: guide má psát o tom, co se používá. U `assert_profile` ještě zmíním, že README chybí, a až se použije, doplníme kartu.

## Co přijde dál

Po odpovědi napíšu kolo 4: `section_testing_recipes.md` plus `patch_round_4.py`, který aktualizuje katalog (skutečné příklady `assert_validate_wrapper` a `assert_pattern`, karta `assert_round_trip`, zmenšené karty podle tvé odpovědi 2). Kolo 5 zatím neřeším a připomenu ti ho, až bude na řadě.

# Dotaz:

Super a tedy se vším souhlas a můžeš pokračovat na další část :-)

# Claude:

Navazuju na kolo 4. Nejdřív si znovu přečtu, co původní guide říkal o druzích kódu, prostředí a vláknech, ať to přepíšu podle nových pravidel.

Kolo 4 je hotové. Dávka `guide_tests_batch_4.txt` obsahuje `readmes/section_testing_recipes.md` (asi 480 řádků) a `patch_round_4.py`. Patch jsem dal i jako samostatný soubor, ať se neztratí jako minule.

Ověřil jsem to takto: z dávek jsem poskládal soubory, spustil `patch_round_2.py`, `patch_round_3.py` a `patch_round_4.py` za sebou v pořadí, v jakém je spustíš ty. Všechny tři doběhly bez chyby a všechny kotvy (včetně 11 odkazů mezi soubory) sedí. Pytest jsem nespouštěl.

**Pořadí u tebe:** `create_files` pro dávku 4, a pak `patch_round_4.py` (až po `patch_round_2.py` a `patch_round_3.py`).

## Co je v receptech

Recepty jsou napsané znovu podle nových pravidel. Vycházejí z obsahu starého guide, ale ten nemusíš přesouvat, nic z něj není převzaté doslova mimo to, že některé ukázky (prostředí, vlákna, definiční složky) mají stejný základ.

- tabulky (včetně tabulky lambd pro „špatná volání"),
- testování chyb ve volajícím kódu (C4),
- **tabulka „druh kódu → nástroj → co přidat"** s 16 druhy (nově akce, rule, validovaný typ, `validate_*` wrapper, round trip, registry, souborový systém),
- tři doprovodné testy vedle kontraktu akce: „dává, co dává funkce" (se seedovaným náhodným porovnáním), „nemá stav", async přes `acall`. Příklad je skutečný (`COMPACT` z `text`),
- prostředí a globální stav včetně fixture pro registraci a odregistrování typu (z README serialize),
- platformy a souborový systém podle `conftest.py` z `file`,
- vlákna, async, kontextové proměnné,
- definiční složky,
- čtyři souhrnné testy: veřejné API, tvar balíčku, „argument sweep" a architektonický test,
- testy samotných testovacích nástrojů (`Recorder`, `make_*` fixtury),
- ověřování testů (mutace ručně, CI) a past z praxe.

## Co dělá patch v katalogu a rozcestníku

- Rozcestník: stav „round 4 of 5", tabulka souborů; C1 doplněno o **ani modul nemá docstring**; C2 o **`subtests` je `Any`, nikdy `pytest.Item`**; „knihovny k dorovnání" rozšířeno o `regex`, `types`, `validate`; odstraněna otázka o testech nástrojů (je v receptech).
- Katalog: skutečný příklad pro `assert_validate_wrapper` a `assert_pattern`, seznam `expected_error_name` u `assert_type_contract`, poznámka o `deep_check=False` u preset řetězu a nová karta `assert_round_trip`. `exceptions_bulk_test` a `assert_profile` jsou podle tvé volby stažené na krátkou zmínku.

## Co jsem předpokládal (řekni, jestli to nesedí)

- Fixture, kterou používá víc souborů, patří do nejbližšího `conftest.py`; použitá jedním souborem zůstává v něm (podle `FakeStream` v `extractor/cli/conftest.py` a `FakeLogger` přímo v testech).
- Soubor veřejného API se jmenuje `test_public_api.py` ve všech knihovnách. `text` ho dnes jmenuje `test_package.py`, takže by se přejmenoval.
- Architektonický test (jen v `extractor`) označuji 🟡 jako doporučený pro každou knihovnu, ale šablona zatím neexistuje, takže je to otázka k rozhodnutí po první adopci.

Co jsem neověřil: příklad `Recorder` jsem převzal z `extractor`, ale tvrzení „pro recorder musí být `verbose=True`" je moje úvaha z toho, jak se `verbose` chová u `assert_exception_function`. Pro `assert_profile` jsem ho nezkoušel.

Další je kolo 5: `section_testing_setup.md`, `README_GUIDE_WORKFLOW.md`, `TESTS_BRIEF.template.md` a `conftest.template.py`. Jak jsi chtěl, připomínám ti ho teď, protože je na řadě. K němu bych potřeboval soubory z mého seznamu:
- celý `pyproject.toml` jedné hotové knihovny,
- další workflow z `.github/`, pokud existují,
- strom jedné hotové knihovny (`src` + `tests`),
- README a zdrojáky knihovny bez testů pro pilotní zkoušku.

Až budeš mít chvíli, pošli je a rovnou začnu.

# Dotaz:

Super a díky moc :-)

A tedy jdeme pomalu do finále :-)

a tedy zde je pár ukázek pyproject:
file:/G:/!!!PYTHON/simplibs/READMES/pyproject_extractor.toml
file:/G:/!!!PYTHON/simplibs/READMES/pyproject_text.toml
file:/G:/!!!PYTHON/simplibs/READMES/pyproject_serealize.toml

A tedy v .github mám jen test.yml:
LIBS/03-01__EXTRACTOR/simplibs-extractor/.github
LIBS/03-01__EXTRACTOR/simplibs-extractor/.github/workflows
LIBS/03-01__EXTRACTOR/simplibs-extractor/.github/workflows/tests.yml

```
name: tests

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

jobs:
  test:
    name: ${{ matrix.os }} / Python ${{ matrix.python }}
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python: ["3.11", "3.12", "3.13"]

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
          cache: pip
          cache-dependency-path: pyproject.toml

      - name: Install the package with its dev dependencies
        run: |
          python -m pip install --upgrade pip
          python -m pip install -e ".[dev]"

      # -rs lists every skipped test with its reason, so a skip that should not be there is visible
      - name: Run the tests with coverage
        run: python -m pytest -q -rs --cov=simplibs.extractor --cov-branch --cov-report=term-missing

```

Jako strom jsem ti vybral knihovnu cli protože nemá tolik kodu:
docs
docs/README_CLI_INTERACTION.md
docs/README_CLI_PROMPTS.md
docs/README_CLI_REPORTING.md
docs/README_CLI_VERBOSITY.md
src
src/simplibs
src/simplibs/cli
src/simplibs/cli/interaction
src/simplibs/cli/interaction/_helpers
src/simplibs/cli/interaction/_helpers/__init__.py
src/simplibs/cli/interaction/_helpers/is_terminal.py
src/simplibs/cli/interaction/_validations
src/simplibs/cli/interaction/_validations/__init__.py
src/simplibs/cli/interaction/_validations/raise_not_interactive_error.py
src/simplibs/cli/interaction/__init__.py
src/simplibs/cli/interaction/is_interactive.py
src/simplibs/cli/interaction/require_interactive.py
src/simplibs/cli/prompts
src/simplibs/cli/prompts/_helpers
src/simplibs/cli/prompts/_helpers/__init__.py
src/simplibs/cli/prompts/_helpers/build_rejection_message.py
src/simplibs/cli/prompts/_helpers/describe_range.py
src/simplibs/cli/prompts/_helpers/format_default_hint.py
src/simplibs/cli/prompts/_helpers/parse_keys.py
src/simplibs/cli/prompts/_helpers/print_problem.py
src/simplibs/cli/prompts/_helpers/read_answer.py
src/simplibs/cli/prompts/_helpers/unquote_answer.py
src/simplibs/cli/prompts/_validations
src/simplibs/cli/prompts/_validations/__init__.py
src/simplibs/cli/prompts/_validations/raise_create_needs_kind_error.py
src/simplibs/cli/prompts/_validations/raise_default_not_in_options_error.py
src/simplibs/cli/prompts/_validations/raise_no_answer_available_error.py
src/simplibs/cli/prompts/_validations/raise_options_empty_error.py
src/simplibs/cli/prompts/_validations/raise_range_empty_error.py
src/simplibs/cli/prompts/__init__.py
src/simplibs/cli/prompts/prompt_choice.py
src/simplibs/cli/prompts/prompt_confirm.py
src/simplibs/cli/prompts/prompt_int.py
src/simplibs/cli/prompts/prompt_multi_choice.py
src/simplibs/cli/prompts/prompt_path.py
src/simplibs/cli/prompts/prompt_secret.py
src/simplibs/cli/prompts/prompt_text.py
src/simplibs/cli/prompts/resolve_or_prompt.py
src/simplibs/cli/reporting
src/simplibs/cli/reporting/__init__.py
src/simplibs/cli/reporting/print_choices.py
src/simplibs/cli/reporting/report_failures.py
src/simplibs/cli/verbosity
src/simplibs/cli/verbosity/__init__.py
src/simplibs/cli/verbosity/resolve_verbosity.py
src/simplibs/cli/__init__.py
tests
tests/interaction
tests/interaction/_helpers
tests/interaction/_helpers/test_is_terminal.py
tests/interaction/_validations
tests/interaction/_validations/test_raise_not_interactive_error.py
tests/interaction/test_is_interactive.py
tests/interaction/test_require_interactive.py
tests/prompts
tests/prompts/_helpers
tests/prompts/_helpers/test_build_rejection_message.py
tests/prompts/_helpers/test_describe_range.py
tests/prompts/_helpers/test_format_default_hint.py
tests/prompts/_helpers/test_parse_keys.py
tests/prompts/_helpers/test_print_problem.py
tests/prompts/_helpers/test_read_answer.py
tests/prompts/_helpers/test_unquote_answer.py
tests/prompts/_validations
tests/prompts/_validations/test_raise_create_needs_kind_error.py
tests/prompts/_validations/test_raise_default_not_in_options_error.py
tests/prompts/_validations/test_raise_no_answer_available_error.py
tests/prompts/_validations/test_raise_options_empty_error.py
tests/prompts/_validations/test_raise_range_empty_error.py
tests/prompts/test_prompt_choice.py
tests/prompts/test_prompt_confirm.py
tests/prompts/test_prompt_int.py
tests/prompts/test_prompt_multi_choice.py
tests/prompts/test_prompt_path.py
tests/prompts/test_prompt_secret.py
tests/prompts/test_prompt_text.py
tests/prompts/test_resolve_or_prompt.py
tests/reporting
tests/reporting/test_print_choices.py
tests/reporting/test_report_failures.py
tests/verbosity
tests/verbosity/test_resolve_verbosity.py
tests/conftest.py
.coverage
.gitignore
CHANGELOG.md
LICENSE
pyproject.toml
README.md


a tedy díval jsem se do novějších knihoven a třeba v extractoru mámeještě i tyto soubory v kořeni složky tests:
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/tests/conftest.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/tests/test_architecture.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/tests/test_public_api.py

A tedy stojí za úvahu zda z toho něco nepojmout jako vhodný prvek pro každou knihovnu a nebo jako doplňový prvek tam kde je to třeba?

A tedy zdroják pro zkoušku bychasi řešil odděleneně v dalším vláknu tak aby při čtejní jeho kody se nevypotřeboval kredti a tedy tato další odpověď mi od tebe přišlo - a tedy pak můžeme zkusit že ti pošlu zdroják z jedné nové knihovny která je dalším rozšíření extractoru - tedy už mám tyto plně hotové z readmes a testy a uploudem:
G:\!!!PYTHON\simplibs\LIBS\03-01__EXTRACTOR
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON
G:\!!!PYTHON\simplibs\LIBS\03-03__EXTRACTOR_JAVASCRIPT

A u těchto dvou mám jen část s kody:
G:\!!!PYTHON\simplibs\LIBS\03-04__EXTRACTOR_CSS
G:\!!!PYTHON\simplibs\LIBS\03-05__EXTRACTOR_HTML

Takže jsou to ideální pokusný králíci - s tím že kdybys chtěl mohu poslat pak i testy z těch předešlých dvou - ale nevím zda by to nějak pomohlo :-)

A tedy v této další odpovědit to tedy zase celé nějak shrň co vše máme a co nám ještě chybí, a co dál :-)

# Claude:

Dobré, tohle je přesně to, co jsem potřeboval k rozhodnutím. Níže je rozbor, tři otázky k rozhodnutí a celkový přehled. K tvému plánu s novým vláknem na konci ještě jedna důležitá poznámka.

## Co jsem zjistil

- **Tři `pyproject.toml` mají identickou testovací část**, liší se jen názvem balíčku v `source` a `package-data`. Chybí v nich **`fail_under = 100`**, které jsme schválili (C6), takže se přidá. Šablonou by byla jedna sekce s `<name>`.
- **`tests.yml` je také identický** kromě `--cov=simplibs.extractor`. Když v `[tool.coverage.run]` zůstane `source`, stačí holé `--cov`. Pak je soubor **stejný v každé knihovně** a mění se jen odznáčky v README. Vynechal bych `-q` (ruší `-v` z `addopts`) a `--cov-branch` (je už v konfiguraci).
- **Strom `cli`** dodržuje zrcadlovou strukturu skoro vzorově: `_helpers/` a `_validations/` mají každý soubor svůj test, 5+1 testů raiserů, `tests/conftest.py`. Chybí v něm ale `test_public_api.py` a `test_architecture.py`. Soubor `.coverage` v kořeni ověř, že je v `.gitignore`.
- **`conftest.py` z extractoru** přidává vzory, které recepty zatím nemají: `isolated_registries` (snapshot slovníků a obnova po testu **na místě**, `clear()` a `update()`, bez přebindování), `plain_text` (autouse izolace globálního přepínače jiné knihovny, tady `styles_disabled()`) a `dummy_action` / `make_action` (**skutečné minimální objekty** místo mocků).
- **`test_architecture.py` obsahuje dvě různé věci**: obecné kontroly konvencí (soubor se jmenuje podle toho, co definuje, `_DESIGN_NOTES` jako poslední příkaz, zrcadlení v obou směrech, výjimka pro složku `integration/`) a **specifické pořadí vrstev** (`LAYERS`). To první platí pro každou knihovnu, to druhé jen pro vrstvené.
- **`serialize` má v `pyproject` závislost `simplibs-sentinels` kvůli `simplibs.serialize.testing`**. Testovací balík je tedy součástí wheelu. README k `object` navíc uvádí `pytest.fail`, takže ten, kdo `testing` importuje, potřebuje pytest, který je jen v extra `dev`. To je otázka pro dokument o setupu (níže).

## Tři otázky

**1. `test_public_api.py`: povinný pro všechny knihovny?**
- A) Povinný všude. B) Jen pro knihovny, které mají root `__all__` větší než pár jmen. C) Doporučený.

Doporučuji **A**. Každá knihovna má root a jeho `__all__`, je to levné a už máme v kontrolním seznamu. `cli` ho dostane při nejbližší úpravě.

**2. `test_architecture.py`: kolik z něj je standard?**
- A) Celý všude (včetně vrstev). B) Obecná část povinná, vrstvy volitelné přes seznam `LAYERS` ve vzorové šabloně. C) Jen tam, kde jsou vrstvy (dnes extractor).

Doporučuji **B**. Zrcadlení, názvy souborů a `_DESIGN_NOTES` jsou mechanická kontrola našeho guide, kterou chceme všude. Vrstvy dávají smysl jen u knihoven, jejichž složky na sobě stojí (u `cli` jsou čtyři vedlejší oblasti, ne vrstvy). Šablona by počítala s tím, že `LAYERS` se u nevrstvené knihovny vynechá.

**3. `conftest.py`: standard, nebo menu?**
- A) Povinný soubor všude. B) Žádná šablona, ať si ho každá knihovna napíše. C) **Šablona jako menu bloků**, z něhož se kopírují jen potřebné (izolace globálního stavu závislostí, snapshot registrů, platformní značky, skutečné minimální objekty).

Doporučuji **C**. Pravidlo „prázdný `conftest` nevytvářet" platí dál.

**Drobnost (beru za přijaté, když nenamítneš):** fixtury a pomocné funkce v `conftest.py` mají jednořádkový docstring, protože jejich účel jméno neřekne. C1 (žádný docstring) zůstává pro testy.

## Kde jsme

| | Stav |
|---|---|
| Rozcestník `README_GUIDE_TESTS.md`, zásady 1–10, konvence C1–C8, tabulka nástrojů, pokrytí | ✅ |
| `…_EXCEPTION_FUNCTION.md` (R1–R8) | ✅ |
| `section_testing_tools.md` (katalog 12 nástrojů) | ✅ |
| `section_testing_recipes.md` (16 druhů kódu, souhrnné testy, nástroje) | ✅ |
| Patche 2–4 | ✅ |
| **Kolo 5:** `section_testing_setup.md` (pyproject, `tests.yml`, odznáčky), `README_GUIDE_WORKFLOW.md`, `templates/TESTS_BRIEF.template.md`, šablony (`conftest`, `test_architecture`, `test_public_api`, `tests.yml`, sekce `pyproject`) | ⏳ |
| **Nový recept:** snapshot registrů a skutečné minimální objekty (z tohoto conftestu) | ⏳ součást kola 5 |
| Pilotní zkouška na nové knihovně | ⏳ |

Při psaní setupu **ověřím vyhledáváním** aktuální hlavní verze `actions/checkout` a `actions/setup-python` a to, jestli do matice patří Python 3.14. V YAML od tebe jsou `@v4` a `@v5` a za rok se to mohlo změnit.

## Co dál a poznámka k pilotní zkoušce

Navrhuji: nejdřív dopsat kolo 5 **v tomto vláknu** (po tvých odpovědích na 1–3), aby byl guide kompletní. Pilotní zkoušku pak udělat v novém vláknu, jak chceš. **Nové vlákno ale nebude mít žádnou paměť a guide v něm neuvidím**, takže tam nahraj:
- zip celého guide (všechny soubory výše + šablony),
- vyplněný `TESTS_BRIEF`,
- zdrojáky pilotní knihovny a případně její README.

Jako pilot se hodí **03-04 (CSS)**, protože má jen kód a testy bych psal čistě podle guide. Je to navíc plugin extractoru: **profily** (kde se použije `assert_profile`) žijí v pluginech, takže pilot bude první skutečné použití toho nástroje. Podívej se do `03-02` a `03-03`, jestli tam nejsou testy profilů; zmínil jsi, že jsi je v extractoru nenašel, tady by mohly být. Testy z `03-02` bych nechal **až po pilotu** na slepé porovnání: napíšu je jen podle guide a ty uvidíš, v čem se liší od tvých.

Jedna omezení pilotní zkoušky: v sandboxu nemám pytest ani `simplibs-*`, takže testy napíšu čtením kódu a ty je spustíš a pošleš souhrn a tabulku pokrytí. Počítej s tím jako s první opravou.

Až odpovíš na otázky 1 až 3, napíšu kolo 5.

# Dotaz:

Super a díky moc :-)

A tedy u 1-3 souhlas s navrhnutým řešením, takže se klidně můžeš pustit do 5. kola :-)
S tím že potom klidně můžeme udělat i ty zkušební testy tady  - nic proti tomu enmám, jen mi šlo o to že se při nich asi párkrát vyčerpá krdit a tedy je dobré když je budeme dělat až budeme mít kompletně hotový giuiede. Takže po tom co dokončíš tuto další část a pokud to bude tak vše, tak jen napiš pošli zip s kody pro css knihovnu a můžeme to vyzkoušet zde - a alespoň si vše ozkoušíš a můžeš zhodnotit zda guide je dobře napsaný a nebo potřebuje ještě nějak rozšířit či upravit.

A tedy tím že jsou dvě, tak pak hned mohu zkusit i tu druhou v novém vláknu a jen ti předat ten guid a uvidíme zda ti to půjde i čistě jen na základě znalostí které si v něm předáš :-)

# Claude:

Beru to na kolo 5. Nejdřív ověřím aktuální verze GitHub Actions a stav Pythonu 3.14, protože tvé `@v4` a `@v5` mohou být po roce zastaralé.

# Dotaz:

Super a díky moc :-)
A tedy úspěšně se nám vyčerpal free kredit - který už je tedy zase obnovený, tak jestli tě mohu poprosit aby jsi navázal a pokračoval dál :-)

# Claude:

Pokračuju v kole 5. Nejdřív si znovu přečtu platformní `conftest.py` z `file`, aby blok v šabloně přesně odpovídal skutečnému.

# Dotaz:

Super a díky moc :-)
A tedy úspěšně se nám vyčerpal free kredit - který už je tedy zase obnovený, tak jestli tě mohu poprosit aby jsi navázal a pokračoval dál :-)

# Claude:

Kolo 5 je hotové. Dávka `guide_tests_batch_5.txt` obsahuje 11 souborů a `patch_round_5.py` jsem přiložil i samostatně. Tím je guide kompletní a můžeme zkusit CSS knihovnu.

## Co je v dávce

**Dokumenty (`readmes/`):**
- `section_testing_setup.md`: `pyproject` (test část s `fail_under = 100`), `py.typed`, `conftest.py`, `tests.yml`, odznáčky, lokální běh, `.gitignore`, kontrolní seznam.
- `README_GUIDE_WORKFLOW.md`: formát dávky se značkami, patch skripty, pořadí stavby, co obsahuje odpověď, smyčka s během u tebe, když test selže, co jde ověřit v sandboxu, předání nové knihovny.

**Šablony (`templates/`):**
- `TESTS_BRIEF.template.md`
- `tests.yml.template`
- `pyproject_tests.template.toml`
- `conftest.template.py`: menu bloků A–E (izolace přepínače, snapshot registrů, čisté prostředí, platformní značky, skutečné minimální objekty)
- `test_public_api.template.py`
- `test_architecture.template.py`
- `create_files.template.py`
- `patch.template.py`

Pořadí u tebe: `create_files` pro dávku 5 a pak `patch_round_5.py` (po patchích 2–4).

## Rozhodnutí z minulé zprávy

- `test_public_api.py` je v každé knihovně.
- `test_architecture.py` je v každé knihovně. Obecná část vždy, kontrola vrstev jen tam, kde se vyplní `LAYERS`; s prázdným seznamem se přeskočí s důvodem.
- `conftest.py` je menu, ne soubor ke kopírování. Prázdný se nevytváří a fixtury mají jednořádkový docstring.

## Čeho jsem se dotkl, co jsi nezadal

- **Verze akcí v `tests.yml`:** podle vyhledávání (stav z července 2026) jsou aktuální `actions/checkout@v7` a `actions/setup-python@v6`. Tvoje `@v4` a `@v5` ještě fungují, ale běží na runtime, který GitHub vyřazuje. V dokumentu stojí, ať si aktuální hlavní verze znovu ověříš při kopírování. Přidal jsem `permissions: contents: read`.
- **Matice:** přidal jsem **Python 3.14**, tedy 12 jobů (3 systémy × 4 verze). Při tom se musí ve stejném commitu změnit klasifikátory v `pyproject` (3.14), `requires-python` a odznáček Python. Jestli už vyšla stabilní 3.15, jsem nepotvrdil, proto ji dokument neřeší.
- **Příkaz v CI** je teď `python -m pytest --cov --cov-report=term-missing`, bez názvu balíčku, takže `tests.yml` je ve všech knihovnách stejný.
- **Dva doplňky skriptů:** `create_files` nejdřív zkontroluje všechny cesty a až potom píše, hlásí `Created` nebo `Overwritten` a odmítne cestu uvedenou dvakrát v jedné dávce. Patch šablona stejně ověří všechny soubory před zápisem (moje dřívější patche 3 a 4 mohly při chybě druhého souboru nechat první upravený, nová šablona to řeší).

## Co jsem ověřil

- Všech 6 Python souborů se zkompiluje, `pyproject` šablona i `tests.yml` šablona jdou naparsovat a patche 2 až 5 po sobě doběhly nad rekonstruovaným stavem guide. Zkontroloval jsem i kotvy napříč všemi dokumenty.
- Šablony `test_architecture` a `test_public_api` jsem **spustil nad vymyšleným balíčkem** s nahrazeným `pytest`. Obecné kontroly prošly a negativní zkoušky zachytily špatný import mezi vrstvami i chybějící testovací soubor. Parametrizované testy se při tom nespouštěly s parametry a skutečné pytest ani pytest-cov jsem neměl.
- **Neověřeno:** že `pytest-cov` bere `fail_under` z `pyproject` (první běh v CI to potvrdí), že funguje `conftest.template.py` (je to převzaté z tvých souborů) a že existují odkazy `README_GUIDE.md` a `README_GUIDE_MAIN_README.md`, na které guide odkazuje, ale nejsou v balíku. Tvůj starší dokument je na místě, jen ho přesuň do stejné složky, nebo odkazy upravíme.

## Kde jsme

Guide testů je hotový (rozcestník, výjimková funkce, katalog, recepty, setup, workflow, brief, šablony). Zbývá **pilotní zkouška na CSS knihovně**. Pošli mi prosím:
- zip s `src/` knihovny `03-04__EXTRACTOR_CSS` (a její README, pokud existuje),
- její `pyproject.toml`,
- vyplněný brief, nebo mi odpověz na pár otázek z něj a doplním ho sám z kódu.

Testy pro `03-02` zatím nepotřebuji, nech je až po pilotu na slepé porovnání. Počítej s tím, že testy napíšu čtením kódu, spustíš je ty a pošleš mi souhrn a pokrytí.

# Dotaz:

SUper a díky moc :-)

A tedy zde je zip s kodem ccs extractoru:
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/src/simplibs/extractor_css/extractor_css.zip

S tím že readme a ani pyproject pro něj zatím nemám, ale pokud máš tak navazuje na extractor, a tedy pro jistotu ti dám readme extractor a extractor python a extractor javasript, a tedy i jejich pyproject, a klidně mi můžeš rovnou podle nich vytvořit i pyproject pro css :-)

A tedy pokud máš k tomu jetě nějaký dotaz, tak klidně napiš, a jinak se mlůžeš pustit do testů :-)

# Claude:

Rozbaluju kód a prohlížím strukturu, ať vím, co přesně se bude testovat.

Dokončil jsem rozbor a teď píšu testy. Začínám konstantami a malými pomocnými funkcemi, které hned spouštím v harnessu, ať jsou očekávané hodnoty ověřené.

# Dotaz:

Super a díky moc :-)

A tedy podvedlo se nám vyčerpat free kredit - a tedy ten už je zase obnovený -  a i pro mě je nový den, takže osím ab yjsi navázal tam, kde jsi se zastavil a plynule pokračoval dál :-)

# Claude:

Navazuju: jediný neprošlý test z konstant byl můj aritmetický omyl v pozici (správně je 30, ne 29). Opravím ho a pokračuju pomocnými funkcemi logiky.

Pokračuju: pomocníci jsou hotoví (196 kontrol prošlo). Teď píšu testy pro hledání importů, osnovu a čtyři veřejné funkce.

# Dotaz:

Super a díky moc :-)

a tedy během tvojí poslední odpovědi se nám zase povedlo vyčerpat free kredit, který už je tedy zase obnovený - a tak tě poprosím zda by jsi mohl navázat a plynule pokračovat dále :-)

# Claude:

Literály u akcí a presetů sedí s emulací. Teď píšu testy profilů, pluginu, veřejného API a architektury, a architekturu rovnou spouštím nad skutečnými zdrojáky.

Pilotní testy pro CSS knihovnu jsou hotové, ale spuštěný jsem je jen zčásti. Dávka `css_tests_batch.txt` obsahuje 66 souborů: 63 testovacích souborů, `tests/conftest.py`, `pyproject.toml` pro CSS knihovnu (podle JS a Python add-onů, s `fail_under = 100` a entry pointem `css`) a `tests.yml` ze šablony. Přiložil jsem i vyplněný `TESTS_BRIEF_extractor_css.md`. `py.typed` už v tvém zipu je. Rozbalení dávky jsem vyzkoušel šablonou `create_files` (66 souborů, obsah sedí).

## Co je ověřené a co ne

V sandboxu není `pytest` ani `simplibs-*`. Postavil jsem tedy malé náhrady `validate`, `text` a `types` a minimální náhradu pytestu a spustil jen to, co na nich stojí:

- **Konstanty, `logic/` a `logic/_helpers/`** (31 souborů, přes 500 kontrol): prošly. Při psaní se ukázalo asi 15 chybných očekávání, všechno mé chyby v počítání indexů; v kódu knihovny jsem nenašel žádnou chybu.
- **Pokrytí řádků těchto částí:** podle měření pod emulací jsou pokryté všechny řádky. Větve jsem neměřil.
- **`test_architecture.py`:** proběhl nad skutečnými zdrojáky a prošel, mirror má všech 61 zdrojových souborů svůj test, vrstvy sedí.
- **Neověřeno vůbec:** `file_rules`, `actions`, `presets`, `profiles`, `plugin` a `test_public_api.py`. Chování `assert_action`, `assert_profile` a `fail_under` v pytest-cov se dozvíme až při tvém běhu. Očekávané hodnoty u presetů a profilů jsem ověřil emulací funkcí, ne skutečnými akcemi.

**Spusť prosím** `python -m pytest --cov --cov-report=term-missing` a pošli souhrnný řádek, tabulku pokrytí a celý text všech selhání.

## Co mohu čekat, že selže

- **`profile.include`, `.exclude`, `.steps`:** testy předpokládají, že `Profile` tyto atributy uchovává pod stejnými jmény a tak, jak jsem je předal.
- **Pravidla cest:** případné odchylky v případu `IsIn` (přesná shoda jména složky) nebo velikosti písmen u přípon.
- **`test_register_all.py`:** sahá do soukromých `LANGUAGE_REGISTRY` a `PROFILE_REGISTRY` z `simplibs.extractor.registry._helpers` (stejně jako `conftest.py` extractoru). Test entry pointu se přeskočí s důvodem, pokud není balíček nainstalovaný (`pip install -e .`).

## Pozorování k tvému kódu

- **`register_all`**: docstring slibuje `StateError`, ale `register_profile` vyhazuje `AlreadyExistsError` (`EXTRACTOR_PROFILE_EXISTS`). Test pinuje druhé; docstring bych opravil.
- **`register_all(replace_existing=False)` není atomické:** jazyky se registrují před profily, takže při konfliktu profilu zůstanou `.scss` a `.less` registrované. Nepinoval jsem to.
- **Nepinované chování:** `is_license_comment` rozlišuje velikost písmen (`@License` nepozná). V dokumentaci není, takže jsem ho do testu nedával.

## Jak obstál guide

Většinu práce unesl: zrcadlení, tabulky, doprovodné testy vedle kontraktu, architektonický test z šablony i dávkový formát. Zjistil jsem ale tyto mezery:

1. **Varování (`warnings`)** chybí v receptech. Knihovna na poškozeném souboru vrací vstup a varuje; používal jsem `pytest.warns` a `warnings.catch_warnings(record=True)` s `simplefilter("error")` pro „žádné varování".
2. **C4 pro `@validate_call`:** guide chce třídu výjimky + `error_name`, ale u refusalů z `validate_call` jméno karty neznám a ve vašich sadách se testuje jen třída (`ValidationError`). Je potřeba výslovná výjimka.
3. **Instance pravidel složená z operátorů** (`&`, `~`, `|`) nemají nástroj: `assert_rule_contract` je pro třídu `Rule`. Dal jsem tabulku chování místo kontraktu.
4. **Testy funkcí vracejících offsety:** číselné pozice jsou náchylné na chyby. Lepší je ověřovat výřez (`text[start:end] == " /* x */"`) a čísla použít jen jako kotvy.
5. **Sdílená fixture pro porovnání dvou cest** (`stylesheet_samples`, 300 náhodných textů se seedem) patří do `conftest.py`. Menu nemá blok pro sdílená testovací data.
6. **`__all__` vedlejších balíčků** se testuje v `test_public_api.py` (tabulka `DOMAINS`); šablona jde jen po kořen.
7. **Sandbox ověřování:** čisté funkce se dají spustit s „stíny" knihoven a náhradou pytestu i bez instalace. Do workflow se to hodí jako dovolená technika.
8. **Test entry pointu** (skip s důvodem, pokud balíček není nainstalován) je užitečný recept pro každý add-on.

K jedné věci se rozhodnout: opravy guide (1 až 8 výše) navrhuji sepsat jako **kolo 6** s patchem, ale až po tvém běhu testů, aby se do něj dostaly i věci, které selžou. Souhlasíš s takovým pořadím?

# Dotaz:

Super a díky moc :-)

A ted yuž mám po snídani a pouštím se do práce :-)

A ted ytesty jsem si spustil a zde je výsledek:


A tedy výsledek je super a zajímaá mě tvoje zhodnocení a návrh dalšího kroku :-)

# Claude:

Výsledek je výborný: 763 prošlých, žádné selhání, a potvrdilo se i to, že `fail_under` funguje (build spadl na 99,86 %). Zbývá jedna částečná větev v `build_outline.py` (41→43), tak se na ni podívám.

# Dotaz:

SUper a díky moc :-)

a tedy i přes to že toto mají být krátké soubory tak při jejich generování se nám novu spotřeboval free kredit :-D

Ale už je zase obnovený - tak to zkus nejprve zhodnotit, zda děláme alespoň nějaký pokrok a netočíme se na místě - třeba že už je dlouhé vlákno a tak jen načtení vypotřebuje všehen kredit - a pokud by to tak bylo tak asi je lepší začít nové vlákno kde bych ti zkopíroval tuto konverzaci - pokud je to tak, že už už to máš skoro dokončený a tedy každým tím vyčerpáním kreditu děláme pokrok - tak kklidně pokračuj dál a uvidíme :-)

# Claude:

Dělíme se o pokrok i o problém. Pokrok je skutečný, ale vlákno je už příliš dlouhé, takže **doporučuji pokračovat v novém vlákně**.

**Pokrok** (nemáme se čeho točit):
- Guide je kompletní (pět kol, šablony, workflow).
- Pilot na CSS knihovně dopadl při prvním reálném běhu skvěle: 763 prošlých testů, žádné selhání, pokrytí 99,86 %, a `fail_under` se potvrdil.
- Zbývala jediná větev. Opravu jsem připravil jako `patch_css_tests_1.py` a v sandboxu jsem ji ověřil, takže po ní by pokrytí mělo být 100 %.

**Proč nové vlákno:** nevidím, kolik kreditu se spotřebuje, ale vím, jak vlákno funguje: každá zpráva znovu zpracovává celou historii, a ta je teď obrovská (stovky tisíc znaků výpisů). Krátké soubory tedy stojí hodně hlavně kvůli kontextu, ne kvůli jejich velikosti. Další kolo (úpravy existujících souborů) navíc potřebuje číst **tvoje aktuální soubory** v novém rozložení, což je v novém vlákně přesnější a levnější.

**Co jsem pro přechod připravil:** `HANDOVER_next_thread.md` obsahuje:
- stav a mapu tvého rozložení `docs/`,
- výsledek pilotu a co z něj plyne,
- **seznam 14 úprav, které se mají udělat v existujících souborech** (zhodnocení, o které jsi žádal): C4 pro `@validate_call`, nové recepty (varování, ověřování rozsahů výřezem textu), řádky v tabulkách (instance pravidel, registrace add-onu), poznámky u nástrojů, blok F do `conftest`, úpravy workflow a šablon,
- **přepis odkazů** po přesunu souborů (a překlepy v názvech `conftes.py.tmpl` a `test_architectur.py.tmpl`),
- další kroky a to, co v novém vlákně nahrát.

**Co teď udělat:**
1. Spusť `patch_css_tests_1.py` a pustit testy znovu (mělo by být 100 %).
2. Otevři nové vlákno, nahraj zip složky `docs/` a `HANDOVER_next_thread.md` a napiš: „pokračujeme kolem 6 podle handoveru".

K přesunu konverzace samotné: nemusíš ji kopírovat celou, handover obsahuje všechno podstatné a čtení celé historie by znovu spotřebovalo kredit.
