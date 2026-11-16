Plán je rozdělen do tří částí podle toho, jak jsi o to žádal, a na konci je tabulka toho, do čeho bych nešel. Zítra se na to můžeš podívat a rozhodnout.

## 1. Rozbalovač

### Má to cenu?

Myslím, že ano, ale hlavně kvůli jednomu formátu. Ten tvůj, s `# >>> cesta`, je dnes nejsilnější argument: už ho používáš ve všech knihovnách a skript, který ho rozebírá, máš zkopírovaný v každém kořeni. Knihovní funkce by to nahradila jednou, a bezpečněji.

**Pro:**
- Symetrie: formát má renderer a parser a lze ho testovat obousměrně (zapsat, přečíst, porovnat).
- Uzavírá workflow „model vrátí sadu souborů, já je vytvořím“.
- Znovu se využije mechanismus zápisu, který extractor má (politiky `overwrite`, `unique`, `backup`, `error`, dry run, atomický zápis).

**Proti a rizika:**
- **Je to ztrátové.** Kroky mažou komentáře a importy a konce řádků se sjednotí. „Obnovit původní projekt“ by byl falešný slib, správný název je spíš „vytvořit soubory z výstupu“.
- **Bezpečnost.** Je třeba odmítat absolutní cesty a `..`, symlinky, názvy vyhrazené ve Windows a kolize bez ohledu na velikost písmen. Výchozí politika by měla být `error`, tedy nic nepřepisovat.
- **Markdown je křehký.** Jde spolehlivě číst jen výstup extractoru. Člověkem nebo modelem upravený Markdown je nejistý. Formát `plain` je podobný.
- **Kolize značek.** Soubor, který sám obsahuje řádek `# >>> něco`, by formát `batch` zmátl. Renderer by kolizi měl poznat a selhat, případně použít delší značku.

### Jak to uchopit

1. **Rozhodnout význam a názvy.** Rozbalovač vrací seznam `Entry`, což je typ, který už extractor má. Název `unpack` jako „vytvoří soubory“.
2. **Formát `batch`.** Renderer i parser se značkou ze tvého skriptu, s kontrolou kolize. Je to první zaručeně obousměrný formát.
3. **Bezpečný zápis.** Kontrola cest, politika přepsání (znovu `OverwritePolicy`), dry run a výsledek ve stylu `ExtractionResult`.
4. **Parsery pro `markdown` a `plain`** jako druhá, nezaručená iterace. Markdown se čte podle délky fence, takže uvnitř kódu nehrozí zmatení.
5. **Registr parserů** vedle registru rendererů (`register_parser`) a podpříkaz `simplibs-extractor unpack`.
6. **Testy:** kolečko zápis→čtení, nepřátelské vstupy, dokumentace a changelog jako `0.3.0`.

Doporučení: začít krokem 1 až 3 (rozbalovač pro `batch`) a ostatní formáty nechat na později.

## 2. Knihovna `web`

### Tři varianty

| Varianta | Výhody | Nevýhody |
|---|---|---|
| **A) Jedna `web`** (HTML a CSS jako složky uvnitř) | Jeden balíček, jeden systém profilů, vnitřní skládání se JS krokem | Kdo chce jen CSS, dostane i JS závislost |
| **B) Zvlášť `html`, `css`, bez `web`** | Každá je malá a čistá | Projekt s `.tsx`, `.css` i `.html` nejde vytáhnout jedním profilem |
| **C) `html`, `css` a `web` nad nimi** | Nejčistší rozdělení, jednotlivé části použitelné samostatně | Tři balíčky k údržbě a vydávání a `web` je skoro jen tenká vrstva profilů |

### Co z toho plyne

Tvoje úvaha o řetězení akcí je správná, ale ukazuje na jeden detail. `>>` skládá kroky nad *celým textem souboru*. U HTML ale potřebuješ použít JS krok jen na obsah `<script>` a CSS krok jen na `<style>`. K tomu je potřeba akce, která bere jiné akce jako parametry: něco jako `ApplyToBlocks(script=…, style=…)`. Je to vzor jako `sequence`, jen pro podúseky textu. A stejný krok pak otevře Vue, Svelte a Astro (`<template>`, `<script>`, `<style>`).

Druhý důležitý bod: jeden běh extractoru používá jeden profil. Profil `javascript/…` projde jen JS soubory a CSS a HTML projektu přeskočí. Reálná hodnota `web` tedy není v krocích, ale v **profilu, který skládá pravidla a kroky více jazyků**: `include` jako OR základních pravidel, `exclude` jako OR striktních a `steps` sloučené podle přípon. To jde postavit bez zásahu do jádra, protože pravidla se skládají přes `|`.

### Doporučení

Začal bych **variantou A** (jedna knihovna, uvnitř oddělené domény `css` a `html`). Samostatné `css` a `html` skoro nikdo nepotřebuje, tak by se platilo za rozdělení, které nikdo nevyužije. Domény v knihovně jsou nezávislé vrstvy stejně jako u Pythonu, takže pozdější rozdělení na C půjde udělat bez přepisování.

### Hrubý obsah

