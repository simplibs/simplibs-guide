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

# Dotaz:

Super a díky moc :-)

a tedy vypadá to na celkem dost věcí a tdy navrhuji že v tomto vláknu nebudeme řešit assert funkce a necháme si je na nové, a pořešíme jen to kolem.

A tedy ideálně asi začít tím že mi vypíšeš všechny dotazy které by jsi odemě potřeboval zodpovědět, s jejich případnými možnostmi řešení a jejich kladu a záporů, a pak označil i svého favorita  a napasl mi proč.

# Claude:

Dobře, assert funkce necháme na nové vlákno a tady zůstaneme u guidů README a testů. Níže jsou všechna rozhodnutí, která bych od tebe potřeboval, seřazená tak, aby na sebe navazovala. U každého jsou možnosti, plusy a mínusy, můj favorit a důvod. Pokud u některého nic neřekneš, vezmu favorita.

## A. Nadpisy a emoji v main README

**1. Kolize emoji a nadpisy chybějících domén (G2, G3)**

Dnes se 🧩 používá třikrát (presets, sekce centrální třídy, Note on Scope). 🧭 se používá třikrát (Core Philosophy, obsah, Design Status) a 🔌 dvakrát (Operational notes, plugin). K tomu chybí standardní nadpisy pro `logic`, `profiles`, `constants`, `plugin` a `file_rules`.

| Možnost | Plus | Mínus |
|---|---|---|
| a) Standardní domény si emoji nechají, měnit se budou ty vzácné sekce | změna zasáhne jen pár README, standardy zůstanou stejné napříč knihovnami | je potřeba projít helper README, které na přejmenované nadpisy odkazují |
| b) Změnit emoji standardních domén | čistý start | zasáhne skoro všechny knihovny a všechny odkazy „Back to main README“ |
| c) Kolize nechat, protože se sekce málokdy potkají | žádná práce | třídní sekce a presety se potkají třeba ve `style`, a pak je kolize skutečná |

**Favorit: a).** Pravidlo 4 z main guide („nadpisy jsou stabilní“) říká, že každé přejmenování stojí práci. Proto je lepší měnit ty, které se používají nejméně: Scope note (jedna knihovna), Design Status (jedna), Operational notes (dvě). U třídy a presetů se musí jedno rozhodnout. Navrhuji nechat 🧩 presetům a třídní sekci dostat jiné emoji. Konkrétní emoji navrhnu v dávce a ty je schválíš. Do tabulky doplním nadpisy `logic`, `profiles`, `constants`, `plugin` a `file_rules`, tedy to, co už použilo CSS a HTML.

## B. Karty a stránky v helper README

**2. Karta Rule bez `describe()` (G4)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) `describe()` je volitelné, u složených pravidel stojí řádek `Built from:` | odpovídá tomu, co existuje v kódu | jedna další varianta v kartě |
| b) `describe()` je povinné | jednotné | v README by byl text, který v kódu není, a ten by se časem rozešel |
| c) Rule karta se zruší a pravidla půjdou do tabulky | jednodušší | ztratí se příklad `is_valid` |

**Favorit: a).** Guide samo říká, že přesné části lehké karty nejsou pevné, a obě pilotní README už `Built from:` používají. Je to potvrzení praxe, ne nový vynález.

**3. Karta nebo stránka pro `Profile` (G6)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Nová varianta „Profile“ v `CARD_VARIANTS` (klíč, výstup, include/exclude, tabulka kroků) | add-onů přibývá a každý má profily | další varianta z deseti na jedenáct |
| b) Použít kartu Constant plus tabulku „at a glance“ nahoře (jak to udělalo HTML) | žádná nová šablona | každý autor si skládá vlastní podobu |
| c) Jen Table | nejméně textu | vypadnou kroky po příponách |

**Favorit: a).** Python, JS, CSS a HTML profily mají všechny stejný tvar, takže ho má smysl pojmenovat. Založil bych ji na tom, co CSS a HTML udělaly, včetně rodin profilů u HTML.

