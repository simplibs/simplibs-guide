# Handout: podněty pro guide README (z dokumentace `extractor_css` a `extractor_html`)

Pro nové vlákno, ve kterém se budou podněty řešit a guide dolaďovat. Vše níže vzniklo při tom, že jsem z guidu (`readme_guide.zip`) a z kódu vyrobil dokumentaci dvou knihoven bez jakékoli vzorové dokumentace sourozenců.

## 1. Kontext v kostce

* **Co se testovalo:** zda guide + šablony stačí k tomu, aby se README (main + helper) dala vyrobit automaticky z kódu.
* **Výsledek:** ano. Vznikly dvě kompletní sady (`extractor_css_docs.zip`: 8 souborů, `extractor_html_docs.zip`: 10 souborů) a oba changelogy. Guide stačil na strukturu, šablony karet i styl. Každé místo, kde jsem musel rozhodnout sám, je v tabulce níže.
* **Jak jsem pracoval** (stojí za zapsání do guidu, viz G16):
  1. přečíst guide a šablony, pak celý kód včetně `_DESIGN_NOTES`,
  2. mapa dokumentů, zrcadlo stromu kódu,
  3. helper README od nejnižší vrstvy nahoru (constants → rules → logic → actions → presets → profiles → plugin), main README až nakonec,
  4. kotvy jako placeholdery (`@@A:logic@@`), dosazené skriptem,
  5. automatické kontroly (odkazy, obsahy, shoda příkladů a kódu).

## 2. Podněty k guidu

U každého: **co se stalo → jak to teď řeší CSS/HTML docs → návrh**. Priorita: 🔴 rozhodnutí potřebuji, 🟡 doporučuji zapsat, 🟢 kosmetika.

### A. Chybějící rozhodnutí (guide mlčí)

| # | Pri. | Podnět | Jak to řeší CSS/HTML | Návrh pro guide |
|---|------|--------|----------------------|-----------------|
| G1 | 🔴 | **Exceptions u knihovny bez vlastních chyb** (CSS: nic; HTML: jedna karta `ParamError`) | Odstavec + tabulka „Situation → How it is reported“; u HTML tabulka *Exception / Raised by / Raised when* | Přidat „Shape C“ (bez vlastních chyb) a pravidlo: varování ≠ výjimka patří do tabulky „what is an exception and what is not“ |
| G2 | 🔴 | **Standardní nadpisy domén** chybí pro `logic/`, `profiles/`, `constants/`, `plugin/`, `file_rules/`, `annotations/`, `logic/templates/` | 🔧 logic, 📋 profiles, 🔖 constants, 🔌 plugin, 📐 file_rules, 🏷️ annotations, 🧾 logic/templates (podle Pythonu add-onu) | Doplnit tabulku „doména → emoji → vzor nadpisu“ |
| G3 | 🟢 | **Kolize emoji 🧩**: je standard pro `presets/` i pro „A Note on Scope“ | Scope note jsem nepoužil | Změnit emoji jedné z nich |
| G4 | 🔴 | **Karta pravidla chce `describe()`** text, který v kódu ani v README nikde není | Místo toho řádek `Built from:` (z čeho je pravidlo složené) | Udělat `describe()` volitelné, nebo definovat `Built from:` jako standard |
| G5 | 🔴 | **Hodně konstant** (CSS 13, HTML 30): žádná varianta karty nesedí | Tabulky po skupinách + příklad (`.findall`, `in`) + „Under the hood“ + závěrečný Quick reference s počty | Zapsat variantu „Table with groups“ |
| G6 | 🔴 | **Karta/tabulka pro `Profile`** neexistuje | Tabulka „at a glance“ (klíč, výstup, include, exclude, kroky), karta jako *Constant* s CLI příkladem, sekce „One page through each profile“, „A profile of your own“ | Přidat šablonu „Profile“ (CSS: 5 karet, HTML: 3 rodiny po tabulce) |
| G7 | 🟡 | **Úvodní příklad v main README může být bash** (CLI) | `bash` + `python` blok, jako Python add-on | Výslovně povolit; pravidlo „spustitelné tak, jak stojí“ platí pro oba |
| G8 | 🔴 | **Konvence příkladů** nejsou popsané: (a) varování `# -> 'text'   unchanged, with a UserWarning`, (b) `# -> raises: …`, (c) lidská poznámka se od hodnoty odděluje ≥3 mezerami, (d) hodnota na řádku pod dlouhým voláním | Všude dodrženo (kvůli skriptu `verify_readme_examples.py`) | Zapsat „Example conventions“ jako samostatnou sekci; je to základ automatické kontroly |
| G9 | 🔴 | **Podsložka domény** (`logic/templates/`): kam patří README, jak se jmenuje, jak vypadá nadpis v main README | `docs/logic/README_EXTRACTOR_HTML_TEMPLATES.md` vedle LOGIC (ne ve vlastní složce); v main README samostatná sekce `🧾 logic/templates/` | Rozhodnout: vlastní složka vs. vedle; a zda zrcadlo stromu platí pro jeden soubor |
| G10 | 🟡 | **Preset jako funkce** (`html_clean_steps(engine)`) není „Preset“ z příkladů (objekt postavený jednou) | Funkční karta + poznámka „why a function and not a constant“ | Zapsat jako povolenou variantu |
| G11 | 🟢 | **Stránka pro jedinou anotaci** (`TemplateEngine`) | Karta typu: `Type:` + příklad + tabulka obou hodnot | Zapsat minimální šablonu anotace |
| G12 | 🟡 | **Velikost main README**: HTML ~40 KB proti 20–27 KB u nejnovějších | Tabulky úplné (30 konstant, 13 profilů) | Rozhodnout, zda limit platí; případně povolit zkrácení konstant na skupiny |
| G13 | 🟡 | **Add-on, který staví na jiných add-onech** (HTML ← JS, CSS) | Installation je vyjmenovává, Related je vysvětluje, v presets je „A note on the other add-ons“ | Přidat do guidu pravidlo pro tento případ |
| G14 | 🟡 | **Testování profilů add-onu:** extractor 0.2.0 má `simplibs.extractor.testing` (`assert_profile`, tři „blades“) a `README_EXTRACTOR_PLUGINS` s doporučeními pro profily. Moje README o tom nic neříkají | Nic (podklady jsem neměl) | Rozhodnout, zda add-on README má mít „Testing your profile“ a odkaz; přinést oba soubory (viz 3) |

