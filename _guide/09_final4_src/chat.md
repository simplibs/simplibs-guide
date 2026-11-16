# Dotaz:

Ahojky :-)

Pracujeme spolu na mikroknihovním systému simplibs, a tey nyní už jsme ve stavu že máme přes 25 malých knihoven a před týdnem jsem se pustili do vytváření guide který sám je samostatnou knihovnu a má pomoci vytvářet další knihovy - ted ynsažíme se v něm shrnout všechy podněty a poznatky k mému stylu a tomu jak knihovny tvožříme, tak abych ti nemusel vše znovu a znovu vypisovat, ale jen ti předal určitou oblast a k ní pokyny pro kod a nebo obsah src složky a ty jsi pak měl všechny potřebné informace na tu vytvořit testy a nebo dokumnetaci , případně vytvářet kod podle našeho zaběhnutého standardu - tak aby všechny knihovny měli jednotný vzhled a dobře se v nich orientovalo :-)

A tedy zde je jen pro ukázku knihovny které už máme hotové:
LIBS/00-01__ANCHOR
LIBS/00-02__GUIDE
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
LIBS/02-01__PATH
LIBS/02-02__FILE
LIBS/02-03__STYLE
LIBS/02-04__CLI
LIBS/02-05__LOGGER
LIBS/02-06__SERIALIZE
LIBS/02-07__TEXT
LIBS/03-01__EXTRACTOR
LIBS/03-02__EXTRACTOR_PYTHON
LIBS/03-03__EXTRACTOR_JAVASCRIPT
LIBS/03-04__EXTRACTOR_CSS
LIBS/03-05__EXTRACTOR_HTML


S tím že jak si můžeš všimnout jsou zde knihovny nulté kategorite, v které momentálně jsou jen annorch a guide, na které maktuálně pracujeme. Pak je zde 1. úroveň základních knihoven, 2 úroveň knihovnek které pak na nich staví a tedy používají knihovny action a rules, které svým obsahem rozšiřují. A pak je tu třetí a výší úrově - kde ted yzatím máme jen tu třetí pro extractor - u kterého tedy začala celá tato myšlenka na simplibs mikroknihovná systém, a ke kterému jsme se po takovéto obklice zase navrátili, takže tím se kolo uzvařelo a co bude dál zatím neřešíme :-)

A tedy to na co se soustředíme je vytvořit guide knihonu která by osahovala všechny potřebné podklady a infomrace které bych ti mohl předávat tak aby jsi věděl co a jak.

s tím že zatím (posledních 6 intenzivních dní) jsme pracovali na složce docs a postupně ji vytvářeli do dnešní podoby - kterou ted ypravděpodobně budeme ještě také dolaďovat, protže už mám za sebou i dva pokusy kdy podle podkladů z guide jsme vytvářieli testy pro novu knihovny a pok i readmes - a tedy při tom jsem tě poprosil aby jsi mi zapisoval podněty které tě v rámci práce napadají že y se mohli doplnit a nebo jim alespoň pak zpětně věnovat pozornost - a tedy to mám také připravené a budeme se tomu věnovat před tím než se vrhneme na závěrečné README knihovy - ale toto možná zbue i ještě na další vlákno - uvidíme jak bude toto dlouhé a podle toho se uvidí :-)

a tedy nyní to hlavní co se váže k tomuto vláknu - tedy práce na kodech a složce pro src - zde je tedy vidět jak je tato knihovna odlišná od všech ostatních, které všechny začínají kodem, pak testy a až nakonec se dělá obsah pro složku docs, a ted yzde jdeme opačným způsobem a dá se říci že to vše hlavní je ve složce docs a src složka jen přidává logiku "nice to have" :-)

A tedy cílem by mělo být vytvořit logiku, která by uměla v nově zadané knihovně vytvořit prostředí - tedy vytvořti všechny soubory a složky které se dají takto předpřipravit a které knihovna miusí mít - s tím že některé jsou deterministické a třeba jen potřebují název knihovny, který je v adrese knihovny. A jiné zase budou obsahovat podněty pro doplnění které se budou přepisovat až bude knihovna hotová :-)

Takže to bude jedna hlavní logika, nad kterou se zamyslíme. A druhé pak bude vytvořit nástroj kerý bych si spustil před uploudem, a kter by mi zkontrolovat zda knihovna má všechny potřebné prvky a zda neobsahují něco nedořešeného - tedy to co si předpřipravíme prvním krokem. A ted yten se pak bude používat pro konečnou kontrolu, že je vše tak jak má a knihovna je připravená na uploud :-)

A tedy kromě těchto dvou hlavních logik zde pak budeme mít jednotlivé nástroje které používám a to ideálně vždy v dvojí podobě (tedy tam kde to bude dávat smysl) jednou jako termináloý příkaz, který provede úkon, a pak jako terminálový příkaz který mi všechny nástroje vytvoří do složky __DOC__/__tools - či tak něco - a tedy toto by mohla být součást toho prvního úkolu, že by se to vše vytvářelo automaticky při inicializaci knihovního prostředí - je o to že někomu je lepší pro vše použvat terminál, a tedy chci to umožňovat, a někomu jinému (například mě) je mentálně menší zátěž si sáhnout pro skript nebo soubor s logikou a použít jej a pa ho zase navrátit - takže to je prímárně kuli mě jakožto reprezentanta dislektiků v počítačovém světě :-D

A tedy vše děláme pro to aby se hlavně mě vše do budoucna zjednuodušilo a vše to co jsem doposud dělali složitě a pracně kde znovu a znovu jsem přeával všechny vědomosti potřebné pro daný úkol - tak nyní tyto vědomosti budou poschromážděné v tomto guidu a nebudu je muset znovu vytvářet a jen je rozšiřovat :-)

a tedy sekundární účel je pak že by se toto třeba mohlo hodit i někomu dalšímu - a pak také že celý simplibs systém mám v plánu ukazovat i při hledání práce a jakožto vhled do toho jak pracuji a co jsou moje přednosti, tak abych si dokázal najít práci na částečný úvazek, kterou bych mohl dělat z domu a díky ní se dále věnovat podobným projektům které mě baví. Takže to bude takovéto že nejen dokážu udělat knihovnu ale dokáži ji i udělat tak aby bylo snadné je rozvíjet dál a předat vědomosti.

A tedy i z toho důvodu akceptuji to že guide nám zabírá tolik času, jna jednu stranu je to jen podpůrná knihovna, na druhou stranu výkladní skříň :-)

A jak už jsem napsal postupně se blížíme do finále kdy nyní už jsme v 8 nebo 9 vláknu, a tedy konečně máme za sebou docs složku a je čas na src .-)

S tím že jako první ti předám handout z minulého vlákna který se ale věnuje spíše ještě rozšíření docs, což tedy uvidíme zda zde zvládnem (ale možná zjistíme že ty kody budou tak jednoduché, že i na toto bude čas):
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/HANDOUT_5_DOCS_UPDATE_2.md

Dále handout pro src složku který jsi mi vytvoři tak 3 vákna na zpátek:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/06_finall/HANDOUT_6_SRC.md

který ale považuj spíše za inspiraci pro dnešní práci - etdy zcela upřmě tím jak jsem se zatím zabíval jen docs složkou neměl jsem moc čas si tuto další část dobře promyslet, takže to bude i to s čím zde dnes začneme že uděláme nejprve takový brainstorming, kde si zmapujeme naše budoucí kroky a to co vlastně chceme a až pak bychom se pustili do jejich realizace :-)

Takže to spíše jen ber jako podněty a ne tak že to co je tam napsané musíme udělat - neexistuje musíme - vše je jen inspirace a my dle ní teprve budeme hledat správnou cestu :-)

A ted yto nejdůležitější co ti zde předám je momentální kompletní obsah docs složky tak jak je teď:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/docs.zip

která už je tedy v tuto chvíli značne obsáhlá a jen její přeštenívypotřebuje všechny kredity - ale kilidně se s ní seznam - a tedy to co nepotřebuješ vidět je obsah složek code, tests, readme - a tedy ty klidně zatím přeskoč - navíc v readmes je asi 10 souborů jen jako ukázkových příkaldů skutečných readme takže jsou hodně obsáhlé - a tedy hlavníje to že pro dnešní práci nebudou ani potřeba - zde bude pro nás hlavnísložka colaborations a strukture které se právě věnují struktuře a tomu so knhovna potřebuje aby byla úplná :-)

A tedy zde je celá kostra složy docs, to jen aby jsi viděl co obsahuje ještě před tím než si ten zip otevřeš:
docs
docs/code
docs/code/sections
docs/code/sections/section_code_classes.md
docs/code/sections/section_code_design_notes.md
docs/code/sections/section_code_validation_exceptions.md
docs/code/templates
docs/code/templates/class.py.tmpl
docs/code/templates/CODE_BRIEF.md.tmpl
docs/code/templates/definition.py.tmpl
docs/code/templates/init.py.tmpl
docs/code/templates/logic_function.py.tmpl
docs/code/templates/raiser.py.tmpl
docs/code/templates/rule.py.tmpl
docs/code/README_GUIDE_CODE.md
docs/collaboration
docs/collaboration/templates
docs/collaboration/templates/FIRST_MESSAGE.md.tmpl
docs/collaboration/templates/HANDOVER.md.tmpl
docs/collaboration/README_GUIDE_COLLABORATION.md
docs/collaboration/README_GUIDE_WORKFLOW.md
docs/readme
docs/readme/examples
docs/readme/examples/helper_readmes
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_LOGGER_SIMPLELOGGER.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_PATH_ENSURE.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_PATH_RULES.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_ACTIONS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_ANNOTATIONS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_PRESETS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_REMOVE.md
docs/readme/examples/helper_readmes/EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md
docs/readme/examples/helper_readmes/EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md
docs/readme/examples/helper_readmes/EXAMPLE_SINGLE_VALIDATE_INT.md
docs/readme/examples/helper_readmes/EXAMPLE_TABLES_STYLE_PRESETS.md
docs/readme/examples/main_readmes
docs/readme/examples/main_readmes/EXAMPLE_CLI.md
docs/readme/examples/main_readmes/EXAMPLE_EXTRACTOR_PYTHON.md
docs/readme/examples/main_readmes/EXAMPLE_STYLE.md
docs/readme/examples/main_readmes/EXAMPLE_TEXT.md
docs/readme/templates
docs/readme/templates/helper_readmes
docs/readme/templates/helper_readmes/CARD_VARIANTS.md.tmpl
docs/readme/templates/helper_readmes/README_HELPER_CARDS.md.tmpl
docs/readme/templates/helper_readmes/README_HELPER_SINGLE.md.tmpl
docs/readme/templates/main_readmes
docs/readme/templates/main_readmes/ABOUT_SIMPLIBS.md.tmpl
docs/readme/templates/main_readmes/README_MAIN.md.tmpl
docs/readme/templates/DOCS_BRIEF.md.tmpl
docs/readme/_create_code_zip.py
docs/readme/README_GUIDE_HELPER_READMES.md
docs/readme/README_GUIDE_MAIN_README.md
docs/structure
docs/structure/templates
docs/structure/templates/scripts
docs/structure/templates/scripts/create_files.py.tmpl
docs/structure/templates/scripts/patch.py.tmpl
docs/structure/templates/.gitattributes.tmpl
docs/structure/templates/.gitignore.tmpl
docs/structure/templates/__init__.py.tmpl
docs/structure/templates/CHANGELOG.md.tmpl
docs/structure/templates/LICENSE.tmpl
docs/structure/templates/pyproject.toml.tmpl
docs/structure/templates/tests.yml.tmpl
docs/structure/MANIFEST.toml
docs/structure/README_GUIDE_RELEASE.md
docs/structure/README_GUIDE_STRUCTURE.md
docs/tests
docs/tests/sections
docs/tests/sections/section_testing_recipes.md
docs/tests/sections/section_testing_setup.md
docs/tests/sections/section_testing_tools.md
docs/tests/templates
docs/tests/templates/conftest.py.tmpl
docs/tests/templates/test_architecture.py.tmpl
docs/tests/templates/test_public_api.py.tmpl
docs/tests/templates/TESTS_BRIEF.md.tmpl
docs/tests/_create_code_zip.py
docs/tests/README_GUIDE_TESTS.md
docs/tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md
docs/README_GUIDE.md

A tedy zatím jsem ke vemu přistupovatl tak že jsem vše umistoval do složky docs, s tím že uvidíme jak to pojmeme po této části - tedy zda teřba nějaké templete soubory které budeme používat pro tuto část nepřesuneme do src složky - to je třeba ideální kandidát na brainstorming který nás čeká .-)


s tím že kdysi jsem pro jedno vlákno vytvořil tento popis struktury knihovny:


