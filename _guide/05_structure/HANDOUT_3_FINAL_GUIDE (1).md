# Handout 3: guid kódu ve finální podobě

Stav k 12. 11. 2026. Předává se z vlákna „guid pro psaní kódu". Slouží pro další vlákno (rozbor souborů)
a pro poslední vlákno (práce nad všemi daty a finální podoba guidů).

---

## 1. Jak s Sudipem pracovat

* **Klidný, navrhující tón.** Žádné příkazy a číslované rozkazy, imperativ je mu nepříjemný.
* **Jedna věc najednou.** Dokončit otevřené vlákno, než se otevře další.
* **Dávky.** Před každou dávkou domluvit obsah a říct, zda od něj ještě něco potřebuješ.
* **Doručování.** Žádné zipy ani celé projekty, jen soubory, které se změnily, a **úplný seznam všech změn**.
  Dokumentace a drobné úpravy kódu jedním skriptem `apply_*.py` (hledaný text musí sedět právě jednou, nic se nezapíše,
  dokud nesedí vše, `--dry-run`, zachovat CRLF/LF). Nový nebo hodně přepsaný kód a zrcadlené testy jako
  `# >>> cesta` dávka `.txt`.
* **Guidy jsou doporučení, ne zákon.** Důležité slovo od autora: píšeme osvědčené postupy a používaná pravidla,
  ne zákon. Nikde nepropagovat „jen takto a nikdy jinak". Guid mohou číst i cizí lidé a poslední, co autor chce,
  je dojem, že vymýšlí neměnná pravidla bez flexibility. Pro asistenta je jasné pravidlo pohodlné, pro člověka je
  to vždy pocit a programátorský zen (cesta, ne předpisy).
* **Kód není dokonalý.** To, co je v knihovnách, není měřítko. Styl se vyvíjí a autor je otevřený názoru asistenta,
  když má oporu.

## 2. Kde jsme

Hotové (hrubá podoba), složka `docs/code_guides/`:
`README_GUIDE_CODE.md` (kapitoly 0 až 14), `section_code_classes.md`, `section_code_design_notes.md`,
`section_code_validation_exceptions.md` a šest šablon (`logic_function`, `class`, `rule`, `raiser`, `definition`, `init`).

Plán:

1. **Další vlákno:** rozbor souborů v `docs/` (zhruba 70 souborů, viz strom ve vláknu).
2. **Poslední vlákno:** práce nad všemi daty, finální podoba všech guidů.
3. **Před 1.0.0 každé knihovny:** audit (viz část 6).

## 3. Rozhodnuto (přepsat do guidu)

| # | Téma | Rozhodnutí | Kde v guidu |
| :-- | :--- | :--- | :--- |
| 7 | Kotva `# Annotations` | Vše, co je jen pro typovou analýzu: blok `if TYPE_CHECKING:` s importy, `TypeVar`, `ParamSpec`. Typový import tam zůstává i s více tečkami. | 4.2 a Open questions |
| 8 | Import přes složku | Co složka vyváží v `__init__.py`, importuje se přes složku. Interní soubor, který se nevyváží, se importuje ze souboru. | 4.4 |
| 9 | Podtržítka | Složka s podtržítkem: nic z ní neopouští knihovnu. Uvnitř takové složky už složky podtržítko nemají (`_common/helpers`). Soubor s podtržítkem je pomocník soukromý pro svou složku. | 2.5, 2.6, 6.4 |
| 10 | `_common` | Kostička žije u nejnižšího společného předka svých uživatelů. Jedna složka = její `_helpers`. Používá-li ji nadřazený proces, žije u něj. | 2.6 |
| 12 | Historie v poznámkách | „Co se změnilo od minulé verze" je chyba. Smí tam být jen jako součást vysvětlení konstrukce (dříve takto, nevyhovovalo to kvůli tomuto). | 3.5, 10 |
| 14 | Úrovně knihoven | **00** základ bez kódu a guidy, **01** základní knihovny, **02** nadstavba pro určitý účel nad 01, **03 a výš** specializované knihovny nad 01 i 02. | 2.1 |
| 5 | Sekce docstringu | Podle Google guidu: `Args`, `Returns`, `Raises`, `Yields`, plus vlastní rozšíření (viz níže). | 5.2 |
| 3, 4 | Parametry na řádek | Ideál: každý parametr na vlastním řádku (optická kotva). Metoda jen se `self` může být rozdělená i na jednom řádku podle situace. Je to preference. | 5.1 |
| – | Prefix v `error_name` | Volné. Prefix s jménem knihovny se netlačí a nepíše jako pravidlo. | 7.7 |
| 13, 16, 18, 19 | Nesrovnalosti v kódu | Řeší se až auditem před 1.0.0. | Open questions |