### B. Nesrovnalosti a drobnosti

| # | Pri. | Podnět | Poznámka |
|---|------|--------|----------|
| G15 | 🟢 | Helper guide odkazuje na `README_GUIDE_MAIN_README_1.md` | Víš, v plánu je opravit |
| G16 | 🟡 | **Kotvy u nadpisů s emoji s variation selectorem** (⚙️ 🛠️ 🏷️ ⚠️) | Existující README linkují `#-actions--pipeline-steps` (bez VS16), skript to dělá stejně; ověřit `check_links.py` |
| G17 | 🟡 | **Počty v textu** (thirteen profiles, 30 constants, „eight actions“…) jsou na mnoha místech | Guide nemá kontrolu počtů; navrhuji skript, který je odvodí z kódu a porovná s README |

### C. Postup a nástroje, které by mohly být součástí guidu

| # | Nástroj / postup | Co dělá | Stav |
|---|------------------|---------|------|
| G18 | **Pořadí psaní** (zdola nahoru po vrstvách, main README poslední, kotvy jako placeholdery) | Zajišťuje shodu počtů a kotev | Zapsat do guidu jako „Workflow“ |
| G19 | `_review/build_docs.py` | Dosadí kotvy a blok About, zkontroluje odkazy a kotvy, obsahy vs. karty, „Back to top“, shodu About se šablonou | Funguje; vstup `DOC_KEYS` (JSON název sekce → marker) |
| G20 | `_review/verify_readme_examples.py` | Spustí příklady z README a porovná s kódem (viz G8); přeskočí „Under the hood“ | Funguje; `# -> raises:` zatím jen „vyhodí cokoliv“ |
| G21 | **Kontrola „Under the hood“** proti zdrojákům | Každý řádek bloku se musí najít ve zdrojích (po normalizaci mezer) | Byl to jednorázový skript; stojí za to ho zařadit |
| G22 | **Příklady, které potřebují cizí knihovny** | Spouštěl jsem je proti náhražkám, takže před uploadem je nutné spustit verify se skutečnými knihovnami | Zapsat jako povinný krok před uploadem |

## 3. Co přinést do nového vlákna

**Nezbytné**
* aktuální `readme_guide.zip` (celý guide včetně šablon a příkladů),
* tento handout,
* `extractor_css_docs.zip` a `extractor_html_docs.zip` (v nich je `_review/` s oběma skripty a poznámkami); stačí i jen těchto šest souborů jako nové vzorové příklady pro `examples/`: `CSS_LOGIC`, `HTML_TEMPLATES` (podsložka domény), `HTML_PROFILES` (rodiny profilů), `HTML_CONSTANTS` (skupiny), `HTML_PRESETS` (funkční presety), `HTML_ANNOTATIONS` (jediná anotace),
* tvoje `check_links.py` a audity (`AUDIT_MAIN_READMES.md` a spol.): guide na ně odkazuje a nemám je.

