# Plán vydání assertů (new_asserts) po knihovnách

Stav k 18. 11. 2026. Pořadí podle závislostí: exception → rules → validate → actions → serialize → regex → object.
Rozhodnutí R1 (actions: přísný `ValueError`) a R2 (serialize: názvy s prefixem `[anotace]`) jsou potvrzena,
možnost A u obou. Každý `apply.py` jde spustit s `--dry-run`, je idempotentní a zachovává konce řádků souboru.

## Jak balíček použít

```
python asserts_release/simplibs-validate/apply.py <cesta k repozitáři simplibs-validate> --dry-run
python asserts_release/simplibs-validate/apply.py <cesta k repozitáři simplibs-validate>
cd <repozitář> ; python -m pytest -q
```

Verze a datum jsou konstanty na začátku každého `apply.py`. Pravidlo, podle kterého jsem verze navrhl:
zpřísnění testovacího nástroje je patch (runtime API se nemění). Chcete-li minor, změňte `NEW_VERSION`.

## Stav

| # | Knihovna | Verze | Stav |
|---|---|---|---|
| 1 | exception | 1.1.4 → 1.1.5 | **Aplikováno, testy prošly** |
| 2 | rules | 0.5.0 → 0.5.1 | **Aplikováno, testy prošly** |
| 3 | regex | 0.4.0 → 0.4.1 | **Aplikováno, testy prošly** |
| 4 | validate | 0.4.1 → 0.4.2 | Balíček hotov, čeká na spuštění |
| 5 | actions | 0.2.2 → 0.2.3 | Balíček hotov, čeká na spuštění |
| 6 | serialize | 0.1.0 → 0.1.1 | Balíček hotov, čeká na spuštění |
| 7 | object | 0.1.1 → 0.1.2 | Balíček hotov, čeká na spuštění |

Datum v changelogu: knihovny 1 až 3 mají 2026-11-17 (už aplikováno), knihovny 4 až 7 mají 2026-11-18.

## Co spustit a na co si dát pozor

Nové testy v balíčcích jsem psal bez možnosti je spustit (v sandboxu není pytest ani balíčky simplibs). Pokud nějaký
spadne, může být chyba v testu, ne v kódu. Pošlete mi text selhání, nové asserty mají hlášky, které řeknou, co je špatně.

| # | Po aplikaci spusťte | Co je tam nejrizikovější |
|---|---|---|
| 4 validate | `pytest` ve validate | 8 testů v `tests/validators/` (`validate_bool`, `container`, `float`, `int`, `mapping`, `number`, `string`, `type`): nová kontrola parametru navíc na wrapperu a přesný typ výjimky `ValidationError`. |
| 5 actions | `pytest` v actions | Přepsané 2 testy v `test_assert_action.py` a nový `test_guards_against_silent_skips.py`. |
| 6 serialize | `pytest` v serialize | Devět upravených testů v `test_assert_round_trip.py` a nový `test_assert_round_trip_naming.py`. |
| 7 object | `pytest` v object, potom i v **simplibs-logger** | 5 testů v logger `tests/definitions/` volá `assert_simple_object` s `test_immutability`. Hodnota musí být platná a odlišná od aktuální. |

Po vydání actions doporučuji jednorázově pustit `pytest` v knihovnách, které volají `assert_action` (path, file, text,
serialize, extractory). Skener je označil jako bezpečné (žádné riziko), ale běh je jediný důkaz.

## Co z auditu zůstává na další vlákno

Body D1 až D11 z `CHANGES*.md` neblokují vydání a patří k dokumentaci. Stejně tak případná zjištění z běhu testů výše.