- **CSS:** skener (komentáře, řetězce, `url()`), `strip_css_comments`, `css_outline` (seznam selektorů) a třeba `remove_css_imports` pro `@import`.
- **HTML:** skener komentářů, který respektuje `<script>`, `<style>`, `<pre>`, `<textarea>` a atributy (podle `html.parser` ze standardní knihovny), `strip_html_comments` a `html_outline`. Rozhodnout, jestli zůstanou podmíněné komentáře `<!--[if IE]>`.
- **Bloky:** `ApplyToBlocks` jako akce, která drží JS a CSS kroky.
- **Pravidla:** přípony `.html .htm .css`, vyloučit `*.min.css` a `*.min.js` (vygenerované), build složky, konfigurace.
- **Profily:** `web/code-clean`, `web/src-clean`, `web/data-all`, `web/outline`, skládané přes JS add-on.

### Kroky

1. Návrh: skládání profilů a blokový krok.
2. CSS skener a kroky.
3. HTML skener, kroky a bloky.
4. Pravidla a konstanty.
5. Presety a profily, včetně integrace s JS.
6. Testy, včetně smíšeného projektu.
7. Dokumentace, changelog a pyproject.

## 3. Další jazyky

Jen ty, které se dají zvládnout lexikálně a bez plného parseru:

| Jazyk / formát | Proveditelnost | Výhody | Nevýhody | Mít? |
|---|---|---|---|---|
| **SQL** | Dobrá | Komentáře `--` a `/* */` jsou pevné, „outline“ je extrakce schématu (`CREATE TABLE`, `VIEW`) a pro kontext modelu je užitečný | Dialekty (`#` v MySQL, `$$` v PostgreSQL), bez parseru jen hrubý přehled | Ano |
| **Go** | Velmi dobrá | Jednotné nástroje (gofmt, `_test.go`, `vendor/`), jednoduché řetězce, bloky `import ( … )` | Direktivy v komentářích (`//go:build`, `//go:embed`) se nesmí smazat | Ano |
| **Java** | Dobrá | Pevná struktura, importy po řádcích, jednoduché konvence testů | Textové bloky `"""`, anotace, komentáře dokumentace | Možná jako další rodina |
| **C#** | Dobrá | Podobné Javě, `using` jako importy | Interpolované a doslovné řetězce (`$@"…"`), direktivy `#region` | Možná |
| **Kotlin** | Dobrá | Skener sdílí s Javou, nejdřív po Javě | Vnořené komentáře, šablony řetězců `${}` | Až po Javě |
| **Rust** | Střední | Silné konvence (`#[cfg(test)]`, `use`) | Vnořené blokové komentáře, raw řetězce `r#"…"#`, `'a` jako životnost nebo znak | Spíš později |
| **Lua** | Velmi dobrá | Malá gramatika, rychlé na dokončení, ukázka `register_language` už v dokumentaci je | Málo uživatelů, dlouhé závorky `--[==[ ]==]` | Jako malá ukázka |
| **Jupyter (`.ipynb`)** | Velmi dobrá | JSON, stačí krok text → text, zahodit výstupy a obrázky v base64 | Čistě JSON struktura, závisí na Python doplňku pro buňky | Ano, silný adept |
| **JSON / YAML / TOML** | Dobrá | Outline klíčů je užitečný u velkých konfigurací | YAML má blokové skaláry a kotvy, JSON nemá komentáře | Možná jako „data“ |
| **Markdown / docs** | Dobrá | Odstranit front matter a HTML komentáře, hotové kroky pro text | Je to spíš text než kód | Možná |

### Do čeho bych raději nešel

| Jazyk / oblast | Proč to není ideální kandidát |
|---|---|
| **Ruby** | Heredocy (`<<~`), `%w[]`, `=begin/=end` a horší rozlišení regexu a dělení než v JS |
| **Perl** | Heredocy, volné uvozování regexů, dokumentace v POD |
| **PHP** | Míchání s HTML (`<?php … ?>`), heredoc a nowdoc; dává smysl až po `web` |
| **Bash / shell** | Složitá pravidla uvozování, heredocy, `#` jako součást `${#var}` a `$'…'` |
| **C / C++** | Preprocesor a makra mění význam textu, `#include` není závislost jako import |
| **Haskell, F#, OCaml** | Význam má odsazení, vnořené komentáře a široké množství operátorů |
| **Lisp, Clojure** | Čtecí makra mění syntaxi za běhu |
| **MATLAB** | `'` je transpozice i řetězec, podobně nejednoznačné jako regex a dělení v JS, ale bez dobrých vodítek |
| **LaTeX** | Změny kategorie znaků a prostředí `verbatim` mění pravidla komentářů |
| **Fortran, COBOL** | Sloupcová pozice má význam a kód má mnoho dialektů |
| **Swift** | Vnořené komentáře a interpolace řetězců, a ekosystém, který je spjatý s Xcode |
| **Binární formáty (PDF, docx)** | Potřebovaly by čtečky, které extractor dnes nemá |

## Zítra

Navrhl bych začít **rozbalovačem** (kroky 1 až 3), protože je malý a opírá se o to, co už máš. Pak `web` a z tabulky jednu ukázku z jiné rodiny.

K implementaci bych založil nové vlákno a nahrál extractor a obě knihovny, jak jsi psal, protože tohle už je dlouhé a plán nepotřebuje nést celou historii testů.