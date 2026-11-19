# Dotaz:

Ahojky :-)

Rád bych zde zítra navázal na jedno předchozí vlákno a tedy předám ti tady jeho přepis :
A tedy to co jsem tam vytvořlili a pak dva zipy s doc a src složku siplibs guide na kterém pracujeme a tedy zatím si to jen přečti a zítra nad tím začneme dál pracovat :-)

# Claude:

Ahoj Sudipe :-) Jasně, všechno si teď v klidu pročtu.

Procházím teď `section_testing_tools.md` a zbytek guidu, potom ti napíšu shrnutí, co jsem pochopil.

Ahoj, vše jsem si prošel a jsem připravený na zítřek. 🙂

**Co jsem pochopil z předchozího vlákna.** Šlo o audit všech assert funkcí napříč knihovnami: exception, actions, validate, rules, regex, serialize a object. Výsledkem jsou tři dávky (`new_asserts_batch*.txt`, dohromady 31 přepsaných souborů plus `CHANGES.md`, `CHANGES_2.md` a `CHANGES_3.md`). Ty sis měl rozdistribuovat do knihoven a upravit jim README ve vlastním vlákně. Tady se pak má vrátit krok 2 plánu, tedy úprava karet v `section_testing_tools.md` a navazujících míst v `README_GUIDE_TESTS.md`. Z rozhodnutí 1 až 7 jsi odsouhlasil všechna kromě čtvrtého (pasti a chyby).

**Co jsem přečetl.**
- `chats.md` celý.
- Všechny tři `CHANGES*.md` včetně sekcí D (otevřená rozhodnutí D1 až D11) a E (chybějící testy nástrojů).
- Seznamy souborů ze všech tří dávek.
- `README_GUIDE.md`, úvod `README_GUIDE_TESTS.md` a `section_testing_tools.md` (úvod, tabulka rozdílů, karty profilu, objektů a round_trip a open questions).

Kód v dávkách jsem zatím jen zmapoval podle názvů, nečetl jsem ho řádek po řádku. V `src.zip` jsem prošel jen výpis souborů (`guide/logic`: check, manifest, names, scaffold, a `templates`). Další části docs (např. `section_testing_recipes`, ostatní karty v katalogu) otevřu, až k nim přijdeme.

**Co mi u katalogu už teď připadá zastaralé** (podle dávek):
- Řádek `assert_round_trip` v tabulce „Where the tools differ“ a jeho karta tvrdí „no `verbose`, no `intro`“, ale dávka 2 (A13) obojí přidala.
- `assert_validate_wrapper` je v open questions popsaný jako nástroj bez `intro` a s libovolným typem výjimky. Dávka 1 (B5) přidala `intro`, kontrolu `expected_exception_type` a nový podtest `signature_no_extra_params`.
- Společný kontrakt říká „first failing check stops it“, což platí jen pro `verbose=False`. K tomu se hodí rozhodnutí 3.
- Karta `assert_type_contract` zatím nezná `expected_description`.
- Chybí věty o novém chování u `assert_action` (`ValueError` u chybných kombinací), u object nástrojů (návrat `None` při selhání konstruktoru) a o `assert_immutable_behavior` (platná a odlišná `new_value`).

Zítra bych tedy vycházel z toho, že dávky už máš nasazené a že D1 a D2 jsou rozhodnuté. Pokud ne, rád to s tebou projdu jako první věc, protože D2 (typ chyby samotného testu) mění, co se do karet píše.

Jedna věc, ať zítra nezačínáme naslepo: jsou už ty tři dávky u tebe v knihovnách a ověřené během testů, nebo to ještě čeká?

# Dotaz:

Super a díky moc :-)

A tedy pro mě je už nový den a navazuji na to co jsem si tu včera večer takto předpřipravil - a ted yaktuální stav je že máme rozdistribuované nové asserty - a všechny knihovny kterých se to dotklo jsou vydané v nové verzu - takže tento úkol už máme za sebou a nyní se můžeme navrátit ke guidu - a tedy tím že jsem takto si odskočil na ty upgrade knihoven hodilo by se mi moc kdyby jsi mi mohl nějak podrobněji popsat co nás tedy ještě dneska čeká - a před tím i krátce shrnout co už máme - a tedy všechny dotazy které je potřeba vyřešit ještě před tím neže se pustíme do práce mi procsím vypiš v podobě kdy mi napiš pro každý možnosti řešení - jejich případné plusya  mínusy a paksvého favorita - volbu kterou bys mi doporučil a napiš mi i proč :-)

A tedy tím se jednak já zase naladím na to co zde budeme dělat a zároveň si i zodpovíme všechny dotazy které méme - a tedy do toho zahrně i vše to co ti přišlo jako zastaralé - tak abych se z modu upgrade knihoven mohl zase plně naladit na to co zde máme dělat dnes :-)

# Claude:

Ahoj Sudipe, dobré ráno :-) Níže je krátké shrnutí, co máme, pak plán dneška a nakonec otázky, které bych rád zavřel dřív, než začneme psát.

## Co už máme

- **Audit assert funkcí je hotový.** Tři dávky jsou rozdistribuované a knihovny vydané v nových verzích, takže tahle část je uzavřená.
- **Rozhodnutí 1, 2, 3, 5, 6 a 7 z včerejška platí.** Jsou to hybridní karty s tabulkou subtestů a hlášek, čepele jako tabulka v kartě, `verbose=False` jako výchozí, krátká sekce s toolkitem z exception, konstanty pro velké tabulky a štítek „na čem je karta ověřená“.
- **Část starých nálezů už je v docs opravená.** V `docs.zip` z včerejška vidím, že karta `assert_profile` už odkazuje na README, stavové řádky o druhém pilotu jsou aktuální a C3 (včetně „po selhání přepni na `True`“) existuje.
- **Zbývá právě to, co auditem zastaralo.** Mám na mysli řádek `assert_round_trip` v tabulce rozdílů, který tvrdí „no `verbose`“, a open questions u `assert_validate_wrapper`, kde stále stojí „no `intro`“. Dál `expected_description` u `assert_type_contract`, nové chování `assert_action` a object nástrojů a karty pro čepele a toolkit.

## Co nás dnes čeká

Všechno se týká `section_testing_tools.md` a `README_GUIDE_TESTS.md` (a jen pokud to bude nutné, i `section_testing_recipes.md`).

1. **Zavřít otázky níže**, abych psal jednou a správně.
2. **Dávka 1: opravy existujících karet.** Zastaralé údaje po auditu, věta o `verbose` ve sdíleném kontraktu, sjednocení odkazů na README, rozšíření karet o parametry `assert_exception_class` a `expected_description`, přepsání „Open questions“.
3. **Dávka 2: nové a doplněné části.** Tabulka čepelí u `assert_rule_contract` a `assert_action`, objektová rodina podle opraveného kódu a sekce „Čepele a atomické asserty“ (`maybe_subtest`, `Kwargs`, `FuncCase`, `assert_class_*`, `assert_function_*`, `assert_exception_fields`).
4. **Doručení** jako `apply_*.py` skripty podle tvého zvyku (find-text musí sedět právě jednou, `--dry-run`, zachované CRLF/LF).

Mimo dnešek zůstává bod „Libraries to bring in line“ v open questions a guide pro tvorbu nového testovacího nástroje.

## Otázky

### 1. Jak dopadly body D (kde se mění, co se do guidu píše)

Týká se to jen těchto bodů: D2 (typ chyby samotného testu), D3 (jak se skládá `intro`), D4 (zda `assert_type_validate_call_integration` porovnává návratovou hodnotu), D7 (typ `InnerValue` u `test_immutability`), D8 (`None` jako platná hodnota u `assert_validate_method`) a D11 (kolize jmen `assert_class_inheritance`).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Ke každému bodu mi napíšeš větu** („D2: nechal jsem“, „D11: přejmenováno na…“) | Rychlé, zabere ti pár minut. | Spoléhá na paměť, a pokud se něco při vydání změnilo jinak, než si pamatuješ, karta bude nepřesná. |
| **B. Pošleš CHANGELOGy nových verzí** (jen sekce vydání) | Je to ověřená pravda a jsou krátké. | Z changelogu nemusí být vidět, co se *nezměnilo*. |
| **C. Pošleš aktuální `testing/` složky** | Nejpřesnější. | Nejvíc čtení, a tedy i kreditu. |

**Doporučuji B, a u bodů, které z changelogu nepoznám, doplnit větou podle A.** Dostanu přesnou informaci levně a k nejasnostem se zeptám jednotlivě.

### 2. Jak se README nástrojů opravdu jmenují

V kartách jsou tři neshody (`ASSERT_TYPE_CONTRACT` × `ASSERTS_TYPE_CONTRACT`, `TESTING_ASSERTS_VALIDATE_WRAPPER` × `ASSERTS_VALIDATE_WARPER` a další).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Pošleš výpis souborů z `docs/` (a `docs/testing/`) každé knihovny** | Odkazy oprav podle skutečnosti, a to jednou. | Musíš výpisy sesbírat. |
| **B. Odkazovat na složku `docs/` knihovny, ne na soubor** | Odkaz nikdy nezastará. | Čtenář musí hledat, což oslabuje „karta odkazuje na README s parametry“. |
| **C. Nechat odkazy, jak jsou, a označit neověřené** | Žádná práce navíc. | Žádný odkaz bych neměl jak ověřit. |

**Doporučuji A.** Stačí `dir /b /s docs` nebo podobný výpis. Překlep „WARPER“ by pak šel případně opravit rovnou v knihovně.

