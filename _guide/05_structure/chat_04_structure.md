# Dotaz:

Ahojky :-)

Pracujeme spolu na mikroknihovním systému simplibs, který se nám už celkem hezky rozroslt a ted ymomentálně neprcujeme na knihovně, ale na guidu pro vytváření knihoven.
Jeho role je pak dvojí, jednak pro tebe - etd yta kabych si ušetřil opakování vysvětlování toho nad čím pracujeme a jak na tom prcujeme a tedy aby jsi měl od počástu vše potřebné pro to začít. A pak pro případné další zájemce, což e tey z momentálního pohledu orkajové, ale kdo ví :-)
Guid tedy bude žít v simplibs-snorch - ted yv kotvě která mi zabrala simplibs doménu a který tedy neobsahuje žádný kod a jen radme a nově bude opsahovtaat asi i tento guid (ted ypokud se nerozhodneme pro to ho mít v oddělen simplibs-guide knihovně :-)

A tedy to co už mmáem za esebou je zpracování readme souborů - tedy vše koelm nich - kde jsme si tedy i rozvrhli další tři následné kroky - tedy v jednom vlákně jpracujeme na giudu pro testy, v dalším na guidu pro kod, a v tomto vláknu nás čeká práce na guidu ke struktuře a stylu práce - tedy tento guid popisuje všecho kolem kromě složek docs (pro pomocné readmes), src (pro kod) a tests (pro test) - tedy bude se nažit popsat to vše koelkm - a tedy protože pracujeme ve fee režimu často dojdeme na konec jeho limitu a tedy čekání pak vyplňuji prací na dlaším co nás čeká - a ted ytak mám i pro toto vlákno předpřipravené dva dotazy, ale to vše až po tomto - a tedy v tomto tě jen seznámím s tím co máme, a co nás čeká ještě v tomto vláknu a co nás pak čeká ve vláknech dalších :-)

A tedy stručně co máme za sebou:
 - vlákno kde jsme řešili readmes
 - vlákno kde jsme řešili testy
 - vlákno kde jsme řešili konvence kodu

V tomot vláknu řešíme.
 - struktura knihoven a automatické příprava souborů

V dalších vláknech nás ještě čeká:
 - zkušební vytvoření testů pro dvě nové knihovny
 - zkušební vytvoření dokumentace pro dvě nové knihovny
 - zkušební vytvoření kompletní nové knihovny (pro kterou ještě nemám ani kody ale jen zadání)
 - A tedy to hlavní, porovnání všech readme z přdešlých vláken které se váží na guid a zhodnocení zda se nepřekrývají a jsou dobře napsané a ladí dohormydy - tedy takový vrchní audit nad tím vším co jsme pozbíraly ve všech těchto vláknech (A ted yzde je možné že pokud by toto vlákno bylo kratší že to zvládneme i zde ale to jen kdyby se to odilo jinak tona to založíme vlákno nové  - a tedy asi to budeme dlat ještě i před těmi tsty zda se dá podle guidu připravovat obsah pro který jsou určené)

A tedy to je zhruba takový úvod k tomu co nás zde čeká a tedy nyní ti popíši to co ti sem vložím aby jsi byl dobře v obraze:
1) SIMPLIPS_GUIDE_OLD.zip
To je zip který jsem ti dával do všech vláken jakožto původní přípravu z dřívějška když mě napadla tato myšlenka že by se mi takový guide hodil a tedy jedná se o rozpracovanou myšlenku - a ted ydával jsem ti ji jen pro inspiraci a vše zde tedy tvoříme nově :-)
2) READMES.zip
To je zase zip se všemi hlavními readmes knihoven které už máme - kde tedy nejedná se o zip s aktuálními readmes takže jeho obsah není 100 přesný - ale je přesný třeba na 95% a tedy pro představu a obrázek oho co už máme naprosto v pohodě :-)
3) helper_readmes.zip
Toto je zip s výstupem z vlákna kde jsem řešili guide pro readmes (výstup z ostatních dvou vláken pro testy a kod teprve zpracovávám takže zatím zde ještě to nemám hotové a případně je dodám později)
4) chat_readmes.md
Přepis chatu pro readmes vlákno a tedy jedná se o plný přepis bez souborů
5) chat_code.md
Částečný přepis z vlákna pro guid pro kody - a tedy toto mám stále rozpracované a ještě na tobm budu pracovat - a tak nebudu posílat žádné soubory a tento chat zde jen přidávám protože se v něm bavíme o kodu a mém stylu a podle mě stojí za to si ho přečít - ne že bycho to nějak dáel rozvíjeli ale tak pro hlubší vhled - vše pak bude zpracovávát guide pro kód takže řešit to nijak nemusíme - a ted yjde jen o kontext a doplnění pobzoru)
6) HANDOUT_3_PROJEKT_A_NASTROJE.md
Zde je tedy hlavní handout krterý jsi mě vytvořil v tom vlákně  pro readmes (chat_readmes.md) a tedy ten se váže také k tomu co zde budeme dělat.

A tedy to pro toto vlákno jako úvod je více než dost - a zatím si to jen přečti - pravděpodobně si tím vypotřebujeme veškerý volný kredit a na nic dalšího nedojde - ale to nevadí protože to děláme jako přípravu na zítra kdy na všechny tyto vědomoci navážeme a budeme s nima dále pracovat - takže si dnes jen děláme přípravu, tak aby se nám do zírtra obnovil ktredit a stihli jsme toho pak více :-)
S tím že pak v dalším vláknu a vláknu po tom ti pošlu tyto dva předpřipravené texty co tu pro tebe mám:
02_popis struktury.txt
03_automatické vytvoření struktury.txt

A tedy u nich si to vše teprve budeme rozebírat - tedy takový brainstroming který má za kol utříbit myšlenky - a až teprve když budeme mít ve všem jasno pustíme se do práce :-)

A tedy tím by jsi měl mít dobrý vhled a dobrou startovní pozici a ted yzatím se jen seznam s tím co jsem ti poslal zde - hlavní je tdy hendout a i ty dva záznamy chatů protože z nich se dozvíš věc navíc.
A tedy readmes jsou zde jen abys vděl co vše máme a ten původní guid aby jsi viděl od čeho jsme se odráželi a ten nový pro readme aby jsi viděl i výsledek naší předešlé práce.

a tedy toto vše je jen příprava a skutečná práce  - tedy další prříprava na tuto poslední část - začne až v dotaze po tom :-)

# Claude:

Ahoj! Super, přečtu si to a připravím se na zítřek. Nejdřív se podívám, co je v nahraných souborech.

Čtu přepisy chatů: kódový jsem dočetl, teď jdu na ten k README a potom projdu zbytek zipů.

Ahoj :-) Hotovo, všechno podstatné jsem přečetl a zítra na to můžeme rovnou navázat.

**Přečetl jsem celé**
- `HANDOUT_3_PROJEKT_A_NASTROJE.md`
- `chat_readmes.md` i `chat_code.md`. Kódový přepis končí schválenou osnovou `README_GUIDE_CODE` a pak už jsou jen prázdné bloky.
- `README_GUIDE_HELPER_READMES.md` z `helper_readmes.zip`, včetně otevřených otázek.
- `konvence kodu.md` ze starého guidu.

**Jen strukturálně nebo výběrově**
- Zbytek `helper_readmes.zip` (šablony a příklady): obsah jsem si vylistoval, ale nečetl.
- `READMES.zip`: obsah jsem vylistoval a prošel jsem nadpisy README pro `text`.
- Ze `SIMPLIPS_GUIDE_OLD.zip`: `README_GUIDE_PROJECT.md` (jen nadpisy) a hlavička `check_docs.py`. Čtyři staré chaty, šablony a `README_GUIDE_TESTS.md` jsem nečetl. Brali jsme to jako inspiraci, takže doufám, že to nevadí.

**Co si z toho beru pro toto vlákno**
- Guide je doporučení se strukturou, ne zákon. U každého bodu má být vysvětlené proč, v pořadí pravidlo, důvod, zlatý úryvek, kontrolní seznam.
- Při rozporu vyhrává guide, příklady jsou jen ilustrace.
- Mechanicky ověřitelné věci se kontrolují skriptem a čísla se neodhadují.
- Staré README zatím nehodnotíme, jen se z nich inspirujeme. Audit přijde až později a v samostatném vlákně.
- Brainstorming a posudek přijdou před psaním a rozhodnutí dostáváš jako seznam s mým doporučením.
- Úkol dělíme na malé dílky, protože se míjí s kreditem.
- Z kódu: tři bloky souboru, `_DESIGN_NOTES` jako volný průvodní list, číslované kroky jako nadpisy odstavců, rychlá a pomalá cesta validace, `ParamError` jednou v README knihovny a tři úrovně knihoven 01, 02 a 03.

**Co v balíčku chybí, abys o tom věděl**
- Nemám `README_GUIDE_MAIN_README.md` ani zbytek `readmes/main_readmes/` (šablonu, About blok a audit), takže je znám jen z přepisu a handoutu.
- Chybí `check_links.py`. Handout i guide pro pomocná README na něj odkazují, ale v zipech není, je tam jen `check_docs.py`.
- Tvůj skript na rozložení kódu (`# >>> cesta`) jsem neviděl.
- Handouty 1 a 2 (testy a kód) nemám, ale podle tebe je mít nemusím.

Zítra pak čekám `02_popis struktury.txt` a `03_automatické vytvoření struktury.txt`. Dobrou noc a ať se kredit pěkně obnoví :-)

# Dotaz:

Super a díky moc :-)

# Claude:

Není zač :-) Zítra navážeme, až pošleš ty dva texty. Hezký zbytek dne a dobrou noc!

# Dotaz:

A tedy využiji ještě toho že tu máme nějaký volná kredti a rovnou ti pošlu i ty připravený texty co tu mám na zítra a ty mi to celé nějak sesumíruj a vytvoř mi na tzítra plán práce tedy nějak to posuď a rozeber nadhoď otázky které je potřeba pořešit a jak ideálně postupovat abychom to všechno zvádly a co vše odeme budeš potřbovat vidět :-)

file:/G:/!!!PYTHON/simplibs/LIBS/00-01__ANCHOR/simplibs-anchor/_guide/05_structure/02_extractor_tree.txt
file:/G:/!!!PYTHON/simplibs/LIBS/00-01__ANCHOR/simplibs-anchor/_guide/05_structure/02_popis%20struktury.txt
file:/G:/!!!PYTHON/simplibs/LIBS/00-01__ANCHOR/simplibs-anchor/_guide/05_structure/03_automatické%20vytvoření%20struktury.txt

# Claude:

Ahoj :-) Přečetl jsem všechny tři soubory. Níže je shrnutí, moje předběžné posouzení a plán na zítřek.

## Co máme na stole

Jsou to dvě témata, která se navzájem posilují:
- **A. Popis struktury:** co repozitář obsahuje a co o každé položce guide říká.
- **B. Automatické založení:** jestli a jak se má kostra generovat příkazem.

## Předběžný postoj k A

Položky ze stromu se dělí do čtyř skupin, každá potřebuje jiné zacházení:

| Skupina | Položky | Co s tím |
|---|---|---|
| Doslovná kopie | `.gitignore`, `LICENSE`, `tests.yml` (kromě řádku `--cov=`), legenda `CHANGELOG` | zdrojový soubor v guide, žádný popis navíc |
| Šablona s doplněním | `pyproject.toml`, `README.md` (zápatí je pevné), hlavička `CHANGELOG`, `__init__.py`, prázdný `py.typed` | šablona s komentáři „co sem dopsat“ (jako Django `settings.py`) |
| Vznikne samo | `.coverage`, `dist`, `*.egg-info`, `.venv`, `.git` | jedna tabulka s jedním řádkem na položku: kdo to vytváří, proč je to ignorované, jestli to jde smazat |
| Tvoje pracovní věci | `__DOC__`, `markdown_batch.txt`, `script.py`, opravné skripty | popis pracovního postupu, viz níže |

- **Nezmiňovat, nebo popsat?** Doporučuju tabulku „Vznikne samo“. Nový čtenář i AI vidí strom s `dist` a `.coverage` a potřebují vědět, že je to v pořádku. Tabulka je krátká a zabrání dotazům.
- **`.git` a `.venv`:** v tabulce stačí jedna věta. Pokud strom generuje nástroj, vyloučí je pevným seznamem.
- **`py.typed`:** doporučuju standard pro všechny knihovny. Máte plné anotace, `Typing :: Typed` je už v guide a chybějící `package-data` je tam zapsaná jako gotcha. Výjimka je možná jen u knihovny s neúplnými anotacemi, protože `py.typed` je slib typovým kontrolám uživatelů.
- **Věci, které jsi nezmínil, ale ve stromu jsou:** `__main__.py`, `_create_code_zip.py` (v `src` i v `tests`), `extractor.zip` a `tests.zip` uvnitř balíčku, `tests/integration`, `tests/test_architecture.py`, `tests/test_public_api.py`. Zip uvnitř balíčku bych zkontroloval, jestli neskončí v kole nebo sdist. Zbytek patří spíš do guide k testům a kódu, ale chci vědět, které z nich jsou v každé knihovně.
- **`markdown_batch.txt` a `script.py`:** doporučuju je povýšit na pojmenovaný nástroj, ne ho nechávat v `__DOC__`. Skript je dnes svázaný s umístěním (`Path(__file__).parent`) a přepisuje existující soubory bez ptaní. Kopie v každé knihovně se časem rozejdou, takže skript patří na jedno místo a v knihovně zůstane jen ignorovaný dávkový soubor.

## Předběžný postoj k B

Je to proveditelné a mělo by to smysl, i když ho dnes nepotřebuješ. Starting pack a šablony v guide jsou dnes dvě kopie téhož a jednou se rozejdou. Generátor z šablon v guide dělá z guide jediný zdroj. Zároveň ruší celou třídu nesouladů ze seznamu „co se musí shodovat“ (jméno balíčku, Python 3.11+, `--cov=`).

**Dvě cesty ze 03 nejsou alternativy, ale vrstvy.** Formát `# >>> cesta` je datový formát, který už používáš pro předávání kódu. Generátor je tentýž rozbalovač, jen s kostrou jako vstupem. Starting pack by pak byl jeden dávkový soubor.

**Kde to má žít:**
1. **Složka `tools/` + `templates/` v repozitáři anchor, spouští se skriptem.** Anchor zůstane bez kódu a nic se nepublikuje. Pro cizí zájemce je to méně pohodlné. Tohle doporučuju na začátek.
2. **Samostatná knihovna** (`simplibs-guide` nebo `startpack`) bez závislostí, s příkazem v terminálu. Je to čistší pro zájemce, ale přibývá repozitář a verzování.
3. **Uvnitř balíčku anchor.** Je to nejméně práce, ale anchor přestane být prázdná kotva a každý, kdo ho nainstaluje, dostane i nástroje.

Rozhoduje se tu o všech nástrojích, ne jen o generátoru. Pokud mají `check_docs` a podobné běžet v CI knihoven, musí být instalovatelné nebo stahované. Pokud se spouští jen lokálně při povyšování na 1.0.0, stačí složka. Proto bych tuhle otázku řešil první.

**Dva technické háčky:**
- Zástupné značky v šablonách nesmí být `{{name}}`, protože `tests.yml` obsahuje `${{ matrix.os }}`. Použil bych `@@LIB@@` nebo podobné.
- Skript musí z jednoho zadaného jména odvodit všechny tvary: PyPI jméno s pomlčkami, importní jméno s podtržítky, repo a `--cov=`. Pravidla odvození je potřeba napsat.

**`.venv` a `.git`:** `.venv` bych ve skriptu nevytvářel, protože ho PyCharm zakládá sám a volí interpret. `git init` může být volitelný přepínač. Na konci by skript vypsal seznam dalších kroků: venv, `pip install -e .[dev]`, první commit, repozitář na GitHubu, zapnutí Actions.

**Nápad k pyproject:** nedoplněná místa označit jednotným `TODO(simplibs)`. Kontrolní nástroj pro 1.0.0 pak jednoduše selže, dokud nějaké zbude.

## Rozhodnutí k projití zítra (doporučení v závorce)

