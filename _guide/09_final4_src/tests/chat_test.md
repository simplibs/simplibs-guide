# Dotaz:

Ahojky :-)

pro mě je tu nový den a chystám se teprve pro snídani - takže zatím jen takto zdravím  - a zároveň si dělám časové razítko pro limit vyčerpání free kreditu, tak aby se nám pak obnovil zase o to dříve :-)

Takže zatím netřeba nic, a ozvu se po snídani :-)

# Claude:

Ahoj, Sudipe! :-)

Hezké ráno, příjemnou snídani. Časové razítko je zaznamenané, tak se ozvi, až budeš připravený.

# Dotaz:

Super a díky moc :-)

A tedy já už po snídani a připravenáý se pustit do práce :-)

S tím že poslední týden jsme tu spolu pracovali na guide pro moje knihovny - tak abych ti vše nemusel popisovat znovu a znovu, a ted ymohl ti přdat nějaké jednotné informace kde všechno bude shrnuté a ty jai mi pak na jejich základě vytvořitl to co bude třeba - tey v mém mikoroknihovním systému simplibs, kde už máme přes dvacet knihoven jsou tři hlavní části - kod - testy - dokumentace.

S tím že rovnou jsme to vše i začali skoušet, protože mám dvě knihovny u kterých mám hotový kod - takže ideální kandidáti na to vyzkoušet, jak se podle guidu budou vytvářet testy a dokumnetace - a tedy v jednom z předchozích vláken jsme už zkoušeli vytvořit testy pro jednu z nich a dopoadlo tovýborně, a nyní bychom se měli zaměřit na otestování dokumnetace.

S tím že na guide stále ještě pracuji a tey o to co zde budeme dělat dnes je takový jeho test, zda je v něm vše smysluplné a tak jak má a zda na jeho základě vychází očekávaný výsledek - takže ipřes to že pracujeme na reálné knihovneě pro kterou děláme to co je třeba pro její vydání - zároveň tím i testujeme a ladíme náš gudet - tak trochu je to jako dvě mouchy jednou ranou .-)

A tedy to je to co nás dneska čeká :-)

s tím že krátce k simpplibs systému - jedná se o sadu malých knihoven kde každá řeší jen malou část a tedy vizí pro ně byla představa určité stavebnice jako je třeba lego, kde se na základě těchto malách skostiček budou skládat většší celky :-) A te yklinovny navzájem používají sebe s tím že momentálně mám 4 úrovně knihoven:

00 - základ které nejsou určené pro psaní kodu:
LIBS/00-01__ANCHOR
LIBS/00-02__GUIDE

01 - zákldní knihovny - nejspodnější dílečky
LIBS/01-01__SENTINELS
LIBS/01-02__EXCEPTION
LIBS/01-03__RULES
LIBS/01-04__VALIDATE
LIBS/01-05__TYPES
LIBS/01-06__ACTION
LIBS/01-07__CONSTANT
LIBS/01-07__OBJECT
LIBS/01-08__RANDOMIZE
LIBS/01-09__REGEX
LIBS/01-10__PATTERNS
LIBS/01-11__MARKDOWN
LIBS/01-12__SIGNATURE

02 - nadstavbové knihovny dodefinovávájic prvky pro základní knihovny - tedy definují vlastní action, nebo typy nebo rules:
LIBS/02-01__PATH
LIBS/02-02__FILE
LIBS/02-03__STYLE
LIBS/02-04__CLI
LIBS/02-05__LOGGER
LIBS/02-06__SERIALIZE
LIBS/02-07__TEXT

03 - zatím nejvyšší vrstva která kombinuje 01 a 02 a na jejich základě staví svojí logiku:
LIBS/03-01__EXTRACTOR
LIBS/03-02__EXTRACTOR_PYTHON
LIBS/03-03__EXTRACTOR_JAVASCRIPT
LIBS/03-04__EXTRACTOR_CSS
LIBS/03-05__EXTRACTOR_HTML

A tedy zde je zatím jen extractor - který byl vlastně tm kodem na začátku do kterého jsem se pustil a který mě přivedl k myšlence že potřebuji menší dílečky protože byl moc obsáhlí a špatěnse mi v něm tak orientovalo - a tedy nyní se nám s ním zase pomyslně uzavírá cesta - kdy už všechny dílky které potřebuje mám a tedy stavíme na něm dále :-)

a ted yzde ti zatím předám ty hlavní readme těch knihoven které extractor přímo používá:
file:/G:/!!!PYTHON/simplibs/READMES/01-02_README_EXCEPTION.md
file:/G:/!!!PYTHON/simplibs/READMES/01-04_README_VALIDATE.md
file:/G:/!!!PYTHON/simplibs/READMES/02-01_README_PATH.md
file:/G:/!!!PYTHON/simplibs/READMES/02-02_README_FILE.md
file:/G:/!!!PYTHON/simplibs/READMES/01-03_README_RULES.md
file:/G:/!!!PYTHON/simplibs/READMES/01-06_README_ACTION.md
file:/G:/!!!PYTHON/simplibs/READMES/01-05_README_TYPES.md
file:/G:/!!!PYTHON/simplibs/READMES/01-11_README_MARKDOWN.md
file:/G:/!!!PYTHON/simplibs/READMES/02-04_README_CLI.md
file:/G:/!!!PYTHON/simplibs/READMES/02-05_README_LOGGER.md
file:/G:/!!!PYTHON/simplibs/READMES/02-03_README_STYLE.md


A tedy zde jsou readme extractoru a prvních dvou jeho rozšíření pro python a javascript, které tedy už jsou zcela hotové:
file:/G:/!!!PYTHON/simplibs/READMES/03-01_README_EXTRACTOR.md
file:/G:/!!!PYTHON/simplibs/READMES/03-01_README_EXTRACTOR_JAVASCRIPT.md
file:/G:/!!!PYTHON/simplibs/READMES/03-02_README_EXTRACTOR_PYTHON.md.md

A tedy t co bych chtěl zkusit v tomto vláknu je vygenerovat testy pro extractor html - tedy guide pro testy jsme si už testovali na knihovně css - ale jednak jsme to am dělali v tom samém vláknu jako jsi vytvářel ty podklady takže jsi tam mohl teoreticky čerpat  i ze znalostí které v guide pro testy nejsou uvedené (tedy ne že bych si to myslel ale ta možnost tu je) a tedy dohodli jsme se že aby test byl úplný je dobré to vše otestovat i takto v novém vláknu tak abychom měli jistotu že to samé co jsi udělal pro knihovnu css zvládneš i čistě taot na základě zipu guidu :-)

file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests/tests_guide.zip

Takže je to tey zároveň vytváření testů které potřebujeme a zároveň i test samotného guide :-)

s tím že v těchto knihovnách to máš vše troch snadnější o to, že zde nejsou validatční funkce - to vše je v extractoru, takže zde jsou testy o to snadnější :-)

A tedy říkal jsem si zda bych ti měl předávat nějaké podklady navíc třeba ukázky toho jak sjsi to vše řešil pro css knihovnu, ale pak jsem si řekl, že pro testování guide je lepší když to budeš dělat bez toho a ted jediné co ti předám je pyproject pro css který mi tedy přepiš pi pro knihovnu html - prakticky budou velmi totožné jen pár věcí se v nich změní - a ted yten potřebujeme pro spuštění testů:
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/pyproject.toml

A tedy nejprve se s tím vším nějak seznam tak abych věděl že to vše víš a máš vše potřebné k dispozici - s tím že kdyby jsi chtěl cokoliv doplnit - ať už nějaký soubor a nebo vysvětlení tak klidně napš :-)

A ted yzde je pak zip s kod ypro html knihovnu, s tím že testy tedy píšeme v zrcadlové struktuře vůči kodu do kořenové složky tests :-)
G:\!!!PYTHON\simplibs\LIBS\03-05__EXTRACTOR_HTML\simplibs-extractor-html\src\simplibs\extractor_html\extractor_html.zip

# Claude:

Ahoj, Sudipe, ať ti chutná :-) Nejdřív se podívám, co všechno mi dorazilo, a pak projdu guide a kód.

Ještě procházím zbytek guidu (nástroj `assert_exception_function` a šablony) a pak kód html knihovny.

Dočetl jsem guide i kód a teď ti k tomu píšu shrnutí.

Ahoj, Sudipe, mám všechno, co jsi poslal, a myslím, že se s tím dá pracovat. Jen jedna věc chybí (viz níže).

**Co mi dorazilo**
- Čtrnáct README (exception, rules, validate, types, action, markdown, path, file, style, cli, logger, extractor a oba doplňky).
- `tests_guide.zip` (devět souborů: hlavní guide, `assert_exception_function`, tři sekce, čtyři šablony).
- `extractor_html.zip` (120 souborů `.py` a `py.typed`).
- `pyproject.toml` z css.

Čemu v knihovně rozumím:
- Řetěz vrstev je `constants ← annotations ← file_rules ← logic ← actions ← presets ← profiles ← plugin`, takže v architektuře půjde vyplnit `LAYERS`.
- Je tu třináct profilů: čtyři Django, čtyři Jinja a pět HTML.
- Kroky jsou funkce `str → str` s `@validate_call`, a ke každé existuje `Action` přes `create_action`.
- Chybné stránky se hlásí přes `warnings.warn`, takže se bude testovat vrácený nezměněný text i varování.
- V celé knihovně je jediný raiser, `logic/_helpers/raise_block_result_invalid.py` (`ParamError`). Dostane vlastní test přes `assert_exception_function`, jak to guide říká.

**Co potřebuji doplnit**
Profily se podle guidu testují nástrojem `assert_profile`. Guide ale sám píše, že nástroj nemá README, a v README extractoru o něm také nic není. Nemám tedy jeho parametry a nechci je hádat.

Mohl bys mi poslat kód nástroje, nebo alespoň jeho podpis a docstring z `simplibs.extractor.testing`? Pak půjde všech třináct profilů otestovat tak, jak guide předpokládá.

**Poznámky k prostředí**
- V mém sandboxu není `pytest`, žádná `simplibs-*` knihovna ani síť, takže testy nespustím. Guide s tím počítá a ověření bude tvůj běh. Napíšu je tedy podle kódu a README a na konci řeknu, co jsem ověřit nemohl.
- Z `__init__.py` je vidět, že `html_clean_steps` a spol. importují `simplibs.extractor_css.presets` a `simplibs.extractor_javascript.presets`. V `pyproject.toml` pro html proto budou navíc závislosti `simplibs-extractor-css` a `simplibs-extractor-javascript`. Ostatní změny budou jen název, entry point `html = "simplibs.extractor_html:register_all"`, `source` pro coverage a package-data, popis a klíčová slova.
- Guide odkazuje na `README_GUIDE_WORKFLOW_1.md` (marker batche) a na `structure/templates/` (`tests.yml.tmpl`, `pyproject.toml.tmpl`), které v zipu nejsou. Marker `# >>> cesta` znám z tvého postupu, takže batche nic nebrání. `tests.yml` zatím nechám stranou, pokud ho nebudeš chtít v tomto kole.

**Nálezy z guidu**
Protože je tohle zároveň test guidu, zapisuji si, co mi při čtení zaskřípalo:
- `section_testing_recipes` v části „Verifying the tests“ mluví o „three Python versions“, kdežto `section_testing_setup` a `tests.yml` mají čtyři (3.11–3.14).
- Šablony `test_public_api`, `test_architecture` a `conftest` obsahují `TODO(simplibs)`, což se kříží s pravidlem „žádné TODO v kódu“. V mém výstupu je vyplním a odstraním.
- `assert_profile` je jediný nástroj bez README, a přitom ho extractorové doplňky potřebují nejvíc.

Až se ozveš ohledně `assert_profile`, navrhnu podle `TESTS_BRIEF.md.tmpl` vyplněný brief (druhy kódu po složkách, globální stav, dohoda o batchích) a ty ho potvrdíš nebo upravíš. Teprve potom začnu psát testy.

# Dotaz:

Super a díky moc :-)

