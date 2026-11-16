# Handout: změny struktury `simplibs.extractor` (pro úpravu README)

Tento dokument shrnuje rozhodnutí z předchozího vlákna. Cílem dalšího vlákna je upravit README tak, aby je odráželo. Zdrojem pravdy je tento dokument, ne původní zip (`extractor.zip` je stav **před** změnami).

## 1. Zrušení složky `exceptions/`

Složka `src/simplibs/extractor/exceptions/` **zaniká celá**. Každá výjimka (`raise_*_error`) se přesunula do složky `_validations/` vedle svého jediného konzumenta (žádná nebyla sdílená).

Konvence: soukromé složky balíčku jsou `_validations/` (výjimky), `_helpers/` (pomocné funkce) a `_common/` (sdílené mezi fázemi `logic`). Testy zrcadlí strukturu (`tests/.../_validations/`).

Provedeno ve třech dávkách:

- **Dávka 1:** dvanáct výjimek pro `cli`, `logic/report`, `logic/select`, `registry` a `scripts` (a jejich testy).
- **Dávka 2:** `raise_profile_invalid_error` se rozdělilo na tři specifické výjimky v `definitions/_validations/`: `raise_profile_key_part_error`, `raise_profile_output_name_error` a `raise_profile_steps_key_error`. `expand_profile_keys` dostalo dvě v `registry/_validations/`: `raise_missing_system_error` a `raise_no_profile_given_error`. Chování zůstalo stejné (`ParamError`, `error_name`, texty).
- **Dávka 3 (zbylých šest, přesun ručně, inity dávkou):**

| Výjimka | Nové umístění |
| :-- | :-- |
| `raise_profile_exists_error` | `registry/_validations/` |
| `raise_profile_not_found_error` | `registry/_validations/` |
| `raise_source_not_found_error` | `logic/select/_validations/` |
| `raise_step_result_error` | `logic/transform/_validations/` (nová složka) |
| `raise_target_exists_error` | `logic/write/_validations/` (nová složka) |
| `raise_target_is_dir_error` | `logic/write/_validations/` (nová složka) |

Smazáno bez náhrady: `raise_config_error` a `raise_profile_invalid_error` (nikdo je nepoužíval).

**K ověření a přenesení:** `exceptions/__init__.py` měl v `_DESIGN_NOTES` poznámku o tom, proč knihovna nemá vlastní třídy výjimek. Po zrušení složky se ztrácí a patří do README nebo do `_DESIGN_NOTES` v kořenovém `__init__.py`.

## 2. Pořadí vrstev

Řetězec v `_DESIGN_NOTES` kořenového `__init__.py` (řádek 75) se zkracuje, `exceptions` z něj mizí:

`annotations <- constants <- definitions <- registry <- logic <- plugins <- scripts <- cli`

Každá vrstva se dívá jen doleva.

## 3. `constants/` zůstává beze změny

Zvažovalo se rozdělení konstant k jejich konzumentům (`_constants/`). Rozhodnuto, že **všech devět konstant zůstává v kořenové `constants/`** (třetí soukromá složka by přidala vizuální šum). Veřejně z kořene se exportují jen `DEFAULT_PROFILE_KEY` a `GENERATED_MARKER`; ostatní jsou interní.

## 4. Restrukturalizace `logic/`

Složka `logic/run/` **zaniká**. Její obsah je v kořeni `logic/`:

- `logic/extract.py`, `logic/extract_many.py` a `logic/failure_result.py` (dřív `logic/run/`).
- `logic/_helpers/` (dřív `logic/run/_helpers/`): `RunLog`, `build_title`, `process_source`.
- `logic/_common/` **zůstává** s `describe_failure`. Spojení s `_helpers` nejde: fáze `read` importuje `describe_failure` a `process_source` zase `read`, vznikl by kruhový import.
- Fáze (`select`, `read`, `transform`, `render`, `write`, `report`) se mezi sebou neimportují.

Výsledek:

```
logic/
  _common/        describe_failure
  _helpers/       RunLog, build_title, process_source
  read/ render/ report/ select/ transform/ write/
  __init__.py
  extract.py  extract_many.py  failure_result.py
```

Relativní importy v přesunutých souborech ztratily jednu tečku. Importy zvenku (`scripts`, `cli`, `plugins`, kořen) se nezměnily, protože používají `..logic`.

## 5. `__all__` v `logic/__init__.py`

`logic/__init__.py` má nově `__all__` (16 položek). Deklaruje **druhou úroveň veřejného rozhraní**: pro program, který si skládá vlastní pipeline z fází. Kořenový `simplibs.extractor` zůstává první, kratší úrovní se stejným obsahem jako dřív. Ostatní složky mají dál poznámku „plain imports, no `__all__`".

`__all__` v `logic`: `resolve_config`, `select_sources`, `is_generated_file`, `read_source`, `apply_steps`, `steps_for`, `RenderContext`, `build_tree`, `render_markdown`, `render_plain`, `write_output`, `estimate_tokens`, `format_summary`, `extract`, `extract_many`, `failure_result`.

Otevřené drobnosti: `resolve_profile` není v seznamu (`scripts` ho importuje přes `..logic.select`); `build_tree` může jednou přibýt do kořene, pokud ji bude chtít autor vlastního rendereru.

## 6. Co se nezměnilo

- Veřejné rozhraní kořene (`extract`, `extract_many`, `extract_here`, `generate_local_script`, funkce `registry`, `load_plugins`, datové objekty, `RenderContext`, `estimate_tokens`, `format_summary`, anotace, `DEFAULT_PROFILE_KEY`, `GENERATED_MARKER`).
- `plugins/` zůstává samostatná vrstva za `logic` (s `registry` ho v kódu nic nespojuje, jen za běhu volá `register_*`). `load_plugins` importuje `describe_failure` z `logic._common`.
- `scripts/`, `cli/`, `registry/`, `definitions/`, `annotations/` mimo `_validations` a importy výše beze změn. Žádný `tools/` nevznikl.

## 7. Co zkontrolovat v README

- Zmínky o složce `exceptions/` a o výjimkách jako o sdílené části.
- Strom složek: chybí `exceptions/` a `logic/run/`, přibyly `_validations/` a `logic/_helpers/`.
- Pořadí vrstev (viz bod 2).
- Popis `logic` (fáze, kořenové `extract`, `extract_many`, `failure_result`) a dvou úrovní veřejného rozhraní.
- Popis `constants` (devět konstant, dvě veřejné).
- Konvence soukromých složek `_validations`, `_helpers`, `_common` a struktury testů.
- Příklady importů: `from simplibs.extractor.logic import ...` je teď deklarovaný povrch.