1. Kde žijí nástroje: složka, nebo balíček (složka teď, balíček až když bude zájem).
2. Pravidla odvození jmen a co se při zakládání ptá (jméno, jednovětý popis, závislosti; zbytek jako `TODO`).
3. Co přesně kostra obsahuje, včetně minimálního testu, protože prázdné `tests/` skončí kódem 5.
4. Přepisování souborů (výchozí odmítnout, přepínač `--force`, volitelně `--dry-run`).
5. Pracovní soubory: název (`script_batch.txt`?), umístění, zápis do `.gitignore`.
6. Konce řádků: `.gitattributes` s LF a co dělat se starými CRLF knihovnami.
7. Proces vydání na PyPI a verze GitHub Actions, což je v guide dosud prázdné.
8. Tabulka „Vznikne samo“ a `py.typed` jako standard.

## Plán práce

1. Krátký brainstorming nad rozhodnutími 1, 2 a 8 (bez psaní).
2. Zbylá rozhodnutí 3 až 7 jako seznam s doporučením.
3. Přepis kapitoly o struktuře repozitáře v `README_GUIDE_PROJECT` s tabulkou skupin.
4. Šablony: `pyproject` s `TODO`, `CHANGELOG`, zápatí README, `.gitignore`, `.gitattributes`, `tests.yml`.
5. Rozbalovač a generátor jako jeden nástroj.
6. Sjednocení inventury nástrojů a rozšíření `check_docs.py` a `check_links.py`.
7. Definice kontroly před 1.0.0 a vstupní `README_GUIDE.md`.

Reálně se v jednom vlákně dostaneme asi ke krokům 1 až 5, takže zbytek bych nechal na další vlákno a na dodělání. Audit bych jako dřív nechal samostatně.

## Co bych potřeboval vidět (jen výběr)

- Aktuální `.gitignore` a `.gitattributes`, pokud existují.
- Starting pack: strom a soubory.
- `pyproject.toml`, hlavičku `CHANGELOG.md` a `tests.yml` z `extractor` a z jedné starší knihovny (např. `exception`).
- Co je `_create_code_zip.py` a proč jsou ve stromu zipy.
- Krátký vzorek `markdown_batch.txt`.
- Jak dnes vydáváš na PyPI (twine, trusted publishing, ruční?).
- Co je dnes v anchor, hlavně složka `_guide`.
- Které testovací soubory v kořeni `tests/` má každá knihovna.

Až budou hotové guide pro testy a kód, přidej je, protože toto vlákno je z nich skládá.

# Dotaz:

Ahojky :-)

Tak pro mě je tu nový den a tedy teprve si jdu pro kafe, ale abch si tu udělal časovnou kotvu od které se počítá 5h okno pro free kredtit, tak aby až ho vyčepráme se stihl ještě před vycházkou se psem obonovit.

A tedy jdu si teprve pro kafe tak aby to mělo aspoň nějakou hodnotu, tento vstup, tak ti zde zatím naposílám ukázky těch souborů nad kerými budme pracovat a ani na to nějak nereaguj, jen si je zase načti, a až se vrátím s kafem tak zareaguji nejprve na všechno co jsi mi napsal v této předešlé odpovědi, a tedy až pak budeme vše dále rozvíjet - ale tedy nejprve časová kotva v podobě těchto souborů:

a tedy jak jsem psal - stačí jen napsat že jsi si to přečetl a že čekáč na to až rozeberu všechno co jsi mi napsal v předešlé odpovědi, a tedy až pak nad tím vším začneme dumat a vytvářek kostru jak to vše uchopit :-)

# Claude:

Přečteno, všech dvanáct souborů:
- `_gitignore` a `LICENSE`
- `_create_code_zip.py`
- tři `CHANGELOG` (`cli`, `file`, `logger`)
- tři `pyproject` (`cli`, `extractor`, `text`)
- `tests.yml`
- `markdown_batch.txt`
- `upload_instrukce.md`

Teď čekám, až se vrátíš s kafem a projdeš moji předchozí odpověď. Potom spolu začneme skládat kostru. Příjemné kafe :-)

# Dotaz:

Ahojky :-)

Tak já už po snídani a tedy můžeme se pustit do práce :-)

A tedy začnu s tím co se mi od včera rozleželo v hlavě - a tedy že pro to co tvoříme v těchto osledních vláknech vytvořím samostatnou nultou knihovnu (nultou jako anorch) a pojmenuji ji simplibs-giude, tak ať to má nějakou poetiku a odkazuje to trochu na to že se jedná o rozšíření konceptu jakými je třeba google guide :-)

A tedy tím získáme vlastní platformu která se věnuje jen této části a tedy i to že se bude mít vlastní pypi a install, takže bude možné používat oi terminálové příkazy a tedy otevírá se prostor na to, aby kromě jen popisu toho jak se to  má dělat obsahovala i nástroje které s vytvářením dalších knihoven můžou být nápomocné :-)

V tu chvíli by vlastně samotný guide který nyní tvoříme byl jen začátek - základ toho co pak by tato knihovna mohla nabízet :-)

Takže pak si ji představuji tak že zde ude jedno hlavní readme které bude odkazovat na všechna pomocné a bude koncipované tak, aby dalo kompletní vhled a vše spárávně uvedlo a dalo do souvislostí, a tedy pomocné readme se pak budou věnovat jednotlivým oblastem - a ted yi pro nás pak z toho plyne, že kyž v nějakém vláknu budu chtít od tebe třeba nějakou rvizi starčích knihoven, dám ti přečíít kompletní obsah tohoto guidu - a když budeme tvořit novou, a bude me ji tvořit zase na tři vlákna, kde první bude řešit kod, druhé testy a třetí dokumentaci a uploud - tak aby byli šetrné ke kreditu a netrpěli rychlím zpotřebováváním kreditu čistě jen na základě dlouhého vlákna - tak pak ti budu dávat jen ty části které budeou relevantní k práci tak abych ti držel paměť co nejvíce nezatíženou nevyužitelnými daty pro daný úkol. A tedy guid pak bude sloužit oběma světům, kdy hlavní readme bude sezamovat se vším ve správném posloupnosti a zároveň zde bude i separace podle toho co je pro danou část vývoje potřeba :-)

A tedy kromě toho se pak otevírá prostor aby zde byli různé nástroje kontrolujicí a testující že je vše správně a třeba nástroje pomáhající vytvořit prostředí pro novou knihovnu skrze nástoje knihovny a terminál.

Takže ototo je tedy hlavní vizdee dnešního dne a směr kam kráčíme od tud :-)

A tedy to na co se dneska zaměříme je nejprve vytvořit zbylé reamde a  podklady pro tuto část (tedy proot jsem ti dal jen te  jeden handout protože to je to co nás zde čeká.

A tedy po tomto vláknu vbude ještě jednou finální vlákno, kde si projdeme výstupy ze všech vláken dohromady a dohladíme to tak aby to vše bylo v harmonii a působilo uceleně :-)

Takže z tohoto pohledu je pro nás nejdůkležitější umět pospsat strukturu a správně si zhodnotit co je deterministické a co se dá odvodit - moc se mi mimo jiné líbý nápad s TODO komentáři pro pyproject to je přesně to co je výborný nápad jak mít kontrolu nad tím že vše bylo učitněo před tím než se jde na uploud :-)

S tím že takto můžeme přistupovat i k jednotliváým prvkům, kde prvky jako je licence prostě jen vytvoříme jako tepmlete které se nikdy nemění, a u dalších použijeme pak TODO kometnáře radící a popisující obsah kterými bmají být nahrazeny :-)

A ted ypotom se zaměříme na to jak to celé zautomatizovat - ale jako první krok, je nejprve vytvořit a popsat samotné soubory a prvky které josu potřeba aby knihovna měla a jak mají být definované  -a až budeme mít tyto podklady zaměříme se na to jak to celé dále posunout a případně zautomatizovat - takže otázku automatizace bych nechal až na konec tohoto vlákna tedy až budeme mít nejprve bvytvořené readme popisující tuto část a zároveň i všechny teplate a mustry, které budou třeba a na kterých pak dále budeme stavět :-)

A tedy mohli bychom to udělal podobně jako jsme to dělil ve vláknu pro kod, tedy že jsi mi na základě toho co jsi si načetl z kodu pokládal otázky, tak aby samotný readme nebyl jen seznamem požadavků nebo pravidle, ale aby byl zároveň i vysvětlením, protč je to tak a co tím sledujem :-)
Tedy vytvořit i popis toho co je za tím a proč je to tak udělané a k čemu je to dobré - toto je podle mě důležitý prvek na který se často zapomíná, že nejde jen o to říci jak, ale hlavně i vysvětlit proč, protože to pak fixuje nabitou znalost a mozek si to tak i lépe pamatuje (tedy alespoň mozek dislektika) :-)

A tedy nyní k bodum které jsi mi vypsal v té před-předešlé odpovědi:

A tedy líbí se mi to rozdělení na 4 kategerie souborů - to určitě něv nějaké formě pouřžijeme s tím že i takto separátně můžeme ty kategorie řešit, kdy nejsnadnější bude "Doslovná kopie", zde se jen bude popiovat co a jak a tedy i proč, ale nic více, takže toto bude vcelku jednoduchá část :-) "Šablona s doplněním" pak bude ten nejvíce důležitý prvek a nejvíce asi nás bude stát úsilí a tedy rozhodně toto je to hlavní co v tomto vláknu budeme děal :-) "Vznikne samo" - by mohla bt další část která jen bude popisovat cozaběhnuté způsoby a styl práce, a tak trochu může být tato část dohromady i s "Tvoje pracovní věci" - tedy moje osobní věci :-) A tedy zde by pak mohl být i styl práce popsání jak se nám spolu dobře pracuje co dobře funguje - kde ted jednaz těch hlavních věcí je že třeba všechny sporné body mi dáváš jako otázku s možnostma kde u každé možnosti napíšeš její vyýhody a případné zápory a na konci mi napíšeš jaké je tvoje doporučení a proč - a tedy tato drobnost sama o sobě mi šetří tolik času a tolik pomáhá, že by to mělo být něco jako základní úmluva každé naší spolupráce - a takových drobností je pak více - například to že když po mě chceš abych něco mnil v kodu, nenapíše větu, ale vždy tě žádám aby jsi napsal odstavec který se mění a pod to za so ho změnit, tak aby já mohl jen použít najít a nahradit a tedy zase nulový mentální overhead z mojí strany, a i z tvé protože pak tinemusím pokládat doplňujíc dotazy - stejně tak jako hlášení všech změn a případných podnětů do chatu, tak aby byl izde zaznamenané, protže z nich pak čerpám, a kolikrát na konci vlákna si nje nechám všechny od tebe shrnout abych zkontrolovat zda je vše pořešené a nebo něco je potřeba ještě pořešit - a ted yopět výhodna nejen pro mě le i pro tebe, protože pak enemusíš procházet všechno sco jsi vytvořil ale jen to co jsi mi napsa do chatu.

Takže totot vše bych chtěl doguide zahrnout také ta abychom z toho společně mohli težit - a tedy znovu jen zde podotýkám, že i přs to že guide bude veřejná knihovna a kdokoliv si ho může stáhnout na na jeho základě pracovat dál budeli chtít - tak jeho primárním cílem je naše spolupráce, tak abych už nemusel nic z toho znovu popisovat když je třeba a jen vzít to co budeme mít v guidu a předat ti to a po té rovnou začít pracovat - takže to je největší cenost tohot guidu na kterém pracujeme a moje hlavní motivace :-)

A tedy z tohoto pohledu pak i budeme v tomto nebo v dalším vláknu kde budeme dělat poheld nad tím vším dělat i úvodníky pro každou sekci - ted yněco co ti zkopíruji do vlákna kde budeme dělat kod, nebo testy neb dokumentaci a tam bude vše podstatné na čem pracujemea v jaká jsme fázi z těchto tří a tedy pak k tomu budu dodávta potřebné guide readme a tedy po takovéto úvodní správě kde nebudu muset psát cokoliv navíc budeš připraven a v dalším dotaze pak už jen popíšu to na čem aktálně pracujeme a rovnou se pustíme do práce - a tedy je mi jasné že je to tak trochu předčasné toto takto popisovat, ale zase na druhou stranu je podle mě dobré aby jsi mi viděl co nejvíce do hlavi a viděl i to kam to vše chci směrovat a tedy co je mojí motivací :-)

A tedy to co bych chtěl od tebe v alším vláknu aby jsi nám tedy vytvořil ikenerář pro toto vlákno a s tím že pro všechny body by zde nejprve měla přijít část kdy si budeš dávat věci dohromady a to sytylem kdy mi budeš pokládat otázky tak aby jsi si vyřešil všechny nejasnosti (podobně jako jsme to dělali ve vláknu pro kod) - mimochodem toto je také moc dobrý způsob - tedy styl kdy já jsemv roli předavače a ty jsi v roli žadatele a tskládáš si tak vlastní mozaijku dat z toho co si ode mě vyžádáš - kdy tobě se tak doplňují prázdná místa a mě se tím čšetří to že všechno to co už máš nemusím znovu popisovat a soustředíme se tak na to podstatné - takže to je další adtept pro část ideál spolupráce a jak nám to spolu nejvíce jde dohroomady :-)

A ted y toto si můžeme zahrát i v těchto pár dalších dotazech a tedy poprsím tě ab jsi si to tedy nyní vše nějak shrnul a vymaslel plán tohoto vlákna kterého se pak budeš držet, a rovnu se pak můžeš začít ptát na to vše cotě zajímá - a nebo co by bylo dobré, kdybys mi vytvořil plán na toto vláknou a pak i rovnou vytvořil handout pro to vlákno další kde už budeme pracovat nad všemi daty a dohlazovat dto do konečné podoby simplibs-guide :-)

a ted ypřepiš mi tam i všechny tyto podněty a vše co jsi se dozvěděl i nyní, protože ne všemu se budeme věnvat v tomto vláknu  - uvidíme co zde vše stihnem  - a ted yvyužijeme toho že to nyní máš takto vše uceleně ve své paměti a rovnou si předpřipravíme handout pro další vláknou, tak aby po té co toto doknčíme jsme plynule mohli pokračovat dál a vše dotáhnout :-)

# Claude:

Ahoj :-) Handout je hotový jako `HANDOUT_4_FINALNI_VLAKNO_A_SIMPLIBS_GUIDE.md`. Je to verze 0: na konci tohoto vlákna ho aktualizuju o rozhodnutí. Vejde se do něj vize `simplibs-guide`, tvoje úmluva o spolupráci, stav všech částí, poznatky z podkladů a backlog pro finální vlákno.

## Jak tomu rozumím

- `simplibs-guide` je nová knihovna úrovně 00 s vlastním PyPI a příkazy. Tím je rozhodnuto, že nástroje budou žít v knihovně, ne ve složce. Předpokládám jméno `simplibs-guide` a import `simplibs.guide`.
- Tvoje čtyři kategorie souborů beru jako hotové, nejdůležitější je „šablona s doplněním“. `TODO` značky jsou schválené.
- Automatizace přijde až na konec vlákna.
- Každá kapitola má pravidlo, důvod, ukázku a výjimku.
- Úmluvu o spolupráci (ptám se já, otázky s plusy a minusy a doporučením, změny jako najít a nahradit, hlášení do chatu, souhrn na konci) zapíšu jako kapitolu guide.

## Plán vlákna

1. Otázky 1 až 8 níže (jedna dávka, odpovíš na kolik chceš).
2. Zbylé drobnosti jako seznam s doporučením: konce řádků, `py.typed`, ochrana proti přepsání, minimální test, tabulka „vznikne samo“.
3. Kapitola o struktuře repozitáře s tabulkou čtyř kategorií. Nahradí `README_GUIDE_PROJECT`.
4. Šablony: `.gitignore`, `.gitattributes`, `LICENSE`, `tests.yml`, `pyproject` s `TODO`, `CHANGELOG`, zápatí README.
5. Kapitola o vydání na PyPI. Vyjde z tvého itineráře, který opravím.
6. Automatizace: generátor a rozbalovač jako jeden nástroj.

Co se nestihne, přechází do handoutu pro finální vlákno.

