# Předávačka: dokončení guidu `simplibs-guide` a cesta k verzi 0.1.0

Napsáno na konci vlákna o katalogu testovacích nástrojů (listopad 2026). Je to **první zpráva dalšího vlákna** a stojí sama o sobě.
Používá strukturu z `docs/collaboration/templates/HANDOVER.md.tmpl`. Označení: ✅ hotovo a spuštěno autorem · 🟡 navrženo nebo nerozhodnuto · ❌ nezačato.

---

## 1. Jak s autorem pracovat

Platí dohoda z `README_GUIDE_COLLABORATION.md` a `README_GUIDE_WORKFLOW.md`. Ve zkratce:

* **Jazyk a tón:** česky; klidný, navrhující tón, žádné rozkazy a očíslované příkazy (působí na autora nepříjemně).
* **Jedna věc po druhé:** nejdřív dokončit otevřené vlákno, teprve pak otevírat další; nehromadit nové úkoly. Nejvýš jedna otázka v odpovědi; když je potřeba volba, dát možnosti s plusy a mínusy, doporučení a to, co se použije při mlčení.
* **Dávky:** před každou dávkou se dohodne obsah a řekne se, zda autor ještě něco musí dodat. Stejně u kódu, testů, dokumentace i changelogu.
* **Doručení:** jen soubory, které se změnily, a **úplný seznam všech změn** v odpovědi. Žádné zipy ani celé balíky.
  * Dokumentace (README, docs, CHANGELOG, verze) a malé úpravy existujícího kódu: **jeden skript `apply_*.py`** (každý hledaný text musí sedět právě jednou, nic se nezapíše, dokud nesedí všechno, už aplikované se přeskočí, `--dry-run`, zachované CRLF/LF).
  * Nový nebo hodně přepsaný kód a zrcadlové testy: **dávka `.txt`** se značkou `# >>> relativní/cesta` na začátku každého souboru (autor má skript, který ji rozřeže). Opravy znovu posílají celé soubory pod stejnou značkou. V kódu žádné TODO.
* **Ruční práce je záměr:** autor soubory pokládá na místo a spouští je kliknutím v PyCharmu; psaní příkazů do terminálu mu nevyhovuje (je to jeho „dyslexia-friendly“ princip: nulový prostor pro překlep). Skripty proto mají být spustitelné jedním kliknutím.
* **Struktura jeho projektu a jeho vlastní třídy výjimek se liší od toho, co by asistent mohl předpokládat**; nic nepředpokládat, ověřit.
* Kód, testy a dokumentace se dělají **v oddělených vláknech**. V kódovém vláknu autor raději zahrnout vše do této verze než odkládat.
* **Poslední použitá čísla:** v tomto vlákně `apply_testing_tools_1.py` až `_3.py` (všechny prošly). Další skript je `apply_*_4`.

## 2. Kde jsme

| Část | Stav | Viděno? |
|---|---|---|
| Katalog testovacích nástrojů `docs/tests/sections/section_testing_tools.md` | ✅ po třech skriptech (opravy karet, čepele a objekty, exception toolkit a sekce „Blades and atomic asserts“) | spuštěno autorem |
| Ostatní guidy (`code`, `structure`, `release`, `readme`, `collaboration`, `tests`) | ✅/🟡 podle řádků `Status:` v souborech; `README_GUIDE_CODE`, `HELPER_READMES`, `MAIN_README`, `TESTS`, `TESTS_EXCEPTION_FUNCTION` jsou ✅, `STRUCTURE`, `RELEASE`, `COLLABORATION`, `WORKFLOW`, recipes, setup, tools jsou 🟡 „in use“ | přečteno z hlaviček |
| Asserty v knihovnách | ✅ rozdistribuované a vydané: exception 1.1.5, rules 0.5.1, regex 0.4.1, validate 0.4.2, actions 0.2.3, serialize 0.1.1, object 0.1.2 | podle předávačky z vlákna s asserty |
| Kód `src` knihovny `simplibs-guide` | ✅ existuje (`cli`, `errors`, `logic/check|manifest|names|scaffold`, `templates`) | jen výpis souborů |
| README pro `src` a hlavní README guidu, CHANGELOG, verze 0.1.0 | ❌ | – |
| Stručný soupis pravidel guidu | ❌ (hlavní úkol dalšího vlákna) | – |

