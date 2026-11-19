# Dotaz:

Ahojky :-)

pracujeme spolu na mikroknihovním systému simplibs, kde tedy už mámevytvořeno celem dost knihoven:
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

Tedy to jsou jen složky které jsou ještě nad složkou knihovny - tak abych si je v tomto nadhledovém pohledu mohl lépe organizovat a řadit tak aby mi to dávalo smysl :-)

A tedy to čemu se věnujeme nnyí je 00-02__GUIDE knihovna - etdy jedná se o nultou kategorii knihoven, které nejsou určené pro vytváření kodu - a ted ypůvodně zde byla njen anorch knihovna která měla za cíl zabrat simplibs doménu a nově tedy informuje o knihovnách které simplibs obsahuje. A tedy nově vedle ní přibyla knihovna pro guide - která má zase za cíl popsat vše to podle čeho knihovny vytváříme, tak aby se ti to dalo předat a nemusel jsem ti vše předávat a popisovat znova a znova - ted yúčel guide je hlavně pro naši práci kde tedy sice vzniká až na konci toho co už všechno máme, ale zase to bylo třeba tak by se mi vypiloval způsob práce, a tedy těžit z něj budeme až budeme tvořit další knihovny - nehledě na to že mi to i příjde jako velmi siimpatická věc, tedy pokud věnujeme tolik úsilí simplibs mikroknihovnímu systému, že má i vlastní gude podle kterého jde zautomatizovat celou práci - taková třešnička na dortu :-)

To co mě tedy překvapilo je jak moc hodně to dalo práce, a z pohledu posledních pár knihoven, kdy v průměru jsem už potřebovali tak 4 dny na knihovnu - tak tento guide nám trvá už přes týden, ale je pravda že ho děláme velmi pečlivě :-)

A tedy v podobném duchu bych chtěl i pokračovat :-)

A tedy to co už máme je hotová docs a src složka a v tomto testu bychom se měli vrhnout na testy :-)

tedy včera se nám povedlo dotáhnout kody pro src složku a tedy jsou čerstvě dotažené a na testy jsem zvolil nové vlákno - jednak proto že to před tím už bylo hodně dlouhé a pak i pro to aby jsi mohl udělat nezávislí audit kodu který máme :-)

a tedy nejprve se se vším seznam a pročti a tedy tím si asi vyplácáme veškerý free kredit  - ale to je v pořádku a chtěné - jde o to že už je večer a já tedy do práce na testech se pustíme až ráno a tedy do té doby se free kredit obnoví, takže si vlastně děláme na zítra přípravu :-)

S tím že obsah složky docs asi nemusíš nutně číst celý, třeba složku readmes klidně celou přeskoč protože v ní se jen vysvětluje jak psát readme a je vní asi 10-20 příkladů různých readmes z již hotovýc knihoven, a tedy zbytečné množství textu, který pro práci v tomto vláknu nijek nevyužiješ (budeme se jen věnovat kodu a testům) - ale vše ostatní si klidně přečti, protože tam najdeš vše potřebné co by jsi měl vědět (k tomu vlastně tento obsah má sloužit) a ted ypak si kompletně nastuduj obsah složky src, protože pro ni budeme vytvářet testy ve zrcadlové strukturře v kořenové složce tests :-)

A tedy už jsme na jedné knihovně skoušeli zda jsi podle toho co najdeš v docs/testy vytvořit testy, což se úspěšně i potvrdilo, s tím že jsi mě i inspiroval k tomu abychom malinko něco ještě poupravili tak aby to odpovídalo praxi - a ted ykdyby jsi si něčeho takového ještě všimnul, tak klidně napiš - ale je pravděpodobné že zvhledem k povaze této knihovny kd yjde o nultou úroveň která nepoužívá nic z vyších úrovní tak, asi zde pro tyto testy které zde budeme tvořit nic nové v guidu nepřibude - a ted yjen to píšu, pro případ, že by tě něco trklo, takže aby jsi mi to pak určitě napsal, že je to chtěné :-)

A tedy vše si dobře pročti, a pokud zbude kredit vymysli i plán a pokud narazíš na něco co je dobré ještě před tím rozebrat a nebo na nějaké chyby které by bylo lepší rovnou odstranit, tak je určitě také uveď , tak abychom pak už mohli tvořit kody čistě pro testy :-)

A tedy zde je obsah pro docs složku:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/docs.zip

A zde pro src:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/src/src.zip

A zde je pak ještě i paproject, aby jsi ho také viděl:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/pyproject.toml


S rím že takto vypadají kořenové soubory knihovny:
.gitignore
_create_files.py
_create_files_batch.txt
LICENSE
pyproject.toml
README.md
simplibs_guide-0.1.0-py3-none-any.whl


A ted je zde připravený skript na předávání v dávkách - o něm by ses měl také dočít v těch materiálech, kdyby ne tak mi to určitě napiš :-)