### 3. Věta o `verbose` ve sdíleném kontraktu

Sdílený kontrakt dnes říká „the first failing check stops it“, kdežto C3 doporučuje po selhání zapnout `True`, aby se ukázalo všechno najednou.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Opravit jednou ve sdíleném kontraktu** („s `verbose=False` zastaví první selhání, s `True` uvidíš všechny“) a odkázat na C3 | Je to na jednom místě a bez opakování. | Čtenář karty `assert_profile` to musí najít nahoře. |
| **B. Věta u každé karty** | Je vidět všude. | Dvacet opakování a při změně dvacet oprav. |
| **C. A navíc jedna věta u karet, kde to nejvíc pomáhá** (`assert_profile`, `assert_rule_contract` s dlouhými tabulkami) | Zdůrazní přednost nástrojů tam, kde se projeví. | Dvě místa, ale jen dvě. |

**Doporučuji C.** Pravidlo je nahoře a u profilů a velkých tabulek připomenutí. Tím se opravuje i včerejší dílčí rozhodnutí (věta u všech karet), které bych tímto zjemnil.

### 4. Jak popsat, co nástroj vyhodí při chybě samotného testu

Dnes je to `ValueError` u actions, `AssertionError` u profilů a rules a `TypeError` u regexu. Konkrétní podoba závisí na odpovědi 1.

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Nový sloupec v tabulce „Where the tools differ“** | Tabulka už existuje a je to pasti, které se při přechodu mezi nástroji pletou. | Pokud se D2 sjednotí, sloupec bude zbytečný. |
| **B. Jedna věta „liší se, čti README“** | Nezastará. | Neřekne nic konkrétního. |
| **C. Počkat na sjednocení v knihovnách** | Guide bude jednodušší. | Dnes nic nepopíšeme a čtenář na to narazí. |

**Doporučuji A, pokud jsou v nových verzích rozdíly pořád.** Podle odpovědi 1 pak buď sloupec vyplním, nebo ho vynechám.

### 5. Pravidlo pro `intro`

V kontraktu stojí „`intro` je v našich testech nechané být“. Audit ale ukázal, že dvě volání jednoho nástroje v jednom testu dají stejné názvy subtestů (proto přibylo `intro` u `assert_round_trip`).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Zachovat „nechat být“ a přidat výjimku: dvě volání v jednom testu = u druhého zadat `intro`** | Konvence zůstane a pokryje reálný případ. | Čtenář si musí výjimku pamatovat. |
| **B. Vždy `intro` při více voláních v jednom testu, doporučit rozdělit na samostatné testy** | Report je přehlednější. | Přísnější než to, co dnes děláš. |
| **C. Nic nepsat** | Žádná práce. | Chyba z A13 se může objevit znovu. |

**Doporučuji A.** Odpovídá tomu, jak testy psaný jsou, a výjimka je jedna věta s důvodem.

### 6. Kam patří čepele a atomické asserty

Původní plán mě vedl dvakrát: krok 5 (toolkit z exception) a krok 6 (čepele a atomické asserty).

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Jedna sekce „Čepele a atomické asserty“ na konci katalogu** (tabulka: nástroj, k čemu, kdy samostatně) | Žádné opakování a jeden odkaz. | Sekce bude delší. |
| **B. Dvě oddělené sekce** | Každá je krátká. | Dvě podobné tabulky a zbytečné skákání. |
| **C. Čepele jen v kartách a toolkit zvlášť** | Čepele jsou u svých nástrojů. | Čepele, které stojí za samostatné volání, se rozpadnou na dvě místa. |

**Doporučuji A**, doplněnou o tabulku čepelí přímo v kartě `assert_rule_contract` (šest čepelí je nejvíc). U ostatních karet jen věta.

### 7. Kolik dávek a v jakém pořadí

| Možnost | Klady | Zápory |
|---|---|---|
| **A. Jeden `apply` skript pro vše** | Jedno kliknutí. | Velká změna se špatně kontroluje a při chybě padne všechno. |
| **B. Dvě dávky:** (1) opravy existujících karet, (2) nové karty a sekce | Dává smysl s „jedna věc po druhé“ a první dávka je rychle ověřitelná. | Dva skripty. |
| **C. Dávka na každou kartu** | Maximální kontrola. | Zbytečně mnoho kroků. |

**Doporučuji B.** Před každou dávkou se dohodneme, co obsahuje a zda ode mě něco potřebuješ, jak jsme to měli dosud.

---

Kdybys chtěl odpovědět rychle, stačí „vše podle doporučení“ a k otázce 1 mi přiložit changelogy a k otázce 2 výpisy souborů. Pak se pustím rovnou do dávky 1.

# Dotaz:

Super a tedy se mi mozek začíná rozjíždět a tak trochu nemám moc jasno k tomu prvnímu body - jde o to že nevím co po mě vlastně chceš - tedy zkusím to přeformulovat a schválně jestli se trefím - příjde mi že se ptáš na to zda ty nové assert funkce které jsem rozdistribuoval do jednotlivýh knihoven jsou identické co jsem dostal od tebe v těch new_asserts_batch textových souborech a ted yzda knihovny které jsem upgradoval prošli jen touto změnou bez další změny - a tedy pokud je to tak, tak odpověď je že to co se stalo, je že jsem nové asserty rozdistribuoval přesně tak jak jsi mi je předal v těchto 3. textových souborech a jen jsem měnil dokumentaci a changelog a pyproject tak aby odpovídali aktuálnímu stavu a mohl jsem knihovnu vydal - a tedy vše co je v těch 3 souborech plně odpovídá tomu jak nyní vypadají ty assert funkce v těch knihovnách. - A tedy jestli jsi se mě ptal na toto tak tímto asi jsem odpověděl, a jestli jsi měl na mysli něco jiného, tamk mi to prosím napiš ješt jednou a nějak to rozveď abych pochopil o co ti jde :-)

2)
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\README_TESTING.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_FUNC_CASE.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_MAYBE_SUBSET.md
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\docs\testing\README_ASSERTS_TYPE_CONTRACT.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_KWARGS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_FIELDS.md
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\docs\testing\README_ASSERTS_VALIDATE_WARPER.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\orchestrators\README_CLASS.md
G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\docs\testing\README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md
G:\!!!PYTHON\simplibs
G:\!!!PYTHON\simplibs\LIBS\01-03__RULES\simplibs-rules\docs\testing\README_TESTING_ASSERTS_RULE_CONTRACT.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_FUNCTIONS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_CLASS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\orchestrators\README_BULK_TEST.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\orchestrators\README_FUNCTION.md
G:\!!!PYTHON\simplibs\LIBS\01-06__ACTION\simplibs-actions\docs\README_TESTING_ASSERT_ACTION.md
G:\!!!PYTHON\simplibs\LIBS\01-06__ACTION\simplibs-actions\docs\README_TESTING_ASSERT_ACTION_ALIAS.md
G:\!!!PYTHON\simplibs\LIBS\01-07__OBJECT\simplibs-object\docs\testing\README_TESTING_OVERVIEW.md
G:\!!!PYTHON\simplibs\LIBS\01-09__REGEX\simplibs-regex\docs\README_REGEX_TESTING.md
G:\!!!PYTHON\simplibs\LIBS\02-06__SERIALIZE\simplibs-serialize\docs\README_SERIALIZE_TESTING.md

3) souhlas s C

4) Zde mi tedy upřesni co jsi se dozvěděl z bodu 1

5) zde tey asi zatím A a uvidíme zda se to bude měnit - a tedy toto můžeš pak zahrnout do handautu na nějaké další vlákno :-)

6) Souhlas s A

7) Souhlas s B

# Claude:

Ano, trefil ses. Ptal jsem se přesně na to, jestli kód v knihovnách po vydání odpovídá dávkám, nebo jestli se po cestě ještě něco měnilo. Moje otázka byla příliš kostrbatá, omlouvám se.

## Co jsem se dozvěděl z bodu 1

Kód je ve všech knihovnách přesně takový, jak ho obsahují tři dávky, a měnila se jen dokumentace, changelog a `pyproject`. Z toho plyne:

- **Body D1 až D11 zůstávají v kódu otevřené.** Nic se nesjednotilo ani nepřejmenovalo, takže guide musí popsat stav, který skutečně je.
- **Guide se musí opravit u D4.** Karta `assert_type_contract` říká „every valid value passes untouched“, ale návratová hodnota se neporovnává.
- **Pasti zůstávají a patří do guidu:**
  - D8: `assert_validate_method` předpokládá, že `None` nikdy není platná hodnota.
  - D7: typ `InnerValue` u `test_immutability` je zavádějící.
  - D11: dvě různé `assert_class_inheritance` (z `exception` a z `object`) se při společném importu tiše přepíšou.
- **Sloupec „co vyhodí chyba testu“ (otázka 4) se vyplní podle skutečnosti.** Podle changelogů z dávek to je `ValueError` u actions, `AssertionError` u rules a profilů, `TypeError` u regexu a `pytest.fail` u object (v `bulk_test` `AssertionError`). U `assert_validate_wrapper`, `assert_round_trip` a exception nástrojů si to ověřím v kódu z dávek, až budu psát.

## Odkazy na README (otázka 2)

Podle výpisu je potřeba opravit tři odkazy v kartách a jednu věc ti rád nechám na zvážení:

| Karta | Dnes odkazuje na | Ve skutečnosti |
|---|---|---|
| `assert_type_contract` | `README_ASSERT_TYPE_CONTRACT.md` | `README_ASSERTS_TYPE_CONTRACT.md` |
| `assert_type_validate_call_integration` | `README_ASSERT_TYPE_VALIDATE_CALL_INTEGRATION.md` | `README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md` |
| `assert_validate_wrapper` | `README_TESTING_ASSERTS_VALIDATE_WRAPPER.md` | `README_ASSERTS_VALIDATE_WARPER.md` |

Ostatní odkazy (rules, actions, regex, serialize, exception `README_TESTING.md` a složka `orchestrators/`) sedí.

Dvě drobnosti v názvech souborů, které můžeš přejmenovat v knihovnách, nebo je nechat a já odkážu na stávající jména:
- `README_ASSERTS_VALIDATE_WARPER.md` obsahuje překlep „WARPER“.
- `README_MAYBE_SUBSET.md` v `exception/docs/testing/tools/` má asi být `MAYBE_SUBTEST`, podle názvu funkce `maybe_subtest`.

## Co ještě potřebuju

Ve výpisu mi chybí:
- tři README z objektů, na které karta odkazuje (`README_OBJECT_TESTING.md`, `README_MIXIN_TESTING.md`, `README_BULK_TEST.md`; máš jen `README_TESTING_OVERVIEW.md`),
- `README_EXTRACTOR_TESTING.md` z `simplibs-extractor`.

Kdybys mi stačil napsat, jak se tyhle čtyři soubory jmenují a kde leží (pokud existují), odkazy uzavřu. Cesta `G:\!!!PYTHON\simplibs` ve výpisu je asi omylem.

## Dávka 1: co by obsahovala

Navrhuji, že to bude jeden `apply_testing_tools_1.py` s těmito úpravami (podle tvého zvyku najdu každý text právě jednou a nic se nezapíše, dokud nesedí všechno):

1. **Sdílený kontrakt:** věta o `verbose` (otázka 3) a výjimka u `intro` (otázka 5).
2. **Tabulka „Where the tools differ“:** nový sloupec „co vyhodí chyba testu“, opravený řádek `assert_round_trip` (už má `verbose` a `intro`) a řádek `assert_profile`.
3. **Karta `assert_profile`:** připomínka `verbose=True` u velkých tabulek.
4. **Karta `assert_rule_contract`:** stejná připomínka a nová kontrola, že `invalid_init_params` s `deep_check=False` se už neignoruje.
5. **Karty `assert_action` a `assert_action_alias`:** nové `ValueError` u chybných kombinací, async `sample_action` u aliasu, nové názvy subtestů.
6. **Karty `assert_type_contract` a `assert_validate_wrapper`:** `expected_description`, nový podtest `signature_no_extra_params`, `intro`, kontrola typu výjimky, oprava věty „passes untouched“.
7. **Karta `assert_exception_class`:** parametry `exact_match`, `startswith`, `verbose_constructor` a návrat instance.
8. **Karta `assert_round_trip`:** `verbose`, `intro` a názvy subtestů `[anotace]`.
9. **Odkazy na README** podle tabulky výše.
10. **„Open questions“** přepsané podle skutečnosti. Odpadne „no intro“ u wrapperu a přibudou pasti D7, D8 a D11.
11. **Štítky „ověřeno ze“** u všech karet.

Dávku 2 (tabulka čepelí v kartě `assert_rule_contract`, objektová rodina podle opraveného kódu, sekce „Čepele a atomické asserty“) bych nechal na potom.

Jsou ti ty body pro dávku 1 takhle v pořádku, nebo bys něco přesunul či vypustil? A ještě to, co mi chybí ze seznamu README výše. Pak se do toho pustím.

# Dotaz:

Super a díky :-)

A tedy zde je to co jsi chtěl ještě dopolsat co jsem ti zapoměl v té předchozí odpovědi zahrnout - ale i zde se nic neměnlilo:

LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_BULK_TEST.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_MIXIN_TESTING.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_OBJECT_TESTING.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_TESTING_OVERVIEW.md
G:\!!!PYTHON\simplibs\LIBS\03-01__EXTRACTOR\simplibs-extractor\docs\README_EXTRACTOR_TESTING.md


A tedy to o co bych tě poproosil aby jsi si i toto :

* Body D1 až D11 zůstávají v kódu otevřené. Nic se nesjednotilo ani nepřejmenovalo, takže guide musí popsat stav, který skutečně je.
* Guide se musí opravit u D4. Karta `assert_type_contract` říká „every valid value passes untouched“, ale návratová hodnota se neporovnává.
* Pasti zůstávají a patří do guidu:
   * D8: `assert_validate_method` předpokládá, že `None` nikdy není platná hodnota.
   * D7: typ `InnerValue` u `test_immutability` je zavádějící.
   * D11: dvě různé `assert_class_inheritance` (z `exception` a z `object`) se při společném importu tiše přepíšou.
* Sloupec „co vyhodí chyba testu“ (otázka 4) se vyplní podle skutečnosti. Podle changelogů z dávek to je `ValueError` u actions, `AssertionError` u rules a profilů, `TypeError` u regexu a `pytest.fail` u object (v `bulk_test` `AssertionError`). U `assert_validate_wrapper`, `assert_round_trip` a exception nástrojů si to ověřím v kódu z dávek, až budu psát.


Bych potřeboval aby jsi mi to zahrnul do konečného handoutu který budeme dělat na konci tohoto vlákna ať mi to nezapadne a až toto pořešíme mohu se na to ještě jednou podívat.
S tím že když to pak budu opravovat tak vždy i ověřím že je to správně i v guide - ale plán je takový že nejprve dokončím guide ve verzy 0.1.0 a pak podle něj budu dohlazovat všechny knihovny atedy při tom pak budu řešit i všechny tyto neduhy  a možné zlepšení  - a tedy samotné knihovny jakmile budou v této standardizované podobě (dle pravdile v guide) tak pak budu vydávat ve verzy 1.0.0 a tedy stanou se první vydanou verzí - a tedy při tom budu postupně opravovat i guide tedy, tam kde dám tyto drobné nejasnosti dohromady - a tedy jakmile budou všechny knihovny ve verzy 1.0.0 a výše, tak vydám i guide ve verzy 1.0.0 a tedy s tím že už bude obsahovat aktuální stav - a tedy pro to se mi právě bude moc hodti handout který by mi všechnhy tytto drobnosti kterébude třeba v tomto procesu řešit a nebo znovu promyslel obsahoval. A ideálně s tím že bude odkazovat na kniovovnu které sse to týká a i na soubor s guide který by pak bylo potřeba upravti - a tedy pokud by bylo pro tebe lepší toto psát průběžně  ajen to doplňovat tak klidně i tak to udělej, rozhodě na konci vlákna tě o toto požádám, takže je dobré abychom na to takto dopředu mysleli :-)

A tedy pokud takto stačí, klidně se pusti do prnvní dávky a kdyby bylo ode mě třeba ještě něco nebo jsem na něco neodpověd a je třeba to nejprve ještě doplnit, tak napiš .-)

# Claude:

...


# Dotaz:

Tak se nám povedlo úspěšně vypotřebovat free kredit - který už je tedy zase obnovený - takže poprosím zda by jsi mohl navázat tam kde jsi přestal a pokračovat dál :-)

# Claude:

Navazuju tam, kde jsem přestal: mám ověřené chování nástrojů v kódu a teď si ještě přesně vytahuju texty z `section_testing_tools.md`, aby je skript našel právě jednou.

Ověřuju skript na čisté kopii docs, protože první pokus proběhl v nesprávné složce. Hned potom ti napíšu výsledek.

Dávka 1 je hotová: `apply_testing_tools_1.py`. Je to jeden skript, který upravuje jediný soubor, `docs/tests/sections/section_testing_tools.md`. Spouští se z kořene guidu (nebo s `--root`). Každý hledaný text musí sedět právě jednou, jinak se nic nezapíše. Už aplikované úpravy se přeskočí, funguje `--dry-run` a konce řádků se zachovají. Vyzkoušel jsem ho na čisté kopii z tvého `docs.zip`: použije se všech 25 úprav, druhé spuštění je přeskočí a žádný jiný soubor se nezmění.

## Co skript mění

**Úvod a sdílený kontrakt**
1. Stavový řádek zmiňuje řádek „Confirmed by“ u karet.
2. Věta o fasádě rozlišuje `verbose=False` (zastaví první selhání) a `verbose=True` (každá kontrola je vlastní subtest).
3. Bod o `verbose` a `intro` říká, že nástroje mají výchozí `True` a my voláme s `False` podle C3. Navíc přibyla výjimka: při dvou voláních jednoho nástroje v jednom testu dostane druhé `intro`.

**Tabulka „Where the tools differ“**
4. Nový pátý sloupec „A mistake in the call itself raises“ s hodnotami podle kódu. U `assert_type_contract` je ve sloupci o konstruktoru „not checked“ a `deep_check` je `True`. Řádek `assert_round_trip` už nepíše „no `verbose`“.
5. Pod tabulkou je věta, jak poznat špatně napsané volání od selhaného kontraktu.

