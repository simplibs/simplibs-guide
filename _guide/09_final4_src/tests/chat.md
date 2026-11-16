# Dotaz:

Ahojky - pracujeme spolu na guide pro můj knihovní mikrosystém - a tedy nyní už máme hotovou celou část docs, s tím že jsem nyný provedl test na dvou knihovnách pro který jsem měl kody, a tedy na obou jsme vyzkoušel dle guide vytvoořit dokumentaci a na jedné i testy )ta druhá testy u měla) - a tedy obojí jsem to pojmul jako otestování guuidů, a ozkoušení zda by se dalo něco doladit - a tedy z obou vláken máme pár podnětů, který bych chtěl prověřit zda už v guide jsou (protože mám pocit že se pak ještě malinko guide měnili, a tedy zhodnotit zda jsou ty podněty aktuální a nebo ne - s tím že u testů jsem is pak vzpoměl že když jsme dělali jejich guidy, tak jsem vědomě rozhodl že se nebudeme tak podrobně věnovat guidům pro jednotlivé assert pomocné funkce pro testy z jednotlivých knihoven co už máme - a tedy nechtěl jsam se s tím před tím zdržovat - ale nyní když už guide máme, možná by stálo za to to plně doplnit - mám pocit že i ten výstup z testů - tedy toho vláknakde jsem na základě guidu dělal test - na něco takového taky naráží, ted yže ti v tom vláknu chyběli podklady pro některé ty nástroje - takže tob bude také něco čemu bych se chtěl zde věnovat.

A tedy pošlu ti zip s aktuální verzí docs, dále přepsané dva chtety z těch vláken  - součástí jednoho je i handout a druhý handouzt přidávám samostatně.

A tedy to co bych od tebe chtěl, je ab sjsi si přečetl ty konverzace a pka to co se v nich dočetl porovnal i s tím obsahem co je v zipu prodocs - a tedy vypasl mi jen ty položky které je dobré ještě nějak řešit, a pak se i zaměřit na ty pomocné assert funkce a posoudit to z pohledu že kdyby jsme je chtěli doplnit covšechno bys pro to potřeboval odemě vidět - tedy pčředpokládám že všechyny jejich kody a možná i dokumentace.

A tedy v tomto vláknu jen takto znovu se ještě podíváme na tuto část čistě pro obsah této složky docs - s tím že kdyby tě při jejím čtení trklo něco co nám třeba uniklo a je dobré tomu věnovatpozornost tak taky napiš .-)

A tedy jediné co nemusíš číst v tom zipu je obsah složky:
docs/readme/examples
Je tam přibližně 20 souborů ve dvou složkách a všechno jsou to ukázky reálných readmes, z našich knihoven, a tedy jsou hodně obsažné a tak nějak se jejich obsah asi měnit nebude protože jsou to jen ukázky, a tedy z toho pohledu mmi příjde že je číst je zbytečné a škoda na to plácat free kredit :-)

Takže úvodní úkol je seznámit se s podklady a vytvořit seznam úkolů a ideálně i plán kroků pro toto vlákno :-)
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/tests/chat_readme.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/tests/chat_test.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/09_final4_src/tests/HANDOUT_GUIDE_PODNETY.md


file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/docs.zip

# Claude:

Začnu tím, že si projdu podklady.

Přečetl jsem oba přepisy vláken a teď procházím obsah `docs.zip` (bez `readme/examples`), abych ho porovnal s podněty.

Hotovo mám přepisy obou vláken, README guide a celou část testů (tools, recipes). Teď dočítám šablony testů, workflow a collaboration a dohledám konkrétní místa v ostatních guidech.

Mám přečtené oba přepisy i hlavní části guidu. Ještě jeden rychlý průchod několika klíčových slov v zipu a pak ti napíšu seznam a plán.

Právě dokončuji porovnání podnětů s obsahem zipu, jen si ještě uložím poznámku k tomuto vláknu.

Ahoj Sudipe, oba přepisy a `docs.zip` jsem prošel a podněty jsem porovnal s tím, co je v guidech dnes. `readme/examples` jsem nečetl.

**Co jsem četl.**
- Celé: oba přepisy, handout, `README_GUIDE.md`, guide helper i main README s šablonami, `README_GUIDE_TESTS`, `section_testing_tools`, `section_testing_recipes`, workflow, collaboration a šablony testů.
- Jen cíleným hledáním: code guide, structure guide, release guide, `section_testing_setup` a `README_GUIDE_TESTS_EXCEPTION_FUNCTION`.

## Co už je vyřešené

