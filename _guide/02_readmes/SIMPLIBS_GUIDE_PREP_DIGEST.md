# SIMPLIBS GUIDE — přípravný souhrn (stav k 7. 11. 2026)

Účel: zítra přiložit tento soubor + vzorová README a nezačínat od nuly. Nic zde není rozhodnuté za tebe;
kde je volba, je označena jako **ROZHODNUTÍ** s mým doporučením.

---

## 0. Důležité: co si zítra „pamatuju"

Nový chat nic z dneška neví. Přečtené podklady se do něj nepřenesou, přenese se jen to, co přiložíš.
Proto tento soubor. Zítra stačí přiložit:

1. tento digest,
2. `README_GUIDE_PROJECT.md`, `README_GUIDE_TESTS.md`, obě šablony README, `check_docs.py`, `check_links.py`,
3. **vzory podle druhu README** (tabulka v sekci 2, sloupec „Vzor") — není třeba všech čtyřiceti souborů.

---

## 1. Co jsem prošel a jak důkladně

| Co | Jak |
|---|---|
| Šablony, `check_docs.py`, `konvence kodu.md`, `README_GUIDE_PROJECT.md`, `README_GUIDE_TESTS.md`, `section_testing_*.md`, `LICENSE.template` | celé |
| Čtyři chaty | celé (v prvním je třetí oddíl „kódy" prázdný; v druhém jsou prázdné závěrečné bloky). Soubor `…chatgpt_simplibs_guide_prvotni_uvaha.md` obsahuje ve skutečnosti vlákna s Claude |
| Zipy `templates.zip`, `SIMPLIPS_GUIDE.zip` | rozbaleny; obsah je **shodný** s volnými soubory (`diff` všech šablon, příruček, chatů i `konvence kodu.md` bez rozdílů; jen `SIMPLIPS_GUIDE.zip` obsahuje ještě vnořený `templates.zip`) |
| path: hlavní README + 7 pomocných | celé |
| style: hlavní README + `CLASS`, `SETTINGS`, `PRESETS`, `CONSTANTS`, `COLORS` | celé |
| validate / rules / actions (zipy, 35 README) | **strukturálně** (nadpisy, záhlaví, zápatí, počty sekcí, odkazy) + celé: hlavní README validate (kromě ř. 130–200), `VALIDATE_INT`, `TOOLS`, začátky `ASSERT_ACTION`, `RULE_PREDICATE_STRINGS`, `ACTION`. Ostatní jsem nečetl řádek po řádku |
| Mechanické kontroly | odkazy a kotvy ve všech 5 knihovnách (49 souborů), konce řádků, shoda bloku „About simplibs", součty (56 kódů ANSI, 62 presetů, 13 akcí) |

---

## 2. Katalog druhů README, které v praxi existují

Tohle je hlavní zjištění: **šablona `README_HELPER` pokrývá jen jeden z osmi druhů.** Manuál musí mít pro každý druh
kostru. Sloupec „Stav" říká, jestli je druh ustálený (✅), nebo se v knihovnách liší (🟡).

| # | Druh pomocného README | Vzor | Kostra | Stav |
|---|---|---|---|---|
| 1 | **Balíček funkcí** | `README_PATH_ENSURE.md`, `README_PATH_CHECKS.md` | H1 → úvod + import → „A note on …" → ToC → karta na funkci (Parameters / Returns / Raises / Example usage / Under the hood / 💡) | ✅ nejlépe zpracovaný, odpovídá šabloně |
| 2 | **Třída** (metoda po metodě) | `README_STYLE_CLASS.md` | totéž, ale karta = konstruktor, property (`**Type:**`), dunder metody; na konci „Errors of this class" | ✅ |
| 3 | **Settings / přepínač + context manager** | `README_STYLE_SETTINGS.md` | jako 1 + sekce „starting position" a „the `with` manager" (chování, vlákna, dekorátor) | ✅ (jedinečný obsah, ale kostra stejná) |
| 4 | **Konstanty** | `README_STYLE_CONSTANTS.md` | karta s `**Type:**` místo Parameters; tabulky kódů; „Where the constants are used" | 🟡 jen jeden vzor |
| 5 | **Presety / rodina hotových hodnot** | `README_STYLE_PRESETS.md` | karta = *skupina* (tabulka), ne jedna věc; „Quick reference — all sixty-two" | 🟡 jen jeden vzor |
| 6 | **Anotace / typy** | `README_PATH_ANNOTATIONS.md` | karta: Definition / Accepts / Rejects / Example / „Why …" | 🟡 jen jeden vzor |
| 7 | **Rodina tenkých tříd (Rules)** | `README_PATH_RULES.md`, `README_RULE_PREDICATE_STRINGS.md` | **odlehčená karta**: Parameters / `describe()` / Example / Notes; u triviálních jen řádek `describe()` + `Error name` + 1–3 řádky kódu; bez Returns, Raises, Under the hood | 🟡 vznikla organicky, není popsaná |
| 8 | **Akce (zabalené funkce)** | `README_PATH_ACTIONS.md` | karta: „Wraps `fn`" / Constructor options / Main input → Returns / Example; úvodní kapitola „How an action is built and called" | 🟡 jen jeden vzor |
| 9 | **Nástroj pro testování** | `README_TESTING_ASSERT_ACTION.md`, `README_TESTING_ASSERTS_RULE_CONTRACT.md` | zcela jiná kostra: Architectural Principles → Execution Flow → Quick Usage → Configuration & Parameters → jednotlivé kontroly → Real-World Example; ToC jako citace `## 💡 Table of Contents:` | 🟡 jiná než všechno ostatní |
| 10 | **Staré validátory** | `README_VALIDATE_INT.md` | tabulka Parameters, žádný ToC, žádné „Back to top", kód „built on" místo karet | ⚠️ zastaralý styl |
| 11 | **Prózou psané nástroje / dekorátory** | `README_TOOLS.md`, `README_DECORATORS.md` | co + proč, tučné úvody odstavců, bez Parameters/Returns | 🟡 záměrně jiný? |
| 12 | **Vnitřní engine** | `README_RULE_TYPING_BUILDERS.md` | struktura nezkoumána do hloubky | ❓ |

**Hlavní README** se v pěti knihovnách liší takto:

| Prvek | path | style | actions | rules | validate | Šablona |
|---|---|---|---|---|---|---|
| Badge `tests` | ❌ | ✅ | ❌ | ❌ | ✅ | ✅ (4 badge) |
| „Requires Python 3.11+ …" v Installation | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| Sekce domén | H2 s názvem složky (`logic/checks/`) | H3 pod „📖 Quick Reference" | vlastní H2 | „📖 Rule Quick Reference" | „Architecture: 3 Layers" | **obojí** (H2 doména *i* Quick Reference → odkaz dvakrát) |
| Volitelná sekce navíc | „🪟 Platform Notes" | „🪟 Terminal Notes" | — | — | „🔭 About the library, from the author's point of view" | **nepopsáno** |
| Exceptions | tabulka *tříd* (`ParamError`, `StateError` …), bez prefixu | tabulka *jmen karet* `STYLE_*` | věta, bez tabulky | věta, bez tabulky | vlastní `ValidateError` + dvě podtřídy | tabulka jmen karet s prefixem |
| Konec souboru | License + `---` | License + `---` | + `[▲ Back to Top]` | + `[▲ Back to Top]` | + `[▲ Back to Top]` | „vložit doslova" |

Blok „About simplibs … License" je ve všech pěti **obsahově shodný**; liší se jen zalomením řádků (actions)
a přidaným odkazem „Back to Top" (rules, validate). path a style jsou bajt po bajtu stejné.

**Rozložení `docs/`:** style a actions = plochá `docs/`; path = `docs/` + `docs/logic/`; rules = `docs/rules/` + `docs/testing/`;
validate = `docs/validators/`, `docs/decorators/`, `docs/tools/`, `docs/testing/`.

---

## 3. Nalezené nesrovnalosti (ověřené)

### Odkazy a kotvy (spuštěno `check_links.py`, viz sekce 6)
- **actions:** `docs/README_CREATOR.md` odkazuje na `../README.md#-create_action` a `docs/README_DECORATOR.md` na `../README.md#-to_action`. Takové nadpisy v hlavním README nejsou.
- **validate:** hlavní README odkazuje na `docs/testing/README_ASSERT_TYPE_CONTRACT.md`, `README_ASSERT_TYPE_VALIDATE_CALL_INTEGRATION.md` a `README_TESTING_ASSERTS_VALIDATE_WRAPPER.md`. V zipu se soubory jmenují `README_ASSERTS_TYPE_CONTRACT.md`, `README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md`, `README_ASSERTS_VALIDATE_WARPER.md`. Hlavní README je novější (7. 11.) než soubory (24. 9.), takže jde nejspíš o rozpracované přejmenování. Stejně: tři různé předpony testovacích README v knihovnách (`README_ASSERTS_…`, `README_TESTING_ASSERTS_…`, `README_TESTING_ASSERT_…`).
- Ostatní odkazy v 5 knihovnách sedí (celkem ≈ 810 odkazů: vnitřní kotvy, relativní i absolutní). `LICENSE` jsem nemohl ověřit — v podkladech není.

### Obsah proti sobě
- `README_PATH_ACTIONS.md` říká „All **twelve** actions are synchronous", ale ToC i hlavní README mají **třináct** (po přidání `NormalizeEntryPath`). Přesně ten druh chyby, který má guide chytat.
- `README_PATH_TRANSFORMERS.md`: dvojitý oddělovač `---` / `---` před `normalize_entry_path`; jen tato karta používá odrážky `-` místo `*` a jiné zalomení (~80 sloupců). Vypadá jako psaná jinou rukou.
- `README_PATH_ACTIONS.md`: `**Constructor options:**` + prázdný řádek + `None.` (NormalizeEntryPath) vs. `**Constructor options:** none.` (ostatní).
- `README_TESTING_ASSERT_ACTION.md` (actions): rozbitá sazba v bodě 2 „Execution Flow" (`reads \action.is_async``) — chat 1 ji už hlásil, v zipu je pořád.
- Součty, které **sedí**: 56 kódů ANSI, 62 presetů (8+16+16+8+8+6).

### Konce řádků (otevřená otázka z `README_GUIDE_PROJECT`)
15 z 49 README v knihovnách má CRLF: celé **validate** (14 souborů) a `README_STYLE_COLORS.md`. Smíšené soubory žádné.
→ `.gitattributes` s `* text=auto eol=lf` je tedy skutečný krok, ne jen otázka.

### Šablony a guide
- `README_HELPER.template.md`: odkaz zpět míří na `../../LIBS/02-03__STYLE/simplibs-style/README.md#…` — lokální cesta tvého disku. Skutečná README používají `../README.md#…` (nebo `../../README.md#…` u podsložek).
- `README_MAIN.template.md` neodpovídá žádné reálné README (viz tabulka výše).
- **`check_docs.py` je slepý v těchto místech:** (a) hledá jen `docs/README_*.md`, ne podsložky → rules, validate a polovina path nejsou vidět; (b) přeskakuje všechny `http(s)` odkazy, takže odkazy hlavní README → pomocná README (povinně absolutní GitHub URL) neověří vůbec; (c) vyžaduje `--prefix`, ale path a rules nemají jednotný prefix jmen chyb (`IS_FILE_ERROR`, `HAS_SUFFIX_ERROR` …).
- `README_GUIDE_PROJECT.md`: odkazuje na `README_GUIDE.md`, `README_GUIDE_DOCS.md`, `README_GUIDE_CODE.md` — neexistují. Píše `templates/check_docs.py`, soubor je v `tools/`. Odkazy na šablony jsou jednou `../templates/…`, jednou `templates/…`. Věta o autouse fixture (oprava z chatu 1) **není zapracovaná**. Tvrzení „as of July 2026: checkout v7, setup-python v6" jsem neověřoval.
- `README_GUIDE_TESTS.md`: **sedm úprav z chatu 1 není zapracováno** (vložení `section_testing_tools.md` a `section_testing_validation_raisers.md`, řádky v kontrolním seznamu, otevřené otázky, odkazy v ToC). Sekce „Testing tools" je v něm pořád ta stará kostra s jedním řádkem.
- `konvence kodu.md` je psaná česky v první osobě („budu dodržovat"), zbytek guide je anglicky.

---

## 4. ROZHODNUTÍ, která je potřeba udělat před psaním `README_GUIDE_DOCS.md`

Doporučení jsou moje; rozhoduješ ty.

1. **Jazyk guide.** Doporučuji angličtinu (repo je veřejné, ostatní guide jsou anglicky). `konvence kodu.md` přeložit při převodu na pravidla.
2. **Rozložení `docs/`:** plochá, nebo zrcadlící strukturu balíčku? Doporučuji *zrcadlit* (path, rules, validate to už dělají) a upravit `check_docs.py`, aby hledal rekurzivně.
3. **Pojmenování souborů:** `README_<LIB>_<DOMAIN>.md` (šablona) vs. dnešní `README_<DOMAIN>.md` (actions, rules, validate). Doporučuji držet šablonu a sjednotit testovací README (`README_<LIB>_TESTING_<TOOL>.md`).
4. **Odkaz zpět v pomocném README:** `../README.md#…` / `../../README.md#…` podle hloubky. Šablonu opravit.
5. **Struktura hlavního README:** domény jako H2 *s tabulkou* (path), nebo „Quick Reference" s H3 (style)? Doporučuji style (jeden odkaz na doménu, kratší hlavní README), šablonu přepsat.
6. **Volitelné sekce** (Platform/Terminal Notes, „author's point of view", vlastní třída): sepsat jejich katalog a kdy se hodí.
7. **Jména chyb:** knihovna s prefixem (`STYLE_…`) vs. Rule-generovaná (`IS_FILE_ERROR`) vs. vlastní třídy výjimek (`ValidateError`). Guide musí říct, jak se který druh dokumentuje; `check_docs.py` pak musí `--prefix` umět nepoužít.
8. **Odlehčená karta** (druh 7): povolit jako oficiální druhý tvar karty? Doporučuji ano, pro rodiny tříd, které jsou tenkým obalem funkce.
9. **Staré validátory a prózové nástroje** (druhy 10, 11): přepsat do karet, nebo je uznat jako povolenou výjimku? Doporučuji přepsat validátory, prózu u dekorátorů nechat, pokud ji označíš jako záměrnou.
10. **Testovací README** (druh 9): samostatná šablona. Přijmout stávající kostru (Principles → Flow → Usage → Parameters → Checks → Example)?
11. **Testy raiserů:** soubor na raiser, nebo hromadný test na složku? (otevřené od chatu 1; `exact_match=True` zatím nezkoušeno)
12. **Konce řádků a `.gitignore`:** viz sekce 3; rozhodnout a zapsat do `README_GUIDE_PROJECT`.

---

## 5. Navržený postup na zítřek

1. Zapracovat zbylé úpravy do `README_GUIDE_TESTS.md` a `README_GUIDE_PROJECT.md` (mechanické, ~7 + 1 úprava; texty „najdi / nahraď" jsou v chatu 1).
2. Projít rozhodnutí 1–10 (hodina diskuse, ne psaní).
3. Napsat `README_GUIDE_DOCS.md`: pravidla společná všem druhům → jedna sekce na druh (kostra + zlatý vzor + špatný vzor) → kontrolní seznam → vzorce pro čísla a odkazy.
4. Opravit šablony README podle rozhodnutí; přidat šablonu pro testovací README a odlehčenou kartu.
5. Rozšířit `check_docs.py` (rekurzivní docs, absolutní odkazy, volitelný prefix) — základ je v `check_links.py`.
6. Teprve potom jednotná úprava stávajících README, knihovnu po knihovně, nejdřív `path` a `style` (jsou nejblíže cíli).

---

## 6. Přiložené nástroje

`check_links.py` — spouští se z kořene repozitáře: `python check_links.py --slug path`.
Prochází `README.md` a `docs/**/README_*.md`, kontroluje relativní odkazy, kotvy i absolutní odkazy na GitHub (mapuje je na lokální soubor) a hlásí chybějící `LICENSE`.
Zkoušel jsem ho na path, style a actions; na actions našel obě chyby z oddílu 3.