**4. Hodně konstant (G5)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Rozšířit variantu Table, aby výslovně platila i pro konstanty (tabulka za skupinu a Quick reference s počty) | nic nového, jen jedna věta | |
| b) Nová varianta „Constants table“ | přesnější | dvě skoro stejné varianty |

**Favorit: a).** Table už popisuje „tabulku za skupinu, příklad a Quick reference“, takže chybí jen zmínka, že konstanty tam patří.

**5. Drobné karty: preset jako funkce (G10), stránka o jedné anotaci (G11)**

Navrhuji obojí povolit jednou větou. Preset s parametrem `engine` dostane plnou kartu s poznámkou „proč funkce a ne konstanta“ a jediná anotace dostane minimální kartu. Druhá možnost je nic nepsat, ale pak si každý autor poradí po svém. **Favorit: povolit**, je to levné.

## C. Texty a pravidla README

**6. Knihovna bez vlastních chyb (G1)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Pojmenovat „Shape C“ (odstavec plus tabulka „Situation → How it is reported“) | jasný vzor pro CSS i HTML | třetí tvar vedle A a B |
| b) Nechat dnešní formulaci („defines no exceptions of its own“ plus volitelná druhá tabulka) | nic nového | autor musí vědět, že druhá tabulka je pro tenhle případ |

**Favorit: a).** Pilot ukázal, že jde o častý případ. HTML s jednou kartou `ParamError` do něj také zapadá, protože je to Shape A s jedním řádkem plus tabulka situací.

**7. Podsložka domény (G9)**

Helper guide už ukazuje, že README podsložek `logic/` leží v `docs/logic/` vedle sebe. HTML to tak udělalo (`logic/templates` → `docs/logic/README_..._TEMPLATES.md`). Zbývá rozhodnout, jestli to jen potvrdit, nebo dát každé podsložce vlastní složku. **Favorit: potvrdit stávající** a dopsat jednu větu o nadpisu v main README (`🧾 logic/templates/` jako samostatná sekce). Vlastní složky by zdvojily strom bez užitku.

**8. Add-on postavený na jiných add-onech (G13) a testování profilů (G14)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Krátká věta o závislostech v pravidlech add-onu a odstavec „A profile of your own“ v README profilů s odkazem na `README_EXTRACTOR_TESTING` | čtenář se dozví o `assert_profile` tam, kde píše profil | musím vidět `README_EXTRACTOR_TESTING` a `README_EXTRACTOR_PLUGINS` |
| b) Samostatná sekce `🧪 testing/` v main README | viditelnější | add-on žádnou složku `testing/` nemá, takže sekce nemá co popisovat |
| c) Nic | žádná práce | doporučení pro profily zůstane jen v extractoru |

**Favorit: a).** Přesný text napíšu až po přečtení těch dvou README. Můžeš mi je poslat později, rozhodnutí tím nezávisí.

**9. Konvence příkladů (G8)**

Navrhuji sekci „Example conventions“ s `# -> value`, `# -> raises: …`, zápisem varování, oddělením lidské poznámky třemi mezerami a hodnotou na řádku pod dlouhým voláním.

| Možnost | Plus | Mínus |
|---|---|---|
| a) Sdílená sekce v helper guide, main guide na ni odkazuje | jedno místo | main guide musí odkazovat |
| b) Do obou guidů zvlášť | každý je samostatný | dvě kopie se rozejdou |
| c) Nepsat | | automatická kontrola příkladů nemá pravidla |

**Favorit: a).** Konvence nezávisí na žádném nástroji, jen z nich nástroj může vycházet.

**10. Délka main README (G12)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Tvrdý limit (třeba 27 KB), zbytek do helperů | předvídatelné | HTML s 30 konstantami a 13 profily by ho nesplnilo |
| b) Měkké doporučení, u velkých rodin (≈ 15 a víc položek) smí main README ukázat skupiny s počty a úplná tabulka je v helperu | HTML se vejde | pravidlo „tabulka je úplná“ dostane výjimku |
| c) Bez limitu | | README pro PyPI nafukuje |