## Otázky

**1. Co je v kole `simplibs-guide`?**
- **A. Nástroje a šablony, texty guide jen na GitHubu.** Kolo je malé, ale texty se při použití nástrojů nedají přečíst offline.
- **B. Nástroje, šablony i texty.** Všechno je pohromadě a verze guide je zároveň verze standardu. Knihovnu pak jde před 1.0.0kontrolovat proti konkrétní verzi guide. Kolo je větší a změna textu znamená nové vydání.
- **C. Texty zvlášť od nástrojů.** Je to čistší, ale přibude repozitář.

Doporučuju B. Šablony musí být v kole tak jako tak, aby generátor fungoval po `pip install`.

**2. Závislosti guide knihovny?**
- **A. Žádné.** Nástroj se nainstaluje kamkoli a drží se pravidla, že vrstvy se dívají jen doleva. Nemůže ale používat karty výjimek ani `prompt_*` z `simplibs-cli`.
- **B. Použít `simplibs-exception` a `simplibs-cli`.** Je to dogfooding, ale instalace guide táhne půlku systému a vzniká cyklus se zásadou, že úroveň 00 nic nepotřebuje.

Doporučuju A. Je to nástroj, ne knihovna, takže stačí `argparse` a srozumitelné hlášky. Výjimku z pravidla o kartách ale musí guide výslovně popsat.

**3. Rok v `LICENSE`.** Dnes je všude 2025.
- **A. Pevný rok.** Je to doslovná kopie, ale u knihoven z jiného roku to nesedí.
- **B. Rok prvního vydání knihovny.** Doplní ho generátor a pak se nemění. Soubor už není doslovná kopie, ale šablona s jednou značkou.

Doporučuju B.

**4. Dolní meze závislostí v `pyproject`.**
- **A. Verze, v níž se objevila použitá funkce.** Je to nejpřesnější, ale musí se dohledávat.
- **B. Aktuální verze v okamžiku přidání závislosti.** Je to jednoduché a byla otestovaná. Zvyšuje se jen tehdy, když kód začne potřebovat novinku.
- **C. Nejnižší verze ověřená extra jobem v CI.** Je to nejpoctivější, ale CI se prodlouží.

Doporučuju B. Kontrolní nástroj pak ověří, že dolní mez není vyšší než nejnovější vydaná verze.

**5. Podsekce v `CHANGELOG`.** `cli` a `logger` mají *Typing, Documentation, Tests & CI, Dependencies, Exceptions*. `file` má místo toho *Package Layout* a *Quality Assurance* a zalamuje řádky.
- **A. Pevná slovní zásoba, jeden řádek = jedna odrážka.** Dá se kontrolovat skriptem.
- **B. Volné pojmenování.** Je to pružnější, ale knihovny se rozjedou.

Doporučuju A. Názvy domén zůstanou volné, protože se řídí `docs/`.

**6. Forma `TODO`.**
- **A. Jen komentář.** Soubor zůstane platný, a když na komentář zapomeneš, jde do světa (v `cli` se tak vodicí komentář `<!-- EVERY name… -->` opravdu dostal do vydaného CHANGELOGu).
- **B. Komentář i neplatná hodnota**, např. `description = "TODO(simplibs): one sentence"`. Zapomenutí se chytí hned, ale soubor je před doplněním „rozbitý“.

Doporučuju B u povinných hodnot a A u rad. Jedna značka `TODO(simplibs)` se ve všech typech souborů hledá `grep`em a zařadí se do kontrolního seznamu vydání.

**7. Proces vydání.**
- **A. Ruční `twine` s tokenem**, jak to děláš teď. Je to jednoduché a pod kontrolou, ale vyžaduje token a ruční kroky.
- **B. Trusted Publishing z GitHub Actions při vydání.** Odpadá token a vydání je opakovatelné. Vyžaduje to nastavení na PyPI u každé knihovny a já ho tady nemohu ověřit.

Doporučuju A do 1.0.0 a B zapsat jako zdokumentovanou volbu. Vylepšil bych to o `twine check dist/*` a o zkoušku instalace v čistém venv. Do itineráře zapracuju i opravy: `remote` míří na `simplibs-types`, nadpis říká TestPyPI, ale příkaz jde na ostré PyPI.

**8. Skripty v repozitářích** (`_create_code_zip.py` je v `src/…/` i v `tests/` a `script.py` v kořeni).
- **A. Kopie v každém repozitáři.** Fungují bez instalace, ale verze se rozejdou a `_create_code_zip.py` leží v balíčku, takže se pravděpodobně dostane do kola.
- **B. Příkazy z `simplibs-guide`** (`unpack`, `zip`). Jedna verze nástroje, repozitář zůstane čistý a v kořeni je jen ignorovaný dávkový soubor. Musí se ale nainstalovat (třeba přes `pipx`).
- **C. Obojí.** Příkaz plus volitelný malý spouštěč pro PyCharm.

Doporučuju B s tím, že malý spouštěč přidáme, pokud ti ho bude chybět. Dávkový soubor pak přejmenuj na `script_batch.txt` a přidej do `.gitignore`, jak jsi navrhoval.

## K čemu se hodí tvoje ukázky

- Z `.gitignore`: neznám `__NEW__/`. K čemu slouží, abych ho mohl popsat?
- Můžeš mi ukázat strom složky `_guide` v kotvě? V cestě je `05_structure`, takže předpokládám kapitoly 01 až 04, ale nevím, co v nich je.
- Rád bych viděl, jak vypadá `.gitattributes` v tvých repozitářích, pokud nějaký existuje.

Pokud na některou otázku neodpovíš, použiju doporučení. Až budeš mít chvilku, napiš odpovědi a půjdeme na krok 2.

# Dotaz:

Super a díky moc :-)

A tedy nejprve k těm dotazům - u 1 - 6 souhlas s navrhnutým řešením :-)
U 7. také souhlas jen s malou úpravu - tedy že twine check dist jsem v návodu dříve měl a odstraníil jsem ho aby mě nemátl - tak nějak knihoven mám už vydaných přes 20 a nikd yjsem ho nepotřbeoval a ted yz toho pohledu mi to příjde jako zcela zbytečný krok - a tedy klidně ho uvést ale jasně ioznačen jako možnost, kteréá se vědomě přeskakuje, tedy je to vědomé rozhodnutí z mojí strany že tento krok nechci dělat - a tedy to neznaméená že nemůže být zmíněnáý a popsaný, ale neměl by byýt v hlavním proudy ale spíše jako doplněk pro případ kdyby byl někdy chtěný :-)
Ale toto je malá drobnost a počítám že až dojdeme sem tak to vše stejně ještě budeme řšit a dávat si dohromady to jak by to mohlo vypadat, takže na to ještě hodně času :-)

8. V tom seznamu souborů který jsi viděl jsou nějaké věci navíc které tam být nemají a na repozitři nejsou právě proto že kdykoliv dělám uploud tak si vše uklidím a schovám do __DOC__ složky, takže tyto soubory - a ani skritp a cokoliv dalšího nefihguruje v repozitáři - a tedy až budeme se věnovat těmto nástrojům které používám k práci pak vymyslíme jak přesně to uchopíme, tedy asi pro jistotu je napevno vyloučíme v gitignore, pro jistotu kdyby v kodu někdy zůstali - a tedy před tím se nad nimi i zamyslíme a vymyslíme deální místo pro ně ideální podobu a název - takže to je vše roto doplňující kolem co nás zde asi také čeká - přeci jenom vše vzniká hodě spontálně a postupně až používáním se rýsují nástroje kteréjsou skutečně třeba a s kterými se dobře pracujem a tedy ten skript pro vytvoření zipu je jedním z těch drohných nástrojů, který mi dokáže udělat zip bez pycache souborů  a ted ytaké ho pak malinko rozšíříme aby přeskakovla vše z git ignore a tedy dokázal generovat zip s totožným obsahem toho co je na repozitáři v githabu :-) Ale i o tom až p tom .-) Až to bude aktuální téma :-)


A tedy nyí bych navázal na ten první bod a tedy budeme se věnovat těm souborům které jsou třeba a ted yznovu si projeď to co jsem ti napsal:



A tedy nyní si můžeme rozebrat jako tto podchytit a jak to rozvéstst :-)

S tím že už mám hotovo vše ostatní - ppis readmes - code - rtestů a tedy nastavenou nějakou základní strukturu pro část s readmes:
docs/code_guides
docs/code_guides/class.template.py
docs/code_guides/definition.template.py
docs/code_guides/init.template.py
docs/code_guides/logic_function.template.py
docs/code_guides/raiser.template.py
docs/code_guides/README_GUIDE_CODE.md
docs/code_guides/rule.template.py
docs/code_guides/section_code_classes.md
docs/code_guides/section_code_design_notes.md
docs/code_guides/section_code_validation_exceptions.md
docs/readme_guides
docs/readme_guides/helper_readmes
docs/readme_guides/helper_readmes/examples
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_LOGGER_SIMPLELOGGER.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_PATH_ENSURE.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_PATH_RULES.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_TEXT_ACTIONS.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_TEXT_ANNOTATIONS.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_TEXT_PRESETS.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_CARDS_TEXT_REMOVE.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_SINGLE_VALIDATE_INT.md
docs/readme_guides/helper_readmes/examples/EXAMPLE_TABLES_STYLE_PRESETS.md
docs/readme_guides/helper_readmes/CARD_VARIANTS.template.md
docs/readme_guides/helper_readmes/README_GUIDE_HELPER_READMES.md
docs/readme_guides/helper_readmes/README_HELPER_CARDS.template.md
docs/readme_guides/helper_readmes/README_HELPER_SINGLE.template.md
docs/readme_guides/main_readmes
docs/readme_guides/main_readmes/examples
docs/readme_guides/main_readmes/examples/EXAMPLE_CLI.md
docs/readme_guides/main_readmes/examples/EXAMPLE_EXTRACTOR_PYTHON.md
docs/readme_guides/main_readmes/examples/EXAMPLE_STYLE.md
docs/readme_guides/main_readmes/examples/EXAMPLE_TEXT.md
docs/readme_guides/main_readmes/ABOUT_SIMPLIBS.md
docs/readme_guides/main_readmes/AUDIT_MAIN_READMES.md
docs/readme_guides/main_readmes/README_GUIDE_MAIN_README.md
docs/readme_guides/main_readmes/README_MAIN.template.md
docs/tests_guides
docs/tests_guides/templates
docs/tests_guides/templates/conftest.template.py
docs/tests_guides/templates/create_files.template.py
docs/tests_guides/templates/patch.template.py
docs/tests_guides/templates/pyproject_tests.template.toml
docs/tests_guides/templates/test_architecture.template.py
docs/tests_guides/templates/test_public_api.template.py
docs/tests_guides/templates/tests.yml.template
docs/tests_guides/templates/TESTS_BRIEF.template.md
docs/tests_guides/README_GUIDE_TESTS.md
docs/tests_guides/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md
docs/tests_guides/README_GUIDE_WORKFLOW.md
docs/tests_guides/section_testing_recipes.md
docs/tests_guides/section_testing_setup.md
docs/tests_guides/section_testing_tools.md

A tedy jak můžeš vidět zatím je hodně hrubá a jen jdou do šuplíčků nasypané různé soubory z různých vláken a ted yvytváří na první pohled trochu nesourodý poit -ale to je něco co právě budeme postupně řešit až v tom posledním (příštím) vláknu - a tedy zatím je jen ptakto ti předávám, třeba kdyby jsi z toho chtěl něco vidět a nebo kdyby jsi měl nějaké postřehy už takto ke struktuře :-)

A ted yzde je pak jen zase pro ukázku předpřipravená struktura pro kody:
src
src/simplibs
src/simplibs/guide
src/simplibs/guide/cli
src/simplibs/guide/cli/__init__.py
src/simplibs/guide/tools
src/simplibs/guide/tools/__init__.py
src/simplibs/guide/__init__.py

ted yvše je prázdné a doplnovatto asi také budeme až v tom dalším vláknu , kde vy tools asi budou různé skrpitoty apomocné nástorje a  v cli logika pro terminálové příkazy - ale zase je to jen rychlé a orienčtační zachhycení myšlenky na které pak budeme pozděnji pracovat a která se tedy může ještě měnit :-)

A tedy my se koncentrujeme na naší část což je popis struktury knihovny a procesu vytváření s tím že kdyby jsi cokoliv chtěl vidět z toho co už máme, je to také k dispozici a stačí napsat :-)

# Claude:

Díky, 1 až 6 beru jako potvrzené. Bod 7 zapisuju takhle: `twine check` bude v kapitole o vydání jako označený volitelný krok, který se vědomě přeskakuje, mimo hlavní proud. K bodu 8 beru na vědomí, že `script.py`, dávkový soubor, opravné skripty i `_create_code_zip.py` v repozitáři nejsou, protože je před uploadem uklízíš do `__DOC__`. Moje obava, že se `_create_code_zip.py` dostane do kola, tedy platí jen při zapomenutí, a opravím ji v handoutu na konci vlákna. Do `.gitignore` je pak přidáme jen pro jistotu, až budeme řešit nástroje.

## Co vidím ve tvé struktuře

- **Šablony pojmenováváš převážně `jméno.template.přípona`.** `tests.yml.template` má pořadí obrácené. Generátor bude potřebovat jedno pravidlo, takže bych sjednotil na `tests.template.yml`.
- **Šablony souborů s tečkou na začátku** (`.gitignore`, `.gitattributes`) se nesmí jmenovat stejně uvnitř guide repozitáře, jinak by fungovaly jako skutečné soubory. Ty ses už vyřešil předponou `_gitignore`. Generátor by ji při zakládání přejmenoval.
- **Z jiných vláken už máš šablony, které se překrývají s naším tématem:** `tests.yml.template`, `pyproject_tests.template.toml`, `init.template.py`, `README_MAIN.template.md`. A `create_files.template.py`, `patch.template.py` a `README_GUIDE_WORKFLOW.md` už pokrývají pracovní věci z kategorie 4. Než napíšu vlastní verze, musím vidět, co v nich je.
- **Technické omezení:** `package-data` v kole může brát jen soubory uvnitř balíčku `src/simplibs/guide/`. Šablony a texty ze `docs/` v kořeni by se do kola nedostaly (viz otázka B2).
- V `src/simplibs/guide/` zatím chybí `__main__.py`, `py.typed` a složka pro obsah. To je ale na další vlákno.

## Návrh kapitoly

Soubory bych rozdělil na pět skupin. Tvoje „šablona s doplněním“ se přirozeně dělí na odvozenou a autorskou:

| Skupina | Položky | Co o nich guide říká |
|---|---|---|
| 1. Doslovná kopie | `.gitignore`, `.gitattributes`, prázdný `py.typed`, legenda v `CHANGELOG` | co a proč; zdroj je jeden soubor |
| 2a. Odvozené ze jména | `tests.yml` (`--cov=…`), `LICENSE` (rok), `[project] name`, `urls`, `source`, `package-data` | pravidla odvození, doplní generátor |
| 2b. Doplní autor (`TODO`) | `description`, `keywords`, `classifiers`, `dependencies`, hlavička `CHANGELOG`, zápatí `README.md`, `__init__.py` | šablona s komentáři „co sem dopsat“ a proč |
| 3. Vznikne samo | `.coverage`, `dist`, `build`, `*.egg-info`, `.pytest_cache`, `__pycache__`, `htmlcov`, `.venv`, `.idea` | tabulka: kdo to vytváří, proč se ignoruje |
| 4. Mimo repozitář | `__DOC__`, dávkový soubor, `script.py`, opravné skripty | styl práce, odkaz na kapitolu Spolupráce |

Navrhuju tři soubory v nové složce `docs/structure_guides/`:
- `README_GUIDE_STRUCTURE.md`: mapa repozitáře, pravidla jmen, soubory po skupinách, kontrolní seznam „kostra je hotová“
- `README_GUIDE_RELEASE.md`: proces vydání
- `README_GUIDE_COLLABORATION.md`: styl práce a skupina 4

Díky tomu každé vlákno (kód, testy, dokumentace a upload) dostane jen to, co potřebuje.

