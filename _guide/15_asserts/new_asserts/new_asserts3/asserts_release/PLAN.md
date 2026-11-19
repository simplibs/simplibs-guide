# Plán vydání assertů (new_asserts) po knihovnách

Stav k 18. 11. 2026. Pořadí podle závislostí: exception → rules → validate → actions → serialize → regex → object.
Žádný krok nepřepisuje repozitář sám od sebe: každý `apply.py` jde spustit s `--dry-run`.

## Jak balíček použít

```
python asserts_release/simplibs-exception/apply.py <cesta k repozitáři simplibs-exception> --dry-run
python asserts_release/simplibs-exception/apply.py <cesta k repozitáři simplibs-exception>
```

Pak v repozitáři spusťte testy knihovny (`pytest`). Skript je idempotentní, druhé spuštění nic nezmění.
Verze a datum jsou konstanty na začátku každého `apply.py` (navržené hodnoty lze změnit).

## Stav

| # | Knihovna | Stav | Potřebuje rozhodnutí? |
|---|---|---|---|
| 1 | exception | **Hotovo, vyzkoušeno na kopii** (`1.1.4 → 1.1.5`) | Ne |
| 2 | rules | **Hotovo, vyzkoušeno na kopii** (`0.5.0 → 0.5.1`) | Ne, ale viz report níže |
| 3 | validate | Čeká na report z `find_assert_usage.py` | Ne |
| 4 | actions | **Brána:** dva testy pinují staré tiché přeskočení | **Ano (R1)** |
| 5 | serialize | **Brána:** devět testů pinuje staré názvy subtestů | **Ano (R2)** |
| 6 | regex | **Hotovo, vyzkoušeno na kopii** (`0.4.0 → 0.4.1`, jen dokumentace) | Ne |
| 7 | object | Čeká na report | Ne |

Co balíčky obsahují: přepsané asserty z `new_asserts`, nové testy nových kontrol, věty do testing README,
položku v `CHANGELOG.md` a zvýšenou verzi.

Nic z toho jsem nemohl pustit proti skutečným knihovnám (v sandboxu není pytest ani balíčky simplibs).
Ověřeno je, že skripty běží, jsou idempotentní, zachovávají konce řádků a že nové soubory se přeloží.
**Nové testy proto neběžely.** První spuštění `pytest` v repozitáři je jejich skutečná zkouška.

## Brána: od tohoto bodu je potřeba vaše rozhodnutí

### Krok A: spusťte skener a pošlete report (nic nerozhoduje, jen se pustí)

```
python find_assert_usage.py G:/!!!PYTHON/simplibs/LIBS --out assert_usage_report.md
```

Report určuje, jestli se u validate, rules a object musí něco upravit mimo balíček. Zejména hledá:
- `assert_rule_contract` s `invalid_init_params` a `deep_check=False` (nově `AssertionError`),
- `assert_validate_wrapper`: parametr navíc na wrapperu proti factory a jiný typ výjimky než `ValidationError`,
- `assert_action_alias` jen s jedním z dvojice `sample_action` / `expected_output`.

### R1: actions, `assert_action` nově vyhazuje `ValueError`

Dvě volání (`test_assert_action.py`, `test_assert_action_skips_construction_check_without_action_class` a
`test_assert_action_construction_check_is_gated_by_deep_check`) záměrně hlídají tiché přeskočení.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Ponechat `ValueError`, oba testy přepsat na `pytest.raises(ValueError)`** | Test, který žádá kontrolu, jež nemůže proběhnout, nezůstane zelený. Shoduje se s rules. | Odvolává dřívější záměr („není chyba“). Může odhalit skryté chyby v testech jiných knihoven (ukáže report). |
| **B. Vrátit staré tiché přeskočení** | Žádné nové selhání. | Test může být zelený, aniž by cokoli ověřil. |

Doporučení: **A**, pokud report nenajde jiné zasažené volání.

### R2: serialize, nové názvy subtestů u `assert_round_trip`

Nový název má prefix `[anotace]`, takže devět testů s přesnými starými názvy nepůjde. Pomáhá to tam, kde jsou
dvě volání v jednom testu (jinak mají stejné názvy a report neřekne, které selhalo).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Nové názvy ponechat, upravit 9 testů** (mechanicky: konstanty se stanou funkcí anotace) | Rozlišitelné názvy, shodné s ostatními nástroji. | Změna názvů v reportech. |
| **B. Prefix jen s `intro`, výchozí názvy beze změny** | Testy beze změny. | Dvě volání bez `intro` se dál nerozliší. |

Doporučení: **A**.

## Po rozhodnutí

1. Podle reportu dokončím balíčky validate a object.
2. U actions a serialize dodám balíček s upravenými testy podle R1 a R2.
3. Zbývající body D1 až D11 z `CHANGES*.md` neblokují vydání. Počkají na další vlákno s dokumentací.