**Favorit: b).** Tabulka „Function / Description“ má být mapa. Skupiny s počty mapu splní, a všechna jména tak jako tak najde čtenář v helperu o jeden klik dál.

**11. Co jsem v pilotech rozhodl sám (handout, oddíl 6)**

Většina z toho už v guidu je, protože „A note on …“, sloupec *What it describes* i věta „Errors of this package“ tam jsou. Zbývají tři: odstavec **Known limits** u scanneru, sbalení kódu v „Under the hood“ do `<details>` u delších bloků (guide dnes povoluje jen u opakovaných jednořádků) a věta **Idempotent.** u kroků, kde to platí. **Favorit: přijmout všechna tři jako volitelná**, protože čtenáři pomáhají a nic neomezují. Pokud je zamítneš, stačí napsat čísla.

**12. Postup psaní a kontroly (G18–G22)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Do guidu zapsat pořadí psaní (zdola nahoru po vrstvách, main README poslední, kotvy jako placeholdery) a popsat, **co** se kontroluje (odkazy, počty, příklady, „Under the hood“ proti zdrojákům, běh se skutečnými knihovnami před uploadem). Skripty až ve vlákně o `src/` | guide je hotový hned | skripty ještě nejsou |
| b) Přidat do guide složky hotové skripty z pilotů | hned použitelné | běžely proti náhražkám, ne proti skutečným knihovnám |

**Favorit: a).** Skripty plánuješ do `src/simplibs/guide/`, a tam budou mít testy a pravidla. Guide teď definuje kontrakt, kontrola ho splní později.

## D. Testy

**13. Summary testy × zrcadlo (A3)**

Recepty doporučují jeden summary test pro složku definic, architektonická šablona ale vyžaduje `test_<stem>.py` pro každý soubor a výjimku nemá.

| Možnost | Plus | Mínus |
|---|---|---|
| a) Zrcadlo bez výjimek; summary kontroly (přesný export složky, žádné dvě stejné hodnoty, vztahy) jako volitelný test v `tests/integration/` | HTML s 30 konstantami a 13 profily takhle prošlo na 100 %; souhlasí s filozofií atomizace; guide si nechá „mirror bez výjimek“ | je to víc malých souborů |
| b) `SUMMARY_FOLDERS` v šabloně | méně souborů u knihoven jako `style` | architektura má seznam výjimek, který se udržuje |
| c) Recept zrušit | jednoduché | ztratí se kontroly, které jedna sada souborů nemá |

**Favorit: a).** Pravidlo bez výjimek je silnější a kontrolují ho stroje. Summary kontroly, které opravdu mají hodnotu, zůstanou, jen se přesunou do `integration/`, kam už šablona nezrcadlené testy pouští.

**14. Umístění raiseru (A4) a pořadí batchů (E)**

Tests guide a tabulka ve workflow předpokládají `_validations/`, ale HTML má raiser v `logic/_helpers/` a code guide dovoluje obojí. Navrhuji: tests guide řekne „raiser kdekoli, jeho test v zrcadlové cestě“ a pořadí batchů bude **pořadí `LAYERS`**, kde složky jsou vrstvy, a tabulka jen tam, kde nejsou. **Favorit: obojí.** Otázku, zda se raiser v HTML přesune do `_validations/`, nechám na vlákno o kódu.

**15. Raiser bez `error_name` (A5) a výjimka závislosti (H1)**

Code guide bere `error_name` jako součást každého raiseru, takže jde o chybu HTML kódu, kterou opraví vlákno o kódu. Do tests guide navrhuji jednu větu: dokud `error_name` chybí, pinuje se třída a štítek. K tomu nové pravidlo H1: test, který připíná výjimku závislosti, vychází z jejího kódu nebo README, jinak připne jen obecnou třídu a řekne to v pozorováních. **Favorit: přijmout obě**, H1 by ušetřilo jediný pád, který tehdy byl.