A ted yna základě tohoto poisu jsem nyní vytvořit to co by se mělo vytvořit na úvodu:
.github - obsahuje workflows/tests.yml pro github actions a tedy odznářček s testy umístěný v hlavním radme
__DOC__ - toto je můj prvek tedy něco co je uvedené v každém .gitignore a slouží pro všechny soubory keré si chci držet ke kodu a- a to podklady či třeba staré verze kodu, je to tedy takov á odkládací skříň na všechno co se mi nechce mazat
docs - složa pro pomocnou dokunetaci a readmes
src - složka pro kod
src/simplibs - toto uvádím prootže toto je něco co je deterministické a kažždá simplibs knihovna má tuto složku
src/simplibs/extractor - zde je tedy už složka pro kod, která se jmenuje jako knihovna - tedy pokud s knihovna jmenuje simplibs-extractor, pak tato složka se jmenuje extractor a pokud se knihovna jmenuje simplibs-extractor_html, tak tato složka se jmenuje extractor_html :-)
src/simplibs/extractor/__init__.py - toto jsem ti nechal jen jako vizuélní kotvu říkající kde žije hlavní init knihovny
src/simplibs/extractor/py.typed - a tedy tento prvek chvi ještě probrat a zajímá mě zda je to něco co by měla mít každá z mých knoven a tedy pojmout ho jako standard a nebo naopak někde by to bylo na škoudu a je ted ypotřeba rozhodnovat idividuálně podle knihovny - a tedy toto mi rozeber a zhodnoť :-)
tests - složka pro testy - drží zrcadlovou skturkuru s kodem
.gitignore - deterministický soubor jednotný ve všech knihovnách
CHANGELOG.md - důležitý prvek a jeho vnitřní struktura- ted yzáklad v podobě legendy je pro všechny knihovny stejná takže už by mohl být taky takto částečně předpřipravený s tm že by mohl mít u sebe návad jak jej tvořit
LICENSE - deterinistycký soubor který každá knihovna obsahuje v naprosto shodné podobě
pyproject.toml - zde je část věcí determinsitická a část se musí dopisovat a tedy asi bych vytvořil nějaokou čablonu která by obsahovala i návod na to co dopsat - trochu jako je to v djago/setings
README.md - Hlavní readme má deterministický závěrečnou čsát a ted ymohl by být podoběně jako pyproject předpřipravený a s návodem radícím co a jak  - ted asi odkazujícím na náš giude :-)


ted ytrochu jsem se nechal inspirovat django, který také připravuje prostředí - a ted yten to má více sofistikované - ale myšlenka je stejná, vš to co je deterministické se připraví samo a to co potřebuje zásah uživatele a doplnění dat se vytváří s návodem jak na to a co vše je v daném souboru třeba.
A ted ypředstavuji si to tak, že si založím novou knihovnu, a vytvořím ji složku, například:
G:\!!!PYTHON\simplibs\LIBS\03-05__EXTRACTOR_HTML
Toto je zatím jen moje složka z pohledu nad všemi kniovnami a ke knihovně se neváže, a uvnitř této složky už vytvořím složku pro knihovnu:
G:\!!!PYTHON\simplibs\LIBS\03-05__EXTRACTOR_HTML\simplibs-extractor-html
A ted yuvnitř této složky si aktivuji virtuální prostředí:
G:\!!!PYTHON\simplibs\LIBS\03-05__EXTRACTOR_HTML\simplibs-extractor-html\.venv
A v tu chvíli si pak představuji že bych si nainstaloval jako první guide knihovnu a spustil její příkaz, ktrý by mi vytvořil toto prostředí které jsem uvedl:
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/.github
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/__DOC__
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/docs
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/src
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/src/simplibs
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/src/simplibs/extractor_html
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/src/simplibs/extractor_html/__init__.py
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/src/simplibs/extractor_html/py.typed
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/tests
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/.gitignore
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/LICENSE
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/pyproject.toml
LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/README.md

Takže nic složitého :-)

A ted yjá pak už jen nejprve vytvořím kody pro složku src a pak budou následovat testy a dokumentace - každé pravděpodobně v novém vláknu - a po dokumetaci uploud na pypi :-)

Takže tento první krok vlastně nedělá nic více než to co dělám nyní ručně - ted yže mám ně kde bokem vedle těchto knihovne složku do ktré si vkládám tyto všechny náležitosti:
STARTTING_PACK
STARTTING_PACK/.github
STARTTING_PACK/__DOC__
STARTTING_PACK/docs
STARTTING_PACK/src
STARTTING_PACK/tests
STARTTING_PACK/.gitignore
STARTTING_PACK/_CHANGELOG.md
STARTTING_PACK/_pyproject.toml
STARTTING_PACK/_README.md
STARTTING_PACK/konvence kodu.md
STARTTING_PACK/LICENSE

A tedy omentálně to řeším takto snadno - ale na druhou stranu když už máem knihovnu guide a i vzhledem k tomu že máme všechny podklady rád bych to chtěl tako zautomatizovat.

S tím že ty soubory které jsem vypsal se postupně mohou ještě o pár rozšířit - sám jsi v kodech navrhoval .gitattributes který zatím nepoužívám - a ted yjako další zde bych asi v kořeni chtěl nechat tyto dva:
1) create_files.py - původní script.py - zde k němu se váže to samé co jsem psal pro markdown_batch.txt take podle toho co bude platit pro něj platí i pro tento soubor.
2) create_files_batch.txt - původní markdown_batch.txt - toto je otázka co s tím (spolu se script.py)
které přemýšlím že udělám s podtrřítkem a které by byloi vyloučené v gitignore, a ted yže bych je uděal jako pevnou součást každé knihovny, protože je používám neustále :-)

A tedy původně žili v __DOC__ kam jsem je i schovával, ale tak nějak si říkm že by mohli povýšit na hlavní způsob tvorby a být tedy takto v základu s tím že když mi budou překážet dají se do __doc__ vždy schovat, ale při úvodním vytvoření je asi lepší je rovnou umístit takto do kořene :-)

A tedy pak mám i další nástroje - například pro vytvtáření zip souborů, které přeskaují to co je v gitignore, tak aby se dali data dobře předávat a nebobsahovali zbytečnosti -a to už je deální kandidát právě na __DOC__/_tools složku - a tedy to bude dlaší prvek, dát dohromady tyto náastroje které používám pro práci a vše si takto předpřipravit :-)

A tedy co se týká toho druhého nápadu na kontolu před uploudem, tak zde tedy to bych spouštěl až po testech - etdy chvilku jsem přemýlšlel nad tí zda testy neudělat součástí této kontroli, ale pak mi přišlo že je to možná zbytečně koplikované a lepšíbude odělit test ykodu od této závěrečné kontroly - s tím že kontrola pak teřba může do terminálu vypsat seznam bodu které je potřeba odškrkntnout před uploudem že jsou hotové - a ted ytesty by mohli pak být jen na tomto seznamu :-)

A ted ytato konrtrola by pak asi jen kontrolovatala že se nic nesmazalo z toho co se na úvodu vytvořilo, že nike nejsou nedopsané značčky, atd - takže by byla takovým navázáním na ten první krok.

S tím že třeba mezi nástroje mě nyní napadlo že jsem chtěl mí i takové věci jako kontrola kodu v readme tedy zda jsou funkční - plus kontrola všech odkazů v readmes mezi sebou, a takovéto podobné věci které klasické testy nekontrolují - to jen že jsem si vzpoměl a bude to pak v tom co ti předám z těch dvou vláknech kde jsem dělali testy podle guidu a readmes a ty jsi mi vypisoval podněty, a toto byl jeden z nich - a tedy o tom až p tom, a to první co zde uděláme, je že se se vším zatím takto seznámíš, a to vše ostatní budeme řešit až potom :-)

# Claude:

Ahoj :-) Nejdřív se podívám do `docs.zip`, hlavně na `structure/` a `collaboration/`.

# Dotaz:

Super a tedy díky :-)
A naprosto očekávaně se nám rychle vybil free kredit - přeci jenom do tohoto nového vlákna jsem šli po tom předešlém a zyblo nám na tneto úvod jen 10% kreitu - takže je jasné že se hned spotřeboval - ale já si tak chtěl udělat nějaký základ tak abych nyní ho nemusel vytvářet - a tedy nyní je kredit už plně obnovený, a tedy v klidu si vše donačti, a rovnou i vytvoř i plán pro toto vlákno, ať máme nějakou hrubou osnovu podle které budeme pokrčovat - a tedy prvním krokem bude brainstorming o tom co a jak - takže pro něj třeba už rovnou napiš body které na branstormingu bychom měli probrat a ideálně i vymysli otázky které je potřeba zodovědět, tak abychom měli nějaké podněty od kterých se odrazíme :-)

# Claude:
Díky, kredit je zpět. Přečetl jsem celé `MANIFEST.toml`, `README_GUIDE.md`, `README_GUIDE_STRUCTURE.md` kromě kapitol 2 a 4.1 až 4.6 (jen jsem je prolistoval), oba skripty z `structure/templates/scripts/`, `pyproject.toml.tmpl` a obě kolaborační příručky (nadpisy, závěr Workflow a otevřené body). Obsah `code/`, `tests/` a `readme/` jsem nečetl a nic jsem nespouštěl. V zipu není `check_docs.py` ani `_create_code_zip.py` (ten je v `docs/readme/` a `docs/tests/` dvakrát, ale neotevřel jsem ho).

## Co už je rozhodnuto (tvoje dva staré dotazy)

* **`py.typed`**: guide to řeší v kap. 4.8. Má ho každá knihovna jako prázdný soubor vedle `__init__.py`. Platí jen tehdy, když sedí soubor, `package-data` a klasifikátor `Typing :: Typed`. Individuální rozhodování tedy nepotřebujeme. Výjimka by byla knihovna s neúplnými anotacemi.
* **„Neuvádět“ (`dist`, `.coverage`, `egg-info`, `.venv`…)**: přesně tvůj nápad (popsat, kdo to vytváří a zda to jde smazat) je kap. 5. Tyto položky generátor nevytváří a MANIFEST je nezná.

## Co z podkladů vyplývá pro `src/`

* MANIFEST dnes umí 11 souborů (`.gitignore`, `.gitattributes`, `LICENSE`, `tests.yml`, `pyproject`, `CHANGELOG`, `README`, `__init__`, `py.typed` a dva testy). Složky `__DOC__`, `docs`, `tests` v něm nejsou a nová dvojice `create_files` také ne.
* Tvůj nový nápad s `create_files.py` a `create_files_batch.txt` v kořeni **koliduje s kap. 1 a 6**. Tam stojí, že v kořeni při uploadu nic jiného není a pracovní soubory patří do `__DOC__/`. Navíc šablona skriptu má pevně `batch.txt` a `.gitignore.tmpl` tato jména nezná.
* Tvůj scénář („nainstaluju guide a spustím příkaz“) znamená, že **šablony musí být v kole**. Tím se z rozhodnutí 3.1 z Handoutu 6 de facto stává varianta A (nebo B).
* Prázdné složky git neukládá. `docs/` podle checklistu vzniká až s prvním README a `tests/` dostane dva testy z MANIFESTu.
* `pyproject` má záměrně neplatné `dependencies`, takže `pip install -e ".[dev]"` nepoběží, dokud je nevyplníš. To souvisí s otázkou, zda generátor má dotazy.

## Hrubá osnova vlákna

1. **Seznámení** (hotovo).
2. **Brainstorming A až F** níže. Výstup je krátký seznam rozhodnutí, nic víc.
3. **Úprava docs podle rozhodnutí:** kap. 1, 6 a 9 ve `STRUCTURE`, `MANIFEST`, `.gitignore.tmpl`, šablona `create_files`. Bude to skript 21 a dávka 03.
4. **Kód:** nejdřív scaffold (funkce, pak tenký příkaz), potom kontrola před uploadem.
5. **Pomocníci a `export`**, pokud zbude kredit.
6. **Testy, README příkazů, CHANGELOG a vydání 0.1.0** pravděpodobně v dalších vláknech (kód, testy, dokumentace). Rozšíření podle podnětů z praxe a hlavní README také.

## Body brainstormingu a otázky

Je to agenda, ne dotazník. Navrhuji probírat blok po bloku, vždy s mým doporučením a jednou otázkou.

**A. Kde co žije**
* Mají nástroje fungovat po `pip install` bez klonu repozitáře (podle tvého scénáře asi ano)?
* Jedou do kola jen šablony a `MANIFEST` (varianta A), nebo i texty guide?
* Projdou tečkové soubory (`.gitignore.tmpl`) přes `package-data`? To je potřeba ověřit.

**B. Založení knihovny**
* Bere se jméno z názvu aktuální složky, z argumentu, nebo z obojího s kontrolou?
* Má generátor klást dotazy (popis, závislosti), nebo vše nechat jako `TODO(simplibs)`? Dotazy by udělaly kostru instalovatelnou hned. Moje doporučení pro 0.1.0 je bez dotazů, dotazy až později.
* Co vytvoří prázdné složky (`__DOC__`, `docs`)? Skript je může vytvořit, ale git je neuloží, což nevadí.
* Jak se chová na neprázdné složce (`--force`, `--dry-run`)? A `git init` jen na požádání?
* Rok v `LICENSE`: rok spuštění, nebo rok prvního vydání (otevřené v kap. 9)?

**C. Pracovní soubory v kořeni**
* Zůstanou `create_files.py` a `create_files_batch.txt` v kořeni s podtržítkem a na řádku v `.gitignore`? Pak by se pravidlo „v kořeni nic jiného“ změnilo na „nic jiného není v gitu“.
* Jak se tyto soubory přesně jmenují (s podtržítkem, nebo bez)? Mění se podle toho výchozí `BATCH_FILE` v šabloně.
* `__DOC__/_tools`: vytváří ho scaffold hned při založení?

