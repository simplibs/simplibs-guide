# Dotaz:

Ahojky :-)

Nahraji ti zde nějaké soubory a zítra nad nimi budeme pracovat :-)
A ted ynahrávám ti je dnes tak aby se do zítra stačil znovu obnovit ktrredit který se vypotřebuje na jejich nahrátí, a tedy zítra jsme mohli o oto více dělat :-)
1) Zip s docs z knihovny k guide pro můj simplibs knihovnáí mikrosystém:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/docs.zip

2) První dotaz a dopověď z minulého vlákna:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/tests/chat.md

3) assert funkce které jsi tam po mě chtěl:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/tests/asserts.zip

A zip s testy pro poslední knihovnu kde e část  nich použita:
file:/G:/!!!PYTHON/simplibs/LIBS/03-05__EXTRACTOR_HTML/simplibs-extractor-html/tests/tests.zip


A tedy zítra pak budeme pracovat na té části pro tyto asserty, takže dneska veškerý kredit použij na načtení těch podkladů - ideálně asi začni tím md souborem kde je přepis prvního dotazu z minulého vlákna z ktrého pochopíš o co jde :-) A ted dy zde řešíme jen tu část s asserty a tedy pokud můžeš si to vše zmapovat a napsat co vše bude potřeba odemě ještě odat a pak i vytvořit plán cesty  - tedy kroky pro toto vlákno a tuto část :-)

# Claude:

Začnu tím, že se podívám, jak se zipy správně číst, a pak je rozbalím a zmapuju.

Čtu zip s assert funkcemi: profily jsem dočetl, `assert_action` rodinu právě také, teď jdu na README k actions, rules a validate. Pak přijdou exception, object a testy z HTML add-onu.

Zbývá projít, jak testy z HTML add-onu asserty používají, a ověřit, co v zipech chybí. Pak napíšu mapu a plán.

Hotovo, načetl jsem všechno, co k assert funkcím potřebuju. Čtení jsem měl zaměřené jen na assert funkce: z `docs.zip` jsem otevřel jen `section_testing_tools`, `README_GUIDE_TESTS` a `section_testing_setup`. Z README u objektů a exceptions jsem četl přehledy a signatury, ne každý řádek.

## Co v podkladech je

| Zdroj | Obsah | Použitelnost |
|---|---|---|
| `assert_profile` + 3 čepele | **kód i README** (`README_EXTRACTOR_TESTING.md`, 35 kB) | úplné |
| `assert_action`, `assert_action_alias` + 4 čepele | **kód i oba README** | úplné |
| `assert_type_contract`, `assert_type_validate_call_integration`, `assert_validate_wrapper` | **kód i 3 README** | úplné |
| `simplibs-exception/testing` | celý kód včetně `asserts/`, `orchestrators/`, `tools/` a všech README | úplné |
| `assert_rule_contract` + 6 čepelí | **jen README a testy nástroje** (`test_assert_rule_*.py`), **kód chybí** | částečné |
| `simplibs-object/testing` | **jen 4 README a testy nástroje** (`testing_object/…`), **kód chybí** | částečné |
| `assert_pattern` (regex) | **nic**, ani kód, ani README | chybí |
| `assert_round_trip` (serialize) | **nic**, ani kód, ani README | chybí |
| `tests.zip` | skutečné použití: `assert_profile` ×13, `assert_action` ×8, `assert_rule_contract` ×9, `assert_exception_function` ×1 | jen pro 4 nástroje |

Pro `assert_type_contract`, `assert_validate_wrapper`, `assert_exception_class`, objekty, `assert_pattern` a `assert_round_trip` tedy nemám žádný skutečný test, jen ukázky v README.

## Co jsem při čtení našel

**Karta `assert_profile` je zastaralá.**
- Karta i „Open questions“ tvrdí, že nástroj nemá README. Přitom existuje `README_EXTRACTOR_TESTING.md`.
- Z README kartě chybí:
  - chyba testu (cesta v obou seznamech, přípona `"*"` nebo `".PY"`) se vyhodí hned jako `AssertionError`, ne jako selhaný subtest;
  - `unchanged_suffixes` ptá se `steps_for(...) is None`, takže pár „text = výsledek“ ho nenahradí;
  - `cover_all_suffixes` u fallbacku `"*"` chce příponu, kterou nezná žádný klíč (např. `.xyz`);
  - tabulka „co to nedělá“ (registrace, `warns`, běh nad soubory).
- Z tabulky „Where the tools differ“ chybí řádek pro `assert_profile`.

**Verbose × „vidím všechny chyby“.**
README profilu zdůrazňuje, že jeden běh ukáže všechno, co je špatně. Naše výchozí `verbose=False` (C3) ale zastaví na prvním selhání. Všech 13 profilových testů z HTML add-onu proto tuhle hlavní výhodu nevyužívá. Společný kontrakt v kartách říká „first failing check stops it“, což platí jen pro `verbose=False`. Je to rozhodnutí k potvrzení: buď to v kartách pojmenovat a nechat, nebo pro velké datové tabulky doporučit `verbose=True`.

**Odkazy v kartách se neshodují s názvy souborů v zipu.**

| Karta odkazuje na | V zipu je |
|---|---|
| `README_ASSERT_TYPE_CONTRACT.md` | `README_ASSERTS_TYPE_CONTRACT.md` |
| `README_ASSERT_TYPE_VALIDATE_CALL_INTEGRATION.md` | `README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md` |
| `README_TESTING_ASSERTS_VALIDATE_WRAPPER.md` | `README_ASSERTS_VALIDATE_WARPER.md` (překlep „WARPER“) |