A tedy zde je kod pro assert_profile.py a jeho pomocné asserty z knihovny extractoru:
src/simplibs/extractor/testing/asserts
src/simplibs/extractor/testing/asserts/__init__.py
src/simplibs/extractor/testing/asserts/assert_profile_identity.py
src/simplibs/extractor/testing/asserts/assert_profile_selection.py
src/simplibs/extractor/testing/asserts/assert_profile_steps.py
src/simplibs/extractor/testing/__init__.py
src/simplibs/extractor/testing/assert_profile.py

file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/src/simplibs/extractor/testing/assert_profile.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/src/simplibs/extractor/testing/asserts/assert_profile_steps.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/src/simplibs/extractor/testing/asserts/assert_profile_selection.py

A tedy zd eje pro jitotu i jeho readme:
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/docs/README_EXTRACTOR_TESTING.md
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/src/simplibs/extractor/testing/asserts/assert_profile_identity.py

S tím že je to tedy i dobrý kandidát na to pak pro to vytvořit doplňující readme nebo část do readme pro guide pro testy - tedy po testech bychm se mohli zaměřit ještě na tuto část a doplnit to tak aby to tam na příště bylo - tak nějak tak jsem to i z guide zamýšlel, že nejprve je vytvoříme a pak je budeme ladit a doplňovat podle potřeby - takže toto je rovnou první kandidát na tuto úpravu :-)

Co se týká prostředí a testování u tebe, tak to nemusíš nějak přehánět, protože stejně všechny testy si tu pak hned spustím, takže ti nahlásím všechno to co neprošlo a tedy upravit se to pak půjde podle výsledku testů - takže staší že budeš test psát podle nejlepšího přesvětšení a třeba sem do chatu mi ak i můžeš vypsat vše cu čeho si nejsi jistý a co by teoreticky mohlo spadnout tak bychom to měli i zaznamenané pro případ kdyby některý z testů neprošel :-)

Co se týká závlislostí - tak to jsi správně vydedukoval, a je to skutečně tak že html používá ty předchozí dvě knihovny a tedy je potřeba je do pyprojectu doplnit :-)

A ted yzde ti posílám aktuální README_GUIDE_WORKFLOW, ať to máš kompletní:
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\docs\collaboration\README_GUIDE_WORKFLOW.md

A tedy co se táýká ttěch prvotních poznámek ke guide takto je super a přesně to co i potřebujeme, a tedy klidně si to zaznamenávaj takto do chatu a na  konec si to vše pozbíráme a zamyslíme se i nad úpravami které by se v gude mohli na základě tohoto vlákna udělat :-)


S tím že by mě zajímalo co je protebe lešpí - zda vytvářet testy pod dávkách, kdy mi je budeš předávat jako textové soubory s adresou (před značkou # >>>) a ted yjá si je zde rozložím pomocí skriptu, a nebo bys je raději vytvořil všechny interně a pak mi je předal jako jeden zip - tak nějak mě je to jedno - obě cesty jsou pro mě stejné a nemám preferenci - takže by mě to zajmalo spíše z tvého phledu co ti přijde jako lepší cesta :-)

A tedy nejprve si toto ujasníme a tedy napiš, kdybys cpotřeboval ode mě cokoliv dalšího, a dopráce se tedy pustíme až si tovše odsouhlasíme :-)

# Claude:

Díky, `assert_profile` i jeho tři pomocné asserty mám a rozumím jim. Je to přesně ten nástroj, který pro třináct profilů potřebuji. Do dohody to tedy stačí.

**Batche, nebo zip?**
Z mého pohledu je lepší cesta batche s markery `# >>> cesta`, a to z několika důvodů:
- Každý batch si můžeš přečíst dřív, než ho rozložíš, kdežto obsah zipu bys objevoval až po rozbalení.
- Opravy po tvém běhu pak míří přesně: oprava je patch skript s konkrétním starým a novým textem. Guide tuto smyčku popisuje, zip by ji zbytečně rozbil.
- Batche se dají odsouhlasit po částech podle pořadí z workflow (konstanty, helpery, logika, definiční složky, nakonec public API a architektura). Chyba v jedné vrstvě se tak nenese dál.
- U batche mohu v sandboxu ověřit aspoň markery, duplicitní cesty a to, že každý soubor jde zkompilovat (`py_compile`). Testy samotné spustit nemohu, ale tohle se ověřit dá.

Navrhuji tedy batche s čísly v názvu (`html_tests_batch_01.txt` atd.). Rozložíš je svým skriptem a do každé odpovědi připíšu seznam souborů, pozorování a věci, u kterých si nejsem jistý.

**K pyprojectu**
Vezmu css verzi a upravím název, popis, klíčová slova, entry point `html = "simplibs.extractor_html:register_all"`, `source` a package-data. Přidám závislosti `simplibs-extractor-css` a `simplibs-extractor-javascript`. Minimální verze si nevymýšlím a u těch dvou i u `simplibs-extractor` (komentář `CHECK` o `by_suffix`) nechám tvoje čísla jako označené místo. HTML kód `by_suffix` skutečně používá.

**Poznámky k guidu (zatím)**
- Karta `assert_profile` v `section_testing_tools` říká „bez README“ a „unused so far“. README už existuje, takže karta po tomto vlákně dostane příklad z reálného testu, jak jsi navrhl.
- „Three Python versions“ v recipes proti čtyřem verzím v setupu a v `tests.yml`.
- `TODO(simplibs)` v šablonách proti pravidlu „žádné TODO v kódu“.
- Workflow odkazuje na `README_GUIDE_COLLABORATION.md` (dohoda o názvech, začátek vlákna), který nemám. Nic na něm nestojí, jen to zapisuji.

**Co si zatím pamatuji o nejistotách**
Zapisuji si je průběžně do chatu, jak jsi chtěl. První už je na světě: v testech profilů nevím, jak přesně `apply_steps` a `steps_for` zacházejí s `*` a s velikostí písmen v suffixech. Počítám s tím, jak to popisují `_DESIGN_NOTES` asertu, a případný pád poznačím.

K začátku mi nic dalšího nechybí. Další krok navrhuji jako vyplněný brief podle `TESTS_BRIEF.md.tmpl` (druhy kódu po složkách, globální stav, plán batchů). Ty ho potvrdíš nebo upravíš a pak teprve začnu psát. Je ti to takto vhod?

# Dotaz:

Super a parádní a tedy těším se :-)

A poprosím tedy zda se můžeš vrhnout do díla :-)

# Claude:

Beru to jako souhlas s plánem. Nejdřív projdu kód složku po složce, aby brief ukazoval skutečné druhy kódu, a pak ho pošlu k odsouhlasení.

Prošel jsem všechny složky kódu a níže je brief podle šablony. Je to zároveň plán batchů, takže psát začnu, až ho odsouhlasíš.

## Brief: testy `simplibs-extractor-html`

**Knihovna.** Import `simplibs.extractor_html`, verze 0.1.0, Python ≥ 3.11. Je to doplněk extractoru pro HTML a šablony Django a Jinja: pravidla pro soubory, kroky, které čistí zdroj nebo ho zkracují na přehled, a třináct profilů. Kód i README mám. Jde o **novou sadu** testů.

**Druhy kódu** (106 zdrojových souborů bez `__init__.py`):

| Složka | Soubory | Druh | Nástroj |
|---|---|---|---|
| `annotations` | 1 | alias `Literal` | plain |
| `constants` | 30 | konstanty, regexy, tabulky | plain (regexy s tabulkami `match` / `ne-match`) |
| `file_rules` | 9 | `Rule` složená z pravidel path | plain + reálné cesty (viz níže) |
| `logic/_helpers` | 28 | 7 tříd (`HtmlScan`, `Ranges`, …), skenery, hledače, 1 raiser | plain; raiser přes `assert_exception_function` |
| `logic` + `logic/templates` | 10 | veřejné kroky `str → str` s `@validate_call` | plain: tabulky, idempotence, poškozená stránka s varováním |
| `actions` | 8 | `Action` přes `create_action` | `assert_action` + „dá to, co funkce“ |
| `presets` | 4 | funkce, které skládají řetěz kroků | plain |
| `profiles` | 15 | 13 profilů + `steps_for_pages` a `steps_for_engine` | `assert_profile`; helpery plain |
| `plugin` | 1 | `register_all` | plain + snapshot registrů |

**Věci, které testy musí znát**
- **Globální stav:** `register_all` zapisuje do registru profilů a registru jazyků extractoru. Potřebuji tedy blok B z conftestu (snapshot registrů). Bloky A, C, D, E a F se nepoužijí, protože knihovna netiskne, nečte prostředí a nesahá na soubory ani platformu.
- **Závislosti při běhu:** `html_clean_steps` a spol. používají `JS_CLEAN` a `CSS_PLAIN_CLEAN`. Pro spuštění testů tedy musí být nainstalované oba doplňky.
- **Dokumentované zvláštnosti k zapsání do testů:** poškozená stránka se vrací beze změny a s varováním, `<!--` uvnitř `script`, `style` a `textarea` zůstává, podmíněné komentáře IE zůstávají, `script` s JSONem se nemění, krok vrátí-li ne-text, vznikne `ParamError`.
- **Vlákna, async, soubory na disku:** ne. Pravidla se ptají na relativní cesty (`Path`), které se na disku vůbec nemusí nacházet.

**Odchylky od guidu, které navrhuji**
- **Žádné summary testy složek.** Guide doporučuje jeden summary test pro složku definic, ale kontrola zrcadla v architektonické šabloně vyžaduje `test_<stem>.py` pro každý zdrojový soubor a nemá výjimku pro složky. Obě pravidla se kříží. Držím se zrcadla, takže každý soubor včetně konstant a profilů dostane vlastní test. U profilů to sedí přirozeně, protože jedno volání `assert_profile` je celý test.
- **Plán batchů** (pořadí podle workflow):

| Batch | Obsah |
|---|---|
| 01 | `pyproject.toml`, `conftest.py`, `annotations`, `constants` (31 souborů) |
| 02 | raiser (`assert_exception_function`) a `file_rules` |
| 03 | `_helpers` I: třídy, malé čisté funkce |
| 04 | `_helpers` II: skenery, hledače, stavitelé přehledů |
| 05 | `logic` pro stránky |
| 06 | `logic/templates` a `actions` |
| 07 | `presets`, `profiles`, `plugin` |
| 08 | `test_public_api.py`, `test_architecture.py` (s vyplněnými `LAYERS`) |

**Co zatím nevím a mohlo by spadnout**
- Jak přesně `apply_steps` rozlišuje `.htm`, `.xhtml` a `.j2`. Počítám s tím, co říkají design notes asertu.
- Jak `validate_call` zachází s `bool` u `max_depth: int_positive`. Dám `True` do odmítaných hodnot, jak to guide radí, a případný pád poznačím.
- Přesná podoba polí v třídách `_helpers`. Přečtu je při tvorbě batche 03 a nejistotu uvedu v odpovědi.

**Jedna věc od tebe.** Pro blok B conftestu potřebuji vědět, odkud se importuje registr profilů (`PROFILE_REGISTRY`?) a registr jazyků a jak se jmenuje. V README extractoru jsem cesty nenašel. Stačí mi dva řádky `from … import …`.

Až je pošleš a brief schválíš, napíšu batch 01.

# Dotaz:

Super a díky moc :-)

a tedy trochu jsi mě zaskočil s tímto posledním požadavkem:
Jedna věc od tebe. Pro blok B conftestu potřebuji vědět, odkud se importuje registr profilů (`PROFILE_REGISTRY`?) a registr jazyků a jak se jmenuje. V README extractoru jsem cesty nenašel. Stačí mi dva řádky `from … import …`.

Podíval jsem se do extractoru a všechny soubory leří uvnitř této složky:
src/simplibs/extractor/registry/_helpers
src/simplibs/extractor/registry/_helpers/__init__.py
src/simplibs/extractor/registry/_helpers/GENERIC_ALL.py
src/simplibs/extractor/registry/_helpers/LANGUAGE_REGISTRY.py
src/simplibs/extractor/registry/_helpers/PROFILE_REGISTRY.py
src/simplibs/extractor/registry/_helpers/RENDERER_REGISTRY.py

A tedy kdyby bylo třeba aby byli přítuné tak je mohu přístupnit ze složky extractor.testing
Ale nejprve tedy zhodnoť zda jsou třeba :-)