**D. Kontrola před uploadem**
* Která položka „Ready for upload“ z kap. 8 se dá ověřit strojově a kterou musíš odškrtnout ty (zelené CI, skutečné datum, wheel s `py.typed`)? Výstup by byl seznam nálezů plus seznam k odškrtnutí.
* Jak označit záměrnou odchylku, aby ji kontrola příště nehlásila?
* Kolik kontrol patří do 0.1.0: jen to, co vytvořil scaffold (soubory, tokeny, `TODO`, `<…>`), nebo i tabulka z kap. 7 (`check_project`)?
* Kontrola kódu v README a odkazů mezi README: do 0.1.0, nebo až po podnětech z praxe?

**E. Pomocníci**
* Které nástroje chceš (unpack, patch, zip, export) a v jaké podobě? Doporučení z Handoutu 6 je jeden zdroj a z něj vygenerovaný samostatný soubor.
* Co s dvěma kopiemi `_create_code_zip.py`?

**F. Vrstvy a rozsah**
* Co znamenají `logic/`, `cli/` a `tools/` a jak se jmenují příkazy (návrh: `new`, `check`, `unpack`, `patch`, `zip`, `export`)?
* Knihovna je bez závislostí, tedy bez `simplibs-exception`. Chceme výjimku z pravidla o kartách v guide kódu? A kdy se píšou testy: v tomto vlákně, nebo ve vlákně testů?

Když neřekneš nic, začneme blokem **A**, protože na něm závisí cesty ve všech ostatních. První otázka by byla: mají nástroje fungovat i bez klonu repozitáře?

Plán mohu také uložit do souboru, kdybys ho chtěl mít po ruce.


# Dotaz:

Super a ted yklidně i plán ulož do spuboru ať ho mám při rudce :-)
A tedy rovnou se můžeme vrhnout na blok A :-)

# Claude:

Plán je uložený v `PLAN_SRC_THREAD.md`. U každého bloku je řádek **Rozhodnuto**, který budeme vyplňovat.

## Blok A: kde co žije

Zkusil jsem si v sandboxu postavit malý balíček s šablonami a sestavit kolo. Zjistil jsem tohle:

* **Šablony se do kola dostanou** přes `package-data` v `pyproject.toml`.
* **Tečkové soubory ne.** Vzor `templates/**/*` vynechá `.gitignore.tmpl` a `.gitattributes.tmpl`, takže po `pip install` by scaffold neměl co zkopírovat. Pomůže dvojice vzorů `["templates/**/*", "templates/**/.*"]`. Zkoušel jsem to se setuptools 68, ne s 77+, takže to na tvém stroji ještě jednou ověříme (`pip wheel . --no-deps` a `python -m zipfile -l`).

Tvůj scénář „nainstaluju guide a spustím příkaz“ znamená, že šablony musí být v kole. Z toho vychází tři možnosti pro to, kde šablony fyzicky leží:

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Šablony a `MANIFEST` do `src/simplibs/guide/…/templates/`, texty zůstanou v `docs/`** | funguje po instalaci; jedna cesta pro nástroje; v `docs/` zůstanou jen texty | šablona a text, který ji vysvětluje, jsou od sebe, odkazy vedou přes složky |
| **2. Vše zůstane v `docs/`, do kola se zkopíruje při sestavení** | oblasti zůstanou pohromadě | složitější build, test musí hlídat, že kopie je aktuální |
| **3. Nástroje čtou jen z klonu repozitáře** | nejjednodušší | po `pip install` nic nezaložíš |

Doporučuji **možnost 1**. Když neřekneš nic, použiju ji. Šablony z `docs/<oblast>/templates/` by se přesunuly pod `src/`, skript 21 opraví odkazy a cesty v `MANIFEST.toml`. Texty guide v kole nepotřebujeme, dokud je žádný příkaz nebude vypisovat.

Jak to vidíš: nevadí ti, že šablony, které dnes žijí vedle svých guide (`docs/code/templates/` …), se přestěhují do `src/`?

# Dotaz:

SUper a díky moc :-)

A tedy souhlas s navrhnutým řešení (možnost 1) - to tak nějak původně i bylo v plánu a jen pro zjednodušení jsem si řekl že vše umístim do docs, a že teprvfe až budme vytvářet tyto logiky tak uvidíme co je potřeba přesunout do src složky - takže určitě vše to co potřebujeme pro tento proces by mě lo být v ní :-)

A ted yplán máme a tak se můžeme pustit do práce :-)

# Claude:

Díky, blok A je uzavřený: šablony, `MANIFEST` a to, co nástroje čtou, se přestěhují do `src/simplibs/guide/…/templates/`. Texty zůstanou v `docs/`. Rozhodnutí zapíšu do plánu spolu s dalšími bloky, ať neupravuju soubor po každé odpovědi.

## Blok B: založení knihovny

Začnu jménem, protože z něj se odvozují všechny tokeny (`NAME`, `IMPORT`, `UPPER`). Podle tvého scénáře stojíš ve složce `simplibs-extractor-html` s aktivním `.venv` a spustíš příkaz. Jméno už tedy ve složce je a nemusíš ho psát znovu.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Jméno vždy z názvu aktuální složky** | nic se nepíše, nejde se překlepnout | spuštění ve špatné složce založí špatnou knihovnu |
| **2. Jméno vždy jako argument** (`simplibs-guide new simplibs-extractor-html`) | explicitní, jde založit i z jiné složky | píšeš to, co už stojí v cestě |
| **3. Z názvu složky, volitelný argument ho přebije; příkaz ukáže odvozené `NAME`, `IMPORT`, `UPPER` a před zápisem chce potvrzení** | pohodlné a bezpečné, žádný překlep nepřejde | o jeden krok víc (jde vypnout přepínačem) |

Doporučuji **možnost 3**. Příkaz by navíc kontroloval, že jméno začíná `simplibs-`, a `IMPORT` by vznikl záměnou pomlček za podtržítka (`extractor_html`). Když neřekneš nic, použiju ji.

Sedí ti, že příkaz před zápisem ukáže odvozená jména a počká na potvrzení?

# Dotaz:

Super a díky moc :-)

A tedy souhlas s 3 možností - ted ykdyž se nepředá argument bere se z jména složky :-)

# Claude:

Rozhodnuto: jméno se bere z názvu složky, volitelný argument ho přebije a před zápisem se ukážou odvozená jména s potvrzením.

Další bod bloku B je, jak se doplní to, co generátor z názvu odvodit neumí: **popis knihovny** (`ABOUT`) a **závislosti**. Tady se pojí dvě věci. Dnes mají `pyproject.toml` i README značky `TODO(simplibs)` a `pyproject` má záměrně neplatné `dependencies`, takže `pip install -e ".[dev]"` nepoběží, dokud je nevyplníš. Podle guide to tak má být, aby zapomenuté pole bylo hlasité.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Žádné dotazy, vše zůstane jako `TODO(simplibs)`** | nejjednodušší kód a testy; chování je vždy stejné; kontrola před uploadem najde, co zbylo | kostra se nedá hned nainstalovat, dokud nevyplníš závislosti |
| **2. Interaktivní dotazy (popis, závislosti)** | kostra je hned instalovatelná | dotazy se špatně testují a špatně spouštějí z AI nebo skriptu; musí se hlídat prázdné odpovědi |
| **3. Volitelné přepínače** (`--about "…"`, `--dep simplibs-anchor`), bez nich zůstane `TODO` | jeden kód pro člověka i skript; nic se neptá; dá se přidat později, aniž se změní výchozí chování | víc argumentů v `cli` |

Doporučuji **možnost 1** pro `0.1.0`. Možnost 3 se k ní dá později přidat bez rozbití čehokoli. Když neřekneš nic, použiju možnost 1.

Souhlasíš, že v `0.1.0` generátor nic nedoplňuje a vše nechává jako `TODO(simplibs)`?

# Dotaz:

Super a ted yzde bych také vybral možnost 1 - přeci jenom styl práce na knihovně probýhá tak, že nejprve vytvoříme kody, testy a dokumentaci, a pak ti předám ty soubory a ty mi je dopíšeš - takže ruční vyplňování předem pro mě není zajímavé, protože v tu chvíli byc musel vymýšlet já obsah - a tam ted yzatím nejsme a možná ani nebudem - takže možnost 1 dává perfektní smysl :-)

# Claude:

Rozhodnuto: v `0.1.0` generátor nic nedoplňuje a vše nechává jako `TODO(simplibs)`. Doplňování obsahu zůstává na tobě a na mně po dokončení kódu, testů a dokumentace.

Další bod bloku B je, co se stane, když ve složce už něco je. Ve tvém scénáři složka nikdy není úplně prázdná, protože už v ní stojí `.venv` a často i `.git`. Příkaz tedy musí umět pracovat s tím, co tam bylo před ním.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Odmítne, pokud je ve složce cokoli kromě `.venv` a `.git`** | nemůže nic přepsat | nejde ho pustit znovu (např. po smazání jednoho souboru); i `README.md` z GitHubu ho zastaví |
| **2. Zapíše jen to, co ještě neexistuje; existující soubory přeskočí a vypíše je; `--force` přepíše** | bezpečné opakované spuštění, které doplní chybějící; nic nepřijdeš | existující soubor se starým obsahem se tiše nezmění (vypíše se, ale musíš si ho všimnout) |
| **3. Jako 2, ale při existujícím souboru s jiným obsahem než šablona vypíše upozornění „liší se“** | vidíš, co se rozchází, aniž by se cokoli přepsalo | víc logiky a víc testů |

Doporučuji **možnost 2**: `--dry-run` vždy jen vypíše, co by se stalo, a `--force` je jediná cesta k přepsání. `.venv` ani `.git` se nikdy nevytvářejí a `git init` v `0.1.0` není. Porovnání obsahu z možnosti 3 se dá přidat později do kontroly před uploadem, kde to patří. Když neřekneš nic, použiju možnost 2.

Sedí ti, že příkaz existující soubory přeskočí a přepíše je jen s `--force`?

# Dotaz:

Super a souhlas s 2.

# Claude:

Rozhodnuto: existující soubory se přeskočí, přepíše je jen `--force`, `--dry-run` jen vypíše, co by se stalo, a `.venv` ani `.git` se nevytvářejí.

Posledním bodem bloku B je **rok v `LICENSE`**. Je to token `YEAR`, který generátor musí něčím naplnit. Obvykle se v licenci uvádí rok prvního zveřejnění. Jsem ale jen informovaný, ne právník, a pro MIT licenci jde hlavně o to, aby tam nějaký rok stál.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Rok spuštění příkazu** (z hodin počítače) | žádný zásah, `LICENSE` zůstane „shodná ve všech knihovnách“ kromě roku | knihovna dokončená v dalším roce má rok o jedna starší |
| **2. Zástupný `TODO(simplibs)`, doplní se při vydání** | rok je vždy rokem zveřejnění | `LICENSE` přestane být hotový soubor a při vydání se musí ručně upravit |
| **3. Rok spuštění a kontrola před uploadem upozorní, když se liší od roku v nadpisu `CHANGELOG`** | automatické plus hlídání; vidíš rozdíl a rozhodneš, zda jde o záměr | trochu víc logiky v kontrole |

Doporučuji **možnost 3**, protože rok se doplní sám, ale rozdíl se nikdy neztratí. Tvé knihovny vznikají během dnů, takže rozdíl bude vzácný. Když neřekneš nic, použiju možnost 3.

Souhlasíš s rokem spuštění a s upozorněním při kontrole před uploadem?

# Dotaz:

Super a také souhlas  :-)

# Claude:

Rozhodnuto: `LICENSE` dostane rok spuštění a kontrola před uploadem upozorní na rozdíl proti roku v nadpisu `CHANGELOG`. Tím je blok B uzavřený.

## Blok C: pracovní soubory v kořeni

Chceš, aby `create_files.py` a `create_files_batch.txt` byly pevnou součástí každé knihovny, ležely v kořeni a nešly do gitu. Zbývá domluvit jména a umístění, protože z toho plynou tři konkrétní změny v guide:

* řádek v `.gitignore.tmpl`,
* změna pravidla „při uploadu v kořeni nic jiného“ (kap. 1 a 6 `STRUCTURE`) na „v gitu nic jiného“,
* výchozí `BATCH_FILE` v šabloně skriptu (dnes `batch.txt`).

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Kořen, s podtržítkem: `_create_files.py` a `_create_files_batch.txt`** | seřadí se nahoru a jsou hned po ruce; podtržítko už v guide znamená „pracovní, neopouští knihovnu“ (`_validations`, `_common`, `_create_code_zip.py`); `.gitignore` stačí jeden vzor `/_create_files*` | kořen má na disku dvě položky navíc |
| **2. Kořen, bez podtržítka** | přesně tvá dnešní jména | vypadají jako součást projektu, a přitom jsou ignorované; jinak se píšou než ostatní pracovní soubory |
| **3. Zůstanou v `__DOC__/`** | kořen je čistý a pravidlo z guide se nemění | každé použití je o krok dál, což je přesně to, co chceš zjednodušit |

Doporučuji **možnost 1**. Zip, který přeskakuje to, co je v `.gitignore`, je navíc nebude zbytečně předávat dál. A kdyby ti někdy překážely, dají se kdykoli přesunout do `__DOC__/`. Když neřekneš nic, použiju ji.

Sedí ti jména `_create_files.py` a `_create_files_batch.txt` v kořeni?

# Dotaz:

Super a souhlas a názvy sedí :-)

# Claude:

Rozhodnuto: `_create_files.py` a `_create_files_batch.txt` leží v kořeni, jsou ignorované v `.gitignore` jedním vzorem `/_create_files*` a výchozí `BATCH_FILE` v šabloně se změní na `_create_files_batch.txt`. Změny v guide (kap. 1 a 6, `.gitignore.tmpl`, šablona skriptu) půjdou do skriptu 21.