**Hodí se (podle toho, co chceš v guidu řešit)**
* **README extractoru z verze 0.2.0** (`README_EXTRACTOR_PLUGINS`, `README_EXTRACTOR_TESTING`, `README_EXTRACTOR_TRANSFORM`): k G14 a k ověření, že popisují stav `partial` (README, které jsem dostal, ho nezmiňuje).
* **Testy** (`tests/` z `extractor_css`, případně i HTML): jako druhý zdroj pravdy pro příklady a okrajové případy. Tím se dá ověřit, že README tvrdí totéž co testy, a vzít z nich nové příklady. Pokud má testy i `extractor_html`, ještě lépe.
* **Soubory assertů** (`simplibs.extractor.testing`, `simplibs.exception.testing`): pokud se rozhodne, že README příklady mají být spouštěné i jako součást testů (nápad: `tests/test_readme_examples.py` zavolá verify skript), budou potřeba k tomu, aby to zapadlo do stejného stylu jako ostatní asserty.
* **Jedno dokončené README** z jiné vrstvy (např. 01-xx), aby šlo vidět, že nové šablony nerozbíjí starší.

## 4. Navržený postup vlákna

1. Projít sekci A (G1–G14) a pro každý podnět zvolit variantu. Nejdřív 🔴 (G1, G2, G4, G5, G6, G8, G9), ostatní pak dávkově.
2. Zapsat nové šablony a pravidla do guidu (po jednom bodu, aby šla každá změna ověřit na CSS/HTML docs).
3. Přidat do guidu workflow (G18) a nástroje (G19–G21), případně je zapojit jako testy.
4. Zpětně přegenerovat CSS/HTML README s opraveným guidem a porovnat rozdíl (to je zároveň test, že guide drží).

## 5. Mimo guide, ale otevřené (kód a balíčky)

Nevyžadují změnu guidu; patří do vlákna o kódu nebo před upload.

* `register_all`: docstring uvádí `StateError`, README extractoru `AlreadyExistsError` (`EXTRACTOR_PROFILE_EXISTS`); v obou add-onech. Docs používají druhou variantu.
* HTML: `ParamError` v `apply_to_html_blocks` nemá název karty (Python add-on má `CODE_EXTRACTOR_PYTHON_SOURCE_INVALID`).
* HTML: `html_clean_steps(None)` ztrácí odřádkování za `<script>` (čištění `simplibs-text` ořízne úvodní prázdné řádky bloku). Ověřit se skutečným `JS_CLEAN`; případně upravit kód a smazat 💡 poznámku v `LOGIC`.
* `pyproject.toml` obou add-onů: komentáře `CHECK` lze smazat. `simplibs-extractor>=0.2.0` je správně (`by_suffix`, `register_language` i `partial` jsou nové v 0.2.0), stejně `simplibs-exception>=1.0.0` (parametr `label`) a `>=0.1.0` u JS a CSS add-onu. Po vydání je ještě jednou zkontroluj.
* Před uploadem: spustit `verify_readme_examples.py` se skutečnými knihovnami (oba add-ony) a `check_links.py`.
* Do README jsem dal badge `tests.yml`, který je v šabloně; ověř, že workflow v repozitářích existuje. Odkazy na GitHub předpokládají repozitáře `simplibs/simplibs-extractor-css` a `-html`, větev `main`.
* Changelogy mají datum `2026-11-15`; uprav podle dne vydání.

## 6. Rozhodnutí, která jsem udělal sám a stojí za posouzení

Všechno níže guide výslovně neříká; vzal jsem to ze vzorů nebo z logiky věci:

* sekce „A note on …“ před obsahem každého helper README (scanner, engine, poškozený soubor, ochrana whitespace…),
* odstavec **Known limits** u scanneru,
* kód z „Under the hood“ sbalený do `<details>` tam, kde je delší než ~15 řádků,
* věta **Idempotent.** u kroků, které to splňují (jen tam, kde to platí),
* sekce **Errors of this package** na konci každého helper README, i když nic nevyhazuje,
* v main README „Documentation“ se sloupcem *What it describes*.

Kdybys nesouhlasil s některým z nich, napiš to hned na začátku nového vlákna. Zapíšeme to do guidu jako pravidlo, nebo ho vyloučíme.