S tím že zde je jen pro ukázku osah confest z css knihovny, který je tedy velmi stručný:

```
import random

import pytest

PIECES = ["a", ".b", "{", "}", ";", ":", " ", "  ", "\n", "\n\n", "/*", "*/", "'", '"', "//", "@import 'x';", "@use 'y';", "url(", ")", "x"]


@pytest.fixture(scope="session")
def stylesheet_samples() -> list[str]:
    """300 short random stylesheet-like texts (seeded), many of them damaged on purpose: one set for every test that compares two ways of doing the same thing."""
    rng = random.Random(31)
    return ["".join(rng.choice(PIECES) for _ in range(rng.randint(0, 14))) for _ in range(300)]
```

A tedy díval jsem se do knihovny pro python a máš pravdu že tam ho používáme a taháme ho z té _helpers složky:

```
import pytest


@pytest.fixture(autouse=True)
def isolated_registries():
    """Give every test the registries of the extractor as they were at import, and put them back afterwards.

    `register_all` of an add-on writes into the registries of `simplibs-extractor`. Both are module-level
    dictionaries, so whatever one test registers would otherwise stay visible to every later test.
    """
    from simplibs.extractor.registry._helpers import PROFILE_REGISTRY, RENDERER_REGISTRY

    profiles = dict(PROFILE_REGISTRY)
    renderers = dict(RENDERER_REGISTRY)
    try:
        yield
    finally:
        PROFILE_REGISTRY.clear()
        PROFILE_REGISTRY.update(profiles)
        RENDERER_REGISTRY.clear()
        RENDERER_REGISTRY.update(renderers)
```

A tedy asi nyní to můžeš udělat obnodbně a jen mi pak k tomu ješt ězhodnoť zda je to něco co bych měl propagovat z složky testings, a nebo naopak takto je to naprosto v pohodě a netřeba s tím cokoliv dalšího dělat, protože se jedná o knihovny v rámci simplibs systému a nikde mimo ně tyto prvky nebudou třeba?

To jen abych věděl, zda to nějak upravit a nebo nechat tak jak to je :-)

A ted ytím bychom měli tento základ hotový a ted yklidně se asi můžeš i pustit do první várky :-)

# Claude:

Dobrý postřeh. Než napíšu batch 01, přečtu si celé konstanty, abych je v testech mohl zapsat ručně jako literály.

Batch 01 je v souboru `html_tests_batch_01.txt`.

**Nejdřív k registrům**
Z `testing` je propagovat nepotřebuješ a nechal bych je tak, jak jsou. Používá je jen `conftest.py` doplňků, tedy kód uvnitř simplibs, a import z `_helpers` je v tomhle místě v pořádku. Kdyby se registr přesunul, test selže hned na `ImportError`, takže se to nepozná pozdě. Jediný důvod, proč se to někdy může vyplatit, je opakování: stejných dvanáct řádků je teď ve čtyřech doplňcích. Pomocný context manager `registries_restored()` v `extractor.testing` by to sjednotil, ale znamená nový veřejný nástroj s testem a README. Doporučuji počkat, až přibude pátý doplněk.

V python conftestu je snapshot jen pro `PROFILE_REGISTRY` a `RENDERER_REGISTRY`. HTML `register_all` ale zapisuje i jazyky, takže jsem snapshotoval `PROFILE_REGISTRY` a `LANGUAGE_REGISTRY`. `RENDERER_REGISTRY` jsem vynechal, protože ho tento doplněk nemění. Možná stojí za pohled, jestli to neplatí i pro python a css, pokud tam jazyky registrují.

**Co batch obsahuje (33 souborů, 79 testových funkcí)**
- `pyproject.toml` (v kořeni knihovny). Je z css verze s názvem, popisem, klíčovými slovy, entry pointem a `source` pro html. Přidal jsem `simplibs-extractor-javascript`, `simplibs-extractor-css` a také `simplibs-exception`, protože `raise_block_result_invalid` importuje `ParamError` přímo. Verze u těchto tří a u `simplibs-extractor` (`by_suffix`) jsou označené `CHECK`, abys je doplnil.
- `tests/conftest.py` s bloky B (snapshot registrů) a F (`page_samples`: 300 seedovaných rozbitých stránek pro testy akcí). V briefu jsem blok F vyloučil, ale akce ho pro srovnání „dá to, co funkce“ potřebují.
- `tests/annotations/test_TemplateEngine.py`.
- `tests/constants/` se třiceti soubory, jeden na každou konstantu.

**Poznámky k testům**
- Hodnoty konstant jsou zapsané ručně. U regexů jsou tabulky hodnot, které se najdou, a které ne, včetně velikosti písmen, hranic slov a víceřádkových koncových značek.
- Rehearsal: konstanty a anotaci jsem spustil proti skutečnému kódu přes zástupný `pytest`. Prošlo všech 273 případů. Skutečný pytest nemám, takže se počty případů u parametrizovaných testů budou mírně lišit a coverage jsem neměřil. Ověřil jsem také, že markery jsou správné a že všechny soubory jdou zkompilovat.
- `conftest.py` jsem nespouštěl, protože potřebuje reálné registry extractoru.

**Nejistoty, které by mohly spadnout**
- `LANGUAGE_REGISTRY` předpokládám jako slovník, který jde `clear()` a `update()`. Pokud je to jiný typ, spadne fixture a s ním všechny testy. Pak stačí upravit blok B.
- `HTML_CONDITIONAL_PATTERN`: `"<!--[iffy]>"` jsem dal mezi neshody, protože `\b` za `if` nesedí. Je to odvozené z regexu, ne z použití v kódu.
- `pyproject.toml`: `simplibs-exception>=1.0.0` je odhad podle migrační poznámky v README exception.

**Pozorování pro guide**
- Šablony `conftest` a `test_public_api` obsahují `TODO(simplibs)`, takže je musím při kopírování čistit. Blok B v šabloně má obecné `REGISTRY_A, REGISTRY_B`, ale chybí jim poznámka, že se snapshotuje jen to, co knihovna skutečně mění.

**Příkaz ke spuštění**
Nejdřív rozlož batch svým skriptem a pak:

```
python -m pip install -e ".[dev]"
python -m pytest tests/constants tests/annotations
```

Pošli mi prosím řádek se shrnutím a text každého případného pádu. Pokud projde, napíšu batch 02 (raiser a `file_rules`), nebo ti k němu napřed pošlu seznam obsahu, jak jsme se domluvili.

# Dotaz:

Super a tedy zapoměl jsem na podstatnou část - a to že css ještě není vydaná - a ted ynemůžu nyní spustitjejí instalaci - pro ní teprve po tomto příjde testování uidu pro dokumentaci a až pak ji budu vydávat - něak mi to nedošlo že je zde potřeba jako závislot a to ani když jsi to psal, - tedy  vtu chvíli to že ještě není vydaná - ale to ničemu nevadí - budeme předpokládat tedy že všechny testy prošli a ty normálně generuj dál, s tím že vše co je nejisté zapisuj dochatu, a já pak až vydám css a doinstaluji i i zde, tak vše spustím a budeme řešit jen to co neprojde na základě těchto poznámek co si tu v chau pro takovéto případy předpřipravíš - a ted ytím se nemusíme zabívat tím že zatím není a jen si předpřipravit všechny testy než bude - tak nějak počítám, že se nm povede vyčeprat free kredit při psaní těchto testů  -a možní ne jen jednou ale víckrát - takže během té doby kdy budu čekat na obnovu kreditu zatím dotáhnu a vydám knihovnu css a tedy než dopíšeme všechny testy bude k dispozici takže pak vše spustíme a budeme ladit to co neprojde :-)

Takže klidně zatím pokračuj dál podle plánu a ber to tak že vše budeme spouštět až úplně na konec :-)

# Claude:

Narazil jsem na chybu v mém generátoru (špatně skládal řádky s cestami). Opravuji ho a pokračuji batchem 02.

Batch 02 je v souboru `html_tests_batch_02.txt`. Obsahuje 10 souborů a 20 testových funkcí, přičemž contract testy jsou parametrizované.

**Obsah**
- `tests/logic/_helpers/test_raise_block_result_invalid.py`: `assert_exception_function` pro `script` a `style` a šest špatných výsledků kroku (`None`, `int`, `bytes`, `list`, `float`, `bool`). Karta je připnutá celá: `exception_type`, `label`, `value`, `problem`, `expected` a `how_to_fix`.
- `tests/file_rules/atomic/` (5 souborů) a `tests/file_rules/html/` (4 soubory): každé pravidlo má jedno volání `assert_rule_contract` s cestami `Path` a špatnými typy (`None`, `5`, `b"x"`, `[]`). Vedle toho jsou malé testy pro zdokumentované zvláštnosti: `DOT_NAME` soudí jen jméno, `WRAPPED_HTML` potřebuje obojí (`.j2` i stopku na `.html`), `HTML_PLAIN_BASE` nebere Jinja, `HTML_STRICT_EXCLUDE` nevylučuje `tests/`, `templates/` ani `static/` a `HTML_BASE` bere částečné šablony (`_header.html`).

**Odchylky od guidu**
- Raiser žije v `logic/_helpers/`, ne v `_validations/`, jak guide předpokládá. Test jsem dal do zrcadlové cesty `tests/logic/_helpers/`.
- Raiser nenastavuje `error_name`, takže ho v kartě nepinuji. Z toho plyne, že testy `apply_to_html_blocks` (batch 05) budou moci u `ParamError` ověřit jen třídu, a ne `error_name` podle C4. Zapisuji to jako nález pro guide a pro knihovnu (volitelně `error_name` přidat).

**Co by mohlo spadnout**
- `assert_rule_contract`: nemám jeho README, parametry jsem vzal z karty v guidu (`rule=`, `valid_values`, `invalid_values`, `check_value`, `verbose`). Import `simplibs.rules.testing` je odvozený ze stromu v README rules. Pokud nástroj vyžaduje `expected_error_name`, chybějící hodnotu hlásí první.
- `check_value=False` jsem dal všem pravidlům, protože jde o kompozice, a neověřoval jsem, zda to u některého potřeba není.
- Špatné typy (`None`, `5`, `b"x"`, `[]`): předpokládám, že pravidla vrací `False`, a ne že vyhodí výjimku (tak se chová příklad `IsEmptyDir` v guidu).
- `__slots__`: kontrola proběhne a pravidla `And`, `Or` a `Not` ji nemusí splňovat. Případný pád poznačím do `check_slots`.
- `a/node_modules` (soubor stejného jména jako složka, ne nadřazená složka): předpokládám, že `AnyParentNameIs` ho nechytí. Je to v samostatném testu, aby nespadl contract.
- Velikost písmen: `PAGE.HTML` a `Index.Htm` mají projít kvůli výchozí hodnotě `ignore_case=True` z README path. Dal jsem je do samostatného testu. Názvy složek v testech jsou schválně malými písmeny, protože porovnání jmen závisí na platformě.
- Žádné str vstupy: pravidla testuji jen s `Path`, tak jak je dostanou profily.
- `IGNORE_VCS` jsem vzal podle docstringu `VCS_DIRS`: `.git`, `.svn`, `.hg` a `.bzr`. Pokud v seznamu chybí některá z nich (README říká „…“), spadne případ v `VCS_DIRS`.

Rehearsal: tyto soubory jsem jen zkompiloval (`py_compile`) a ověřil markery a duplicity. Nespouštěl jsem je, protože potřebují nainstalované `simplibs-rules`, `simplibs-path` a `simplibs-exception`.

Další na řadě je batch 03 (`_helpers` I: třídy a malé čisté funkce). Napřed si přečtu kód jejich tříd (`Ranges`, `HtmlScan`, `HtmlTag` a další), takže další zpráva může trvat déle.

# Dotaz:

Super a díky moc :-)

A tedy pokračuj s další dávkou :-)

# Claude:

Čtu zdrojáky pomocných tříd a malých funkcí, ze kterých batch 03 vychází.

Ověřuji, že všechny pomocné funkce a třídy exportuje `_helpers/__init__.py`, a skládám batch 03 do souboru.