A ted yjen k tomu všemu takový poddotaz, a to k tomuto poslednímu souboru:
simplibs_guide-0.1.0-py3-none-any.whl

který jsem nepostřehl jak se mi vytvořil při jaké činosti a nyní nevím zda to je něco zásadního a nebo je to nějaký dočasný soubor, který mohu smazat - tak kkdyžtak i to mi napiš, abych věděl :-)

Ale tedy primární cíl je seznámit se s obsahem docs (kromě docs/readmes) a s obsahem src složky - a vše tedy zhodnoti zda se můžeme vrhnout rovnou na testy a nebo je potřeba aby jsi ješště něco věděl a něco bych ti měl dopolsat a zda není potřeba ještě třeba něco doupravit :-)

# Claude:

Ahoj! Nejdřív se podívám, co je v nahraných souborech, a rozbalím je.

Struktura je jasná. Složku `docs/readme/examples` přeskakuji, jak jsi řekl. Teď čtu docs po částech.

Teď testové návody, tedy to nejdůležitější pro toto vlákno.

Teď code guide, podle kterého se audituje `src`.

Docs mám zhruba přečtené. Teď to nejdůležitější: `src`. Nejdřív velikost, potom čtu po vrstvách.

Pořád čtu `src`: names, manifest a scaffold mám za sebou, zbývají check, cli a šablony. Pokračuju kontrolou.

Architektonický test je šablona, kterou lze spustit na `src` už teď. Zkusím to, ať vidím, co by zítra spadlo hned na prvním běhu.

Základní toky fungují. Teď ověřím podezření z čtení, tedy poškozený `pyproject.toml`, zalomení řádků ve `scan_texts` a zápis do cesty, která je soubor:

Ahoj! Vše potřebné jsem přečetl a prověřil a **na testy můžeme skoro rovnou**. Před nimi bych ale udělal jednu malou dávku oprav kódu, jinak by `test_architecture.py` spadl hned při prvním běhu.

## Co jsem viděl a co ne

- **Přečteno celé:** `README_GUIDE`, obě collaboration příručky se šablonami, všechny tři testové části včetně `conftest` a `TESTS_BRIEF`, hlavní code guide a celý `src` (74 souborů, `MANIFEST.toml`, šablony `test_architecture`, `test_public_api` a skripty). Dále `pyproject.toml`.
- **Jen prolétnuto:** structure guide (kapitoly 4.6, 4.7 a 4.10 přeskočeny), release guide a tři `sections/` code guidu (jen nadpisy). Šablony kódu jsem neotevíral.
- **Nečteno podle dohody:** `docs/readme/*`.
- **V sandboxu spuštěno:** architektonická šablona jako prostý skript, příkazy `new` a `check` na zkušební knihovně a několik ručních sond. Pytest tu není, takže žádný test neběžel.

## Tvoje dva dotazy

**`simplibs_guide-0.1.0-py3-none-any.whl`:** nic zásadního, je to build artefakt. Vzniká nejspíš z `pip wheel .` (ten zapisuje do aktuální složky, na rozdíl od `python -m build`, který píše do `dist/`). Smazat se dá. Předtím se ale vyplatí podívat dovnitř: `python -m zipfile -l simplibs_guide-0.1.0-py3-none-any.whl` a hledat `py.typed`, `templates/MANIFEST.toml` a `templates/files/.gitignore.tmpl`. Tím se ověří, že dotfile vzor v `package-data` funguje. Šablona `.gitignore` ani `create_code_zip` `*.whl` nevylučují, takže by se ti mohl dostat do zipu pro mě nebo do commitu. Navrhuju ho přidat do obou.

**`_create_files.py`:** je popsaný ve `README_GUIDE_WORKFLOW` a viděl jsem i jeho šablonu. Dávky budu dodávat jako `tests_batch_01.txt` s řádky `# >>> cesta`. Spouští se `python _create_files.py tests_batch_01.txt`, s `--dry-run` předem. Změny dostaneš jako `apply_tests_N.py`.

Ještě jedna drobnost: v tvém výčtu kořene nevidím `.gitattributes` ani `CHANGELOG.md`. CHANGELOG patří do vlákna 3, ale `.gitattributes` je pouhá kopie, tak se na něj stojí podívat.

## Před testy (jedna malá dávka)

**A. `_DESIGN_NOTES` chybí ve 21 souborech.** Architektonický test je vyžaduje v každém `.py`:
- 4 funkce (`make_finding`, `read_pyproject`, `scan_texts`, `validate_library_folder_exists`): tady jde o porušení code guidu.
- `__main__.py`.
- 16 konstant a vzorů (`PYTHON_PATTERNS`, `IGNORED_FOLDERS` a další). Guide (3.4, varianta D) notes u definic povoluje vynechat, ale šablona testu ne. To je **nesoulad v guidu**, viz níže.