Nevím, jestli se v repozitářích soubory jmenují jako v zipu. Je potřeba ověřit na GitHubu. V zipu se také srazily dva `README_BULK_TEST.md` (objektový a exception).

**Pasti z kódu, které karty nemají.**
- `assert_action`
  - Async se spouští přes `asyncio.run`, takže nástroj nejde volat z testu, který už běží v event loopu (pytest-asyncio).
  - Akce bez `use_validations` spadne na `deep_check` (chybí `_input_type`), takže má dostat `deep_check=False`. Karta zmiňuje jen řetězce presetů.
  - Chybějící `expected_outputs` vyhodí `ValueError`, ne `AssertionError`.
- `assert_action_alias` volá `alias.__name__`. Pro objekt bez `__name__` (instance akce, `partial`) spadne s `AttributeError`. Jako jediný z rodiny nepoužívá `maybe_subtest` a prefix skládá jinak.
- `assert_type_contract` nepředává `expected_description` ani `rule_factory`. Popis typu se tedy nedá pinnout a konstruktor guard nejde otestovat, a karta to neříká.
- `assert_exception_class` má parametry `exact_match`, `startswith`, `verbose_constructor` a vrací vytvořenou instanci. Karta zmiňuje jen `expected_parents` a `deep_check`.
- `maybe_subtest`, `Kwargs`, `FuncCase` a atomické `assert_class_*`, `assert_function_*`, `assert_exception_fields` v katalogu nejsou. `maybe_subtest` přitom používají všechny ostatní nástroje, takže stojí za zmínku.

**Co je v kartách v pořádku.** Tabulka rozdílů mezi nástroji, `ParamError` × `ValidationError` u konstruktoru, `deep_check` default u `exceptions_bulk_test` a formát `invalid_init_params` odpovídají kódu.

## Co po tobě budu potřebovat

**Nutné (dnes tam nic není):**
1. Složka `testing/` ze `simplibs-regex`, tedy kód `assert_pattern` a `README_REGEX_TESTING.md`, plus 1–2 skutečné testy s `flags=` a `finds=`.
2. Složka `testing/` ze `simplibs-serialize`, tedy kód `assert_round_trip` a `README_SERIALIZE_TESTING.md`, plus 1–2 skutečné testy (ideálně jeden s `register_type` a fixturou s `unregister_type`).

**Důležité:**
3. Kód `assert_rule_contract.py` a jeho 6 čepelí (`assert_rule_is_valid`, `_validate`, `_build_exception`, `_describe`, `_slots`, `_param_error`). Je to nejpoužívanější nástroj a chci ověřit README proti kódu a přečíst `_DESIGN_NOTES`. Samotné README stačí na kartu, ne na ověření pastí.
4. Po jednom skutečném testu pro `assert_type_contract` (nejlépe z `simplibs-types` se seznamem v `expected_error_name`), `assert_validate_wrapper` a `assert_exception_class`.
5. Kód `simplibs-object/testing` (`assert_simple_object`, `assert_simple_mixin`, `bulk_test`, `containers/`) a 2–3 skutečné testy z loggeru. README mám, takže bez kódu mohu napsat kartu, jen neověřím pasti.

**Dobré mít:** `__init__.py` ze `testing/` všech knihoven (co se exportuje odkud, třeba `assert_pattern` se z `simplibs.regex` neimportuje) a výpis `pyproject.toml` sekce `[dev]` s `pytest>=9`.

Doporučuji poslat to po skupinách, ať se čtení vejde do jednoho vlákna: nejdřív body 1 a 2, pak 3 a 4, nakonec 5.

## Plán vlákna

1. **Rozhodnutí před psaním.** Kolik detailu mají karty mít, čepele jako řádky v tabulce nebo vlastní karty, a verbose výchozí (viz výše).
2. **Opravy bez nových podkladů.** Karta `assert_profile` (README existuje, tabulka rozdílů, past s `verbose`), oprava odkazů v kartách, past `asyncio.run`, `deep_check` u akcí bez validací, `__name__` u aliasů, `assert_type_contract` bez popisu a konstruktoru, parametry `assert_exception_class`.
3. **Nové karty podle dodaných podkladů:** `assert_pattern` a `assert_round_trip` (po dodání bodů 1 a 2).
4. **`assert_rule_contract`:** ověřit kartu proti kódu (po bodu 3) a doplnit tabulku čepelí.
5. **Objektová rodina** (po bodě 5) a případně **toolkit exception** (`maybe_subtest`, `Kwargs`, `FuncCase`, atomické asserty) jako krátká sekce.
6. **Krátká sekce „Čepele a atomické asserty“** s tabulkou, kdy volat čepel samostatně (`assert_profile_selection` je dobrý příklad).
7. **Dodání:** úpravy `section_testing_tools.md` a `README_GUIDE_TESTS.md` jako `apply_*.py`, podle vašeho zvyku.

Pořadí 2 a 3 můžeme v dalším vlákně obrátit, pokud pošleš podklady hned.

Je ještě něco, na co se mám při příštím čtení soustředit víc? A potvrzuješ, že chceš v kartách řešit i čepele, nebo jen orchestrátory?

# Dotaz:

Super a díky :-)

a tedy pro mě je nový den a tedy můžeme na první krok, kde píšeš rozhodnutí před psaním - a tedy poprosil bych tě zda by jsi mi každou otázku kterou máš mohl napsat, vždy i s možnostmi které připadají v úvahu, jejich případné klady a zápory, a pak co by jsi mi doporučil a proč :-)