**16. Rehearsal (B1)**

| Možnost | Plus | Mínus |
|---|---|---|
| a) Sekce v guidu bez souborů: co rehearsal dokazuje a co ne, mutace rozbitím kódu, `python -B` proti staré cache | levné a okamžitě užitečné; v HTML našel chyby v očekávaných hodnotách ještě před tvým během | asistent si zástupný pytest píše znovu |
| b) Plus hotový kit (shim pytestu, runner, ukázkový `validate_call`) | rychlejší start | shimy se rozcházejí se skutečnými knihovnami a je potřeba je udržovat |
| c) Nic | | postup zůstane jen ve vláknu |

**Favorit: a).** Cenné je to, co rehearsal dokazuje, a ne kód shimů. Kit lze přidat později, až se ukáže, že se opakuje.

**17. Chybějící recepty (B2) a drobnosti (B3, H2)**

Navrhuji přidat do recipes: skener, který nesmí selhat; krok `str → str` s poškozeným vstupem (vrací původní text, jedno varování, idempotence); preset jako builder; řetězení `>>` a sweep v `tests/integration/`; regexové konstanty bez `Regex` uzlu; štítek „pinováno / nepinováno“ ve workflow a smyčku „Missing → je větev dosažitelná?“. Ukázky by byly krátké úryvky přímo v textu, jak to recipes dělají dnes, ne samostatná složka `examples/`, protože inline úryvky se při změně guide chytají snadněji. **Favorit: tak, jak je napsáno.**

**18. Drobnosti bez diskuse (A1, A8, A9, status řádky, procesní věty)**

Navrhuji vzít je jedním skriptem bez samostatných otázek: „three Python versions“ → čtyři; věta k bloku B conftestu (snapshotuje se jen to, co knihovna mění); blok F v briefu; aktuální status řádky obou guidů po pilotech; věta „před dlouhým čtením napsat jednu větu“ a „batch dokončit v celku“. **Favorit: ano.** Pokud chceš některý vyjmout, napiš číslo.

## Co od tebe potřebuji

Odpovědi jednoduše podle čísel (třeba „1 a), 2 a), 3 b) …“). Žádný soubor teď nepotřebuji, jen u bodu 8 později `README_EXTRACTOR_TESTING` a `README_EXTRACTOR_PLUGINS`.

Pokud nepřijde výhrada, navrhuji práci rozdělit na tři dávky: nadpisy a emoji (1), karty a texty README (2–12), pak testy (13–18). Každou připravím jako jeden `apply_*.py` skript s úpravami existujících guidů a případné nové soubory jako batch.

# Dotaz:

SUper a díky moc :-)

A tedy nejprve - souhlas se všemi navrhnutými řešeními - vše jsem is tu pročetl a tedy souhlas bez výhrad s tím co navrhuješ .-)

S tím že na úvod ti předám aktuální obsah docs a srce složky - jde  oto že paralelně pracuji na src složce, a tedy zatím jsem tak v 1/2 práce - tedy věci se budou ještě měnit - ale tak nějak jsem si původně myslel že se to nebude moc bít s tím co děláme zda, protože tam jde hlavně o strukturu a tak, ale tím že se přesouvali nějaké sloubory s docs složky do src, měnili se i obsahy souborů které na ně odkazovali a ted yje podle mě lepší aby jsi vše dělal podle těchto podkladů.

A tedy mrkni nejprve na to a vše zhodnoť a ted yjen potvrď zda plán na tři dávky stále zůstává a nebo zda se něco mění - a ted ydo práce bychom se pustili po tom :-)

file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/docs.zip
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/src.zip

# Claude:

Podívám se na nové zipy a porovnám je s verzí, kterou jsem dosud četl.

# Dotaz:

SUper a díky moc :-)