| Podnět | Stav |
|---|---|
| G15, A7 (odkazy `_1`, chybějící collaboration, skripty, `tests.yml.tmpl`) | v zipu už nic z toho nechybí |
| A2 (`TODO(simplibs)` × „žádné TODO v kódu“) | rozhodnuto ve structure guide, kap. 3 bod 6 |
| H3 (patch skript a „už aplikováno“ podle nového textu) | `patch.py.tmpl` to řeší |
| D: formát `invalid_init_params` u `assert_action` | karta ho má (seznam dvojic `(args, kwargs)`) |
| B2 „tabulky s ofsety“ | guide to řeší jinak: v recipes se kontroluje řez textu, ne čísla |
| G1, G5, G9 | z velké části pokryté, viz níže |

Dobrá zpráva z běhu testů: tři body z „ověřit se skutečnými knihovnami“ (`Profile.steps` jako mapa přípona → krok, `int_positive` odmítá 0, `AlreadyExistsError` u `register_all`) už skutečný běh potvrdil. README tedy mají pravdu a zastaralý je docstring `register_all`.

## Co stojí za řešení

### A. README strana

| # | Co | Stav v guidu |
|---|---|---|
| 🔴 G2 | nadpisy domén `logic`, `profiles`, `constants`, `plugin`, `file_rules` | tabulka „standard domain names“ má jen rules, actions, presets, annotations, testing |
| 🔴 G3 | kolize emoji, **je širší, než handout psal** | 🧩 se používá třikrát (presets, sekce centrální třídy, Note on Scope), 🧭 třikrát (Core Philosophy, obsah, Design Status), 🔌 dvakrát (Operational notes, plugin) |
| 🔴 G4 | karta Rule chce `describe()` | stav nezměněn; v open questions je „lighter card“ stále nedořešená |
| 🔴 G6 | karta/tabulka pro `Profile` | neexistuje |
| 🔴 G8 | konvence příkladů | `# -> value` a `# -> raises:` guide má; chybí varování (`# -> 'text'   unchanged, with a UserWarning`), pravidlo o třech mezerách a hodnota na řádku pod voláním |
| 🔴 G12 | délka main README | v open questions, nerozhodnuto |
| 🟡 G1 | knihovna bez vlastních chyb | „no exceptions of its own“ guide zmiňuje a druhá tabulka „Situation → How it is reported“ je povolená; chybí jen pojmenovat tento tvar a ukázat ho |
| 🟡 G5 | hodně konstant | varianta „Table“ (tabulka za skupinu a Quick reference) to z velké části pokrývá; stačí říct, že platí i pro konstanty |
| 🟡 G9 | podsložka domény (`logic/templates`) | strom v helper guide už říká, že README podsložek logiky leží v `docs/logic/`, tak to HTML udělalo; chybí jedna věta a nadpis v main README |
| 🟡 G13, G14 | add-on na add-onech; „Testing your profile“ | guide mlčí; G14 závisí na `README_EXTRACTOR_TESTING` |
| 🟡 G7, G10, G11 | bash v úvodu; preset jako funkce; stránka o jedné anotaci | drobné, stačí povolit |
| 🟡 G18–G22 | pořadí psaní zdola nahoru a kontrolní nástroje | nic z toho v guidu není; `check_docs.py` je jen „planned“ |
| 🟡 G16, G17 | kotvy u emoji s VS16 a kontrola počtů | patří k nástrojům (G19–G21) |

### B. Testy

| # | Co | Stav v guidu |
|---|---|---|
| 🔴 A3 | summary testy × architektonická šablona | **rozpor trvá**: recipes doporučují summary test složky definic, ale šablona vyžaduje `test_<stem>.py` pro každý soubor a výjimku nemá |
| 🔴 A4 | „raiser je v `_validations/`“ | tests guide (C5) a tabulka v workflow to předpokládají; code guide dovoluje i `_helpers/` |
| 🟡 A5 | raiser bez `error_name` | code guide bere `error_name` jako součást každého raiseru, takže je to chyba kódu HTML (stačí ji opravit); do tests guide patří jedna věta, co dělat, když chybí |
| 🟡 H1 | nehádat výjimku závislosti | v guidu není (`StateError` × `AlreadyExistsError` byl jediný pád) |
| 🟡 B1 | rehearsal (zástupný pytest, mutace, `python -B`) | workflow má jen „částečnou kontrolu“ přes `trace`; je to rozhodnutí ano/ne |
| 🟡 B2 | recepty, které chybí | skener, který nesmí selhat; krok `str → str` s idempotencí a „vrátí původní text“; preset jako builder; řetězení `>>`; sweep patří do `tests/integration/`; regexové konstanty bez `Regex` uzlu |
| 🟡 E | pořadí batchů | workflow má tabulku podle `_validations/`; přirozené je pořadí `LAYERS` |
| 🟢 A1 | „three Python versions“ | `recipes` ř. 530, ostatní soubory říkají čtyři |
| 🟢 A8, A9 | blok B v conftestu, blok F v briefu | B nemá větu „snapshotuje se jen to, co knihovna mění“; F v šabloně je, ale brief se na něj neptá |
| 🟢 B3, H2, procesní poznámky | štítek pinováno/nepinováno; smyčka „Missing → dosažitelné?“; věta před dlouhým čtením; „batch dokončit v celku“ | drobnosti do workflow a collaboration |
| 🟢 D | karta `assert_profile` | stále píše „no README“, ale `README_EXTRACTOR_TESTING` existuje |