## 3. Co je rozhodnuto

* Rozhodnutí o katalogu: hybridní karty (tabulka subtestů a hlášek), čepele jako tabulka v kartě, `verbose=False` voláme vždy sami (C3), jedna věta o `verbose` ve sdíleném kontraktu s připomínkou u `assert_profile` a `assert_rule_contract`, `intro` necháváme být (výjimka: dvě volání jednoho nástroje v jednom testu, druhé dostane `intro`), nový sloupec „co vyhodí chybný test“ v tabulce rozdílů, jedna sekce „Blades and atomic asserts“ na konci katalogu.
* Kód v knihovnách je shodný s dávkami `new_asserts_batch*.txt`; body D1 až D11 zůstávají v kódu otevřené (viz 4.2).
* Posloupnost cesty k vydání (**platí novější verze plánu**, ta dřívější „guide 1.0.0, až budou všechny knihovny na 1.0.0“ je přepsaná): viz oddíl 5.

## 4. Co je otevřené

### 4.1 K rozhodnutí v guidu

* **Pravidlo pro verze při zpřísnění testovacích nástrojů:** (A) patch, protože se nemění runtime API / (B) minor, protože testovací helpery používají testy jiných knihoven a zpřísnění je pro ně v praxi breaking / (C) zvláštní prohlášení o stabilitě testing API. *Doporučuji B + krátké prohlášení o stabilitě (C).* *Při mlčení:* B.
* **README pro `src` guidu a role `docs/`:** v téhle knihovně je `docs/` **zdroj dat** (guidy a šablony), ne jen popis kódu. (A) `docs/src/` s popisem kódu jako jinde + úvodní věta v `docs/` a hlavním README, že `docs/` má dvě role / (B) popisy kódu vedle kódu v `src/` / (C) jediné README v kořeni s popisem obojího. *Doporučuji A:* drží zrcadlové pravidlo guidu o helper README a oddělí data od popisu. Dopad: `simplibs-guide check` čte `CHECKED_DOCUMENTS`, takže se musí ověřit, že nový podadresář nevadí. *Při mlčení:* A.
* **Výchozí `verbose` nástrojů:** nástroje mají `True`, my voláme s `False` v každém volání (C3). (A) nechat / (B) změnit výchozí na `False` při povýšení na 1.0 (méně šumu v každém volání). *Doporučuji B* (výstup se mění, ne chování; odpovídá „minimum kognitivního šumu“). *Při mlčení:* A.
* **Názvy testing README jsou nejednotné** (příklady z knihoven: `README_TESTING_ASSERTS_RULE_CONTRACT`, `README_ASSERTS_TYPE_CONTRACT`, `README_ASSERTS_VALIDATE_WARPER` s překlepem, `README_TESTING_ASSERT_ACTION`, `README_REGEX_TESTING`, `README_SERIALIZE_TESTING`, `README_EXTRACTOR_TESTING`, `README_MAYBE_SUBSET` místo `…SUBTEST`) a leží v `docs/` nebo `docs/testing/`. *Doporučuji* jedno pravidlo `docs/testing/README_TESTING_<NÁSTROJ>.md` v guidu a srovnání při auditu. *Při mlčení:* nic nepřejmenovávat.
* **Složka s třídami výjimek:** v `simplibs-guide` se jmenuje `errors/` (třída `GuideError`), ve všech ostatních knihovnách `exceptions/`; `validations/` je pro `validate_*` a `raise_*`. Guid pro pojmenování složky s výjimkami žádné pravidlo nemá (našel jsem jen `_validations/` a poznámku o `GuideError`), proto asistent zvolil `errors`. *Doporučuji:* doplnit pravidlo do `README_GUIDE_CODE.md` (`exceptions/` pro třídy výjimek, `_validations/` pro raisery) a složku přejmenovat v `src` guidu.
* **Terminálový příkaz pro zip složky:** CLI má jen `new` a `check`; zip dělá skript `__DOC__/_tools/_create_code_zip.py` (šablona `scripts/create_code_zip.py.tmpl`). (A) nechat jen skript / (B) přidat `simplibs-guide zip <složka>` jako **alternativu** pro ty, kdo píší příkazy; skript zůstane hlavní cestou. *Doporučuji B* (tenký obal nad stejnou logikou). *Při mlčení:* A.
* **Návod k nahrání (upload) v `__DOC__`:** `MANIFEST.toml` dnes do `__DOC__/_tools` dává jen zip skript. `README_GUIDE_RELEASE.md` vznikl z autorových poznámek. *Doporučuji* šablonu krátkého kontrolního seznamu s odkazy do release guidu a při tom promyslet, co dalšího má do `__DOC__` patřit při zakládání knihovny (autor to zatím nestihl promyslet).
* **Odebrat `__NEW__`** (přežitý koncept): `docs/structure/README_GUIDE_STRUCTURE.md` (řádky 91, 204, 546), šablona `.gitignore.tmpl` (řádek 7) a `create_code_zip.py.tmpl` (`EXCLUDED_FOLDERS`); pak ověřit `.gitignore` ve všech knihovnách při auditu.
* **Historie simplibs:** v guidu jsem samostatný text o tom, proč vznikl, za jakých okolností a co je jeho smyslem, nenašel (část může být v bloku About hlavního README). Chce ho autor sepsat sám, stručně a celý, jako doplňkovou informaci k pochopení systému. *Doporučuji* krátký rozhovor (otázky, autor odpovídá) a výsledek jako samostatný dokument u `simplibs-anorch` s odkazem z hlavního README.
* **Pracovní postup „audit, balíček, apply skript, pytest“** funguje a patří do guidu (`WORKFLOW`): má dvě znovupoužitelné věci, `_engine.py` (kotvené idempotentní úpravy, `--dry-run`, zachování konců řádků) a `find_assert_usage.py` (skener volání; hodí se `--exclude`, složka GUIDE s kopiemi dělá šum). *Doporučuji* je zvážit jako šablony do `__DOC__/_tools`.
* **Skener staticky nic nedokazuje**, vidí jen hodnoty zapsané přímo v kódu; důkazem je běh testů. Doplnit do části „co lze a nelze ověřit v sandboxu“ (`WORKFLOW`).
* **Poučení z nových testů:** u testů nových kontrol nejdřív ověřit hierarchii výjimek (`ParamError` je podtyp `ValidationError`) a tvar složených popisů (`Annotated[int, rule]` se popisuje jako `AllOf`). Do `recipes`.
* **Konce řádků:** guide má šablonu `.gitattributes` (LF v repozitáři). Při auditu ověřit, že ji mají všechny knihovny (serialize je LF, ostatní CRLF, a v CRLF knihovnách jsou i testovací soubory s LF) a jednorázově sjednotit.
* **Datum v changelogu:** exception, rules a regex mají 2026-11-17, ostatní čtyři 2026-11-18. Kosmetika, tři řádky.
* **Už otevřené v guidu** (nepřepisovat, jen mít na očích): `README_GUIDE_TESTS.md`, oddíl Open questions („Libraries to bring in line“, průvodce tvorbou nového testovacího nástroje, mutační testování a sdílený modul pro fakes, testy typu `tools`, registry fixture sahající do privátního modulu jiné knihovny) a Open questions v `README_GUIDE_CODE.md` (určené pro audit před 1.0.0).
* **Štítky „Confirmed by“ v katalogu** jsou čtení asistenta (z textu karet a README). Autor je má opravit tam, kde ví, že skutečný test nástroj používá. Také sloupec „Call it alone when“ u čepelí jsou doporučení, ne fakta z kódu.