# Claude:

Dobré ráno! Rozhodnutí mám sedm, seřazená tak, jak na sobě závisí. U každého jsou možnosti s klady a zápory a moje doporučení.

## 1. Jak podrobné mají karty být

Dnes má karta: *Tests / Use when / Not for / příklad / Watch for / odkaz na README*. Parametry v ní záměrně nejsou, protože je vlastní README knihovny.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Zůstat u dnešní hloubky** | Karty jsou krátké a jednotné. Pravidlo „guide vlastní *kdy a jak*, README parametry“ zůstává čisté. | Pro `assert_pattern` a `assert_round_trip` bez README by nikdo nenašel, co volat. |
| **B. Přidat tabulku parametrů ke všem** | Karta je samostatná. | Dvě místa pravdy, parametry se rozejdou s README (u akcí už mají pět klíčových slov víc, než karta zmiňuje). |
| **C. Hybrid:** A, a navíc u každé karty krátká tabulka „co nástroj kontroluje / jak se jmenují subtesty / co hlásí při chybě“ | Přidává to, co README často nemá a co potřebuje ten, kdo čte report testů. Parametry zůstávají v README. | Karty povyrostou asi o třetinu. |

**Doporučuji C.** README profilu už tuhle informaci má (jména subtestů, texty chyb) a při čtení reportu je to nejužitečnější. Guide ji tak nezduplikuje, jen ukáže, jak ji číst.

## 2. Čepele: řádky tabulky, vlastní karty, nebo samostatná sekce

Čepele jsou malé nástroje pod orchestrátorem (`assert_profile_selection`, `assert_action_raises`, `assert_rule_is_valid` a další).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Tabulka čepelí v kartě orchestrátoru** (jméno, co kontroluje, kdy ho volat samostatně) | Čtenář vidí vše na jednom místě. Odpovídá tomu, jak to dělají README. | Karta u `assert_rule_contract` (6 čepelí) bude dlouhá. |
| **B. Každá čepel vlastní karta** | Úplné. | Katalog naroste o 20+ karet, které skoro nikdo nepoužije samostatně. |
| **C. Zvláštní sekce „Čepele“ na konci katalogu** | Karty orchestrátorů zůstanou krátké. | Čtenář musí skákat mezi dvěma místy. |

**Doporučuji A, ale jen pro čepele, které dává smysl volat samostatně.** Jsou to hlavně `assert_profile_selection` (test jen výběru souborů) a `assert_type_validate_call_integration` (jen zapojení do `@validate_call`). Ostatní čepele se jen vyjmenují v jedné větě. Dovolí nám to u `assert_action` psát, že `assert_action_construction` opravdu běží, jen když zadáš `action_class` a `invalid_init_params`.

## 3. Výchozí `verbose`

Dnes máme `verbose=False` (C3). README profilu přitom zdůrazňuje, že jeden běh ukáže všechny chyby profilu, což platí jen s `verbose=True`. S `False` se zastaví první selhání.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Beze změny: vždy `verbose=False`** | Jednotné, krátké zprávy, rychlejší běh. Už to tak mají všechny testy z pilotů. | U velkých datových tabulek (profily, `invalid_values` se 10 hodnotami) se opravuje po jedné chybě. |
| **B. Vždy `verbose=True`** | Vidíš všechno najednou. | Spousta subtestů v reportu. Spadne-li něco hned, report je nepřehledný. Mění se konvence C3, tedy všechny testy. |
| **C. `False` jako výchozí, `True` doporučený pro velké datové tabulky a při ladění** | Zachová C3 a využije hlavní přednost nástrojů tam, kde pomůže. | Je to výjimka, kterou si čtenář musí pamatovat. |

**Doporučuji C.** Nechceš měnit už zavedenou konvenci, ale zapsat ji s výhradou: po prvním selhání nasaď `verbose=True`, uvidíš všechno naráz. Tím se ukáže, že `False` je volba, ne omezení nástroje.

## 4. Co s pastmi, které jsou spíš chyby nebo zvláštnosti nástrojů

Šlo by o tyto: `asyncio.run` nejde z už běžícího event loopu, `assert_action_alias` volá `alias.__name__`, `assert_type_contract` nepředává `expected_description` ani `rule_factory`, `assert_action_io_types` selže pro akci bez validací.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Všechno zapsat do guidu jako past** | Čtenář se vyhne chybě hned. | Guide pak popisuje chyby, které jednou opravíš v kódu. Dokumentace zastará. |
| **B. Nic nepsat, opravit v kódu** | Guide zůstane čistý. | Než to opravíš, na to někdo narazí (jako v pilotech). |
| **C. Rozdělit:** do guidu jen pasti, které se nemění (design rozhodnutí, např. akce bez validací patří na `deep_check=False`), ostatní do seznamu úprav kódu | Guide nelže a nic neuteče. | Vyžaduje jedno rozhodnutí u každé pasti. |

**Doporučuji C.** Rozdělení navrhnu já, ty jen potvrdíš. Podle mého by do kódu patřily: `__name__` u aliasu (stačí `getattr` s náhradou), pinování `expected_description` u typů (je to jedna řádka) a podpora běžícího loopu. Do guidu by šla jen `deep_check=False` u akcí bez validací a to, že async test se nedá spustit z async testu.

## 5. Kde mají být atomické asserty a toolkit z `simplibs-exception`

