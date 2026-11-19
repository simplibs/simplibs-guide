# new_asserts: audit assert funkcí (zpráva o změnách)

Cesty v dávce: `new_asserts/<knihovna>/testing/...`. Cesta za `testing/` odpovídá složce `testing/` v balíčku knihovny
(u `simplibs-exception` přesně podle zipu, u actions a validate podle importů v kódu, ověřte prosím při kopírování).
Soubory jsou celé a nahrazují původní. README u nich nejsou součástí dávky.

Ověření: každý přepsaný soubor jsem spustil proti maketě pytestu a knihoven (ne proti skutečným knihovnám). Tři hlavní chyby
jsem nejdřív reprodukoval na původních souborech (viz sekce A). Před distribucí spusťte testy každé knihovny, hlavně kvůli
změnám označeným ⚠ (nové kontroly, které mohou odhalit dosud skryté chyby v testech).

## A. Skutečné chyby (opraveno)

| # | Knihovna | Soubor | Chyba a oprava | README |
|---|---|---|---|---|
| A1 | exception | `asserts/functions/assert_function_raises.py` | Když funkce nevyhodila nic a `verbose=True`, subtest selhání spolkl a další řádek `exc_info.value` spadl nesrozumitelným `AssertionError`. Teď `pytest.fail` s jasnou zprávou a zavolanými argumenty. Opraven i rozbitý text v design notes a nadbytečné re-anotace parametru. | ano, krátce (nový Framework Guard) |
| A2 | exception | `bulk_test/exceptions_bulk_test.py` | Položka `(ExcClass, func)` bez parametrů předávala `invalid_params=UNSET`, což `process_params` vždy odmítl. Ukázka v design notes (bod 2) tak nikdy nemohla projít. Teď se předá prázdná n-tice. V ukázce byl `{"strict": True}` (dict je pozičně), opraveno na `Kwargs(strict=True)`. Název funkce se čte přes `getattr` (partial, instance). Dopsáno, že n-ticová položka běží vždy s `deep_check=False`. | ano |
| A3 | actions | `asserts/assert_action_construction.py` | Docstring slibuje `None` = „přeskoč tento index“, ale `None` šlo do `isinstance` (`TypeError`). Teď se mapuje na `UNSET` jako u `assert_action_raises`. | ne |
| A4 | actions | `assert_action_alias.py` | `alias.__name__` shodilo alias bez `__name__` (instance, partial); kontroly obešly `maybe_subtest` (jiné chování při `verbose=False`); smoke test s jen jedním z páru `sample_action`/`expected_output` se tiše přeskočil; async `sample_action` neuměl. Přepsáno, viz B. | ano |
| A5 | exception | `asserts/fields/assert_exception_fields.py` | Lokální proměnná `expected` v bloku `skip_locations` zastiňovala parametr `expected` (křehké, dnes bez dopadu). Přejmenováno na `expected_prefix`. Docstring měl odsazení o úroveň navíc. | ne |
| A6 | exception | `asserts/classes/assert_class_inheritance.py` | Při předání instance místo třídy vyhodilo `issubclass` `TypeError`. Teď selže kontrola se zprávou. | ne |
| A7 | exception | `asserts/classes/assert_class_constructor.py` | Nepoužitý `import pytest`; docstring mluvil o „supplied constructor arguments“, ale hodnoty si funkce volí sama. | ne |
| A8 | exception | `asserts/classes/assert_class_interface.py` | V design notes česky `serializátor`. | ne |
| A9 | exception | `bulk_test/FuncCase.py` | Design notes odkazují na neexistující `generate_bulk_tests` (má být `exceptions_bulk_test`). | ne |

## B. Zpřísnění a sjednocení (chování se mění)

