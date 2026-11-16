# Dotaz:

Ahojky :-)
Pracujeme spolu na mikroknihovním systému simplibs a tedy nyní pracujeme na jeho guide :-)
a tedy i na něm už pracujeme asi v 7 vláknu a tedy nahraji ti záznam konverzace z posledního vlákna, pak handout který ji mi vytvořil a handout který jsi mi napsal abych ti zde také poslal pak zip z docs složky (v src zatím nic není) a tedy pak zip s readme všech knihoven co máme - ten jen aby jsi přibližně viděl objem a zaměření knihoven .-)

S tím že počítám že tím že v minulém vláklnu jsme skončili před chvilkou tak se zde asi rychle vyčerpá kredit už jen čtením - ale to nevadí, večer se obnoví a navážeme a pbudeme pokračovat dál, takže vyčerpání free kredtiut je očekávané, a vlastně ti to i nyní nahrávám tak aby se ten zbytek už započítal do načítání dat v tomto vláknu a až se obnový měli jsme tak už nějakou přípravu, a o to více kreditu k dispozici po obnově :-)

S tím že hlavní je tedy ten dandout - ale můžeš si přešíst i to vlákno minimálně asi poslední 2-3 dotazy aby jsi věděl kde njsem skončili - ale zase není ten text není zase tak dlouzhý tak možná můžeš ten záznam chatu si přečíst celý - a tedy hlavní je zip s docs soubory a zi s readme knihoven asi si jen ulož a nevím zda ho vůbec potřebuješ - neřekl jsi si io něj, tak to nechám na tobě, podívat se můžeš - stejně pracujeme s tím že nyní si kredit tímto vyčepráme tak je to si jedno - ale jen aby jsi věděl že toto jsi po mě nechtěl tak je to trochu navíc :-)

a ted yzde jsou všechny ty soubory:

file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/08_final3/předat/chat.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/08_final3/předat/docs.zip
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/08_final3/předat/HANDOUT_3_FINAL_GUIDE%20(1).md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/08_final3/předat/HANDOUT_5_DOCS_UPDATE.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/08_final3/předat/READMES.zip

# Claude:

Ahoj :-) Nejdřív se podívám na záznam z posledního vlákna a na obsah obou zipů.

Ahoj :-) Všechno jsem načetl a mám jasno, kde jsme skončili. Nahrávání nic nezkazilo, dokonce se hodí.

**Co jsem četl**
- Oba handouty (`HANDOUT_5_DOCS_UPDATE.md` a `HANDOUT_3_FINAL_GUIDE`) jsem prošel celé.
- Z `chat.md` jsem přečetl konec. Poslední dva dotazy byly: kolik souborů přiložit do nového vlákna a jestli je Handout 3 ještě aktuální. Verdikt zněl: předat, ale s krátkou poznámkou, že oddíly 1 a 2 jsou přepsané a oddíly 6 až 8 patří do auditu knihoven, ne do docs vlákna.
- Zipy jsem jen vylistoval. `docs.zip` má 76 souborů (handout píše 55, takže jich přibylo nebo se do zipu dostalo něco navíc, ověřím při kontrole). `READMES.zip` má 21 souborů, asi 450 kB. Obsah jsem neotevíral, rozsah vidím a víc teď nepotřebuju.

**Jak chápu aktuální stav**
- Rozhodnutí z Handoutu 3, oddíl 3, čekají na zapsání do guide kódu.
- Hlavní kroky jsou:
  1. Kompletní kontrola `docs/`, tedy odkazy a kotvy (podtržítka v kotvách se zachovávají), tón, zbytky ve starých formulacích a rozpory mezi guidy.
  2. Přepis guide kódu.
  3. Úvodníky a briefy.
- Další skript bude mít číslo 8, další dávka číslo 02.
- Pracovní zásady beru z handoutu: česky, klidný tón, jedna věc a nejvýš jedna otázka v odpovědi. Změny dodám jako `apply_*.py` s `--dry-run`, nové soubory jako číslovanou dávku.

**Co navrhuji jako první krok**
Spustím kontrolu odkazů a kotev nad čerstvým `docs.zip` a pošlu ti přehled: co je rozbité, co je falešný poplach a co je třeba rozhodnout. Pokud mezitím přijde vyčerpání kreditu, nevadí. Tuhle část mám připravenou a navážeme večer.

Pokud nic neřekneš, začnu právě tímhle.

# Dotaz:

SUper a parádní - a tedy nečekal jsem že nám to takto projde a že budeme mít ještě i kredit na něco dalšího - ale paráda a když je tak ho využijeme a ted ypoprosím tě aby jsi pokračoval dál a tak jak navrhuješ, a tedy rovnou i pro mě nakonec vytvoř plán pro toto vlákno tak abych měl lepší představu o tom co nás zde všechno čeká :-)

# Claude:

Jdu na kontrolu odkazů a kotev nad čerstvým zipem.

Kontrolu jsem pustil nad čerstvým `docs.zip`. Níže je přehled a pak plán vlákna.

## Výsledek kontroly

V zipu je 59 souborů. To odpovídá handoutu: 55 souborů guide plus dva vnořené zipy a dva `_create_code_zip.py`, které s obsahem guide nesouvisejí. Zkontroloval jsem 580 odkazů mimo ukázky README. Skript hlásí 49 rozbitých, ale **9 z nich je falešný poplach**:

- Čtyři odkazy v šablonách helper README mají záměrně zástupný text `<anchor-of-this-area…>`.
- Jeden je `…` v ukázkové tabulce.
- Čtyři kotvy `#48-srcsimplibsimport` jsou v pořádku. Můj skript při kontrole vyhodil z nadpisu `<IMPORT>`, GitHub to tak nedělá. Spolu s deseti dalšími je to jedna chyba na straně nástroje, ne na straně guide.

**Skutečně rozbitých je asi 40.** Tvoří je několik skupin:

| Skupina | Kde | Poznámka |
|---|---|---|
| Staré složky `code_guides/`, `tests_guides/`, `readme_guides/…` | hlavně `STRUCTURE` (zhruba 12 výskytů), jednou `RELEASE` | tady jde hlavně o hromadné přepsání |
| Verzované názvy `…_CODE_3`, `…_MAIN_README_1`, `…_WORKFLOW_1` | sekce kódu, `HELPER_READMES`, hub testů | vzniklo při přejmenování |
| Neexistující `README_GUIDE.md` (3×), `README_GUIDE_PROJECT.md`, `check_links.py`, `check_docs.py` | `CODE`, `MAIN_README` | ty čekají na rozhodnutí, ne na opravu |
| Špatná cesta v kapitolách `STRUCTURE` | `…_CODE.md#133-what-the-assistant-returns` | kotva nejspíš existuje, jen odkaz míří na starou složku |
| Různé | `../examples/` v `HELPER_READMES`, `AUDIT_MAIN_READMES.md` | ověřit jednotlivě |

## Další měření

- **Konce řádků:** všechno v `docs/` je LF, tahle položka z checklistu je splněná.
- **Tón** (*must / never / always / only*) vyšel stejně jako v handoutu. Nejvíc je v guide kódu (12/11/7/61) a v `STRUCTURE` (8/11/2/33). Dodatečně jsem naměřil `MAIN_README` na 7/6/1/17 a `HELPER_READMES` na 1/3/1/13.
- **Staré formulace:** `.template` a `_old/` už nikde nezbývají kromě samotného odkazového textu v `STRUCTURE`. Guide kódu ale pořád v kap. 14.2 mluví o `<PLACEHOLDER>`. Totéž říkají komentáře v šablonách `init`, `rule` a dalších.
- **Zbytky v hlavičkách:** Workflow má stále „Moved to the structure guides“ a je v `collaboration/`. Šest guide má 🟡 s číslem kola.

## Plán vlákna