**B. Chování, které jsem ověřil během běhu a které se mi nelíbí:**
1. `check_python_agrees` a `check_version_agrees` padají (`AttributeError` nebo `TypeError`), když je `project` v `pyproject.toml` jen text, nebo `classifiers = 5`. Poškozený soubor má být nález, ne pád.
2. `scan_texts` ukáže špatný řádek, pokud text obsahuje `\f`, samotné `\r` nebo `\u2028`: počítá podle `\n`, ale řádek bere ze `splitlines()`. Stačí `text.split("\n")`.
3. `write_scaffold` do cesty, která je soubor, vyhodí holou `NotADirectoryError` místo `GuideError`.

**C. Jen poznámky, nepinovat:**
- `validate_relative_path` pouští `C:/x` a `C:x`.
- Marker v `create_files` pouští `/etc/x` na Windows.
- `IGNORED_FOLDERS` platí v jakékoli hloubce, takže knihovna `simplibs-build` by měla `src/simplibs/build/` pro kontrolu skrytou.
- `derive_name_tokens(None)` vyhodí `TypeError`.

Drobnosti k úpravě: v docstringu `check_no_todo_left` a `check_no_tokens_left` je „no a“, notes u `check_no_comments_left` mají zkopírovanou sekci o placeholderech a komentář v `MANIFEST.toml` zmiňuje `patch.py.tmpl` místo `apply.py.tmpl`.

## Co je pro guide nové

Ano, i u úrovně 00 něco přibude:
- **Notes u definic:** guide a šablona testu si odporují (viz A). Doporučuju dát notes všem definicím a upřesnit 3.4.
- **Raisery bez knihovny exception:** `assert_exception_function` tu použít nejde, `GuideError` není karta. Raisery se testují plain pytestem na atributy (`error_name`, `what`, `value`, `expected`, `how_to_fix`). Je to odchylka od C4/R2, na kterou by se hodil krátký recept.
- **Zastínění modulů:** `from .x import x` zastíní modul funkcí, takže `monkeypatch.setattr("a.b.x.date", …)` selže. Modul se bere přes `importlib.import_module`. Týká se celé knihovny.
- **Dluh z guidu:** šablona `create_code_zip` slibuje „test of simplibs-guide keeps the two lists equal“, tedy seznam z `.gitignore` a ze skriptu. Ten test dlužíme.
- **Zastaralé texty:** `README_GUIDE` říká „none exists yet“, přitom `new` a `check` existují.
- **Do vlákna 3:** upload-check na samotném simplibs-guide bude vždy hlásit nálezy, protože šablony a docs obsahují `@@` a `TODO(simplibs)`.

## Plán testů

73 zrcadlených souborů, plus `test___main__.py`, `test_public_api.py` a `test_architecture.py`. `LAYERS = ["errors", "templates", "logic", "cli"]`, `conftest` jen s blokem D a pár vlastními fixturami (malý `templates_root`, čerstvě vygenerovaná knihovna).

1. `conftest`, konstanty, `errors/`, typy (TypedDicty), `names/`
2. `manifest/`
3. `scaffold/`
4. `check/`
5. `cli/` a `__main__`
6. `tests/integration/` (šablony, čerstvý skelet, „dry run = skutečný běh“, vrstvení domén, šablony skriptů), `test_public_api`, `test_architecture`

Po každé dávce proběhne rehearsal v sandboxu (kompilace a suchý běh dávky). Zbytek ověříš ty u sebe.

**Jedna otázka:** mám zítra začít jedním `apply_code_N.py` (A + B1 + B2 a drobnosti) a teprve potom psát testy? Doporučuju ano, jinak by testy zakonzervovaly pády. Když neodpovíš, použiju tuto variantu a B3 a C nechám jako nepinované poznámky.

# Dotaz:

SUper a parádní a tedy nejprve opravíme a upravíme tkod, takže prosím všechny ty body a připomínky které jsi zmínil spracuj a vytvoř mi skript který přepíše aktuální kody a vše uvede do správného stavu - a teprve potom s ebudeme věnovat testům :-)

A tedy doplň desing notes tam kd eje třeba - s tím že vše ci hjsi zmínil v A, B, C dej tedy prosím do pořádku a jen mi pak zde vypiš co vše se měnilo, a proč abych to věděl :-)

# Claude:

Dobře, pustím se do toho. Podle guidu půjdou nové soubory v dávce a změny existujících v apply skriptu. Skript nejdřív sestavím a otestuju na kopii `src` v sandboxu.

# Dotaz:

Super a tedy předpokládaně se nám včera vyčerpal free kredit, který je už tedy ndes zase obnovený, a tedy poprosím tě aby jsi navázal a pokračoval dál :-)

# Claude:

Navazuju: sestavím apply skript a dávku s novými soubory, potom je celé vyzkouším na kopii. Nejdřív si znovu vypíšu přesné texty souborů, které budu upravovat.

Poznámky musí odpovídat skutečnému obsahu konstant, takže si je ještě ověřím proti zdroji, než je zabuduju.

Idempotence funguje. Teď ověřím výsledek: architektonický test, kompilace, a hlavně znovu ty sondy, které předtím odhalily chyby.

Ještě test, který je pro tebe na Windows klíčový: apply skript na souborech s CRLF koncovkami.

Počet CR po patchi vyšel 0, což nesedí. Zjistím, jestli to způsobil skript, nebo můj příprava testu.

Soubory CRLF mají (`od` ho ukazuje), jen moje `grep $'\r'` v tomto prostředí nefunguje. Přepočítám to Pythonem.

Všechno prošlo. Soubory připravím do výstupů a ještě se podívám, jak apply skript vypadá při čtení.

Opravy jsou hotové: dávka `code_batch_01.txt` s třemi novými soubory a skript `apply_code_1.py` se 70 úpravami ve 40 souborech. Oba jsem zkoušel na čisté kopii `src`. Skript má jen jedno pravidlo: když kterýkoli starý text není v souboru právě jednou, nezapíše nic. Druhé spuštění je bezpečné a funguje i na souborech s CRLF.

## Jak to pustit

Oba soubory patří do kořene `simplibs-guide`, vedle `_create_files.py`. Pořadí:

1. `python _create_files.py code_batch_01.txt --dry-run`, potom bez `--dry-run`
2. `python apply_code_1.py --dry-run`, potom bez `--dry-run`

Dávku nespouštěj po apply znovu. Nové soubory by se přepsaly, v tomto případě stejným obsahem, ale je to zbytečné.

Pak ručně zkopíruj tři kopírované soubory, které skript z principu nemění (jsou to kopie šablon, o jejichž shodě nevím):

```
copy /Y src\simplibs\guide\templates\files\.gitignore.tmpl .gitignore
copy /Y src\simplibs\guide\templates\scripts\create_files.py.tmpl _create_files.py
copy /Y src\simplibs\guide\templates\scripts\create_code_zip.py.tmpl __DOC__\_tools\_create_code_zip.py
```

Poslední řádek použij, jen pokud ten soubor v repozitáři máš. Starší knihovny budou po této změně hlásit rozdíl u těchto tří kopií, protože jejich verze jsou starší než šablona.

## Co se změnilo a proč

**A. `_DESIGN_NOTES` doplněny ve 21 souborech.** Šablona `test_architecture` je vyžaduje v každém souboru a bez nich by spadla.
- 4 funkce: `make_finding`, `read_pyproject`, `scan_texts`, `validate_library_folder_exists`.
- `__main__.py`: notes stojí před blokem `if`, takže nejsou poslední.
- 16 konstant a vzorů: `MANUAL_CHECKS`, vzory kontrol, `LIBRARY_PREFIX`, `NAME_PATTERN`, `TOKEN_PATTERN` a další.

Obsah konstant jsem ověřil proti zdroji a opravil jsem dvě svoje nepřesnosti. Například `TEMPLATE_KINDS` má čtyři druhy: `copy`, `tokens`, `fill`, `empty`.

**B. Chyby.**
- **B1:** `check_python_agrees` a `check_version_agrees` už nepadají na poškozeném `pyproject.toml`. Nový pomocník `get_project_table` vrací prázdnou tabulku, pokud `[project]` není tabulka. Špatné `classifiers` se berou jako prázdné a výsledkem je nález, ne pád.
- **B2:** `scan_texts` bere řádek podle `\n`, ne přes `splitlines()`. S `\f` a samotným `\r` ukazuje správný řádek, CRLF funguje.
- **B3:** zápis, který disk odmítne, vyhodí nový `GUIDE_WRITE_FAILED_ERROR` místo holého `OSError`. Zpráva říká, že už zapsané soubory zůstanou a příští běh je přeskočí. Kořen, který je soubor, teď zachytí `validate_no_target_conflicts`, i v dry-runu.

**C. Poznámky z minulého kola.**
- **C1:** `validate_relative_path` odmítá i disk (`C:/x`, `C:x`). `create_files` na Windows odmítá `/etc/x` přes `Path.anchor`.
- **C2:** `dist`, `build` a `__DOC__` se ignorují jen v kořeni, nová konstanta `IGNORED_ROOT_FOLDERS`. Knihovna `simplibs-build` tak nemá svůj balíček `build` skrytý. Totéž platí v šabloně `.gitignore` (`/dist/`, `/build/`) i v `create_code_zip` (`EXCLUDED_ROOT_FOLDERS`).
- **C3:** `derive_name_tokens(None)` a podobné vstupy dají `GUIDE_MISSING_PREFIX_ERROR` místo `TypeError`.