## 4. Navrženo asistentem, čeká na potvrzení

| # | Téma | Návrh | Co chybí |
| :-- | :--- | :--- | :--- |
| 1 | `error_name` | `UPPER_SNAKE_CASE` (201 z 225 použití). README uvádí, že se jméno exportuje v `to_dict()`/`to_json()` a že režim `LOG` skládá logfmt, kde by mezery vyžadovaly uvozovky. Banner může při zobrazení nahradit `_` mezerou. | Rozhodnutí autora (jeho původní sklon byl k mezerám). |
| 2 | Mezery kolem `=` v klíčových argumentech | Bez mezer (PEP 8, Google, 215 z 225). Výjimka: podpis s anotací a výchozí hodnotou. | Potvrzení. |
| 6 | Titulek poznámek | Povinné jen jméno (`# keep_between`), fráze za pomlčkou volitelná. | Potvrzení. |
| 11 | Presety a poznámky | Jedno kritérium pro všechno: poznámky jsou tam, kde je co vysvětlovat nad docstring. | Potvrzení. |
| 17 | Konce řádků | LF všude (`.gitattributes` `* text=auto eol=lf`, `.editorconfig`, nastavení PyCharmu, jednorázová konverze auditem). | Potvrzení. |
| 10 | `_common` | V příkladu autor napsal „v D", asistent předpokládá „v B" (společný předek). | Potvrdit. |

## 5. Úkoly pro guid