| # | Krok | Výstup | Pozn. |
|---|---|---|---|
| 1 | **Odkazy a kotvy**: opravit skript (kotva z celého nadpisu, podtržítka zůstanou), pak přepsat staré složky a verzované názvy | `apply_links_8.py` | 40 odkazů, jeden skript, vyzkouším na kopii |
| 2 | **Rozhodnutí o neexistujících cílech**: `README_GUIDE.md`, `README_GUIDE_PROJECT.md`, `check_links`, `check_docs` | krátká otázka, pak opravy | `README_GUIDE.md` vznikne až v kroku 7 |
| 3 | **Nesrovnalosti mezi guidy**: sekce o `test_architecture.py` ve `STRUCTURE`, kap. 14.2 a komentáře šablon kódu (`TODO(simplibs)`), status Workflow, Workflow a COLLABORATION si odkazují navzájem | `apply_consistency_9.py` | |
| 4 | **Fakta na více místech**: verze Pythonu, `fail_under`, verze Actions, názvy chyb | tabulka rozdílů, pak skript | nejdřív jen měřím |
| 5 | **Tón**: změkčit, přidat *kdy ne*, formulovat checklisty jako „zkontroluj, jestli“ | po jednom guide, nejdřív `STRUCTURE` a `RELEASE` | největší část, po malých dílcích |
| 6 | **Guide kódu** podle Handoutu 3 (2.1, 2.5, 2.6, 3.5, 4.2, 4.4, 5.1, 5.2, 6.4, 7.7, 10, šablony, 14.2) | dávka `code_batch_02.txt` + skript | nejdřív potvrdit body 1 a 10 z oddílu 4 handoutu |
| 7 | **`README_GUIDE.md`**, úvodníky, briefy a tabulka „balíčky pro vlákno“ | nové soubory | až po kroku 6 |
| 8 | **`RELEASE` doplnění** rozhodnutí 5a (tag, PyPI, zprávy commitů) a ověření, že nic nechybí ze starého `README_GUIDE_PROJECT.md` | skript | |
| 9 | Závěrečný běh kontroly a krátký handout pro další vlákno | handout | |

Mimo vlákno zůstávají `src`, README (galerie, lehká karta atd.), druhý pilot testů a audit knihoven před 1.0.0.

**Doporučené pořadí:** 1, pak 2, pak 3 a 4. Tón a guide kódu (5 a 6) jsou největší dílky, takže je nechám na dobu, kdy se kredit obnoví.

Nejdřív by mělo smysl vyřešit krok 2, protože určuje, kam se odkazy přepíšou. Navrhuji tohle:

- `README_GUIDE_PROJECT.md` už neodkazovat, protože je nahrazený guide struktury a vydání.
- `README_GUIDE.md` zatím ponechat jako plánovaný cíl a odkaz označit jako „dočasně čeká“.
- `check_docs` a `check_links` v textu nahradit jedním názvem, `check_docs.py`.

Když neřekneš nic, použiju tohle doporučení a pustím se do skriptu `apply_links_8.py`.

# Dotaz:

Super a parádní a tedy až teď mi to tu hlásí posledních 10% kreditu, což je neuvěřitelný a moc super - a tedy klidně pokračuj tak jak navrhuješ, a uvidíme kam až se dostanem :-) :-) :-)

# Claude:

Pokračuju. Nejdřív se podívám na přesné řádky, které budu přepisovat.

Mám všechny kontexty. Píšu `apply_links_8.py` a zkouším ho na kopii: `--dry-run`, ostrý běh, druhý běh a pak znovu kontrola odkazů.

Počty výskytů ve `STRUCTURE` jsem odhadl špatně (5, 4 a 3 místo 2, 1 a 1). Skript to zachytil a nezapsal nic, tak jak má. Opravuji počty.

Zbývá jedna chybějící oprava (`CODE:141`) a tři odkazy na `README_GUIDE.md`, které čekají schválně. Doplňuji pravidlo.

# Dotaz:

SUper a díky moc :-)

A tedy jak jsme očekávali tak během té poslední odpovědi se úspěšně vyčerpal zbytek kreditu - a ted yten už je zase obnovený, a ted ynejprve zkontroluj, zda jsi ji stihl dokončit  - a kdyžtak ji tedy dokonči - a pak klidně pokračuj dál, tak jak to máš vymyšlený :-)

# Claude:

Krok 3 jsem změřil, zatím nic neměním. Výsledky jsou menší, než ukazoval handout.

**Co z handoutu platí a co ne**

| Bod z handoutu | Skutečnost v zipu | Návrh |
|---|---|---|
| `STRUCTURE` nemá sekci o `test_architecture.py` | Je v tabulce na řádku 476 (kdy se vytváří), ale nemá vlastní popis. Podrobnosti jsou v guide testů. | Doplnit dvě až tři věty s odkazem na guide testů. Nic víc, jde jen o to, co guide struktury říká o souboru. |
| Kap. 14.2 guide kódu tvrdí, že šablony mají `<PLACEHOLDER>`, ale platí `TODO(simplibs)` a tokeny | Platí jen napůl. Šablony **kódu** i **README** opravdu používají `<PLACEHOLDER>` a komentář nahoře. `TODO(simplibs)` a tokeny `@@…@@` mají šablony **testů** a struktury. `STRUCTURE` na řádku 46 dokonce vysvětluje, proč README používá `<PLACEHOLDER>`. | Neměnit šablony, jen upravit větu v 14.2, aby říkala, který druh šablon používá který způsob (viz otázka níže). |
| Status Workflow „Moved to the structure guides“ | Soubor je v `collaboration/`. | Přepsat na „Moved to the collaboration guides“. |
| Workflow a COLLABORATION si odkazují zpět navzájem | Je to tak: Workflow odkazuje zpět na COLLABORATION a COLLABORATION na Workflow. Nadřazený hub chybí. | Nechat, až do kroku 7 (`README_GUIDE.md`). Pak odkaz v COLLABORATION přesměrovat na hub. |

Ve zbytku guide je ještě jedenáct hlaviček s „🟡 round N“ nebo „Provisional“. Ty patří na konec vlákna do úklidu zbytků (oddíl 7 handoutu), ne teď.

Jedna otázka, protože určuje, co napíšu do 14.2:

Mají šablony kódu zůstat u `<PLACEHOLDER>` s komentářem nahoře? Doporučuji ano. Asistent je vyplňuje při psaní kódu a v hotovém souboru po nich nic nezůstává, takže se to nepřetíná se zákazem `TODO` v kódu. Přepis na tokeny by měl smysl jen tehdy, kdyby šablony plnil nástroj. Pak by 14.2 jen řekla, který druh šablon používá který způsob.

Když neřekneš nic, použiju doporučení a připravím `apply_consistency_9.py` se třemi úpravami: 14.2, status Workflow a dvě až tři věty o `test_architecture.py` ve `STRUCTURE`.

# Dotaz:

Super a díky moc :-)

A tedy ve všech bodech souhlas  s navrhnutým řešením :-)
Takže klidně můžeš pokračovat :-)

# Claude:

Dobře, připravuji `apply_consistency_9.py`. Nejdřív si vytáhnu přesné texty, které se budou přepisovat.

Krok 3 je hotový. Kvůli chybě, kterou jsem při zkoušce našel, ale **musíš použít novou verzi `apply_links_8.py`**, ne tu z minula.

**Co se změnilo u `apply_links_8.py`**
- Při druhém spuštění se u dvou pravidel neověřovalo správně, jestli už nejsou provedená. Opravil jsem to a skript je teď znovu přehrán.
- Obsah oprav zůstává stejný: 17 pravidel, 40 odkazů.

**Co dělá nový `apply_consistency_9.py`**
1. Ve Workflow mění status na „Moved to the collaboration guides“.
2. V kapitole 14.2 guide kódu říká, že šablony kódu i README značí místa k vyplnění pomocí `<PLACEHOLDER>`, asistent je vyplňuje při psaní a v hotovém souboru po nich nic nezůstane. Šablony testů a projektových souborů používají `@@NAME@@` a `TODO(simplibs)`.
3. Ve `STRUCTURE` přidává krátký odstavec o `test_architecture.py`: čte zdroje přes `ast`, obecná část je vždy zapnutá, kontrola vrstev se vyplňuje jen tam, kde složky vrstvy jsou. Podrobnosti odkazují do guide testů.

**Co jsem ověřil**
- Oba skripty jsem pustil na čerstvou kopii složek z `docs.zip` v pořadí 8, pak 9: `--dry-run`, ostrý běh a dva další běhy.
- První běh změnil soubory (17 a 3 pravidla), další dva už nic.
- Odstavec o `test_architecture.py` je ve výsledku jen jednou. LF zůstalo ve všech souborech.
- Zkouška na kopii ukázala 0 skutečně rozbitých odkazů kromě tří na `README_GUIDE.md`, které čekají na krok 7.

**Neověřeno:** běh na tvé celé složce. Pořadí je 8, pak 9. Když skript něco nenajde, nezapíše nic a vypíše, kde se zastavil.

Další je krok 4, fakta na více místech (verze Pythonu, `fail_under`, verze Actions, závislosti a názvy chyb). Nejdřív jen změřím, kde se rozcházejí, a pošlu tabulku, nic nepřepisuju. Když nic neřekneš, začnu tím.

# Dotaz:

Super a díky moc, a ted yklidně pokračuj dál :-)
S tím že zatím jsem nic nespouštěl, a teprve se na to chystám, tak pak napíšu, kdyby něco neprošlo .-)

# Claude:

Rozumím, nic nespouštíš, takže měřím nad původním zipem. Krok 4 je jen měření, nic nepřepisuji.