Batch 03 je v souboru `html_tests_batch_03.txt`. Obsahuje 16 souborů a 65 testových funkcí, které se při spuštění rozvinou do stovek případů. Všechny leží v `tests/logic/_helpers/`.

**Co obsahuje**
- Šest tříd: `Ranges` (tabulka dotazů na hranice, sloučení vnořených a sousedních rozsahů, libovolné pořadí, žádný `__dict__`) a pět datových tříd (`HtmlTag`, `HtmlBlock`, `TemplateTag`, `HtmlScan`, `TemplateScan`). U každé jsou pořadí polí, konstrukce, neměnnost, rovnost s hashem, nerovnost při změně kteréhokoli pole a absence `__dict__`.
- Deset malých funkcí: `blank_spans`, `find_blanks_start`, `find_block_language`, `fit_removal_span`, `is_license_comment`, `line_of`, `replace_spans`, `skip_html_comment`, `skip_html_tag` a `warn_problems`. Vždy je tabulka vstupů s ručně spočtenými výsledky, včetně okrajů (`<!-->`, `<!--->`, nevyřešené uvozovky, `\r`, nezlomitelná mezera, nenalezený konec).

**Rehearsal**
Tuto dávku jsem spustil proti skutečnému kódu pomocných funkcí přes zástupný `pytest` s minimální náhradou `simplibs.text.Span`. Všech 218 případů prošlo. Při psaní jsem se dvakrát spletl v počítání offsetů (`fit_removal_span` a `skip_html_comment`) a rehearsal je zachytil, takže tyto hodnoty jsou ověřené proti kódu. Skutečný `pytest`, coverage a testy, které importují jiné knihovny, jsem nespouštěl.

**Co by mohlo spadnout**
- `warn_problems`: test „warning ukazuje na volajícího“ porovnává jen jméno souboru (`filename`) a závisí na `stacklevel=2`. Pokud ho pytest přepíše, spadne.
- `blank_spans`: `\r` se mění na mezeru a zůstává jen `\n`, což jsem pinoval jako důsledek zdokumentovaného „line breaks stay“. Dokumentace `\r` výslovně nezmiňuje.
- `fit_removal_span` s komentářem těsně před textem (`"a <!-- c -->b"`) nechává mezeru před komentářem. Je to odvozené z kódu a v design notes není tak přesně popsáno.

**Pozorování (v testech nepinováno)**
- `Ranges.touches(6, 6)`, prázdný úsek uvnitř rozsahu, vrací `True`, kdežto `touches(5, 5)` na hranici vrací `False`. Je to nedokumentované a v praxi pravděpodobně nikdy nenastane, proto jsem to nepinoval. Jestli má prázdný úsek vůbec něco „zasáhnout“, je rozhodnutí na tobě.
- `find_block_language` s neznámým druhem (`"svg"`) vyhodí `KeyError`. Kontrola je na straně volajícího a docstring ji neslibuje, tak jsem ji netestoval.
- `is_license_comment` rozlišuje velikost písmen (`@License` neprojde). Docstring o tom mlčí, a proto to není v testech.

**Poznámka pro guide**
Rehearsal přes zástupný `pytest` mi tentokrát našel dvě chyby, které bych jinak nechal na tvém běhu. Workflow ho popisuje jen jako „částečnou kontrolu“ a nabízí `trace` pro coverage. Doporučuji do guidu vložit hotový minimální zástupný `pytest` (parametrize, raises, warns) jako šablonu, protože ho teď znovu píšu.

Další na řadě je batch 04 (`_helpers` II: skenery, hledače, stavitelé přehledů), nejobsáhlejší část. Napřed se zeptám jen na to, co zjistím při čtení kódu.

# Dotaz:

Szuper a díky moc :-)

A ted ypoprosím pokračuj dál :-)

# Claude:

Čtu kód skenerů a hledačů a z něj odvozuji, co přesně mají testy ověřit.

Rehearsal prošel napoprvé, což mi přijde podezřele hladké. Ověřuji, že zástupný runner testy opravdu spouští a že selžou, když kód rozbiju.

Batch 04 je v souboru `html_tests_batch_04.txt`. Obsahuje 11 souborů a 137 testových funkcí, všechny v `tests/logic/_helpers/`.

**Obsah**
- `test_scan_html.py` (45 testů): komentáře a jejich mezery, podmíněné komentáře, komentář v atributu, ve `script`, `style`, `title`, `textarea` a v CDATA, bloky kódu s jazykem, `pre` a `textarea` jako chráněné rozsahy, tagy na požádání, všech šest druhů poškození s větami a čísly řádků, vrstva šablon (`>` v tagu šablony, mezery z původního textu, pořadí problémů). Navíc test z `page_samples`, že skener nikdy nepadá a všechny rozsahy leží v textu (pro `None`, `django` i `jinja`).
- `test_scan_templates.py` (17): komentáře, proměnné, tagy s argumenty a řízením mezer, rozdíl django × jinja u konstrukce přes řádek, bloky `verbatim`/`raw`/`comment`, blok druhého enginu jako obyčejné tagy, neuzavřené bloky jako problém, neuzavřená konstrukce jako text. Navíc z `page_samples`: `masked` má délku i řádky zdroje.
- `test_scan_checked.py`, `test_scan_templates_checked.py`, `test_find_comments.py`, `test_find_protected_spans.py`, `test_find_template_import_spans.py`: kontrola poškození s varováním, výběr komentářů podle `keep_conditional` a `keep_license`, chráněné rozsahy, importy django a jinja.
- `test_tidy_lines.py` (7): tabulka 21 případů včetně CRLF a okrajů, chráněné řádky, dlužný prázdný řádek před chráněným a idempotence z `page_samples`.
- `test_HtmlOutlineBuilder.py` (20), `test_build_html_outline.py` a `test_build_template_outline.py`: přehled stránky a šablony, implikovaná zakončení (`li`, `td`, `tr`), nadpis uvnitř nadpisu, osamocené koncové tagy, `max_depth`, limit 80 znaků, problémy s nespárovanými bloky.

**Rehearsal**
Všech 212 případů prošlo proti skutečnému kódu přes zástupný `pytest`. Ověřil jsem také, že runner nevyhodnocuje naslepo: když jsem do kódu schválně vložil tři chyby, testy zachytily 11 případů. Při tom mě na chvíli zmátla zastaralá bytecode cache, po jejím smazání je výsledek čistý.

**Co by mohlo spadnout při skutečném běhu**
- `pytest.warns(...)` jako `record`: používám iteraci, `len(record)` a `record[0].filename`. Můj zástupný `pytest` se může od skutečného lišit v detailech. Kdyby spadl jen `test_the_warning_points_to_the_caller...` z batche 03, dostaneš stejný druh chyby.
- `ids=FIELDS` u parametrizovaných testů dataclass: délky seznamů jsem kontroloval ručně a v zástupném runneru se `ids` neuplatní, takže tohle ověřit nešlo.
- `page_samples` je náhodný (seed 31). Pokud by některý vzorek odhalil chybu skeneru, dostaneš ve zprávě celý vzorek jako `sample`.

**Pozorování z čtení kódu** (v testech nepinováno)
- `tidy_lines`: řádek tvořený jen nezlomitelnou mezerou (`\u00a0`) se bere jako prázdný a zmizí, ale `\u00a0` na konci řádku s textem se neořezává (ořezává se jen mezera a tab). Je to nesoulad `str.strip()` a `rstrip(" \t")`. Nejspíš nevadí, ale rozhodnutí je na tobě.
- Prázdný `<textarea></textarea>` dává chráněný rozsah nulové délky, `(10, 10)`. Pinoval jsem to jako chování kódu, ale je to nedokumentované.
- `build_html_outline` s tagy z `scan_html` bez `collect_tags=True` tiše vrací prázdný řetězec. Docstring to vyžaduje, ale nijak to nehlídá. Netestováno.
- Značka `<script/>` se čte jako začátek surového textu, i když ji HTML specifikace takto nebere. Nemám důvod si myslet, že to nastává v reálných stránkách, takže jsem to nepinoval.

**Poznámky pro guide**
- Guide nemá recept na „skener, který nesmí nikdy selhat“. `page_samples` a testy z batche 04 jsou přirozený vzor: jeden test na každou vlastnost (délka, řádky, rozsahy v mezích) přes seedovaný vzorek rozbitých textů. Doporučuji ho přidat jako recept.
- Rehearsal s mutacemi (rozbít kód a ověřit, že testy selžou) se mi osvědčil víc než pouhé ověření, že testy procházejí. Stojí za zmínku ve workflow a spolu s návodem na zástupný `pytest`.

Další je batch 05 (`logic` pro stránky: šest veřejných kroků s `@validate_call`). Tam už pravděpodobně narazím na věci, které nejdou rehearsal-ovat bez `simplibs-validate`, takže u každé nejistoty napíšu, co z ní plyne.

# Dotaz:

Szuper a díky moc :-)

A tedy poprosím pokračuj dál :-)

# Claude:

Navazuji: testy batche 05 jsou vygenerované, teď je ověřím proti skutečnému kódu a pak batch složím.

Batch 05 je v souboru `html_tests_batch_05.txt`. Obsahuje 6 souborů a 49 testových funkcí, které se rozvinou do 114 případů. Všechny leží v `tests/logic/`: `test_strip_html_comments.py`, `test_html_comment_spans.py`, `test_cleanup_html_whitespace.py`, `test_compact_html.py`, `test_html_outline.py` a `test_apply_to_html_blocks.py`.

**Obsah**
- `strip_html_comments`: tabulka 16 případů (komentář s mezerou před sebou, přilepený, celý řádek, podmíněné komentáře, bannery a licence podle voleb, komentář uvnitř atributu, `script`, `style`, `textarea`, `title`), šablonový komentář, poškozená stránka s varováním a z `page_samples` jednotný výsledek při druhém běhu.
- `html_comment_spans`: spany s mezerou před komentářem, volby `keep_conditional` a `keep_license` ve všech kombinacích, poškozená stránka vrací `[]` a varování, spany jsou vždy v mezích textu.
- `cleanup_html_whitespace` a `compact_html`: tabulky včetně CRLF, `pre`, `textarea`, `script`, `style`, `verbatim` (django) a `raw` (jinja), poškozená stránka a druhý běh nic nemění (přes `page_samples` pro všechny tři varianty enginu).
- `html_outline`: příklad z docstringu, reálná stránka, `max_depth`, `>` uvnitř tagu šablony, `{{ i }}` v `id` a v nadpisu a vrácení celého textu u poškozené stránky.
- `apply_to_html_blocks`: příklad z docstringu, krok pro každý druh bloku, přesný obsah mezi značkami, data a prázdné bloky se kroku nenabízejí, `type="module"` je kód, atributy `style` a `onclick` se nemění, krok vrací původní text, vyhozená výjimka kroku se nechytá, výsledek kroku, který není text, dává `ParamError`, poškozená stránka nezavolá žádný krok.

**Rehearsal**
Všech 114 případů prošlo, ale pozor: v sandboxu nemám `simplibs-validate`, `simplibs-text` ani `simplibs-types`. `validate_call` jsem nahradil prázdným dekorátorem a `remove_spans` vlastním odhadem (řez rozsahů, řádek, který se řezem vyprázdní, zmizí i s koncem řádku). Testy jsem tedy proti skutečnému kódu kroků ověřil, ale ne proti skutečnému `remove_spans`. Mutace (rozbití `compact_html` a `apply_to_html_blocks`) zachytilo 10 případů, takže testy skutečně něco hlídají.

**Co by mohlo spadnout**
- `strip_html_comments`: celé jsou postavené na tom, co dělá `remove_spans`. Používám jen to, co říká docstring (řádek, na kterém byl jen komentář, zmizí). Pokud `remove_spans` nechává prázdný řádek nebo naopak odstraní i sousední konec řádku, spadne tabulka CASES, a ne logika kroku. Nejpravděpodobnější místo pádu celé dávky.
- `apply_to_html_blocks`, výjimka kroku: `validate_call` by ji neměl obalovat. Kdyby ano, spadne `test_a_step_that_raises_is_not_caught`.
- `ParamError` u výsledku kroku: kontroluji jen třídu, protože raiser nemá `error_name` (viz batch 02).
- Import `from simplibs.exception.exceptions import ParamError` je z README exception.
- `page_samples` pro `apply_to_html_blocks` volá kroky, které vracejí vstup beze změny, a očekává stejný text. Pokud skener u poškozeného vstupu varuje, filtr varování mám nastavený na `ignore`.