## Otázky

**B1. Překrývající se šablony: kdo je zdroj pravdy?**
- **A. Kapitola o struktuře vlastní celé soubory** (`pyproject`, `tests.yml`, `.gitignore`, `LICENSE`). Guide testů na ně odkazuje a drží jen věci specifické pro testy (`conftest`, `test_architecture`). Je jedno místo, ale musí se to dohodnout s guide testů.
- **B. Každé vlákno drží své.** Nic se nemusí měnit, ale `pyproject` bude existovat ve dvou verzích.
- **C. Nechat duplicitu a vyřešit až v auditu.** Je to nejrychlejší, ale riziko rozporů zůstane.

Doporučuju A. Nejdřív ale potřebuju vidět ty soubory, abych věděl, co v nich je.

**B2. Kde fyzicky žijí texty a šablony?**
- **A. Všechno uvnitř balíčku** (např. `src/simplibs/guide/content/`), `docs/` v kořeni zůstane jen pro README. Jedna kopie, vše v kole, generátor funguje po `pip install`. GitHub ale ukazuje texty hlouběji.
- **B. `docs/` v kořeni a při sestavení se zkopíruje do balíčku.** Zůstane to přehledné, ale přibude build krok a riziko rozjetých kopií.
- **C. Texty ve `docs/`, jen šablony v balíčku.** Odkazy z textů na šablony pak v nainstalované verzi nefungují.

Doporučuju A.

**B3. Tvar jména:** v zadání máš `simplibs-extractor_html` (pomlčka po prefixu, podtržítka uvnitř). Mám v pravidlech odvození zachovat přesně tento tvar pro PyPI i GitHub a import `simplibs.extractor_html`?
- **A. Zachovat tvůj tvar všude.** Je to jedno pravidlo a odpovídá zadání. PyPI to sama zobrazí s pomlčkou.
- **B. Pomlčka na PyPI a GitHubu, podtržítko jen v importu.** Je to konvenční, ale pravidlo má dva tvary.

Doporučuju A.

**B4. Tři soubory ve `docs/structure_guides/`** (STRUCTURE, RELEASE, COLLABORATION), jak jsem je navrhl výše, nebo jeden velký? Doporučuju tři, kvůli dávkování kontextu.

**B5. Rychlé potvrzení čtyř věcí** (doporučuju vždy ano):
- `py.typed` jako standard pro každou knihovnu (kontrolní nástroj ověří, že je v kole)
- `.gitattributes` s `* text=auto eol=lf`
- tabulka „Vznikne samo“, a `.git` a `.venv` v ní jen jednou větou
- minimální test v kostře, aby prázdné `tests/` neskončilo chybou

A znovu k věci, kterou jsi nezmínil: k čemu je v `.gitignore` řádek `__NEW__/`?

## Co potřebuju vidět

1. `tests.yml.template`
2. `pyproject_tests.template.toml`
3. `README_GUIDE_WORKFLOW.md`
4. `create_files.template.py`
5. `README_MAIN.template.md` (kvůli zápatí)
6. `init.template.py`

Až odpovíš na B1 až B5 a pošleš soubory, napíšu osnovu `README_GUIDE_STRUCTURE.md` ke schválení.

# Dotaz:

Super a díky moc :-)

A tedy jen takto na úvod co mě napadlo jask se dá koukat i na toto vlákno a ty pedešlé - jako na přípravnou fázy pro to poslední vlákno - tedy něco jako dolování dat z kterých pak  vposledním vláknu vytvoříme obsah celé lknihovnby pro guide - takže si mometnálně vytváříme podklady z kterých pak budeme čerpat a skládat je do jednotné formy - takže je zde určitá volnost na to to nemít ještě úplně zcela správně as tím že pak se to případně ještě doladí - ale zase na druhou stranu je chcem udělat tak abychom v tom dalším vláknu s nima měli co nejméně práce a ted ymohli rovnou operovat nad nimi .-)

A tedy to co mě napadlo že nejprve bychom mohli vytvořit všechny teplate soubory - s tím že až pak bychom psali jednotlivé readme která by eje popisovali a dodávali by potřebné informace pro celý proces - tak nějak si říkám, že je to asi více normální cesta  - ed ypodklady pro templete soubory jsiž máme  a mámo jich hodně a jakmile budeme mít jasně definované podoby teplates souborů, bude pak snadné pro ně psát i guide :-)

A etd yk otázkám:
B1)
zde jsem spíše proto abych ti nahrál všechno to co vidíš ve struktuře a co se dotáýká i toho co máme za úkol tady a buď ppoužijeme to co máme a nebo vytvoříme lepší verzy a já rovnou to původní smažu tedy abychom pak nemsueli ttuto práci dělat v závěrečném vláknu, které by mělo operovat nad všem soubory a dát jim konečnou podobu a ohlídat že jsou smysluplné a vnitřně konzistentní - a ted ypro to je dobré že vše to co je zdovjené a váže se k náplni tohoto vlákna, tak aby bylo probráno zde :-)
A ted ynapiš mi všechny soubor ykteré chceš popsal a já ti je dopošlu :-)

B2)
Toto asi budeme řešit až v tom posledním vláknu, zatím tedy děláme hrubý zběr podkladů a dat, a ted yzatím je to do té doby ve složce docs, která je primárně určená v jiných knihovnách promocné readmes - a ted ynám zde zatím plní úlohu, že co je v ní, to postupuje pdo zpracování v konečném vláknu, takže i mi v otmto vláknu budeme zapisovat do ní a jen si zde vytvoříme novou složku třeba strukture_guides, či tak něco :-)

B3)
zde je to tak že samotná knihovna je ve složce kde jsou jen "-" znaky a ted ytak se jmenuje i repozitář na git hub - ted ypro knihovnu extractor python je to simplibs-extractor-python - a tedy to je i forma pro instalaci:  pip install simplibs-extractor-python

ale uvnitř knihovny je to pak už jako simplibs.extractor_python - tedy toto je forma importu a tedy důvod je že mi přijde že tekto je to správné a tedy klidmě mi to ješt ězhodnoť - zde ej ukázka této knihovny:
.github
.venv
__DOC__
dist
docs
src
src/simplibs
src/simplibs/extractor_python
src/simplibs/extractor_python/actions
src/simplibs/extractor_python/annotations
src/simplibs/extractor_python/constants
src/simplibs/extractor_python/file_rules
src/simplibs/extractor_python/logic
src/simplibs/extractor_python/plugin
src/simplibs/extractor_python/presets
src/simplibs/extractor_python/profiles
src/simplibs/extractor_python/__init__.py
src/simplibs/extractor_python/py.typed
src/simplibs_extractor_python.egg-info
tests
.coverage
.gitignore
CHANGELOG.md
LICENSE
pyproject.toml
README.md

ted yabsolutní importy vypadají nějak takto:
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON\simplibs-extractor-python
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON\simplibs-extractor-python\src
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON\simplibs-extractor-python\src\simplibs
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON\simplibs-extractor-python\src\simplibs\extractor_python
G:\!!!PYTHON\simplibs\LIBS\03-02__EXTRACTOR_PYTHON\simplibs-extractor-python\src\simplibs\extractor_python\__init__.py

Takže toto mi klidně ještě nějak rozeber a zhodnoť :-)

B5)
Zde asi plný souhlas a jen mi vysvětli co je to .`gitattributes - jde tedy o prvek který jsem ještě nikdy nepoužil`  a ted ypodle toho že už ho zmiňuješ potřtí dá se předpokládát že jde o něco čemu bych měl věnovat pozornost tak budu rád když mi k tomu řekneš coto je , co to dělá a jaké jsou toho specifika a výhody :-)

A tedy zde jsou pak ty soubory které jsi zmínil že by se ti hodilo vidět, s tím že kdyby cokoliv další stačí napsat:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/tests.yml.template
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/pyproject_tests.template.toml
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/README_GUIDE_WORKFLOW.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/create_files.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/readme_guides/main_readmes/README_MAIN.template.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/code_guides/init.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/code_guides/rule.template.py


S tím že opravdu budeli se ti hodtit i cokoliv dalšího napiiš, přeci jenom toto je už předposlední vlákno a ted yje doré ty věci neuspěchat a udělat pořádně :-)

S tím že jsem ti tam dal i rule.template.py jen jako námět k diskuzi, kdy momentálně mi ho pycharm podtrháá kuli tomuto importu:

```
from .._validations import validate_<param>_is_<what>
```

A této definic:

```
class <RuleName>(Rule):
```

A tedy to mě pak vede k myšlence zda je lepší teplate vozy opravdu končit příponou a nebo raději slovem teplate, tak aby pycharm je něměl tendenci hodnotit - jakoé jsou plusi a mínusi těchto dvou varinat a ted yco by mi doporučil  a proč ?

# Claude:

Souhlasím, že šablony jdou první a README po nich. Jakmile je šablona definovaná, README už jen popisuje hotovou věc a nemusí si vymýšlet pravidla. Při čtení šablon jsem našel několik věcí, které ovlivní návrh.

## Co z šablon plyne

- **`tests.yml` je teď čistá kopie.** Používá `pytest --cov` bez jména a čte `source` z `pyproject`, takže v něm žádná část není odvozená. Přidal jsi do matice Python 3.14, ale skutečné `pyproject` souboru mají klasifikátory jen 3.11 až 3.13. Verze Pythonu je tak na čtyřech místech: `requires-python`, klasifikátory, odznak v README a matice v CI. To je typické pravidlo pro budoucí kontrolu.
- **`<NAME>` v README šabloně nestačí.** Stejný token je v `simplibs-<NAME>`, v `from simplibs.<NAME> import` i v `src/simplibs/<NAME>/`. U `extractor-python` by z toho vznikl neplatný import s pomlčkou, takže jména potřebují dva tvary (viz níže).
- **Tři styly zástupných značek:** `<name>` (pyproject), `<NAME>` (README) a `<RuleName>` (kód). Potřebujeme jedno pravidlo (otázka T2).
- **Patička README je hotová věc.** Je to doslovná kopie `ABOUT_SIMPLIBS.md`, takže ji může vkládat generátor. Řadí se do skupiny 1.
- **`pyproject_tests` šablona má `fail_under = 100`**, které skutečné `pyproject` soubory nemají (otázka T5).
- **`init.template.py` má tři varianty v jednom souboru.** Pro strukturu knihovny potřebuju jen variantu C (kořen), varianty A a B patří do guide kódu.
- **`README_GUIDE_WORKFLOW.md` je společný pro kód, testy i dokumentaci**, takže do `structure_guides` sedí víc než do `tests_guides` (otázka T4).
- **Drobnost:** `create_files` zapíše do prázdného souboru jeden `\n`. Pro prázdný `py.typed` je to jednořádková úprava. Zapíšu ji do backlogu.

## B3: jména

Tvoje konvence je správná a standardní. Distribuce se jmenuje s pomlčkami (`simplibs-extractor-python`), a to platí pro PyPI, repozitář, složku a `pip install`. Import má podtržítka (`simplibs.extractor_python`), protože pomlčka v identifikátoru nejde. PyPI navíc bere `-`, `_` a `.` jako totéž (PEP 503), takže i `pip install simplibs_extractor_python` funguje. Moje dřívější doporučení „zachovat tvar `simplibs-extractor_html` všude“ je tím zrušené: ten tvar byl jen příklad z tvé první zprávy.

Do guide bych napsal:

| Tvar | Příklad | Kde |
|---|---|---|
| distribuce | `extractor-python` | `[project] name` (s prefixem `simplibs-`), URL, odznaky, repozitář |
| import | `extractor_python` | `src/simplibs/<…>/`, `source=`, `package-data`, importy v README |
| egg-info | `simplibs_extractor_python` | vzniká samo |

Pravidlo: v názvu distribuce se nepoužívá podtržítko, aby šel převod `-` na `_` jednoznačně zpátky. Generátor se zeptá jednou na `extractor-python` a import odvodí.

Číslované složky v pracovním prostoru (`LIBS/03-02__EXTRACTOR_PYTHON/…`) jsou mimo repozitář. Dej vědět, jestli je chceš v guide jako volitelnou poznámku.

## `.gitattributes`

Je to soubor v kořeni repozitáře (commituje se), který říká gitu, **jak zacházet s konkrétními soubory**. Syntaxe je podobná `.gitignore`: vzor a atributy. Nejčastěji se používá na konce řádků.

- **`* text=auto eol=lf`**: git pozná textové soubory, v repozitáři je drží s LF a vždy je tak i vyčte, i na Windows.
- **`binary`** označí soubor, který se nemá upravovat ani porovnávat jako text (`*.zip binary`).
- **Další atributy** (`export-ignore`, `linguist-*` pro statistiku jazyků na GitHubu) se hodí výjimečně.

**Proč se hodí tobě:** pracuješ na Windows a matice v CI zahrnuje `windows-latest`, kde bývá `core.autocrlf` typicky `true`. Checkout tam může přepsat LF na CRLF a testy, které porovnávají přesný text (`file`, `text`, `extractor`, kde jsou konce řádků samotným předmětem práce), se pak můžou chovat jinak. `.gitattributes` putuje s repozitářem a přebije nastavení stroje. Navíc tvé skripty zapisují LF, zatímco `.gitignore` a `LICENSE` v repozitáři mají CRLF, takže máš smíšené konce řádků.

**Specifika:**
- Platí až po commitu. Existující soubory se přepíšou až po `git add --renormalize .`, což vytvoří jeden hlučný commit. U nových knihoven to nevadí, u starých bych to dělal samostatným commitem při revizi před 1.0.0.
- Textové `.bat` a `.cmd` soubory potřebují `eol=crlf`, ale žádné nemáš.

Šablona by měla dva řádky a patří do skupiny 1.

## Přípona šablony

Chytáš to správně: PyCharm podtrhává, protože `rule.template.py` končí na `.py` a všechny nástroje ho berou jako Python.

| | `jméno.template.py` (dnes) | `jméno.py.template` (navrhuju) |
|---|---|---|
| Nástroje | berou ho jako kód: červené chyby, `py_compile` z guide Workflow selže, formátovače a mypy se zastaví, `test_*.template.py` splňuje masku pytestu | ignorují ho podle přípony, bez výjimek |
| Čtení | zvýraznění syntaxe, náhled `.md` | prostý text (PyCharm si může říct o přiřazení typu, zvolíš Text) |
| Generátor | musí mít tabulku jmen | stačí `removesuffix(".template")`; vyřeší i tečkové soubory (`.gitignore.template` místo `_gitignore`) |
| Přechod | nic | přejmenovat a opravit odkazy v ostatních guide |

Třetí variantu (platné identifikátory místo `<RuleName>`) zamítám: import `from .._validations import …` by se stejně nepřeložil a šablona by přestala být na první pohled šablonou.

Doporučuju `.template` na konci. Nové šablony ze struktury budu psát rovnou tak, staré přejmenujeme jedním skriptem včetně oprav odkazů ve finálním vlákně.

## Potvrď

**T1. Přípona `.template` na konci** a plán přejmenování výše? Doporučuju ano.

**T2. Zástupné značky.**
- **A. Jedno pravidlo všude** (`@@TOKEN@@` pro odvozené, `TODO(simplibs)` pro doplňované). Je to jednotné, ale v README šabloně je kolem 40 `<…>` míst a převod je velký zásah.
- **B. Odvozené `@@TOKEN@@` všude, doplňované `TODO(simplibs)` v kódu a konfiguraci, v README `<…>` zůstanou.** README je prózou a stávající guide na `<…>` stojí. Kontrolní nástroj zná obojí.
- **C. Všude `<…>`.** Generátor pak neví, co je jeho a co tvé.

Doporučuju B.

**T3. Jména.** Potvrzuješ pravidlo výše (dva tvary + egg-info)? A ještě: prefix chyb a názvy `README_<…>_*.md` u `extractor-python`, jsou `EXTRACTOR_PYTHON_` a `README_EXTRACTOR_PYTHON_*`, nebo něco kratšího? Doporučuju výchozí odvození z importního jména velkými písmeny s tím, že se dá přepsat.