**Karty**
6. `assert_rule_contract`: „Confirmed by“, `AssertionError` u `invalid_init_params` bez `rule_factory` nebo s `deep_check=False`, a rada použít `verbose=True` u dlouhých tabulek.
7. `assert_action`: „Confirmed by“, `ValueError` u protichůdných voleb, upřesněný async bod (původní věta o README je pryč) a preset řetězec bez typových voleb.
8. `assert_action_alias`: `sample_action` a `expected_output` jako dvojice, async sample a názvy obou subtestů.
9. `assert_type_contract`: „Confirmed by“, opravená věta o integračním testu (návratová hodnota se neporovnává), `expected_description` a poznámka, že konstruktor pravidel přes tento nástroj nejde otestovat. Opravené odkazy na README (`ASSERTS_`).
10. `assert_validate_wrapper`: kontrola v obou směrech (`signature_no_extra_params`), `expected_exception_type`, „Confirmed by“ a odkaz na `README_ASSERTS_VALIDATE_WARPER.md`.
11. `assert_pattern`: „Confirmed by“ a pozor na `TypeError`, hlavně u holého řetězce v `matches`.
12. `exceptions_bulk_test`: nepodporovaná položka končí `AssertionError`.
13. `assert_profile`: rada s `verbose=True` při opravování.
14. `assert_round_trip`: opraveno „no `verbose`, no `intro`“, názvy subtestů začínají `[annotation]` a `subtests` smí být `None`. Přidán „Confirmed by“.
15. „Open questions“: bod o `assert_validate_wrapper` je nahrazen třemi body. Jsou to čtyři způsoby hlášení chyby, rozdílné chování `intro` a známé limity objektových nástrojů (D7, D8, D11).

## Co si nech projít

- **Výchozí `verbose` je v kódu `True`.** Původní věta „`verbose=False` is our default“ tedy nesedí a nová ji opravuje. U `assert_profile` a `assert_exception_function` jsem výchozí hodnotu v kódu neviděl, proto text říká „most tools“.
- **Štítky „Confirmed by“ jsou moje čtení.** Zapsal jsem je tam, kde to plyne z textu karty (extractor-css, `simplibs-types`, `simplibs-validate`). Jinde je to „the code and the README“. Pokud o nějakém nástroji víš, že ho už skutečný test používá, rád to opravím.
- **Řádek `assert_exception_function` v nové tabulce jen odkazuje na jeho guide.** Chybu špatného volání jsem pro něj v kódu ověřit nemohl, protože v dávkách není.
- **Řádek `assert_profile` v tabulce chybí** (nebyl tam ani dřív). Můžu ho doplnit, pokud se dostanu k jeho kódu.

## Co čeká v dávce 2

Tabulka čepelí u `assert_rule_contract`, objektová rodina podle opraveného kódu (návrat `None` při selhání konstruktoru, nová kontrola `new_value`), sekce „Čepele a atomické asserty“ a karta `assert_exception_class` s jejími parametry (`exact_match`, `startswith`, `verbose_constructor`).

**K dávce 2 bych potřeboval:** `README_CLASS.md` z `simplibs-exception/docs/testing/orchestrators/`, protože kód `assert_exception_class` v dávkách nebyl a z textu vidím jen `exact_match` a `startswith`. Parametr `verbose_constructor` bez něj nepopíšu.

## Handout

Položky, které se do něj mají dostat (D-body, překlepy v názvech README, rozdílné chování `intro`, výchozí `verbose` a konstruktor u `assert_type_contract`), si průběžně držím a uložil jsem je. Na konci vlákna z nich sestavím dokument s odkazem na knihovnu a na soubor guidu, který se bude opravovat.

Až dávku 1 vyzkoušíš, napiš mi, zda skript prošel. Pak se pustím do dávky 2.

# Dotaz:

Super a díky moc :-)
A tedy skripty budu pouštět až zítra - dnes už je pozdě večer a moc mi to nemyslí - a tedy poprosím aby jsi pokračoval a tedy vše potřebné mi piš do chatu - dnes tedy jen už uděláme připravu a já zítra znovu vše pročtu a pustím ty skripty :-)

# Claude:

Rozumím, dnes se jen připravíme a skripty pustíš zítra. Níže je návrh dávky 2 a seznam toho, co k ní potřebuju. Nic nového teď negeneruju, ať máš zítra klidnou hlavu.

## Co jsem při přípravě našel

Při prohlídce kódu jsem zpřesnil jednu věc z dávky 1, která v ní zůstala příliš hrubá: **`exceptions_bulk_test`** hlásí nepodporovanou položku jako `AssertionError` uvnitř subtestu `unknown_item`. S `verbose=True` je to tedy jedno selhaný subtest a běh pokračuje. Naproti tomu **`bulk_test` z objektů** vyhazuje `AssertionError` mimo subtest a ukončí celý běh (D9). Dávka 1 to říká jen zkráceně a v dávce 2 to doplním do obou karet.

## Návrh dávky 2

Rozdělil bych ji na dvě, aby každá byla malá a dalo se jí věřit:

**Dávka 2: objektová rodina, tabulky čepelí a opravy z dávky 1**
1. **Objektová rodina** podle opraveného kódu:
   - při selhání konstruktoru vrací `assert_user_instance_creation` `None` a `assert_simple_object` se zastaví,
   - `assert_immutable_behavior` má nový podtest `new_value_is_acceptable` (hodnota musí být platná a odlišná od aktuální),
   - krok změny hodnoty se podrobně ukáže jen v první fázi, která ho spouští (B7),
   - `bulk_test` selhává mimo subtest (D9),
   - překryv jmen `assert_class_inheritance` (D11) a `None` jako platná hodnota (D8) jako pasti.
2. **Tabulka čepelí v kartě `assert_rule_contract`:** šest čepelí s větou, kdy se hodí volat samostatně. Z kódu ověřím `assert_rule_validate` a `assert_rule_build_exception`. Ostatní čtyři (`is_valid`, `describe`, `slots`, `param_error`) potřebují README.
3. **Čepele v kartě `assert_action`:** `assert_action_construction`, `assert_action_output` a `assert_action_raises` s větou, že konstrukce běží jen s `action_class` a `invalid_init_params`.
4. **Čepele v kartě `assert_profile`:** `assert_profile_selection` jako příklad volání samotného. Zbylé dvě čepele potřebují README.
5. **Doplnění `exceptions_bulk_test`** o nuanci výše.

**Dávka 3: exception toolkit**
6. **Karta `assert_exception_class`:** parametry (`exact_match`, `startswith`, `verbose_constructor` a další) podle README.
7. **Sekce „Čepele a atomické asserty“** na konci katalogu: tabulka atomických assertů (`assert_class_constructor`, `assert_class_inheritance`, `assert_class_interface`, `assert_function_callable`, `assert_function_raises`, `assert_exception_fields`) a nástrojů `Kwargs`, `FuncCase` a `maybe_subtest`, vždy s tím, kdy je správné volat je samostatně.

Jestli ti takhle dělení vyhovuje, nebo bys to chtěl mít v jedné dávce, napiš mi to. Doporučuju rozdělení, protože dávka 3 závisí na README, která zatím nemám.

## Co od tebe budu potřebovat

Stačí je nahrát zítra, až si odpočineš. Jde o to, abych popisoval přesně, ne podle odhadu:

| Pro | Soubor |
|---|---|
| tabulka čepelí v kartě `assert_rule_contract` | `README_TESTING_ASSERTS_RULE_CONTRACT.md` |
| čepele v kartě `assert_profile` | `README_EXTRACTOR_TESTING.md` |
| karta `assert_exception_class` | `README_CLASS.md` z `orchestrators/` |
| sekce „Čepele a atomické asserty“ | `README_TESTING.md` z `simplibs-exception/docs/testing/` |
| totéž, doplňkově | `README_FUNC_CASE.md`, `README_KWARGS.md`, `README_MAYBE_SUBSET.md` z `tools/` a `README_ASSERTS_FUNCTIONS.md`, `README_ASSERTS_CLASS.md`, `README_ASSERTS_FIELDS.md` z `asserts/` |

První tři řádky jsou nutné pro dávku 2 a 3. Poslední řádek (doplňkové soubory) zatím nepotřebuju: pokud bude `README_TESTING.md` dostatečně přehledný, vystačíme si jen s ním. Pošli ho a dám ti vědět, kolik z těch dalších je opravdu potřeba.

## Co můžeš zítra udělat

1. Pročíst si seznam změn z dávky 1 (výše v chatu) a pustit `apply_testing_tools_1.py`, nejlépe nejdřív s `--dry-run`.
2. Dát mi vědět, jestli prošel, a jestli ti u některé změny něco nesedí. Hlavně štítky „Confirmed by“: pokud o nějakém nástroji víš, že ho skutečný test už používá, opravím to.
3. Odpovědět na dělení dávky 2/3 a poslat README ze seznamu.

Handout si průběžně doplňuju (přibylo D9, D10 a čtvrtá varianta `intro` u objektů). Dobrou noc a ať ti zítra dobře myslí. 🙂

# Dotaz:

Super a díky moc :-)

A tedy pro mě je už noví den a vracím se k práci :-)

A ted yuž jsem spustil ten první skript:
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_testing_tools_1.py 
File: docs\tests\sections\section_testing_tools.md
  + status line: Confirmed by
  + shared contract: facade and verbose
  + shared contract: verbose and intro
  + differences table: new column, round_trip row
  + differences table: note under it
  + rule contract: Confirmed by
  + rule contract: constructor guard and verbose
  + action: Confirmed by
  + action: async and contradictory options
  + action: preset chain and the type options
  + alias: sample pair and async sample
  + type contract: Confirmed by
  + type contract: what the integration probe checks
  + type contract: expected_description and constructor guard
  + type contract: README links
  + validate wrapper: what it checks
  + validate wrapper: Confirmed by
  + validate wrapper: README link
  + pattern: Confirmed by
  + pattern: lists and TypeError
  + exceptions_bulk_test: unsupported item
  + profile: verbose while fixing
  + round trip: Confirmed by
  + round trip: shape
  + open questions: replace the validate wrapper line