Jde o `maybe_subtest`, `Kwargs`, `FuncCase`, `assert_class_*`, `assert_function_*`, `assert_exception_fields`. Tyto nástroje se v testech používají nebo používají vnitřně, ale katalog je dnes nezná.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Do `section_testing_tools`, krátká sekce na konci** | Všechno o nástrojích je na jednom místě. | Soubor má už dnes 20 kB. |
| **B. Samostatný soubor `section_testing_toolkit.md`** | Katalog zůstane čitelný. Dá se linkovat z `README_GUIDE_EXCEPTION_FUNCTION`. | Nový soubor, nový odkaz z README guide. |
| **C. Jen odkaz na README knihovny, bez vlastní sekce** | Nic nepřibývá. | Zůstane mezera, `maybe_subtest` se objeví v testech a nikdo neví, co to je. |

**Doporučuji A, ale jen krátce:** tabulka s pěti řádky (nástroj, k čemu, kdy se používá přímo) a odkaz. `maybe_subtest` potřebuje člověk, který píše **vlastní** asserty, a to je téma pro „guide pro tvorbu nového nástroje“, který je v open questions. Důkladnější rozpracování tam patří, ne sem.

## 6. Datové tabulky v testech: konstanty na úrovni modulu

V `tests.zip` mají všech 13 profilových testů stejný tvar: `INCLUDED`, `EXCLUDED` a `STEP_CASES` jako konstanty nad funkcí a samotné volání je krátké. Karta z CSS pilotu má všechno inline v jednom volání.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Příklad zůstane inline** | Kratší, vidíš celé volání naráz. | U skutečných profilů je volání na 30 řádků a špatně se čte. |
| **B. Příklad s konstantami nad funkcí a komentář k formátu dat** | Odpovídá reálným testům. Konstanty jsou čitelná dokumentace (viz `INCLUDED` v `test_JINJA_CLEAN`). | Příklad je delší. |
| **C. Obojí:** inline pro malé, konstanty pro velké | Pokrývá všechny případy. | Čtenář má dvě varianty. |

**Doporučuji C** s jednoduchým pravidlem: pokud tabulka přesáhne zhruba osm řádků, vyndej ji do konstanty. Funguje i pro `assert_rule_contract` s dlouhými `invalid_values`, kde to dnes děláme (`TAKEN`/`LEFT_OUT` v `test_DOT_NAME`).

## 7. Jak označit karty bez skutečného testu

Pro `assert_type_contract`, `assert_validate_wrapper`, `assert_exception_class`, objekty, `assert_pattern` a `assert_round_trip` zatím nemám skutečné testy z pilotů. Karty budou vycházet z README a kódu.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Označit štítkem** (např. *potvrzeno během / ze zdroje*) | Čtenář ví, čemu věřit. Navazuje na dnešní „*unused so far*“. | Štítky je třeba udržovat. |
| **B. Neoznačovat** | Karty vypadají stejně. | Neověřená karta vypadá jako ověřená. |
| **C. Označit jen u neověřených** | Minimum práce. | Čtenář si musí domyslet, že ostatní ověřené jsou. |

**Doporučuji A**, ale v jednotném tvaru, který už máš: hlavička souboru „*Described from their code, READMEs and real tests*“ doplněná u každé karty jednou větou *„Confirmed by: pilot CSS, HTML add-on“* nebo *„From the code and README only“*. Jakmile pošleš skutečné testy, štítek se změní bez zásahu do zbytku karty.

## Souhrn doporučení

| # | Rozhodnutí | Doporučení |
|---|---|---|
| 1 | Hloubka karet | **C**, hybrid s tabulkou subtestů a hlášek |
| 2 | Čepele | **A**, tabulka v kartě, samostatně jen ty užitečné |
| 3 | `verbose` | **C**, `False` výchozí, `True` pro velké tabulky a ladění |
| 4 | Pasti × chyby | **C**, rozdělit: design do guidu, chyby do seznamu pro kód |
| 5 | Toolkit z exception | **A**, krátká tabulka na konci katalogu |
| 6 | Datové tabulky | **C**, inline malé, konstanty velké |
| 7 | Štítek důvěry | **A**, jedna věta u každé karty |

Napiš, kde souhlasíš a kde chceš jinak, a pak napíšu návrh oprav z kroku 2 plánu. Případně jen odepiš „vše podle doporučení“ a rovnou začnu. Ještě bych si od tebe potřeboval ověřit jedno: **jak se dnes soubory README opravdu jmenují v repozitářích** (viz neshodné odkazy z včerejška), ať karty neodkazují na neexistující stránky.

# Dotaz:

Super a tedy kromě 4 bodu (pasti a chyby) souhlas se všemi ostatními - tedy s tím jaké navrhuješ řešení - a tedy to čím bych začel je že se zaměříme na přepis všech chyb v assertech - a edy představoval bych si to tak, že mi vždy jen uvedeš cestu, kde daný assert leří - nebo alespoň jeho knihovnu a přepíšeš mi ho do správně podoby tak aby byl konzistentí a bez případných chyb - přeci jenom vznikaly samostatně a odděleně takže je dobré nad nimi udělat takovouto auditní kontrolu a opravu tak aby byli všechny v pořádku a správné.

s tím že mi tedy přepisuj jen ty které je potřeba měnit.