**T4. Workflow.** Navrhuju přesunout `README_GUIDE_WORKFLOW.md` do `structure_guides` a doplnit ho o tvoje úmluvy (otázky s plusy a minusy, hlášení změn). Patch skript zůstane pro dávky kódu a testů, najít a nahradit bude pro texty. `tests_guides` bude jen odkazovat. Doporučuju přesun.

**T5. `fail_under = 100`.** Je to záměr, že skutečné `pyproject` soubory ji nemají a zavádí ji až nová šablona? Doporučuju standard 100, protože tak to popisuje guide testů, ale vidět ho nechci přepsat.

## K čemu se tě ptám (B1)

Posílej podle priority:
1. **`starting pack`** (strom a soubory), abych viděl, co dnes kopíruješ do nové knihovny.
2. `ABOUT_SIMPLIBS.md`
3. `README_GUIDE_MAIN_README.md` (odznaky, patička, vazba Installation na pyproject)
4. `TESTS_BRIEF.template.md` a `patch.template.py`
5. `conftest.template.py`, `test_public_api.template.py` a `test_architecture.template.py` (kořenové testy každé knihovny, kvůli minimálnímu testu v kostře)
6. `README_GUIDE_TESTS.md` a `section_testing_setup.md` (pyproject a CI v guide testů)
7. `README_GUIDE_CODE.md` (kapitoly o rozložení balíčku a `__init__`)

## Co navrhuju vyrobit

Pořadí šablon: nejdřív skupina 1 (`.gitignore`, `.gitattributes`, `LICENSE`, `tests.yml`, prázdný `py.typed`), pak skupina 2 (`pyproject`, `CHANGELOG`, `__init__.py` kořene), nakonec minimální test. Až odpovíš na T1 až T5 a pošleš soubory, začnu skupinou 1.

# Dotaz:

file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/readme_guides/main_readmes/ABOUT_SIMPLIBS.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/readme_guides/main_readmes/README_GUIDE_MAIN_README.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/TESTS_BRIEF.template.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/patch.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/conftest.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/test_public_api.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/templates/test_architecture.template.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/README_GUIDE_TESTS.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/tests_guides/section_testing_setup.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/code_guides/README_GUIDE_CODE.md

Super a díky moc :-)

A tedy snad je to takto vše co jsi chtěl, s tím že kdyby něco chybělo a potřeboval jsi doposlat tak ještě napiš :-)

A tedy posílám i zip se starting pack, kde jsou všechny soubory které si vkládám do nového projektu - a tedy je to jen taková moje vlastní pracovní verze která postupně vzniklala a kde mám všechno co by se mi do startu mohlo hodit a s čím pak dále pracuji - s tím že v __DOC__ mám naopak i věci které nepoužívám, ale tak nějak beru to ta tak že __DOC__ je moje privátní složka a tak si do ní dávám i zbytečnosti, protože proč ne - což ale samo o sobě neznamená že když budeme pak dělat nějaký automat na vytváření prostředí, že tam vše musí být taky  -spíše naopak - a tedy toto toi vposílám jen že jsi to chtěl vidět a rozhodně ne tedy s tím že by to bylo nějak směrodatné  - spíše to beru že jsi to chtěl vdět jen pro inspiraci :-)

Co se týká těch dotazů, tak všude souhlasim s navrhnutým řešením, takže to tak i můžeš brát jako jže je to i moje volba.

A ted ynapiš zda potřebuješ ješt něco dalšího, a nebo zda se pustíme do díla :-)

# Claude:

Starting pack a oba guide jsem dočetl a teď z toho skládám první dávku šablon (skupina 1, doslovné kopie).

Nic dalšího nepotřebuju, takže se pustíme do díla. Starting pack i oba guide jsem dočetl a udělal jsem první dávku šablon. Je to `markdown_batch.txt` a spustíš ji svým `create_files`.

## Co dávka vytvoří

Čtyři soubory ve složce `docs/structure_guides/templates/`, všechny s LF:

- `.gitignore.template`: tvůj obsah beze změny, jen jsem přidal `.coverage.*` (guide testů ho zná, `pytest-cov` ho umí vytvořit) a sjednotil komentář u `__DOC__/` a `__NEW__/`.
- `.gitattributes.template`: `* text=auto eol=lf` plus `*.zip`, `*.png` a `*.jpg` jako binární.
- `LICENSE.template`: tvůj text s jediným zástupným místem `@@YEAR@@` místo roku.
- `tests.yml.template`: byte po bytu stejný jako tvůj aktuální. Do `structure_guides` ho přesouváme, takže původní ze `tests_guides/templates/` pak smaž.

Zavádím pravidlo, že **doslovná šablona je totožná s výsledným souborem**, bez hlavičky s návodem. Generátor ji pak jen zkopíruje a kontrola ji porovná s hotovým souborem. Návody patří do guide, ne do souboru.

Ověřil jsem jen to, co jde v pískovišti: všechny čtyři soubory se vytvoří tvým `create_files`, mají LF a `tests.yml.template` se shoduje s tím, který jsi poslal. Zda GitHub Actions v něm (`checkout@v7`, `setup-python@v6`) jsou aktuální, jsem neověřoval, a `.gitattributes` jsem na reálném repozitáři nezkoušel.

## Co jsem našel ve starting packu a guide

- **Starting pack není čistá kostra.** Je to kopie posledně dokončené knihovny: `pyproject` je celý `simplibs-exception` 1.0.2 se starým `pytest>=7`, bez `py.typed` v `package-data`, `tests.yml` je stará verze s `--cov=simplibs.cli`, `_CHANGELOG.md` je celý changelog `exception` a `src/simplibs/py.typed` leží o úroveň výš, než patří (`src/simplibs/<name>/`). Je to dobrý důvod, proč šablony vyrábíme znovu a nekopírujeme je.
- **V zipu jsou soubory `git_hub_acces_token.txt` a `github-recovery-codes.txt`.** Neotevřel jsem je. Pokud obsahují skutečné údaje, zip jsi mi poslal v chatu, takže bych token pro jistotu zneplatnil a vytvořil nový a recovery kódy vygeneroval znovu. Do automatu a do guide tyhle soubory nepatří.
- **`README_GUIDE_CODE` (kap. 13.3) si odporuje s Workflow:** oprava má být celý soubor pod stejným markerem, malé úpravy jako `apply_*.py` s `--dry-run`, kdežto Workflow říká opravy jen patchem (`patch_round_N.py`) a `--dry-run` zatím nezná. To podporuje T4: Workflow se stane rozhodujícím a kap. 13 na něj odkáže.
- **Kap. 13.3 zakazuje `TODO` v kódu,** zatímco naše značka `TODO(simplibs)` bude v souborech vzniklých ze šablon. Pravidlo upřesním: `TODO(simplibs)` smí být v `pyproject`, `CHANGELOG` a README jen do vydání a v `src/` se nesmí vyskytnout vůbec.
- **`README_GUIDE_MAIN_README` odkazuje na kotvu `README_GUIDE_PROJECT.md#testsyml-and-the-tests-badge`** a na `tools/check_links.py`. Nový guide struktury musí tu kotvu zachovat nebo se odkaz opraví při sjednocení.
- **Seznam závislostí v README musí odpovídat `pyproject`.** Dopíšu do kontrol.
- **`.gitignore` v guide testů** (`*.py[cod]`, `.coverage.*`) se liší od tvého skutečného. Skutečný je kanonický, snippet v guide pak nahradíme odkazem na šablonu.

## K čemu se ptám

1. **`__NEW__/` v `.gitignore`:** k čemu slouží? Zatím jsem ho nechal a popsal jako „scratch složky“, ale nevím, jestli to je přesně ono.
2. **`*.zip` v `.gitignore`:** ZIP z `_create_code_zip.py` skončí v `src/…/` a `tests/`.
   - **A. Přidat `*.zip`.** Zip se nikdy nedostane do repozitáře, ale schová i případné zipy jako testovací data.
   - **B. Nepřidávat.** Nic neschovává, ale zip se musí při uploadu uklidit ručně.
   - **C. Přidat jen konkrétní umístění**, např. `/src/simplibs/*/*.zip` a `/tests/*.zip`. Je to přesné, ale delší.

   Doporučuju C. Rozhodnutí můžeme nechat až na kapitolu o nástrojích.

Pokud jsi spokojený, další je skupina 2: `pyproject.toml.template` s `TODO(simplibs)`, hlavička `CHANGELOG.md.template`, kořenový `__init__.py.template` (varianta C) a minimální test. Začnu `pyproject`, ten bude nejobsáhlejší.

# Dotaz:

SUper a díky moc :-)

a tedy jen __NEW__ byla myšlena pro nov věci, ale už ji nepoužívám, ale jako koncept to tam klidně může zůstat :-)
.zip klidně dej do gitignore :-) Tak nějak pravděpopdobnost, že bude zip součástí knihovny je velmi malá, a kdyby byl tak se dá vždy zakomentovat.
A co se týká toho streating packu - tak jsem ti to deklaroval předem že se jedná jen o rychlý způsob jak jsem si chtěl usnadnit zakládání nových balíčků , a ted yje nějak přitrozené že jsem použil soubory některé z předešlých knihven které si pak ručně přepisuji - proto jsem psal že je zde spíše jen pro to že jsi ho vyloženě chctěl vidět, a ne púroto že by jsi z něm měl čerpat nějaká data - tak nějak mám za to že vše jsem si předali i bez něj - ale chtěl jsi ho vidět. tak ti ho posílám a laespoň to nyní výš :-D

Jinak ale super a tedy proptoím pokračuj dák :-)

# Claude:

Zapracováno: `__NEW__/` zůstává jako koncept a `*.zip` jde do `.gitignore`. Starting pack jsem bral jen jako pohled „co dnes děláš“, žádná data z něj nečerpám.

## Co dávka dělá

`markdown_batch.txt` je teď druhá dávka a přepisuje soubor se stejným jménem z první. Spusť `create_files`, potom `python patch_round_1.py` a patch pak smaž (běží jednou).

Dávka vytvoří:
- `pyproject.toml.template`
- `CHANGELOG.md.template`
- `__init__.py.template` (kořen knihovny, varianta C)
- `patch_round_1.py`, který přidá `*.zip` do `.gitignore.template`. Patch jsem použil místo přepsání souboru, jak říká Workflow.

Odvozená místa mají tokeny `@@NAME@@` (např. `extractor-python`), `@@IMPORT@@` (`extractor_python`) a `@@YEAR@@` v `LICENSE.template`. README bude potřebovat ještě `@@UPPER@@` (`EXTRACTOR_PYTHON`), ten přijde při převodu README šablony.

Doplňovaná místa mají `TODO(simplibs)` a v souborech `.toml` a `.py` záměrně stojí uvnitř hodnot. Dokud je nevyplníš, zůstane `description` s TODO textem, `dependencies` s neplatným požadavkem a `keywords` i `classifiers` s TODO položkou. Vodicí komentáře v Markdownu jsou jen `<!-- TODO(simplibs): … -->` (zapomenutý komentář z changelogu `cli` už by se nepřehlédl). Hlavička každé šablony taky obsahuje `TODO(simplibs)`, takže dokud ji nesmažeš, kontrola ji najde.

## Ověřeno a neověřeno

V pískovišti jsem nasimuloval celý průběh (dávka 1, dávka 2, patch) a zkusil dosazení pro `extractor-python`. Vyšlo, že:
- `pyproject` se po dosazení načte jako platné TOML, s `source` a `package-data` na `simplibs.extractor_python`,
- `__init__.py` je po dosazení platný Python a `_DESIGN_NOTES` je poslední příkaz,
- žádný token `@@…@@` nezůstane,
- patch zapsal `*.zip` na správné místo.

Neověřil jsem, že `pip install -e .` s nevyplněnými `dependencies` opravdu skončí chybou ani že PyPI odmítne neznámý klasifikátor. Obojí je jen moje předpoklad. Kontrolní nástroj zatím není. Do té doby stačí `grep -rn "TODO(simplibs)"` v kořeni knihovny.

## Rozhodnutí a poznatky z dávky

- Zdroj pro `pyproject` je teď jeden. Zahrnul jsem do něj i testovací část (`fail_under = 100`, `package-data`, Python 3.14 v klasifikátorech). `pyproject_tests.template.toml` a výňatek v `section_testing_setup.md` tak zůstávají jako duplicita, kterou odstraníme ve finálním vlákně.
- U `description` jsem do nápovědy dal „ends with a full stop“, protože skutečné popisy ho mají. Také bylo třeba přidat do klasifikátorů `Typing :: Typed`: v `text` chybí.
- `Development Status` je ve výchozím stavu Alpha a komentář říká, že od 1.0.0 je to `5 - Production/Stable` (jako u `exception`).
- Podsekce v `CHANGELOG` mají pevnou slovní zásobu (Exceptions, Typing, Documentation, Tests & CI, Dependencies). Texty u Typing a Tests & CI jsou hotové, v Tests & CI je navíc Python 3.14.
- `__all__` je v šabloně prázdný seznam a po vygenerování projde `test_public_api` i na prázdné knihovně.
- `py.typed` šablonu nemá, je to prázdný soubor vytvořený podle pravidla.

## K čemu se ptám

**Minimální test v kostře.**
- **A. Jen `tests/test_public_api.py`** z šablony testů s `PACKAGE_NAME = "@@IMPORT@@"`. Na prázdné kostře projde a pokrytí zůstane 100 %. `test_architecture` se přidá, až bude kód.
- **B. Oba testy.** `test_architecture` na prázdné kostře selže (vyžaduje víc než jeden zdrojový soubor).
- **C. Prázdný zástupný test.** Je to zbytečný soubor, který se musí smazat.

Doporučuju A. Tokeny do šablon testů dopíšeme při přejmenování ve finálním vlákně.

Další krok navrhuju takhle: převést `README_MAIN.template.md` na `README.md.template` s tokeny (`@@NAME@@`, `@@IMPORT@@`, `@@UPPER@@`) a s patičkou z `ABOUT_SIMPLIBS.md`, potom manifest šablon (zdroj → cíl) a pak psát guide. Pokud nic neřekneš, pokračuju převodem README.

# Dotaz:

Super a díky moc :-)

A tedy k dotazu - souhlas s A :-)

A ted ypoprosím pokračuj dál :-)

# Claude:

Převod README šablony i manifest mám hotové a ověřené, teď předávám třetí dávku a shrnutí.

Třetí dávka je v `markdown_batch.txt` a přepisuje soubor se stejným jménem z druhé. Spusť `create_files`, pak `python patch_round_2.py`, patch smaž a smaž i starou `README_MAIN.template.md`, kterou nová šablona nahrazuje.

## Co dávka vytvoří

- **`docs/readme_guides/main_readmes/README_MAIN.md.template`**: původní šablona README s tokeny. Název knihovny nahradily `@@NAME@@`, `@@IMPORT@@` a `@@UPPER@@`, patičku nahradil `@@ABOUT@@` (generátor vloží celý `ABOUT_SIMPLIBS.md` beze změny). Texty `<…>` k doplnění zůstaly. V řádku tabulky chyb jsem přejmenoval `<NAME>` na `<ERROR>`, aby se nepletlo s názvem knihovny.
- **`docs/structure_guides/templates/MANIFEST.toml`**: která šablona se stane kterým souborem a jak. Obsahuje také slovník tokenů. Je to TOML, protože `tomllib` je od Pythonu 3.11 ve standardní knihovně a nástroj tak nebude potřebovat žádnou závislost.
- **`patch_round_2.py`**: opraví jediný odkaz v `README_GUIDE_MAIN_README.md` na nové jméno šablony.

Manifest rozlišuje čtyři druhy (`kind`): `copy` (soubor je shodný se šablonou), `tokens` (jen se dosadí tokeny), `fill` (dosadí se tokeny a `TODO(simplibs)` zůstane pro autora), `empty` (prázdný soubor, např. `py.typed`). U testu `test_public_api` je `status = "pending"`, protože jeho šablona ještě musí dostat token a nové jméno.

## Ověřeno a neověřeno