### 4.2 K rozhodnutí v knihovnách (body D z auditu asserty; řeší se při povýšení na 1.0.0, pak se podle nich opraví guid)

| # | Co | Možnosti a doporučení |
|---|---|---|
| D1 | `assert_class_defaults` má `exact_match=True`, orchestrátor `assert_exception_class` ho volá s `False` | sjednotit na `False` / nechat a popsat. *Doporučuji sjednotit na `False`* (před 1.0.0 to nikomu neublíží) |
| D2 | chyba samotného testu: `ValueError` (actions), `AssertionError` (rules, profily, `exceptions_bulk_test`), `TypeError` (`assert_pattern`), nic (validate wrapper, round trip), `Failed` z `pytest.fail` (objekty) | *Doporučuji:* špatný typ argumentu = `TypeError`, špatná kombinace = `ValueError`, `AssertionError` jen pro „testovaná věc selhala“ |
| D3 | `intro`: nahrazuje prefix (rules, profily, regex, round trip), předřazuje (actions, validate), u objektů `{intro}{subintro}`, `bulk_test` `object_Název::`; styl názvů subtestů je různý | sjednotit na `{intro}[Název] ` při větší revizi |
| D4 | `assert_type_validate_call_integration` neporovnává návratovou hodnotu | text guidu je opraven; *doporučuji* nechat a případně přidat volitelnou kontrolu `result == value` |
| D5 | komentáře „Fail-Fast gate“ platí jen pro `verbose=False` | opravit při dalším doteku |
| D6 | `assert_class_defaults` čte jen `exc_class.__dict__` (zděděné se neporovnávají) | věta do README knihovny (v katalogu už je) |
| D7 | `test_immutability` je typované `Any \| InnerValue`, ale `InnerValue` se přiřadí tak, jak je | opravit typ nebo hodnotu rozbalit |
| D8 | `assert_validate_method` bere `None` jako „nikdy neplatné“, třída s `None` jako platnou hodnotou tím vždy selže | přidat způsob, jak `None` povolit (parametr nebo sentinel) |
| D9 | nepodporovaná položka v `bulk_test` objektů vyhodí `AssertionError` mimo subtest a ukončí běh; `exceptions_bulk_test` ji hlásí jako subtest `unknown_item` | *Doporučuji* sjednotit na subtest |
| D10 | `assert_value_change` vrací `None` při selhání, ale `None` může být platná hodnota, takže `assert_reactivity_upward` hlásí druhé zavádějící selhání | vracet sentinel `UNSET` nebo výsledkový objekt |
| D11 | dvě různé `assert_class_inheritance` (v `exception` a `object`) | přejmenovat jednu (*doporučuji objektovou*, exception je dřív ve vrstvách) |