**Co v této dávce záměrně není**
Žádný test, že nesprávný typ vstupu (`5`, `None`, `b"abc"`) vyvolá `ValidationError`, ani že špatné volby (`engine="mako"`, `max_depth=0`, `script=5`) jsou odmítnuty. Podle guidu to patří do jedné tabulky všech veřejných funkcí (argument sweep). Spojím ji s kroky pro šablony v dalším batchi do `tests/integration/test_argument_sweep.py`. Složka `integration` je v architektonické šabloně mezi nezrcadlenými, takže test nezpůsobí stížnost „test bez zdroje“.

**Pozorování**
- `cleanup_html_whitespace` a `compact_html` jsem pro tebe nijak neporovnával s jednotlivými `COMPACT`/`CLEANUP_WHITESPACE` z `simplibs-text` (jejich README jsem nedostal). Pokud mají v profilech nahradit ty obecné kroky, rozdíl v chování na `pre` je právě to, kvůli čemu existují.
- Poškozená stránka je v `html_outline` vrácena celá, v `strip_html_comments` beze změn a v `html_comment_spans` jako `[]`. Je to konzistentní, jen se to jmenuje třemi způsoby. Pokud by ses rozhodoval, zda v README sjednotit slovník, tohle je podklad.

**Nález pro guide**
Sweep tabulka a `UNMIRRORED_FOLDERS = {"integration"}` v architektonické šabloně se potkávají tak, že sweep patří do `tests/integration/`. Recept o sweepu tohle umístění nezmiňuje a přitom se bez něj architektonický test pře.

Další je batch 06: kroky pro šablony (`logic/templates`, čtyři funkce), osm akcí v `actions/` a argument sweep.

# Dotaz:

Szuper a díky moc :-)

A tedy poprosím pokračuj dál :-)

# Claude:

Čtu zdroje kroků pro šablony a osm akcí, ze kterých batch 06 vychází.

Teď osm akcí.

Připravuji prostředí pro rehearsal batche 06. Zjistil jsem, že moje zjednodušená `logic/__init__.py` nepřeexportuje funkce šablon, a opravuji to.

Batch 06 je v souboru `html_tests_batch_06.txt`. Obsahuje 14 souborů a 86 testových funkcí, které se rozvinou do 232 případů.

**Obsah**
- `tests/logic/templates/` (4 soubory): `remove_template_imports`, `strip_template_comments`, `template_comment_spans` a `template_outline`. Ověřují rozdíl django × jinja (jednořádkový × víceřádkový `{# #}`, `comment` a `macro`, `load` × `import`/`from`), tagy uvnitř `comment`, `verbatim` a `raw`, poškozenou šablonu s varováním, párování bloků (varování `"1 block(s) … never closed"` a `"1 end tag(s) … no opening one"`), `max_depth` a druhý běh přes `page_samples`.
- `tests/actions/` (8 souborů, jeden na akci): `assert_action` jako jedno volání `test_<action>_contract`, pak „dá to, co funkce“ na 300 vzorcích, opakované použití instance, předání voleb funkci a odmítnutí špatné volby při stavbě akce. U akcí s povinným `engine` je navíc test, že chybějící `engine` je `TypeError` (podle design notes).
- `tests/integration/test_argument_sweep.py`: jedna tabulka všech deseti veřejných funkcí, každá odmítá `5`, `None`, `b"abc"`, `["a"]`, `1.5` jako text (`ValidationError`). Druhá tabulka `BAD_OPTIONS` má 24 špatných voleb (engine, `keep_*`, `max_depth` nula, záporná a text, `script=5`) a třetí test říká, že `engine` u šablonových funkcí je jen keyword.
- `tests/integration/test_actions_chain.py`: řetězení přes `>>` (dvě akce, tři akce pro šablonu, akce i řetěz jako krok pro `ApplyToHtmlBlocks`).

**Rehearsal**
Všech 232 případů prošlo. Tentokrát mám v sandboxu lepší náhrady: zástupný `validate_call` kontroluje anotace (`str`, `bool`, `Literal`, unie s `None`, `Callable`, `int_positive`), zástupný `create_action` kontroluje volby při stavbě akce a zástupný `assert_action` skutečně porovnává výstupy a odmítnutí. Díky tomu se rehearsal týká i tabulek odmítnutí. Mutace (rozbití `remove_template_imports` a `template_outline`) zachytila 10 případů.

**Co skutečně neověřím a může spadnout**
- Skutečný `assert_action`: pouze předpokládám parametry z karty v guidu (`expected_input_type`, `expected_output_type`, `deep_check` ponechán na výchozí hodnotě). Konstruktorovou kontrolu (`action_class`, `invalid_init_params`) jsem nepoužil, protože neznám formát `invalid_init_params`. Konstruktorové odmítnutí jsem otestoval běžnými testy.
- Skutečný `validate_call`: tvůj skutečný `ValidationError` může zachytávat jiné hodnoty než moje zástupná kontrola. Nejistá jsou zejména tato odmítnutí: `script=5` a `style="upper"` (kontrola `Callable`), `max_depth="a"`, `keep_license="yes"` a `engine=None` u šablonových funkcí.
- `TypeError` u chybějícího keywordu `engine`: u funkcí (`validate_call`) i u akcí (`create_action`) předpokládám `TypeError`. Pokud knihovny vrací `ValidationError` nebo `ParamError`, spadnou testy `test_the_engine_must_be_given` a `test_the_engine_of_a_template_function_is_a_keyword`. Podle design notes u `StripTemplateComments` je to `TypeError`, ale u funkcí jen domněnka z guidu.
- `>>` na akcích: pořadí zleva doprava jsem převzal z README actions. Pokud je chování jiné, spadnou tři testy v `test_actions_chain.py`.
- Stejné riziko jako v batchi 05: `remove_spans` ze `simplibs-text` (řádek, který se vyprázdní, má zmizet). Týká se `remove_template_imports`, `strip_template_comments` a obou akcí s tabulkami.
- `test_a_whole_chain_is_a_step_for_apply_to_html_blocks` očekává, že `CompactHtml() >> StripHtmlComments()` je pro `Callable[[str], str]` použitelný krok. Pokud validace `Callable` řetěz odmítne, spadne.

**Pozorování**
- `logic/__init__.py` exportuje i funkce z `logic/templates`, takže existují dvě cesty importu. Testy používám z `logic.templates` kvůli zrcadlu, ale akce a profily importují z `..logic`. Vhodné rozhodnout, která z cest je „ta správná“ v README.
- Sweep ukazuje: tři funkce nejsou chráněné stejně. `html_comment_spans` a `template_comment_spans` vracejí seznamy, takže jejich špatný text je jediná cesta, jak je zlomit. Nic špatně, jen jsem to měl v tabulce zachovat.
- Funkce `template_outline` při nesouladu bloků vrací původní text (jako `html_outline` u poškozené stránky), ale varování se liší: `warn_problems` přímo, ne přes `scan_templates_checked`. Pro čtenáře to vypadá stejně.

**Nález pro guide**
Recept „argument sweep“ neříká, kam ho dát, a architektonická šablona má `UNMIRRORED_FOLDERS = {"integration"}`. Zde to funguje díky složce `tests/integration/`. Doporučuji to do receptu doplnit jednou větou. Totéž pro řetězení akcí (`>>`): guide pro akce nemá recept a chain test do `integration/` přirozeně patří.

Další je batch 07: `presets` (4), `profiles` (13 profilů a 2 pomocné funkce `steps_for_*`) a `plugin/register_all`. Tam budu poprvé používat `assert_profile`, takže tam bude nejvíc nejistoty.

# Dotaz:

Szuper a díky moc :-)

A tedy poprosím pokračuj dál :-)

# Claude:

Opravuji chybu v mém generátoru (převod uvozovek rozbil texty s apostrofy v profilových tabulkách) a pokračuji batchem 07.

Batch 07 je v souboru `html_tests_batch_07.txt`. Obsahuje 21 souborů a 61 testových funkcí.

**Obsah**
- `tests/profiles/` (17 souborů): dvanáct souborů s profily (`DJANGO_*`, `JINJA_*`, `HTML_CODE_*`, `HTML_OUTLINE`, `HTML_SRC_CLEAN`) má vždy jedno volání `assert_profile`. Obsahuje klíč, jméno výstupu, přesný popis, výběr souborů (`included`, `excluded`), tabulku kroků pro každou příponu s `cover_all_suffixes=True` a seznam přípon bez kroku. Samostatně je `HTML_DATA_ALL` (bez kroků), `HTML_PROFILES` (pořadí a unikátnost klíčů) a `steps_for_engine` a `steps_for_pages` (pomocné funkce, které `profiles/__init__` nevystavuje).
- `tests/presets/` (4 soubory): ruční příklady (pro `None`, django i jinja), kód uvnitř stránky (`JS_CLEAN` podle dokumentovaného příkladu z README, `/* c */` v `style`), šablonový komentář uvnitř `script` je pryč dřív než JavaScript krok a „dá to, co ruční složení“ přes `page_samples`.
- `tests/plugin/test_register_all.py`: návratová hodnota (13 klíčů v pořadí listingu), profily v registru, jazyky pro 6 přípon, dvojí volání, `replace_existing=False` (`ParamError` kvůli jazykům a `StateError` po odstranění jazyků z registru), keyword-only a špatný typ volby, entry point `html`.

**Rehearsal**
Z 91 případů prošlo 90. Jediný, který neprošel, je test entry pointu, protože v sandboxu není balíček nainstalovaný. U tebe musí projít po `pip install -e ".[dev]"`. Nemám skutečný `simplibs-extractor`, `simplibs-extractor-css` ani `simplibs-extractor-javascript`: použil jsem zástupné `Profile`, `by_suffix`, registry, `assert_profile` a jednoduché náhrady `JS_*` a `CSS_*`. Rehearsal tedy ověřil tabulky kroků (co profil dělá s textem) a ruční složení presetů, ne vlastní výběr souborů (`included`, `excluded`), protože pravidla nejdou bez `simplibs-path` a `simplibs-rules` sestavit. Mutace v `html_no_imports_steps` a `steps_for_engine` zachytily 11 případů.

**Co by mohlo spadnout**
- **Výběr souborů v `assert_profile`**: jeho součástí je celé `HTML_PLAIN_BASE`, `HTML_BASE` a `HTML_STRICT_EXCLUDE`. Seznamy cest vycházejí z testů pravidel v batchi 02, takže případný pád bude shodný s tamním.
- **`.cache/x.html` ve skupině „open“**: je mezi `included`, protože `HTML_BASE` soudí jen jméno souboru. Pokud by se tohle chování změnilo (jak jsem pozoroval u `DOT_NAME`), spadne tady.
- **`JS_CLEAN`, `JS_NO_IMPORTS`, `CSS_PLAIN_CLEAN`, `CSS_PLAIN_NO_IMPORTS`**: skutečný výstup znám jen z README pro `JS_CLEAN` (dokumentovaný příklad). U ostatních testuji jen to, že komentáře a importy zmizí a že zbytek kódu zůstane. Skutečné CSS README nemám. Pokud `CSS_PLAIN_CLEAN` například sloučí mezery, spadne `test_the_code_inside_the_page_is_cleaned_by_the_steps_of_the_css_add_on` jen na druhém `assert`.
- **`LANGUAGE_REGISTRY`**: v test_register_all předpokládám slovník `přípona → jazyk`. Pokud je to jiná struktura, spadnou čtyři testy jazyků a pád poukáže právě na to.
- **`StateError` a `ParamError`**: pořadí podle kódu je nejdřív jazyky a pak profily, a proto druhé volání bez nahrazování selže na `ParamError`. Test pro `StateError` odstraňuje přípony z `LANGUAGE_REGISTRY`, takže spadne, pokud jde o slovník, který se takto upravit nedá.
- **`steps_for_engine` a `steps_for_pages`**: testuji, že všechny přípony sdílejí jeden objekt (`id`). Pokud `by_suffix` kroky obaluje (kopíruje), spadnou `test_every_suffix_gets_the_very_same_step` a `test_the_suffixes_of_one_kind_share_their_step`.
- **`test_a_page_that_looks_damaged_...` v presetech**: každý krok řetězu varuje samostatně, takže varování je více než jedno. Používám jen `pytest.warns(UserWarning)` bez počtu.

