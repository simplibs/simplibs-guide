# 📨 Handout 3: vlákno STRUKTURA PROJEKTU A NÁSTROJE (simplibs guide)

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

# 🏗️ Téma tohoto vlákna: STRUKTURA PROJEKTU A NÁSTROJE (závěrečné vlákno)

**Cíl:** uzavřít vše, co nespadá pod **README – testy – kód**: jak vypadá hotový repozitář knihovny a co musí každý soubor říkat, jak se soubory kontrolují
navzájem a vůči kódu, jaké **nástroje** simplibs má a kde žijí (kotevní knihovna `simplibs`), jak se knihovna vydává a jak se **povyšuje na 1.0.0**,
a vstupní bod celého guide (`README_GUIDE.md`). Toto vlákno jde až **na konec**, až budou hotové guide README, testů a kódu.

## 5. Co už existuje: `README_GUIDE_PROJECT.md` (✅ ze `simplibs-style`)

**Struktura repozitáře:** `.github/workflows/tests.yml` · `docs/` (pomocná README) · `src/simplibs/<name>/` (`__init__.py` s veřejným API a `__all__`, prázdný `py.typed`, domény kódu) ·
`tests/` (musí obsahovat testy, jinak pytest skončí kódem 5) · `CHANGELOG.md` · `LICENSE` · `README.md` · `pyproject.toml`. V `src/simplibs/` **nikdy** `__init__.py`.

