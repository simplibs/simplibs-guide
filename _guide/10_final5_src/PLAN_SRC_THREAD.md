# 🗺️ Plán vlákna: `src/` knihovny `simplibs-guide`

Sestaveno 15. 11. 2026 na začátku vlákna, aktualizováno 16. 11. 2026 (nové vlákno). Podklady: `HANDOUT_5_DOCS_UPDATE_2.md`, `HANDOUT_6_SRC.md` (jen jako inspirace), `docs.zip`, autorův popis startovního balíčku.
✅ hotovo · 🟡 návrh nebo nerozhodnuto · ❌ nezačato · 👁 ověřeno · ⛔ neviděno
Čísla: **další skript má číslo 26, další dávka číslo 10** (použité skripty 1 až 25, dávky 01 až 09).

---

## 1. Osnova vlákna

| Krok | Co | Stav |
|---|---|---|
| 1 | Seznámení s `docs/` (structure, collaboration) | ✅ |
| 2 | Brainstorming, bloky A až F (oddíl 2); výstupem je seznam rozhodnutí | ✅ |
| 3 | Úprava docs podle rozhodnutí: kap. 1, 6, 9 ve `STRUCTURE`, `MANIFEST.toml`, `.gitignore.tmpl`, šablona `create_files` (**skript 21**, hotovo; autor ještě nespustil) a oprava poškozeného `init.py.tmpl` (**skript 22**) | ✅ 👁 na kopii |
| 4 | Kód: scaffold (funkce, pak tenký příkaz), potom kontrola před uploadem | 🟡 běží: **dávka 03** = `GuideError` + `names` ✅; **dávka 04** = `logic/manifest` (✅ zkoušeno na kopii, autor ještě nespustil); **dávka 05** = `logic/scaffold` (✅ zkoušeno na kopii, autor ještě nespustil); **dávka 06** = `cli` s příkazem `new` + `__main__.py` (✅ zkoušeno na kopii, autor ještě nespustil); **dávka 07** = `logic/check` + příkaz `check`, spolu se **skriptem 24** (✅ zkoušeno na kopii, autor ještě nespustil); **dávka 08** = zip skript `_create_code_zip.py` (šablona v `templates/scripts/`) + **skript 25** (odpojí `pending` v `MANIFEST.toml`) (✅ zkoušeno na kopii, autor ještě nespustil); **dávka 09** = kořen balíčku (✅ zkoušeno na kopii, autor ještě nespustil) |
| 5 | Pomocníci (`unpack`, `patch`, `zip`) a `export` | ❌ (možná další vlákno) |
| 6 | Testy nástrojů, složka v `docs/` o `src`, README příkazů, CHANGELOG, vydání `0.1.0` (vše v tomto vlákně, pokud vystačí kredit); rozšíření o podněty z praxe a hlavní README `simplibs-guide` | ❌ |

---

## 2. Brainstorming: body a otázky

U každého bloku: otázky, moje doporučení, a na konci řádek **Rozhodnuto**, který se vyplní.

### A. Kde co žije (šablony, `MANIFEST`, texty)

* Mají nástroje fungovat po `pip install` bez klonu repozitáře? (Autorův scénář „nainstaluju guide a spustím příkaz“ říká ano.)
* Jedou do kola jen šablony a `MANIFEST` (varianta A z Handoutu 6), nebo i texty guide?
* Projdou tečkové soubory (`.gitignore.tmpl`) přes `package-data`? 👁 **Ověřeno v sandboxu** (setuptools 68, ne 77+): vzor `templates/**/*` tečkové soubory **vynechá**, vzor `templates/**/.*` je přidá. Platí tedy dvojice `["templates/**/*", "templates/**/.*"]` nebo výčet souborů. Na autorově stroji ověřit ještě jednou.

**Rozhodnuto ✅:** šablony, `MANIFEST` a vše, co nástroje čtou, jdou do `src/simplibs/guide/…/templates/` a jedou v kole; texty guide zůstanou v `docs/`. `package-data` = `["templates/**/*", "templates/**/.*"]` (ověřit na autorově stroji). `patch.py.tmpl` zůstává v `docs/structure/templates/scripts/` (do nových knihoven se nekopíruje).

### B. Založení knihovny (scaffold)