Krok 4 je změřený a výsledek je dobrý. Skoro všechna opakovaná fakta se shodují, takže pro ně žádný skript nepotřebuju.

| Fakt | Kde všude je | Stav |
|---|---|---|
| Python 3.11 až 3.14, `requires-python >=3.11` | `pyproject` a `tests.yml` šablony, setup guide testů, `TESTS_BRIEF`, `STRUCTURE`, README šablona („Requires Python 3.11+“), CHANGELOG šablona | shodují se |
| `fail_under = 100` | guide testů (4×), setup, `STRUCTURE`, `pyproject` šablona | shodují se |
| `actions/checkout@v7`, `actions/setup-python@v6` | `tests.yml` šablona a setup guide (2×) | shodují se |
| `pytest>=9.0`, `setuptools>=77.0.3` | `pyproject` šablona, setup guide, `STRUCTURE`, CHANGELOG šablona | shodují se |
| Formát `error_name` | guide kódu, sekce kódu, guide testů, `STRUCTURE` | **rozchází se**, viz níže |

Poznámky k těm shodným: zmínka `3.15` v setup guide je jen vysvětlení, co v matici znamená číslo bez ověření, ne seznam podporovaných verzí. Guide `STRUCTURE` na řádku 647 popisuje knihovny, jejichž classifiers se s guide rozcházejí. To je audit knihoven před 1.0.0, ne oprava guide. Verze Actions jsou jen v setup guide a šabloně, ne v `RELEASE`. Kdyby je guide vydání někdy zmiňovalo, bude potřeba přidat do kontroly.

**Jediný skutečný rozpor: formát `error_name`**
- Guide kódu v kapitole 7.7 doporučuje `UPPER_SNAKE_CASE`, například `PARAM_NOT_TYPE_ERROR`.
- Ukázka v `section_code_validation_exceptions.md:62` ale zároveň používá `"DUPLICATE PARAMETER ERROR"` s mezerami a se zápisem `error_name = …` s mezerami kolem `=`. To je zápis z knihovny `signature`, která se v kódu jako jediná liší. Zbytek guide vypadá jinak.
- V guide testů je `EXTRACTOR_PROFILE_INVALID` bez přípony `_ERROR`, zatímco šablony kódu mají `<NAME>_ERROR`. `STRUCTURE` v řádku 107 říká, že `UPPER` je „the prefix of the error names“. To rozhodnuté není: podle Handoutu 3 je prefix volný.

Nic z toho nejde opravit mechanicky. Záleží to na dvou rozhodnutích z Handoutu 3, oddíl 4, která jsi zatím nepotvrdil: bod 1 (formát `error_name`) a bod 2 (mezery kolem `=`).

Otázka k bodu 1: potvrzuješ `UPPER_SNAKE_CASE` pro `error_name`? Doporučuji ano, protože 201 z 225 použití už tak vypadá a README říká, že se jméno exportuje do `to_dict()`/`to_json()` a do logfmt. Banner může při zobrazení nahradit `_` mezerou. Pak by ukázka v 7.x šla přepsat a věta ve `STRUCTURE` změkčit na „obvykle prefix“.

Když neřekneš nic, použiju doporučení. Bod 2 (bez mezer kolem `=`) a ostatní nepotvrzené body (6, 10, 11, 17) vezmu při kroku 6, až budeme přepisovat guide kódu.

Mezitím můžu začít krokem 5, tónem. Navrhuji začít `STRUCTURE`, kde je nejvíc zpřísňujících slov (8× *must*, 11× *never*, 33× *only*), a `RELEASE`. Pošlu seznam vět, které bych změkčil, a skript až po tvém pohledu.

# Dotaz:

Super a díky moc :-)

A tedy s error name souhlas s tím že je můžeme psát s podtržítkami - jako u toho se to uvniř mě trochu ppere, protože bez nich to vypadá pak na výstupu více přirozeněji, ale pokud je výhoda v tom že se jedná o jeden srt, a má to pak nějaký význam, který rozhoduje, tak se tomu nebráním - s tím že zastoupení v kodu kde je to s podtržítkami a kde bez je trochu zavádějící, protože data z kterých čerpáš jsou omezena jen na pár novějších knihoven a ted yve všech starších to bude bez podtržítka - takže když by se to bralo celkově ze všech knihoven tak mezery pak by byli asi častější - takže možná abych měl klid na duši, zkus mi ještě jednou napsat jaké výhodny by podtržítka přinesly - nebo co je hlavní argumet proč to psát tako - to jen abych věděl a dokázal se na to podívat z tohoto úhlu pohledu :-)

A tedy jinak se vším ostatním souhlas a tedy pokračuj dál tak jak jsi navrhl - a tedy já už asi můžu i spouštět ty skripty co jsi mi připravil, tedy ty dva z předminulé odpovědi - ty už se asi měnit nebudou? A nebo bych měl raději ještě počkat?

# Claude:

Nejdřív se podívám na věty, které půjdou ke změkčení ve `STRUCTURE` a `RELEASE`, a pak odpovím na všechno najednou.

**1. Proč `error_name` s podtržítky**

Máš pravdu: čísla 201 z 225 nemám ověřená v celém systému. Pocházejí z Handoutu 3 a podle něj jsou snímkem sedmi knihoven, tedy toho novějšího kódu. Kód jsem v tomto vlákně neviděl. Pokud mají starší knihovny hlavně mezery, většina z nich by vyšla jinak. **Návrh proto nestavím na počtu, ale na tom, k čemu jméno slouží.** Hlavní argument je:

- **`error_name` je kód, ne věta.** Je to stálý identifikátor chyby, podobně jako `ENOENT` nebo názvy konstant. Kdo ho potřebuje (test, `match`, filtr v logu), porovnává ho jako jeden řetězec. Zpráva pro čtenáře je samostatná věc a už ji nese `message`/banner.
- **Jeden token.** V režimu `LOG` se jméno skládá do logfmt. Bez mezer bude `error_name=IS_INTEGER_ERROR`, s mezerami by potřebovalo uvozovky. Stejně jedním slovem funguje `grep`, hledání v editoru nebo dvojklik na jméno v terminálu. S mezerami se hledá hůř a snadno vzniknou odchylky (dvě mezery, jiná velikost písmen).
- **Přirozený výstup přijde zadarmo.** Banner při zobrazení nahradí `_` mezerou, takže čtenář uvidí „IS INTEGER ERROR“. Opačně to nejde: z textu s mezerami se kód bezpečně nevyrobí. Uložený tvar tedy zůstane kódem a čitelný tvar je jen zobrazení.
- **Cena změny je malá.** U starších knihoven jde o změnu řetězce v raiseru. Při auditu před 1.0.0 to půjde udělat mechanicky, ale musí se při tom opravit i testy, které jméno kontrolují.

Pro mezery mluví hlavně to, že výstup vypadá přirozeněji. To ale vyřeší banner. Z těchto důvodů by guide mohl říkat „obvykle `UPPER_SNAKE_CASE`“ a **čísla 201 z 225 bych z finálního guide vypustil**, což odpovídá bodu 5g. Zbytek vezmeme při kroku 6.

**2. Skripty můžeš pustit**

Ano, `apply_links_8.py` a `apply_consistency_9.py` se už měnit nebudou. Použij verze z mé předposlední odpovědi (obě se tehdy znovu přiložily). Pokud sis stáhl `apply_links_8.py` už z odpovědi před ní, stáhni ho znovu, protože ta první verze měla chybu v kontrole „už hotovo“. Spouštěj je v tomhle pořadí:

- `python apply_links_8.py --dry-run`, pak bez `--dry-run`
- `python apply_consistency_9.py --dry-run`, pak bez `--dry-run`

Kdyby cokoli neseděl, skript nezapíše nic a vypíše, kde se zastavil.

**3. Krok 5, tón: návrh pro `STRUCTURE` a `RELEASE`**

Prošel jsem všechny výskyty *must / never / always*. Většina z nich nejsou pravidla, ale fakta, která se měnit nemají. Například „PyPI never takes a file back“, „git never sees `__DOC__/`“ nebo „`.git/` never“. Ke změkčení vychází jen několik vět:

| Kde | Teď | Návrh | Kdy ne |
|---|---|---|---|
| `STRUCTURE` 162 | `TODO(simplibs)` **must be gone before a release** | …**is meant to be gone** before a release | během vyplňování skeletu zůstat smí |
| `STRUCTURE` 335 | `>=`, **never** `<` | `>=`, **usually not** `<` | závislost, o které víme, že se s novým major rozbije, může dostat horní mez s komentářem |
| `STRUCTURE` 378 | A guidance comment **is always** `<!-- TODO(simplibs): … -->` | A guidance comment **is written as** … | komentář, který čtenář šablony potřebuje i po vyplnění, by neměl vůbec zůstat jako komentář |
| `STRUCTURE` 578 | *Related libraries* may list more, but **never** fewer | …but **should not** list fewer | |
| `RELEASE` 84 | The name in it **must** be the name of this library | …**should** be… | důvod („push do jiného repozitáře“) zůstává |