V pískovišti jsem napsal dočasný generátor, který čte manifest, a vygeneroval jsem kostru pro `extractor-python`. Vznikly soubory `.gitignore`, `.gitattributes`, `.github/workflows/tests.yml`, `CHANGELOG.md`, `LICENSE`, `README.md`, `pyproject.toml`, `src/simplibs/extractor_python/__init__.py` a `py.typed` (prázdný). Zkontroloval jsem, že:
- každý token v šablonách je v manifestu deklarovaný a po dosazení žádný nezůstane,
- druhy souborů sedí (u `copy` je výsledek shodný se šablonou, u `fill` zůstane `TODO`),
- README končí přesně blokem `ABOUT_SIMPLIBS.md`,
- odkaz v guide README se opravil.

Dočasný generátor jsem nezahrnul do dávky, protože nástroj patří až do kapitoly o automatizaci. Na tvých skutečných souborech jsem to nezkoušel.

## Poznatky

- **Šablona nesmí v komentáři napsat token celý.** Hlavička README původně zmiňovala `@@ABOUT@@` a generátor by vložil celou patičku do komentáře. Zapíšu to do guide jako pravidlo: komentář token popíše, ale nenapíše.
- **README po vygenerování nese jen jednu značku `TODO(simplibs)`** (v hlavičce). Zbylá místa `<…>` ji nemají, protože jsme se u T2 dohodli ponechat u README úhlové závorky. Kontrola nedoplněného README tedy bude muset hledat i vzor `<PLACEHOLDER>` mimo bloky kódu. Nechám to na kapitolu o nástrojích.
- **`@@YEAR@@` dosadí generátor rokem spuštění.** Když vydáš až v dalším roce, rok v `LICENSE` upravíš ručně. U `LICENSE` to bude do guide jedna věta.
- **Přejmenování dalších šablon** (konftest, test_architecture, `test_public_api` s tokenem, `patch` a `create_files`) zůstává na finální vlákno.

## Další krok: osnova `README_GUIDE_STRUCTURE.md`

Navrhuju ji ke schválení, než začnu psát (podle tvé úmluvy):

0. Jak číst tento guide (druhy souborů, tokeny, `TODO(simplibs)`)
1. Repozitář na jedné stránce: strom a tabulka všech položek (kdo je vytváří, jestli se commitují)
2. Jména: pravidlo `NAME` / `IMPORT` / `UPPER` a proč
3. Pět druhů souborů a proč jsou rozdělené
4. Soubor po souboru: `.gitignore`, `.gitattributes`, `LICENSE`, `tests.yml`, `pyproject.toml` (každý klíč, pravidlo pro dolní meze), `CHANGELOG.md`, `README.md`, `src/simplibs/<import>/` (`__init__`, `py.typed`), `tests/`, `docs/`
5. Vznikne samo: `.coverage`, `dist`, `*.egg-info`, cache, `.venv`, `.git`, `.idea`
6. Mimo repozitář: `__DOC__`, `__NEW__`, dávky a pracovní skripty (odkaz na kapitolu Spolupráce)
7. Shodné údaje na více místech: verze Pythonu na čtyřech místech, jméno, závislosti v `pyproject`, README a CHANGELOG, názvy chyb v kódu, README a CHANGELOG, verze
8. Kontrolní seznam „kostra je hotová“ a „připraveno k uploadu“
9. Otevřené otázky

Pořadí psaní doporučuju STRUCTURE, potom RELEASE (s tvým itinerářem, `twine check` jako přeskočitelný krok), potom COLLABORATION s přesunutým Workflow a nakonec automatizace.

Dej vědět, jestli v osnově něco chybí nebo přebývá. Jinak začnu kapitolami 0 až 3 a pošlu je jako první dávku textu.

# Dotaz:

SUper a díky moc :-)
A tedy souhlas a pokračuj :-)

# Claude:

První textová dávka je hotová: `markdown_batch.txt` vytvoří `docs/structure_guides/README_GUIDE_STRUCTURE.md` s kapitolami 0 až 3 a prázdnými záhlavími 4 až 9. Ty později vyměním patchem po sekcích, k čemuž slouží `replace_section` v tvé šabloně.

## Co kapitoly říkají

- **0. Jak číst:** pro koho guide je, tvar každého pravidla (pravidlo, důvod, příklad, výjimka) a tabulka tří věcí v šablonách: token `@@…@@`, `TODO(simplibs)` a `<PLACEHOLDER>`.
- **1. Repozitář na jedné stránce:** strom s deseti položkami v kořeni, pravidlo „při uploadu v kořeni nic jiného není“ a tabulka všech položek včetně těch, které v repozitáři nejsou.
- **2. Jména:** `NAME` / `IMPORT` / `UPPER`, čtyři pravidla jména (včetně zákazu podtržítka v `NAME`, aby šel převod zpět, a zákazu klíčových slov Pythonu) a proč `src/simplibs/` nemá `__init__.py`.
- **3. Pět druhů souborů:** copy, tokens, fill, empty a vzniklé samo, ke každému co se může pokazit a co tomu brání. Šest pravidel šablon (přípona `.template` na konci, kopie bez hlavičky, token jen tam, kde se nahrazuje, `TODO` i v hlavičce, neplatná hodnota jako zástupce, `TODO` v kódu nikdy) a ruční postup do doby, než bude generátor.

## Ověřeno

Všech 31 odkazů a kotev v textu vede na existující soubory a nadpisy (zkontroloval jsem je ve složce sestavené jako tvůj repozitář, s ostatními guide), dávka vytvoří soubor shodný s napsaným a nemá CR. Prozkoumal jsem i to, že kapitola 3 odkazuje na 13.3 kódu guide, kde je zákaz `TODO`, a opravil jsem kotvu na správnou podkapitolu.

## Co mi zkontroluj

1. **Důvod u `src/simplibs/` bez `__init__.py`** je moje vysvětlení (dvě knihovny by si soubor přepsaly). Že jsi ho nechal prázdný záměrně kvůli jmennému prostoru, vím z handoutu, ale důvod je můj.
2. **Pravidlo 5 (neplatná hodnota jako zástupce):** formulace „meant to be noticed by the tools“ je záměrně opatrná, protože jsem nezkoušel, jak přesně `pip` ani PyPI na takovou hodnotu zareagují.
3. **Názvy druhů** (`copy`, `tokens`, `fill`, `empty`, „vzniklé samo“): v manifestu jsou první čtyři a pátý je jen v guide. Vyhovuje ti to rozdělení?

Odkaz „Back to the guide“ jsem vynechal, protože hlavní `README_GUIDE.md` zatím neexistuje.

Další dávka bude kapitola 4 po částech: nejdřív `.gitignore`, `.gitattributes`, `LICENSE` a `tests.yml`, potom `pyproject.toml`, potom zbytek. Pokud nic nenamítneš, pokračuju první částí.

# Dotaz:

Super a díky moc :-)

A tedy důvod proč src/simplibs nemá init je hlavně ten, že se jedná o jmený společný prostor, pro všechny knihovny simplibs systému,  a pak také, že kdyby ho měl, tak mi přestanou fungovat importy ze simplibs knihvoven :-) Ale hlavní je společný jmený prostor :-)
A tedy s 2. a 3.souhlas, takže zae poprosím zda by jsi mohl pokračovat dál :-)

# Claude:

Kapitola 4.1 až 4.4 je hotová a ověřená, teď ti předávám patch a shrnutí.

Tentokrát je v `markdown_batch.txt` jen jeden soubor, `patch_round_3.py`. Spusť `create_files`, potom `python patch_round_3.py` a patch smaž. Mění dva soubory.

## Co patch dělá

**`README_GUIDE_STRUCTURE.md`**
- Opravuje vysvětlení k `src/simplibs/`: hlavní důvod je teď sdílený jmenný prostor všech knihoven a následek je, že by přestaly fungovat importy ostatních knihoven. Mechanismus přepisování souborů jsem z textu vyhodil, protože jsem ho nedokázal ověřit.
- Nahrazuje prázdnou kapitolu 4 sekcemi 4.1 až 4.4:
  - **4.1 `.gitignore`:** tabulka skupin řádků s důvodem. Dvě poznámky: nový ignorovací řádek neodstraní soubor, který už git sleduje (`git rm --cached`), a řádek jde zapnout i vypnout (např. `*.zip`).
  - **4.2 `.gitattributes`:** co dělá `* text=auto eol=lf`, proč na Windows a v CI, a že se projeví až od commitu. Staré knihovny se převedou samostatným commitem (`git add --renormalize .`).
  - **4.3 `LICENSE`:** rok prvního vydání, který se pak nemění. Generátor dosadí rok spuštění. Je to tvé pravidlo, ne právní rada.
  - **4.4 `tests.yml` a odznak `tests`:** soubor je v každé knihovně stejný a bez jména, protože jméno zná jen `pyproject`. Název souboru je součást odznaku. Verze Pythonu jsou na čtyřech místech v jednom commitu.

**`README_GUIDE_MAIN_README.md`**
- Dva odkazy, které mířily na `README_GUIDE_PROJECT.md`, míří teď na kotvy `#44-testsyml-and-the-tests-badge` a `#42-gitattributes`.
- Bod o koncích řádků, který byl mezi otevřenými otázkami, jsem přepsal na rozhodnutí: LF pro celý repozitář vynucuje `.gitattributes`. Je to bod z „Open questions“ té guide, takže jestli se nemá zrušit celý, rozhodne finální vlákno.

## Ověřeno

Patch jsem spustil na simulovaném repozitáři a výsledek ověřil:
- všech 44 odkazů ve struktuře guide a oba nové odkazy v README guide vedou na existující soubory a nadpisy,
- druhé spuštění patche selže a nic nezmění (patch běží jednou),
- dávka vytvoří patch beze změny.

Neověřil jsem, jak se konce řádků chovají na Windows runnerech GitHubu, a proto je v textu opatrně „může převést“.

## Co mi zkontroluj

1. **4.1: `__NEW__/`** je popsán jako koncept, který se už nepoužívá, přesně podle tvé odpovědi.
2. **4.2: „funguje od commitu“.** Je to obecné chování gitu, na tvých repozitářích jsem ho nezkoušel.
3. **4.4:** odkaz na kotvu v README guide `#2-four-badges-in-this-order-exactly` odpovídá skutečnému nadpisu.

Další dávka je kapitola 4.5 `pyproject.toml`, největší část: každý klíč s důvodem, pravidlo pro dolní meze závislostí (aktuální verze v okamžiku přidání) a ukázka stavu šablona, vyplněno. Pokud nic nenamítneš, pokračuju jí.

# Dotaz:

Super a díky moc :-)

A tedy poprosím pokračuj :-)

# Claude:

V `markdown_batch.txt` je `patch_round_4.py`, který do `README_GUIDE_STRUCTURE.md` přidá sekci 4.5 `pyproject.toml`. Spusť `create_files`, pak patch a patch smaž.

## Co sekce obsahuje

- Karta souboru (druh fill, šablona, cíl) a tabulka sekcí `pyproject` s tím, kdo je vyplňuje. Rozhodující pravidlo: jeden rámec pro všechny knihovny a jen **pět míst píše autor** (`description`, `keywords`, `Topic` klasifikátory, `dependencies`, `[project.scripts]`).
- Tabulka pevných a odvozených hodnot s důvodem u každé: `setuptools>=77.0.3` kvůli licenci jako SPDX jménu, `version`, `readme` (proto v README musí být plné adresy), `license`, `requires-python`, `Development Status`, `Typing :: Typed` a `package-data` pro `py.typed`.
- Pravidla pro pět míst autora, hlavně pro `dependencies`: dolní mez je verze aktuální v okamžiku přidání, bez horní meze, jen to, co se importuje za běhu, a stejný seznam stejně seřazený na třech místech (`pyproject`, README *Installation*, CHANGELOG *Dependencies*).
- Ukázka stavu šablona a po vyplnění u `dependencies`.

## Ověřeno

- Po spuštění patche na simulovaném repozitáři je sekce 4.5 přesně jednou a poznámka „Still to come“ je aktualizovaná.
- Z 52 odkazů v guide je jeden nevyřešený, a to záměrně: dopředný odkaz `#48-srcsimplibsimport` na sekci 4.8, která přijde později.
- Tvrzení jsem srovnal s tvými třemi skutečnými `pyproject` soubory (`cli`, `extractor`, `text`): poslední tři klíčová slova, jen dolní meze a `Typing :: Typed` sedí. Výjimka je `text`, kde klasifikátor chybí. Skripty má jen `extractor`.
- Neověřil jsem, že `pip` s nevyplněným `TODO` v `dependencies` opravdu spadne. Text proto říká jen, že řádek už není balíček.

## Co mi zkontroluj

1. **Důvod u „jen dolní mez“** je moje vysvětlení (horní mez by zablokovala instalaci, když vyjde nová verze závislosti, a knihovny rodiny se mají instalovat společně v nejnovějších verzích). Že to tak děláš ve všech souborech, jsem viděl, ale proč, nevím.
2. **„PyPI odmítne klasifikátor, který nezná“** je obecné chování PyPI, na tvých knihovnách jsem to nezkoušel.
3. **`Development Status` z `3 - Alpha` na `5 - Production/Stable` od 1.0.0.** Beta (`4`) tedy vynecháváš. Takhle to bylo u `exception`, ale jestli je to pravidlo pro všechny, nevím.

Další dávka: 4.6 `CHANGELOG.md` (pevná slovní zásoba podsekcí, jeden řádek jedna odrážka, datum vydání, legenda) a 4.7 `README.md`. Pokud nic nenamítneš, pokračuju jimi.

# Dotaz:

Supr a opět parádní  amoc děkuji :-)

A tedy poprosím pokračuj dál :-)

# Claude:

V `markdown_batch.txt` je `patch_round_5.py`, který přidá sekce 4.6 `CHANGELOG.md` a 4.7 `README.md`. Spusť `create_files`, pak patch a patch smaž.

## 4.6 CHANGELOG.md

- **Pevná slovní zásoba podsekcí:** *Exceptions, Typing, Documentation, Tests & CI, Dependencies* v tomto pořadí na konci každého prvního vydání. Názvy domén zůstávají volné.
- **Čtyři pravidla řádků:**
  1. Jedna odrážka je jeden řádek.
  2. Veřejné jméno je v zpětných apostrofech se signaturou.
  3. Nejnovější vydání je nahoře (u dalších vydání se nepíše to, co se nezměnilo) a používají se typy z legendy.
  4. Vodicí komentář je vždy `<!-- TODO(simplibs): … -->`.
- **Tabulka pěti pevných sekcí** s tím, kde stejný seznam stojí ještě (README, `pyproject`, `tests.yml`, `docs/`).
- **Legenda** je kopie. Starší changelogy ji mají zalomenou a některé používají jiné názvy sekcí (*Package Layout*, *Quality Assurance*) a převedou se při příštím doteku.

## 4.7 README.md

Co README obsahuje, říká guide pro hlavní README. Tato sekce říká jen, co se děje při založení: tokeny dosadí generátor (včetně patičky z `ABOUT_SIMPLIBS.md`), `<PLACEHOLDER>`, nepovinné bloky a komentáře dělá autor. Vygenerované README má jednu značku `TODO(simplibs)` jen v hlavičce, takže kontrola do doby, než bude nástroj, je: smazat hlavičku, vyhledat `<!--` a jednou přečíst, jestli nezůstalo `<` mimo kód.

## Ověřeno

- Tvrzení o slovní zásobě jsem porovnal s tvými třemi changelogy: `cli` a `logger` ji dodržují přesně, `file` ne (*Package Layout*, *Quality Assurance* a zalomené řádky u 36 odrážek).
- Po spuštění patche na simulovaném repozitáři jsou 4.6 a 4.7 přesně jednou a z 65 odkazů je nevyřešený jen záměrný dopředný odkaz na sekci 4.8.
- Neověřil jsem věc „text GitHub Release se kopíruje z CHANGELOGu“: vychází z tvého itineráře pro upload, ne z kontroly na repozitáři.

## Co mi zkontroluj

1. **Datum vydání ve formátu `YYYY-MM-DD`** je převzaté ze skutečných changelogů.
2. **Pravidlo „jedna odrážka je jeden řádek“** je v guide poprvé jako pravidlo. Dodržují ho `cli` i `logger`, takže ho beru jako tvoje.
3. **Jestli se u dalších vydání mají pět pevných sekcí opakovat.** Napsal jsem, že ne: píše se jen to, co se změnilo. Sedí to s tím, jak postupuješ?