**Pozorování**
- `html/django-*` profily berou jen `.html`, `.htm`, `.xhtml`, ale `steps_for_engine("django")` taky. Naopak `jinja-*` berou všech sedm přípon. Konzistentní, jen stojí za zmínku v README profilů.
- V `HTML_DATA_ALL` je „Every relevant page, as it is“ i soubor z `node_modules` a `dist` (podle design notes záměrně). Test to pinuje jako zdokumentované (`included`).
- Žádný profil nemá `expected_format`, protože ho nenastavují. Pokud má mít výstup jiný formát než výchozí, doplnil bych ho.

**Nález pro guide**
`assert_profile` není popsán v katalogu nástrojů (jak jsme se už dohodli). Z této práce vyplývá, co by karta měla obsahovat: `unchanged_suffixes` a `cover_all_suffixes` jsou užitečné jen u profilů, které mají mapování `by_suffix`. U profilů bez kroků (jako `HTML_DATA_ALL`) dává smysl pouze `unchanged_suffixes`. Také bych do receptu přidal tip: texty pro `step_cases` si profily nemusí vymýšlet samy, stačí skupiny podle enginu (django, jinja, plain, family) a jejich průnik s příponami.

Poslední je batch 08: `test_public_api.py` a `test_architecture.py` s vyplněnými `LAYERS`. Po něm už máš celou sadu a můžeme sestavit poznámky pro guide.

# Dotaz:

Super a díky moc :-)
A tedy opět se nám úspěšně povedlo vyčerpat free kredit který už je zase obnovený - takže můžeme pokračovat těmi poslendími testy :-)

a tedy potom mi napiš co dál zda k testům ještě něco a nebo se v dalším kroku pak už pustíme do podnětů pro guide které jsem nazbírali v tomto vláknu :-)

# Claude:

Batch 08 je v souboru `html_tests_batch_08.txt`. Obsahuje 2 soubory: `tests/test_public_api.py` a `tests/test_architecture.py`.

**Obsah**
- `test_architecture.py`: šablona s vyplněnými `LAYERS`:
  `constants → annotations → file_rules → logic → actions → presets → profiles → plugin`.
  Pořadí jsem neopsal jen z design notes, ale ověřil jsem ho podle skutečného grafu importů mezi složkami: žádná složka neimportuje ze složky napravo od sebe. Zbytek šablony zůstal beze změny: `UNMIRRORED_FOLDERS = {"integration"}`, pojmenování souborů, design notes na konci každého souboru a zrcadlová struktura v obou směrech.
- `test_public_api.py`: šablona vyplněná dvanácti veřejnými jmény (`TemplateEngine`, deset kroků, `register_all`), osmi podbalíčky (`actions`, `annotations`, `constants`, `file_rules`, `logic`, `plugin`, `presets`, `profiles`) a jedenácti funkcemi v `CALLABLES`. K šabloně jsem přidal tři věci, které guide jako doplněk doporučuje: seznam jmen, která v kořeni být nesmějí (akce, presety, profily, pravidla pro soubory a konstanty), identitu kořenových jmen se sub-balíčkem (`package.strip_html_comments is logic.strip_html_comments`) a kontrolu, že každé veřejné jméno má původ.

**Rehearsal**
- Architekturu jsem spustil proti **skutečnému** zdrojovému stromu a proti sloučeným testům všech osmi batchů. Prošlo všech 6 testů a mutace (smazaný testovací soubor a osiřelý testovací soubor) selhala přesně v testech, ve kterých má.
- `test_public_api.py` prošel všemi 65 případy proti rehearsal balíčku, který používá skutečný kořen `__init__.py`, ale zástupné `file_rules` a zástupné externí knihovny.
- Sestavil jsem zrcadlo ručně: **107 zdrojových souborů má 107 testovacích souborů**, nic nechybí a nic nepřebývá. Dohromady vychází 111 souborů `test_*.py` (107 zrcadlených, 2 pro kořen a 2 v `integration/`).

**Co by mohlo spadnout**
- `SUBPACKAGES` vychází z toho, co se při importu kořene transitivně naimportuje. Pokud kořen v tvé verzi importuje něco navíc, `test_nothing_else_is_public` hlásí název sub-balíčku (stačí ho doplnit).
- `test_the_package_is_marked_as_typed` potřebuje `py.typed` ve zdrojích. V zipu byl, takže by měl projít.
- Kdyby kořen měl `__main__.py` nebo další soubory, architektura by spadla na pojmenování nebo na design notes. V zipu žádný není.

**Celé testy: celkem**
Osm batchů, 163 testovacích souborů? Přesněji: 111 souborů `test_*.py`, `conftest.py` a `pyproject.toml`. Testových funkcí je asi 700, které se po parametrizaci rozvinou do několika tisíc případů. Pořadí spuštění, které doporučuji:

```
python -m pip install -e ".[dev]"
python -m pytest tests/constants tests/annotations tests/file_rules
python -m pytest tests/logic
python -m pytest tests/actions tests/presets tests/profiles tests/plugin tests/integration
python -m pytest tests/test_public_api.py tests/test_architecture.py
python -m pytest --cov
```

Je dobré začít odspodu: pád v nižší vrstvě obvykle vysvětlí pády v těch výše. Až css doinstaluješ, pošli mi prosím řádek se shrnutím, coverage tabulku (sloupec `Missing`) a plný text každého pádu.

**Co mám připravené jako nejpravděpodobnější místa pádu** (seřazeno podle toho, jak moc na tom závisí):
1. `remove_spans` (`simplibs-text`): řádek, který se řezem vyprázdní, zmizí. Týká se batche 05 a 06 a profilů v batchi 07.
2. `assert_rule_contract` a jeho parametry (batch 02): `check_value`, `check_slots`, typy chybných hodnot.
3. `assert_action` a `create_action` (batch 06): chybějící `engine`, odmítnutí špatné volby, `>>`.
4. `validate_call` (batch 05 a 06): které chybné hodnoty odmítne a jakou výjimkou.
5. `LANGUAGE_REGISTRY` a `by_suffix` (batch 07): struktura registru a to, zda `by_suffix` kroky nekopíruje.
6. `JS_*` a `CSS_*` presety z doplňků (batch 07): přesné výstupy kromě dokumentovaného příkladu.

K testům už nic dalšího nepotřebuji. Pokud chceš, další krok jsou **podněty pro guide**. Mám je zapsané průběžně, a jakmile mi řekneš, projdu je od začátku do konce a seřadím je podle dopadu, aby je šlo upravit po jedné věci.

# Dotaz:

Super a díky moc :-)

A tedy stále ještě čekám na upoud css knihovny tak abych mohli zde spouště testy - což ale už by mělo být každou chvíli - a ted yzatím tn čas můžeme využít právě k tomu že projdi celé toto vlákno a pozbírej všechny pdoněty pro guide a nějak je sesumíruj a ke všemu napiš i to co by se pro to mohlo hoodit zda soubory assertů, nebo dokumentaca a zda i příklady, třeba z těchto testů - a ted yuděláme si takový handoust pro vlákno kdy budu všechny tyto podněty řešit :-)

# Claude:

Tady je handoff pro vlákno, ve kterém budeš guide upravovat. Je psaný tak, aby šel předat samostatně. Všechno, co závisí na výsledku běhu testů, jsem označil **[po běhu]**.

# Handoff: podněty pro guide z vlákna „testy pro simplibs-extractor-html“

## Kontext
- Nový thread jen s guidem (`tests_guide.zip`), kódem html knihovny, README tří doplňků a pyprojectem z css.
- Výsledek: 8 batchů, 111 testovacích souborů v zrcadlové struktuře, `conftest.py` a `pyproject.toml`. Testy jsem ve vlákně nespustil jako celek (čeká na vydání css), ověřil jsem je zástupným `pytest` proti skutečnému kódu a mutacemi, viz bod B1.
- Guide dostačoval na celou sadu. Níže je jen to, co chybělo, bylo v rozporu nebo se osvědčilo.

## A. Rozpory a chyby v guidu (opravit)

| # | Kde | Co |
|---|---|---|
| A1 | `section_testing_recipes` × `section_testing_setup` / `tests.yml` | „three Python versions“ proti čtyřem (3.11–3.14). |
| A2 | šablony `conftest`, `test_public_api`, `test_architecture` | `TODO(simplibs)` odporuje pravidlu „žádné TODO v kódu“. Navrhuji komentář s výslovným „fill in“ a generátor, který nevyplněné místo shodí (prázdný `EXPECTED` už teď shodí test). |
| A3 | recept „summary test složky definic“ × architektonická šablona | Architektura vyžaduje `test_<stem>.py` pro každý zdrojový soubor a výjimku pro summary složky nemá. Obě pravidla se kříží. V html jsem zvolil zrcadlo (jeden test na soubor, i u konstant a profilů). Je třeba rozhodnout: buď `SUMMARY_FOLDERS` v šabloně, nebo recept zrušit. |
| A4 | kdekoli se píše `_validations/` | Skutečná knihovna má raiser v `logic/_helpers/` (`raise_block_result_invalid`). Guide nesmí předpokládat jméno složky, ať říká „raiser kdekoli, test v zrcadlové cestě“. |
| A5 | C4 „kód, který volá raiser, kontroluje `error_name`“ | Raiser, který `error_name` nenastavuje (`ParamError`), to nedovolí. Guide neříká, co v tom případě. Doporučení: v knihovně `error_name` doplnit, nebo v testech připnout jen třídu a štítek. |
| A6 | šablona `test_public_api` | Říká, že identitu „kořenové jméno je objekt sub-balíčku“ ověřují testy sub-balíčku. `__init__.py` ale zrcadlový test nemá, takže ji nikdo nekontroluje. V html je v `test_public_api.py`. |
| A7 | workflow, „Starting a library“ | Odkazuje na `README_GUIDE_COLLABORATION.md`, `create_files.py.tmpl`, `patch.py.tmpl`, `tests.yml.tmpl`, které v zipu s testy nejsou. Zip by měl obsahovat i `README_GUIDE_WORKFLOW.md` (poslal jsi ho zvlášť). |
| A8 | blok B v šabloně `conftest` | Obecné `REGISTRY_A, REGISTRY_B`. Chybí věta „snapshotuje se jen to, co knihovna skutečně mění“ a příklad: html mění `PROFILE_REGISTRY` a `LANGUAGE_REGISTRY`, python conftest snapshotuje `PROFILE_REGISTRY` a `RENDERER_REGISTRY`. Stojí za kontrolu, zda python a css nemají mezeru. |
| A9 | brief, bloky conftestu | Blok F (seedovaný vzorek textů) je v briefu označen jako volitelný. U knihoven „textový krok → akce“ je potřeba skoro vždy. |

## B. Chybějící recepty (nové části)

**B1. Rehearsal místo „částečné kontroly“** (dnes jedna věta ve workflow, v praxi nejužitečnější část)
- Zástupný `pytest` (`parametrize`, `raises(match)`, `warns`, `skipif`, fixtures `page_samples`, `subtests`), zástupné `validate_call` s kontrolou anotací, zástupné `create_action`, `assert_action`, `Profile`, registry.
- Mutace: rozbít kód (`sed`) a ověřit, že testy selžou. U mě to zachytilo chyby ve vlastních očekávaných hodnotách (špatně spočítané offsety) a chyby v testech.
- Past: zastaralá bytecode cache dává falešné selhání po obnově souboru. Spouštět s `python -B` a mazat `__pycache__`.
- Doporučení: dát do guidu hotovou složku `tools/rehearsal/` (shim `pytest`, runner, ukázkový `validate_call`) a odstavec „co rehearsal dokazuje a co ne“.