1. **Změkčit tón.** Zhruba 6 tučných pravidlových vět, 4× *must*, 8× *never*, 5× *always* a mnoho *only*. Nahradit
   „preferuje se", „obvykle", „výchozí je" a ke každému pravidlu nechat „kdy ne". Zkontrolovat tučné věty v 2.2, 2.5,
   5.3, 7.1, 8.3 a checklisty (formulovat jako „zkontroluj, jestli", ne jako povinnost).
2. **Přepsat podle části 3:** 2.1, 2.5, 2.6, 3.5, 4.2, 4.4, 5.1, 5.2, 6.4, 7.7, 10.
3. **Opravit odkazy:**
   * `README_GUIDE_TESTS.md` je teď v `docs/tests_guides/`, odkaz vede do stejné složky,
   * `README_GUIDE_PROJECT.md` v seznamu souborů není (možná ho nahradil `README_GUIDE_WORKFLOW.md`), zkontrolovat,
   * zpětný odkaz `README_GUIDE.md` neexistuje,
   * kapitola 13 říká, že dohoda o předávání souborů (`# >>> cesta`, `apply_*.py`) není v guidu pro projekt:
     zkontrolovat `README_GUIDE_WORKFLOW.md` a rozhodnout, kde má ta dohoda bydlet.
4. **Šablony:** upravit podle části 3 (`Args`/`Returns`, `# Annotations`, titulek poznámek) a doplnit v 14.2 složku
   `docs/code_guides/`.
5. **Čísla v guidu** (470 souborů, 201 z 225 apod.) jsou snímek sedmi knihoven: nechat, nebo vypustit?
6. **Ukázkové soubory:** místo nich je index v 14.3. Chce autor přesto samostatné anotované ukázky?
7. **Kontrola dokumentů:** v jiných dokumentech může zůstat stará formulace, že `_DESIGN_NOTES` zapisují změny.

## 6. Audit před 1.0.0 (plán autora)

Autor předá hotový guid a zip knihovny. Asistent porovná kód s guidem a vrátí:

* **report** všeho, co našel,
* **skript `apply_*.py` jen pro mechanické opravy** (konce řádků, rozdělení parametrů, formát `error_name`, kotvy,
  názvy sekcí docstringu, mezery kolem `=`). Věci, které potřebují úsudek (rozdělení funkce, přepis poznámek,
  vymýšlení titulků), zůstanou v reportu.

Už známé body, které audit ponese: dva soubory s `Params:`/`Return:`; čtyři soubory v `file/logic/operations`
(`backup_file`, `copy_file`, `move_file`, `delete_file`) s historií v poznámkách; prázdná kotva `# Outers` v
`signature/collector/ParameterCollector.py`; raisery v `signature` s mezerami v `error_name` a kolem `=`; smíšené konce
řádků (CRLF má `validate` 49 souborů, `actions` 36, `rules` 25, `file` 12, `path` 8; nezkoumáno, zda jsou někde
smíšené v jednom souboru); 12 modulů v `actions` bez `_DESIGN_NOTES`.

## 7. Trasování výjimek: nálezy k rozhodnutí

Soubory `extract_caller_info.py` a `with_location_offset.py` v `exception/core/_helpers/tracing/`.

1. **Vzor `"simplibs/"` se po `Path(...).as_posix()` změní na `"simplibs"`** (lomítko zmizí), takže se vyfiltruje každá
   cesta se slovem `simplibs`. Ověřeno spuštěním: kód v `…/simplibs/LIBS/…` i v `…/simplibs-playground/…` vrátí
   místo uživatelovy funkce nejvzdálenější rámec (`<module>`). Týká se i testů ve vývojovém stromu.
   *Návrh:* systémovou část vyřadit podle jména modulu rámce (`f_globals["__name__"].startswith("simplibs.")`),
   cestové vzory ponechat jen pro `LOCATION_BLACKLIST`. Rozhodnutí autora.
2. **„Zero disk I/O" v poznámkách:** `context=0` nečte zdroj, ale `inspect.stack` volá `os.path.exists` na každý
   rámec (v testu 75 volání na 22 rámců, Python 3.12). Upravit formulaci, případně procházet `currentframe().f_back`.
3. **`with_location_offset`:** pro `get_location=0` by se trasování zapnulo (u `False` zůstává vypnuto); obě větve jdou
   sloučit do `get_location + offset if get_location else get_location`. A klon dostane `exception=instance.exception`
   (třídu), takže se může ztratit spodní blok *Intercepted exception*. Ověřit testem.

## 8. Otevřené nápady a drobnosti

* `anorch`: co přesně znamená příklad úrovně 00, který autor uvedl?
* Vlastní výjimky knihoven (`LibraryNameValueError`, `LibraryNameTypeError`): zatím ne, možnost je.
* `check_code.py` podobný `check_docs.py` (přítomnost `_DESIGN_NOTES`, kotvy, číslování): jen jako možnost.
* Menší nezodpovězená otázka: co dělat, když se jméno nedá vymyslet krátce.
* `check_links.py` zmíněný v dřívějším handoutu v balíčku nebyl, byl jen `check_docs.py`.
* Starší README úrovně 01 mají `[▲ Back to Top]`, chybí jim čtvrtý odznak; `object` má starší blok About.

## 9. Co přiložit k dalšímu vláknu

Tento handout, `README_GUIDE_CODE.md` se třemi sekcemi a šablonami, a podle potřeby soubory z `docs/` ke kontrole.