Věty, které bych nechal: `STRUCTURE` 33, 203, 234, 242, 314, 411 (heading `…pasted-never-rewritten` je kotva z jiného guide a změnou by se rozbil odkaz), 416, 477, 510, 535, 539, 556, 573, 588, 640 a 642. `RELEASE` 5, 33, 66 a 189 jsou faktická tvrzení s uvedeným důvodem. Slovo *only* (33× ve `STRUCTURE`) mi vyšlo hlavně v seznamech a tabulkách, kde omezuje význam, ne tón, takže bych ho měnil jen ručně u konkrétních vět.

Ty změny z tabulky jsou návrh na obsah. U řádku 335 (horní mez) přidávám „kdy ne“ jako nový text, který bys měl schválit. Pokud ti ten řádek nesedí, vynechám ho a ostatní zachovám.

Když neřekneš nic, připravím `apply_tone_10.py` se všemi pěti řádky z tabulky.

# Dotaz:

Super a díky moc :-)
A tedy se vším souhlas, takže můžeš pokračovat tak jak navrhuješ :-)

# Claude:

Beru. Nejdřív si vytáhnu přesné znění pěti řádků, aby skript seděl na znak.

Skript `apply_tone_10.py` je hotový. Pětkrát změkčuje větu ve `STRUCTURE` a `RELEASE`, přesně podle tabulky, kterou jsi schválil:

- **`STRUCTURE` 162:** „`TODO(simplibs)` is meant to be gone before a release (while a file is being filled in it may stand)“.
- **`STRUCTURE` 335:** „usually not `<`“, plus nové *When not:* o horní mezi pro závislost, která se s novým major rozbije. Zůstává v ní komentář a řádek v CHANGELOGU.
- **`STRUCTURE` 378:** „is written as“ místo „is always“.
- **`STRUCTURE` 578:** „should not list fewer“ místo „never fewer“.
- **`RELEASE` 84:** „should be the name of this library“ místo „must“.

**Co jsem ověřil**
- Skript jsem zkoušel na kopii složek z `docs.zip` po skriptech 8 a 9: `--dry-run`, ostrý běh a druhý běh. Druhý běh už nic nezměnil.
- Zkoušel jsem ho i samostatně na čerstvé kopii. Na skriptech 8 a 9 nezávisí, můžeš ho pustit v libovolném pořadí.
- Ve `STRUCTURE` se slova *must / never / always* snížila z 8/11/2 na 7/9/2. Odkazy se nerozbily (stále jen tři čekající na `README_GUIDE.md`). LF zůstalo.
- **Neověřeno:** běh na tvé celé složce.

**Jak dál s tónem**
`STRUCTURE` a `RELEASE` jsou první kolo. Zbylá slova v těchto dvou souborech jsou fakta a ta měnit nechci. Největší zbývající kus je guide kódu (12× *must*, 11× *never*, 7× *always*, 61× *only*) a hub testů a `HELPER_READMES`/`MAIN_README`. Guide kódu je zároveň krok 6 s dalšími rozhodnutími, takže ho beru jako jeden celek a tón do něj zapracuju při přepisu.

Další tedy navrhuji **krok 6, guide kódu podle Handoutu 3**. Je to největší kus a bude potřebovat víc dávek. Před ním ještě potřebuju potvrdit zbylé body z oddílu 4 handoutu. Navrhuji tyto, všechny podle doporučení:

- **Bod 2:** v klíčových argumentech bez mezer kolem `=`, výjimka jen u podpisu s anotací a výchozí hodnotou.
- **Bod 6:** v titulku poznámek je povinné jen jméno (`# keep_between`), fráze za pomlčkou je volitelná.
- **Bod 11:** presety a poznámky podle jednoho kritéria: poznámky tam, kde je co vysvětlovat nad docstring.
- **Bod 17:** LF všude, včetně `.gitattributes` a `.editorconfig`.
- **Bod 10:** `_common` žije u nejnižšího společného předka svých uživatelů, tedy „v B“.

Nemusíš odpovídat po jednom. Stačí napsat „ano“ nebo uvést, který bod chceš jinak. Když neřekneš nic, použiju všech pět doporučení a začnu prvním dílkem guide kódu, kapitolami 2.1, 2.5 a 2.6 (úrovně knihoven, podtržítka a `_common`).

# Dotaz:

SUper a díky moc :-)

A tedy souhlas se vším a poprosím pokračuj dál :-)

# Claude:

Začínám krokem 6. Nejdřív čtu kapitoly 2.1, 2.5 a 2.6 guide kódu tak, jak jsou ve zipu.

Zapomněl jsem soubor zkopírovat do složky výstupů. Opravuji to.

První dílek kroku 6 je hotový: skript `apply_code_11.py` přepisuje v guide kódu kapitoly 2.1, 2.5, 2.6 a 2.8. Všechny změny jsou podle rozhodnutí z Handoutu 3, a protože jsi potvrdil všech pět bodů, použil jsem je takto.

**Co se změnilo**
- **2.1:** nadpis je teď „Levels“. Tabulka má úrovně **00** (guide, šablony, nástroje, příklad `simplibs-guide`), **01**, **02** (rozšíření úrovně 01 pro jeden účel) a **03+** (specializované knihovny nad 01 i 02). Text *Why* zůstal a přibylo *When not*: úrovně popisují, na čem knihovna stojí, a knihovna, která se nikam netrefí, se do žádné nenutí.
- **2.5:** rozlišuje složku s podtržítkem (nic z ní neopouští knihovnu, složky uvnitř už podtržítko nemají, tedy `_common/helpers`, ne `_common/_helpers`) a soubor s podtržítkem (pomocník soukromý pro svou složku). *When not*: podtržítko je jen pro kód, který opravdu je interní.
- **2.6:** kostička žije u nejnižšího společného předka svých uživatelů, tedy u „v B“ z bodu 10. Jedna složka používá své `_helpers/`. Více složek používá `_common/` v nejnižší složce, která obsahuje všechny uživatele. Pokud kostičku používá i nadřazený proces, žije u něj. Příklad `compile_pattern` má cestu `text/_common/helpers/compile_pattern.py`. *When not*: pár řádků ve dvou místech může zůstat jako dvě kopie (odkaz na 1.7).
- **2.8:** checklist teď začíná „Look at whether:“ a zahrnuje nová pravidla.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8, 9 a 10: `--dry-run`, ostrý běh a druhý běh, který už nic nezměnil. Funguje i samostatně na čerstvé kopii.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- Kotvy `#26-where-a-brick-lives`, `#12-the-structure-is-a-map` a `#17-a-middle-way-not-a-dogma` existují.
- Nadpisy 2.5 a 2.6 jsem neměnil, protože se na ně odkazuje.
- **Neověřeno:** běh na tvé celé složce. Taky jsem nehledal, jestli se jinde v guide nemluví o „třech úrovních“ nebo o „level 03: consumers“ (hledal jsem jen výraz „three levels“, který se nikde jinde nevyskytuje).

**Přesné znění je můj návrh.** Konkrétně názvy příkladů `_split_lines.py` a cesta `text/_common/helpers/compile_pattern.py` jsou ilustrační. Pokud nesedí na skutečný `text`, zaměním je.

**Otevřená věc z handoutu:** `anorch` a příklad úrovně 00. Zatím jsem jako příklad uvedl jen `simplibs-guide`. Pokud myslíš jiný, napiš mi ho.

Další dílek navrhuji **3.5 a 4.2 s 4.4** (poznámky popisují přítomnost a ne historii, kotva `# Annotations`, import přes složku). Když neřekneš nic, připravím `apply_code_12.py` s těmito třemi.

# Dotaz:

Super a díky moc :-) A tedy pokračuj :-)

# Claude:

Čtu kapitoly 3.5, 4.2 a 4.4 v aktuální podobě.

Mám všechna místa, která s tím souvisejí, včetně tří položek v *Open questions*, které tím dostávají odpověď. Píšu `apply_code_12.py`.

Druhý dílek kroku 6 je hotový. Skript `apply_code_12.py` přepisuje v guide kódu kapitoly 3.5, 3.6, 4.2, 4.4 a 4.5.