Další dávka: 4.8 `src/simplibs/<IMPORT>/` (`__init__.py`, `py.typed`), 4.9 `tests/` a 4.10 `docs/`. Tyto sekce budou krátké, protože odkazují na ostatní guide, a tím se kapitola 4 uzavře. Pokud nic nenamítneš, pokračuju jimi.

# Dotaz:

SUper a díky moc :-)

A tedy opět poprosím, pokračuj dál :-)

# Claude:

Pokračuju tam, kde jsem skončil: sekce 4.8 až 4.10 jsou napsané a teď z nich skládám patch a ověřuju ho.

# Dotaz:

SUper a díky moc :-)

a tedy i přes to že toto mají být krátké soubory tak při jejich generování se nám novu spotřeboval free kredit :-D

Ale už je zase obnovený - tak to zkus nejprve zhodnotit, zda děláme alespoň nějaký pokrok a netočíme se na místě - třeba že už je dlouhé vlákno a tak jen načtení vypotřebuje všehen kredit - a pokud by to tak bylo tak asi je lepší začít nové vlákno kde bych ti zkopíroval tuto konverzaci - pokud je to tak, že už už to máš skoro dokončený a tedy každým tím vyčerpáním kreditu děláme pokrok - tak kklidně pokračuj dál a uvidíme :-)

# Claude:

Pokrok děláme, netočíme se na místě. Z vlákna ale vyplývá, že je čas na nové.

## Pokrok

Každá dávka byla nová a ověřená. Hotové je:
- osm šablon a `MANIFEST.toml`,
- převedená README šablona,
- kapitoly 0 až 3 a celá kapitola 4 (4.1 až 4.10) guide struktury,
- šest patchů.

Poslední z nich je dnes v `markdown_batch.txt`: `patch_round_6.py` s sekcemi 4.8 až 4.10. V simulaci prošel, všech 81 odkazů v guide sedí a kapitola 4 je tím uzavřená.

## Proč nové vlákno

Kredit nespotřebovává jen psaní, ale hlavně to, že se při každém dotazu načte celé vlákno. To je teď velmi dlouhé: je v něm celá tvoje první várka podkladů, tři changelogy, tři `pyproject`, oba guide a všechny mé předchozí odpovědi. Zbývá přitom ještě hodně: kapitoly 5 až 9, guide vydání, guide spolupráce a automatizace, což je dalších osm a víc dávek. Každá by v tomto vlákně stála víc než ve vlákně s lehkým startem.

Navrhuju proto **nové vlákno, ale bez přepisu tohoto chatu**. Přepis by byl stejně těžký jako vlákno samotné, a celý smysl guide je, že předáš jen to podstatné.

## Co je v nové verzi handoutu

`HANDOUT_4_FINALNI_VLAKNO_A_SIMPLIBS_GUIDE.md` je teď verze 1 a nahrazuje původní. Je kratší, než by byl přepis, a obsahuje:
- vizi `simplibs-guide` a úmluvu o spolupráci včetně mechaniky dávek a patchů,
- stav všech částí guide,
- hotové soubory, všechna rozhodnutí (tokeny, `TODO(simplibs)`, pravidla šablon, `py.typed`, dolní meze, `fail_under` a další) a pořadí toho, co zbývá,
- záznamy pro audit: například rozpor mezi kapitolou 13.3 guide kódu a Workflow, zapomenutý komentář v changelogu `cli` nebo zastaralé `tests.yml` ve starších knihovnách,
- seznam, co do nového vlákna přiložit.

## Co udělat

1. Spusť `create_files` a `python patch_round_6.py`, patch smaž. Smaž také `docs/tests_guides/templates/tests.yml.template` a `README_MAIN.template.md`, které jsou nahrazené.
2. Začni nové vlákno: vlož handout jako první zprávu a přilož zip složky `docs/structure_guides/` s `README_MAIN.md.template`, `README_GUIDE_WORKFLOW.md` se šablonami `create_files` a `patch` a materiály k uploadu (bez souborů s tokeny a kódy).

Poznamenal jsem v handoutu, že neznám, zda ses ty tokeny a recovery kódy ze starting packu postaral zneplatnit. Je to jen upozornění z dřívějška, nic nového.

Nové vlákno začne kapitolami 5 až 9 guide struktury.

# Dotaz:

Super a tedy ještě jsem se chtěl zeptat na toto - tím jak jsi mi vracel vždy přepsaný markdown_batch.txt tak došlo k tomu že jsem si je začal stahovat až když jsi vydal 6-tý nebo 7-mý a zarazilo mě že mají všechny velmi podobný obsah - a nynísi myslím že tím jak jsi stále zapisoval do samého souboru, tak se přepsalo to co bylo v tech původních a zbyl mi jen ten poslední - takže namísto toho abych měl 9 markdown_batch.txt kde každý řeší svoji část mám ve většině podobný obsah a až v těch posledních se mění - tedy až v těch co jsi mi dělal po tom co jsem si ty předchozí najednou stáhnul - a tedy beru to jako svojí chybu a když to enpůjde jinak tak hold v novém vláknu je budeme muset na základě této konverzace vytvořit znovu - ale napadlo mě zda třeba interně to nemáš k dispozici a nejsi mi schopný všechny ty soubory markdown_batch.txt vytvořit znovu a třeba je očíslovat jak jdou za sebou, tak aby se nepřepisovali?
A tedy dkdyby to nešlo, tak nevadí a v novém vláknu to hold budeme muset znovu vytvořit, ale zase než se do toho pustím, tak raději se tako ptám, zda to třeba nemáš ještě vše k dispozici?

# Claude:

Nejdřív ověřím, jestli to ještě mám v pracovním prostoru, ne jen v paměti chatu.

Mám osm očíslovaných dávek i ověření, teď je ti předávám.

Ano, mám to k dispozici a nemusíme nic vytvářet znovu z konverzace. Všechny dávky jsem po každém předání měl uložené v pracovním prostoru, takže jsem je znovu sestavil a očísloval. Chyba není tvoje, to já jsem pořád posílal stejné jméno `markdown_batch.txt` a nové přepsalo staré.

## Osm dávek, ne devět

Pořadí, v jakém je spustit:

| Soubor | Co vytváří | Patch v dávce |
|---|---|---|
| `markdown_batch_01.txt` | `.gitignore.template`, `.gitattributes.template`, `LICENSE.template`, `tests.yml.template` | |
| `markdown_batch_02.txt` | `pyproject.toml.template`, `CHANGELOG.md.template`, `__init__.py.template` | `patch_round_1.py` |
| `markdown_batch_03.txt` | `README_MAIN.md.template`, `MANIFEST.toml` | `patch_round_2.py` |
| `markdown_batch_04.txt` | `README_GUIDE_STRUCTURE.md` (kapitoly 0 až 3) | |
| `markdown_batch_05.txt` | | `patch_round_3.py` |
| `markdown_batch_06.txt` | | `patch_round_4.py` |
| `markdown_batch_07.txt` | | `patch_round_5.py` |
| `markdown_batch_08.txt` | | `patch_round_6.py` |

Stará `markdown_batch.txt` z outputs je smazaná, protože se rovnala dávce 08. V každé dávce nejdřív spusť `create_files` (ten má jméno dávky v konstantě `BATCH_FILE`, takže ji buď přepiš, nebo dávku zkopíruj pod jménem `markdown_batch.txt`) a pak patch, pokud tam je.

## Ověřeno

Všech osm dávek jsem znovu spustil po sobě v prázdné složce, vždy `create_files` a pak patch. Dopadlo to bez chyb, všechny šablony, `MANIFEST.toml` a `README_GUIDE_STRUCTURE.md` jsou shodné s mou ověřenou verzí. Jediný rozdíl byl v `README_GUIDE_MAIN_README.md`, a vysvětlil jsem si ho: ve své dřívější simulaci jsem mezi patchi nahrál původní soubor znovu a tím jsem ztratil změnu z patche 2. Sekvenční běh má správně všechny tři úpravy.

## Jak poznat, co už máš aplikované

Soubory z dávek znovu vytvoříš bez rizika (přepíšou se stejným obsahem). Patch na druhý pokus selže a nic nezmění, takže ani chybné spuštění ničemu neublíží. Chceš-li vědět předem:

- **patch 1:** `.gitignore.template` obsahuje řádek `*.zip`
- **patch 2:** `README_GUIDE_MAIN_README.md` obsahuje `README_MAIN.md.template`
- **patch 3:** struktura guide obsahuje „namespace shared by every library“ a sekci `### 4.1`
- **patch 4:** `### 4.5`
- **patch 5:** `### 4.6`
- **patch 6:** `### 4.8`

Nejrychlejší cesta je tedy spustit dávky 01 až 08 po sobě a patch, který ohlásí chybu „Expected exactly one match“, znamená, že je už aplikovaný.

Handout jsem doplnil o poučení: dávky se číslují, nikdy se nepředávají pod stejným jménem, a `create_files` by měl dostat název dávky jako argument. Obojí patří do guide Workflow.

# Dotaz:

SUper a díky moc :-)

a tedy naprosto parádní :-)

A tedy dneska už je pro mě večer a budu na tom dělat až zítra - nicméně vše jsem si stáhl a spustil, takže všechno mám, což je parádní - a ted yjak jsem postupně spouštěl ty poslendí patche, tak mi přišlo že jen rozšiřují README_GUIDE_STRUCTURE.md, a ted ykdyž jsem se na něj podíval tak mi takm chybý tytto část:

```
## 5. What appears by itself

🟡 A later batch.

---

## 6. Outside the repository

🟡 A later batch.

---

## 7. The same fact in several places

🟡 A later batch.

---

## 8. Checklists

🟡 A later batch.

---

## 9. Open questions

🟡 A later batch.

---

```

A tedy chtěl jsem se zeptat zda je to tak, že nám chybý už jen toto dopsat a nebo ještě něco jiného - to jen abych věděl?

# Claude:

Ano, v samotném `README_GUIDE_STRUCTURE.md` už chybí jen kapitoly 5 až 9. Kapitoly 0 až 4 jsou hotové (4.1 až 4.10) a ostatní kapitoly už na těch pěti odkazují: na kapitolu 7 vede šest odkazů, na kapitolu 6 čtyři, na kapitoly 5 a 8 po dvou a na kapitolu 9 jeden. Záhlaví proto musí zůstat a jejich kotvy se nesmějí změnit.

## Co do guide struktury ještě patří

1. **Kapitoly 5 až 9**, jak jsou v osnově:
   - 5: Vznikne samo (tabulka `.coverage`, `dist`, `*.egg-info`, cache, `.venv`, `.git`, `.idea`)
   - 6: Mimo repozitář (`__DOC__`, `__NEW__`, dávky, skripty)
   - 7: Shodné údaje na více místech
   - 8: Kontrolní seznamy
   - 9: Otevřené otázky
2. **Drobná oprava v hlavičce.** Řádek `Status:` stále říká „chapters 0 to 3 are written“, což už neplatí. Změním ho při dopsání, jedním patchem s kapitolami.

## Co patří do vlákna mimo tento soubor

- `README_GUIDE_RELEASE.md` (vydání na PyPI z tvého itineráře)
- `README_GUIDE_COLLABORATION.md`, včetně přesunu Workflow
- automatizace: generátor, `unpack`, `zip`, kontrola `TODO(simplibs)`
- malé úklidy: přejmenování `test_public_api.template.py` na `.py.template` s tokenem a smazání dvou starých šablon (`tests.yml.template` v `tests_guides` a `README_MAIN.template.md`)

Všechno je v handoutu v oddílu 5. Šablony i kapitola 4 samy jsou kompletní, takže guide funguje už teď. Kapitoly 5 až 9 jsou to, co z něj udělá ucelený text, a kapitola 7 (shodné údaje na více místech) je nejdůležitější, protože na ni odkazuje nejvíc míst.

Můžeš tedy zítra pokračovat v novém vlákně podle handoutu, kde začneme kapitolami 5 až 9. Dobrou noc :-)

# Dotaz:

Super a díky moc :-)

Nakonec to tedy dopadlo parádně :-)

A tedy možýná bychom mohli jetě zkusit v tomto vlákně pokračovat až kam náž pustí volný kredit - s tím že tam kde se vyčeprá, tak odtamtud to budeme dělat v novém vláknu - ale jde mi o to, že takto večer se často děje, že kredit se vyčeprává pomaleji, takže teoreticky bychom mohli ještě něco stihnout - a tedy co stihneme tak zítra ti to jen napíšu do toho nového vlákna že už to máme a co ne tak pojedeme podle toho handoutu co jsi mi dal - takže nic netratíme - a jen zkusíme co nám to zde ještě umožní :-)

# Claude:

Pustíme se do toho. V tomto vlákně napíšu kapitoly 5 a 6 jako dávku 09 a dál podle toho, kam až kredit pustí.

Dávka 09 je hotová: `markdown_batch_09.txt` obsahuje `patch_round_7.py`. Spusť `create_files`, pak patch a patch smaž.

## Co přidává

- **Kapitola 5, Vznikne samo.** Tabulka jedenácti položek (`.git/`, `.venv/`, `.idea/`, cache, `.coverage`, `htmlcov/`, `dist/`, `build/`, `*.egg-info/`) s tím, kdo je vytváří a kdy, jestli se dají smazat a proč je git vynechává. Pravidlo: nic z toho se nepíše ručně a nic se nekomituje. Plus rada, co dělat, když se taková položka objeví v `git status`.
- **Kapitola 6, Mimo repozitář.** Šuplík `__DOC__/` (co do něj patří a co guide záměrně neříká, protože je soukromý), `__NEW__/` jako nepoužívaný koncept, tabulka pracovních souborů (dávka, skript, patch, balicí skript) s tím, kde leží při práci a kam se uklidí. Odkládám otevřenou otázku (kde nástroje žijí a jestli jsou jejich jména v `.gitignore` jako pojistka) na kapitolu o nástrojích.
- **Pravidlo o tajemstvích** (tokeny, recovery kódy, hesla): nepatří do složky projektu ani do `__DOC__/`, protože se složka balí a předává a ignorovaná složka je pořád uvnitř. Je to obecné pravidlo, napsané bez odkazu na konkrétní soubory.
- Řádek `Status:` v hlavičce teď říká „chapters 0 to 6“.

## Ověřeno

Patch jsem aplikoval na stav po dávkách 01 až 08, všechny nadpisy kapitol 0 až 9 jsou na místě, zbývají tři záhlaví s „A later batch“ (7, 8, 9) a všech 87 odkazů v textu (včetně odkazů do sousedních guide) vede na existující soubory a nadpisy.

## Co mi zkontroluj

1. **U `*.egg-info/` jsem napsal:** „pokud se po smazání něco přestane importovat, spusť `pip install -e ".[dev]"` znovu.“ Je to opatrná formulace, protože nevím, jak přesně se u tebe editovatelná instalace chová.
2. **Vlastní chování `htmlcov/`.** Napsal jsem, že vzniká jen na vyžádání HTML reportu a že ho CI šablona nepoužívá. To plyne z příkazu v `tests.yml` (`--cov-report=term-missing`), jinak jsem to nezkoušel.
3. **Že dávky se číslují** je v tabulce pracovních souborů už jako hotová věc (`markdown_batch_NN.txt`). Pokud se ti to nelíbí, řekni a změním.

Další dávka bude kapitola 7, Shodné údaje na více místech, na kterou odkazuje nejvíc míst guide. Je to tabulka faktů, které stojí na více místech (verze Pythonu ve čtyřech, jméno, závislosti ve třech, verze ve dvou, názvy chyb ve třech, licence ve třech), s tím, co kontrola ověřuje. Pokud kredit vydrží, pokračuju jí.

# Dotaz:

Super a díky moc :-)

A tedy zkus pokračovat dál :-)

# Claude:

Dávka 10 je hotová: `markdown_batch_10.txt` obsahuje `patch_round_8.py`. Spusť `create_files`, potom patch a patch smaž. Navazuje na dávku 09, takže ji spusť až po ní.

