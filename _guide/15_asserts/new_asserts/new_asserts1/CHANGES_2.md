# new_asserts, dávka 2: rules, regex, serialize (zpráva o změnách)

Navazuje na `CHANGES.md` z dávky 1 (tam jsou sekce A–E; číslování D pokračuje). Cesty `new_asserts/<knihovna>/testing/...`
vycházejí z relativních importů v kódu (`assert_pattern`: `..compiler`, `..flags`; `assert_round_trip`: `..logic`, `..annotations`;
rules: `assert_rule_contract` v `testing/`, čepele v `testing/asserts/`), ověřte je prosím při kopírování.
Ověření stejné jako v dávce 1: spuštěno proti maketám pytestu a knihoven, ne proti skutečným knihovnám.

## A. Chyby a mezery (opraveno)

| # | Knihovna | Soubor | Změna | README |
|---|---|---|---|---|
| A10 | rules | `asserts/assert_rule_build_exception.py` | Tři kontroly `expected` / `problem` / `how_to_fix` byly holé `assert`, které v nainstalovaném balíčku selžou s prázdnou zprávou (pytest přepisuje jen testy). Mají zprávu s názvem pole a skutečnou hodnotou. | volitelně |
| A11 | rules | `asserts/assert_rule_validate.py` | Stejné: obě pomocné funkce `check_valid` a `check_return_bool_false` měly holé `assert`. Zprávy říkají hodnotu a režim (`return_value`, `return_bool`). | volitelně |
| A12 ⚠ | rules | `assert_rule_contract.py` | `invalid_init_params` spolu s `deep_check=False` se tiše přeskočilo (sweep `ParamError` běží jen s `deep_check=True`); stejná třída chyby, kterou kontrola „bez `rule_factory`“ už hlídala. Teď `AssertionError`, shodně s tou kontrolou a s jejím testem. Přibyla věta `Raises:` do docstringu. Výraz pro `prefix` zjednodušen (chování beze změny). | ano, jedna věta |
| A13 ⚠ | serialize | `assert_round_trip.py` | Subtesty neměly `verbose` ani `intro` a názvy byly pro každé volání stejné: dvě volání v jednom testu (příklad z docstringu) dala dvojice nerozlišitelných řádků a z reportu nešlo poznat, která hodnota selhala. Teď jde přes `maybe_subtest`, má `verbose=True` a `intro=""`, názvy začínají `[anotace]` (`[Config]`, `[list[Point]]`) a `subtests` smí být `None` při `verbose=False`. Výchozí chování zůstává stejné, mění se jen texty názvů. V design notes přibyla poznámka, že `json.dumps` prochází i tuple a celočíselné klíče. | ano |
| A14 | regex | `assert_pattern.py` | Jen design notes: tvrzení, že helper „nepřidává závislost na test frameworku“, neplatilo doslova, protože `maybe_subtest` pochází z `simplibs.exception.testing`, jehož balíček importuje `pytest`. Přepsáno přesně, vč. pravidla, že runtime balíček `simplibs-regex` nesmí importovat `simplibs.regex.testing`. Kód beze změny. | ne |

## B. Zkontrolováno bez změny

rules: `asserts/assert_rule_is_valid.py`, `asserts/assert_rule_slots.py`, `asserts/assert_rule_describe.py`, `asserts/assert_rule_param_error.py`.
regex: `assert_pattern.py` (kód).

## C. Test k doplnění do testů nástroje (rules)

K A12 patří nový test vedle `test_assert_rule_contract_fails_on_init_params_without_factory`:

```python
def test_assert_rule_contract_fails_on_init_params_with_deep_check_false(subtests):
    """Verify the ParamError sweep is never silently skipped by deep_check=False."""
    with pytest.raises(AssertionError, match="deep_check=False"):
        assert_rule_contract(
            subtests,
            rule=DummyValidRule(limit=10),
            valid_values=[1],
            invalid_values=[11],
            rule_factory=DummyValidRule,
            invalid_init_params=[((-5,), {})],
            deep_check=False,
            verbose=False,
        )
```

Testy nástrojů pro nové kontroly z dávky 1 (actions: `ValueError` u `assert_action`, `assert_action_alias`; validate: `assert_validate_wrapper`)
ani pro `verbose` / `intro` u `assert_round_trip` v dávkách nejsou; napíšu je, pokud o ně stojíte.

## D. Zjištěno, nezměněno (pokračování z dávky 1)

| # | Co | Možnosti |
|---|---|---|
| D2 (doplněno) | Chyba samotného testu je `ValueError` u actions, `AssertionError` u rules a profilů, `TypeError` u `assert_pattern` (tam jde o špatný *typ* argumentu, takže je to oprávněné). | doporučuji pravidlo: špatný typ argumentu = `TypeError`, špatná kombinace argumentů = jedna zvolená výjimka pro celý ekosystém |
| D3 (doplněno) | `intro` u rules, profilů, `assert_pattern` a `assert_round_trip` název prefixu **nahrazuje**; u actions a validate se **předřadí** před `[Název]`. Styl názvů subtestů: `test_...` (exception, rules, actions), věty s velkým písmenem (`assert_pattern`: „Pattern String Check“), celé věty (`assert_round_trip`). | sjednotit při příští větší revizi; nic z toho není chyba |

## E. Zbývá

`simplibs-object`: celý `testing/` (kód nástrojů). Ten nemohu auditovat, dokud nepřijde.