**`pyproject.toml`:** `setuptools>=77.0.3` (pro `license = "MIT"` jako SPDX); jméno `simplibs-<name>`; `version` = horní záznam `CHANGELOG.md`; `requires-python >=3.11` (stejné jako odznak a věta „Requires Python");
klíčová slova + vždy `simplibs`, `simplibs-<name>`, `developer-tools`; klasifikátory (*Development Status :: 3 - Alpha* dokud je `0.x`, Python 3.11–3.13, `Typing :: Typed`, jedno tematické);
`dependencies` = **jen co kód importuje**, každá s dolní mezí (kontrola `grep` na importy); `project.urls` (Homepage, Repository, Issues, Changelog); `dev` extra: `pytest>=9.0`, `pytest-cov>=5.0`
(+ případná testovací závislost **jen této knihovny**); sekce pytest (`-v -rs`, `pythonpath = ["src"]`), coverage (`branch = true`), `packages.find where = ["src"]`, **`package-data "simplibs.<name>" = ["py.typed"]`**
(bez ní `py.typed` v kole **není**; ověřit `python -m zipfile -l dist/*.whl | grep py.typed`).

**`CHANGELOG.md`:** Keep a Changelog + Semantic Versioning, nejnovější nahoře, legenda na konci; záznam po doménách (pojmenovaných jako README v `docs/`) + *Exceptions, Typing, Documentation, Tests & CI, Dependencies*;
jeden odrážka = jeden fakt; **každé veřejné jméno a každé chybové jméno přesně, nic navíc** (v `style` tahle kontrola odhalila 11 z 12 jmen); chování se jmenuje, ne jen jméno; o jiných knihovnách se netvrdí nic neověřeného; datum je datum vydání.

**`tests.yml`:** push na `main`, PR a ruční spuštění; instalace s `dev`; testy s pokrytím na Ubuntu/Windows/macOS × Python 3.11/3.12/3.13 = **9 nezávislých jobů** (`fail-fast: false`); jediný řádek, který se mezi knihovnami mění, je `--cov=simplibs.<name>`.
Odznak „tests" ukazuje „no status", dokud neproběhne první běh na `main`; na PyPI se objeví až s prvním vydáním, jehož README ho obsahuje. Verze akcí v šabloně: `checkout@v4`, `setup-python@v5`; v guide stojí „k červenci 2026: `checkout` v7, `setup-python` v6" — **neověřeno**, ověřit před vydáním (nebo `dependabot` s ekosystémem `github-actions`).

**Co se musí shodovat (jeden zdroj → kontrolované jinde):** verze (`pyproject` → CHANGELOG); Python 3.11+ (`requires-python` → odznak, věta, klasifikátory, matice CI); závislosti (importy v kódu → pyproject, README Installation, CHANGELOG);
veřejná jména (`__all__` → README, CHANGELOG, pomocné README); chybová jména (`error_name="…"` v kódu → README, CHANGELOG); licence (`LICENSE` → pyproject, odznak, patička); jméno balíčku (`pyproject name` → odznaky, URL, `--cov=`, `source`).

**Kontrolní seznam vydání:** všech 9 jobů zelených · verze a datum · závislosti `grep`em · `check_docs.py` vypíše `OK` · příklady v dokumentaci byly spuštěny · kolo obsahuje `py.typed` · README (4 odznaky, odkazy absolutní) · `LICENSE` · About blok shodný.

**Gotchas:** `py.typed` chybí bez `package-data`; `license = "MIT"` selže na setuptools < 77; `pytest>=7.0` vypadá dobře, ale `subtests` je až od 9.0; testovací závislost jedné knihovny se nesmí zkopírovat do šablony; odznak „no status" po přidání workflow; changelog měl 11 z 12 chybových jmen.

**Otevřené v guide:** konce řádků (`CRLF`/`LF`; `.gitattributes` s `* text=auto eol=lf`), `.gitignore` (standardní nedefinován), **proces vydání** (jak se verze taguje a publikuje na PyPI — nepopsáno), verze GitHub Actions.

## 6. Nálezy z posledních dní (relevantní pro toto vlákno)

* **Konce řádků:** v hlavních README jsou starší soubory v CRLF (sentinels, exception, rules, validate, types, object, patterns); v pomocných README je CRLF celá knihovna `validate` a `README_STYLE_COLORS.md`; smíšené soubory nejsou. → `.gitattributes` je reálný krok.
* **`check_docs.py`** (autor) kontroluje: (1) vnitřní odkazy a kotvy, (2) odkazy na jiná README, (3) chybová jména v dokumentaci × v kódu (a že jsou všechna v hlavním README), (4) veřejná jména z `__all__` jsou někde v README. Spouští se z kořene: `--package src/simplibs/<name> --prefix <PREFIX>_`.
  **Slepá místa:** hledá jen `docs/README_*.md` (ne podsložky → `rules`, `validate`, polovina `path` nejsou vidět); **přeskakuje všechny http(s) odkazy**, takže odkazy hlavní README → pomocná README (povinně absolutní) neověří;
  vyžaduje jednu `--prefix`, kterou `path`/`rules` nemají.
* **`check_links.py`** (nový, v `readmes/main_readmes` balíčku, patří do `tools/`): rekurzivní `docs/`, mapuje absolutní GitHub odkazy na lokální soubory, hlásí chybějící `LICENSE`. **Nalezl:** mrtvé kotvy `#-create_action`, `#-to_action` (`actions`); v `validate` odkazy na soubory s jinými názvy než v zipu.
* **Audit hlavních README** (`AUDIT_MAIN_READMES.md`, skript není součástí guide): **8 z 21** splňuje mechanická pravidla (od `style` po `extractor-python`); `path` chybí odznak a věta o Pythonu, `file` věta; nejstarších 11 nemá čtvrtý odznak a má `[▲ Back to Top]`; `object` nemá Installation ani Quick Start;
  názvy souborů: `03-02_README_EXTRACTOR_PYTHON.md.md` (zdvojená přípona), dvakrát číslo `03-01`.
* Dvě emoji v názvech se opakují (`⚖️` u `sentinels` i `validate`, `🧬` u `object` i `regex`); registr emoji není.
* Rozsah README: nejnovější mají 20–27 KB, `extractor` 38 KB; limit není rozhodnut.

## 7. Kotevní knihovna `simplibs` a nástroje 🟡

* **Kotevní knihovna** `simplibs`: základ bez logiky; její README popisuje a odkazuje na všechny knihovny. Má obsahovat **guide** (readmes, testy, kód, projekt) a **nástroje společné všem knihovnám**. Její struktura, to, zda se guide dodává v balíčku, a jak se verzuje, **není rozhodnuto**.
* **Nástroje (inventura):**
  | Nástroj | Stav |
  |---|---|
  | `check_docs.py` | existuje (autor), má slepá místa (viz výše) |
  | `check_links.py` | existuje (nový), kontrola všech odkazů |
  | skript na **rozložení předávaného kódu** do souborů (značky `# >>> cesta`) | existuje (autor), **neviděl jsem ho** |
  | **kontrola příkladů v README** | 🟡 nápad (viz vlákno testů, oddíl 8) |
  | **testy README** uvnitř testů knihovny | 🟡 nápad |
  | audit hlavního README vůči guide | skript existuje, **není zatím nástrojem** |
  | `check_code.py` (struktura souborů přes `ast`) | 🟡 nápad |
  | kontrola `pyproject` × `CHANGELOG` × kód (verze, závislosti, jména) | 🟡 nápad — tabulka „co se musí shodovat" je jeho zadání |
* **Povýšení na 1.0.0** 🟡: proces není definován. Návrh k diskusi: knihovna prochází **kontrolními seznamy všech guide** + mechanickými kontrolami (odkazy, jména, počty, příklady, pyproject/CHANGELOG, audit README, struktura kódu, pokrytí testů), výsledkem je zpráva, co nesedí.
* **`README_GUIDE.md` (vstupní bod):** seznam guide, pravidlo o autoritě (guide > příklady), *co předat AI při jaké práci* (tyto handouty jsou předobrazem), a odkazy na šablony a nástroje.

## 8. Co přiložit k tomuto vláknu (okruhy)

* `README_GUIDE_PROJECT.md`, všechny šablony (`pyproject`, `CHANGELOG`, `LICENSE`, `tests.yml`, `conftest`, README), `check_docs.py`, `check_links.py`.
* **Jedna celá hotová knihovna** jako strom i obsah (kořen: `pyproject.toml`, `CHANGELOG.md`, `LICENSE`, `.github/workflows`, `.gitignore`/`.gitattributes`, jestli existují) a `pyproject` + `CHANGELOG` ještě dvou dalších, aby šlo vidět rozdíly.
* **Všechny autorovy skripty a pomocné nástroje** (rozložení kódu atd.) a popis, jak se používají.
* Co už existuje z **kotevní knihovny `simplibs`**; poznámky k procesu vydání na PyPI.
* Výstupy ostatních tří vláken (guide README, testů, kódu) — až budou, protože toto vlákno je z nich skládá a kontroluje.

## 9. Návrh prvních kroků

1. Inventura nástrojů (co existuje, co dělá, kde má žít) a rozšíření `check_docs.py`/`check_links.py` o slepá místa.
2. Rozhodnutí: konce řádků, `.gitignore`, proces vydání, verze akcí, struktura kotevní knihovny — s doporučeními.
3. Doladění šablon (`pyproject`, `CHANGELOG`) na stejnou kvalitu jako šablona hlavního README; příklady (skutečné soubory) + audit stávajících repozitářů.
4. Definice kontroly pro 1.0.0 a `README_GUIDE.md`.
