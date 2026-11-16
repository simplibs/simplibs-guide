# 📨 Handout 1: vlákno TESTY (simplibs guide)

Sestaveno 8. 11. 2026 ve vlákně, kde vzniklo guide pro hlavní README. Vlož jako první zprávu nového vlákna a přilož soubory z oddílu „Co přiložit“.
Oddíly 0–4 jsou ve všech třech handoutech stejné (každý má stát sám); od oddílu 5 je obsah specifický pro vlákno.

---

## 0. Jak tento handout používat

Je to **vstupní balíček pro nové vlákno**. Vlož ho jako první zprávu spolu s přílohami z oddílu „Co přiložit". Nic z předchozích vláken
neznám, dokud to nepřiložíš; tento soubor mi má dát stejný start, jako kdybych v nich byl. Co v něm je, je **zjištěno z podkladů**; co
jsem neviděl, je výslovně označeno („nevím", „neviděl jsem"). Kde je 🟡, je to návrh nebo nerozhodnuto.

---

## 1. Co je simplibs

* **Mikroknihovní systém v Pythonu** (*Simple Libraries*), autor **Dalibor Sova (Sudip2708)**, píšeme česky, kód a dokumentace jsou anglicky.
* Jmenný prostor `simplibs.*`; na PyPI `simplibs-<name>`; GitHub `github.com/simplibs/simplibs-<name>`; licence MIT; **Python 3.11+**;
  rozložení `src/simplibs/<name>/`; v `src/simplibs/` **není** `__init__.py` (všechny knihovny sdílejí jmenný prostor); verze `0.x` jsou *Alpha*.
* **Knihovny, které existují** (podle hlavních README): `sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object`,
  `randomize`, `regex`, `patterns`, `markdown` · `path`, `file`, `style`, `cli`, `logger`, `serialize`, `text` · `extractor` s doplňky
  `extractor-javascript` a `extractor-python`. `sentinels` leží na dně závislostí (žádné runtime závislosti); `exception` dává strukturované chybové karty
  (`ParamError`, `StateError`, `NotFoundError`, `AccessError`, `OperationError`); `validate` je validační vrstva nad `rules`; `actions` dává třídu
  `Action` s operátory `>>`, `&`, `|`; `text`, `path`, `file`… stojí nad nimi.