**Co se změnilo**
- **3.5 a 3.6:** poznámky popisují současný kód. Seznam „co je nového od minulé verze“ v nich nemá místo. Historie smí být jen jako vysvětlení konstrukce („dříve takto, nevyhovovalo to kvůli tomuto“). Přibylo *When not*. Checklist 3.6 začíná „Look at whether“ a třetí položka už říká, že poznámky nejsou seznam změn.
- **4.2:** v tabulce je řádek 4 `# Annotations` přepsaný na „vše, co existuje jen pro typovou analýzu“: blok `if TYPE_CHECKING:` s importy, `TypeVar`, `ParamSpec`. Nový krátký příklad ukazuje, že typový import zůstává pod touto kotvou i s více tečkami (`from ..rules import Rule` uvnitř `TYPE_CHECKING`). *When not*: import, který kód používá i za běhu, není typový a zůstane tam, kam ho posílají tečky.
- **4.4:** co složka vyváží v `__init__.py`, importuje se přes složku. Interní soubor, který se nevyváží, se importuje ze souboru. Úvodní „Observed in the libraries“ je pryč, je to teď doporučení. *When not*: kde by cesta přes složku udělala kruhový import, importuje se ze souboru.
- **4.5:** checklist je ve formě „Look at whether“ a odpovídá novým pravidlům.
- **Open questions:** odstranil jsem tři položky, na které jsou teď odpovědi v kapitolách: obsah `_common/` (to patřilo k předchozímu dílku a ve skriptu 11 jsem ho zapomněl), importy přes složku a kotva `# Annotations`. Zbylé otevřené položky jsou 11.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8, 9, 10 a 11: `--dry-run`, ostrý běh (9 změn) a druhý běh, který už nic nezměnil. Funguje i samostatně na čerstvé kopii.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- **Neověřeno:** běh na tvé celé složce. Také jsem nehledal, jestli se na odstraněné položky z *Open questions* neodkazuje jinde. V souborech, které jsem měl, jsem takový odkaz neviděl.

**Návrh je můj, ověř prosím dvě věci.** Příklady `build_context` a `Rule` v 4.2 jsou ilustrační. A důvod „kruhový import“ v 4.4 je moje úvaha, ne něco z tvých knihoven. Pokud ti nesedí, ten řádek *When not* vypustím nebo nahradím tvým důvodem.

Zbývají tyto kapitoly z Handoutu 3 (část 5): **5.1** (parametry na řádek), **5.2** (sekce docstringu `Args/Returns/Raises/Yields`), **6.4** (podtržítka u složek ve třídách), **7.7** (`error_name`), **10** (poznámky bez historie) a nakonec šablony a 14.2 (už ho řeší skript 9). Další dílek navrhuji **5.1 a 5.2**, protože spolu souvisejí a mění i šablony. Když neřekneš nic, připravím `apply_code_13.py`.

# Dotaz:

Super a díky a tedy souhlas i s tím jak jsi to pojmul s těmi importy -a tedy opět poprosím pokračuj dál :-)

# Claude:

Čtu kapitoly 5.1 a 5.2 a podívám se, kde se v guide a šablonách vyskytují `Params:`/`Return:`.

Třetí dílek kroku 6 je hotový. Skript `apply_code_13.py` přepisuje v guide kódu kapitoly 5.1, 5.2, 5.3 a 5.6 a čistí *Open questions*.

**Co se změnilo**
- **5.1:** ideál je každý parametr na vlastním řádku (optická kotva). Jeden parametr, nebo metoda jen se `self`, smí zůstat na jednom řádku. Je tam i krátký příklad rozdělené funkce. Odstavec „How it looks in the libraries“ je bez čísel (dřív „153 z 174“), takže tam už není snímek sedmi knihoven. *When not*: dva krátké parametry u interního helperu smí zůstat na jednom řádku. Je to preference.
- **5.2:** sekce podle Google guide: `Args:`, `Returns:`, `Raises:`, `Yields:`, plus `Example:`, kde to pomůže. Vlastní rozšíření jsou `Init Params:` a `Validation pipeline:` u definičních souborů typů (jsou už v 3.4, teď jsou pojmenované). *When not*: jednořádková docstring sekce nepotřebuje a `Args`, které jen opakují jméno parametru, jsou šum. Bod `Example` už neříká „only“.
- **5.3:** úvodní tučná věta je ve tvaru „usual form; the exception is named below“ místo příkazu. Výjimka (jednořádková funkce bez číslování) v kapitole už byla.
- **5.6:** checklist je „Look at whether“ a přibyla položka o jménech sekcí (`Args`, `Returns`, … ne `Params`, `Return`).
- **Open questions:** odstranil jsem čtyři položky, na které teď odpovídají kapitoly: dva parametry, podpisy metod, historii v poznámkách (to je rozhodnutí 12 z části 3.5) a jména sekcí docstringu. Zbývá sedm otevřených.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8 až 12: `--dry-run`, ostrý běh (9 změn) a druhý běh bez změny. Funguje i samostatně na čerstvé kopii.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- **Neověřeno:** běh na tvé celé složce.

**Dvě věci, které jsem rozhodl za tebe a které můžeš vrátit**
- **Příklad `read_lines`** v 5.1 je ilustrační, ve tvých knihovnách ho nehledej.
- **`HasRemainder.__init__`** drží `(self, divisor, remainder)` na jednom řádku, tedy tři parametry. S ideálním pravidlem se to rozchází a z *Open questions* jsem to odstranil, takže zůstává jen jako jedna z odchylek, které půjdou do auditu před 1.0.0. Handout 3 u audit seznamu tuhle položku nemá. Pokud ji tam chceš, doplním ji při závěrečném handoutu.

Nové dílky z Handoutu 3 zbývají: **6.4** (podtržítka u složek ve třídách), **7.7** (`error_name`, vč. bodu 2 o mezerách kolem `=` a bodu 1, které jsi potvrdil) a **10** (poznámky bez historie, titulek `# keep_between`, bod 6). Z *Open questions* by pak zbývalo jen to, co řeší audit, a bod 11 (presety a poznámky v 3.4), který jsem v původním seznamu kapitol nenašel. Zařadím ho k 10. Když neřekneš nic, připravím `apply_code_14.py` s kapitolami **6.4 a 7.7**.

# Dotaz:

Super a díky :-)

a tedy pokračuj :-)

# Claude:

Čtu kapitolu 6.4 a 7.7 a také místa v sekcích, která opakují formát `error_name` a mezery kolem `=`.

Doplňuji `apply_code_14.py` (kapitoly 6.4, 6.7, 7.7, 7.8, ukázka raiseru a sekce `error_name`). Nejdřív ještě ověřím, kde všude zůstává starý tvar jména s mezerami.

Čtvrtý dílek kroku 6 je hotový, skript `apply_code_14.py` přepisuje kapitoly 6.4, 6.7, 7.7 a 7.8, ukázku raiseru a sekci `error_name`.

**Co se změnilo**
- **7.7 a sekce `error_name`:** jméno je „obvykle `UPPER_SNAKE_CASE`“ a jeho důvody jsou v textu. Je to kód, ne věta. Exportuje se beze změny v `to_dict()` a `to_json()`. V režimu `LOG` je to jeden token v řádku `key=value`. Dobře se hledá a porovnává. Kdo chce mezery, zobrazení může `_` ukázat jako mezeru. Prefix knihovny je volný a guide ho nežádá. Klíčové argumenty ve volání jsou bez mezer kolem `=`, kromě podpisu s anotací a výchozí hodnotou. *When not*: jméno, které musí odpovídat vnějšímu kódu, si tvar toho kódu ponechá.
- **Čísla 201 z 225:** jsou pryč.
- **Ukázka raiseru:** přepsaná na `error_name="DUPLICATE_PARAMETER_ERROR"` a ostatní argumenty bez mezer kolem `=`. Starý tvar se v `code/` už nikde nevyskytuje.
- **6.4:** `_methods/` má podtržítko, takže vše v něm je interní a složky uvnitř ho nemají (`validations/`, odkaz na 2.5). Soubor s podtržítkem je soukromý pro jednu metodu. *When not*: metoda s pár řádky zůstane ve třídě a nemá tu soubor (odkaz na 5.5).
- **6.7 a 7.8:** checklisty jsou „Look at whether“. V 7.8 přibyla položka o `error_name`.
- **Open questions:** odstranil jsem položky o `error_name` a o mezerách kolem `=`.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8 až 13: `--dry-run`, ostrý běh (8 změn) a druhý běh bez změny. Funguje i samostatně na čerstvé kopii.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- Tvrzení o `to_dict()`, `to_json()` a `LOG` jsem ověřil v `01-02_README_EXCEPTION.md` z `READMES.zip`. README říká o `LOG` jen „machine-readable `key=value`“. Slovo logfmt tam není, proto ho v textu nepoužívám.
- Tvůj postřeh o mezerách potvrzuje `01-08_README_RANDOMIZE.md`, kde je `error_name="UNSUPPORTED CHOICE TYPES"`. Je to jediný výskyt v README, kód těch knihoven jsem neviděl, takže poměr mezer a podtržítek neumím říct.
- **Neověřeno:** běh na tvé celé složce.