Poslední bod bloku C je složka **`__DOC__/_tools`**. Má v sobě ležet to, po čem sáhneš místo terminálu: zip bez věcí z `.gitignore`, patch a unpack. Co přesně tam bude, se rozhodne v bloku E. Teď jde jen o to, kdy a jak složka vznikne.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Scaffold složku vytvoří a naplní samostatnými nástroji, které v dané verzi guide existují** | po založení máš vše po ruce; stejné pravidlo „existující se nepřepíše“ jako u ostatních souborů | v `0.1.0` bude složka zpočátku skoro prázdná, než přibudou nástroje z bloku E |
| **2. Scaffold vytvoří jen prázdnou složku, nástroje se do ní vloží zvláštním příkazem** (`export`) | scaffold zůstane malý | po založení musíš pustit ještě jeden příkaz, což jde proti zjednodušení |
| **3. Scaffold složku nevytváří** | nejméně kódu | `__DOC__/_tools` si zakládáš ručně, přesně jako dnes |

Doporučuji **možnost 1**: scaffold udělá `__DOC__/` i `__DOC__/_tools/` a zkopíruje tam, co aktuální verze guide umí. Protože je `__DOC__` v `.gitignore`, na prázdnou složku se nic nevztahuje a přibývání nástrojů v dalších verzích guide nic nerozbije. Když neřekneš nic, použiju možnost 1.

Souhlasíš, že scaffold vytvoří `__DOC__/_tools` a naplní ho nástroji, které ta verze guide obsahuje?

# Dotaz:

Super a tedy souhlas s tím že uděláme pak i obsah pro tuto složku, a ted yjen to na to připrav aby se dalo předsta co vše se tam má vytvořit. Tedy až si sesumírujeme co tam patří a vytvoříme ty kody v podobě jak je tam chceme tak doděláme i to aby se tam přidávali - takže zatím stačí jen na to myslet avytvořit tomu prostředí aby se nám to pak dobře přidalo  :-)

# Claude:

Rozhodnuto: scaffold vytvoří `__DOC__/` i `__DOC__/_tools/` a naplnění necháme na dobu po bloku E. Teď jen připravíme místo, kam se nástroje snadno přidají. Podle Handoutu 6 umí `MANIFEST` stav `pending`, který se přeskočí. Nástroje se tak do něj dají zapsat s cílem `__DOC__/_tools/…` a zapnou se přepnutím stavu, aniž by se musel měnit kód. Tím je blok C uzavřený.

## Blok D: kontrola před uploadem

Začnu rozsahem pro `0.1.0`. Návrh je, že každá kontrola je jedna funkce, která vrací seznam nálezů. Výpis do terminálu a návratový kód (0 nebo 1) jsou tenká vrstva nad ní. Kontroly se pak přidávají po jedné a rozsah není nutné rozhodnout napořád.

| Možnost | Co kontroluje | Výhoda | Nevýhoda |
|---|---|---|---|
| **1. Jen navázání na scaffold** | soubory z `MANIFEST` existují; kopie (`.gitignore`, `.gitattributes`, `tests.yml`) se shodují se šablonou; nezbylo `TODO(simplibs)`, `@@…@@`, `<…>` ani `<!--` v README | nejmenší a nejlépe testovatelný základ; kryje přesně to, co scaffold předpřipravil | nepozná nesoulad mezi soubory |
| **2. Jako 1 plus shoda levných faktů** | navíc verze (`pyproject` a nadpis `CHANGELOG`), verze Pythonu na všech místech, rok v `LICENSE` proti `CHANGELOG` (to už jsme rozhodli) | zachytí nejčastější drobné chyby, a stále jde o jednoduché porovnání textu | trochu víc kódu a testů |
| **3. Jako 2 plus celá tabulka z kap. 7** | navíc závislosti proti importům, jména chyb v kódu, README a `CHANGELOG`, `__all__` proti README a `test_public_api.py`, odkazy a kotvy, zrcadlení `tests/` | úplná kontrola | v prvním vydání je to příliš; vyžaduje čtení kódu a Markdownu |

Doporučuji **možnost 2**: je malá, ale zahrnuje kontrolu roku, kterou už jsme zvolili. Kontroly z možnosti 3 se přidají po jedné později a zobecněný `check_docs.py` jim dá základ. Když neřekneš nic, použiju možnost 2.

Souhlasíš s rozsahem 2 pro `0.1.0`?

# Dotaz:

Super a souhlas s 2 :-)

# Claude:

Rozhodnuto: rozsah kontroly pro `0.1.0` je soubory z `MANIFEST`, shoda kopií se šablonou, nezbylé značky (`TODO(simplibs)`, `@@…@@`, `<…>`, `<!--`) plus levná shoda faktů (verze, verze Pythonu, rok v `LICENSE` proti `CHANGELOG`). Každá kontrola je jedna funkce, která vrací seznam nálezů.

Další bod bloku D je **záměrná odchylka**. Kontrola nic neopravuje, jen vypíše, co našla, a ty posoudíš, zda jde o záměr, nebo chybu. Otázka je, co se stane při dalším spuštění, když nález uznáš jako záměr. Například knihovna s jinou verzí Pythonu v jednom místě, nebo `<…>` v README, který tam má být.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Bez mechanismu: nález se vypíše pokaždé a rozhodneš znovu** | nejjednodušší; nic navíc k udržování; u kontroly pouštěné jednou před uploadem je to přijatelné | stejný záměrný nález vidíš při každém spuštění |
| **2. Značka přímo v souboru** (např. komentář `simplibs-check: ignore`) | odchylka je vidět na místě, kde je | funguje jen pro nálezy uvnitř textu, ne pro chybějící soubor nebo neshodu verzí; značka v README vypadá divně |
| **3. Seznam výjimek na jednom místě** (např. v `pyproject.toml`, každá se stabilním ID nálezu a důvodem) | funguje pro všechny druhy nálezů; důvod je zapsaný | musí existovat stabilní ID nálezů, a šablona `pyproject` by dostala další sekci |

Doporučuji **možnost 1** pro `0.1.0`. Ať je nález navržený tak, aby měl stabilní ID (jméno kontroly a cesta), a možnost 3 se pak dá přidat později, aniž by se změnil formát výstupu. Při rozsahu z možnosti 2 budou záměrné odchylky vzácné. Když neřekneš nic, použiju možnost 1.

Souhlasíš, že v `0.1.0` mechanismus výjimek není a nález se vypíše pokaždé?

# Dotaz:

Super a souhlas s 1 :-)

# Claude:

Rozhodnuto: v `0.1.0` není mechanismus výjimek a záměrný nález se vypíše pokaždé. Nález ale dostane stabilní ID (jméno kontroly a cesta), aby se výjimky daly přidat později.

Další bod bloku D je **tvar výstupu**. Chtěl jsi, aby kontrola vypsala nálezy a zároveň seznam bodů, které musíš odškrtnout sám (zelené CI, skutečné datum, wheel s `py.typed` a podobně). Zbývá domluvit, jak se ty dvě části spojí.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Jen nálezy, návratový kód 0 nebo 1** | nejjednodušší; kontrola dělá jen to, co umí ověřit | ruční body si musíš pamatovat nebo hledat v guide |
| **2. Nálezy a pod nimi vždy stejný seznam ručních bodů; návratový kód se řídí jen nálezy** | po ruce je všechno a nic se neptá, takže jde pouštět i ze skriptu; seznam je ve stejné podobě pokaždé | seznam se vypíše i tehdy, když už jsi ho odškrtl |
| **3. Jako 2, ale interaktivně se ptá na každý bod (ano/ne)** | skutečné odškrtávání | nejde pouštět neinteraktivně; musí se řešit, co znamená „ne“ |

Doporučuji **možnost 2**. Seznam ručních bodů vezmu z kapitoly „Ready for upload“ (kap. 8 `STRUCTURE`) a vyberu jen ty, které kontrola ověřit neumí. Před psaním kódu ti ho ukážu ke schválení. Když neřekneš nic, použiju možnost 2.

Souhlasíš s výstupem ve tvaru nálezy plus pevný seznam ručních bodů?

# Dotaz:

Super a tedy také souhlas s 2 :-)

# Claude:

Rozhodnuto: výstup kontroly je nálezy plus pevný seznam ručních bodů z kap. 8 a návratový kód se řídí jen nálezy. Tím je blok D uzavřený. Kontrola kódu v README a odkazů mezi README z toho vyplývá jako odložená, protože patří do rozsahu 3 z předchozí otázky a přidá se po jedné, až přijdou podněty z praxe.

## Blok E: pomocníci

Chceš každý nástroj ve dvojí podobě: jako příkaz v terminálu a jako samostatný soubor v `__DOC__/_tools`, po kterém sáhneš bez terminálu. Mezi tím je jedno skutečné napětí. Guide kódu chce atomizované soubory (jedna funkce, jeden soubor, kotvy, `_validations`), kdežto samostatný skript musí být jeden soubor bez importů z knihovny. Tady musí logika žít jen na jednom místě, jinak se obě podoby rozejdou.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Zdrojem je samostatný skript** (jeden soubor, jen standardní knihovna, v `templates/scripts/`); příkaz ho jen spustí z kola a `export` ho zkopíruje do `__DOC__/_tools` | jeden zdroj; jsou to přesně skripty, které dnes používáš (`create_files`, `patch`); nejmenší logika | kód skriptů není atomizovaný podle guide; pokrytí a testy se řeší spouštěním skriptu v `tmp_path` |
| **2. Zdrojem je atomizovaná logika v `logic/`**; `export` z ní vygeneruje jeden soubor | kód je podle guide a testuje se jako zbytek knihovny | generátor, který slučuje moduly do jednoho souboru, je nejobtížnější část; nutný test „vygenerované = uložené“ |
| **3. Dvě samostatné implementace** (atomizovaná pro příkaz, skript pro tebe) | každá je nejjednodušší ve svém světě | dva zdroje pravdy, drift |

Doporučuji **možnost 1** pro `0.1.0`. Skripty jsou tím nejméně rizikovým místem, kde guide nepotřebuje atomizaci, a výjimku lze zapsat do guide kódu stejně jako výjimku bez `simplibs-exception`. Scaffold a kontrola (to hlavní) se atomizovaně napíšou podle guide. Možnost 2 se dá zvážit později, pokud skriptů přibude. Když neřekneš nic, použiju možnost 1.

Sedí ti, že zdrojem pomocníků jsou samostatné skripty a atomizovaná logika je jen pro scaffold a kontrolu?

# Dotaz:

Super a díky, a ted yještě asi se pořádně rozhodneme až to budeme řešit podle konkrétních nástrojů - s tím že pokud se bude jednat jen o podobé skripty jako je třeba tento kterým vytvářím zip soubory:

```

from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED


def create_code_zip() -> None:
    source = Path(__file__).resolve().parent
    destination = source / f"{source.name}.zip"
    script = Path(__file__).resolve()

    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        for path in source.rglob("*"):
            if not path.is_file():
                continue

            if "__pycache__" in path.parts:
                continue

            if path.suffix == ".pyc":
                continue

            if path.resolve() in (script, destination):
                continue

            archive.write(path, path.relative_to(source))

    print(f"ZIP created: {destination}")


if __name__ == "__main__":
    create_code_zip()
```

A který jen nově bude vylučovat vše co je v .gitignore, tak aby mi vytvářel zip jen s tím co jde na github - a tedy je otázka co je pro teakovéto věci lepší. Ale asi zatím můžeme to brát hajako tu první možnost a uvidéme až to budeme řešit :-)

# Claude:

Rozhodnuto předběžně: pomocníci vycházejí ze samostatných skriptů (možnost 1) a definitivně se to potvrdí u konkrétních nástrojů. Atomizovaná logika zůstává jisté pro scaffold a kontrolu.

K tvému zip skriptu: jediná nová věc je vynechání toho, co ignoruje `.gitignore`. Samotná složitost je v tom, jak ignorování přečíst, a to rozhodneme až u něj:

* **`git ls-files --cached --others --exclude-standard`** má správné chování (vzory, výjimky `!`, vnořené `.gitignore`) a nepotřebuje žádnou knihovnu, jen nainstalovaný git. Pokud složka není git repozitář, nefunguje.
* **Vlastní čtení `.gitignore`** funguje bez gitu, ale pravidla ignorování jsou rozsáhlejší, než vypadají. Hotová knihovna by byla závislost, což skripty nechtějí.

Zatím se přikláním k první variantě s tím, že skript při chybějícím gitu srozumitelně skončí. Dvě kopie `_create_code_zip.py` (`docs/readme/`, `docs/tests/`) jsem neotevřel, sloučíme je, až se k nim dostaneme.

Pokud scaffold sám vloží skripty do `__DOC__/_tools`, `export` jako samostatný příkaz v `0.1.0` skoro nemá co dělat. Hodil by se až na obnovení nástrojů ve starší knihovně. Doporučuji tedy pro `0.1.0` tuto sadu:

| Nástroj | Podoba | Stav |
|---|---|---|
| `create_files` (rozbalení dávky) | skript v kořeni (`_create_files.py`), už rozhodnuto | šablona existuje |
| `patch` | skript v `__DOC__/_tools` | šablona `patch.py.tmpl` existuje |
| `zip` | skript v `__DOC__/_tools` | k vytvoření podle tvého kódu s vynecháním `.gitignore` |
| `export` | příkaz pro obnovu nástrojů ve starší knihovně | odloženo po `0.1.0` |