* Jméno: z názvu aktuální složky, z argumentu, nebo z obojího s kontrolou?
* Dotazy (popis, závislosti), nebo vše jako `TODO(simplibs)`? Dotazy by udělaly kostru hned instalovatelnou (dnes má `pyproject` záměrně neplatné `dependencies`). Doporučení pro 0.1.0: bez dotazů.
* Prázdné složky (`__DOC__`, `docs`): skript je vytvoří, git je neuloží.
* Chování na neprázdné složce: `--force`, `--dry-run`, nikdy nepřepsat bez dotazu. `git init` jen na požádání, `.venv` nikdy.
* Rok v `LICENSE`: rok spuštění, nebo rok prvního vydání (otevřené v kap. 9 `STRUCTURE`)?

**Rozhodnuto ✅:** jméno knihovny je vždy jméno její složky (žádný argument, který by ho měnil; ✅ potvrzeno, skript 23 je aplikovaný), volitelná cesta ke složce (výchozí aktuální); před zápisem se ukážou odvozená jména a čeká se na potvrzení (`--yes` ho přeskočí). Žádné dotazy v 0.1.0, vše zůstává `TODO(simplibs)`. Existující soubory se přeskočí, přepíše je jen `--force`; `--dry-run` jen vypíše. `.venv` ani `.git` se nevytvářejí, žádný `git init`. Rok v `LICENSE` = rok spuštění; kontrola upozorní, když se liší od roku v nadpisu `CHANGELOG`.

### C. Pracovní soubory v kořeni

* Zůstanou `create_files.py` a `create_files_batch.txt` v kořeni (s podtržítkem, na řádku v `.gitignore`)? Pak se pravidlo „v kořeni při uploadu nic jiného“ (kap. 1 a 6) změní na „v gitu nic jiného“.
* Přesná jména a výchozí `BATCH_FILE` v šabloně (dnes `batch.txt`).
* `__DOC__/_tools`: vzniká hned při založení?

**Rozhodnuto ✅:** `_create_files.py` a `_create_files_batch.txt` leží v kořeni, v `.gitignore` je vzor `/_create_files*`, výchozí `BATCH_FILE` v šabloně je `_create_files_batch.txt`. Pravidlo „v kořeni nic jiného“ (kap. 1 a 6 `STRUCTURE`) se mění na „v gitu nic jiného“. Scaffold vytvoří `__DOC__/` i `__DOC__/_tools/`; naplnění nástroji přijde později (v `MANIFEST` se zapíší se stavem `pending`).

### D. Kontrola před uploadem

* Co z „Ready for upload“ (kap. 8) jde strojově a co odškrtává autor (zelené CI, skutečné datum, wheel s `py.typed`)?
* Výstup: seznam nálezů + seznam k odškrtnutí; nic neopravuje.
* Záměrná odchylka: soubor s výjimkami, nebo komentář?
* Rozsah 0.1.0: jen navázání na scaffold (soubory, tokeny, `TODO`, `<…>`), nebo i tabulka kap. 7 (`check_project`)?
* Kontrola kódu v README a odkazů mezi README: teď, nebo až po podnětech z praxe?

**Rozhodnuto ✅:** rozsah 0.1.0: soubory z `MANIFEST`, shoda kopií se šablonou, nezbylé značky (`TODO(simplibs)`, `@@…@@`, `<…>`, `<!--`) a levná shoda faktů (verze, verze Pythonu, rok v `LICENSE` proti `CHANGELOG`). Každá kontrola je jedna funkce vracející seznam nálezů se stabilním ID (jméno kontroly + cesta). Žádný mechanismus výjimek. Výstup: nálezy + pevný seznam ručních bodů z kap. 8; návratový kód podle nálezů. Kontrola kódu v README a odkazů mezi README se odkládá.

### E. Pomocníci

* Které nástroje (`unpack`, `patch`, `zip`, `export`) a v jaké podobě? Doporučení: jeden zdroj, z něj vygenerovaný samostatný soubor (Handout 6, 3.2, varianta 3).
* Dvě kopie `_create_code_zip.py` (`docs/readme/`, `docs/tests/`): sloučit?