a tedy tím zísskám soubory ve správné podobě, které si pak rosdistribuji do jednotlivých knbhioven a rovnou jim pak upravím i jejich readme podle změn - takže readme řešit nemusíš a ted yjen mi vytvoř dávku pro create_files, která mi do jednoho soubory - třeba new_asserts všechny soubory vytvoří a bvytvoří mi i tabulku kde bude uvedeno do kterých knihoven patří a co se vše měnilo - a já pak tyto soubory rosdistribuji a podle popisu změn nechám upravit i readme - tedy toto už nebude dělat zde, ale v novém vláknu  - a zde jen budeme vědět e tento problém reálně už neexistuje - a ted ynebudem ho muset nějak polovičatě řešit :-)

A ted ypokud souhlasíš vytvoř mi banch textový soubor který by mi vytvořil všechny nové assert funkce včetně jejích desing notes, tak abych s nima jen mohl pak přepsat ty původní - a tedy po tomto kroku pak budeme pokračovat podle našeho plánu zde a distribuci do knihoven si pořeším v jiném vláknu :-)

s tím že kdyby jsi ode mě pro to potřeboval ještě nějaké kody tak napiš :-)

# Claude:

Nejdřív se podívám na formát vaší dávky (`create_files`) a dočtu zbytek exception kódu, který jsem zatím jen prolétl. Audit musí být opravdu úplný.

# Dotaz:

SUper a díky moc :-)

a tedy povedlo se nám vyčeprat free kredit - který už je tedy zase obnovený - a tak jen poprosím aby jsi navázal tam kde jsi skončil a pokračoval dál :-)

# Claude:

Navazuju: zbývá dočíst `bulk_test` a `FuncCase`, ověřit podezřelá místa v sandboxu a pak napsat dávku. Teď dočítám zbytek kódu.

Mám přečtené všechno, co jde auditovat (exception, actions, validate, extractor). Teď připravím opravy skriptem, aby nedošlo k chybám při přepisu, a ověřím je na maketách pytestu.

# Dotaz:

Super a díky moc .-)

A tedy opět se nám vyčerpal a obnovil kredit - takže jen poprosím aby jsi navázal a pokračoval dál :-)

# Claude:

Skript spadl na jednom patchi (docstring `compare_values` vypadá trochu jinak, než jsem čekal). Podívám se na přesný text a opravím to.

Soubory se vygenerovaly a překládají se. Teď je ověřím na maketách pytestu a knihoven, aby nešlo jen o syntaxi.

Všechno prošlo. Sestavím dávku (soubory + tabulka změn jako `CHANGES.md` uvnitř) a ověřím ji vaším vlastním `create_files` skriptem (`plan()` i zpětné rozbalení a porovnání).

Dávka `new_asserts_batch.txt` je hotová. Má 18 souborů: 17 přepsaných `.py` a `new_asserts/CHANGES.md` s celou tabulkou změn. Rozbalil jsem ji vaším `create_files.py` (dry-run i ostrý běh) a výsledek je shodný s mými soubory.

Každý přepsaný soubor jsem spustil proti maketě pytestu a knihoven, ne proti skutečným knihovnám. Před distribucí proto pusťte testy každé knihovny, hlavně kvůli změnám označeným ⚠ níže.

## Co jsem opravil

| Knihovna | Soubor | Co |
|---|---|---|
| exception | `assert_function_raises` | Když funkce nic nevyhodila a `verbose=True`, test spadl nesrozumitelnou chybou. Teď dostanete jasnou zprávu. |
| exception | `exceptions_bulk_test` | Položka `(ExcClass, func)` bez parametrů nemohla nikdy projít, přitom je to ukázka přímo v design notes. |
| actions | `assert_action_construction` | `None` v seznamu typů výjimek (znamená „přeskoč“) končilo `TypeError`. |
| actions | `assert_action_alias` | Spadl na aliasu bez `__name__` a smoke test se tiše přeskočil, když chyběl jeden z páru parametrů. Přepsáno. |

Tyto tři chyby jsem nejdřív reprodukoval na původních souborech. Nesrozumitelná chyba z `assert_function_raises` se týká chování pytestu, které jsem ověřil jen na maketě podle dokumentace. Skutečný pytest bych rád viděl na jednom běhu u vás.

K tomu drobnosti: zastiňovaný parametr `expected` v `assert_exception_fields`, nepoužitý import, odkaz na neexistující `generate_bulk_tests`, český slovo „serializátor“ v design notes a rozbité kapitálky v textech.

## Co mění chování

- ⚠ **Holé `assert` bez zprávy** (exception: 6 souborů). Pytest v nainstalovaném balíčku asserty nepřepisuje, takže selhávaly s prázdnou hláškou. Teď nesou název pole, očekávanou a skutečnou hodnotu.
- ⚠ **`assert_action` vyhazuje `ValueError`** u chyb testu, které se dosud tiše přeskakovaly: `invalid_init_params` bez `action_class`, typy nebo `invalid_init_params` s `deep_check=False`, `expected_outputs` bez `valid_values`. Může odhalit testy, které byly zelené z nesprávného důvodu.
- ⚠ **`assert_validate_wrapper`** má nový podtest `signature_no_extra_params`, protože README slibovalo drift „i opačně“, ale kód kontroloval jen jednu stranu. Neplatná hodnota teď musí vyhodit `ValidationError` (přepsatelné parametrem `expected_exception_type`). Přidal jsem i chybějící `_DESIGN_NOTES`.
- **`assert_type_contract`** má nový volitelný `expected_description`, který se předá do `assert_rule_contract`.
- **`assert_action_alias`** má jinak pojmenované podtesty (`{intro}[alias] test_alias_is_canonical`) a umí async `sample_action`.