**Drobnosti.** Opravil jsem „no a“ v docstringech `check_no_todo_left` a `check_no_tokens_left`. Notes u `check_no_comments_left` obsahovaly zkopírovanou sekci o placeholderech, teď popisují komentář. Komentář v `MANIFEST.toml` ukazuje na `apply.py.tmpl` místo `patch.py.tmpl`. K tomu `*.whl` v `.gitignore` šabloně a v `create_code_zip`.

## Co jsem ověřil

- Všech 70 starých textů se našlo právě jednou.
- Architektonická šablona na výsledku nehlásí chybějící notes.
- Všechny soubory se zkompilují a import balíčku funguje.
- Sondy z minulého kola jsou opravené.
- `new` a `check` na čerstvé knihovně dávají jen nálezy o nedokončeném (comment, placeholder, todo), žádné „agrees“.
- Kopírované soubory jsou po `new` shodné se šablonami.
- Zip skript vynechá `build/` a `*.whl` v kořeni a zachová `src/simplibs/build/`.

Neověřil jsem skutečný `chmod` (sandbox běží jako root, odmítnutí zápisu jsem simuloval) a nic neběželo pod pytestem.

## Co jsem v docs nechal beze změny

Chtěl jsi opravit kód, tak jsem docs nechal být. Při příležitosti by bylo třeba upravit:
- řádek o `dist/`, `build/` v tabulce 4.1 structure guidu (nově `/dist/`, `/build/`, `*.whl`),
- větu „none exists yet“ v `README_GUIDE`,
- 3.4 a 8.4 code guidu (všechny definice mají notes),
- recepty pro úroveň 00: raisery bez knihovny exception a zastínění modulů.

Test „seznamy `.gitignore` a `create_code_zip` jsou shodné“ musí počítat s tím, že `/dist/` a `/build/` odpovídají `EXCLUDED_ROOT_FOLDERS`.

Po spuštění stačí napsat „hotovo“ nebo mi poslat případný výpis chyby. Pak se pustíme do testů, dávka 1 bude `conftest`, konstanty, `errors/`, typy a `names/`.

# Dotaz:

Super a díky moc :-)

A tedy vše prošlo v pořádku  zde je výpis z patche:


A tedy tím pádem už se asi můžeme pustit do testů - a ted ypoprosím napiš mi počet dávek, abych věděl kolik nás toho čeká a zda potřebuješ ode mě ještě nědco vidět, a tedy pokud vše v pořádku pust se do první :-)

# Claude:

Skvělé, patch prošel čistě. Než ti napíšu počet dávek, potřebuju si znovu otevřít testový guide (z předchozích výpisů mi zbyly jen poznámky) a zdroje první dávky, ať je odhad poctivý.

Pytest se v sandboxu nedá stáhnout, takže rehearsal bude přes malý vlastní runner. Čtu ještě recepty a `conftest`.

Mám všechno potřebné. Teď přečtu aktuální zdroje první dávky (`errors/` a `names/`), tak jak jsou po tvém patchi.

Runner je hotový. Teď píšu testy první dávky přímo do pracovní kopie, nejdřív `conftest`.

151 testů prošlo hned napoprvé. To ale nic nedokazuje, dokud je nezkusím rozbít: mutační kontrola a měření pokrytí řádků.

Čeká nás **7 dávek** a nic dalšího od tebe nepotřebuju. Zdrojům z tvého patche věřím, nic jsem nepředpokládal navíc. První dávka je hotová: `tests_batch_01.txt`.

## Počet dávek

| # | Obsah | Souborů |
|---|---|---|
| 1 | `conftest`, `errors/`, `logic/names/` | 10 |
| 2 | `logic/manifest/` | 14 |
| 3 | `logic/scaffold/` | 14 |
| 4 | `logic/check/` helpery a validace (konstanty, `scan_texts`, `read_repository_texts`, …) | 16 |
| 5 | `logic/check/` samotné kontroly, `Finding`, `check_library` | 13 |
| 6 | `cli/` a `test___main__.py` | 8 |
| 7 | `tests/integration/`, `test_public_api.py`, `test_architecture.py` | asi 7 |

Dohromady 73 zrcadlených souborů, `__main__`, dva kořenové a integrační.

## Dávka 1

Spuštění: `python _create_files.py tests_batch_01.txt`, potom `pytest --cov`.