**Co mi při čtení uniklo i vám.**
- Status řádek tests guide stále říká, že „second pilot is next“, ale druhý pilot proběhl.
- Stejné je to u README guidů a obou pilotů docs.
- `check_docs.py` je v checklistech main guide (`check_docs.py reports nothing`), ale neexistuje. Skripty z handoutu (`build_docs.py`, `verify_readme_examples.py`) by byly přirozené první nástroje pro vaši vrstvu „kontroly před uploadem“.
- Při HTML běhu byla v conftestu čtyřikrát (python, js, css, html) stejná dvanáctka řádků na snapshot registrů. Open question o veřejném helperu v `extractor.testing` je tím aktuálnější.

## Pomocné assert funkce

Guide dnes pokrývá 8 knihoven a asi 15 nástrojů: `exception` (3), `rules` (1), `actions` (2), `validate` (3), `regex` (1), `extractor` (1 + 3 čepele), `object` (3) a `serialize` (1). Zásada „guide vlastní *kdy a jak*, README knihovny vlastní parametry“ platí.

Pro plné doplnění bych potřeboval vidět:

| Nástroj | Co bych potřeboval | Priorita |
|---|---|---|
| `assert_profile` + 3 čepele | kód z `extractor/testing` (už jsi ho posílal) a `README_EXTRACTOR_TESTING.md`; ostatní kolem něj mám | první, je nejčerstvější |
| `assert_action`, `assert_action_alias`, `assert_rule_contract` | `testing/` složka knihovny (kód včetně `_DESIGN_NOTES`) a jejich README | druhá |
| `assert_type_contract`, `assert_type_validate_call_integration`, `assert_validate_wrapper` | `testing/` z `simplibs-validate` a README | třetí |
| `assert_pattern`, `assert_exception_class`, `exceptions_bulk_test`, objektová rodina, `assert_round_trip` | `testing/` složky a README | poslední |

Ke každé skupině by se hodily dva až tři skutečné testy, které nástroj používají. U první a druhé skupiny je mám z pilotů, u ostatních z existujících suit. Doporučuji posílat po jedné skupině, aby se čtení vešlo do jednoho vlákna a šetřil se kredit.

## Navrhovaný plán vlákna

Navrhuji jít po jednom a každý krok zavřít, než otevřeme další:

1. Potvrdit nebo zkrátit tento seznam (teď).
2. **README rozhodnutí v dávkách:** (a) G2 + G3, nadpisy a emoji dohromady; (b) karty G4, G5, G6, G10, G11; (c) G1, G9, G13, G14; (d) G8, G7, G12.
3. **Rozhodnutí u testů:** A3, A4, A5, H1, pak drobnosti A1, A8, A9, D, E a status řádky.
4. **Rehearsal a recepty:** rozhodnutí B1, pak B2 a B3 po jednom receptu.
5. **Assert nástroje** po skupinách podle tabulky výše; u každé skupiny napřed dohoda, co přesně bude psát a co ještě potřebuji.
6. **Nástroje a postup (G18–G22)** zapsat do guidu jako krok workflow a popis, co kontrolují. Samotné skripty bych nechal na vlákno o `src/`.
7. Vše dodat podle vašeho zvyku: úpravy existujících guidů jako `apply_*.py`, nové soubory jako batch `.txt`.

Mimo guide zůstávají otevřené věci ke kódu obou add-onů (docstring `register_all`, `error_name` u raiseru v HTML, newline za `<script>`, komentáře `CHECK` v `pyproject.toml`). Ty by se hodily do vlákna o kódu a mohu je sepsat na konci.

Jestli ti plán sedí, navrhuji začít krokem 2a (nadpisy domén a emoji dohromady), protože na nich stojí šablony. Pokud nenapíšeš jinak, vezmu to takto.

