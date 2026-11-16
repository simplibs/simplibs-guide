Než to popíšu, ověřím si v kódu, kde přesně co máme zkopírované a co už v `simplibs-text` je.

## O co jde

Pomocné funkce pro práci s rozsahy znaků (`Span`) mám dnes zkopírované v několika doplňcích extraktoru. Patří do `simplibs-text`, kde už je `Span` i `remove_spans`.

**Co přesně přesouváme** (podle kódu, který mám):

- **`remove_with_gaps`**: vystřihne rozsahy a tam, kde je to označeno, nechá jednu mezeru (`0/**/auto` → `0 auto`). Kopie je v JS doplňku a v `css`. V `html` ji nepotřebujeme.
- **`replace_spans`**: místo rozsahu dosadí nový text. Dnes je jen v `html` (`apply_to_html_blocks`), ale `simplibs-text` umí jen mazat.

Při procházení kódu jsem našel další dva duplikáty, které bych přidal, protože je to stejný druh práce:

- **`blank_spans`**: nahradí znaky v rozsazích mezerami a zachová všechny pozice. Je v `css` i v `html`.
- **`line_of`**: číslo řádku pro pozici. Je v `css` i v `html`.

**Nepřesouval bych:** `warn_problems` (patří spíš do `simplibs-extractor`, ne do textu) ani třídy `Protected` a `Ranges` (podobné, ale ne stejné) a skenery. Zbytek jsou věci specifické pro jazyk.

## Jak to provedeme

Tři kroky, jeden po druhém:

- **Krok 1, `simplibs-text` (kód):**
  - Mezery přidám jako volbu `gaps` u `remove_spans` (a tím i u akce `RemoveSpans`), protože je to týž řez s jednou vlastností navíc. Mezera musí být jedním z rozsahů, jinak `ParamError`.
  - Přibude `replace_spans` a `blank_spans` (obojí i jako akce) a `line_of`.
  - Změny už odevzdaných souborů pošlu celé pod stejnou značkou a vždy je oznámím.
- **Krok 2, `simplibs-text` (testy, dokumentace, vydání):** nové testy, README ve formě „najdi / nahraď“, changelog a nová verze.
- **Krok 3, doplňky:** smažeš pomocné soubory, u souborů, které je používaly, změním import a zvýším minimální verzi `simplibs-text`.

## Co si žádá úpravu

Pouze tyto čtyři knihovny:

| Knihovna | Smazat | Upravit | Poznámka |
|---|---|---|---|
| **`simplibs-text`** | – | `remove_spans`, `RemoveSpans`, README, changelog | domov přesunu |
| **`simplibs-extractor-javascript`** | `remove_with_gaps.py` | `strip_js_comments.py`, `_helpers/__init__.py` | už je vydaná, bude potřeba záplatové vydání. Pokud máš testy na `remove_with_gaps`, přesunou se do textu. |
| **`simplibs-extractor-css`** | `remove_with_gaps.py`, `blank_spans.py`, `line_of.py` | `strip_css_comments.py`, `find_import_spans.py`, `build_outline.py`, `scan_css.py`, `_helpers/__init__.py` | zatím nevydaná |
| **`simplibs-extractor-html`** | `replace_spans.py`, `blank_spans.py`, `line_of.py` | `apply_to_html_blocks.py`, `scan_html.py`, `scan_templates.py`, `_helpers/__init__.py` | zatím nevydaná |

Další knihovny na tom nezávisejí: `simplibs-extractor` ani doplněk pro Python tyto kopie nemají. Dívám se na verze, které jsem viděl v zipech, takže pokud jsi mezitím něco změnil, řekni.

## Pořadí a jedno rozhodnutí

Navrhuji udělat to **před vlákny testů** pro `css` a `html`: jinak bychom psali testy pro pomocné funkce, které za chvíli zmizí. A protože `css` a `html` nejsou vydané, nikdy nevyjdou s duplikáty.

Jedno rozhodnutí je na tobě: **mám přidat i `blank_spans` a `line_of`, nebo zůstat jen u `remove_with_gaps` a `replace_spans`?** Moje doporučení je přidat je, protože jsou to malé funkce, které už jednou kopírujeme, a smazaly by se tím další čtyři soubory z doplňků.

Až odpovíš, začnu krokem 1. Do nového vlákna bych potřeboval aktuální zip `simplibs-text` (kód i README) a tento přehled.