- **`tests/conftest.py`** obsahuje blok D (platformní markery a `symlink_or_skip`) a fixturu `assert_card`. Ta porovná celou kartu `GuideError` (`error_name`, `what`, `value`, `expected`, `how_to_fix`). Je to náhrada za `assert_exception_function`, který tu být nemůže. Další fixtury (například malý `templates_root`) přidám v dávkách, kde je poprvé potřeba.
- **`GuideError` a `build_error_message`** mají hotové testy. Text chyby je ověřený doslovně. Konstanty `LIBRARY_PREFIX` a `NAME_PATTERN` mají tabulky přijatých a odmítnutých tvarů, včetně `"abc\n"`, `"a٣"` a `"a１"`.
- **`derive_name_tokens` a `validate_library_folder_name`** mají testy tří odmítnutí (prefix, tvar, klíčové slovo). Pinuje se jejich pořadí a také to, že chyba nese správnou hodnotu. Ověřuje se i to, že `None`, `5` a `bytes` dají `GUIDE_MISSING_PREFIX_ERROR`, tedy chování po opravě C3.
- **Tři raisery** mají každý vlastní soubor.

Dva ohledy: `GuideError.__mro__[1] is Exception` je pinnutá vlastnost z design notes („stojí sám a bez podtříd“). `simplibs-match` a `simplibs-none` jsou povolené názvy a mají v tabulce testy.

## Ověření v sandboxu

- **Rehearsal:** 151 testů prošlo, ale pod mým náhradním runnerem, ne pod pytestem. Pytest tu není a nelze ho stáhnout.
- **Mutace:** rozbil jsem kód v 21 místech (prefix, vzor, pořadí pravidel, `repr`, `expected`, odsazení kroků a další). Testy zachytily všechny kromě jedné ekvivalentní mutace, u které pomlčka v kontrole klíčového slova nic nemění.
- **Pokrytí:** řádky `errors/` a `logic/names/` 98,5 %. Jediný chybějící řádek je `if not (` přes víc řádků, což je artefakt měření trace. Pokrytí větví jsem neměřil.
- **Lint:** žádný docstring v testech, všechny funkce mají `-> None`, žádný nepoužitý import. Dávka se rozbalila přes skutečný `_create_files.py`.

Opravdové ověření je tvůj běh. Pošli prosím poslední řádek (`passed`/`failed`) a tabulku pokrytí. Pokud něco spadne, vyřeším to před dávkou 2.

# Dotaz:

Super a díky moc :-)

A tedy všechny testy prošli takže můžeš klidně pokračovat další várkou :-)

# Claude:

Navazuju na dávce 5. Zbývá si znovu přečíst zdroje zbylých šesti kontrol (`check_no_*`, `check_python_agrees`, `check_version_agrees`).

# Dotaz:

Super a díky moc :-)

A ted yzase nám během generování došel free kredti - který už je tedy obnovený - a tedy zase tě poproím zda by si mohl navázat a pokračovat dál :-)

A tedy nejprve mi vypiš to co máme - naposled mi přišlo že se kredit vyčerpal strašně rychle tak nevím zda už nejsem ve stavu kdy jen na čtení toho co už máš se spotřebuje celý kredit - a tedy nejprve pošli to vše co už máš  aaž pak ověřuj zda je to vše a podle toho poznáme jak na tom jsme :-)

# Claude:

Nejdřív jen vypíšu, co máme, a nic dalšího nečtu ani neověřuju.

Všechno, co existuje, jsem právě poslal znovu. Je to šest souborů a všechny jsou i na disku v sandboxu.

## Co máme

| Soubor | Obsah | Stav |
|---|---|---|
| `apply_code_1.py` + `code_batch_01.txt` | opravy kódu (A, B, C) | u tebe spuštěno |
| `tests_batch_01.txt` | `conftest`, `errors/`, `names/` | u tebe prošlo |
| `tests_batch_02.txt` | `manifest/` | u tebe prošlo |
| `tests_batch_03.txt` | `scaffold/` | u tebe prošlo |
| `tests_batch_04.txt` | `check/` helpery a validace | u tebe prošlo (821 passed, 2 skipped) |

Aktuální stav je tedy 821 testů a pokrytí 75 % celkem. `errors/`, `names/`, `manifest/`, `scaffold/` i helpery a validace `check/` mají 100 % řádků i větví.

## Co chybí a v jakém stavu

- **Dávka 5** (samotné kontroly: `Finding`, `MANUAL_CHECKS`, devět `check_*`, `check_library`) **nemá napsaný jediný test**. Zatím jsem jen dvakrát přečetl zdroje, výsledek jsem neuložil jinam než do tohoto vlákna, a při přerušení se mi výpisy z čtení ztratily. Žádný soubor dávky 5 proto není.
- **Dávka 6** (`cli/`, `__main__`) a **dávka 7** (integrační testy, `test_public_api`, `test_architecture`) také zatím nezačaly.

## K tvé obavě s kreditem

Tvůj odhad podle mě sedí. Nejvíc kreditu mě stojí čtení zdrojů, které se mi při každém přerušení z kontextu ztratí a musím je číst znovu. Dávka 5 má navíc 13 zdrojů a řada z nich se prolíná. Doporučuju proto dávku 5 rozdělit na dvě poloviny (5a a 5b), aby se každá vešla do jednoho nepřerušeného průchodu:

- **5a:** `Finding`, `MANUAL_CHECKS`, `check_files_exist`, `check_files_match_template`, `check_license_year_agrees`, `check_namespace_has_no_init` a čtyři jednoduché `check_no_*`.
- **5b:** `check_python_agrees`, `check_version_agrees` a `check_library`.

Pokud souhlasíš, pustím se rovnou do 5a. Pokud kredit zase dojde, nic už nebudu číst dvakrát, hotové soubory ukládám průběžně.

# Dotaz:

Super a díky moc :-)

a tedy souhlas s rozdělení a zkus tedy schválně 5a dávku a uvidíme :-)

# Claude:

Pouštím se do 5a. Nejdřív jednou přečtu šest zdrojů, které mi zbývají (`check_no_*` mám ještě v kontextu), a hned potom píšu a průběžně ukládám.

Zdroje mám načtené. Píšu první polovinu souborů dávky 5a a ihned je spouštím.

Šest souborů prochází. Teď čtyři jednoduché `check_no_*`.

Chyba je v mém testu, ne v kódu: `<b>` je HTML tag, takže placeholder není. Opravím ho na `<x>` a `<y>` a dávku uložím znovu.

Přežila jediná mutace: `!=` → `<` v porovnání roků, protože můj test měl licenci starší než release. Přidám případ, kdy je licence mladší než release.

Dávka 5a je hotová, v souboru `tests_batch_05a.txt`: 10 souborů a 79 nových testů. Tvůj pytest by měl po jejím spuštění hlásit 900 passed a 2 skipped. Půlka dávky 5 se vešla do jednoho nepřerušeného průchodu, takže rozdělení pomohlo.

Spuštění: `python _create_files.py tests_batch_05a.txt`, potom pytest s pokrytím jako obvykle. Dávka nic nepřepisuje, jsou v ní jen nové soubory pod `tests/logic/check/`.

## Co dávka pokrývá

- **`Finding` a `MANUAL_CHECKS`:** typ a seznam šesti bodů, které žádný nástroj neodpoví (jedna věta na řádek, bez duplicit, body o CHANGELOG, `py.typed`, tajemstvích a zelené CI).
- **`check_files_exist` a `check_files_match_template`:**
  - Složka místo souboru se počítá jako chybějící.
  - Pracovní soubory (`_create_files*`, `__DOC__/…`) se nevyžadují a smí se lišit.
  - Porovnání jde po bajtech, takže rozdíl v koncích řádků je nález.
  - `tokens` a `fill` se smí lišit a chybějící soubor tady nehlásí nic.
- **`check_license_year_agrees`:** shodný rok, starší i mladší licence, nejnovější release, chybějící `LICENSE`/CHANGELOG, release bez data nebo s `YYYY-MM-DD`. Bez čeho porovnávat, nehlásí se nic.
- **`check_namespace_has_no_init`:** `src/simplibs/__init__.py` je nález, `__init__.py` samotného balíčku ani `src/__init__.py` ne.
- **`check_no_comments_left` a `check_no_placeholders_left`:** hledají jen v README a CHANGELOG, jinde je komentář nebo placeholder míněný.
- **`check_no_todo_left` a `check_no_tokens_left`:** hledají v celé složce a každá kontrola hlásí vlastní jméno a dvojtečkovou strukturu `id`.

## Ověření v sandboxu

- Pod mým runnerem prošlo 900 testů, 2 přeskočeny (skutečný `chmod` pod rootem). Dávka se rozbalila na čisté kopii po dávkách 1 až 4.
- Z 21 mutací kódu přežila jediná: `!=` → `<` v porovnání roků v `check_license_year_agrees`. Měl jsem testy jen s licencí starší než release. Doplnil jsem případ s mladší licencí a pak zachytily jak `<`, tak `>`.
- Jeden test padl kvůli mojí chybě (`<b>` je HTML tag, tedy ne placeholder), opravil jsem ho před uložením.
- Z celé složky `check/` zbývá nepokryté jen to, co patří do 5b: `check_library`, `check_python_agrees` a `check_version_agrees`. Pokrytí je tedy 80 % řádků, zbytek čeká na další dávku.

Pošli prosím poslední řádek `passed`/`failed` a tabulku pokrytí. Další je 5b: `check_python_agrees`, `check_version_agrees` a `check_library`. Zdroje prvních dvou už mám přečtené, `check_library` si přečtu jako první věc, takže by se to mělo vejít do jednoho průchodu.

# Dotaz:

SUper a tedy klidně rovnou pokračuj a já si to tu zatím spracuji a pak dám vědět jak to dopadlo .-)

# Claude:

Pokračuju 5b. Zdroje `check_python_agrees` a `check_version_agrees` mám ještě v kontextu, takže si přečtu jen `check_library`.