**Rozhodnuto ✅:** pomocníci jsou samostatné skripty (jeden soubor, jen standardní knihovna); potvrdí se u konkrétních nástrojů. V 0.1.0 dva: `_create_files.py` v kořeni a zip skript v `__DOC__/_tools`. `patch` se do nových knihoven nezakládá. Zip skript zabalí složku, ve které leží, nese vlastní seznam vyloučeného (včetně `.git/` a `_create_files*`), `.gitignore` nečte; test v guide hlídá shodu seznamu s `.gitignore.tmpl`. Nahradí dvě staré kopie `_create_code_zip.py`. `export` až po 0.1.0.

### F. Vrstvy a rozsah

* Význam `logic/`, `cli/`, `tools/`; jména příkazů (návrh: `new`, `check`, `unpack`, `patch`, `zip`, `export`); entry point `simplibs-guide = "simplibs.guide.cli:run_cli"`.
* Knihovna bez závislostí, tedy bez `simplibs-exception`: výjimka z pravidla o kartách v guide kódu.
* Kdy testy: tady, nebo ve vlákně testů? Kolik vláken?

**Rozhodnuto ✅:** `src/` obsahuje jen to, co dává smysl: `logic/`, `cli/`, `templates/` (prázdná `tools/` pryč, podoba se upraví podle potřeby). Příkazy `new` a `check`, entry point `simplibs-guide = "simplibs.guide.cli:run_cli"` vrací návratový kód. Knihovna si řeší výjimky sama: `GuideError` a `raise_…` v `_validations/`, stručné a účelové pro `cli`, zprávy vlídné s nápovědou, co dál; do guide kódu 7.6 jedna věta o výjimce pro úroveň 00. Logika, testy i dokumentace se dělají v tomto vlákně, v tomto pořadí, podle kreditu.

---

## 3. Už rozhodnuto dřív (nevracet se)

* `py.typed` má **každá** knihovna, prázdný, vedle `__init__.py` (kap. 4.8); drží ho spolu soubor, `package-data` a klasifikátor `Typing :: Typed`.
* Položky „neuvádět“ (`dist`, `.coverage`, `egg-info`, `.venv`, `.git`…) jsou popsané v kap. 5 `STRUCTURE`; generátor je nevytváří.
* Pět druhů souborů: copy, tokens, fill, empty, made by itself (kap. 3).
* Tokeny jsou uzavřený seznam: `NAME`, `IMPORT`, `UPPER`, `YEAR`, `ABOUT`.

## 4. Neviděno

Kap. 2 a 4.1 až 4.6 `STRUCTURE` jen prolistované; `code/`, `tests/`, `readme/` nečteno; `check_docs.py` a `_create_code_zip.py` nejsou v zipu; `pyproject.toml` a kostra `src/` tohoto repozitáře neviděny.

---

## 5. Návrh rozvržení kódu (🟡, upřesní se při psaní)

```
src/simplibs/guide/
├── __init__.py                 kořen: __all__ a _DESIGN_NOTES   ✅ dávka 09 (9 jmen; i poznámky `logic/` a `templates/`)
├── __main__.py                 python -m simplibs.guide
├── errors/                     GuideError (+ _helpers/build_error_message)            ✅ dávka 03
├── cli/                        run_cli a jeho _helpers (parser, příkazy new a check, výpis)   ✅ dávka 06 (jen `new`; `check` zbývá)
├── logic/
│   ├── names/                  derive_name_tokens (+ _helpers, _validations)           ✅ dávka 03
│   ├── manifest/               čtení MANIFEST.toml, nalezení šablon v balíčku        ✅ dávka 04 (Manifest = TypedDict, pending se vynechá)
│   ├── scaffold/               plán souborů, doplnění tokenů, zápis (přeskočit/--force/--dry-run)   ✅ dávka 05
│   └── check/                  Finding + jedna funkce na jednu kontrolu, seznam ručních bodů   ✅ dávka 07 + skript 24 (příkaz `check`)
└── templates/                  data (MANIFEST.toml, files/, scripts/)
```

Zásady podle guide kódu: jedna věc v souboru, kroky číslované, `_DESIGN_NOTES`, importy s kotvami, vnitřní kód bez validace.
Chyby: `GuideError` s vlastním prostým textem (co se stalo, hodnota, co se čekalo, jak opravit); jména chyb `GUIDE_…_ERROR`.
