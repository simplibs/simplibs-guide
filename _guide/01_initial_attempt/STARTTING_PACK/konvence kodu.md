**Konvence kódu, které budu dodržovat**
- **Číslované komentáře:** tělo funkcí se dělí na kroky `# 1.`, `# 2.1`, `# 4.2` a každý krok říká, co se děje, ne jak.
- **Importy:** nejdřív externí knihovny, pak `# Outers` (nadřazené balíčky) a `# Inners` (sourozenci ve složce).
- **`_DESIGN_NOTES`:** každý soubor je zakončen blokem s Purpose, rozhodnutími a důvody. Zapisuje se v něm i to, co se změnilo oproti staré verzi.
- **Jedna věc na soubor:** soubor se jmenuje podle toho, co dělá, a platí to i pro konstanty a pro `raise_*` helpery.
- **`_validations/`:** každý chybový stav má vlastní `raise_*() -> NoReturn`. Vyhodí kartu s `error_name`, `label`, `value`, `problem`, `expected`, `how_to_fix` a `exception=<stdlib typ>`.
- **`_helpers/`:** privátní pomocníci na úrovni své domény.
- **`_validate_call=False`:** bypass pro pravidla, která už typ vstupu zkontrolovala.
- **Pravidla:** `Rule` s `__slots__`, tři sekce (Rule, Description, Exception), `describe()` jako krátká jmenná fráze a výjimka přes `build_path_rule_exception`. Konstruktor hlídá parametry přes `ParamError`.
- **Akce:** tenký `create_action(fn, main_param=..., class_name=...)` plus jednovětý docstring.
- **Konstanty:** `Final[frozenset]` s docstringem pod definicí.
- **Root `__init__`:** exportuje jen funkce a typy. `rules` a `actions` jsou doménové a importují se přes svou složku.
- **Testy:** zrcadlí strukturu kódu 1:1.

**Princip, který se mi líbí**
`is_path_readable` skutečně soubor otevře místo `os.access`, `can_create_inside` skutečně vytvoří dočasný soubor a `normalize_entry_path` rozlišuje "kde je obsah" a "který je to záznam v adresáři". Takové rozlišení bude pro `file` klíčové, protože `delete_file("link")` musí smazat odkaz, ne cíl. Poznámka v `normalize_entry_path`, že ji sdílí `simplibs-file`, ukazuje, že na to už myslíš.