`check_library` je jasné. Nejdřív píšu `check_python_agrees` a `check_version_agrees`, tedy ty dvě, kde se opravovaly pády (B1).

Teď `check_version_agrees` a hlavní `check_library`, kde ověřím sestavení kostry, pořadí všech deseti kontrol a zarovnání s `pending` záznamem uprostřed manifestu.

Chyba je v mém náhradním runneru: neumí fixtury definované přímo v testovém modulu (skutečný pytest ano). Doplním to do runneru.

To je opět má chyba v očekávání: ABOUT se čte dřív než manifest, takže bez ABOUT šablony přijde `GUIDE_ABOUT_MISSING_ERROR`. Test dostane ABOUT, ať selže právě manifest.

148 testů prochází. Mutace nad třemi kontrolami, protože tady je nejvíc logiky (pořadí, řazení verzí, zarovnání druhů).

Obě mezery jsou zavřené. Lint, pokrytí celé složky `check/`, finální uložení dávky a ověření na čisté kopii po všech dávkách.

Dávka 5b je hotová, v souboru `tests_batch_05b.txt`: 3 soubory (`check_python_agrees`, `check_version_agrees`, `check_library`), celkem 79 nových testů. Po jejím spuštění by tvůj pytest měl hlásit zhruba 979 passed a 2 skipped. Složka `logic/check/` má v mém měření 100 % řádků.

Spuštění: `python _create_files.py tests_batch_05b.txt`, potom pytest s pokrytím. Dávka nepřepisuje nic, jsou v ní jen tři nové soubory pod `tests/logic/check/`.

## Co dávka pokrývá

- **`check_python_agrees`:**
  - Opravené pády (B1) jsou pinnuté: `project` jako text, číslo nebo seznam a `classifiers` jako číslo, text nebo prázdný seznam už končí nálezem, ne výjimkou.
  - Verze matrixu se řadí číselně, takže 3.9 je před 3.10, a duplicita v matrixu se hlásí jednou.
  - Problémy jednoho souboru jsou jedna věta oddělená `; `. Soubory jsou řazené podle cesty.
  - Bez `tests.yml` se klasifikátory nesrovnávají.
- **`check_version_agrees`:** shodná i rozdílná verze, nejnovější release je první nadpis, `v0.1.0` není `0.1.0`, `pyproject.toml` mimo TOML se hlásí dřív než chybějící nadpis. Chybějící verze se ukáže jako `None`.
- **`check_library`:** je nejdůležitější soubor dávky.
  - Čerstvá knihovna z jednoduchých šablon nemá žádný nález.
  - Všech deset kontrol se spustí v pevném pořadí (jeden test staví složku s jedním problémem od každé).
  - Zarovnání druhů se zkouší s `pending` záznamem uprostřed manifestu. Druhy navíc pochází z předaných šablon, ne z balíčku.
  - Cesta `.`, cesta s `..`, chybějící složka, soubor místo složky, špatné jméno složky a rozbité šablony.
  - Pracovní složky (`__DOC__`, `.venv`) se neprohledávají a `templates_root` je keyword-only.

## Co se při psaní zjistilo

- Jeden test jsem musel opravit proto, že `plan_scaffold` čte ABOUT šablonu **dřív** než manifest. Rozbitý manifest bez ABOUT proto dá `GUIDE_ABOUT_MISSING_ERROR`, ne `GUIDE_MANIFEST_UNREADABLE_ERROR`. Je to konzistentní s poznámkou, že se jméno kontroluje jako první, ale není to nikde výslovně zapsané. Stačí si to pamatovat.
- Přibyla pravda o obou chybných očekáváních, kterým jsem se při testování nevyhnul: u matrixu s 3.10 vzniknou **dva** nálezy (matrix i klasifikátory), ne jeden.

## Ověření v sandboxu

- Celek prošel pod mým runnerem: 979 passed, 2 skipped. Dávka se rozbalila na čisté kopii po všech předchozích.
- Z 30 mutací kódu přežily tři. Dvě odhalily skutečné mezery v testech a obě jsem uzavřel: duplicitní verze v matrixu bez klasifikátoru a `load_manifest(None)` v `check_library` (druhy se brazí z balíčku). Třetí (`read_repository_texts(folder)` místo `root`) je ekvivalentní mutace, protože `resolve()` jen normalizuje cestu.
- Po opravě je zachycena i první z nich.

Pošli prosím poslední řádek `passed`/`failed` a tabulku pokrytí. Pak nás čeká dávka 6 (`cli/` a `__main__`) a dávka 7 (integrační testy, `test_public_api`, `test_architecture`). Dávku 6 začnu zdroji `cli/` a rozdělím ji, jestli bude třeba, na dvě poloviny.

# Dotaz:

SUper a díky moc :-)

A tedy i u mě vše sedí, takže klidně pokračuj :-)

# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