Written: 25 edit(s) applied, 0 already in place.

Process finished with exit code 0


A nyní tedy můžeme pokračovat dále :-)

A tedy to co ti předám tak je jsou podněty ze vlákna kde jsme aktualizovali knihovny novými assert funkcemi a na konci jsem tě pořádal aby jsi mi pro toto vlákno v kterém jsme nynísepsal všechny podněty které bychom měli projít a zhodnoti - a tedy zde je tvoje odpověď:

```
Tohle kolo je uzavřené, a vstupní data se nezměnila. Všech 31 souborů z `new_asserts` jsem do balíčků kopíroval beze změny. Za vstupem přibyly jen věci okolo: nové testy, opravené testy, věty v testing README, changelogy a verze. Dokumentační vlákno tedy může počítat s tím, že asserty v knihovnách jsou přesně ty, které znáš.

Tři věci jsou ale v dokumentaci teď jinak, než byly ve vstupních datech:

- **Testing README už jsou částečně upravené.** `apply.py` skripty do nich vložily krátké věty k nové chování (exception, rules, validate, actions, serialize, object). Dokumentační vlákno je nemá přepisovat od nuly, jen na ně navázat a případně sjednotit styl.
- **Vydané verze:** exception 1.1.5, rules 0.5.1, regex 0.4.1, validate 0.4.2, actions 0.2.3, serialize 0.1.1, object 0.1.2.
- **Dvě změny chování stojí za zmínku v dokumentaci:** `assert_action` nově vyhazuje `ValueError` u kontrol, které by se tiše nespustily (R1), a názvy subtestů v `assert_round_trip` mají prefix `[anotace]` (R2).

Podněty, které bych si uschoval na další kolo:

1. **Zbylé body D1 až D11** z `CHANGES*.md` zůstávají otevřené. Neblokovaly vydání a nikdo je nerozhodl, takže patří do dalšího kola.
2. **Postup „audit → balíček → apply skript → pytest“ funguje**, a proto by stálo za to ho zapsat do guide jako standardní způsob změn napříč knihovnami. Má v sobě dvě znovupoužitelné věci: `_engine.py` (kotvené, idempotentní úpravy, `--dry-run`, zachování konců řádků) a `find_assert_usage.py` (skener volání, ve kterém se hodí přidat `--exclude`, protože složka GUIDE s kopiemi dělá šum).
3. **Skener staticky nic nedokazuje.** Vidí jen hodnoty zapsané přímo v kódu a skutečným důkazem byl až běh testů. I tohle patří do guide.
4. **Dva z mých nových testů spadly** (validate), protože jsem jejich očekávání nezkontroloval proti skutečnému chování: `ParamError` je podtyp `ValidationError` a `Annotated[int, rule]` se popisuje jako `AllOf`. Poučení pro guide: u testů nových kontrol nejdřív ověřit hierarchii výjimek a tvar složených popisů.
5. **Pravidlo pro verze není rozhodnuté.** Já jsem u zpřísnění testovacích nástrojů dával patch, protože se nemění runtime API. Ale testing helpery používají testy jiných knihoven, takže zpřísnění je pro ně prakticky breaking. Stojí za to rozhodnout (patch, nebo minor) a zapsat do guide, ideálně spolu s krátkou politikou stability testing API.
6. **Drobná nekonzistence konců řádků:** serialize má LF, ostatní knihovny CRLF, a uvnitř CRLF knihoven jsou i jednotlivé testovací soubory s LF (například `test_assert_rule_contract.py`). Engine to respektuje, ale případný `.gitattributes` nebo jednorázové sjednocení by zmenšilo šum v diffech.
7. **Datum v changelogu:** exception, rules a regex mají 2026-11-17, ostatní čtyři 2026-11-18. Je to kosmetika, ale pokud ti to vadí, jde o tři řádky.

Pokud do guide přidáš bod 2 a 5, další vlákno s novými knihovnami bude mít hotový recept na tohle kolo. Díky za spolupráci, bylo to pečlivé a dobře vedené.
```

Takže na to jsem před tím zapoměl a nyní si toho všiml - a tedy protože se to týká toho co zde děláme, předávám to na kontrolu, zdy ty věci jsou podnětné a zda z toho třeba už něco řešíme  a nebo by stálo za to to řešit :-)

A tedy nyní k tvojí minulé zprávě - s rozdělením na dvě dávky souhlas - a ted yzde jsou soubory které jsi po mě chtěl:
file:/G:/!!!PYTHON/simplibs/LIBS/01-03__RULES/simplibs-rules/docs/testing/README_TESTING_ASSERTS_RULE_CONTRACT.md
file:/G:/!!!PYTHON/simplibs/LIBS/03-01__EXTRACTOR/simplibs-extractor/docs/README_EXTRACTOR_TESTING.md
file:/G:/!!!PYTHON/simplibs/LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/orchestrators/README_CLASS.md
file:/G:/!!!PYTHON/simplibs/LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/README_TESTING.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_FUNC_CASE.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_KWARGS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\tools\README_MAYBE_SUBSET.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_FUNCTIONS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_CLASS.md
G:\!!!PYTHON\simplibs\LIBS\01-02__EXCEPTION\simplibs-exception\docs\testing\asserts\README_ASSERTS_FIELDS.md

A tedy mrkni na to zda je to takto vše co je třeba a klidně se pust do první dávky - pokud máš k ní vše potřebné - a tedy tu předávačku z minulého vlákna kde jsem rozdistribuovávali ty assert nové funkce si můžeš nechat až po těch dvou dávkách, na hzhodnocené co z toho je a co ještě stojí za zvážení či aplikaci a tedy to by pak byla třetí dávka, kterou bychom to vše dotáhli :-)

# Claude:

Čtu teď README extractoru kvůli třem čepelím profilu a zbytek karet, které budu v dávce 2 upravovat.

Skript pro dávku 2 prochází na kopii, teď si ještě kontroluju, jak výsledek vypadá, a pak ti ho předám.

Skript z dávky 1 prošel čistě, všech 25 úprav se zapsalo, díky za ověření. Dávka 2 je hotová: **`apply_testing_tools_2.py`**. Upravuje opět jen `section_testing_tools.md`. Zkoušel jsem ho na kopii po dávce 1: použije se všech 12 úprav, druhé spuštění je přeskočí.

## Soubory a číslování dávek

Soubory, které jsi poslal, stačí na dávku 2 i na dávku 3, nic dalšího nepotřebuju. Číslování bych držel takto: dávka 3 je karta `assert_exception_class` a sekce „Čepele a atomické asserty“, dávka 4 je vyhodnocení předávačky z vlákna s novými asserty.

## Co dávka 2 mění

1. **Tabulka rozdílů:** v buňce u `exceptions_bulk_test` je doplněno „inside a subtest“. Přibyly dva řádky: `assert_profile` (`AssertionError` vždy, i pro cestu v obou seznamech) a `assert_simple_object` (selhání přichází jako `Failed` z `pytest.fail`, ne jako `AssertionError`).
2. **`assert_rule_contract`:** tabulka šesti čepelí (`assert_rule_is_valid`, `_validate`, `_build_exception`, `_describe`, `_slots`, `_param_error`) s tím, co kontrolují a kdy je volat samostatně.
3. **`assert_action`:** bod o třech čepelích (`assert_action_construction`, `assert_action_output`, `assert_action_raises`). Samostatně se hodí u akce, jejíž výstup nejde pevně určit (čas, náhoda).
4. **`exceptions_bulk_test`:** nepodporovaná položka je `AssertionError` uvnitř subtestu `unknown_item`. S `verbose=True` běh pokračuje, s `False` se zastaví.
5. **`assert_profile`:** bod o třech čepelích (`identity`, `selection`, `steps`) podle README extraktoru. Opravil jsem také řádek `---` těsně pod odkazem „Back to top“, který z textu nad sebou dělal nadpis.
6. **Objektová rodina:**
   - `assert_simple_object` vrací vytvořenou instanci a při selhání konstruktoru vrací `None` a zastaví se (A15, A16),
   - „Confirmed by“ (reálné testy jen v `simplibs-logger`),
   - `bulk_test` při nepodporované položce vyhodí `AssertionError` mimo subtest a ukončí celý běh (D9),
   - nový blok „Watch for“: `test_immutability` musí dostat platnou a odlišnou hodnotu (subtest `new_value_is_acceptable`) a `InnerValue` se nerozbaluje (D7), `test_value_change` je podrobně vidět jen v první fázi (B7), `None` jako platná hodnota neprojde kontrolou `_validate` (D8), selhání jsou `Failed` a dvě kolidující jména `assert_class_inheritance` plus modul/funkce `assert_simple_object` (D11).
7. **Open questions:** u `intro` doplněna čtvrtá varianta z objektů (`{intro}{subintro}`, `object_Název::`).

## Co si nech projít