Když neřekneš nic, použiju tuto sadu.

Souhlasíš, že v `0.1.0` jsou tři skripty (`create_files`, `patch`, `zip`) a `export` přijde později?

# Dotaz:

Super a tedy patch (patch.py.tmpl) asi ani není třeba protože to by mělo být přístupné z docs souborů guide knihovny a je ted yzbytečné aby to bylo v každé nové knihovně, takže zatím je zde jen ten skript pro zip a uvidíme zda se objeví ještě něco dalšího :-)

# Claude:

Rozhodnuto: `patch` se do nových knihoven nezakládá. Zůstává jako šablona v guide, ze které ti ho píšu já, a v `__DOC__/_tools` bude zatím jen skript pro zip. Z toho plyne drobnost: šablona `patch.py.tmpl` nemusí do `src/`, protože ji scaffold nikdy nekopíruje. Zůstane v `docs/structure/templates/scripts/`. Do `src/` se přesune `create_files.py.tmpl`, který scaffold kopíruje do kořene.

Jedna věc se u zip skriptu změní oproti tvé ukázce. Ten dnes zabalí složku, ve které leží (`Path(__file__).parent`). V `__DOC__/_tools/` by tak zabalil jen `_tools`, a ne celou knihovnu. Skript musí najít kořen knihovny jinak:

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Pevně o dvě úrovně výš** (`parents[2]`) | nejjednodušší; sedí, protože umístění určuje scaffold | přestane fungovat, když soubor přesuneš |
| **2. Hledá nahoru první složku s `pyproject.toml`** | funguje, odkud ho spustíš nebo kam ho přesuneš; jasná chyba, když nenajde | pár řádků navíc |
| **3. Kořen se zadává argumentem, výchozí je aktuální složka** | explicitní | musíš ho spouštět ze správné složky; to je přesně to, co chceš zjednodušit |

Doporučuji **možnost 2**, protože `pyproject.toml` má každá knihovna a je nezaměnitelný. Když skript nic nenajde, vypíše srozumitelnou chybu. Když neřekneš nic, použiju ji.

Souhlasíš, že zip skript hledá kořen podle `pyproject.toml`?

# Dotaz:

Skript se používá pro tyto způsoby:
V kořeni zabaluje celou knihovnu ale bez toho co je v gitignore - a tedy __DOC__ je v gitignore a tedy nemá být v zipu.
Dále ho pak umísťuji když potřebuji do docs, src a test složky adělám si menší zipi pro konrétní potřeby - takži by měl vždy vycházet z místa umístění  - a tedy co mě napadlo že by hledal .gitignore soubor z úrovně kde je a šel výše - a třeba do 10 úrovní a pak by vypsal že ho nenašel, a tedy buď bych byl v kořeni a gitignore bude mít při ruce hned a nebo bude v docs tests nebo src složek a zde se k němu postupně probublá :-)

# Claude:

Rozhodnuto: zip skript zabalí složku, ve které leží (v kořeni celou knihovnu, v `docs`, `src` nebo `tests` jen ji). `.gitignore` hledá od svého umístění směrem nahoru nejvýš 10 úrovní a když ho nenajde, srozumitelně to vypíše. Kořen podle `pyproject.toml` tedy nepotřebuje.

Jedna věc k tomu: vzory v `.gitignore` se vztahují ke složce, ve které ten soubor leží, ne ke složce skriptu. Když je skript v `docs/` a `.gitignore` v kořeni, vzor `/__DOC__` se musí porovnávat s cestou měřenou od kořene. Skript to musí počítat, jinak by `docs.zip` vynechal něco jiného, než zamýšlíš.

Teď zbývá, jak se pravidla z `.gitignore` přečtou.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Přes `git ls-files --cached --others --exclude-standard`** | git zná všechna pravidla a vnořené `.gitignore`; vyhledávání nahoru není potřeba | před `git init` nefunguje a vyžaduje nainstalovaný git |
| **2. Vlastní čtení s omezenou sadou vzorů, hledání nahoru do 10 úrovní podle tvého nápadu** | funguje bez gitu i před `git init`, bez závislosti; sedí na tvou představu | umí jen vzory, které jsme vybrali (komentáře, `*.ext`, `složka/`, `/kotvené`, `!výjimka`); jiný vzor by se musel doplnit |
| **3. Kombinace: git, když je dostupný a složka je repozitář, jinak vlastní čtení** | vždy nejpřesnější možný výsledek | dvě cesty kódu a dvojí testy |

Doporučuji **možnost 2**. `.gitignore` je ve všech knihovnách stejný (je to kopírovaný soubor z šablony), takže omezená sada vzorů stačí. Při testech by se ověřilo, že skript zvládne každý řádek `.gitignore.tmpl`. Kdyby se do `.gitignore` někdy dostal vzor, který nezná, vypíše varování místo toho, aby ticho zabalil víc, než měl. Když neřekneš nic, použiju možnost 2.

Souhlasíš s vlastním čtením `.gitignore` a s varováním u neznámého vzoru?

# Dotaz:

Super a tedy ještě mě napadlo že bychom mohli udělat ho dinamicky - ted yže dinamicky budeme vytvářet gitigniore soubor, a tedy již budeme mít definované co chceme vyřadit, a tedy že ten skript pro zip by do gitignore chodit nemusel a jen bychom i pro něj definovali pravidla která by byla podobně deterministická a ted yvše by si nesl v sobě a nemusel by nic hledat - he to sice malé zdvojeníí a ztrácíme možnost po rozšížení gitu automatickou aktalizaci - ale zas eje to skript který leží ve složce _tools a ted ykdž se rozšíří gitignore dá se to udělat i v tom skriptu a dodat další podmíánku - a ted yzd si myslím že je to ospravedlnitzelný a možná i lepší cesta - co ty na to? Co bys mi poradil?

# Claude:

Poradil bych ti jít touhle cestou, protože ji považuju za lepší než čtení `.gitignore`. Ověřil jsem si to na `.gitignore.tmpl`.

Šablona obsahuje jen názvy složek (`.venv/`, `__DOC__/`, `dist/`), názvy souborů (`.env`, `.coverage`) a přípony nebo masky (`*.pyc`, `*.egg-info/`, `*.zip`). Žádný vzor není ukotvený ke kořeni ani nemá výjimku `!`. Skript proto nepotřebuje pravidla `.gitignore` vykládat. Stačí mu zkontrolovat, zda některá část cesty odpovídá názvu nebo masce (`fnmatch`). To odpadá:

* hledání `.gitignore` do 10 úrovní nahoru,
* počítání cest vůči kořeni (problém, který jsem zmiňoval u `docs/`),
* varování u neznámého vzoru.

Skript je tak kratší, funguje stejně z kteréhokoli místa a nezávisí na `git`.

| | Vlastní seznam ve skriptu | Čtení `.gitignore` |
|---|---|---|
| Kód | pár řádků, žádný parser | parser, hledání nahoru, kotvení |
| Chování | vždy stejné, na každém místě | závisí na tom, kde skript leží |
| Nevýhoda | dva seznamy, které se mohou rozejít | žádná, ale víc kódu |

Zdvojení je skutečné riziko, ale malé, protože `.gitignore` je podle guide kopírovaný soubor, stejný ve všech knihovnách. Doporučuji ho krýt dvěma pojistkami:

1. **Test v guide**, který ověří, že seznam ve skriptu odpovídá vzorům v `.gitignore.tmpl` (dva soubory ve stejné knihovně, test je levný).
2. **Kontrola před uploadem** už hlídá, že `.gitignore` v knihovně se shoduje se šablonou. Když ho tedy někdo upraví, zjistíš to.

Je tu jedna výjimka: komentář v šabloně dovoluje u `*.zip` řádek zakomentovat, pokud zip patří knihovně. Skript by pak vynechával `*.zip` navzdory tomu. Je to vzácný případ a v `__DOC__/_tools` ten skript sám nevyrábí zip, který by patřil knihovně, takže to nevadí, ale zapíšeme to do komentáře ve skriptu.

K seznamu přidám tři věci, které `.gitignore` nemá nebo se k nim přidají:

* `.git/` (git ho nikdy neukládá, ale zip ano, pokud ho nevynecháme),
* `_create_files*` (nový vzor z bloku C),
* samotný skript a výsledný zip (to už dělá tvůj kód).

Když neřekneš nic, použiju vlastní seznam ve skriptu s testem proti `.gitignore.tmpl`.

Souhlasíš, že zip skript nese vlastní seznam vyloučeného a v kořeni neřeší `.gitignore`?

# Dotaz:

Souhlas a tedy půjdem touto cestou :-)

# Claude:

Rozhodnuto: zip skript nese vlastní seznam vyloučeného (včetně `.git/` a `_create_files*`), `.gitignore` nečte a test v guide hlídá shodu seznamu s `.gitignore.tmpl`. Tím je blok E uzavřený. Sada nástrojů pro `0.1.0` jsou dva skripty: `_create_files.py` v kořeni a zip skript v `__DOC__/_tools`. Dvě staré kopie `_create_code_zip.py` v `docs/readme/` a `docs/tests/` pak nahradí tento jeden nástroj, což zapíšu do skriptu 21.

## Blok F: vrstvy a jména

Po dnešních rozhodnutích se obraz zjednodušil. V kostře jsou `logic/`, `tools/` a `cli/`, ale pomocníci jsou samostatné skripty, které scaffold jen kopíruje. Ty tedy žijí v `templates/scripts/` a nic dalšího na ně nezbývá. V `0.1.0` jsou jen dva příkazy: založení knihovny a kontrola před uploadem.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. `logic/` (scaffold, kontroly), `cli/` (tenký vstup), `templates/`; prázdná `tools/` se smaže** | každá složka má jasný účel; nic zbytečného | kostra se mění oproti dnešní (smazat jednu prázdnou složku) |
| **2. Totéž, `tools/` zůstane vyhrazená pro pozdější nástroje** | nemusí se nic mazat | prázdná složka s nejasným významem, i když už víme, že nástroje jsou skripty |
| **3. `tools/` převezme scaffold a kontroly (ty jsou „nástroje“), `logic/` drží společné funkce** | využití všech tří složek | rozlišení `logic` a `tools` je umělé a hůř se vysvětluje |

Doporučuji **možnost 1**. Jména příkazů by byla `new` (založení) a `check` (kontrola), entry point podle guide `simplibs-guide = "simplibs.guide.cli:run_cli"`, která vrací návratový kód. Když neřekneš nic, použiju ji.

Souhlasíš s složkami `logic/`, `cli/` a `templates/` a se smazáním prázdné `tools/`?

# Dotaz:

Super a tedy souhlas - ta struktura src byla jen hrubý odhad a tedy mělo by v ní být jen to co dává smysl a tedy rozhodně nemusí být v té podobě ale tak jak to bude třeba :-)

# Claude:

Rozhodnuto: `src/` bude obsahovat jen to, co dává smysl, tedy zatím `logic/`, `cli/` a `templates/`, a podoba se upraví podle skutečných potřeb.

Zbývá bod, který jsem označil jako výjimku z pravidel guide kódu. Kap. 7.6 říká, že každá knihovna po `exception` vyhazuje chyby přes `simplibs-exception`. `simplibs-guide` je ale na úrovni 00 a nemá žádné závislosti, takže tuto cestu nemá. Chyby vznikat budou (existující soubor, neplatné jméno knihovny, nenalezená šablona) a mají být srozumitelné, ne jen `ValueError` bez vysvětlení.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Vlastní malá základní chyba `GuideError`; každá chyba má svůj `raise_…` v `_validations/`, zprávu skládá z polí co / hodnota / očekáváno / jak opravit jako prostý text** | zůstává bez závislostí; styl „chyba je přítel“ i rozvržení souborů se dodrží; `cli` chytá jednu třídu, vypíše zprávu a vrátí kód 1 | jednoduchý vlastní mechanismus místo karty z `simplibs-exception` |
| **2. Závislost na `simplibs-exception`** | plná karta a jednotný vzhled | knihovna přestane být bez závislostí; nástroj na zakládání knihoven by při instalaci tahal další knihovny, jejichž pravidla sám definuje |
| **3. Jen standardní výjimky (`FileExistsError`, `ValueError`…) s vlastním textem** | nejmíň kódu | zprávy se skládají všude zvlášť a nejde chytat jednu třídu |

Doporučuji **možnost 1**. Do guide kódu se přidá jedna věta v 7.6: úroveň 00 žádnou knihovnu předtím nemá, proto si definuje vlastní základní chybu s prostým textem a zbytek pravidel (raisery v `_validations/`, jména chyb) platí. Když neřekneš nic, použiju možnost 1.

Souhlasíš s vlastní základní chybou `GuideError` a jednou větou o výjimce v 7.6?

# Dotaz:

Super a souhlas s 1 je to pomocná neběhová knihovna tdy je úpln v pořádku že si vš bude řešit sama a po svém a klidně stučněji - tak nějak zde budou výjimky hlavně účelové pro cli a tedy určitě zachovaj vlídnost stylu výjimka je přítel - etdy i nápovědu jak chybu odstranit, či co dál, ale udělej to vše knihovně  anjeím potřebám na míru :-)

# Claude:

Rozhodnuto: `simplibs-guide` si výjimky řeší sama a na míru. Základní chyba `GuideError` a jednotlivé `raise_…` v `_validations/` zůstanou stručné a účelové pro `cli`, každá zpráva ale bude říkat, co se stalo, a poradí, jak chybu opravit nebo co dál. Do guide kódu přidám jednu větu o výjimce v 7.6 (úroveň 00 má vlastní chyby).

Zbývá poslední otázka bloku F: **kdy se píšou testy a kolik vláken budeme potřebovat**. Standardní postup je kód, testy a dokumentace ve třech vláknech. Tady bychom ho mohli zachovat, protože testy nástroje budou prvním skutečným použitím guide testů pro druh „tools“, který zatím popsaný není. Z toho plyne, že cestou pravděpodobně doplníme i `docs/tests/`.

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **1. Tři vlákna jako u ostatních knihoven: toto = docs úpravy a kód, příští = testy, další = README a vydání** | zachová osvědčený postup; kredit se neprodlužuje; testy se píšou nad hotovým kódem a odhalí mezery v guide testů | do vydání je dalších několik vláken |
| **2. Testy hned po každé části kódu v tomto vlákně** | chyba se najde hned po napsání | vlákno se protáhne a zdraží každý dotaz |
| **3. Kód v tomto vlákně, testy a dokumentace dohromady v dalším** | méně vláken | dlouhé vlákno, které míchá dva různé druhy práce |

Doporučuji **možnost 1**. V tomto vlákně uděláme úpravy docs podle všech dnešních rozhodnutí (skript 21 a dávka 03) a kód scaffoldu a kontroly. Příště testy, potom dokumentace a vydání. Když neřekneš nic, použiju ji.

Souhlasíš s rozdělením do tří vláken?

# Dotaz:

Super a díky a tedy zde si mslím že to můžeme dělat vše v tomto vláknu - tak nějak to rozdělení na tří vlákna má smysl jen v případech kdy dělám eknihovnu s kodem tedy obsahuje hodně logiky - a to nebude případ této - tedy souborů bude obsahovat asi dosta, ale to bude jen oběmově, logiky bude oproti jiným méně, a tedy i testy zvládnem asi zde - no uvidíme, klidně můžeš nějprve logiku a pak testy  - a s dokumentací, tak to bude jen složka v docs navíc popisující tuto část, takže to zde asi také zvládneme - ale nechsi předbíhat a tedy uvidíme podle situace :-)

# Claude:

Rozhodnuto: vše se dělá v tomto vlákně v pořadí logika, testy, dokumentace, podle toho, jak vystačí kredit. Tím je blok F a celý brainstorming uzavřený. Všech šest rozhodnutí jsem zapsal do `PLAN_SRC_THREAD.md` (krok 2 je ✅, v každém bloku je řádek **Rozhodnuto ✅**).

## Další krok: úprava docs podle rozhodnutí

Než napíšu skript 21 a dávku 03, domluvíme jejich obsah. Navrhuji, aby v nich byly tyto změny:

* **`STRUCTURE`:** kap. 1 a 6 (v kořeni nic jiného → v gitu nic jiného; nová dvojice `_create_files*`), kap. 9 (zavřené otevřené body: rok v `LICENSE`, kde žijí nástroje, generátor) a věta o tom, že šablony čtené nástroji žijí v `src/`.
* **`.gitignore.tmpl`:** řádek `/_create_files*`.
* **`create_files.py.tmpl`:** výchozí `BATCH_FILE` na `_create_files_batch.txt`; šablona se přesune do `src/…/templates/`.
* **`MANIFEST.toml`:** nové cesty zdrojů (`src/…/templates/…`), nové položky `_create_files.py` a `_create_files_batch.txt`, `__DOC__/_tools` a nástroje se stavem `pending`, token `YEAR` naplněný rokem spuštění.
* **Guide kódu 7.6:** jedna věta o výjimce pro úroveň 00.
* **Přesun šablon:** do `src/simplibs/guide/…/templates/` jen to, co čtou nástroje (šablony souborů kostry a `create_files`). Šablony kódu, testů, README a vláken (`docs/code/templates/` a další) zůstanou u svých textů v `docs/`, protože je čtu já, ne scaffold. Odkazy se podle toho opraví.

Skript bude hledat text v souborech z `docs.zip` a přeskočí už provedené změny. Přesuny souborů udělá dávka 03 (nové soubory v nových cestách) a ve skriptu 21 zůstanou jen úpravy textu. Staré soubory v `docs/` budeš muset smazat ručně a skript 21 ti vypíše, které.

Souhlasíš s tímto obsahem skriptu 21 a dávky 03, nebo chceš něco přidat či ubrat?

# Dotaz:

Super a souhlas a tedy pusť se klidně do něj :-)

# Claude:

Pracuju na skriptu 21: už vím, kde všude se odkazuje na šablony, které se stěhují do `src/`. Teď si čtu kap. 1, 6 a 9 ve `STRUCTURE`, abych psal přesné úpravy textu.

Pořád na skriptu 21: jdu psát a zkoušet ho na kopii `docs/`. Předtím si ještě přečtu kap. 4.1 `STRUCTURE` (tabulka `.gitignore`) a strom v hlavním README guide.

Skript 21 prošel na kopii `docs/` a po spuštění nepřibyl žádný rozbitý odkaz. Teď ověřuju druhý běh (musí vše přeskočit), konce řádků a obsah přesunutých souborů.

Skript `apply_src_21.py` je hotový. Dávku 03 nepotřebujeme, takže číslo 03 zůstává volné. Soubory se stěhují přímo ve skriptu, protože tak se nepřepisují a nemohou se při přepisu pokazit. Soubor ulož do kořene repozitáře (složka, kde leží `docs/` a `src/`) a nejdřív spusť `python apply_src_21.py --dry-run`.

## Co skript dělá

**Přesune 13 souborů do `src/simplibs/guide/templates/`:**
* `MANIFEST.toml`,
* `files/`: `.gitignore`, `.gitattributes`, `LICENSE`, `tests.yml`, `pyproject.toml`, `CHANGELOG.md`, `__init__.py`, `README_MAIN`, `ABOUT_SIMPLIBS`, `test_public_api`, `test_architecture` (vše s příponou `.tmpl`),
* `scripts/create_files.py.tmpl`.

Zbytek v `docs/` zůstává, včetně `patch.py.tmpl`. Prázdné složky po přesunu skript sám odstraní.

**Opraví odkazy.** Všech 28 odkazů na přesunuté soubory přepíše automaticky, kotvy zůstanou. Ručně napsané úpravy jsou v souborech `STRUCTURE`, `README_GUIDE.md`, `README_GUIDE_TESTS.md` a `DOCS_BRIEF`.

**Úpravy textů:**
* **`STRUCTURE` kap. 1, 4.1, 4.3, 6, 8 a 9:** „v kořeni nic jiného“ se mění na „v repozitáři nic jiného“, přibyly nové pracovní soubory, řádek `/_create_files*`, kontrola roku proti `CHANGELOG` a věta o prvním `check`. Tři otevřené body (kde žijí nástroje, generátor, rok) se sloučily do jednoho, který zůstal otevřený.
* **Guide kódu 7.6:** věta o výjimce pro úroveň 00 (`GuideError`).
* **`.gitignore.tmpl`:** řádek `/_create_files*`.
* **`create_files.py.tmpl`:** výchozí `BATCH_FILE` je `_create_files_batch.txt`.
* **`MANIFEST.toml`:** nové cesty zdrojů, `YEAR` jako rok spuštění, tři nové položky (`_create_files.py`, `_create_files_batch.txt`, zip skript se stavem `pending`) a nové sekce `[[folder]]` pro `docs` a `__DOC__/_tools`.

## Co je ověřeno

Skript jsem zkoušel na kopii složek z `docs.zip` s prázdnou kostrou `src/`, tedy `--dry-run`, ostrý běh a druhý běh, který vše přeskočil. Po běhu:
* nepřibyl žádný rozbitý odkaz,
* `MANIFEST.toml` se načte jako TOML a všechny zdroje existují,
* v souborech není žádné CR,
* přesunuté soubory jsou stejné jako původní, kromě dvou zamýšlených úprav.

Nezkoušel jsem to na tvé složce ani pod Windows a nevidím, jak se nové tabulky zobrazí na GitHubu. Kdyby skript něco nenašel, nic nezapíše a vypíše, kde se zastavil.

## Co jsem změnil oproti tomu, co jsem navrhoval

1. **Stěhují se i čtyři další šablony** (`README_MAIN`, `ABOUT_SIMPLIBS`, `test_public_api`, `test_architecture`). V souhrnu jsem je vynechal, ale `MANIFEST` je čte, takže bez nich by scaffold po `pip install` nefungoval.
2. **Dvě nové věci v `MANIFEST`:** klíč `status = "pending"` (zip skript se přeskočí, dokud nebude hotový) a sekce `[[folder]]`. Zip skript se v něm jmenuje `_create_code_zip.py`, jak ho znáš. Jestli chceš v `_tools/` jiné jméno, změníme ho, až skript napíšeme.
3. **V kap. 6 `STRUCTURE`** je název opravných skriptů `apply_<topic>_<N>.py` místo starého `patch_round_N.py`.

## Co zůstalo na později

* Dvě staré kopie `_create_code_zip.py` v `docs/readme/` a `docs/tests/` se smažou, až bude hotový nový zip skript.
* `package-data` v `pyproject.toml` tohoto repozitáře doplníme v kódu, kde ho uvidím (zatím jsem ho neviděl).
* Prázdnou složku `src/simplibs/guide/tools/` smažeme při psaní kódu.
* `WORKFLOW` řádek 51 pořád říká `markdown_batch_01.txt`, kdežto `COLLABORATION` `<topic>_batch_NN.txt`. Tohle jsem nechal beze změny, protože je to starší nesoulad.

Chceš nejdřív skript spustit a poslat mi výpis, nebo se mám mezitím pustit do kódu scaffoldu?

# Dotaz:

Super a díky moc :-)

A ted ypro mě je už nový den a teprve budu snídat, tak, klidně zatím pokračuj, a já až se nasnídám, tak to spustím a dám vědět jak to dopadlo - ale tak nějak ať s něčím začneme a mám tak i časové razítko pro obnovení kreditu, až se nám vyčerpá :-)

# Claude:

Tak ať se ti dobře snídá :-) Než napíšu první kód, přečtu si z guide kódu kapitoly o rozvržení souborů, funkcích, docstringu a chybách a podívám se na šablony, aby kód seděl na tvůj standard.

Pokračuju kapitolami o importech, funkcích a chybách.

Zatím čtu guide kódu, který musí nový kód dodržet. Cestou jsem našel poškozené importy v `docs/code/templates/init.py.tmpl`, takže se na ně podívám přesněji.

Teď píšu první dávku kódu: chybu `GuideError` a odvození jmen knihovny (`NAME`, `IMPORT`, `UPPER`). Je to nejmenší samostatný kus, na kterém se vyzkouší celý styl guide kódu.

Mezitím jsem udělal dvě věci, ať máš po snídani na čem navázat: první kousek kódu a opravu jedné chyby v šabloně. Nic z toho jsem zatím nepustil na tvé složce.

## Oprava `init.py.tmpl` (skript 22)

V `docs/code/templates/init.py.tmpl` byly tři řádky `from .<něco> import …` rozdělené na dva a začínaly `from src.simplibs.guide.templates.code`. Vypadá to jako následek přejmenování složky v IDE, a bylo to už v zipu. Skript `apply_fix_22.py` je opraví. Zkoušel jsem `--dry-run`, ostrý běh i druhý běh na kopii. Spouští se stejně jako skript 21 z kořene repozitáře, nejdřív s `--dry-run`. Pořadí je 21, pak 22.

## První dávka kódu (`scaffold_batch_03.txt`, 14 souborů)

* **`errors/`:** `GuideError`, tedy vlastní chyba knihovny s prostým textem (co se stalo, hodnota, co se čekalo, jak opravit) a pomocník `build_error_message`.
* **`logic/names/`:** `derive_name_tokens("simplibs-extractor-html")` vrátí `NAME`, `IMPORT` a `UPPER`. Kontroluje prefix, tvar jména a Python klíčová slova. Rychlá cesta je řetěz podmínek a podrobné `validate_…` a tři `raise_…` se pustí jen při chybě.

Soubory jsou psané podle guide kódu: jedna věc v souboru, číslované kroky, kotvy v importech, `_DESIGN_NOTES`, `__init__` s tabulkou komponent. Rozbalil jsem je na kopii přes `_create_files.py`. Vyzkoušel jsem dobrá jména (`simplibs-extractor-html`, `simplibs-guide`) i devět špatných a každá skončila správnou chybou s radou. Strukturu (název souboru = jeho obsah, `_DESIGN_NOTES`) jsem zkontroloval skriptem. Testy ještě nejsou a `__init__.py` kořene doplníme, až budou všechny exporty známé.

## Jak to zkusit

1. Spusť skript 21 a pak 22 (obojí nejdřív `--dry-run`).
2. Dávku rozbal pomocí `create_files`: `python create_files.py scaffold_batch_03.txt --dry-run`, potom bez přepínače.

Do plánu jsem připsal návrh rozvržení zbytku kódu (`manifest/`, `scaffold/`, `check/`, `cli/`) jako 🟡, který se upřesní při psaní. Další krok je doména `manifest`: čtení `MANIFEST.toml` a nalezení šablon v balíčku.