## Beze změny a co nechávám na vás

Beze změny prošly `assert_exception_class`, `assert_exception_function`, `Kwargs`, `maybe_subtest`, `assert_action_io_types`, `assert_type_validate_call_integration` a všechny čtyři `assert_profile*`.

V `CHANGES.md` je sekce D se šesti věcmi, které jsem nechal být a které chtějí vaše rozhodnutí. Nejdůležitější dvě:
- U `assert_class_defaults` je výchozí `exact_match=True`, ale orchestrátor ho volá s `False`.
- Chyba testu je `ValueError` u actions, ale `AssertionError` u profilů.

Je tam i návrh pro `assert_type_validate_call_integration`: guide tvrdí „passes untouched“, ale návratová hodnota se neporovnává.

## Co ještě potřebuju

Tyto čtyři oblasti jsem nemohl auditovat, protože k nim nemám kód:
1. `simplibs-rules`: `assert_rule_contract` a 6 čepelí (v zipu jsou jen README a testy nástrojů).
2. `simplibs-object`: celý `testing/` (jen README a testy nástrojů).
3. `simplibs-regex`: `assert_pattern`.
4. `simplibs-serialize`: `assert_round_trip`.

Cesty v dávce u actions a validate vycházejí z importů v kódu (`testing/` a `testing/asserts/`), u exception přesně ze zipu. Prosím ověřte je při kopírování.

Pošli kód k těm čtyřem oblastem a doplním druhou dávku stejným postupem. Případně rovnou odpověz na D1 a D2, ať je zapíšu do dávky.

# Dotaz:

er a díky moc :-)

zde jsou yt asserty s tím že pro objekt je budu muset poslat v příštím dotaze - sem už se nevejdou - ale tedy vše jsem ti už posílal v tom úvodním zipu tak je mi divné že je chceš znova - ale tedy zde je máš a zbytedk dopošlu v příštím dotaze :-)

# Claude:

Díky, zkontroluju to. K poznámce o zipu: v něm byly jen testy těchto nástrojů (`test_assert_rule_*.py`), ne jejich kód, a k `assert_pattern` a `assert_round_trip` nebylo vůbec nic. Teď mám kód, tak ho projdu. Nejdřív ověřím, jestli by moje plánovaná zpřísnění nerozbila testy samotných nástrojů.

Rules už mají „no silently skipped check“ jako `AssertionError` (a test, který to hlídá), takže stejné pravidlo doplním i pro `deep_check=False` tamtéž. Připravím opravy.

Ten pád je vlastně nový Framework Guard v akci (pravidlo, které nic nevyhodí, test ukončí jasnou zprávou). Pro test zpráv v `validate` použiju „lháře“, který chybuje jinde.

Selhal můj test, ne kód: `True == 1` v Pythonu platí, takže lhář s hodnotou 1 prošel. Použiju hodnotu 5.

Všechno prochází. Sestavím druhou dávku a ověřím ji znovu vaším `create_files`.

Druhá dávka je hotová: `new_asserts_batch_2.txt` obsahuje 5 souborů a `new_asserts/CHANGES_2.md`. Jde o samostatný soubor, takže se nepřekrývá s první dávkou. Ověřil jsem ho vaším `create_files` a zpětným porovnáním; kód jsem stejně jako minule zkoušel jen na maketách pytestu a knihoven, ne na skutečných knihovnách.

K tomu, že „je chci znova“: v původním zipu byly jen testy těchto nástrojů (`test_assert_rule_*.py`), ne jejich kód. K `assert_pattern` a `assert_round_trip` nebylo nic. Teď mám kód a vše je zavřené kromě objektů.

## Co jsem změnil

| Knihovna | Soubor | Změna |
|---|---|---|
| rules | `assert_rule_build_exception` | Tři kontroly `expected`/`problem`/`how_to_fix` byly holé `assert`, které v balíčku selžou s prázdnou zprávou. Mají zprávy. |
| rules | `assert_rule_validate` | Stejný problém u obou pomocných funkcí. Mají zprávy. |
| rules ⚠ | `assert_rule_contract` | `invalid_init_params` s `deep_check=False` se tiše přeskočilo. Teď `AssertionError`, stejně jako stávající kontrola bez `rule_factory`. |
| serialize ⚠ | `assert_round_trip` | Dvě volání v jednom testu (příklad z docstringu) dávala stejné názvy subtestů a z reportu nešlo poznat, která hodnota selhala. Přibyly `verbose` a `intro`, názvy začínají `[anotace]`. Výchozí chování zůstává stejné. |
| regex | `assert_pattern` | Jen design notes: tvrzení o nulové závislosti na pytestu neplatilo doslova, protože `maybe_subtest` pochází z balíčku, který pytest importuje. Kód beze změny. |

Beze změny prošly `assert_rule_is_valid`, `assert_rule_slots`, `assert_rule_describe` a `assert_rule_param_error`.

Dvě poznámky ke změnám:
- Novou kontrolu v `assert_rule_contract` jsem napsal jako `AssertionError`, protože tak už rules fungují a mají na to test. Sjednocení typu chyby ekosystému zůstává otevřené jako D2.
- K nové kontrole patří test do testů nástroje, který najdete v `CHANGES_2.md` (sekce C) k zkopírování.

## Co ověřit u vás

- Cesty v dávce vycházejí z relativních importů (`..compiler`, `..logic`, čepele v `testing/asserts/`). Prosím ověřte je při kopírování.
- Runtime balíček `simplibs-regex` nesmí importovat `simplibs.regex.testing`, jinak by zatáhl pytest. Zkontrolujte jeho `__init__.py`.