- **Sloupec „Call it alone when“ u čepelí jsou moje doporučení, ne fakta z kódu.** Platí to hlavně pro `assert_rule_describe` (jedna volání na instanci s jiným popisem) a `assert_rule_param_error` (jedna volání na továrnu). Jestli to tak v praxi děláš, nech to, jinak to rád upravím.
- **Úspora u D8:** radím `deep_check=False` a `_validate` otestovat ručně. Vychází to z toho, že kontrola `_validate` patří do hluboké fáze, ale celý důsledek jsem na kódu nezkoušel.
- **U `assert_action_construction` a ostatních čepelí akcí** popisuju jen tři, které jsou v dávkách. Zda jich je opravdu čtyři, jak jsem psal dřív, jsem nepotvrdil, proto číslo neuvádím.

## Předávačka z vlákna s novými asserty

Nechám si ji na dávku 4, jak jsi navrhl. Už teď vidím, že body 1 a 3 až 7 jsou k řešení hlavně pro guide (D1 až D11 jdou do handoutu, postup „audit, balíček, apply skript, pytest“, pravidlo pro verze patch či minor, konce řádků a data v changelogu), a dvě změny chování z ní už máme v dávce 1 (R1 a R2). Vyhodnotím je pořádně, až skončíme s dávkou 3.

Až dávku 2 pustíš a dáš mi vědět, že prošla, napíšu dávku 3.

# Dotaz:

Super a díky moc :-)

A tedy dávka 2 prošla a tedy můžeme se vrhnout na třetí :-)

G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_testing_tools_2.py 
File: docs\tests\sections\section_testing_tools.md
  + table: bulk test cell
  + table: profile and object rows
  + rule contract: the six checks as blades
  + action: blades
  + exceptions_bulk_test: how an unsupported item is reported
  + profile: blades
  + profile: blank line before the rule (it made the line above a heading)
  + object: returns the instance
  + object: bulk_test and an unsupported item
  + object: Confirmed by
  + object: watch for
  + open questions: intro in the object tools
Written: 12 edit(s) applied, 0 already in place.

Process finished with exit code 0

# Claude:

Dávka 3 je hotová: **`apply_testing_tools_3.py`**. Upravuje zase jen `section_testing_tools.md`. Zkoušel jsem ho na kopii po dávce 2: použije se všech 7 úprav a druhé spuštění je přeskočí.

## Co dávka 3 mění

1. **Obsah:** nová položka „Blades and atomic asserts“ mezi `assert_round_trip` a „Open questions“.
2. **Karta `assert_exception_class`, popis:** doplněno, že kontrola dědičnosti je brána (když selže, nic dalšího neběží) a že konstruktor a veřejné API se kontrolují jen s `deep_check`. Dřív karta tvrdila, že konstruktor se kontroluje vždy.
3. **Stejná karta, „Confirmed by“:** podle README toolkitu a jeho příkladů.
4. **Stejná karta, nový blok „Watch for“:**
   - kontrola dědičnosti jako brána (`expected_parents` bere třídu nebo n-tici),
   - fáze defaults čte jen to, co třída sama deklaruje (`exc_class.__dict__`), zděděné výchozí hodnoty se neověřují,
   - přísnost porovnání textů (výchozí je „obsahuje“, `startswith`, `exact_match`; konstruktor porovnává vždy přesně),
   - `verbose_constructor` drží konstruktorovou fázi jako jeden subtest, i když je `verbose=True`,
   - `deep_check=False` je rychlý průchod jen s dědičností a defaults,
   - vrácená instance je bez argumentů a hodí se na obyčejný test vedle volání.
5. **Opravy oddělovačů:** chybějící prázdný řádek před `---` pod kartou `assert_exception_class` (stejná chyba jako u profilu v dávce 2) a pod kartou `assert_round_trip`.
6. **Nová sekce „Blades and atomic asserts“:** úvod odkazuje na čepele popsané u nástrojů a pravidlo „sahej po fasádě, čepel samostatně jen při opravě jedné fáze nebo když fasáda případ nepokryje“. Dvě tabulky:
   - atomické asserty exception toolkitu: `assert_class_inheritance`, `assert_class_defaults`, `assert_class_constructor`, `assert_class_interface`, `assert_exception_fields`, `assert_function_callable`, `assert_function_raises`, `assert_function_valid_input`,
   - tři pomocné nástroje `Kwargs`, `FuncCase`, `maybe_subtest`.
   Na konci jsou odkazy na šest README, u `maybe_subtest` s názvem souboru tak, jak skutečně je (`README_MAYBE_SUBSET.md`).
7. **Open questions:** u bodu o chybějícím průvodci k tvorbě nového testovacího nástroje je doplněno, že jeho základním kamenem je `maybe_subtest`.

## Co si nech projít

- **Sloupec „Call it alone when“ je opět moje doporučení.** Jediné, co z README opravdu vyplývá jako „často“, je `assert_exception_fields` na instanci, kterou vrací `assert_exception_class` nebo `assert_function_raises`. U ostatních je to „při opravě jedné fáze“.
- **U `FuncCase` píšu, že patří jen k `exceptions_bulk_test`.** Vychází to z naší konvence jedna obyčejná kontrola na každý raiser, ne z omezení nástroje (README ukazuje i samostatné `.run_test`).
- **Dvanáct polí** jsem vyjmenoval podle README, ne podle kódu `assert_class_constructor`, který jsem neviděl.

## Co zbývá

Tím je katalog nástrojů projitý. Zbývá dávka 4, tedy vyhodnocení předávačky z vlákna s novými asserty. Dá se do ní vejít i závěrečný handout. Až dávku 3 pustíš, dej mi vědět a pustím se do ní.

# Dotaz:

Super a tedy třetí dávka také prošla bezezměny:

G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_testing_tools_3.py 
File: docs\tests\sections\section_testing_tools.md
  + table of contents: new section
  + exception class: what it tests
  + exception class: Confirmed by
  + exception class: watch for
  + exception class: blank line before the rule
  + new section: blades and atomic asserts (and a blank line before the next rule)
  + open questions: building block of a new tool
Written: 7 edit(s) applied, 0 already in place.

Process finished with exit code 0

a tedy nyní uděláme závěrečné vyhodnocení a handout pro další vlákno a případně i skript kdyby stálo za to něco upravit už zde.

S tím že v přísštím vláknu mám v plánu začít tak, že tě nechám porjít celou knihovnu a vpysta všechny pravidla na kterých jsme se v guide domluvili jako krátké jednořádkové věty, pod kterou bude i vždy odkaz na část z guide který se této části věnuje a vysvětluje ji - a tedy tím získám výcuc všeho coguide popisuje ve velmi stručné podobě, a tedy budu si ji moci tak přeščít bez toho abych procházel celý guide - a zhodnotit zda mě při tom nenapadne něco co jsem plánoval pozměnit a jen na to v tom návalu práce a nezapoměl - a záároveň to bude něco co pak budeme moci možná použít i pro hlavní readme - které by mohlo sloužit i jako takový heslovitý souhrn všech pravidle s odkazy na to kde jsou rozbírané - a seřezené podle okruh.

A tedy toco nás čeká je pak vytvořit i klasické readme pro src složku a ted yzde by mě zajímalo jak toto uchopit zda  vdoc jen udělat src složku a v ní budou popisy kodu a logik složky src, a nebo něja jinak - přeci jenom tato knihovna se od ostatních liší v tom že zde docs složka neslouží jen k popisu src části ale jako zdroj dat tedy aktivní část samotné knihovny - a tedy přemýšlím jak to uchopit, takže i nad tím se můžeme zamyslet :-)

Dále pak plánuji že ještě před vydáním guide, projdeme všechny knihovny které máme a  ty mi je budeš finalizovat podle guide receptů - a při tom nejlépe poznám co je potřeba doplnit, která pravidla jsou třeba přiliš vytažená a pak při práci ne až tak praktická a případně na co jsme zapoměli - a tedy to pak bude pro gide skutečná zkouška po které už bude hotový a dobroušený do konečné podoby :-)

Takže guide má ještě před sebou dlouhou cestu, ale ta hlavní část kdy ho tvoříme se pomalu blíží ke konci a pak už bude jen ladění vytvořeného obsahu :-)

A třeba do předávačky jako body které už vím že bych chtěl udělat jinak, tak například z gitignore odebrat __NEW__ a i zmínky z readmes o něm - jde o to že to je přežitý koncept a už se k němu nebudu nikdy vracet a ted yzbytečně zde jen mate.

Další věc co mě napadla, je že při vytváření základního prostředí v knihovně do __DOC__ vložím i manulál pro uploud. A je pravděpodobné že až dokončíme tento dlouhý maratov, který dobíháme v tomto vláknu přibudou i další nápady co by v úvodu mělo do složky __DOC__ být vytoveřeno - zatím jsem tey neměl prostor na to si o tom pořádně popřemýšlet.

A tedy oba dva tyto body jsou naprosté drobnosti - ale právě to e to co bych si v tom závěrečném dožehlování chtěl udělat - tedy beru to tak že nejprve jsem tesali hrubé obrysi, pak jsem vytvřili celé dílo, kde tdy tímto a příštím vláknem na něm končíme, a pka už jen budeme dílo ladit a dohlazovat detaili - a tedy podrobovat ho zkouše fukčnosti a smysluplnosti všech požadavků během konečného zažehlování všech existujících knihoven, a tedy jejich povýšením na verze začínající 1.

A tedy až teprve po tom vydáme i guide a po něm i nový anorch který budeve svém jedniném - hlavním readme popisovat stručně všechny knihovny včetně guide knihovny a bude poskytovat internenotvé odkazy na jejich pypi a github :-)

a teydy v tu chvíli bude simplibds kompletní a připrvený na to jít hrdě do světa - a tedy veškeré další rozšiřování o nové knihovny pak už bude vytvářeno čistě na základě tohoto guidu :-)