**Poznámka k nástroji:** `check_docs.py` podle Handoutu 5 očekává jeden prefix na knihovnu, což se s volným prefixem rozchází. Až se bude psát nástroj, bude to potřeba sladit. Do guide to nepatří.

Zbývá **kapitola 10** (poznámky bez historie, titulek `# keep_between` s volitelnou frází po pomlčce, bod 6), **3.4** (presety a poznámky, bod 11) a ze šablon `Args`/`Returns`, `# Annotations` a titulek poznámek. Po tom zbudou v *Open questions* jen položky pro audit. Další dílek tedy navrhuji **10, 3.4 a šablony**. Když neřekneš nic, připravím `apply_code_15.py`.

# Dotaz:

Super a parádní :-)
a tedy díky moc a pokračuj dál :-)

# Claude:

Čtu kapitolu 10, kapitolu 3.4 a šablony.

V šabloně `logic_function.py.tmpl` je poškozený řádek (`from docs` a pod ním `<package> import <Name>`). Zkontroluji, jestli se to týká i dalších šablon.

Pátý dílek kroku 6 je hotový, skript `apply_code_15.py` přepisuje kapitoly 3.4, 8.4, 8.5 a 10 a šablony kódu.

**Co se změnilo v guide**
- **3.4 a 8.4:** jedna otázka rozhoduje pro každý druh souboru: je co vysvětlovat nad docstring? Konstanta už nemá poznámky „i když je na jednom řádku“. Konstanta, anotace domény a preset je mají, když je co vysvětlovat. Čistá kompozice je nemá. To je bod 11.
- **10.1:** titulek je `# <name>`, fráze za pomlčkou je volitelná (bod 6). Čísla „574 z 632“, medián a podobně jsou pryč.
- **10.4:** historie smí být jen jako důvod současné konstrukce.
- **10.5, 8.5:** checklisty jsou „Look at whether“.
- **Open questions:** odstranil jsem položky *Presets and notes* a *The title of the notes*. Zbývají jen tři: povýšení kostičky z `_helpers/` do `_common/`, prázdná kotva `# Outers` v `ParameterCollector.py` (audit) a čísla knihoven.

**Co se změnilo v šablonách**
- V šablonách logic funkce, rule, class, definition a raiser je teď titulek poznámek `# <name> — <a short phrase, optional>`.
- V šablonách logic funkce a class je volitelná kotva `# Annotations` s komentářem.
- **Našel jsem chybu:** `logic_function.py.tmpl` měl pod `# Outers` poškozený řádek, `from docs` a pod ním samostatné `<package> import <Name>`. Chyba je už v původním zipu. Opravil jsem to na `from ..<package> import <Name>`, což je odhad podle toho, že pod `# Outers` patří relativní importy s více tečkami. Pokud tam mělo být něco jiného, napiš mi to.
- `Args`/`Returns` v šablonách už byly správně, `Params`/`Return` tam nebyly.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8 až 14: `--dry-run`, ostrý běh (18 změn) a druhý běh bez změny. Funguje i samostatně.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- **Neověřeno:** běh na tvé celé složce.

**Co v guide kódu ještě zbývá z Handoutu 3**
- **Checklisty:** v dalších kapitolách (1, 9, 11, 12, 13) jsou ještě v původní formě. Prověřím je jedním průchodem.
- **Čísla ze snímku sedmi knihoven:** v guide jich zbylo víc než ta, která jsem odstranil, například v 2.x–12.
- **Zbylý tón:** *must / never / always / only*, hlavně v kapitolách 7–13, je největší dílek.
- **Kap. 13:** dohoda o předávání souborů (`# >>> cesta`, `apply_*.py`) už je sladěná s Workflow.
- **Hledání staré věty:** že `_DESIGN_NOTES` zapisují změny, v jiných dokumentech.

Další dílek tedy navrhuji **změřit zbytek**: seznam čísel, checklistů a silných slov v celém guide kódu a v sekcích. Až bude seznam, zvolíme pořadí. Když neřekneš nic, začnu tím.

# Dotaz:

Super a tedy opět moc děkuji :-)
A poprosím pokračuj dál .-)

# Claude:

Měřím zbytek na kopii, kde jsou použité všechny skripty 8 až 15.

Zbývá pět checklistů a tři místa s čísly ze snímku. Teď si projdu věty se slovy *must / never / always* v guide kódu a v sekcích, abych je roztřídil.

# Dotaz:

Szuper a díky moc :-)

A tedy poprosím pokračuj dál :-)

# Claude:

Většina výskytů jsou fakta, popisy nebo text uvnitř ukázek kódu, takže nechávám. K změkčení vychází pět vět, pět checklistů a tři místa s čísly. Čtu přesné texty.

Šestý dílek kroku 6 je hotový, skript `apply_code_16.py` dotahuje zbytek tónu a checklistů v guide kódu.

**Co se změnilo**
- **Čísla ze snímku:** tři místa jsou přepsaná bez čísel („in practice most numbered functions stay on one level, a few reach two, and three is rare“; `ParamError` je „by far the most common“).
- **Pět vět je změkčeno:** „must not push the code away“ je teď „should not“, „never twice“ je „not twice“ (v 7.3 i v sekci o třídách), „the only one that is always read“ je „the one that is read most often“. U kap. 13.3 je „and not a bundle of the whole project: by default only the files that changed“.
- **Checklisty** v kapitolách 9, 11, 12, 13 a 14 začínají „Look at whether“. V 14.1 přibyla zmínka o kotvě `# Annotations`.
- **Co jsem nechal:** zbylé výskyty *must / never / always* jsou fakta, popisy nebo text uvnitř ukázek kódu a docstringů. Například „Value must be of type `dict`“ je text hlášky, `raise_` „always raises“ je definice. Slovo *only* (63×) je většinou v seznamech a tabulkách. Tón guide kódu je teď 11/9/5/63, dřív 12/11/7/61.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8 až 15: `--dry-run`, ostrý běh (14 změn) a druhý běh bez změny. Funguje i samostatně na původním kódu.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- Hledal jsem také starou větu, že `_DESIGN_NOTES` zapisují změny, v ostatních souborech, a **nenašel jsem ji**. Handout ji označuje jako možnou, ale v zipu už není.
- **Neověřeno:** běh na tvé celé složce.

**Stav kroku 6**
Guide kódu je teď podle Handoutu 3 dotažený: úrovně, podtržítka, `_common`, poznámky bez historie, importy, `# Annotations`, podpis a docstring, `error_name`, šablony a checklisty. Zbývají jen věci, které Handout 3 sám řadí do auditu před 1.0.0.

Zbývají tyto kroky z mého plánu:
- **Krok 7:** `README_GUIDE.md`, úvodníky a briefy. Teprve tím se zacelí poslední tři odkazy na `README_GUIDE.md` a odkaz zpět z Workflow a COLLABORATION.
- **Krok 8:** `RELEASE` podle rozhodnutí 5a (anotovaný tag, PyPI rovnou, zprávy commitů) a kontrola, že nic nechybí ze starého `README_GUIDE_PROJECT.md`.
- **Krok 9:** závěrečná kontrola a nový handout.
- **Tón u zbylých guide:** `MAIN_README`, `HELPER_READMES`, hub testů a Workflow.

Navrhuji pořadí **8, pak tón u zbylých guide, pak 7 a 9**. Krok 8 je menší a nezávislý. `README_GUIDE.md` a briefy je lepší psát, až budou všechny guide hotové, aby je nebylo třeba přepisovat. Když neřekneš nic, začnu krokem 8: nejdřív přečtu `README_GUIDE_RELEASE.md` a starší podklad `README_GUIDE_PROJECT.md`, pokud je v zipu, a pošlu seznam, co z něj chybí.

# Dotaz:

Super a díky moc -)
A tedy pokračuj dál .-)

# Claude:

Čtu `README_GUIDE_RELEASE.md` a ověřím, co z kontrolního seznamu ve starém podkladu v nových textech je.

`RELEASE` je v dobré kondici. Z oddílu 8 handoutu v nových textech chybí jen drobnosti: stav odznaku „no status“ a potvrzená rozhodnutí 5a. Píšu `apply_release_17.py`.

Krok 8 je hotový. Skript `apply_release_17.py` zapisuje rozhodnutí 5a do guide vydání a doplňuje vysvětlení odznaku „no status“.