| # | Knihovna | Soubor | Změna | README |
|---|---|---|---|---|
| B1 ⚠ | exception | `compare_strings.py`, `compare_values.py`, `assert_exception_fields.py`, `assert_function_callable.py`, `assert_class_inheritance.py`, `assert_class_interface.py` | Holé `assert` v balíčku pytest nepřepisuje (přepisuje jen testy a conftesty), takže selhaly s prázdnou zprávou. Všechny mají zprávu s názvem pole, očekávanou a skutečnou hodnotou. Do privátních `compare_strings` a `compare_values` přibyl volitelný `field=` (zpětně kompatibilní). | volitelně (formát hlášek) |
| B2 ⚠ | actions | `assert_action.py` | Nový `ValueError` při chybě testu, která se dosud tiše přeskakovala: `invalid_init_params` bez `action_class`; `expected_input_type`, `expected_output_type` nebo `invalid_init_params` spolu s `deep_check=False`; `expected_outputs` bez `valid_values`. Může odhalit testy, které byly zelené z nesprávného důvodu. | ano |
| B3 ⚠ | actions | `assert_action_alias.py` | Pojmenování subtestů: `{intro}[alias] test_alias_is_canonical` a `... test_smoke_run` (dřív `Identity Check: ...`). Prefix jako u `assert_action`. `ValueError`, pokud je zadán jen jeden z páru `sample_action`/`expected_output`. Async `sample_action` se spustí přes `acall`. | ano |
| B4 | actions | `asserts/assert_action_output.py`, `asserts/assert_action_raises.py` | Jen design notes: async běží přes `asyncio.run`, nejde z testu, který už běží v event loopu. | ano, jedna věta |
| B5 ⚠ | validate | `assert_validate_wrapper.py` | Přepsáno. Nový `intro`; nový subtest `signature_no_extra_params` (README slibovalo drift „i opačně“, kód kontroloval jen jednu stranu; hodnota a řídicí parametry se nepočítají); neplatná hodnota musí vyhodit `expected_exception_type` (výchozí `ValidationError`) místo libovolné výjimky. Starší názvy subtestů zachovány. Přibyly `_DESIGN_NOTES`, které soubor neměl. | ano |
| B6 | validate | `assert_type_contract.py` | Nový volitelný `expected_description`, který se předá do `assert_rule_contract` (popis typu šel dřív jen zkontrolovat, ne přibít). | ano |

## C. Zkontrolováno bez změny

- exception: `assert_exception_class.py`, `assert_exception_function.py`, `asserts/classes/assert_class_defaults.py`, `asserts/functions/assert_function_valid_input.py`, `asserts/functions/_utils/process_params.py`, `tools/Kwargs.py`, `tools/maybe_subtest.py`, `tools/_validations/*`, `bulk_test/_utils/*`, všechny `__init__.py`
- actions: `asserts/assert_action_io_types.py`
- validate: `assert_type_validate_call_integration.py`
- extractor: `assert_profile.py`, `assert_profile_identity.py`, `assert_profile_selection.py`, `assert_profile_steps.py`

## D. Zjištěno, nezměněno (čeká na vaše rozhodnutí)

| # | Co | Možnosti |
|---|---|---|
| D1 | `assert_class_defaults` má `exact_match=True`, orchestrátor `assert_exception_class` ho volá s `False`. Přímé volání čepele je přísnější než průchod orchestrátorem. | sjednotit na `False` (změní chování přímých volání), nebo nechat a popsat v README |
| D2 | Chyba samotného testu je `ValueError` u actions, `AssertionError` u profilů (README to tak deklaruje). U rules, objektů, regexu a serialize nevím. | zvolit jedno pravidlo pro celý ekosystém (doporučuji `ValueError`, protože `AssertionError` znamená „testovaná věc selhala“) |
| D3 | Prefix subtestů: exception používá `intro` doslova; actions `{intro}[Name] `; profily `[key] ` nebo `{intro} `; validate `{intro}[name] `. | sjednotit na `{intro}[Name] ` při příští větší revizi |
| D4 | `assert_type_validate_call_integration` kontroluje jen to, že platná hodnota nevyhodí; guide tvrdí „passes untouched“. Návratová hodnota se neporovnává. | změnit text guidu, nebo přidat kontrolu `result == value` s přepínačem pro typy, které hodnotu transformují |
| D5 | Komentáře „Fail-Fast gate“ u `assert_exception_class` a `assert_class_inheritance` platí jen pro `verbose=False`; v `verbose=True` pokračují další kroky i po selhání. | upravit komentáře při dalším doteku |
| D6 | `assert_class_defaults` čte `exc_class.__dict__`, tedy jen pole deklarovaná přímo v těle třídy; zděděné výchozí hodnoty se neporovnávají (záměr, ale README by to mělo říct). | doplnit větu do README |

## E. Co jsem nemohl auditovat (chybí kód)

- `simplibs-rules`: `assert_rule_contract` a 6 čepelí (jsou jen README a testy nástrojů)
- `simplibs-object`: celý `testing/` (jsou jen README a testy nástrojů)
- `simplibs-regex`: `assert_pattern`
- `simplibs-serialize`: `assert_round_trip`