Jedna věc k rozhodnutí, až budeš u počítače: argument příkazu `new`, který přebíjí jméno složky, má být celé jméno `simplibs-extractor-html` (jak jsem ho zatím napsal do chyb), nebo jen `extractor-html`?

# Dotaz:

Super a díky moc :-)

A ted nnyí už se pouštím do práce :-)

A ted yzd je neprve výstup z apply_src_21.py:
---
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_src_21.py 
docs/structure/README_GUIDE_STRUCTURE.md: 13 done, 0 already applied
docs/code/README_GUIDE_CODE.md: 1 done, 0 already applied
docs/README_GUIDE.md: 4 done, 0 already applied
docs/tests/README_GUIDE_TESTS.md: 1 done, 0 already applied
docs/readme/templates/DOCS_BRIEF.md.tmpl: 1 done, 0 already applied
src/simplibs/guide/templates/files/.gitignore.tmpl: 1 done, 0 already applied
src/simplibs/guide/templates/scripts/create_files.py.tmpl: 1 done, 0 already applied
src/simplibs/guide/templates/MANIFEST.toml: 17 done, 0 already applied
docs/collaboration/README_GUIDE_WORKFLOW.md: 1 links pointed at the new place
docs/readme/README_GUIDE_MAIN_README.md: 3 links pointed at the new place
docs/structure/README_GUIDE_STRUCTURE.md: 11 links pointed at the new place
docs/tests/README_GUIDE_TESTS.md: 2 links pointed at the new place
docs/tests/sections/section_testing_recipes.md: 2 links pointed at the new place
docs/tests/sections/section_testing_setup.md: 9 links pointed at the new place
Move: docs/structure/MANIFEST.toml -> src/simplibs/guide/templates/MANIFEST.toml
Move: docs/structure/templates/.gitignore.tmpl -> src/simplibs/guide/templates/files/.gitignore.tmpl
Move: docs/structure/templates/.gitattributes.tmpl -> src/simplibs/guide/templates/files/.gitattributes.tmpl
Move: docs/structure/templates/LICENSE.tmpl -> src/simplibs/guide/templates/files/LICENSE.tmpl
Move: docs/structure/templates/tests.yml.tmpl -> src/simplibs/guide/templates/files/tests.yml.tmpl
Move: docs/structure/templates/pyproject.toml.tmpl -> src/simplibs/guide/templates/files/pyproject.toml.tmpl
Move: docs/structure/templates/CHANGELOG.md.tmpl -> src/simplibs/guide/templates/files/CHANGELOG.md.tmpl
Move: docs/structure/templates/__init__.py.tmpl -> src/simplibs/guide/templates/files/__init__.py.tmpl
Move: docs/readme/templates/main_readmes/README_MAIN.md.tmpl -> src/simplibs/guide/templates/files/README_MAIN.md.tmpl
Move: docs/readme/templates/main_readmes/ABOUT_SIMPLIBS.md.tmpl -> src/simplibs/guide/templates/files/ABOUT_SIMPLIBS.md.tmpl
Move: docs/tests/templates/test_public_api.py.tmpl -> src/simplibs/guide/templates/files/test_public_api.py.tmpl
Move: docs/tests/templates/test_architecture.py.tmpl -> src/simplibs/guide/templates/files/test_architecture.py.tmpl
Move: docs/structure/templates/scripts/create_files.py.tmpl -> src/simplibs/guide/templates/scripts/create_files.py.tmpl
Patched: docs\structure\README_GUIDE_STRUCTURE.md
Patched: docs\code\README_GUIDE_CODE.md
Patched: docs\README_GUIDE.md
Patched: docs\tests\README_GUIDE_TESTS.md
Patched: docs\readme\templates\DOCS_BRIEF.md.tmpl
Patched: docs\structure\templates\.gitignore.tmpl
Patched: docs\structure\templates\scripts\create_files.py.tmpl
Patched: docs\structure\MANIFEST.toml
Patched: docs\collaboration\README_GUIDE_WORKFLOW.md
Patched: docs\readme\README_GUIDE_MAIN_README.md
Patched: docs\tests\sections\section_testing_recipes.md
Patched: docs\tests\sections\section_testing_setup.md
Moved: src\simplibs\guide\templates\MANIFEST.toml
Moved: src\simplibs\guide\templates\files\.gitignore.tmpl
Moved: src\simplibs\guide\templates\files\.gitattributes.tmpl
Moved: src\simplibs\guide\templates\files\LICENSE.tmpl
Moved: src\simplibs\guide\templates\files\tests.yml.tmpl
Moved: src\simplibs\guide\templates\files\pyproject.toml.tmpl
Moved: src\simplibs\guide\templates\files\CHANGELOG.md.tmpl
Moved: src\simplibs\guide\templates\files\__init__.py.tmpl
Moved: src\simplibs\guide\templates\files\README_MAIN.md.tmpl
Moved: src\simplibs\guide\templates\files\ABOUT_SIMPLIBS.md.tmpl
Removed the empty folder: docs\readme\templates\main_readmes
Moved: src\simplibs\guide\templates\files\test_public_api.py.tmpl
Moved: src\simplibs\guide\templates\files\test_architecture.py.tmpl
Moved: src\simplibs\guide\templates\scripts\create_files.py.tmpl

Process finished with exit code 0
---

A tedy pak jsem spustil apply_fix_22.py:
---
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_fix_22.py 
docs/code/templates/init.py.tmpl: 3 done, 0 already applied
Patched: docs\code\templates\init.py.tmpl

Process finished with exit code 0
---

A nakonec jsem pustil skript na obsah scaffold_batch_03.txt:
---
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\script.py 
Created: src\simplibs\guide\errors\__init__.py
Created: src\simplibs\guide\errors\GuideError.py
Created: src\simplibs\guide\errors\_helpers\__init__.py
Created: src\simplibs\guide\errors\_helpers\build_error_message.py
Created: src\simplibs\guide\logic\names\__init__.py
Created: src\simplibs\guide\logic\names\derive_name_tokens.py
Created: src\simplibs\guide\logic\names\_helpers\__init__.py
Created: src\simplibs\guide\logic\names\_helpers\LIBRARY_PREFIX.py
Created: src\simplibs\guide\logic\names\_helpers\NAME_PATTERN.py
Created: src\simplibs\guide\logic\names\_validations\__init__.py
Created: src\simplibs\guide\logic\names\_validations\validate_library_folder_name.py
Created: src\simplibs\guide\logic\names\_validations\raise_missing_prefix_error.py
Created: src\simplibs\guide\logic\names\_validations\raise_invalid_name_error.py
Created: src\simplibs\guide\logic\names\_validations\raise_keyword_name_error.py

Finished: 14 files processed.

Process finished with exit code 0
---


A tedy poprosil bych tě o zhodnocení výsledku - a tím že zde je struktura docs a src:
1) docs:
docs
docs/code
docs/code/sections
docs/code/sections/section_code_classes.md
docs/code/sections/section_code_design_notes.md
docs/code/sections/section_code_validation_exceptions.md
docs/code/templates
docs/code/templates/class.py.tmpl
docs/code/templates/CODE_BRIEF.md.tmpl
docs/code/templates/definition.py.tmpl
docs/code/templates/init.py.tmpl
docs/code/templates/logic_function.py.tmpl
docs/code/templates/raiser.py.tmpl
docs/code/templates/rule.py.tmpl
docs/code/README_GUIDE_CODE.md
docs/collaboration
docs/collaboration/templates
docs/collaboration/templates/FIRST_MESSAGE.md.tmpl
docs/collaboration/templates/HANDOVER.md.tmpl
docs/collaboration/README_GUIDE_COLLABORATION.md
docs/collaboration/README_GUIDE_WORKFLOW.md
docs/readme
docs/readme/examples
docs/readme/examples/helper_readmes
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_LOGGER_SIMPLELOGGER.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_PATH_ENSURE.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_PATH_RULES.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_ACTIONS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_ANNOTATIONS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_PRESETS.md
docs/readme/examples/helper_readmes/EXAMPLE_CARDS_TEXT_REMOVE.md
docs/readme/examples/helper_readmes/EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md
docs/readme/examples/helper_readmes/EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md
docs/readme/examples/helper_readmes/EXAMPLE_SINGLE_VALIDATE_INT.md
docs/readme/examples/helper_readmes/EXAMPLE_TABLES_STYLE_PRESETS.md
docs/readme/examples/main_readmes
docs/readme/examples/main_readmes/EXAMPLE_CLI.md
docs/readme/examples/main_readmes/EXAMPLE_EXTRACTOR_PYTHON.md
docs/readme/examples/main_readmes/EXAMPLE_STYLE.md
docs/readme/examples/main_readmes/EXAMPLE_TEXT.md
docs/readme/templates
docs/readme/templates/helper_readmes
docs/readme/templates/helper_readmes/CARD_VARIANTS.md.tmpl
docs/readme/templates/helper_readmes/README_HELPER_CARDS.md.tmpl
docs/readme/templates/helper_readmes/README_HELPER_SINGLE.md.tmpl
docs/readme/templates/DOCS_BRIEF.md.tmpl
docs/readme/README_GUIDE_HELPER_READMES.md
docs/readme/README_GUIDE_MAIN_README.md
docs/structure
docs/structure/templates
docs/structure/templates/scripts
docs/structure/templates/scripts/patch.py.tmpl
docs/structure/README_GUIDE_RELEASE.md
docs/structure/README_GUIDE_STRUCTURE.md
docs/tests
docs/tests/sections
docs/tests/sections/section_testing_recipes.md
docs/tests/sections/section_testing_setup.md
docs/tests/sections/section_testing_tools.md
docs/tests/templates
docs/tests/templates/conftest.py.tmpl
docs/tests/templates/TESTS_BRIEF.md.tmpl
docs/tests/README_GUIDE_TESTS.md
docs/tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md
docs/README_GUIDE.md

2) src:
src
src/simplibs
src/simplibs/guide
src/simplibs/guide/errors
src/simplibs/guide/errors/_helpers
src/simplibs/guide/errors/_helpers/__init__.py
src/simplibs/guide/errors/_helpers/build_error_message.py
src/simplibs/guide/errors/__init__.py
src/simplibs/guide/errors/GuideError.py
src/simplibs/guide/logic
src/simplibs/guide/logic/names
src/simplibs/guide/logic/names/_helpers
src/simplibs/guide/logic/names/_helpers/__init__.py
src/simplibs/guide/logic/names/_helpers/LIBRARY_PREFIX.py
src/simplibs/guide/logic/names/_helpers/NAME_PATTERN.py
src/simplibs/guide/logic/names/_validations
src/simplibs/guide/logic/names/_validations/__init__.py
src/simplibs/guide/logic/names/_validations/raise_invalid_name_error.py
src/simplibs/guide/logic/names/_validations/raise_keyword_name_error.py
src/simplibs/guide/logic/names/_validations/raise_missing_prefix_error.py
src/simplibs/guide/logic/names/_validations/validate_library_folder_name.py
src/simplibs/guide/logic/names/__init__.py
src/simplibs/guide/logic/names/derive_name_tokens.py
src/simplibs/guide/templates
src/simplibs/guide/templates/files
src/simplibs/guide/templates/files/.gitattributes.tmpl
src/simplibs/guide/templates/files/.gitignore.tmpl
src/simplibs/guide/templates/files/__init__.py.tmpl
src/simplibs/guide/templates/files/ABOUT_SIMPLIBS.md.tmpl
src/simplibs/guide/templates/files/CHANGELOG.md.tmpl
src/simplibs/guide/templates/files/LICENSE.tmpl
src/simplibs/guide/templates/files/pyproject.toml.tmpl
src/simplibs/guide/templates/files/README_MAIN.md.tmpl
src/simplibs/guide/templates/files/test_architecture.py.tmpl
src/simplibs/guide/templates/files/test_public_api.py.tmpl
src/simplibs/guide/templates/files/tests.yml.tmpl
src/simplibs/guide/templates/scripts
src/simplibs/guide/templates/scripts/create_files.py.tmpl
src/simplibs/guide/templates/MANIFEST.toml

A tedy poprosím aby jsi to vše zkontrooval zda to proběhlo dle očekávaní a připravil tedy plán na další kroky :-)

A co se týká toho argumentu který přebíjíjméno složky - tak když nad tím dneska přemýšlím, říkám, si zda to není krok špatným směrem - protože defakto říká, že knihovna se může jmenovat jinak než složka v které je obsažená a to mi tpříjde jako takový antipater - tedy že není logické aby se jmenovala jinak - a tedy včera mi to přišlo jako takový dobrý komporomis, ale když se nad tím zamýšlím dnes, příjde mi to jeko věc navíc která nemá logiku a podrývá samotný smysl toho jak mají být knihovny tvořené - co ty na to?

# Claude:

## Zhodnocení výsledku

Vše proběhlo, jak mělo. Porovnal jsem tvé výpisy s během na mé kopii:

* **Skript 21** hlásí stejné počty jako u mě: 13 úprav ve `STRUCTURE`, 1 v guide kódu, 4 v hubu, 1 v testech, 1 v `DOCS_BRIEF`, po 1 v `.gitignore` a `create_files`, 17 v `MANIFEST` a 28 přepsaných odkazů (1+3+11+2+2+9). Přesunulo se všech 13 souborů a prázdná `main_readmes/` zmizela.
* **Strom `docs/`** sedí. `docs/structure/templates/` drží jen `scripts/patch.py.tmpl`, v `docs/tests/templates/` zůstaly `conftest` a `TESTS_BRIEF`, a `MANIFEST.toml` v `docs/structure/` už není.
* **Strom `src/`** sedí: `errors/` (4 soubory), `logic/names/` (9) a `templates/` (13 souborů v `files/` a `scripts/` + `MANIFEST.toml`).
* **Skript 22 a dávka (14 souborů)** také souhlasí. Druhé spuštění skriptu 21 by mělo vše přeskočit.