S tím že jen na okraj co mě včera ještě napadlo - že mi vlastně tento guide otevírá i cestu tak abych ti ho ukázal a a poprosil tě aby js i mi něco podobného připravil i pro jiný jazky v kterém budu pracovat na něčem jiném - a tedy všechny ta dolouhá práce (guide uzuž s epodle mě věnujeme intenzivně 10 dní) se zůročí v to, že z něj budeš moci našíst hodně dat o mě a tom jak se mi dobře programuje a to co z toho bude dávat smysl si přenést i do jiného jazyka  - a tedy i jiného jazyka pak už nebudeme muset jít touto cestou, kde zde nejprve vzniklo asi 25 knihoven a pak na jejich základě jsem dělali gude tak aby další už byli rychleji hotové a v požadované podobě - a tedy v jiných jazycích - pokud nejprve budeme mít gude pro psaní kodu a až pak začneme psát kod, tak positově mi příjde že tato cesta bude velmi přímá a rychlá, protože nebudu muset je znovu a znovu definovat a ukazovat kody tak aby jsi si z nich můj styl mohl odvést - a tedy tím že jsem udělali tento huide si otevíráme dveře proto aby všechno osttaní a to i včetně práce na jiných jazycích byla snadnější a zároveň i rychlejší při své realizaci - a tedy udělali jsme si základ toho co v příštím jazyce budeme tvořit jako první a pak to jen podle praxe upravovat - a to je podle mě hodně cené :-)

Takže super a moc díky, a tedy zde ještě pár ýápisků které mi do toho handoutu také zapiš ať je mám někde zaznamenaný a nemám je jen po papírkách:

* zkontrolovat zda máme i terminálový příkaz kde bych zadal adresu a pro veškerý obsah složky z této adresy by se vytvořil zip skrze ten náš skript který jsem si pro zipy vytvořili  - a tedy je to alternativní cesta k tomu samotnému skriptu který se momentálně umistuje do __DOC__/_tools a který složýí k tomu že se umístí do nějaké složky a vní se sputí - což je pro mě preferovaná metoda protože mám rád tuto ruční práci, kde fizicky jen umístím někam soubor a pak ho v pycharm jen spustím a tedy nepotřebuju psát do terminálu písmenka - která budou předávat pžžíkaz a k němu cestu  - pracovně je to tak pro mě mnohem praktičnější cesta, než terminálový příkatz - ale zase to je asi tím že jsem dislektik a nerad píši terminálové příkazy protože mohu udělat překlep a je tedy více stresující pro mě psát terminálový příkaz kde záleží na každém písmenku tak ayby bylo správně - než jen překopírovat někam soubor a spustit ho jedním kliknutím a pak ho jednoduše smazat - tedy nulový prostor na to udělal jakoukoliv chybu a tedy dokonale to tak zapadá do logiky dislectick fiendly přístupu :-)
* Ale zase pro jiné je určitě rterminálový příkaz lepší, právě že jsou zviklí že vš píší přes terminálový příkaz a tedy nedělají chyby které by pak znamenali že ho musí psát znovu a znovu - takže bych rád aby i pro ně zde byla tato poro ně přirozená cesta - a tedy to je za tou myšlenkou zkontrolovat zda pro to terminálový příkaz máme :-)
* pak co jsem si napsal vzhledem k tomuto kodu, kde pro hlavní výjimku jsem použitli třídu errors - což jsem ted yzatím nechal protože to není nějak podstatné - ale určitě budu tuto složku přepisovt na exceptions, protože ve všech knihovnách to tak mám, že exceptions je složka pro třídy výjimek, a validations je pak složka pro validační valide a raise funkce - a tedy to že zde jsme použili slovo errors, které mi jako dislektikovy nepříjde dobré, protože je nejednoznačné a vejde se pod něj cokoliv co je chyba - mi i příjde že to v guide asi není dobře podchycené že přirozeně jsi zde zvoli slovo errors a tedy nedostal jsi tuto infomraci vččas - ale jak píšu toto není něco co bychom měli nyní řešit, ale je to právě už na část jemného dolazování kdy si tedyna tomto vnějším projevu založeném na našem guide budeme ladit tyto drobné detaily které takto vyplují :-)


A tedy k tomu se váží i ty body z vlákna kde jsem rozdistibuovávali assert nové funkce co jsem ti dal sem do toho dotazu.

Takže to co bych si představoval, že bychom mohli udělat velký předávací handout, kde by toto vše bylo podcycené - tedy nejprve to že budeme dělat ten stručný seznam všech pravidle roztříděnýc podle okruhů a odkazující na ty soubory které se jim pak věnují podrobněji - to bude hlvaní ukol a i příprava na hlavní readme :-)

A pak soupis všech podnětům kterým stojí za to se věnovat a které jsem zde zmínil, s tím že do chatu mi pak napiš co vše už je pořešené a není třeba řešit - to mi tedy do handoutu nepiš ať nás to nemate :-)

a tedy dopiš a projdi i toto vlákno a všechny podně ty z něj, tak abychom měli ucelený seznam všech podnětů pro to další vlákno které by mělo řešit .-)

A tedy pak i samotný plán, že nejprve dotáhnout toto a pak se pustit do povíšení všech knihoven na varinatu 1 a tedy to bude zahrnovat že každá tato knihovna bude vyhovovat pravidlům a ted ytím je i sjednotíme - tak trochu si říkám že když máme guide  aty jsi mi schoopný tvořit rovnou opravné skritpi bude stačit poslat v jednom zipu guide a v druhém obsah knihovny a nechat tě vše zkontrolovat a pak vypsat co vše není podle guide a mělo by se opravit - a to právě bude ta nejvíce cená část že na tom poznám zda guide je skutečně dobře napsaný a nenabízí mi změny které bych nechtěl - a ted ypo té už jen vytvoříme skript  - podobě jako při rozdistribuování assert nových funkcí - ted yskript který nejen vše opraví ale i zapíše changelog a pyproject a po jeho spuštní budeme moci knihovnu rovnou i vydat - takže tak nějak doufám že tato záverečnýá práce nad všemi existujícími knihovny bude velmi zajímavá a příjemná :-)

A tedy zmiň i to že až pak je ideální čas na vydání guide ve verzy 0.1.0 a po té zkusim čistě na jeho základě vytvořit dvě tři nové knihovny které mám v plánu ještě udělat a pokud vše bude k mé spokojenosti guide se po té povýší na verzy 1.0.0 a stejně tak i simplibs-anorch který bude takovou závěrečnou třešničkou na dortu :-)

a tedy toto vše bych v tom handoutu chtěl mít - takže klidně z tohoto pohledu může být i delší a můžeme se tedy už soustředit hlavně na něj - přeci jenom v tomto vláknu dokončujeme celou jednu velkou etapu :-)

A tedy ještě jsem si vzpoměl - že jem chtěl i ověřit zda si předáváme i instrukce jak spolu pracovat a i instrukce o mě . co si normálně předáváme jen v handoutech tak aby jsi věděl jak ideálně se kmnou komunikovat a co mi vyhovuje za zacházení tak aby naše spolupráce byla dobrá a produktivní - a ted ymyslím že toto máme - minimálně v nějaké podobě - ale právě tím že zatím jsem neměl čas si ani pořádně a vklidu vše projít a spíš má pocit že do teď sjem běžel maraton, kde jsem neměl prostor na více než další krok - tak vlastně ani nevím co vše máme a vjaké podobě - i když jsem se to snažil sledovat ale právě za toho běhu a to vše je potřeba udělat i v klidu  - a tedy to je to co nás v těh dalších vláknech čeká - a tedy tím prvním prvě bude to heslovité zmapování všech pravidle - které mi ušetř to že nebudu muset pročítat všechny guide ale jen tak kde mi pravdilo příjde nedotažené a nebo dostanu z něj nějaký impuls na změnu - a tedy to je ten nejdůležitější úkol na to další vláknuo s kterým začneme a pak se budeme věnovat všem podnětům které si přeneseme - dotáhneme i hlavní readme a changelog, tak aby se dala vydat verze 0.1.0 - nebo jsme byli na ni připraveni - a tedy až po tom bnudeme dělat udit dřívějších knihoven a postupovat podle nastíněného plánu :-)

A tedy poprosil bych tě v první řadě o tento komplexní handout a do cahtu napiš to co tam není protože už to je pořešené - to jen abych věděl, a pak i to co bych ti měl vše předat do nového vlákna kromě toho handoust tak aby jsi měl všechny data které budeš potřebovat pro tu další práci :-)

# Claude:

Sestavuju teď závěrečný handout. Ještě si před tím ověřuju, co zůstává otevřené v `README_GUIDE_TESTS.md`.

# Dotaz:

Super a díky moc :-)

a tedy povedlo se nám během toho vyčerpat free kredit - a tedy už je zase obnovený, takže tě poprosím zda by jsi mohl navázat a pokračovat dále :-)

A tedy ještě jsem si vzpoměl že jsem tě chtěl požádat abys mi do těch budoucích podnětů i zapsal kontrolu zda máme ppopis historie pro simplibs mikrosystém a jejího vývoje  - tedy jen něco co popisuje to proč vznikl za jakých okolností a co je jeho msylsem  - tedy myslím že něco takového máme, ale rád bych se tomu ještě pak věnoval, tak aby zde bylo vše co vím jen zatím já - tedy celá historie nějak stručně zapsaná  - a důvodem je řže toto je také podstatná informace pro pochopení celého systému - možné ne tak hodnotná ale jako doplněk také cenné a tedy rád bych se až bude více času i tomuto věnoval tam mi to tam připiš prosím taky :-)