a tedy povedlo se nám vyčeprat free kredit - který už je tedy zase obnovený - a tak jen poprosím aby jsi navázal tam kde jsi skončil a pokračoval dál :-)

# Claude:

Navazuji: templates se přesunuly z `docs` do `src`, teď ověřím, co se změnilo v obsahu a v odkazech.

Navazuji tam, kde jsem skončil: nové zipy jsem prošel a porovnal se starou verzí. Plán na tři dávky platí, mění se jen cesty a pojmenování.

## Co se mezi verzemi změnilo

**Šablony se přesunuly z `docs/` do `src/simplibs/guide/templates/`.** Jde o `README_MAIN.md.tmpl`, `ABOUT_SIMPLIBS.md.tmpl`, `test_architecture.py.tmpl`, `test_public_api.py.tmpl`, projektové šablony a `MANIFEST.toml`. Obsah je u všech stejný, jen u `.gitignore.tmpl`, `create_files.py.tmpl` a `MANIFEST.toml` je drobná změna. V `docs/` zůstaly jen šablony, které čte pouze guide: `DOCS_BRIEF`, helper šablony, `TESTS_BRIEF`, `conftest` a `patch.py.tmpl`.

**Odkazy v guidech už míří do `src/`.** Upravené jsou README_GUIDE, main README guide, DOCS_BRIEF, tests guide, recipes, setup, workflow a structure guide.

**Další změny v guidech:**
- Pracovní soubory `_create_files.py` a `_create_files_batch.txt` leží v rootu a `.gitignore` je pouští.
- Apply skript se jmenuje `apply_<topic>_<N>.py`.
- `check` a `new` jsou rozhodnuté příkazy `simplibs-guide`.
- Code guide má nové „When not“ pro knihovnu na úrovni 00 s vlastní `GuideError`.

## Co to znamená pro plán

| Dávka | Změna |
|---|---|
| **1 – nadpisy a emoji** | Úpravy zasáhnou i šablonu `README_MAIN.md.tmpl`, která je teď v `src/simplibs/guide/templates/files/`. V ní jsou 🧭 (Core Philosophy, Design Status), 🧩 (třídní sekce, presets, Note on Scope) a 🔌 (Operational notes). Apply skript tak bude psát do `docs/` i `src/`. Řádky s emoji žádné tokeny nemají, generátor je tedy neovlivní. |
| **2 – karty a texty README** | Beze změny obsahu. Nové odkazy na šablony píšu ve tvaru `../../src/simplibs/guide/templates/files/…` podle hloubky souboru. |
| **3 – testy** | Šablony testů v `src` měnit nepotřebuji, protože A3 zůstává „zrcadlo bez výjimek“. Změní se jen guidy a recipes v `docs/`, plus `conftest` pro A8. |

Další dvě věci:
- **Bod 12 (nástroje):** zůstává jako „guide popíše, co se kontroluje“. V `src` zatím nic z toho nebylo napsáno, jen generátor a `names`. Kontroly README by se později staly dalšími podpříkazy `check`. To souhlasí s tím, že skripty z pilotů do guidu nepřidáváme.
- **Pojmenování dávek:** guide teď říká `apply_<topic>_<N>.py`, takže navrhuji `apply_headings_1.py`, `apply_readme_cards_2.py` a `apply_tests_3.py`. Přesné názvy odsouhlasím v každé dávce.

## Co jsem při čtení zjistil

- **A1 stále platí.** Věta „three Python versions“ je dál v recipes na ř. 530, zatímco setup říká čtyři. Půjde do dávky 3.
- **Pojmenování se rozchází.** Šablona se jmenuje `patch.py.tmpl`, ale všechny guidy mluví o „apply skriptu“. Můžeme ji přejmenovat na `apply.py.tmpl`, což dotkne asi pěti odkazů, nebo nechat. Navrhuji přejmenovat v dávce 3.

Pokud ti to takto sedí, začnu dávkou 1 a nejdřív ti napíšu, co v ní přesně bude (konkrétní emoji a které soubory se změní), než ji udělám.