**Co se změnilo**
- **`RELEASE`, 3.3:** věta, že anotovaný tag (`-a`) pamatuje, kdo a kdy ho udělal. Prostý tag funguje také, ale knihovny drží jednu podobu.
- **`RELEASE`, 3.2:** zpráva commitu `chore: initial release of simplibs-<NAME> v0.1.0` (později `chore: bump to X.Y.Z`) je podoba, kterou autor používá. Jiná krátká podoba také stačí, když ji knihovny drží stejnou.
- **`RELEASE`, oddíl 5:** odznak „no status“ znamená, že workflow na `main` ještě neběželo, nebo se soubor nejmenuje `tests.yml`.
- **`STRUCTURE`, 4.4:** stejné vysvětlení „no status“.
- **Open questions v `RELEASE`:** odstranil jsem položky o tagu a o zprávách commitů. Zbývají Trusted Publishing a skript pro vydání.

**Co jsem ověřil**
- Skript prošel na kopii složek z `docs.zip` po skriptech 8 až 16: `--dry-run`, ostrý běh (5 změn) a druhý běh bez změny. Funguje i samostatně na původní složce.
- Zkouška na kopii ukázala žádné nové rozbité odkazy a LF zůstalo.
- **Neověřeno:** běh na tvé celé složce.

**Kontrola, že nic nechybí ze starého `README_GUIDE_PROJECT.md`**
Starý soubor v zipu není, takže jsem kontroloval položky z oddílu 8 Handoutu 5. Tyto jsou v nových guide:

| Položka | Kde |
|---|---|
| tabulka „Things that agree“ | `STRUCTURE`, kap. 7 |
| kontrolní seznam před vydáním | `STRUCTURE`, kap. 8 („Ready for upload“) |
| `py.typed` a `package-data`, kontrola kolečka | `STRUCTURE` 4.8 (`python -m zipfile -l dist/*.whl`), `RELEASE` 3.4 |
| setuptools 77 a `grep` pro porovnání závislostí s importy | `STRUCTURE`, 4.5 a sekce `dependencies` |
| pravidla CHANGELOGU | `STRUCTURE` 4.6 |
| odznak „no status“ | teď doplněno |

Dvě položky jsem nenašel a nechávám je na tobě:
- **Důvod pro `pytest>=9.0`** (kvůli `subtests`) se v guide struktury nevysvětluje. Je jen v guide testů.
- **„Cizí `dev` závislost“** nevím, co přesně znamenala. Není to nikde zachycené.
- Příkaz `pip wheel . --no-deps` jsem nenašel, ale `python -m build` s `zipfile -l` dělá totéž.

Pokud jsou ty dvě věci pro tebe důležité, napiš mi, co měly říkat, a doplním je.

Další návrh je **tón u zbylých guide**: `MAIN_README`, `HELPER_READMES`, hub testů a Workflow. Nejdřív změřím, jaké věty tam vychází, a pošlu tabulku podobnou té pro `STRUCTURE`. Kredit zatím vydržel dobře. Když neřekneš nic, začnu měřením.

# Dotaz:

Super a díky moc :-)

A tedy pytest 9 a výše je kuli subtestu, a co se týká této části:

* „Cizí `dev` závislost“ nevím, co přesně znamenala. Není to nikde zachycené.
* Příkaz `pip wheel . --no-deps` jsem nenašel, ale `python -m build` s `zipfile -l` dělá totéž.


Tak zde moc nevím o čem to je takže to bych potřboval trochu více osvětlit , protože takto si to nedokážu s ničím spojit, takže mi prosím i opiš kde to je , tak abychse dokázal lépe rozhodnout :-)

a tedy klidně pak pokračuj s další dávkou :-)

# Claude:

Nejdřív se podívám, co o `dev` závislostech dnes říkají nové texty. Pak ti napíšu, odkud ty dvě položky jsou, a co o nich opravdu vím.

## K těm dvěma položkám

Obě pocházejí z jediné věty v **Handoutu 5, oddíl 8**, ze „starých podkladů“. Je to seznam toho, co mělo být ve starém `README_GUIDE_PROJECT.md`, než ho nahradí guide struktury a vydání:

> tabulku „Gotchas“ (`py.typed` a `package-data`, setuptools 77, `pytest>=9.0` kvůli `subtests`, **cizí `dev` závislost**, odznak „no status“, názvy chyb), příkazy pro ověření `py.typed` (**`pip wheel . --no-deps`**), `grep` pro porovnání závislostí s importy…

Starý soubor jsem nikdy neviděl, mám jen tuto větu, takže u obou položek znám jen název.

**1. „Cizí `dev` závislost“**
Přesný význam neznám a nechci ho hádat jako fakt. Mám tři možné výklady:
- Knihovna z rodiny `simplibs`, kterou potřebují jen testy (např. test knihovny `file` používá `simplibs-path`), patří do `dev`, ne do `dependencies`.
- Opak: balíček v `dev`, který kód nakonec importuje i za běhu, patří do `dependencies`.
- Přidání vývojové závislosti, která patří jiné knihovně.

V novém guide se `dev` dotýkají dvě místa: ve `STRUCTURE` stojí „Only what the library imports at run time. The tools of the tests are in the `dev` extra“ (sekce `dependencies`) a `pyproject.toml.tmpl` má `dev = [pytest>=9.0, pytest-cov>=5.0]`. Případ „sourozenecká knihovna jen pro testy“ nikde není.

Nejspolehlivější je otevřít starý `README_GUIDE_PROJECT.md` v archivu, hledat „dev“ a vložit sem ten řádek tabulky Gotchas. Jestli půjde o první výklad, doplním jednu větu do sekce `dependencies`.

**2. `pip wheel . --no-deps`**
Je to jiný způsob, jak postavit kolečko a podívat se, jestli je v něm `py.typed`. Staví jen kolečko (ne i sdist) do aktuální složky, takže nepotřebuje balíček `build` a nezasahuje do `dist/`. `python -m build` v guide dělá totéž při vydání a `zipfile -l` ukáže obsah. `pip wheel` by dával smysl jen při rychlé kontrole před vydáním a v guide by stačila jedna věta. Doporučuji nepřidávat, protože ve `STRUCTURE` 4.8 a `RELEASE` 3.4 je kontrola už popsaná.

**K `pytest>=9.0`:** důvod je v komentáři `pyproject.toml.tmpl` („the `subtests` fixture is built in since pytest 9.0“) a v guide testů. Ve `STRUCTURE` chybí jen jedna věta s tím důvodem. Můžu ji přidat k sekci o `dev`.

## Další dávka: tón u zbylých guide

Skript `apply_tone_18.py` mění šest vět ve Workflow, hlavním README guide a README guide pro pomocná README. Příklady: „Changes never rewrite a file“ je teď „A change does not rewrite a file, as a rule (a deliberate exception is named below)“, „The answer is a patch, never a rewritten batch“ je teď „not a rewritten batch“, „must report nothing“ je teď „should report nothing“ a „never pseudocode“ je teď „not pseudocode“. Fakta a principy zůstávají: „A test must be able to fail“, „a marker at the start of a line is always a marker“, „A test is never weakened just to pass“. Hub testů jsem po prohlídce nechal beze změny, protože věty s *must / never* jsou principy nebo mají přímo uvedené výjimky.

- **Pořadí:** pustit až po `apply_links_8.py`, protože jedno pravidlo mění text, který skript 8 vytváří (`check_links` se mění na `check_docs`). Samostatně na původní složce se zastaví a nic nezapíše.
- **Ověřeno:** `--dry-run`, ostrý běh (6 změn) a druhý běh bez změny po skriptech 8 až 17. Žádné nové rozbité odkazy a LF zůstalo.
- **Neověřeno:** běh na tvé celé složce.

Zbývá krok 7 (`README_GUIDE.md`, úvodníky, briefy) a krok 9 (závěrečná kontrola a handout). Než začnu krok 7, potřebuju od tebe jedno rozhodnutí: mají se úvodníky a briefy psát jen pro vlákna **kód / testy / dokumentace**, jak je popsáno v Handoutu 5, oddíl 2? Doporučuji ano, protože to je jediný popsaný model. Když neřekneš nic, použiju ho.

# Dotaz:

Super a díky moc :-)

A tedy souhlas s kód / testy / dokumentace - a tedy poprosím aby jsi pokračoval dál :-)

# Claude:

Začínám krokem 7. Nejdřív čtu `TESTS_BRIEF` a `README_GUIDE_COLLABORATION.md`, abych nové texty napsal ve stejném tvaru.

Před touhle dávkou domlouvám obsah, jak je dohodnuto v postupu (nová dávka dostane číslo 02, skript 19). Přečetl jsem `TESTS_BRIEF.md.tmpl` a `README_GUIDE_COLLABORATION.md`. Obojí je napsané tak, že nové texty na to můžou navázat.