**B2. Recepty podle druhu kódu, které guide nemá**
- **Skener, který nesmí selhat:** test nad seedovaným vzorkem poškozených textů (`page_samples`): nikdy nevyhodí výjimku, rozsahy leží v textu, maskovaný text má stejnou délku a stejné řádky. Vzor: `test_scan_html.py`, `test_scan_templates.py`.
- **Krok `str → str` s poškozeným vstupem:** vrací původní text + jedno varování; zdravá stránka nesmí varovat (`warnings.simplefilter("error")`); druhý běh nic nemění (idempotence). Vzor: `test_strip_html_comments.py`, `test_cleanup_html_whitespace.py`.
- **Tabulky s ofsety:** pomocník `span(text, part)` pro očekávané rozsahy (hrozí překlepy v počítání). Vzor: `test_scan_html.py`, `test_find_template_import_spans.py`.
- **Datová třída:** pořadí polí, konstrukce, neměnnost, rovnost a hash, „liší se v kterékoli hodnotě“ přes parametrizované `changes`, žádný `__dict__`. Vzor: `test_HtmlScan.py`.
- **Regex konstanty:** tabulky „najde / nenajde“ + příznak `IGNORECASE`; slovníky regexů podle enginu (`test_HTML_TEMPLATE_BLOCKS.py`).
- **Akce (`create_action`):** `assert_action` jako jedno volání + „dá to, co funkce“ na vzorku + opakované použití + volby dojdou k funkci + odmítnutí špatné volby při stavbě + povinná volba chybí → `TypeError`. Vzor: `tests/actions/test_*.py`.
- **Řetězení akcí (`>>`) a argument sweep:** patří do `tests/integration/` (přijímá je `UNMIRRORED_FOLDERS`). Vzor: `test_actions_chain.py`, `test_argument_sweep.py` (tabulky `FUNCTIONS`, `BAD_OPTIONS`).
- **Preset (builder funkce):** ruční příklady + „dá to, co ruční složení“ + kód uvnitř stránky přes presety doplňků. Vzor: `test_html_clean_steps.py`.
- **Profil:** data po skupinách podle enginu a výběru (django, jinja, plain, family; included/excluded skupiny), `cover_all_suffixes=True`. Vzor: `test_DJANGO_CLEAN.py`, `test_HTML_DATA_ALL.py`, `test_HTML_PROFILES.py`.
- **Plugin (`register_all`):** návratová hodnota, identita v registru, jazyky, opakované volání, sémantika `replace_existing` (jazyky se registrují před profily), entry point (vyžaduje editable instalaci). Vzor: `test_register_all.py`.
- **Soubor pravidla (`Rule`):** `assert_rule_contract` s `Path`, chybnými typy a zvlášť pojmenovanými testy pro zdokumentované zvláštnosti. Vzor: `tests/file_rules/`.

**B3. Pozorování jako formální součást odpovědi**
Workflow už to má (bod 3 „Observations“). Zkušenost z tohoto vlákna: seznam „co jsem z kódu vyčetl a nepinoval“ je nejužitečnější část odpovědi, když test spadne. Doporučuji jednotný štítek pro dvě skupiny: *pinováno (zdokumentováno)* a *nepinováno (nezdokumentováno)*. Příklady nepinovaných: `Ranges.touches` na prázdném úseku, `find_block_language` s neznámým druhem (`KeyError`), `is_license_comment` a velikost písmen, `tidy_lines` a nezlomitelná mezera, `<script/>`.

## C. Katalog nástrojů (doplnit nebo ověřit)

| Nástroj | Co chybí | Zdroj |
|---|---|---|
| `assert_profile` | karta v katalogu je „bez README“. README už existuje: `README_EXTRACTOR_TESTING.md`; tři čepele (identity, selection, steps), `cover_all_suffixes`, `unchanged_suffixes`, import `simplibs.extractor.testing` | soubory z `src/simplibs/extractor/testing/` |
| `assert_rule_contract` | s `Path` a kompozicemi pravidel: `check_value=False`, očekávaná jména chyb nebyla k dispozici **[po běhu]** | `tests/file_rules/` |
| `assert_action` | konstruktorová kontrola (`action_class`, `invalid_init_params`): formát jsem neznal, vynechal jsem ji | `tests/actions/` |
| `assert_exception_function` | použit pro raiser bez `error_name` | `test_raise_block_result_invalid.py` |

## D. Procesní poznámky z vlákna
- Pořadí buildu ve workflow (tabulka batchů) předpokládá `_validations/`. Pro složky, které jsou vrstvy, je přirozené pořadí batchů **pořadí `LAYERS`** (zde constants → annotations → file_rules → logic → actions → presets → profiles → plugin). Doporučuji to napsat jako pravidlo.
- Brief šlo vyplnit z kódu sám a jen ho odsouhlasit. Doporučení: v šabloně briefu to dovolit výslovně (tabulka druhů kódu se vyplní z kódu).
- Rozsah: 8 batchů vyčerpal kredit třikrát, každý batch dokončený zvlášť se ukázal jako bezpečná jednotka. Pokud vlákno pokračuje po obnově kreditu, nic se neztratilo. Stojí za větu v guidu: „batch dokončit v celku, a až potom se ptát“.
- Dlouhé čtení bez textové zprávy působí, jako by vlákno stálo. Guide může asistentovi uložit napsat jednu větu, co dělá, před každou delší sérií čtení.

## E. Co zbývá ověřit až po běhu **[po běhu]**
Seřazeno podle toho, kolik toho na tom stojí:
1. `remove_spans` ze `simplibs-text` (batche 05, 06, 07).
2. `assert_rule_contract`: `check_value`, `check_slots`, špatné typy (batch 02).
3. `assert_action` a `create_action`: povinná volba → `TypeError`, odmítnutí špatné volby při stavbě, `>>` (batch 06).
4. `validate_call`: výjimka u keyword-only parametru (`TypeError` nebo `ValidationError`) a co přesně odmítne (`Callable`, `bool`, `int_positive`).
5. `LANGUAGE_REGISTRY` (slovník přípona → jazyk?) a `by_suffix` (nekopíruje kroky?).
6. Přesné výstupy `JS_*` a `CSS_*` presetů doplňků mimo dokumentovaný příklad.

Podle toho, co spadne, budou některé body výše (hlavně C a E) jednoznačné. Doporučuji handoff zpracovat teprve s výsledkem běhu: části A, B a D platí už teď.

## F. Materiály, které se k tomu hodí

Pro **vlákno s guidem**:
- aktuální `tests_guide.zip` + `README_GUIDE_WORKFLOW.md` (+ chybějící `README_GUIDE_COLLABORATION.md` a šablony skriptů),
- `README_EXTRACTOR_TESTING.md` a čtyři soubory `assert_profile*`,
- tento handoff,
- výsledek běhu testů (souhrn + `Missing` + plné texty pádů).

**Ukázky z testů, které stojí za zařazení** (doporučuji krátké úryvky do složky `examples/` v guidu, ne celé soubory; max. kolem 40 řádků na ukázku):

| Ukázka | Soubor | Ilustruje |
|---|---|---|
| tabulka regexu podle enginu | `test_HTML_TEMPLATE_BLOCKS.py` | regex konstanty |
| datová třída | `test_HtmlScan.py` | datová třída |
| skener, který nesmí selhat | `test_scan_html.py` (začátek + poslední test) | B2 skener |
| krok s poškozeným vstupem | `test_strip_html_comments.py` | B2 krok |
| akce | `test_StripHtmlComments.py` | B2 akce |
| preset | `test_html_clean_steps.py` | B2 preset |
| profil | `test_DJANGO_CLEAN.py`, `test_HTML_DATA_ALL.py` | B2 profil |
| plugin | `test_register_all.py` | B2 plugin |
| sweep a řetězení | `test_argument_sweep.py`, `test_actions_chain.py` | B2 integration |
| vyplněné šablony | `test_architecture.py`, `test_public_api.py` | A2, A6 |

A **rehearsal kit** (shim `pytest`, runner a shimy), který jsem při práci sestavil a mohu ho dodat jako samostatné soubory, pokud ho chceš do guidu. Je ve vlákně rozptýlený, ale snadno se sloučí.

## G. Rozhodnutí, která z toho plynou pro tebe
- **A3** (summary testy × zrcadlo): rozhodnout jednou, protože se týká každé knihovny.
- **A5** (raiser bez `error_name`): rozhodnout, zda se řeší v knihovnách, nebo v guidu.
- **B1** (rehearsal kit v guidu): ano / ne; pokud ano, rád ho dodám jako soubory.

Až budeš mít výsledek běhu, můžeme z toho udělat konkrétní změny po jedné, v pořadí A → B → C.

# Dotaz:

Super a tedy paráda a nyní už mám i css vydanou takže jsem mohl spustit testy a zde je pro ně výstup tak bych poprosil jen o jeho zhodnocení a skriptu pro nápravz té jedné chyba  - ted ypokud ej to testem - pokud ej to kodem tak navrni opravu také - a tedy i zhodnoť zda doplnit testy pro 100% pokrytí a nebo to co není pokryté je nepokryté umyslně a má nějaký důvod :-)

# Claude:

Výsledek je dobrý: z 1242 případů prošlo 1241 a 99,93 % pokrytí. Nejdřív se podívám na kód u nepokryté větve `HtmlOutlineBuilder.py 109->105`, abych posoudil, zda je dosažitelná.

Je to nejspíš chyba mého testu, ne kódu, a nepokrytá větev je dosažitelný případ, který jsem netestoval. Ověřuji obojí v sandboxu a připravuji opravný skript.

Výsledek je skvělý: **1241 z 1242 případů prošlo** a pokrytí je **99,93 %**. Oba problémy jsou drobné a oba opravuje `apply_tests_1.py`.

## 1. Jediný pád: chyba v testu, ne v kódu
`test_it_does_not_replace_a_profile_when_told_not_to_and_the_key_is_taken` čekal `StateError`. Extractor ale při obsazeném klíči profilu vyvolá `AlreadyExistsError` (`error_name="EXTRACTOR_PROFILE_EXISTS"`, obalený `ValueError`). Kód knihovny je v pořádku. Špatně jsem hádal třídu výjimky, kterou vyhazuje závislost. Opravené testy budou počítat s `AlreadyExistsError`.

Test vedle něj (`ParamError`, když je obsazená přípona jazyka) prošel. Potvrzuje to pořadí „nejdřív jazyky, pak profily“, které jsem odvodil z kódu.

## 2. Pokrytí: nepokrytá větev je dosažitelný případ, ne záměr
`HtmlOutlineBuilder.py 109->105` je návrat do smyčky, když na zásobníku leží prvek, který není hranice ani se nezavírá. Příklad: `<ul><li><div>x<li>`. Druhé `<li>` má zavřít první `<li>` skrz otevřený `<div>` a přesně tak se to chová i v prohlížeči. Žádný z mých testů tenhle průchod neměl. Přidávám dva testy:
- `<ul id='l'><li id='a'><div id='d'>x<li id='b'>y</ul>` → `["ul#l", "  li#a", "    div#d", "  li#b"]`,
- vnořený seznam jako hranice, přes kterou se vnější `li` nezavírá.

V sandboxu jsem ověřil trasováním, že nový test větev skutečně projde a starý ne. Obě nové funkce prošly proti skutečnému kódu. Nic jiného nepokryté není, takže po skriptu bude `fail_under = 100` splněno. Žádné `# pragma: no cover` nepotřebuješ.

## 3. Skript
`apply_tests_1.py` patří do kořene knihovny:
```
python apply_tests_1.py --dry-run
python apply_tests_1.py
```
Skript dělá tři úpravy (každý starý text musí být nalezen přesně jednou, bez toho se nic nezapíše, hotová úprava se přeskočí, konce řádků zůstanou):
- `tests/plugin/test_register_all.py`: import `StateError` → `AlreadyExistsError`,
- stejný soubor: `pytest.raises(StateError)` → `pytest.raises(AlreadyExistsError)`,
- `tests/logic/_helpers/test_HtmlOutlineBuilder.py`: za test s tabulkou přibudou dva nové testy.

Vyzkoušel jsem dry-run, zápis, opakovaný běh a soubory s CRLF.