## Co patch přidává

- **Kapitola 7, Shodné údaje na více místech.**
  - Pravidlo: fakt se rozhoduje na jednom místě a ostatní jsou z něj odvozená nebo s ním porovnávaná. Když se změní, mění se nejdřív zdroj a ostatní místa ve stejném commitu.
  - Tabulka deseti faktů: verze Pythonu, jméno, verze, závislosti, názvy chyb, licence, veřejná jména, pomocná README, značka typování a odznak testů. U každého je, kde se rozhoduje, kde ještě stojí a co musí sedět.
  - Dvě poznámky: CHANGELOG je historie (platí pro vydání, které popisuje) a generátor údaje odvozuje, kdežto to, co rozhoduje autor, lze jen kontrolovat.
- **Oprava v 4.4.** Věta o verzi Pythonu měla dvakrát „matrix“. Teď říká, že se mění `requires-python`, klasifikátory, odznak Pythonu v README i věta v *Installation*.
- **Status** v hlavičce je teď „round 3: chapters 0 to 7“.

## Ověřeno

- Patch jsem aplikoval na stav po dávce 09 a ověřil, že kapitola 7 je vyplněná, že zbývají už jen dvě záhlaví s „A later batch“ (8 a 9) a že všech 92 odkazů vede na existující místa.
- Čísla v úvodu kapitoly (verze Pythonu v pěti místech, závislosti ve čtyřech, názvy chyb v pěti) jsem srovnal s tabulkou. V prvním návrhu jsem měl všude „čtyři“, což neplatilo, a opravil jsem to.
- Tvrzení o README (věta „Requires Python …“, *Related libraries* s každou závislostí, odznak `3.11%2B`) vychází ze šablony README, kterou jsi poslal. Na vyplněném README jsem je nezkoušel.

## Co mi zkontroluj

1. **Řádek „veřejná jména“ má značku 🟡.** Tvrzení, že README, helper README a CHANGELOG mají obsahovat přesně to, co je v `__all__`, není nikde v guide jako pravidlo a odvozuju ho z toho, jak jsou README postavené. Potvrď, že to tak chceš, nebo ho vyřadíme.
2. **„Tag `vx.y.z` a název GitHub Release“** jsou z tvého itineráře pro upload. Že se číslo verze shoduje i s nimi, patří do guide vydání, které teprve napíšeme.
3. **Řádek u `Related libraries`:** „může jich být víc, ale nikdy míň.“ Tak je to ve šabloně (každá závislost z *Installation* se tam objeví), jestli to platí i pro starší README, nevím.

Zbývají kapitoly 8 (Kontrolní seznamy) a 9 (Otevřené otázky). Pokud kredit vydrží, napíšu obě jako dávku 11 a guide struktury bude úplná.

# Dotaz:

Super a parádní a tedy pokračuj dál :-)
S tím že v tomto bodě navrhuji i to, že kdyby se náhodou kredit vyčepral, tak zítra tě to nechám dogenerovat - takže ideálně tu příští odpověd udělej tak jak navrhuješ - tedy 8 a 9 dohromady a nejprve vytvoř tedy ten pach a pak až mi ho předáš mi i shrň zda je to takto vše a nebo nám zbívají ještě nějaké kroky,  -to jen abych věděl :-)

# Claude:

Dokončuju tam, kde jsem skončil: patch 9 je ověřený a teď z něj dělám dávku 11 a aktualizuji handout.

Dávka 11 je hotová: `markdown_batch_11.txt` obsahuje `patch_round_9.py`. Spusť `create_files`, pak patch a patch smaž. Navazuje na dávku 10, takže ji spusť až po ní. Tím je `README_GUIDE_STRUCTURE.md` úplný (kapitoly 0 až 9).

## Co patch přidává

- **Kapitola 8, Kontrolní seznamy.**
  - **Kostra je hotová:** sedm bodů (jméno, položky v kořeni, kopie shodné se šablonami, žádný token, `py.typed` prázdný vedle `__init__.py`, vyplněné `dependencies`, první test prochází).
  - **Připraveno k uploadu:** osm bodů (žádné `TODO(simplibs)`, žádný komentář ani `<PLACEHOLDER>` v README, všech deset řádků tabulky z kapitoly 7 sedí, CHANGELOG se skutečným datem, testy a CI zelené, čistý build s `py.typed` ve wheelu, v kořeni jen povolené položky, žádná tajemství ve složce).
  - **Tabulka, co to bude kontrolovat**, i s tím, co dělat, než nástroje existují (kontrola kostry podle `MANIFEST.toml`, hledání `TODO(simplibs)`, `check_project`, hledání v README).
- **Kapitola 9, Otevřené otázky.** Devět bodů: kde žijí nástroje, generátor, rok v `LICENSE`, veřejná jména, kontrola README, upload, `Development Status`, `__version__` a „knihovny k dorovnání“.
- **Status** v hlavičce je teď „round 4: all nine chapters are written; the tools and the release guide follow“.

## Ověřeno

- Patch jsem aplikoval na stav po dávce 10. Všechny kapitoly 0 až 9 jsou na místě, žádné záhlaví s „A later batch“ nezbylo a všech 111 odkazů vede na existující místa.
- Tvrzení v bodě „knihovny k dorovnání“ jsem srovnal s tvými soubory: klasifikátory `cli`, `extractor` a `text` opravdu končí u 3.13, žádný z nich nemá `fail_under`, `text` nemá `Typing :: Typed`, `.gitignore` a `LICENSE` mají CRLF, v changelogu `cli` zůstal komentář a v changelogu `logger` je `OUTPUT_FORMATS` dvakrát a prázdná odrážka.
- Při psaní jsem opravil jednu nepřesnost: seznam „kostra je hotová“ původně říkal, že existuje všech deset položek, ale `docs/` do kostry nepatří (objeví se s prvním pomocným README).

## Co mi zkontroluj

1. **Bod o knihovnách k dorovnání** pojmenovává konkrétní knihovny, stejně jako to dělá guide testů. Pokud ti to v guide nevyhovuje, přesunu to do handoutu.
2. **`check_project` a hledání v README** jsou označené 🟡 jako plánované. Napsal jsem, že vzniknou až po guide, aby kontrolovaly to, co guide říká.
3. **Že na rok v `LICENSE` generátor ukazuje rok spuštění,** je v kapitole 9 jako otevřený bod.

## Jak jsme na tom

**Guide struktury je hotové**, vše v něm je napsané a ověřené. Handout je aktualizovaný na stav po dávce 11 (stav guide struktury, počty dávek a patchů). Zbývají ale ještě další věci, které patří do tohoto vlákna podle plánu:

1. **`README_GUIDE_RELEASE.md`:** guide vydání z tvého itineráře, s opravami vad (remote na `simplibs-types`, TestPyPI vs ostré PyPI), `twine check` jako označený volitelný krok a Trusted Publishing jako zdokumentovaná volba.
2. **`README_GUIDE_COLLABORATION.md`:** tvoje úmluva o spolupráci a přesun Workflow do `structure_guides` (s pravidlem o číslovaných dávkách).
3. **Automatizace:** generátor z `MANIFEST.toml`, příkazy `unpack` a `zip`, kontrola `TODO(simplibs)` a odpovědi na otevřené body z kapitoly 9.
4. **Úklid:**
   - přejmenovat `test_public_api.template.py` na `.py.template` s tokenem `@@IMPORT@@`,
   - smazat staré šablony (`tests.yml.template` v `tests_guides`, `README_MAIN.template.md`) a duplicitní `pyproject_tests.template.toml`,
   - opravit související odkazy v guide testů.

Body 1 a 2 jsou psaná guide, jako to, co jsme právě dokončili, a vejdou se asi do tří dávek. Bod 3 je nová práce s kódem. Bod 4 je mechanický a jde udělat jedním skriptem. Navrhuju pokračovat guide vydání, protože je nejmenší a už mám podklady.

# Dotaz:

Super a díky  moc :-)
A tedy pro jistotu , kdyby se nám náhodou vyčerpal kredit, napiš mi nejprve co vše je ještě třeba - stačí stručně - jen abych měl přehled - a pak tedy klidně s epusti na ten další bod co navrhuješ :-)

# Claude:

Stručný přehled toho, co ještě zbývá:

1. **Guide vydání** (`README_GUIDE_RELEASE.md`): právě na něm začínám.
2. **Guide spolupráce** (`README_GUIDE_COLLABORATION.md`) a přesun Workflow do `structure_guides`.
3. **Automatizace:** generátor z `MANIFEST.toml`, příkazy `unpack` a `zip`, kontrola `TODO(simplibs)`.
4. **Úklid:** přejmenování `test_public_api.template.py` na `.py.template` s tokenem, smazání starých šablon a oprava odkazů v guide testů.
5. **Finální vlákno:** audit všech guide, `README_GUIDE.md`, hlavní README `simplibs-guide` a úvodníky vláken.

Teď si načtu podklady k vydání.

Dávka 12 je hotová: `markdown_batch_12.txt` vytvoří nový soubor `docs/structure_guides/README_GUIDE_RELEASE.md`. Jen spusť `create_files`, patch tentokrát není.

## Co guide obsahuje

- **Pořadí a proč:** commit a push, tag, GitHub Release, build, upload. Co jde vrátit, je první, upload na PyPI je poslední, protože PyPI nikdy nevezme soubor zpět.
- **Jednou, ne pro každou knihovnu:** organizace `simplibs`, účet PyPI s 2FA a token. Token je mimo projekt, v hlavním pravidle navázaném na kapitolu 6 guide struktury.
- **První vydání:** repozitář (prázdný, Public, bez README, `.gitignore` a licence), `git init` až `git push`, tag a Release s textem z CHANGELOGu, build a upload. U `git remote -v` je poznámka, že je to kontrola, ne krok, a že jméno v adrese musí být jméno této knihovny (z tvého itineráře kdysi vznikla adresa jiné knihovny).
- **Každé další vydání:** pět kroků a pravidlo, že verze je shodná ve čtyřech místech (`pyproject`, nadpis CHANGELOGu, tag, název Release).
- **Po uploadu:** stránka balíčku na PyPI a čistá instalace v novém virtuálním prostředí, ne v tom projektovém.
- **Možnosti, které nepoužíváš:** `twine check` (označený jako vědomě přeskakovaný), TestPyPI (s příkazy, včetně druhého indexu pro závislosti) a Trusted Publishing (označený 🟡 jako nezkoušený).
- **Když se něco pokazí:** tabulka pěti situací, například co dělat, když je chyba nalezena po uploadu (nová verze, protože verzi nelze nahrát znovu).
- **Otevřené body:** tag, zprávy commitů, Trusted Publishing a skript pro vydání.

## Ověřeno

Všech 29 odkazů a kotev vede na existující místa (včetně odkazů na guide struktury), bloky kódu jsou vyvážené a dávka vytvoří soubor shodný s napsaným. Příkazy jsem nespouštěl, na tvých knihovnách ani na GitHubu a PyPI jsem je nezkoušel.

## Dvě věci, které jsem opravil proti tvému itináři

1. **Úklid před buildem** zahrnuje i `src/*.egg-info`, protože `egg-info` u tvých knihoven leží v `src/`, ne v kořeni. Původní příkaz s `*.egg-info` v kořeni by ho nezachytil.
2. **Nadpis „TestPyPI“** u příkazu, který nahrává na ostré PyPI, jsem rozlišil: standardní cesta jde rovnou na PyPI a TestPyPI je volitelná zkouška se správnými příkazy.

## Co mi potvrď

1. **Tag:** v tvém itineráři první vydání používá obyčejný tag (`git tag v0.1.0`), v tvých krátkých poznámkách anotovaný (`git tag -a … -m …`). V guide je anotovaný, což vychází z poznámek, ale nemám to potvrzené.
2. **Jdeš opravdu rovnou na ostré PyPI?** Podle `upload.txt` a toho, že u 20 vydání nepoužíváš `twine check`, to tak beru. Pokud TestPyPI někdy používáš, řekni, ať to přesunu z „nepoužívám“ do hlavní cesty.
3. **Zprávy commitů** (`chore: initial release of …`, `chore: bump to X.Y.Z`) jsou v otevřených bodech jako zatím nerozhodnutý zvyk.

Zbývá už jen: guide spolupráce s přesunem Workflow, automatizace a úklid. Pokračuju guide spolupráce.

# Dotaz:

Super a naprosto parádní  - a tedy poprosím aby jsi pokračoval dál :-)

# Claude:

Pokračuju: ověřuju odkazy nových guide, aplikuju patch na guide testů a skládám dávku 13.

Dávka 13 je hotová: `markdown_batch_13.txt`. Spusť `create_files` a potom `python patch_round_10.py` a patch smaž. Po něm smaž i starý `docs/tests_guides/README_GUIDE_WORKFLOW.md`, protože nahrazuje.

## Co dávka vytvoří

- **`docs/structure_guides/README_GUIDE_COLLABORATION.md`** je nový guide s tvojí úmluvou, rozdělený do deseti kapitol:
  1. kdo se ptá a kdo předává (včetně pravidla „když řekneš jen přečti to, odpovím krátce a čekám“),
  2. volba jako otázka s možnostmi,
  3. jak se předává změna (odstavec k nalezení a nový text pod ním),
  4. hlášení v chatu v pevném pořadí (co vzniklo, co je ověřeno a neověřeno, co zkontrolovat, další krok),
  5. pravidlo s důvodem (a že guide je směr, ne zákon),
  6. vlákna a limit (proč nové vlákno s handoutem, ne s přepisem),
  7. handout a úvodník vlákna,
  8. říkat otevřeně, co je známo,
  9. jazyk a tón,
  10. otevřené body.
- **`docs/structure_guides/README_GUIDE_WORKFLOW.md`** je přesunuté Workflow s úpravami: odkazy na šablony v `tests_guides`, nové pravidlo „dávka má číslo a předává se pod vlastním jménem“ a dva nové otevřené body (název dávky jako argument příkazu a rozpor s kapitolou 13.3 guide kódu, který tento guide rozhoduje ve prospěch patch skriptu).
- **`patch_round_10.py`** opraví dva odkazy v guide testů tak, aby mířily na přesunutý soubor.

## Ověřeno

- Všech 26 a 25 odkazů v nových guide vede na existující soubory a nadpisy.
- Po patchi nezůstal v guide testů žádný starý odkaz na Workflow a oba nové míří na správné místo.
- Všechny tři soubory dávka vytvoří beze změny.
- Neověřil jsem, jestli na Workflow odkazují ještě nějaké další soubory (např. `section_testing_recipes.md` nebo guide výjimek, které jsem neviděl). Případné odkazy zachytí kontrola odkazů ve finálním vlákně.

## Co mi zkontroluj

1. **Kapitola 4 (hlášení v chatu)** zapisuje pětibodové pořadí, které jsem používal v tomto vlákně. Je to moje formalizace tvého „shrň mi všechny změny“, tak potvrď, že to tak chceš.
2. **Poznámka o „dyslektickém čtenáři“** v kapitole 5 je tvoje vlastní zmínka z konverzace. Pokud ji nechceš ve veřejném guide, vyhodím ji.
3. **Kapitola 6 mluví o „free plánu“ a jeho limitu.** Je formulovaná obecně, ale odkazuje na tvou konkrétní situaci, takže ji případně zjednoduším.

## Co ještě zbývá

Je to hotové: guide struktury, guide vydání, guide spolupráce a přesunuté Workflow. Zbývá:

1. **Automatizace:** generátor z `MANIFEST.toml`, `unpack`, `zip`, kontrola `TODO(simplibs)`. Je to jediná nová práce s kódem, a doporučuju ji začít otázkami (kde knihovna žije, jaké příkazy, co generátor ptá), než se napíše řádek.
2. **Úklid:** přejmenování `test_public_api.template.py` na `.py.template` s tokenem, smazání starých šablon a kontrola odkazů na Workflow.
3. **Finální vlákno:** audit, `README_GUIDE.md`, hlavní README `simplibs-guide` a úvodníky.

Navrhuju pokračovat úklidem (bod 2), protože je mechanický a zavírá otevřené konce, a pak začít bod 1 otázkami.