Dvě věci ověř u sebe, protože je z výpisu nepoznám:

1. V tvém výpisu `src/` nevidím `src/simplibs/guide/__init__.py`, `logic/__init__.py`, `cli/` ani `tools/`. Pokud jsi je smazal, je to v pořádku, ale `__init__.py` v `guide/` a `logic/` doplníme, až budou známé exporty. Bez nich `packages.find` v `pyproject.toml` tyto balíčky nenajde a kolo by je neobsahovalo.
2. Zkus `python -c "from simplibs.guide.logic.names import derive_name_tokens as d; print(d('simplibs-extractor-html'))"`. U mě vypíše `{'NAME': 'extractor-html', 'IMPORT': 'extractor_html', 'UPPER': 'EXTRACTOR_HTML'}`. Funguje to jen v prostředí, kde je knihovna nainstalovaná jako `pip install -e .`, takže mi případně napiš, co vypíše.

## Argument, který přebíjí jméno složky

Dnešní pohled považuju za správný a doporučuji argument zrušit. Důvody:

* **Odporuje pravidlu systému.** Knihovna `simplibs-extractor-html` leží ve složce se stejným jménem, takže druhé jméno by vytvářelo situaci, která se nemá stát.
* **Je to kód navíc** (větev v `cli`, test, text v chybě, věta v guide) bez skutečného použití.
* **Rizika se kryjí jinak.** Spuštění ve špatné složce zachytí kontrola prefixu a potvrzení se zobrazenými jmény před zápisem.

Co zůstane: volitelná **cesta ke složce** (výchozí je aktuální). To není přebití jména, jméno se stále bere ze složky, ale umožní spouštět příkaz i odjinud a hodí se v testech (`tmp_path / "simplibs-x"`). Potvrzení před zápisem zůstane a jde přeskočit přepínačem `--yes`.

Připravil jsem `apply_names_23.py`, který jednu větu v chybě o prefixu (zmínka o argumentu) nahradí větou „Spusť příkaz v té složce: jméno knihovny je vždy jméno její složky.“ Zkoušel jsem to na kopii. Pustíš ho, až budeš souhlasit, a v plánu je rozhodnutí označené jako čekající na tvé potvrzení.

## Plán dalších kroků

1. **`logic/manifest/`**: načtení `MANIFEST.toml`, nalezení šablon v balíčku, zpracování `status = "pending"` a `[[folder]]`.
2. **`logic/scaffold/`**: plán souborů, doplnění tokenů (`NAME`, `IMPORT`, `UPPER`, `YEAR`, `ABOUT`), kontrola, že nezůstalo `@@…@@`, zápis podle rozhodnutí z bloku B (přeskočit existující, `--force`, `--dry-run`).
3. **`cli/`**: příkaz `new` (cesta, `--yes`, `--dry-run`, `--force`) a `run_cli`, který chytá `GuideError`.
4. **`logic/check/`**: `Finding`, jedna funkce na jednu kontrolu a seznam ručních bodů.
5. **Příkaz `check`** v `cli/` a zip skript pro `__DOC__/_tools`.
6. **Kořen balíčku:** `__init__.py`, `__main__.py`, `pyproject.toml` (`package-data`, entry point). K tomu potřebuji vidět tvůj `pyproject.toml`.
7. **Testy** zrcadlené podle guide testů a nakonec dokumentace, CHANGELOG a vydání `0.1.0`.

Mezi 2 a 3 doporučuji první ruční zkoušku: scaffold do prázdné složky `simplibs-test-lib` a kontrolu výsledku proti `MANIFEST.toml`. Souhlasíš, že začnu bodem 1 (`manifest`)?

# Dotaz:

Super a díky moc :-)

A tedy ty inity jsem smazal ještě před spuštěním apply_src_21.py - tedy smazal jsem kompletní obsah guide složky s tím že to vše znovu vytvoříme :-)

A tedy nnyí jsem do všech složek které to neměli doplnil i inity:
src/simplibs/guide
src/simplibs/guide/errors
src/simplibs/guide/errors/_helpers
src/simplibs/guide/errors/__init__.py
src/simplibs/guide/errors/GuideError.py
src/simplibs/guide/logic
src/simplibs/guide/logic/names
src/simplibs/guide/logic/__init__.py
src/simplibs/guide/templates
src/simplibs/guide/templates/files
src/simplibs/guide/templates/scripts
src/simplibs/guide/templates/__init__.py
src/simplibs/guide/templates/MANIFEST.toml
src/simplibs/guide/__init__.py

Takže tam nyní jsou a jen jsou prázdné :-)

Co se týká příkazu: python -c "from simplibs.guide.logic.names import derive_name_tokens as d; print(d('simplibs-extractor-html'))"
Tak ten mi nejprve neprošel a tak pak jsem zadal pip install -e . a po té už prošel, takže asi toto také v pořádku:
(.venv) PS G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide> python -c "from simplibs.guide.logic.names import derive_name_tokens as d; print(d('simplibs-extractor-html'))"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'simplibs'
(.venv) PS G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide> pip install -e .
Obtaining file:///G:/%21%21%21PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide
  Installing build dependencies ... done
  Checking if build backend supports build_editable ... done
  Getting requirements to build editable ... done
  Preparing editable metadata (pyproject.toml) ... done
Building wheels for collected packages: simplibs-exception
  Building editable for simplibs-exception (pyproject.toml) ... done
  Created wheel for simplibs-exception: filename=simplibs_exception-1.1.4-0.editable-py3-none-any.whl size=2663 sha256=0aef816ff4f429a0e933d48f488f873add8615b3deaf9b30a9af567d0a018cdf
  Stored in directory: C:\Users\Sudip2708\AppData\Local\Temp\pip-ephem-wheel-cache-evu4y1ct\wheels\e0\15\4e\aa0674b3e1d1ce1fe4095e1820b5fc05aba1a4302e4535248b
Successfully built simplibs-exception
Installing collected packages: simplibs-exception
Successfully installed simplibs-exception-1.1.4

[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: python.exe -m pip install --upgrade pip
(.venv) PS G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide> python -c "from simplibs.guide.logic.names import derive_name_tokens as d; print(d('simplibs-extractor-html'))"                                                                          
{'NAME': 'extractor-html', 'IMPORT': 'extractor_html', 'UPPER': 'EXTRACTOR_HTML'}
(.venv) PS G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide> 

S tím že asi bych tě rovnou poprosil o vytvoření pyproject souboru - zde asi není na co čekat - zatím zda mám pyproject z exception knihovny, tak ho přepiš na tuto a ideálně podle toho jak je v guide uvedeno že by měl vypadat:

```
[build-system]
requires = ["setuptools>=77.0.3"]
build-backend = "setuptools.build_meta"

[project]
name = "simplibs-exception"
version = "1.1.4"
description = "A structured Python exception with diagnostic output and actionable remediation hints."
readme = "README.md"
license = "MIT"
requires-python = ">=3.11"
keywords = [
    "exception",
    "error",
    "debugging",
    "diagnostics",
    "simplibs",
    "developer-tools",
]
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "Intended Audience :: Developers",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Software Development :: Debuggers",
]
dependencies = [
#    "simplibs-sentinels>=0.1.0",
]

[[project.authors]]
name = "Dalibor Sova (Sudip2708)"
email = "daliborsova@seznam.cz"

[project.urls]
Homepage = "https://github.com/simplibs/simplibs-exception"
Repository = "https://github.com/simplibs/simplibs-exception"
Issues = "https://github.com/simplibs/simplibs-exception/issues"
Changelog = "https://github.com/simplibs/simplibs-exception/blob/main/CHANGELOG.md"

[project.optional-dependencies]
dev = [
#    "pytest>=7.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
addopts = "-v"

[tool.setuptools.packages.find]
where = ["src"]
```

A tedy hlásí mi to že už máme jen 10% free kreitu, tak v další odpovědi tě poprosím jen o ten pyprojec - klidně ho napiš i do konverzace tak aby se stihl přepsat - a ted ykoukla jsem na délku vlákna - a je pravda že už je docela dlouhé, takže přemýšlím, že bych to celé přesunul na nové čisté vláknu, kde ti předám celou tuto načí předešlou konverzaci, aktuální zipy všech souborů a tedy že na zbytek navážeme tam - s tím že mi jen tedy napiš co všechno by jsi odeme chtěl tam takto předat - tak abychom mohli pokračovat hned dále :-)

# Claude:

Tady je `pyproject.toml` pro `simplibs-guide`. Je postavený podle šablony z guide a ve všem, co není specifické pro tuto knihovnu, stejný jako ostatní knihovny. Nic jsem nespouštěl.

```toml
[build-system]
requires = ["setuptools>=77.0.3"]                 # 77+ is needed for `license = "MIT"` (SPDX string)
build-backend = "setuptools.build_meta"

[project]
name = "simplibs-guide"
version = "0.1.0"                                 # the first release; the heading of the same version in CHANGELOG.md says the same
description = "The guides, templates and tools for building a library of the simplibs system: set up a new library and check it before the upload."
readme = "README.md"
license = "MIT"
requires-python = ">=3.11"                        # the README badge, the classifiers and the matrix of tests.yml must say the same
keywords = [
    "library-template",
    "project-scaffold",
    "project-structure",
    "code-style",
    "documentation",
    "checks",
    "simplibs",
    "simplibs-guide",
    "developer-tools",
]
classifiers = [
    "Development Status :: 3 - Alpha",            # 0.x is Alpha; from 1.0.0 on "Development Status :: 5 - Production/Stable"
    "Intended Audience :: Developers",
    "Environment :: Console",                     # the library has a command
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Programming Language :: Python :: 3.14",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Software Development :: Code Generators",
    "Typing :: Typed",
]
dependencies = []                                 # a library with no dependency has `dependencies = []`

[[project.authors]]
name = "Dalibor Sova (Sudip2708)"
email = "daliborsova@seznam.cz"

[project.urls]
Homepage = "https://github.com/simplibs/simplibs-guide"
Repository = "https://github.com/simplibs/simplibs-guide"
Issues = "https://github.com/simplibs/simplibs-guide/issues"
Changelog = "https://github.com/simplibs/simplibs-guide/blob/main/CHANGELOG.md"

[project.scripts]
simplibs-guide = "simplibs.guide.cli:run_cli"     # the function that starts the command; it returns the exit code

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
source = ["simplibs.guide"]

[tool.coverage.report]
show_missing = true
skip_empty = true
fail_under = 100

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
"simplibs.guide" = [
    "py.typed",                                   # without this section py.typed is NOT in the wheel
    "templates/**/*",                             # the templates and MANIFEST.toml, which the commands read after `pip install`
    "templates/**/.*",                            # the files that begin with a dot (`.gitignore.tmpl`); `**/*` leaves them out
]
```

Tři věci k tomu:

* **`README.md` musí existovat**, i jako zástupný soubor. Bez něj sestavení balíčku selže, protože `readme = "README.md"` na něj ukazuje.
* **`py.typed` je potřeba doplnit** jako prázdný soubor do `src/simplibs/guide/`. Jinak ho `package-data` nenajde.
* **Příkaz `simplibs-guide` ještě nefunguje**, protože `cli/` zatím neexistuje. Po `pip install -e .` se vytvoří, ale spuštění skončí chybou, dokud nenapíšeme `run_cli`. Dvě `package-data` pro šablony (obyčejné soubory a soubory s tečkou) jsem ověřil na zkušebním balíčku v sandboxu, ne na tvém. Zkus to u sebe: `pip wheel . --no-deps` a `python -m zipfile -l <kolo>.whl`, a v seznamu hledej `.gitignore.tmpl`.

Tvůj výsledek `ModuleNotFoundError` a pak úspěch po `pip install -e .` je v pořádku: bez instalace Python balíček v `src/` nenajde.

## Co předat do nového vlákna

Nové vlákno je dobrý nápad. Celý přepis konverzace bych ale nepřikládal: je dlouhý, stojí hodně kreditu a důležité rozhodnutí je v plánu. Navrhuji:

1. **Handout 7**, který napíšu na začátku nové odpovědi, až bude kredit (nebo ho chceš teď?). Shrne rozhodnutí A až F, stav hotových souborů, číslování (další skript je 24, další dávka 04), co je ověřeno a co ne, a co zbývá z plánu.
2. **Čerstvý `docs.zip`** po skriptech 21, 22 a 23.
3. **Zip `src/` a `pyproject.toml`**: `src/simplibs/guide/` bez `__pycache__` a `.venv`, a tento nový `pyproject.toml`.
4. **`PLAN_SRC_THREAD.md`**.
5. **Handout 5**, kvůli pravidlům spolupráce. Handout 6 už ne, jeho obsah je v plánu.
6. **`script.py` (`create_files`)**, jen pokud chceš, aby ho nové vlákno vidělo. Není potřeba, má ho ve šabloně.

Nic s tokenem ani kódy. Chceš, abych Handout 7 napsal hned v další odpovědi?
