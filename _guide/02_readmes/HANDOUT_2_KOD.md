# 📨 Handout 2: vlákno KÓD (simplibs guide)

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

# 🧱 Téma tohoto vlákna: KÓD

**Cíl:** napsat `README_GUIDE_CODE.md` (a k němu šablony souborů a zlaté příklady): **jak kód simplibs vypadá a jak se staví** — pro každý druh kódu rozložení souboru, pojmenování,
docstring, poznámky o návrhu, validace, chyby. Podle něj pak píšu nový kód ve stejném stylu a při povýšení na 1.0.0 se kód kontroluje proti němu.

> ⚠️ **Co nevím:** **neviděl jsem zdrojový kód žádné knihovny.** Vím jen to, co je v `konvence kodu.md`, v README (hlavně v kartách „Under the hood", které ukazují skutečný kód
> zjednodušený o šum) a ve úryvcích v guide testů. Vlákno, v němž kód vznikal, jsem nečetl (v zachyceném chatu je část o kódu prázdná). Zbytek tohoto oddílu je proto
> **z druhé ruky** a vše označené 🟡 je moje extrakce, kterou autor nepotvrdil.

## 5. Co už existuje: `konvence kodu.md`

Seznam konvencí, psaný v první osobě („budu dodržovat"; vznikl v jiném vláknu), dosud **bez zdůvodnění a bez příkladů**:

* **Číslované komentáře:** tělo funkce se dělí na kroky `# 1.`, `# 2.1`, `# 4.2`; každý krok říká, co se děje, ne jak.
* **Importy:** nejdřív externí knihovny, pak `# Outers` (nadřazené balíčky) a `# Inners` (sourozenci ve složce).
* **`_DESIGN_NOTES`:** každý soubor končí blokem s *Purpose*, rozhodnutími a důvody; zapisuje se do něj i to, co se změnilo oproti staré verzi.
* **Jedna věc na soubor:** soubor se jmenuje podle toho, co dělá, i pro konstanty a pro `raise_*` helpery.
* **`_validations/`:** každý chybový stav má vlastní `raise_*() -> NoReturn`, které vyhodí kartu s `error_name`, `label`, `value`, `problem`, `expected`, `how_to_fix`, `exception=<stdlib typ>`.
* **`_helpers/`:** privátní pomocníci na úrovni své domény.
* **`_validate_call=False`:** rezervovaný bypass (klíčový argument) pro pravidla, která už typ vstupu zkontrolovala.
* **Pravidla (`Rule`):** `__slots__`, tři sekce (Rule, Description, Exception), `describe()` jako krátká jmenná fráze, výjimka přes `build_path_rule_exception`; konstruktor hlídá parametry přes `ParamError`.
* **Akce:** tenký `create_action(fn, main_param=..., class_name=...)` plus jednovětý docstring.
* **Konstanty:** `Final[frozenset]` s docstringem pod definicí.
* **Kořenový `__init__`:** exportuje jen **funkce a typy**; `rules` a `actions` jsou doménové a importují se přes svou složku.
* **Testy:** zrcadlí strukturu kódu 1:1.

**Princip, který se autorovi líbí** (z téhož souboru): kontrola má ověřit **to, co skutečně zažije pozdější zápis**, ne to, co tvrdí systém —
`is_path_readable` soubor skutečně otevře místo `os.access`; `can_create_inside` skutečně vytvoří dočasný soubor; `normalize_entry_path` rozlišuje „kde je obsah" a
„který je to záznam v adresáři", protože `delete_file("link")` musí smazat odkaz, ne cíl.

## 6. Principy viditelné v README 🟡 (moje extrakce k potvrzení)

* **Predikáty nikdy nevyhazují:** vše, co operační systém odmítne, je `False`; bezpečnostní kontrola **selhává uzavřeně** (`is_within` vrací `False`, ne výjimku).
  Špatný **typ** argumentu je naopak chyba (`ValidationError`).
* **Kontrola nemá vedlejší efekt** (dřívější `is_path_writable` otevřela neexistující cestu v režimu přidávání a **vytvořila prázdný soubor**; to je popsáno jako chyba).
* **Ověřit skutečně, ne zeptat se:** otevřít soubor, vytvořit dočasný soubor; speciální soubory (FIFO, zařízení) se nedotýkat.
* **Přesnost:** porovnávat **celé části cesty**, ne `startswith` na řetězci; rozlišit lexikální a rozřešenou cestu; `os.path.lexists`, aby i rozbitý symlink obsadil jméno.
* **Idempotence a „nedotýkat se existujícího obsahu"** u funkcí, které mění disk (`ensure_*`); race stav se hlásí jako `StateError`, ne jako zavádějící chyba oprávnění.
* **Přísné typy:** `bool` je `int` (kontrolovat `bool` **před** rozsahem); příznak je skutečný `bool` (`"no"` je pravdivé); `fullmatch` a výslovné `[0-9a-fA-F]`; regulární výraz se ověří **před** `int(..., 16)`.
* **Funkce, která „nikdy nevyhazuje", vrací `None`** a rozhodnutí nechává volajícímu (`parse_hex_color`); jedno místo zná jednu věc (jedna definice každého čísla a řetězce ANSI).
* **Příprava a kontrola při volání, ne při prvním `next()`:** funkce vracející generátor je obyčejná funkce, ne generátorová funkce.
* **Zamčené volby jsou skutečné funkce, ne `functools.partial`** (částečná aplikace mění jen výchozí hodnoty); `Collection` místo `Iterable` u parametrů pod `@validate_call` (jinak se generátor vyčerpá).
* **Neměnné výchozí hodnoty** (`frozenset`, `Final`); alias vs. rovný objekt je výslovně rozlišen (`DEBUG is DIM` × `ERROR == BRIGHT_RED_BOLD`).
* **Vrstvy, které se dívají jen doleva**; domény v `logic/` se navzájem neimportují (jediná výjimka: `recipes` kombinují); **funkce první, akce navrch** (logika žije jednou).
* **Jeden pojem — jeden soubor — jeden docstring**, aby ukázala nápověda v editoru; každá chyba je karta, která říká co, co se čekalo a jak to opravit.

## 7. Druhy kódu (osnova guide; seznam vychází z guide testů a z README)

Pro každý druh by guide měl dát: **umístění a jméno souboru, kostru souboru, docstring, `_DESIGN_NOTES`, validace a chyby, co se exportuje, zlatý příklad a kontrolní seznam**.

konstanta · skupina konstant (tabulka) · preset (jednořádková definice) · regulární výraz / `Regex` term · přísná funkce (validátor, parser) · normalizátor · builder funkce ·
neměnná třída hodnot (`__slots__`, `__eq__`/`__hash__`, `repr`, operátory) · globální přepínač / nastavení · context manager, který je i dekorátor · validační **raiser** (`raise_*`, `NoReturn`) ·
**`Rule`** · **`Action`** (`create_action`) · anotace / validovaný typ (`validated_type`, `Annotated` s predikáty) · definiční složka · registr a pluginy (`register_all`, entry point) ·
logger/handler třídy · `_helpers/` · re-exporty a `__all__`.

## 8. Rozdělané a nerozhodnuté 🟡

* **Pojmenování chyb:** předpona knihovny (`STYLE_…`, `TEXT_…`, `CODE_EXTRACTOR_PYTHON_…`) × názvy generované `Rule` (`IS_FILE_ERROR`) × knihovny, které rozlišují jen třídou (`path`, `file`). Guide musí říct, který druh kde platí; `check_docs.py` dnes vyžaduje jednu předponu.
* **Slovníček formátů, které neznám:** přesný tvar `_DESIGN_NOTES` a číslovaných komentářů, formát docstringů (sekce), styl anotací (`from __future__ import annotations`?), pojmenování privátních věcí, délka řádku, kdy je vhodné oddělit soubor.
* **Šablony souborů pro kód neexistují** (jsou jen pro README, pyproject, CHANGELOG, LICENSE, conftest, tests.yml).
* **Mechanická kontrola kódu** (podobně jako u README) 🟡 napadá se: `check_code.py` přes `ast` — `_DESIGN_NOTES` na konci souboru, bloky importů, číslované komentáře, `__all__` proti README, chybové názvy proti dokumentaci.
* **Konce řádků** (CRLF × LF) a `.gitattributes` — řeší vlákno projektu, ale týká se i zdrojů.
* Způsob předávání kódu: autorův skript rozděluje textový soubor se značkami na strukturu souborů (u testů je to `# >>> tests/<cesta>`); u kódu 🟡 totéž s `# >>> src/…`, **neviděl jsem ho**.

## 9. Co přiložit k tomuto vláknu (okruhy)

* **`konvence kodu.md`** a (až bude) šablony souborů pro kód.
* **Skutečné zdrojové soubory** — po 1–3 na každý druh z oddílu 7 (raiser, pravidlo, akce, konstanta/preset, anotace, neměnná třída, přísná funkce, builder, přepínač, `_helpers`) **včetně `_DESIGN_NOTES`**, plus **`__init__.py`** (kořen, doménová složka) a **strom složek** jedné celé knihovny.
* README s kartami „Under the hood" (např. `path`, `style`) — ukazují záměr kódu.
* `README_GUIDE_TESTS.md` (tabulka „What to cover, per kind of code" je kostra druhů kódu) a `README_GUIDE_PROJECT.md` (pyproject, struktura repozitáře).
* Stará vlákna s psaním kódu, pokud je lze exportovat (rozhodnutí a jejich důvody).

## 10. Návrh prvních kroků

1. Autor pošle reprezentativní soubory; já z nich **vyčtu skutečné konvence** a porovnám je s `konvence kodu.md` a s oddílem 6 (co sedí, co se liší, co z toho chceme do budoucna).
2. Posudek: kde se knihovny liší navzájem (např. pojmenování chyb) a co z toho převzít.
3. Rozhodnutí s doporučeními; potom guide ve stylu hlavního README: pravidlo → proč → zlatý úryvek → špatně → kontrolní seznam, **po druzích kódu**; šablony souborů; příklady; audit knihoven.