# Dotaz:

Super a díky moc :-)

A tedy můžeme se rouvnou pustit do práce :-)

# Claude:

Začnu dávkou 1. Nejdřív projdu, kde všude se ta emoji a tabulka domén vyskytují, abych ti mohl přesně říct, co se změní.

Prošel jsem tabulku domén v main README guide, šablonu `README_MAIN.md.tmpl` a nadpisy ve čtyřech ukázkách. Než dávku napíšu, potřebuji od tebe odsouhlasit konkrétní emoji. Zjistil jsem totiž, že ukázky už některé standardy fakticky stanovily jinak než guide.

## Co ukázky ukazují

- Reálné README Python add-onu už používá **🔧 logic, 📋 profiles, 📐 file_rules, 🔖 annotations a constants, 🔌 plugin**. CSS a HTML z pilotů šly stejnou cestou, takže tyto emoji navrhuji převzít beze změny.
- Python add-on používá pro `actions/` **🔗**, tedy stejné emoji jako `🔗 Related libraries` ve stejném README. Guide přitom pro `actions/` předepisuje ⚙️. Platí ⚙️ z guidu a README add-onu se opraví při příštím přegenerování.
- `cli` používá 🔌 pro „Pipes, CI and Ctrl+C“, a to je emoji, které si bere `plugin/`.

## Navržené emoji

| Nadpis | Emoji | Poznámka |
|---|---|---|
| `rules/`, `actions/`, `presets/`, `annotations/`, `testing/` | 📐 ⚙️ 🧩 🏷️ 🧪 | beze změny |
| `logic/` | 🔧 | nový řádek v tabulce |
| `logic/templates/` | 🧾 | nový řádek (rozhodnutí 7) |
| `profiles/` | 📋 | nový řádek |
| `file_rules/` | 📐 | nový řádek; sdílí emoji s `rules/`, protože se v jedné knihovně nepotkají |
| `constants/` | 🔖 | nový řádek; malé `annotations/` a `constants/` smějí sdílet jeden nadpis, jako v Python add-onu |
| `plugin/` | 🔌 | nový řádek, 🔌 se tím vyhradí pro `plugin/` |
| Třídní sekce | 🧩 → **🏛️** | 🧩 zůstává jen presetům |
| `Design Status` | 🧭 → **🚧** | 🧭 zůstává jen Core Philosophy |
| `A Note on Scope` | 🧩 → **🎯** | |
| `Operational notes` | 🔌 → **🌍** | |

Nové pravidlo: v jednom README má každé emoji jedno významu a emoji standardních domén jsou vyhrazená.

## Co dávka změní

| Soubor | Změna |
|---|---|
| `docs/readme/README_GUIDE_MAIN_README.md` | šest nových řádků v tabulce „Standard domain names“ a věta pod ní, pravidlo o jedinečnosti emoji, třídní sekce, tři řádky v katalogu volitelných sekcí |
| `src/simplibs/guide/templates/files/README_MAIN.md.tmpl` | třídní sekce (ř. 121) a komentář s volitelnými sekcemi (ř. 190) |

Je to jeden `apply_headings_1.py`, každý hledaný text musí odpovídat právě jednou a `--dry-run` projde nejdřív. Ukázky v `examples/` neměním, jsou to kopie reálných README. Po změně se v nich budou lišit třídní sekce (`style`), `actions/` (Python add-on) a 🔌 u `cli`, což se srovná při regeneraci těch README.

Od tebe nic dalšího nepotřebuji. Souhlasíš s těmito emoji, nebo chceš některé z těch čtyř změn (🏛️, 🚧, 🎯, 🌍) vyměnit?

# Dotaz:

Super a tedy se vším souhlas :-)

# Claude:

Super, dávku teď připravím. Nejdřív se podívám na přesné texty, které se budou nahrazovat, a na šablonu apply skriptu.

# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