## Navrhovaný obsah

**Nové soubory** (jedna dávka `hub_batch_02.txt` se značkami `# >>> cesta`):

| Soubor | K čemu |
|---|---|
| `docs/README_GUIDE.md` | vstupní hub: co je `simplibs-guide`, tabulka guide s odkazy (kód, testy, README, struktura, vydání, spolupráce), úrovně 00 až 03+ jednou větou a tabulka **„balíčky pro vlákno“** |
| `docs/code/templates/CODE_BRIEF.md.tmpl` | brief pro vlákno kódu, ve tvaru `TESTS_BRIEF` |
| `docs/readme/templates/DOCS_BRIEF.md.tmpl` | brief pro vlákno dokumentace a uploadu |
| `docs/collaboration/templates/FIRST_MESSAGE.md.tmpl` | šablona první zprávy vlákna (účel, jazyk, tón, jak se ptát, co je přiloženo) |
| `docs/collaboration/templates/HANDOVER.md.tmpl` | šablona předávacího dokumentu (hotovo / navrženo / nezačato, otevřená rozhodnutí, jak s autorem pracovat, co přiložit) |

Briefy a tyto šablony nejsou v `MANIFEST.toml`, protože to nejsou soubory knihovny (`TESTS_BRIEF` tam taky není).

**Úpravy stávajících souborů** (skript `apply_hub_19.py`):
- V COLLABORATION se tři otevřené body („balíčky pro vlákno“, šablony první zprávy a předání, brief kódu a dokumentace) nahradí odkazem na hub a na nové šablony. Sekce „Threads of a new library“ pojmenuje oba nové briefy.
- Workflow a COLLABORATION přestanou odkazovat jeden na druhého a odkazují na hub.
- Tři odkazy `README_GUIDE.md` v guide kódu dostanou cestu `../README_GUIDE.md`, takže budou fungovat.

**Co ještě potřebuju od tebe**, jedna otázka, protože rozhoduje o tabulce „balíčky pro vlákno“:

Patří `pyproject.toml`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml` a odznaky do vlákna **dokumentace a uploadu**, nebo do vlákna kódu? Doporučuji dokumentaci a upload. Vlákno kódu pak potřebuje ze struktury jen kapitolu o jménech (kap. 2), vlákno dokumentace celý guide struktury a vydání. Brief kódu by se ptal jen na jméno, účel, úroveň a závislosti.

Když neřekneš nic, použiju tohle doporučení a dávku napíšu.

# Dotaz:

SUper a díky moc .-)

A tedy souhlas že patří do dokumentace - tak nějak pracuji tak že nejprve vytváříme samostatně kod - tedy obsah složky v src, pak v novém vláknu (tak aby nebylo dlouhé) pracuje čistě na testech - a když toto máme tak v další vláknu se pustíme do dokumentace, po které příjde na řadu i changelof a kontrola všech dalších souborů pro uploud, a tedy závěrem vlákna pro dokumentaci je uploud knihovny. Takž na jednu knihvnu potřebujeme tři oddělené vlákna :-)

# Claude:

Beru: kód, pak testy, pak dokumentace s CHANGELOGem, kontrolou souborů a uploadem. To odpovídá tomu, co mám v plánu. Ještě se podívám na tvar `create_files` a na hlavičku COLLABORATION, ať je nová dávka stejná.

Mám všechno, co potřebuju. Píšu dávku `hub_batch_02.txt` a skript `apply_hub_19.py`.

Krok 7 je hotový. Dávka `hub_batch_02.txt` a skript `apply_hub_19.py` dohromady zavádějí vstup do guide, dvojici briefů a šablony pro vlákna.

**Pořadí spuštění**
1. Dávku `hub_batch_02.txt` rozdělíš přes `create_files.py hub_batch_02.txt` (nejdřív s `--dry-run`). Vytvoří 5 nových souborů.
2. Až poté pustíš `apply_hub_19.py`, protože odkazy, které přidává, míří na nové soubory.

**Nové soubory**
- **`docs/README_GUIDE.md`:** vstup do guide. Má tabulku všech guide s odkazy, úrovně 00 až 03+ jednou větou a hlavně tabulku **„A library in three threads“**. Vlákno 1 je kód (obsah `src/`), vlákno 2 testy, vlákno 3 dokumentace a upload. Do vlákna 3 jsem podle tvého potvrzení dal `pyproject.toml`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml`, CHANGELOG, kontrolu všech souborů a upload na konci. U každého vlákna je, co přiložit, jaký brief a čím vlákno končí. Vlákno kódu dostává ze struktury jen kapitolu 2 (jména).
- **`docs/code/templates/CODE_BRIEF.md.tmpl`** a **`docs/readme/templates/DOCS_BRIEF.md.tmpl`:** ve stejném tvaru jako `TESTS_BRIEF`. Mají sedm oddílů: knihovna, co dělat, fakta, rozhodnutí, co se vrací a kontrola před odesláním. `DOCS_BRIEF` varuje, že se nikdy nepřikládá token ani nic ze složky `__DOC__/`.
- **`docs/collaboration/templates/FIRST_MESSAGE.md.tmpl`** a **`HANDOVER.md.tmpl`:** šablona první zprávy vlákna a předávacího dokumentu, ve tvaru popsaném v COLLABORATION. Obsahují i poslední použité číslo dávky a skriptu.

**Úpravy stávajících souborů (`apply_hub_19.py`)**
- V COLLABORATION „Threads of a new library“ teď jmenuje tři briefy, tabulku hubu a obě šablony. Dva otevřené body, které tím dostaly odpověď, jsem odstranil. Zůstal jen bod o dávce pro kód.
- Workflow a COLLABORATION se už nevracejí jeden na druhého, oba míří na hub.
- Tři odkazy „Back to the guide“ v guide kódu a v guide testů teď vedou na `../README_GUIDE.md`.

**Co jsem ověřil**
- Postup jsem zkoušel na kopii složek z `docs.zip` po skriptech 8 až 18: dávka (`--dry-run`, pak ostrý běh, 5 souborů), pak `apply_hub_19.py` (`--dry-run`, ostrý běh, druhý běh beze změny).
- Zkouška na kopii ukázala **0 rozbitých odkazů** kromě falešných poplachů, které jsem popsal dřív (zástupné odkazy v šablonách a kotvy s `<IMPORT>`). Tři odkazy na `README_GUIDE.md`, které čekaly na tento krok, fungují. Všechny soubory zůstávají v LF.
- **Neověřeno:** běh na tvé celé složce. Taky jsem nezkoušel, jak vypadají nové texty v GitHubu.

**Co je v textech můj návrh, ne tvoje rozhodnutí.** Tabulka v hubu (co přiložit k jakému vláknu) je z toho, co jsi řekl o třech vláknech a z Handoutu 5. Mohlo by se stát, že do vlákna testů chceš přikládat i něco dalšího, nebo že chceš do kódu přidat víc ze struktury. Do briefů jsem dal vlastní pole (například *Hot paths* v `CODE_BRIEF`, *The problem the library solves* v `DOCS_BRIEF`). Ber je jako první návrh a po prvním reálném použití se doladí.

Zbývá **krok 9**, závěrečná kontrola a nový handout. V ní uklidím zbytky: řádky „Status: round N“ a značky 🟡 v hlavičkách, „Open questions“ s vyřešenými body a rozpory mezi guide, které vyjdou při finální kontrole. Pak sestavím předávací dokument s aktuálním stavem, čísly skriptů (další skript bude 20, další dávka 03) a tím, co zbývá mimo toto vlákno (`src` s nástroji, README galerie, druhý pilot testů, audit knihoven). Když neřekneš nic, začnu měřením zbytků.

# Dotaz:

Super a díky moc :-)

A tedy jdeme do finále  - s tím že zatím paralerněpracuji podle těchto guide na nových knihovnách - tedy zatím jen je testuji na testy a dokumnetaci, s tím že si nechávám bokem vypisovat podněty pro to co by se mohlo ještě zlepšít - tedy podněty z praxe, a tedy to pak také přidám do nového vlákna, ale to už budou jen drobostit, například rozšíření popisu testovacích funkcí. A tedy půjde spíše už jen o rozšíření stávajícího obsahu než nějaké hlubší úpravi :-)

A tedy otto pak budeme také řešit v tom novém vláknu, ale hlavním tématem tam právě bude src složka a po ní hlavní readme - což je tedy otázka, zda to neudělám tak, že nejprve pořešíme src a pak to rozšíření o nové podněty a hlavní eadme až v novém vláknu po tom - no uvidíme podle oběmu :-)

Ale to nic asi nemění na tvém zaměření na tyto poslední kroky v tomto vláknu - a tedy poprosím aby jsi pokračoval dál :-)

# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