*D7 až D11 jsou převzaté z `CHANGES_3.md` a z poznámek, texty jsem po druhé neověřoval.*

## 5. Co přijde dál (v tomto pořadí)

1. **Hlavní úkol: stručný soupis pravidel celého guidu.** Asistent projde celý guide (atach `docs`, bez `src`) a vypíše **každé pravidlo jako jednu krátkou větu**, pod ní odkaz na kapitolu guidu, která ho vysvětluje; seřazeno **podle okruhů** (kód, testy, struktura, README, vydání, spolupráce). Účel: (a) autor si pravidla přečte bez procházení celého guidu a pozná, kde mu něco připadá nedotažené nebo už nechtěné, (b) základ pro heslovitou část hlavního README. Doporučený postup: okruh po okruhu, každý jako dávka (nový soubor, např. `docs/README_GUIDE_RULES.md`), aby šlo kontrolovat po částech. Do soupisu autor průběžně zapisuje své podněty.
2. **Podněty z oddílu 4.1:** nejdřív drobnosti (`__NEW__`, `errors` na `exceptions` plus pravidlo v kódovém guidu, upload návod, případně zip příkaz), jedno po druhém.
3. **README pro `src`** (rozhodnutí z 4.1), **hlavní README guidu, CHANGELOG** a příprava na verzi **0.1.0** (včetně ověření, že `simplibs-guide check` projde nad vlastní knihovnou).
4. **Audit všech stávajících knihoven podle guidu:** autor pošle v jednom zipu guide a v druhém obsah knihovny; asistent vypíše všechno, co není podle guidu; autor vyhodnotí, zda je guide dobře napsaný a nenabízí změny, které nechce (to je skutečná zkouška guidu a ukáže, která pravidla jsou příliš přísná nebo nepraktická a na co se zapomnělo). Pak **jeden skript na knihovnu**, který opraví vše a zapíše `CHANGELOG` i `pyproject` (jako při rozdistribuování nových assertů), aby šla knihovna rovnou vydat. Tady se řeší i body D z 4.2 a všechny drobné nesrovnalosti. Cíl: každá knihovna na 1.0.0 (a výš) podle guidu.
5. **Vydání guidu ve verzi 0.1.0** (ideální čas je až po auditu knihoven, protože ten guide dobrousí).
6. **Dvě až tři nové knihovny vytvořené čistě podle guidu** (jen z něj, bez dalšího vysvětlování).
7. Když to vyjde dobře: **guide 1.0.0** a **`simplibs-anorch`**, jedno hlavní README, které stručně popíše všechny knihovny včetně guidu a dá interní odkazy na jejich PyPI a GitHub. Pak je simplibs kompletní a další knihovny vznikají jen podle guidu.
8. **Dlouhodobá myšlenka:** guide jako přenositelný zdroj stylu. Pro jiný jazyk se nejdřív napíše guide pro psaní kódu a až podle něj kód (nebude potřeba znovu ukazovat 25 knihoven, aby si asistent styl odvodil). Z guidu a z této spolupráce se dá odvodit mnoho o tom, jak se autorovi dobře programuje.
9. **Kontrola předávání pokynů:** ověřit v klidu, co přesně a v jaké podobě si předáváme o spolupráci s autorem (guide má `README_GUIDE_COLLABORATION.md`, `README_GUIDE_WORKFLOW.md` a šablony `HANDOVER.md.tmpl` a `FIRST_MESSAGE.md.tmpl`); autor na to zatím neměl klid.

## 6. Co přiložit v dalším vlákně

* **Tuto předávačku** jako první zprávu.
* **Aktuální `docs` guidu** (čerstvý zip: lokální soubory se po třech skriptech změnily; zip v tomto vlákně je zastaralý). **`src.zip` jen když** se bude řešit README pro `src` nebo přejmenování `errors`.
* Pro audit knihoven (krok 4) zvlášť: guide a obsah dané knihovny, vždy jedna knihovna.
* Nic dalšího z tohoto vlákna (`CHANGES*.md`, dávky assertů a README testing) není potřeba, vše podstatné je výše.

## 7. Co nebylo viděno

* `src` guidu jen jako výpis souborů a části CLI, `MANIFEST.toml` a šablony; kód jsem nečetl.
* Kód `assert_profile`, `assert_exception_function`, `assert_class_defaults`, `assert_class_constructor` a `assert_function_valid_input`: popsáno jen z README.
* Skutečné testy knihoven (kromě toho, co karty katalogu citují); u kterých nástrojů existuje reálný test, ověří autor.
* Zda jsou testing README v knihovnách po vydání všechna sjednocená; zda mají všechny knihovny `.gitattributes` a `.gitignore` bez `__NEW__`.
* Detaily D7 až D11 jen z poznámek.