# Claude:

Handout je hotový: **`HANDOVER_guide_next_thread.md`**. Je postavený podle šablony `HANDOVER.md.tmpl` z tvého guidu (jak pracovat, kde jsme, co je rozhodnuto, co je otevřené, co dál, co přiložit, co nebylo viděno). Skript jsem nepřipravoval: všechno, co zbývá, jsou rozhodnutí nebo drobnosti, které sis chtěl dohladit později.

## Co v handoutu je

- **Hlavní úkol dalšího vlákna:** stručný soupis pravidel celého guidu, jedna věta na pravidlo, pod ní odkaz na kapitolu, seřazeno podle okruhů. Slouží ti ke kontrole bez čtení celého guidu a jako základ pro heslovitou část hlavního README. Navrhuju dělat ho okruh po okruhu.
- **Tvoje drobnosti:** odebrání `__NEW__` (našel jsem přesná místa: tři řádky v `README_GUIDE_STRUCTURE.md`, `.gitignore.tmpl` a `EXCLUDED_FOLDERS` v zip šabloně), přejmenování `errors` na `exceptions` a nové pravidlo do kódového guidu (to tam opravdu chybí, proto jsem zvolil `errors`), návod k nahrání do `__DOC__` a terminálový zip příkaz.
- **Ověřil jsem, co dnes máme:** CLI umí jen `new` a `check`, zip dělá jen skript v `__DOC__/_tools`. `MANIFEST.toml` jiné starter soubory do `__DOC__` neukládá a release guid vznikl z tvých poznámek.
- **Historie simplibs:** samostatný text jsem v guidu nenašel, takže je v handoutu jako úkol s návrhem krátkého rozhovoru. Část může být v bloku About hlavního README.
- **Rozhodnutí s možnostmi, doporučením a výchozí volbou:** pravidlo pro verze testing nástrojů, README pro `src` a role `docs`, výchozí `verbose`, nejednotné názvy testing README a zip příkaz.
- **Body D1 až D11** jako tabulka s doporučeními, k řešení při auditu knihoven.
- **Předávačka z vlákna s asserty:** body 2 až 7 jsou rozdělené do guidu a auditu. Konce řádků mají šablonu `.gitattributes` už v guidu, v auditu stačí ověřit, že ji knihovny mají.
- **Plán:** soupis pravidel, drobnosti, README a changelog, audit knihoven, guide 0.1.0, 2 až 3 nové knihovny z guidu, pak guide 1.0.0 a `simplibs-anorch`. K tomu myšlenka o přenosu stylu do jiných jazyků a kontrola předávání pokynů o spolupráci. Pokyny o spolupráci už guide obsahuje (`README_GUIDE_COLLABORATION.md`, šablony předávačky a první zprávy), v klidu je tedy půjde jen projít.

## Co už je pořešené a v handoutu není

- Všechny tři skripty katalogu prošly bez změn.
- Obě změny chování z předávačky (`ValueError` u `assert_action` a prefix `[anotace]` u `assert_round_trip`) jsou v katalogu od dávky 1.
- Opravy odkazů na README, překlep „WARPER“ jen odkazem, chybějící prázdné řádky před `---`, zastaralé řádky o `verbose` a `intro` a o `assert_validate_wrapper`.
- Rozdistribuování nových assertů do knihoven a jejich vydání.
- U D4 je opravený text guidu a v katalogu je už věta o D6. Zbývá jen rozhodnutí o změně kódu.

## Co předat do nového vlákna

1. **Handout** jako první zprávu.
2. **Čerstvý zip `docs` guidu** z tvého disku. Ten, který mám, je před třemi skripty. `src.zip` jen když se bude řešit README pro `src` nebo přejmenování `errors`.

Jedna věc k ověření: v handoutu píšu, že plán „guide 0.1.0 po auditu knihoven, pak 2 až 3 nové knihovny, pak guide 1.0.0“ **přepisuje** tvůj dřívější plán, že se guide vydá v 1.0.0 až po všech knihovnách na 1.0.0. Pokud jsem to pochopil špatně, dej vědět a upravím to.

# Dotaz:

SUper a díky moc :-)

A tedy vypadá to že máme ještě trochu kreditu a tak ho využiji na to že se zeptám, zda máš vše co potřebuješ aby jsi mi dodefinoval logiku pro terminálovou podportu pro zip soubory - tedy asi by stačilo něco jen kam se zadá adresa a pro vyřízení by se použil stejný proces jako u zipu, tedy vylučovali by se ty samé prvky - tak nějak mi příjde že by to mohlo být jen pár nových souborů, a tedymi to nejprve zhodnoť a možná kdyby jsi nic nepotřebovala a bylo to jen pár souborů, tk klidně i rovnou udělej dácku pro create files, která by mi potřebné soubory vytvořila :-)

# Claude:

Přečtu si nejdřív zip šablonu a stavbu CLI v `src`, abych věděl, jestli mám všechno potřebné.

Skripty se aplikují čistě, teď zkouším, jestli příkaz `zip` opravdu dělá totéž co skript v šabloně.

Měl jsem všechno potřebné, takže jsem příkaz rovnou dopsal. Je to **`simplibs-guide zip <složka>`** (nebo `python -m simplibs.guide zip <složka>`). Zip skript v `__DOC__/_tools` zůstává hlavní cestou, příkaz je alternativa pro ty, kdo píšou do terminálu.

Ověřil jsem to na zkušební složce. Příkaz zabalil přesně stejnou pětici souborů jako skript ze šablony (`.git`, `.venv`, `__DOC__`, `__NEW__`, `__pycache__`, `build`, `*.egg-info`, `*.zip`, `.env`, `.coverage`, `Thumbs.db` a `_create_files*` jen v kořeni zůstaly venku). `--dry-run` nic nezapíše, špatná cesta i cesta ke složce místo zipu končí srozumitelnou chybou a zip se nikdy nebalí sám do sebe.

## Dvě části

Pořadí je důležité: nejdřív rozříznout dávku, pak pustit skript, protože ten importuje nové soubory.

1. **`new_zip_command_batch.txt`** má 18 nových souborů. Všechny leží pod `src/simplibs/guide/`:
   - nová doména `logic/archive/` s funkcí `archive_folder`, typem `ArchiveReport` a malými soubory pro seznamy vynechaného (`EXCLUDED_FOLDERS`, `EXCLUDED_FOLDER_PATTERNS`, `EXCLUDED_FILE_PATTERNS`, `EXCLUDED_ROOT_FILE_PATTERNS`), `is_excluded_folder`, `is_excluded_file` a `collect_archive_files`,
   - `_validations` se dvěma kontrolami (složka existuje, zip není cesta ke složce) a dvěma raisery s chybami `GUIDE_ARCHIVE_FOLDER_MISSING_ERROR` a `GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR`,
   - `cli/_helpers/run_zip_command.py` a `cli/_helpers/format_archive_report.py`.
2. **`apply_zip_command_1.py`** udělá 13 malých úprav existujících souborů. Prošel jsem ho na kopii, všech 13 se použije a druhé spuštění je přeskočí:
   - `build_parser.py`: import a nový podpříkaz `zip` s volbami `folder`, `-o/--output` a `--dry-run`,
   - `cli/_helpers/__init__.py`: dva importy a dva řádky v registru,
   - `cli/__init__.py`: dvě věty v poznámkách,
   - `logic/__init__.py`: řádek `archive` v registru a ve vrstvení,
   - kořenový `__init__.py`: import, `__all__` (`archive_folder`, `ArchiveReport`) a dva řádky v tabulce poznámek.

## Jak příkaz funguje

- **Výchozí zip:** `<jméno složky>.zip` v aktuální složce, tedy tam, kde zrovna stojíš. `-o` ho dá jinam. Pokud ho pustíš uvnitř balené složky, zip se do ní uloží a příště se nezabalí (pokrývá ho `*.zip`).
- **Co se vynechává:** stejné seznamy jako ve skriptu v šabloně. Jsou tam tedy i `__NEW__`. Až `__NEW__` odebereš z `.gitignore`, změní se na dvou místech (šablona a `EXCLUDED_FOLDERS.py`).
- **Bez dotazu:** příkaz se na nic neptá, protože vytváří jediný nový soubor, a zip stejného jména přepíše jako skript.

## Co zbývá a není v dávce

- **Test, který udrží seznamy stejné** (šablona `create_code_zip.py.tmpl` a nové konstanty), a testy pro `archive_folder` a příkaz. Vlákno pro testy ještě zbývá a zrcadlová struktura `tests/` už v dávce není. U šablony se už o shodě s `.gitignore` píše, že ji hlídá test, takže tenhle test půjde napsat stejným způsobem.
- **Dokumentace:** zmínka příkazu v `README_GUIDE_STRUCTURE.md` (tam, kde se mluví o zip skriptu) a v README knihovny, plus položka v CHANGELOGu. Do handoutu k tomu přidám jednu řádku, ať to nezapadne.
- **Kontrola `.gitignore`:** pokud nemá `*.zip`, bude zip uvnitř knihovny vidět v `git status`.

Dej vědět, až dávku pustíš a otestuješ.

# Dotaz:

Super a tedy rovnou tě porosím i o testy které budou tedy zrcadlové struuktuře v kořenové složce tests :-)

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



