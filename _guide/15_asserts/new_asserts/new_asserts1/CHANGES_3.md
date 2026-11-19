# new_asserts, dávka 3: simplibs-object (zpráva o změnách)

Navazuje na dávky 1 a 2 (číslování A a D pokračuje). Cesty `new_asserts/simplibs-object/testing/...` odpovídají složce
`testing/` ze `testing.zip` (struktura beze změny). Přečteno všech 31 souborů; ověření stejné jako dřív: spuštěno proti
maketě pytestu a frameworku (`SimpleConstant`, `SimpleObject`), ne proti skutečné knihovně. Původní chyby A15, A16 a B jsem
reprodukoval na nezměněných souborech.

## A. Chyby a mezery (opraveno)

| # | Soubor | Změna | README |
|---|---|---|---|
| A15 | `asserts/base/assert_user_instance_creation.py` | Když konstruktor selhal a `verbose=True`, subtest chybu zaznamenal a funkce spadla na `UnboundLocalError` při `return instance` (sourozenec `assert_instance_creation` si proměnnou inicializoval, tenhle ne). Teď `instance = None` před blokem, vrací `None`. Chybějící zpráva u `assert instance is not None`. | ano (návrat `None`) |
| A16 | `assert_simple_object.py` | Po selhání vytvoření instance pokračoval s `None` a skončil `AttributeError` v dalších fázích (`assert_simple_mixin` takový guard má). Přidán `if instance is None: return None`. | ano (návrat `None`) |
| A17 | `asserts/base/assert_value_change.py` | `InnerValue.as_instance_tuple` vrací při neřešitelné cestě holé `UNSET`, ne dvojici. Kód ho nejdřív rozbalil (`target, candidate = ...`) a až potom porovnal s `UNSET`, takže špatná cesta skončila chybou rozbalení místo hlášky „could not be resolved“. Teď se porovnává před rozbalením. **Nemohu ověřit na skutečném `UnsetType`:** pokud je iterovatelný, původní kód fungoval náhodou; oprava platí v obou případech. | ne |
| A18 | `asserts/base/assert_class_inheritance.py` | Holé `assert issubclass(...)` bez zprávy (selhání s prázdným textem) a `TypeError` při předání ne-třídy. Zprávy + kontrola `isinstance(..., type)`. V design notes „derive directly“ opraveno na „directly or indirectly“ (kontrola je `issubclass`). | ne |
| A19 | `asserts/base/assert_instance_creation.py` | Šest holých `assert` (slot, property, metoda, atribut třídy, metoda třídy, vytvoření) bez zpráv. Mají zprávy se skutečnou hodnotou. | ne |
| A20 | `asserts/reactivity/assert_reactivity_downward.py` | `zip(inners, expected_values)` se zastaví na kratší straně, takže `decompose_value` vracející méně (nebo více) hodnot nechalo zbylé vnitřní uzly nezkontrolované a test zelený. Nejdřív se porovnají délky. (Z čtení kódu; pro skutečné třídy neověřeno.) | ano, jedna věta |
| A21 ⚠ | `asserts/mutability/assert_immutable_behavior.py` | `except Exception: pass` bere jakoukoli výjimku jako „odmítnuto“, takže neplatná nebo nezměněná `new_value` prošla, aniž by cokoli dokázala o neměnnosti (ověřeno: neplatná hodnota dřív prošla bez jediného selhání). Nový podtest `new_value_is_acceptable`: hodnota musí být platná (`validate`) a odlišná od aktuální, jako to dělá `assert_value_change` u měnitelného případu. Chybějící zpráva u `assert instance is not None`. | ano |
| A22 | `asserts/mutability/assert_mutable_behavior.py` | Jen zpráva u `assert instance is not None`. | ne |
| A23 | `containers/TestMixin.py` | Design notes tvrdily, že `TestMixin` používají `assert_validate_method`, `assert_calculate_value_method` a `assert_decompose_value_method`; ty ho neimportují ani nepoužívají. Opraveno. | ne |