## Co dál

Pošlete kód `testing/` z `simplibs-object` (asserty, mixin, bulk_test, containers) a udělám třetí dávku. Mezitím můžete odpovědět na D1 a D2 z první dávky, ať je zapíšu rovnou.

# Dotaz:

Super a díky moc :-)

a tedy zde máš ještě zip s kody testing složky:

A tedy jen aby jsi věděl - stáhnul jsem si ten zip tady z vlákna co jsem ti nahrál v prvním dotaze (asserts.zip - a kouknul do něj a vše tam je, tak je divné na co jsi díval - ale tedy to jen píšu že jsi mi dvakrát tvrdil že to tam není a přitom to vše tam bylo - no nic, možná je to i zbytečné psát protože to budeš chtít ověřit a spotebuješ na to kredit jen aby jsi se pak omluvil že to tam bylo a že jsi to neviděl - a to je asi zbytečné, takže prosím použij ten zil co jsem ti nahrál nyní a do toho zipu pro asserts z prvního dotazu se když tak kokni až na konec - to jen aby jsi mi pak dokázal určit proč jsi to před tím neviděl, co se stalo :-)

# Claude:

Beru to tak, že nejdřív zpracuju nový `testing.zip`, a do původního `asserts.zip` se podívám až na konci, abych zjistil, co se stalo. Začnu výpisem obsahu.

Čtu zbytek `simplibs-object/testing`: `bulk_test` a containers, a ještě se podívám, co od kaskády `verbose_value_change` čekají testy nástroje. Pak napíšu audit.

# Dotaz:

SUper a díky moc .-)

A tedy zase se nám vyčerpal / obnovil kredit - a tey poprosím aby jsi navázal a pokračoval dál :-)

# Claude:

Navazuju: ověřím opravy objektových asserts na maketě a reprodukuju původní chyby na nezměněných souborech.

Dvě selhání jsou omezení mé makety (přiřazení `__class__` se slotovým mixinem), ne kódu. Upravím maketu tak, aby třídu s mixinem vytvářela v `__new__`.

Teď stejné kontroly proti původním souborům, abych viděl, že chyby opravdu existovaly (a ne jen v mé hlavě).

Původní chyby se potvrdily. Sestavím třetí dávku a ověřím ji vaším skriptem.

Dávka 3 je hotová a ověřená. Teď, jak jsi chtěl, se na konec podívám do původního `asserts.zip` a zjistím, proč jsem v něm nenašel zdrojáky rules, regexu a serialize.

Dávka 3 (`new_asserts_batch_3.txt`) je hotová a obsahuje 9 přepsaných souborů z `simplibs-object` plus `CHANGES_3.md`. Prošel jsem všech 31 souborů ze `testing.zip` a ověřil dávku vaším `create_files`. Kód jsem zase zkoušel jen na maketě pytestu a frameworku, ne na skutečné knihovně.

## Co jsem opravil

| Soubor | Chyba |
|---|---|
| `assert_user_instance_creation` | Když konstruktor selhal v `verbose=True`, funkce spadla na `UnboundLocalError`. |
| `assert_simple_object` | Po selhání vytvoření pokračoval s `None` a spadl v dalších fázích. Přidán guard. |
| `assert_value_change` | Neřešitelná cesta `InnerValue` končila chybou rozbalení místo „could not be resolved“. |
| `assert_reactivity_downward` | `zip` se zastaví na kratší straně, takže nesoulad délky `decompose_value` nezůstal odhalen. |
| `assert_immutable_behavior` ⚠ | Neplatná nebo nezměněná hodnota prošla bez důkazu neměnnosti. Teď se ověří, že je platná a odlišná. |
| `assert_instance_creation`, `assert_class_inheritance` | Holé `assert` bez zpráv. |
| `TestMixin` | Design notes uváděly použití, které v kódu neexistuje. |

Ověřil jsem, že tři hlavní chyby (`UnboundLocalError`, kaskáda `verbose_value_change`, vakuové prošlo u immutable) existují na původních souborech. U `assert_value_change` si nejsem jistý na skutečné knihovně: pokud je váš `UnsetType` iterovatelný, původní kód fungoval náhodou. Oprava platí v obou případech.

⚠ Změna v `assert_simple_object` mění kaskádu `verbose_value_change` z `or` na `and`: krok změny hodnoty se podrobně ukáže jen v první fázi, která ho spouští. Výsledek testu se nemění, jen počet řádků v reportu. Pokud byl `or` záměr, vraťte ho a napište mi.

V `CHANGES_3.md` je v sekci D šest dalších nálezů, které jsem nechal být a které chtějí vaše rozhodnutí, například typ `InnerValue` u `test_immutability` nebo jmenná kolize obou `assert_class_inheritance`. Nástrojové testy žádnou z opravených cest nepokrývaly, v sekci E je seznam, co by se hodilo dopsat.

## Proč jsem v `asserts.zip` neviděl zdrojáky

Zip jsem prošel ještě jednou přímo podle jmen všech 182 položek a mám stejný výsledek jako dřív:

- **rules:** jsou tam jen `README_TESTING_ASSERTS_RULE_CONTRACT.md` a sedm souborů `test_assert_rule_*.py`. Ty importují nástroj z nainstalované knihovny (`from simplibs.rules.testing.assert_rule_contract import ...`), takže jde o testy nástroje, ne o nástroj. Řetězec `def assert_rule_contract` se v celém zipu vyskytuje jen v README.
- **object:** složka `testing_object/` obsahuje jen soubory `test_*.py` (21 testů a jejich `.pyc`), žádný `assert_simple_object.py`, `bulk_test.py` ani `containers/InnerValue.py`.
- **regex a serialize:** v zipu není žádný soubor se jménem ani obsahem `assert_pattern` nebo `assert_round_trip`, ani README k nim.

Takže jsem podle sebe nic nepřehlédl a nic jsem nechtěl dvakrát. Nejpravděpodobnější vysvětlení je záměna: názvy `test_assert_rule_contract.py` nebo `README_TESTING_ASSERTS_RULE_CONTRACT.md` vypadají jako samotné nástroje. Je možné, že byl zip sbalen z jiné složky, než jsi zamýšlel, a že skutečné zdrojáky leží v `testing/` jednotlivých knihoven (u object a rules právě tam, odkud jsi je pak poslal).

Nejrychlejší kontrola u tebe je `unzip -l asserts.zip | grep -i rule`: uvidíš jen README a testy.

## Co dál

Audit všech osmi knihoven, které mají `testing/`, je tím uzavřený. Můžeš tedy ty tři dávky rozdistribuovat a rozhodnout D1 a D2 z první dávky plus nové D7 až D11. Pak se vrátíme k plánu z kroku 2 (karty a doplnění guidu).

# Dotaz:

Super a díky moc :-)

a ted yjen mi připoměň co přesně zahrnuje tento bod:
Pak se vrátíme k plánu z kroku 2 (karty a doplnění guidu).

# Claude:

Krok 2 byl v původním plánu pro toto vlákno **„Opravy bez nových podkladů“**: úpravy karet nástrojů v `section_testing_tools.md` (a navazujících míst v `README_GUIDE_TESTS.md`), na které stačilo to, co jsem už měl. Od té doby se ale část jeho obsahu změnila, protože audit opravil věci v kódu. Tady je aktuální stav.

## Co v kroku 2 zůstává

| Co | Detail |
|---|---|
| **Karta `assert_profile`** | Smazat „no README yet“ (karta i „Open questions“) a odkázat na `README_EXTRACTOR_TESTING.md`. Doplnit řádek do tabulky „Where the tools differ“. Z README přidat tři věci: chyba samotného testu je `AssertionError` hned, `unchanged_suffixes` ptá se `steps_for(...) is None` a `cover_all_suffixes` u fallbacku `"*"` chce příponu, kterou nezná žádný klíč. |
| **`verbose`** (rozhodnutí 3) | U všech karet věta, že výchozí je `False`, a po prvním selhání nasadit `True`, aby se ukázalo všechno najednou. Zvlášť u velkých datových tabulek. |
| **Struktura karet** (rozhodnutí 1, 2, 6, 7) | Hybridní karta: dnešní osnova plus krátká tabulka „co nástroj kontroluje / jak se jmenují podtesty / co hlásí“. Čepele jako tabulka v kartě orchestrátoru. Příklady: malé tabulky inline, nad zhruba osm řádků konstanty nad funkcí. U každé karty štítek, na čem je ověřená („pilot CSS, HTML add-on“ nebo „jen z kódu a README“). |
| **Odkazy v kartách** | Tři neshody názvů README (`ASSERT_TYPE_CONTRACT` × `ASSERTS_TYPE_CONTRACT` a další). Čeká na tvoje ověření, jak se soubory jmenují v repozitářích. |
| **Stavové řádky** | `README_GUIDE_TESTS` pořád píše „second pilot is next“, i když druhý pilot proběhl. |

## Co z kroku 2 vypadlo nebo se změnilo (díky auditu)

| Původní položka | Teď |
|---|---|
| `__name__` u aliasů | opraveno v kódu, do guidu nic |
| `assert_type_contract` nepinuje popis | opraveno v kódu, v kartě stačí zmínit `expected_description` a že konstruktorový guard u typů nejde |
| `deep_check` u akcí bez validací | `assert_action` teď při chybné kombinaci vyhodí `ValueError`, do guidu věta, že řetězec presetů jde přes `deep_check=False` bez typů |
| `asyncio.run` nejde z async testu | popsáno v design notes kódu, do guidu jedna věta |
| Parametry `assert_exception_class` | stále chybí v kartě (`exact_match`, `startswith`, `verbose_constructor`, vrací instanci) |

Karty musí také odpovídat novému chování z dávek (nové podtesty u `assert_validate_wrapper`, `verbose` a `intro` u `assert_round_trip`, nové guardy u rules a actions).

## Zbytek plánu, který následuje po kroku 2

3. Nové karty `assert_pattern` a `assert_round_trip`. Podklady už mám.
4. `assert_rule_contract`: ověřit kartu proti kódu a doplnit tabulku čepelí. Teď už můžu.
5. Objektová rodina a krátká sekce o toolkitu z exception (`maybe_subtest`, `Kwargs`, `FuncCase`, atomické asserty).
6. Krátká sekce „Čepele a atomické asserty“.
7. Dodání jako `apply_*.py`.

## Co od tebe potřebuju, než se do toho pustíme

- Názvy README v repozitářích (viz odkazy).
- Rozhodnutí D1 a D2 z první dávky a D7 až D11 z poslední, aspoň ta, která mění, co se do guidu píše. Zbytek může počkat.

Chceš začít krokem 2, nebo nejdřív rozhodnout D-body?