* **Filosofie** (blok „About simplibs", pět bodů): *Dyslexia-friendly* (malé jednotky, soubory pojmenované podle práce, vysvětluje se **proč**),
  *Programmer's Zen* (nic nechybí, nic nepřebývá), *Defensive Style* (předvídat okrajové případy a chyby), *Minimalism*, *Code as Craft*.
* **Společné rysy kódu** (z README a z konvencí): každá chyba je strukturovaná karta s názvem, popisem a návodem k opravě; „funkce první, akce
  navrch" (logika žije jednou); vrstvy, které se dívají jen doleva; nic se nepředpokládá, co se dá ověřit; kontroly nezpůsobují vedlejší efekty.

## 2. K čemu je guide a kde bude žít

* **Cíl:** místo dlouhých úvodů, kdy ti předávám všechny hotové příklady, aby ses z nich stylu naučil, ti předám **guide** (pravidla s důvody, šablony,
  zlaté příklady, kontrolní seznamy). Podle něj pak píšeš kód, testy i README v jednotném stylu. Pomůže to i dalším vývojářům a mně.
* **Použití:** (a) psaní nových knihoven, (b) **povýšení knihovny na 1.0.0** — tehdy se kontroluje, že vše odpovídá guide, aby celý systém působil jednotně.
* **Kde:** v *kotevní knihovně* **`simplibs`** — základní knihovně bez logiky, jejíž hlavní README popisuje a odkazuje na všechny vnitřní knihovny.
  Kromě guide tam budou žít **nástroje společné všem knihovnám**: kontrola odkazů v README, kontrola příkladů v README, skript na rozložení
  předávaného kódu do souborů a další. 🟡 Struktura té knihovny není rozhodnutá.
* **Tři vlákna věnovaná guide** (+ vlákno README, které běží zvlášť): **testy**, **kód**, **struktura projektu a nástroje** (vše ostatní).
  Každé má svůj handout; tento je jeden z nich.

## 3. Stav guide k 8. 11. 2026

Složka guide (`SIMPLIPS_GUIDE/`): `readmes/`, `templates/`, `tools/`, `chats/`.

| Část | Stav | Poznámka |
|---|---|---|
| `README_GUIDE_PROJECT.md` | ✅ napsáno ze `simplibs-style` | pyproject, `py.typed`, LICENSE, CHANGELOG, `tests.yml`, kontrolní seznam vydání |
| `README_GUIDE_TESTS.md` | ✅ + 🟡 | sedm úprav z jednoho chatu **nebylo zapracováno** v nahrané verzi; sekce o testovacích nástrojích je jen kostra |
| `readmes/main_readmes/` | ✅ hotovo, čeká na tvé připomínky | guide + šablona + About blok + 4 zlaté příklady + audit |
| ostatní README (pomocná) | 🟡 rozpracováno | viz „tři druhy README" níže |
| `README_GUIDE_CODE.md` | ❌ neexistuje | jen seznam konvencí (`konvence kodu.md`, psaný v 1. osobě „budu dodržovat") |
| `README_GUIDE.md` (vstupní bod) | ❌ neexistuje | odkazují na něj ostatní soubory |
| šablony | 🟡 | `README_MAIN` je přepsaná podle nového guide; `README_HELPER`, `pyproject`, `CHANGELOG`, `LICENSE`, `conftest`, `tests.yml` jsou starší |
| nástroje | 🟡 | `check_docs.py` (autor), `check_links.py` (nový), skript na rozložení kódu (autorův, **neviděl jsem ho**) |

**Tři druhy README** (rozhodnuto 8. 11., nahrazuje můj původní rozbor o dvanácti):
1. **Hlavní README** — hotové (`readmes/main_readmes/`). Čtyři odznaky (PyPI, Python, Licence, **tests**) jsou pevný standard, mají být postupně ve všech.
2. **Jednoduché pomocné README** — popisuje **jednu logiku** (jeden prvek v jednom souboru): testovací nástroj (`assert_action`…), dekorátor, nástroj, nebo
   jednoduché definice (jeden preset, jedna konstanta), kde nemá smysl psát obsahové README. Volí se, když to dává smysl z podstaty, nebo je prvek jediný,
   nebo se to hodí; **není to pravidlo, ale preference**, a varianta 3 je vždy také v pořádku.
3. **Pomocné README s obsahem a kartami** — klasické: popis, obsah, karty (popis, parametry, návratové hodnoty, výjimky, příklad, „pod pokličkou").
   Stejná kostra platí pro balíček funkcí, pro třídu a její metody i pro obsáhlejší presety a konstanty — tam jsou karty **zjednodušené** (bez parametrů a příkladů).

## 4. Styl spolupráce a výstupu (z této práce; chceme v něm pokračovat)

**Jak spolu pracujeme**
* Autor píše česky, rychle a s překlepy; rád má vřelý, uvolněný tón (a `:-)`). Když je unavený, **dělíme úkol na malé dílky**.
* Nejdřív **brainstorming a posudek stavu** (co funguje, co ne, co převzít do budoucna, co ne), teprve potom psaní. Nesmí se jen opsat to, co
  existuje: stávající README i guide mají nesrovnalosti a ideální podobu je třeba **vymyslet**, ne okopírovat.
* **Rozhodnutí** se předkládají jako seznam s mým doporučením; „když neřekneš nic, použiju doporučení". Nic není finální, dokud to autor neřekne.
* Co jsem **četl celé** a co **jen strukturálně** říkám otevřeně. Čísla a tvrzení se ověřují (skripty), ne odhadují.

**Jak vypadá výstup (příklad: `readmes/main_readmes/`)**
* **Pořadí autority:** při rozporu vyhrává **guide**; příklady jsou ilustrace. Příklad, který pravidlu neodpovídá, se označí („Where it differs").
* **Každé pravidlo má důvod** („*Why:* …") — autor chce, aby guide ukazoval i způsob jeho uvažování, ne jen „takto to má být".
* Část guide má podobu: **pravidlo → proč → zlatý úryvek → (špatně a proč) → kontrolní seznam**; na začátku řádek `Status: ✅ / 🟡`, obsah, na konci
  *Checklist* a *Open questions* (věci viděné, ale nerozhodnuté).
* Balení: **zip se složkami** tak, jak se mají v guide objevit (`readmes/main_readmes/…`): popis, **šablona**, jednotný zdroj opakovaného textu,
  **čtyři skutečné příklady** z hotových knihoven (každý ukazuje jinou variantu), **audit** stávajících souborů vůči guide.
* **Mechanická kontrola**: pravidla, která jdou zkontrolovat skriptem, se zkontrolují (odkazy, kotvy, přesný text, počty) a výsledek se hlásí.
* Guide a šablony jsou **anglicky**; konverzace a handouty česky.

---

# 🧪 Téma tohoto vlákna: TESTY

**Cíl:** dotáhnout `README_GUIDE_TESTS.md` na úroveň příručky o hlavním README (pravidla s důvody, šablony, zlaté příklady ze skutečných testů,
kontrolní seznamy, audit) tak, aby podle ní šlo bez dalšího vysvětlování napsat testy k nové knihovně i zkontrolovat testy stávající před 1.0.0.

## 5. Co už existuje

`README_GUIDE_TESTS.md` je napsaný ze `simplibs-style` (**1214 testů, 100 % pokrytí řádků a větví**). Obsah:

| Oddíl | Podstata |
|---|---|
| Layout of `tests/` | zrcadlí strukturu kódu 1:1; zachovává podtržítka a velikost písmen (`test__is_dumb_terminal.py`); v `tests/` nejsou `__init__.py` |
| What gets a test file | co má vlastní soubor a co stačí souhrnný test |
| The principles (8) | očekávané hodnoty **ručně jako literály**; jeden test = jedno chování a jeho jméno je věta; mnoho případů jednoho chování do tabulky (`parametrize`); test nezávisí na stroji; testuje se kontrakt, ne implementace; zdokumentovaná překvapení se připíchnou testem; **test musí umět selhat**; anotace testů |
| Testing errors | vždy `ParamError`, `error_name` a zabalená vestavěná výjimka (`TypeError`/`ValueError`); `label` jen tam, kde nese informaci; **nikdy text zprávy** |
| What to cover, per kind of code | tabulka devíti druhů kódu: konstanta, regulární výraz, přísná funkce, normalizátor, neměnná třída, builder, globální přepínač, context manager + dekorátor, re-exporty — co všechno do testu patří |
| Environment and global state | `conftest.py`: autouse fixture vrací globální stav; opt-in fixture `clean_environment` maže proměnné prostředí; `monkeypatch`; falešné streamy; modul se spouští znovu bez registrace |
| Threads, async, context variables | vzory s timeouty a `finally` |
| Definition folders / The public API test | souhrnné testy definičních složek; test `__all__`, identita přes `is` |
| Verifying the tests | (1) pokrytí `--cov-branch` na 100 %, (2) **mutation check** ručně, (3) CI matice 3 systémy × 3 Pythony |
| How tests are handed over | dávky podle závislostí; **každá dávka je jeden textový soubor**, v němž každý testovací soubor začíná řádkem `# >>> tests/<cesta>`; autorův skript je rozdělí do struktury; seznam souborů + pozorování |
| Checklist, Gotchas, Open questions | viz níže |

**Gotchas z praxe:** `"_DESIGN_NOTES".isupper()` je `True`; `True`/`False` jsou `int` (testovat u každého číselného parametru) a `1`/`0` u každého `bool`;
`\d` bere i číslice jiných písem (do odmítnutých případů dát `"٣"` a `"１"`); patterny testovat `fullmatch` a včetně `"1\n"`; po
`from .RED import RED` je atribut balíčku objekt, ne modul; `isatty()` zavřeného streamu vyhazuje `ValueError`; vláknový test bez timeoutu zavěsí celý běh.

**Poznámka k ověřování umělou inteligencí:** v sandboxu často chybí `pytest` a `simplibs-exception`; AI pak použije náhražky a řekne to. **Skutečné ověření je autorův běh**
(řádek se souhrnem + tabulka pokrytí).

## 6. Testovací nástroje ostatních knihoven

Většina knihoven dodává nástroje pro testování svého druhu kódu; **pro takový kód jsou první volbou** (jedno deklarativní volání nahradí desítky ručních `assert`ů).
Parametry nástrojů se do guide nekopírují — jejich README je jediný zdroj; guide dává **mapu**, **společný kontrakt** a **pravidla použití**.

| Testovaný kód | Nástroj | Balíček |
|---|---|---|
| validační raiser, validátor | `assert_exception_function` | `simplibs.exception.testing` |
| třída výjimky | `assert_exception_class` | `simplibs.exception.testing` |
| mnoho raiserů a tříd v jednom testu | `exceptions_bulk_test` + `FuncCase`, `Kwargs` | `simplibs.exception.testing` |
| třída `Rule` | `assert_rule_contract` | `simplibs.rules.testing` |
| validovaný typ (`validated_type`) | `assert_type_contract`, `assert_type_validate_call_integration` | `simplibs.validate.testing` |
| wrapper `validate_*` a jeho `*_rule` | `assert_validate_wrapper` | `simplibs.validate.testing` |
| `Action` (sync i async); alias akce | `assert_action`, `assert_action_alias` | `simplibs.actions.testing` |
| regex term | `assert_pattern` | `simplibs.regex.testing` |
| `SimpleConstant`/`SimpleObject`, mixin, dávka | `assert_simple_object`, `assert_simple_mixin`, `bulk_test` s `ObjectCase`/`MixinCase` | `simplibs.object.testing` |

Pomocné: `maybe_subtest`, `Kwargs` (`simplibs.exception.testing.tools`), sentinel `UNSET` (`simplibs-sentinels`).

**Společný kontrakt nástrojů:** fasáda nad malými assert funkcemi (pevné pořadí: mělké → volitelné → hluboké; každou jde volat i samostatně); `subtests` první, volby jen
jako klíčové argumenty; `verbose=True` = každá kontrola vlastní subtest, `False` = první selhání vyhodí; `intro` předpona; `deep_check` (výchozí `True`) vypíná vyčerpávající
kontroly; **`UNSET` = „nekontroluj"**, `None` je hodnota, kterou lze kontrolovat; nástroj vrací, co sestavil nebo zachytil; guard clauses; **mechanické je automatické, byznys logiku dodá uživatel**.
Textová pole se porovnávají podle **obsažení** (`in`); `exact_match=True`/`startswith=True` zpřísní. `subtests` je od **pytest 9.0** vestavěné (`dev` extra deklaruje `pytest>=9.0`).

**Testy validačních raiserů:** raiser nemá logiku, jen vyhodí jednu kartu → jeho test kontroluje **celou kartu jednou** (`assert_exception_function`), volající kód jen název karty.
Literály karty se kopírují z raiseru (přeformulovaná karta test shodí — záměrně).

## 7. Rozdělané a nerozhodnuté

1. **Sedm úprav `README_GUIDE_TESTS.md`** z dřívějšího chatu *(v nahrané verzi nebyly zapracovány; ověř)*: řádek stavu; obsah (+ „Testing validation raisers"); odkaz v „What gets a test file";
   celá sekce o nástrojích ← `section_testing_tools.md`; nová sekce ← `section_testing_validation_raisers.md`; řádek v kontrolním seznamu; otevřené otázky.
2. **Soubor na raiser, nebo hromadný test na složku?** `style` dělá první, `exception` druhé (pro svůj subsystém); co dovoluje „zrcadlové pravidlo", **není rozhodnuto**.
3. `exact_match=True` na raiserech **nezkoušeno**; **guide pro stavbu nového testovacího nástroje** (společný kontrakt je jeho začátek) chybí.
4. Mutation testing jako nástroj (dnes ručně); **podlaha pokrytí v CI** (`--cov-fail-under=100`); **sdílený modul s falešnými objekty** (`FakeStream` se opakuje); testy druhu „tools" (funkce a dekorátory mimo třídu) guide nepokrývá.
5. **README testovacích nástrojů** mají nejednotné názvy (`README_ASSERTS_…`, `README_TESTING_ASSERTS_…`, `README_TESTING_ASSERT_…`), v `validate` je přejmenování rozpracované (hlavní README odkazuje na jiné názvy, než jaké jsou v zipu);
   překlepy `…VALIDATE_WARPER` (→ WRAPPER) a `README_MAYBE_SUBSET` (→ SUBTEST); rozbitá sazba v `README_TESTING_ASSERT_ACTION.md` (`reads \action.is_async``); `serializátor` v `README_CLASS`; `ssert_` v `README_OBJECT_TESTING`.
6. **Jak vypadá README testovacího nástroje** (dnes: Architectural Principles → Execution Flow → Quick Usage → Configuration & Parameters → jednotlivé kontroly → Real-World Example; obsah jako citace) — má být „jednoduché pomocné README" (druh 2); šablonu dořeší vlákno README.
7. Autorova **neprobraná témata**: jak se píší testy nástrojů samotných; testy knihoven bez vlastních testovacích nástrojů.

## 8. Myšlenka k pozdější diskusi: testy README (autor ji zapsal, nehodnoceno)

Nástroje, které by README kontrolovaly, a případně i **testy README** uvnitř testů knihovny (v omezené podobě):
(a) **kontrola příkladů** — zda dávají smysl; (b) **kontrola odkazů** — zda fungují. Nástroje by žily v kotevní knihovně `simplibs`.

*Moje předběžné poznámky (🟡, k ověření):*
* **Odkazy:** `check_links.py` už je (odkazy, kotvy, absolutní GitHub odkazy mapované na lokální soubory). Dalo by se přidat ověření externích adres (síť; volitelně) a PyPI odkazů.
* **Příklady:** proveditelné **v omezené podobě**: vytáhnout bloky ```python, spustit, porovnat výsledky z komentářů `# -> hodnota` a `# -> raises: …`. Omezení:
  bloky nejsou vždy samostatné (guide hlavního README to u Quick Startu už vyžaduje), zástupné `<…>` a `...`, vedlejší efekty na disku, hodnoty závislé na stroji (`PosixPath('/home/me/…')`),
  náhodnost (`randomize`), terminál (`style`, `cli`), asynchronní kód. Nutná je **konvence** (značka „spustit"/„přeskočit", oddělení komentáře za výsledkem).
* **Počty** („sixty-two presets", „thirteen actions") jdou kontrolovat testem proti `__all__`/kódu — nejlevnější a nejcennější část.
* Zvažuje se také, kde to běží: v CI s tříosou maticí, lokálně před vydáním, nebo jen při povýšení na 1.0.0.

## 9. Co přiložit k tomuto vláknu (okruhy)

* **Aktuální `README_GUIDE_TESTS.md`** (nejlépe už se zapracovanými úpravami) a oba soubory `section_testing_*.md`, `conftest.template.py`, a z `README_GUIDE_PROJECT.md` aspoň část o `tests.yml`.
* **README všech testovacích nástrojů** (z `exception`, `rules`, `validate`, `actions`, `regex`, `object`) — jsou jediným zdrojem pravdy o parametrech.
* **Reprezentativní skutečné testy** po jednom na každý druh kódu (raiser, strict funkce, třída, builder, přepínač/context manager, vlákna/async, definiční složka, test veřejného API) a **`conftest.py`** jedné knihovny.
* **Výsledek běhu** jedné knihovny (souhrn + tabulka pokrytí) a `pyproject.toml` (sekce pytest/coverage).
* Pro téma testů README: balíček `readmes/main_readmes/` a `check_links.py`, `check_docs.py`.
* Pokud je: autorův **skript na rozložení dávek testů** (marker `# >>> tests/<cesta>`).

## 10. Návrh prvních kroků

1. Zapracovat sedm úprav (mechanicky) a ověřit odkazy `check_links.py`.
2. Posudek: projít 3–4 skutečné sady testů (style a jiná knihovna s jiným druhem kódu) a říct, co guide nepokrývá a které vzory jsou lepší do budoucna.
3. Projít nerozhodnuté otázky (bod 2, 3) — doporučení + výchozí volba.
4. Sada souborů ve stylu hlavního README: guide (pravidlo → proč → zlatý úryvek), šablony (`conftest`, soubor testu podle druhu kódu), příklady, audit; pak případně nápad s testy README.