## B. Zpřísnění (mění jen počet podtestů, ne výsledek)

| # | Soubor | Změna |
|---|---|---|
| B7 ⚠ | `assert_simple_object.py` | Kaskáda `verbose_value_change` počítala `a or b`, takže jakmile byla jednou `True`, zůstala `True` pro všechny další fáze (opak toho, co říká design note: „vyhnout se zahlcení reportu“). Změněno na `a and b`: krok změny hodnoty se podrobně ukáže jen v první fázi, která ho spouští, a v dalších se sloučí do podtestu fáze. Výsledek testu (prošel/neprošel) se nemění, jen počet řádků reportu. Pokud jste „vždy podrobně“ mysleli záměrně, vraťte `or` a napište mi to. Design note upravena. |

## C. Zkontrolováno bez změny

`assert_simple_mixin.py`, `bulk_test.py`, `__init__.py`, `asserts/methods/*` (3 soubory), `asserts/mixins/*` (4 soubory),
`asserts/reactivity/assert_reactivity_upward.py`, `containers/InnerValue.py`, `MixinCase.py`, `ObjectCase.py`, `_validations/*`.

## D. Zjištěno, nezměněno (pokračování)

| # | Co | Možnosti |
|---|---|---|
| D7 | `test_immutability` (a `ObjectCase.test_immutability`) je typovaný `Any \| InnerValue`, ale `assert_immutable_behavior` `InnerValue` nikdy nerozbalí a přiřadí ho doslova jako hodnotu. | zúžit typ a dokumentaci na `Any`, nebo dopsat rozbalení cesty |
| D8 | `assert_validate_method` předpokládá, že `None` nikdy není platná hodnota (`validate_none_*`). Třída, jejíž hodnota smí být `None`, tím selže vždy. | nechat (omezení dokumentovat), nebo přidat přepínač |
| D9 | Nepodporovaná položka v `bulk_test` vyhodí `AssertionError` mimo podtest a ukončí celý běh (design note to označuje za záměr); `exceptions_bulk_test` totéž hlásí podtestem a pokračuje. | sjednotit na podtest, nebo nechat |
| D10 | `assert_value_change` vrací `None` při selhání, ale `None` je i možná platná hodnota; proto `assert_reactivity_upward` po selhání změny ohlásí druhé, zavádějící selhání („upward reactivity is broken“). | při selhání vracet `UNSET` (změna API) |
| D11 | Jména: `simplibs.object.testing.assert_class_inheritance` × `simplibs.exception.testing.assert_class_inheritance` (jiný význam; společný import tiše přepíše jeden druhým). Modul `assert_simple_object` a funkce stejného jména: `import simplibs.object.testing.assert_simple_object as x` vrátí funkci, ne modul. | přejmenovat jeden z nich při příští revizi, nebo jen zdokumentovat |
| D3 (doplněno) | `intro` se zde lepí přímo před `subintro` (`{intro}{subintro}...`); `bulk_test` ho skládá jako `object_Název::`. Čtvrtá varianta vedle ostatních. | sjednotit při příští větší revizi |
| D2 (doplněno) | Selhání se hlásí přes `pytest.fail` (`Failed`), v `bulk_test` přes `AssertionError`. | viz D2 v dávce 2 |
| kosmetika | `assert_mixins_slots_values`: `return` za `pytest.fail` je nedosažitelný; `assert_simple_mixin` a `assert_mixin_instance_creation` mají v těle parametrů zbytečné re-anotace. | beze změny |

## E. Testy nástroje, které chybí (nástrojové testy nepokrývaly žádnou z opravených cest)

Chybí testy pro: selhání konstruktoru (`assert_user_instance_creation`, `assert_simple_object`), neřešitelnou cestu `InnerValue`,
neplatnou a nezměněnou hodnotu u `assert_immutable_behavior`, nesoulad délky `decompose_value`, a hodnoty `verbose_value_change`
v kaskádě. Napíšu je, pokud o ně stojíte.