## 4. Co z výsledku plyne pro handoff
Všech šest míst, která jsem označil jako nejistá, dopadlo dobře:
- `remove_spans`, `assert_rule_contract` (včetně `check_value=False`), `assert_action` a `create_action` (včetně `>>` a `TypeError` u chybějící volby), `validate_call`, `LANGUAGE_REGISTRY`, `by_suffix` (kroky nekopíruje), entry point a výstupy `JS_*`/`CSS_*` presetů. Jen třída výjimky v bodě 1 byla špatně.
- Do handoffu doplním dva závěry:
  - **Nález H1:** test, který připíná výjimku závislosti, by neměl hádat. Guide má říct: buď si vyžádat kód volané funkce (zde `raise_profile_exists_error`), nebo připnout jen obecnou třídu. Zde bych nejraději připnul i `error_name`, až se potvrdí, jak se k němu přistupuje.
  - **Potvrzení A5:** `raise_profile_exists_error` v extractoru `error_name` nastavuje (`EXTRACTOR_PROFILE_EXISTS`), takže vzor existuje. Raiser v html (`raise_block_result_invalid`) ho nemá, a to je rozdíl, který stojí za sjednocení.

Až skript spustíš, pošli mi prosím poslední řádek běhu. Pokud bude `1242 passed` a `100 %`, jsou testy hotové a můžeme se vrátit k handoffu pro guide.

# Dotaz:

SUper a díky moc .-)
A tedy nyní již vše prošlo a 100= pokrytí, takže se můžeme vrhnout na tan handout :-)

# Claude:

Tady je finální handoff pro vlákno, ve kterém budeš upravovat guide. Nahrazuje můj předchozí návrh: doplnil jsem výsledek běhu a body, které se tím vyřešily nebo změnily.

# Handoff: podněty pro guide z vlákna „testy pro simplibs-extractor-html“

## Výsledek
Testy vznikly pouze podle guidu, bez ukázek z css, a při prvním spuštění dopadly takto:

| Ukazatel | Hodnota |
|---|---|
| Testovacích souborů | 111 (107 zrcadlených + `test_public_api`, `test_architecture`, 2 v `integration/`) |
| Případů | 1242, ve 38 s |
| První běh | 1241 prošlo, 1 pád, 99,93 % pokrytí |
| Po jedné opravě (`apply_tests_1.py`) | vše prošlo, 100 % |
| Příčiny dvou nálezů | špatně uhodnutá výjimka závislosti; větev, kterou jsem netestoval |

Guide tedy na takovou knihovnu stačí. Níže jsou jen věci, které chyběly, byly v rozporu nebo se osvědčily.

## A. Rozpory a chyby v guidu (opravit)
| # | Kde | Co |
|---|---|---|
| A1 | `section_testing_recipes` × `section_testing_setup` / `tests.yml` | „three Python versions“ proti čtyřem (3.11–3.14). |
| A2 | šablony `conftest`, `test_public_api`, `test_architecture` | `TODO(simplibs)` odporuje pravidlu „žádné TODO v kódu“. Navrhuji komentář „fill in“ a nevyplněné místo, které test shodí. |
| A3 | recept „summary test složky definic“ × architektonická šablona | Architektura vyžaduje `test_<stem>.py` pro každý zdrojový soubor a výjimku pro summary složky nemá. V html jsem zvolil zrcadlo a vše prošlo. **Je třeba rozhodnout:** `SUMMARY_FOLDERS` v šabloně, nebo recept zrušit. |
| A4 | zmínky o `_validations/` | Skutečná knihovna má raiser v `logic/_helpers/`. Guide ať říká „raiser kdekoli, test v zrcadlové cestě“. |
| A5 | C4 „kód volající raiser kontroluje `error_name`“ | Raiser v html (`raise_block_result_invalid`) `error_name` nenastavuje, raiser v extractoru ano (`EXTRACTOR_PROFILE_EXISTS`). Guide neříká, co dělat, když chybí. Doporučení: v knihovně doplnit; do té doby pinovat jen třídu a štítek. |
| A6 | šablona `test_public_api` | Říká, že identitu „kořenové jméno je objekt sub-balíčku“ ověřují testy sub-balíčku, ale `__init__.py` zrcadlový test nemá. V html je to v `test_public_api.py` a prošlo. |
| A7 | workflow, „Starting a library“ | Odkazuje na `README_GUIDE_COLLABORATION.md`, `create_files.py.tmpl`, `patch.py.tmpl`, `tests.yml.tmpl`, které v zipu nejsou. Zip má obsahovat i `README_GUIDE_WORKFLOW.md`. |
| A8 | blok B v šabloně `conftest` | Obecné `REGISTRY_A, REGISTRY_B`. Chybí věta „snapshotuje se jen to, co knihovna skutečně mění“. html: `PROFILE_REGISTRY` + `LANGUAGE_REGISTRY` (prošlo). Python conftest snapshotuje `PROFILE_REGISTRY` + `RENDERER_REGISTRY`, tam stojí za kontrolu, zda nechybí jazyky. |
| A9 | brief, bloky conftestu | Blok F (seedovaný vzorek textů) je volitelný, ale u knihoven „textový krok → akce“ ho potřebuje skoro každý test. |

## B. Chybějící recepty
**B1. Rehearsal místo „částečné kontroly“.** Dnes jedna věta ve workflow. Tady přinesl nejvíc.
- Zástupný `pytest` (`parametrize`, `raises(match)`, `warns`, `skipif`, fixtures), zástupný `validate_call` s kontrolou anotací, zástupné `create_action`, `assert_action`, `Profile` a registry, a runner.
- Mutace: rozbít kód a ověřit, že testy selžou.
- Past: zastaralá bytecode cache (`python -B`, mazat `__pycache__`).
- Rehearsal zachytil chyby ve vlastních očekávaných hodnotách (špatně spočítané offsety), takže ve skutečném běhu už je nebylo. Ve skutečném běhu zbyly jen věci mimo můj dosah (viz H1 a H2).
- Doporučení: do guidu hotovou složku `tools/rehearsal/` a odstavec „co rehearsal dokazuje a co ne“.

**B2. Recepty podle druhu kódu, které guide nemá** (každý má vzorový soubor)
- Skener, který nesmí selhat (seedovaný vzorek: nepadá, rozsahy v mezích, stejná délka a řádky) → `test_scan_html.py`, `test_scan_templates.py`.
- Krok `str → str` s poškozeným vstupem (text beze změny + varování; zdravý vstup nesmí varovat; idempotence) → `test_strip_html_comments.py`.
- Tabulky s ofsety (`span(text, part)`) → `test_scan_html.py`.
- Datová třída (pořadí polí, neměnnost, hash, „liší se v kterékoli hodnotě“) → `test_HtmlScan.py`.
- Regex konstanty a tabulky podle enginu → `test_HTML_TEMPLATE_BLOCKS.py`.
- Akce (`create_action`): kontrakt, „dá to, co funkce“, opakované použití, volby dojdou k funkci, odmítnutí špatné volby při stavbě → `tests/actions/`.
- Řetězení `>>` a argument sweep do `tests/integration/` (`UNMIRRORED_FOLDERS`) → `test_actions_chain.py`, `test_argument_sweep.py`.
- Preset (builder funkce): ruční příklady + „dá to, co ruční složení“ → `test_html_clean_steps.py`.
- Profil: data po skupinách (django, jinja, plain, family) a `cover_all_suffixes=True` → `test_DJANGO_CLEAN.py`, `test_HTML_DATA_ALL.py`, `test_HTML_PROFILES.py`.
- Plugin (`register_all`): klíče, identita v registru, jazyky, dvojí volání, `replace_existing`, entry point → `test_register_all.py`.
- Pravidla souborů (`Rule`): `assert_rule_contract` s `Path` + samostatné testy zdokumentovaných zvláštností → `tests/file_rules/`.

**B3. Pozorování a pinování.** Seznam „co jsem z kódu vyčetl a nepinoval“ je užitečný, ale chce jednotný štítek: *pinováno (zdokumentováno)* × *nepinováno (nezdokumentováno)*. Příklady nepinovaných: `Ranges.touches` na prázdném úseku, `find_block_language` s neznámým druhem (`KeyError`), `is_license_comment` a velikost písmen, `tidy_lines` a nezlomitelná mezera, `<script/>`.

## C. Nové nálezy z běhu
- **H1: neuhodnutá výjimka závislosti.** Jediný pád: test `register_all(replace_existing=False)` čekal `StateError`, extractor vyhazuje `AlreadyExistsError`. Pravidlo pro guide: *test, který připíná výjimku volané závislosti, vychází z jejího kódu nebo README; když je nemáš, vyžádej si je, nebo připni jen obecnou třídu a řekni to v pozorováních.* Zde byl kód k dispozici (`raise_profile_exists_error`), jen jsem ho předem nevyžádal.
- **H2: pokrytí po běhu je krok workflow.** Nepokrytá větev `109->105` byla dosažitelná (`<li>` skrz otevřený `<div>`), ne záměrná. Rehearsal ji neodhalil, protože jsem ho neměřil na větve. Doporučení: ve workflow popsat smyčku „běh → `Missing` → trasování, zda je větev dosažitelná → test, nebo zdůvodněná výjimka“ a že oprava přichází jako `apply_tests_N.py`.
- **H3: `apply_tests_N.py` se osvědčil.** Skript z workflow (každý starý text právě jednou, nic se nezapíše bez úplné shody, hotové úpravy přeskočit, zachovat konce řádků) fungoval beze změny. Jeden detail do šablony: když nový text obsahuje starý (přidání za), „už aplikováno“ se musí poznat podle **nového** textu, jinak by druhý běh úpravu zdvojil.

## D. Katalog nástrojů
| Nástroj | Stav po běhu |
|---|---|
| `assert_profile` | v katalogu „bez README“, README už existuje (`README_EXTRACTOR_TESTING.md`). Doplnit kartu: tři čepele, `cover_all_suffixes`, `unchanged_suffixes`, příklad z `test_DJANGO_CLEAN.py`. Profil bez kroků používá jen `unchanged_suffixes`. |
| `assert_rule_contract` | s `Path`, `check_value=False`, bez `expected_error_name` prošlo. Karta může dostat poznámku pro kompozice pravidel. |
| `assert_action` | prošlo bez konstruktorové kontroly (`action_class`, `invalid_init_params`). Formát těchto dvou parametrů stále chybí, doplnit z kódu nástroje. |
| `assert_exception_function` | použit pro raiser bez `error_name`, prošlo. |

## E. Procesní poznámky
- Pořadí batchů přirozeně odpovídá `LAYERS` knihovny (constants → annotations → file_rules → logic → actions → presets → profiles → plugin). Tabulka ve workflow je jiná a předpokládá `_validations/`. Doporučuji jedno pravidlo: „pořadí batchů = pořadí vrstev“.
- Brief šlo vyplnit z kódu a jen odsouhlasit. Šablona to může výslovně povolit.
- Kredit se vyčerpal třikrát během osmi batchů. Dobrá praxe se potvrdila: každý batch dokončit v celku a před dalším se zeptat. Do guidu stojí za větu „po obnově kreditu navázat bez opakování čtení“.
- Dlouhé čtení bez zprávy působí, jako by vlákno stálo. Guide může asistentovi uložit jednu větu, co dělá, před delší sérií čtení.

## F. Co s tím dál (rozhodnutí na tobě)
1. **A3** (summary testy × zrcadlo): rozhodnout jednou pro všechny knihovny.
2. **A5** (raiser bez `error_name`): řešit v knihovnách, nebo v guidu? V extractoru to funguje, v html ne.
3. **B1** (rehearsal kit v guidu): ano / ne. Pokud ano, dodám shimy a runner jako samostatné soubory.

**Co přinést do guide vlákna:** aktuální `tests_guide.zip` + `README_GUIDE_WORKFLOW.md` (+ chybějící `README_GUIDE_COLLABORATION.md` a šablony skriptů), `README_EXTRACTOR_TESTING.md` s `assert_profile*`, tento handoff a krátké úryvky z testů uvedené u B2 (do složky `examples/`, max. kolem 40 řádků na ukázku, ne celé soubory).

Doporučené pořadí práce je A → B → C → D a po jedné věci. Začal bych rozhodnutími A3 a A5, protože na nich závisí šablony.
