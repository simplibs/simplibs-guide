# Dotaz:

Ahojky :-)
Pracujeme spolu na mikroknihovním systému simplibs a tedy nyní pracujeme na jeho guide :-)
a tedy i na něm už pracujeme asi v 6 vláknu a tedy nahraji ti záznam konverzace z posledního vlákna, pak handout který ji mi vytvořil a pak zip z docs složky (v src zatím nic není) a ted ypak zip s readme všech knioven co máme - ten jen aby jsi přibližně viděl objem a zěaměření knihoven .-)

A tedy nejprve si vše přečti - a pak mi vytvoř plán na dnešní den co bychom spolu mohli dělat :-)
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/docs/docs.zip
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/06_finall/HANDOUT_5_DOCS.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/06_finall/chat.md
file:/G:/!!!PYTHON/simplibs/READMES/READMES.zip

# Claude:

Ahoj! Super, pustím se do čtení. Nejdřív se podívám, co všechno máme k dispozici.

Začnu handoutem a chatem – ty mi řeknou nejvíc o aktuálním stavu.

Handout je velmi důkladný. Teď přepis posledního vlákna (83 kB), přečtu ho po částech.

Chat i handout mám přečtené. Než napíšu plán, ověřím si pár věcí přímo v `docs.zip` a nahlédnu do README knihoven, ať plán stojí na skutečném stavu a ne jen na handoutu.

Zip se mírně liší od handoutu (viz níže). Ještě rychlé měření tónu, starých cest a zbytků a přehled README knihoven.

Zajímavé: staré cesty (`code_guides/` apod.) jsou jen ve dvou souborech, ne „skoro všude“, jak píše handout. Ověřím to skutečnou kontrolou odkazů a podívám se na README knihoven.

Ahojky :-) Přečteno. Nejdřív stručně, co jsem četl a jak důkladně, pak pár zjištění, která se liší od handoutu, a nakonec návrh na dnešek.

## Co jsem četl

- **Handout 5 a chat:** oba celé. Posledních asi 30 bloků chatu je prázdných (vlákno se tam utnulo).
- **`docs.zip`:** všech 55 souborů vylistovaných a změřených skriptem (tón, staré cesty, přípony, odkazy). Obsah jsem četl jen u `MANIFEST.toml` a u rozdílu obou `README_MAIN`. Guidy samotné jsem nečetl.
- **`READMES.zip`:** jen názvy, velikosti a nadpisy, abych viděl rozsah. Je to 21 README, zhruba 450 kB: 11 základních knihoven (úroveň 01, od `sentinels` po `markdown`), 7 nástrojových (02, od `path` po `text`) a 3 extraktory (03).

## Co jsem při ověření zjistil jinak než handout

- **Tón je tvrdší, než handout uvádí.** `README_GUIDE_CODE` má 13× *must*, 11× *never*, 7× *always* a 60× *only* (handout: 4/8/5). `STRUCTURE` má 8/11/2/33.
- **Staré složky (`code_guides/` apod.) jsou jen ve dvou souborech:** `STRUCTURE` (16×) a `MANIFEST` (10×). Rozbité odkazy ale vedou i jinam: na verzované názvy z rozpracovaných verzí (`README_GUIDE_CODE_3.md#…`, `README_GUIDE_MAIN_README_1.md`) a na neexistující `_old/templates2/`. Mým hrubým skriptem jich v samotných guidech vychází asi 85, něco z toho mohou být falešné poplachy u kotev. Ukázky README (dalších asi 120) odkazují do skutečných knihoven, takže ty jsou v pořádku.
- **`MANIFEST.toml` už se tak jmenuje**, jen leží v `structure/`, ne v `templates/`, a má staré cesty i `.template`.
- **`README_MAIN.md.template` je novější** (12. 11., s tokeny `@@…@@`) než `.tmpl` (8. 11.). Ponechat by se měl obsah toho prvního pod názvem `.md.tmpl`.
- **Guidy odkazují na věci, které neexistují:** `check_links` (5×), `README_GUIDE.md` (3×) a `README_GUIDE_PROJECT.md` (1×).
- **Konce řádků:** všechny soubory mají LF.

## Návrh na dnešek

Přepočítal jsem to na malé dílky, ať kredit vydrží. Odkazy nechávám až na konec, jak jsi chtěl.

| # | Dílek | Co by vzniklo |
|---|---|---|
| 0 | **Rozhodnutí 5a až 5g** z handoutu | Bez tvé odpovědi použiju moje doporučení, takže to zabere pár minut. |
| 1 | **Úklid stromu** | Jeden `apply_cleanup.py` s `--dry-run`: sloučení `README_MAIN`, `tools/` na `templates/scripts/`, přesun `MANIFEST.toml` s novými cestami. |
| 2 | **Šablony na `.tmpl` a tokeny** (handout 6.4) | Dávka `structure_batch_01.txt` pro `conftest`, `test_public_api`, `patch`, `create_files` a kódové i helper šablony. V manifestu zmizí „pending“. |
| 3 | **`README_GUIDE_COLLABORATION.md`** (handout 6.3) | Nový guide s úmluvou o spolupráci, sladění rozporu mezi kap. 13.3 guide kódu a Workflow, oprava `create_files`. |
| 4 | **Podle sil:** kolo 6 guide testů, nebo přepis guide kódu | Zbytek dne, nebo další vlákno. |

Dílky 1 až 3 zvládneme s tím, co už mám. Pro dílek 4 mi chybí soubory z handoutu (oddíl 9): `HANDOVER_from_tests.md` a `patch_css_tests_1.py` pro testy, `HANDOUT_3_FINAL_GUIDE.md` pro kód. Napíšu to tedy až tam, nahrávat je nemusíš hned.

Přes den bych si průběžně zapisoval změkčení tónu u každého guide, na který sáhneme. Na konci pak zbyde jen kontrola, ne samostatný průchod. Jako měřítko pro konec si můžu nechat můj dnešní skript na odkazy a pustit ho znovu po všech úpravách.

Sedí ti takové pořadí, nebo bys začal jiným dílkem?

# Dotaz:

Super a tedy díky moc a souhlas :-)

a tedy rovnou se asi můžeme vrhnout i do práce s tím že souhlas dělej vše podle toho jak bylo navrženo, s tím, že uvidíme kam nás to zavede a kdyby cokoliv tak se ozvu :-)

# Claude:

Pojistka zabrala: v `section_testing_recipes.md` jsou 3 odkazy, ne 2. Třetí byl na řádku 200, který jsem dřív neviděl celý. Podívám se, kam míří.

Třetí odkaz míří na `conftest.template.py` a v tabulce ho mám, jen počet jsem špatně odhadl. Opravím očekávaný počet na 3 a spustím celý cyklus včetně kontrol po úpravě.

Dílky 0, 1 a 2 jsou hotové a vyzkoušené. Skripty jsem pustil na kopii `docs/` z tvého zipu (nejdřív `--dry-run`, pak ostře, pak podruhé). Obě si před zápisem ověří, že všechny nahrazované texty najdou přesně tolikrát, kolikrát čekají, a jinak nezapíšou nic.

## Jak je pouštět

Z kořene `simplibs-guide`, tedy tam, kde je složka `docs/`, v tomto pořadí:

1. `python apply_cleanup_1.py --dry-run`, pak `python apply_cleanup_1.py`
2. `python apply_templates_2.py --dry-run`, pak `python apply_templates_2.py`

Skripty žádné soubory nemažou kromě starého `README_MAIN.md.tmpl`, který nahradí novější verzí.

## Co se změní

- **Dílek 0:** rozhodnutí 5a–5g jsem vzal podle svých doporučení. `MANIFEST.toml` zůstává v `docs/structure/`, protože tam na něj guide odkazuje, a `tools/` se přesouvá do `templates/scripts/`.
- **Dílek 1, `apply_cleanup_1.py`:**
  - `README_MAIN.md.template` (novější, s tokeny) nahradí `README_MAIN.md.tmpl`.
  - `structure/tools/` se přesune do `structure/templates/scripts/`.
  - V `MANIFEST.toml` se přepíše 10 starých cest.
- **Dílek 2, `apply_templates_2.py`:**
  - `test_public_api` a `test_architecture` dostanou token `@@IMPORT@@` a `TODO(simplibs)` na místech pro autora: veřejná jména, podbalíčky a vrstvy.
  - Manifest: `test_public_api` už není `pending`. Přibyl `test_architecture` (`fill`) a `conftest` jako `pending`.
  - Všechny odkazy a zmínky `.template` a `_old/templates2/` v guidech vedou na skutečné soubory. Týká se to STRUCTURE, guide kódu, guide testů, obou test sekcí, Workflow, MAIN_README a HELPER_READMES, plus komentářů v helper šablonách.

Rozbitých odkazů je po těchto dvou krocích **60 místo 85**. Zbytek jsou hlavně staré složky (`code_guides/` a podobně), které mám podle plánu až na konec.

## Na co jsem narazil a nechal na tobě

- **`conftest.py.tmpl` je jen zaregistrovaný jako `pending`.** Má pět míst `# <- …` a prosté `NAME` místo tokenu. Podle pravidla 4 by tam měly být `TODO(simplibs)`. Je to samostatná úprava 216 řádků, zatím jsem na něj nesahal.
- **STRUCTURE nemá sekci o `test_architecture.py`.** Je popsaný jen v guide testů.
- **Kap. 14.2 guide kódu** pořád říká, že šablony mají `<PLACEHOLDER>` a komentář nahoře. To už neplatí a vyřeší se při přepisu guide kódu.
- **Řádek o složce `templates/` v guide testů** jsem přepsal obsahově, protože šablony teď leží na dvou místech. Stojí za rychlý pohled.

Další na řadě je dílek 3, `README_GUIDE_COLLABORATION.md` (rozpor mezi kap. 13.3 a Workflow, oprava `create_files`). Mám k tomu handout i `README_GUIDE_WORKFLOW.md`, ale začnu až po tvém potvrzení, že dílky 1 a 2 u tebe doběhly bez problémů. Pustíme se do něj hned?

# Dotaz:

Super a parádní a tedy poprosím pokračuj dál :-)

# Claude:

Jdu na dílek 3. Handout a Workflow guide mám v kontextu jen z dřívějška, takže si nejdřív znovu přečtu, co přesně se od nového guide čeká, a rozpor mezi kap. 13.3 a Workflow.

Workflow je kratší, než jsem čekal (187 řádků). Teď kap. 13 guide kódu a šablony `create_files` / `patch`, ať vidím rozpor i problémy se skriptem na vlastní oči.

`create_files` funguje (`py.typed` má 0 bajtů, odsazení první řádky zůstalo, chyby končí čistou hláškou). BrokenPipe v logu je jen artefakt mého `head -3`. Teď patch.

Tohle není chyba šablony, rozbil se mi test (escapování uvozovek při generování konfigurace). Napíšu test čistě přes samostatný Python soubor.

Dávka projde bez ztráty jediného bajtu. Teď `apply_collab_3.py` a měření.

Dílek 3 je hotový a vyzkoušený: dávku jsem rozdělil novou šablonou `create_files` na kopii po dílcích 1 a 2, výsledek je bajt po bajtu stejný jako zdroj, `apply_collab_3.py` projde `--dry-run`, ostrý běh i druhý běh.

## Jak to pustit

Z kořene `simplibs-guide` (tam, kde je `docs/`):

1. `collab_batch_01.txt` rozdělí tvůj `create_files.py`. Starý stačí, formát značek se nezměnil. Cesty v dávce začínají `docs/`, takže skript i dávka patří do kořene.
2. `python apply_collab_3.py --dry-run`, potom ostře.

Při kroku 1 uvidíš dvakrát `Overwritten`. To je záměr: přepisují se šablony `create_files.py.tmpl` a `patch.py.tmpl`.

## Co se změní

- **Nový `docs/collaboration/README_GUIDE_COLLABORATION.md`** (anglicky, ve stylu ostatních guide: pravidlo, důvod, příklad, *kdy ne*). Obsahuje:
  - začátek vlákna,
  - jednu věc najednou a nejvýš jednu otázku,
  - dohodnutí dávky předem,
  - co odpověď dodává,
  - jména dávek, která se neopakují,
  - co se viděl a co ne,
  - předávací dokument na konci vlákna,
  - tři vlákna nové knihovny,
  - kontrolní seznam.
- **`patch.py.tmpl` je přepsaný na styl `apply_*.py`:** `--dry-run`, už provedené přeskočí, zachová CRLF/LF a při chybě nezapíše nic.
- **`create_files.py.tmpl`:**
  - název dávky se zadává na příkazové řádce (konstanta je jen výchozí),
  - má `--dry-run`,
  - prázdný obsah zapíše prázdný soubor (pro `py.typed`),
  - regulár značky už nespolkne mezery z obsahu.
- **Workflow:** sekce o patchi je nová (číslované skripty, přeskakování hotového, `--dry-run`), popis `create_files`, číslování dávek, status a zpětný odkaz, vypadl vyřešený bod z otevřených otázek.
- **Guide kódu, kap. 13.3 a 13.5:** teď říkají totéž co Workflow. Nové soubory jdou v číslované dávce, změny v `apply_*.py` skriptu a celý soubor znovu jen záměrně.

## Rozhodnutí, která jsem vzal podle doporučení

Rozpor kód 13.3 proti Workflow jsem řešil jedním mechanismem pro kód i testy: dávka pro nové soubory, `apply_<téma>_<N>.py` pro změny. Důvod je ten, že přepsaný soubor schovává, co se změnilo. Jména jsou `<téma>_batch_NN.txt` a `apply_<téma>_<N>.py`, číslo se neopakuje ani napříč vlákny. Pokud ti jména nesedí, je to jedna věta v guide a jedna v Workflow.

## Dvě chyby, které jsem při zkoušení našel a opravil

Druhý běh mého skriptu padal, protože smazání odrážky se nedá poznat jako hotové (přesně na to upozorňuje nová šablona patche). Po náhradě sekce navíc chyběl prázdný řádek před `[▲ Back to top]`. Obojí je opravené a ověřené dalším během.

## Co jsem nechal být

- Tón (*never*, *always* a tučné věty ve Workflow) zůstává pro závěrečný průchod, jak je v plánu.
- Přibyl guide, který nemá úvodník ani šablonu první zprávy. Je to uvedené v jeho *Open questions*.
- Tabulka „balíčky pro vlákno“ (6.6) a odkazy na staré složky (60 rozbitých) zůstávají na později.

Teď bych navrhoval malý dílek, který zavře bod 6.4: dát `conftest.py.tmpl` tokeny a `TODO(simplibs)` na těch pět míst, a odstranit tak poslední `pending` z manifestu. Další by byl větší, kolo 6 testů, kde bych potřeboval `HANDOVER_from_tests.md` a `patch_css_tests_1.py`. Půjdeme nejdřív na `conftest`?

# Dotaz:

SUper a díky moc :-)

A tedy klidně pokračuj dál - zde jsou ty dva soubory co jsi chtěl (s tím že by mě zajímalo k čemu potřebuješ ten patch pro ccs  -tedy to byl opravný patch pro knihovnu css na které jsme si zkoušeli zda se podle guide dájí udělat testy, a tednto patch obsahuje jen opravu dle mého jen jednoho testu, který jediný nebyl 100% pokrytý, a tedy jen ze zvědavosti mě to zaujalo, že jsi si řekl zrovna o tento soubor) :-)

# Claude:

Nejdřív k tomu patchi, ať ti nezůstanu dlužen poctivou odpověď: **pro úpravy guide ho nepotřebuju**. Požádal jsem o něj, protože ho handout (oddíl 9) uvádí v balíčku pro kolo 6, ne protože by bez něj kolo 6 nešlo. Opravit ten jediný nepokrytý test a ověřit 100 % je tvůj krok z handoveru (bod 5.1), do guide nezasahuje. Jediné, k čemu se hodí, je jako skutečný vzorek patche: vkládá text, který obsahuje starý text (`NEW = OLD + …`), a přesně to je případ, na který jsem v nové šabloně `patch.py.tmpl` dával pozor. Ověřím na něm, že nová šablona opravdu funguje na reálném patchi. A pak pokračuju `conftestem`.

# Dotaz:

Super a díky moc .-)

A tedy povedlo se nám úspěšně vyčerpat free kredit - který tedy už je zase obnovený - a tedy poprosím tě zda by jsi moh navázat  pokračovat dál .-)

# Claude:

Jdu dál tam, kde jsme skončili: `conftest` zůstane nabídkou bloků a zmizí z manifestu. Pro zbytek je potřeba vidět hlavičku manifestu (legenda `status`) a sekci `conftest` v setup guide.

Navazuju. Dílek 3b (`conftest`) je hotový a vyzkoušený na kopii po všech předchozích skriptech: `--dry-run`, ostrý běh i druhý běh prošly.

## Co `apply_conftest_4.py` dělá

Pouští se po `apply_templates_2.py`, z kořene `simplibs-guide`.

- **`conftest.py.tmpl` zůstává nabídkou bloků.** Čtyři místa `# <- …` (knihovna s globálním přepínačem, registry, proměnné prostředí, základní třída) i hlavička jsou teď `TODO(simplibs)`. Jedno hledání tak najde všechno, co kopie nabídky ještě čeká. Šablona se pořád přeloží.
- **Z manifestu mizí záznam `conftest`.** Moje dřívější zaregistrování jako `pending` bylo chyba: setup guide výslovně říká, že je to „menu of blocks, not a file to copy whole“, takže ho generátor nemá vytvářet každé knihovně. V hlavičce manifestu je místo toho poznámka, proč tam není.
- **Legenda `status: pending` je pryč**, protože ji už nic nepoužívá. Manifest má teď 10 zdrojů a všechny existují.

Počet rozbitých odkazů zůstal 60, protože tenhle dílek na odkazy nesahal.

## Poznámky k handoveru

Handover je starší než zip. Překlepy v názvech šablon (`conftes`, `test_architectur`) už v zipu nejsou a odkazy po přesunu jsem už z velké části přepsal. Zbývá hlavně 60 rozbitých odkazů na staré složky (`code_guides/` a podobně), které chci udělat jedním skriptem s kontrolou kotev až na konec. Kde se handover a soubory liší, platí soubory.

K patchi pro CSS: ověřil jsem na něm novou šablonu `patch.py.tmpl`. Při druhém spuštění nic nezdvojí (v souboru zůstávají 2 testy, ne 3).

## Co dál: kolo 6

Navrhuju ho rozdělit na dvě půlky, ať jsou dávky malé a dobře zkontrolovatelné:

- **6a, úpravy 1 až 11** (hub, recepty, katalog nástrojů): nové recepty *Warnings* a *Offsets and spans*, nové řádky v tabulkách druhů kódu, `DOMAINS` v testu veřejného API a příklady pro `assert_action` a `assert_profile`. Text se připraví podle tvých aktuálních souborů v zipu.
- **6b, úpravy 12 až 14** (setup, Workflow, šablony): blok F do `conftest` (sdílená seedovaná data), poznámka o sandboxu a řádek v briefu.

Pro 6b bych potřeboval **`conftest.py` z pilotní knihovny `simplibs-extractor-css`**. Blok F rád převezmu z tvého skutečného kódu, než abych ho vymýšlel.

Můžu začít 6a?

# Dotaz:

Super a díky moc :-)

A tedy dneska jsem se pustil do všeho toho co jsme si zde včera předpřipravili a zaseknul jsem se u tohoto souboru.
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_collab_3.py

A tedy když ho spustím tak se mi vypíše:
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_collab_3.py 
Nothing was written. Problems:
  - docs/collaboration/README_GUIDE_WORKFLOW.md: 'Status: 🟡 **round 5**. Written from the way the `logger` tests were de' found 0x (expected 1)
  - docs/collaboration/README_GUIDE_WORKFLOW.md: 'The script is [`create_files.py.tmpl`](../structure/templates/scripts/' found 0x (expected 1)
  - docs/collaboration/README_GUIDE_WORKFLOW.md: '[⬅️ Back to README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md)' found 0x (expected 1)

Process finished with exit code 1

Mohl bys mi to nejprve nějak okomentovat abych věděl co se děje a co s tím :-)

# Claude:

Je to dobrá zpráva v tom smyslu, že pojistka zafungovala přesně tak, jak má: `Nothing was written` znamená, že se nezměnil ani jeden soubor, takže se nic nerozbilo a skript můžeš spouštět znovu, kolikrát chceš. Ještě než ti to celé vysvětlím, chci tu hypotézu ověřit, protože tvůj soubor nevidím. Připravím si malý diagnostický skript a vyzkouším ho na kopii, kterou schválně pokazím stejným způsobem, jakým se to mohlo stát u tebe.

Pokažená kopie dává přesně tvoje tři hlášky, takže hypotéza o drobných rozdílech v textu tvého souboru drží. Diagnostiku jsem kvůli `set -e` nestihl pustit, spustím ji znovu.

Zatím ti nic nezměnil a nic se nerozbilo, takže se není čeho bát. Hláška `Nothing was written` znamená, že pojistka zabrala.

## Co se děje

`apply_collab_3.py` pracuje jako „najdi přesně tenhle text a nahraď ho“. U každé úpravy hledá starý text v souboru, a když ho nenajde přesně jednou, zastaví se a nezapíše nic. U tebe se nenašly **3 z 10** textů ve `README_GUIDE_WORKFLOW.md`:

- řádek `Status: 🟡 **round 5**. …`
- odstavec o `create_files` (dva řádky)
- zpětný odkaz `[⬅️ Back to README_GUIDE_TESTS](…)`

Ostatní úpravy ve Workflow i všechny čtyři v guide kódu sedí, takže tvůj soubor je skoro stejný jako ten, na kterém jsem skript zkoušel. Liší se v těchto třech místech.

## Proč

Tvůj soubor nevidím, takže tohle je hypotéza, ne jistota. Nejpravděpodobnější je rozdíl, který není vidět. Šipka `⬅️` jsou ve skutečnosti dva znaky (šipka a neviditelný znak `U+FE0F`) a editory nebo kopírování ho umí ztratit. Status řádek nebo odstavec se mohl po stažení zipu ručně upravit nebo zalomit jinak.

Zkusil jsem to ověřit: v kopii jsem tyhle tři věci schválně pokazil (smazal neviditelný znak, přidal mezeru, spojil zalomený řádek) a skript vypsal **přesně tvoje tři hlášky**. To hypotézu podporuje, ale nedokazuje. Mohlo to být i něco jiného, třeba ruční úprava Workflow po stažení zipu.

## Co s tím

Připravil jsem `diag_collab_3.py`, který nic nezapisuje. Pro každý nenalezený text ukáže nejbližší řádek ve tvém souboru a rozdíl znak po znaku (neviditelné znaky vypíše jako `U+FE0F` a podobně).

1. Dej ho vedle `apply_collab_3.py` do kořene `simplibs-guide`.
2. Spusť `python diag_collab_3.py` a pošli mi celý výpis.
3. Podle něj upravím ty tři texty a pošlu opravený `apply_collab_3.py`.

Skript zatím nechci dělat automaticky „shovívavý“ vůči neviditelným znakům. Mohl by schovat skutečnou změnu, kterou chci vidět. Jakmile uvidím výpis, rozhodnu to podle toho, co v souboru opravdu je.

# Dotaz:

Super a díky moc .-)

a ted yzde je výpis z tohoto diag collab skriptu:
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\diag_collab_3.py 

docs/collaboration/README_GUIDE_WORKFLOW.md: 190 lines, CRLF endings: 0, LF-only endings: 190

  NOT FOUND (0x): 'Status: \U0001f7e1 **round 5**. Written from the way the `logger` tests were delivered an'
    line 1 of the text: closest is line 3 of the file
      replace: the script expects '5', the file has '6'
      insert: the script expects '', the file has '. Moved to the structure guides because it applies to every file the assistant hands over, not to tests alone'

  NOT FOUND (0x): 'The script is [`create_files.py.tmpl`](../structure/templates/scripts/create_fil'
    line 1 of the text: closest is line 52 of the file
      delete: the script expects 'create_files.py.tmpl`](../structure/', the file has ''
      delete: the script expects 's/script', the file has ''
      delete: the script expects 'py.', the file has ''
      insert: the script expects '', the file has 'e'
      insert: the script expects '', the file has 'ate.py`](../tests_guides/templates/create_files.template.py'
    line 2 of the text: found as line 53 of the file (identical)

  NOT FOUND (0x): '[\u2b05\ufe0f Back to README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md)'
    line 1 of the text: closest is line 23 of the file
      insert: the script expects '', the file has 'COLLABORA'
      replace: the script expects 'ESTS', the file has 'ION'
      delete: the script expects '../tests/', the file has ''
      insert: the script expects '', the file has 'COLLABORA'
      replace: the script expects 'ESTS', the file has 'ION_1'

docs/code/README_GUIDE_CODE.md: 1824 lines, CRLF endings: 0, LF-only endings: 1824
  every text is found or already replaced

Process finished with exit code 0

# Claude:

Výpis je užitečný a hned hypotézu opravuje. Moje domněnka o neviditelných znacích se **nepotvrdila**. Ve tvém souboru jsou skutečné obsahové rozdíly, neviditelný znak tam žádnou roli nehrál.

## Co z výpisu plyne

- **Status řádek:** tvůj soubor má `round 6` (já čekal `round 5`) a navíc větu o tom, že guide byl přesunut do structure guides, protože platí pro každý soubor, který asistent předává, ne jen pro testy.
- **Odstavec o `create_files`:** první řádek se liší výrazně. Odkaz u tebe míří na `../tests_guides/templates/create_files.template.py`, což je jiný tvar odkazu, než jaký jsem měl ve zipu. Druhý řádek odstavce je identický.
- **Zpětný odkaz:** u tebe vede na `README_GUIDE_COLLABORATION` s cílem **`README_GUIDE_COLLABORATION_1.md`**. Tvoje Workflow tedy už na nějaký collaboration guide odkazuje, a to pod jiným názvem než ten, který jsem vytvořil.

Z toho usuzuju, že tvoje `README_GUIDE_WORKFLOW.md` je **novější verze, než jakou jsem měl ve zipu**. Zbylých sedm úprav v ní (včetně celé sekce o patchi) sedí, takže tělo souboru je stejné a liší se jen tyto tři místa. Platí pravidlo, že soubor vyhrává nad mým obrazem o něm, a skript jsem psal podle starší verze.

## Proč na tom záleží

1. **Možná existují dva collaboration guide.** Ten můj (`README_GUIDE_COLLABORATION.md`) a nějaký tvůj rozpracovaný `_1`. Pokud ten druhý existuje, je potřeba rozhodnout, co s oběma, a slepě bych to nedělal.
2. **`apply_templates_2.py` na odkazy v tvé Workflow pravděpodobně vůbec nesáhl.** Hledal tvar `_old/templates2/` a tvůj odkaz má jiný tvar. Skript v takovém případě soubor tiše přeskočí a nehlásí chybu. Nic se tím nerozbilo, jen odkazy v tomhle souboru zůstaly ve starém tvaru. Vyřeším je při závěrečném průchodu odkazů.

## Co potřebuju

Pošli mi prosím **aktuální `README_GUIDE_WORKFLOW.md`** a napiš, jestli ve složce `docs/collaboration/` existuje **`README_GUIDE_COLLABORATION_1.md`** (pokud ano, přilož ho). Podle toho upravím ty tři texty a sladím je s tvým souborem. Pokud tvůj `_1` obsahuje něco, co v mém guide chybí nebo se s ním kříží, napíšu to dřív, než cokoli zapíšu.

Do té doby `apply_collab_3.py` prosím nespouštěj dál. Nic nezapsal, takže jsi v bezpečí a ostatní skripty (1, 2 a 4) na tom nezávisejí.

# Dotaz:

Jo aha tak to asi bude moje chyba - jde o to že jsem měl zde nějaké soubory dvakrát a a abych si ověřil který je novější jsem je přejmenoval na 1 a 2 a pak nechal genimi vypsat jaké jsou v nich rozdíli, a tedy pak jsem ten novější u kterého mi napsal že jen rozšiřuje tu předešlou verzy přejmenoval zpátky - ted yodebral jeho číslo a starý smazal - a tedy to je pak i zdrojem tohoto poroblému - tak nějak mě to nenapadlo .-)

A tedy zde je obsah složky collaboration:
docs/collaboration
docs/collaboration/README_GUIDE_COLLABORATION.md
docs/collaboration/README_GUIDE_WORKFLOW.md

A zde jsou obsa osubory:

# Claude:

Děkuju, ten příběh s přejmenováním to vysvětluje. Soubor „1“ a soubor „2“ se tedy mohly prohodit a ve tvé složce je novější `README_GUIDE_WORKFLOW.md` (kolo 6), než jaký byl ve zipu, podle kterého jsem skript psal. Není to tvoje chyba, spíš moje, že jsem se podle zipu spoléhal na jednu verzi. Podívám se, v čem přesně se liší, a hned oba soubory porovnám s tím, co jsem testoval.

Teď test na tvé skutečné verzi: kopie po dílcích 1 a 2, dávka s collaboration guide a **tvoje nahraná Workflow** místo té ze zipu.

Opravený `apply_collab_3.py` je hotový. Pustil jsem ho na kopii s **tvou skutečnou** Workflow a collaboration guide: `--dry-run`, ostrý běh i druhý běh prošly (9 úprav ve Workflow, 4 v guide kódu, podruhé nic).

## Co se stalo

Skript jsem psal podle starší Workflow ze zipu. Ta tvoje (kolo 6) se od ní lišila právě v těch třech místech a v ostatních byla stejná, proto se zastavil jen u nich. S přejmenováním to souviselo jen nepřímo: vybral jsi novější verzi, což bylo správně, ale já ji do té doby neviděl. Tvoje `README_GUIDE_COLLABORATION.md` je beze zbytku moje z dávky, takže druhý collaboration guide neexistuje. Odkaz na `README_GUIDE_COLLABORATION_1.md` byl jen zbytek verzovaného názvu z jiného vlákna.

## Co skript ve tvé Workflow teď dělá

- Zpětný odkaz míří na `README_GUIDE_COLLABORATION.md` (ne `_1`) a status dostal větu s odkazem na dohodu. Tvůj text „Moved to the structure guides …“ jsem nechal.
- Odkazy `../tests_guides/templates/…` (na `create_files`, `patch` a `TESTS_BRIEF`) vedou na skutečné `.tmpl` soubory. Tento tvar starých cest `apply_templates_2.py` nechytal.
- Odstavec o `create_files` říká, že dávka se zadává jako argument a že existuje `--dry-run`. Sekce o patchi je nová. Tvůj řádek o číslovaných dávkách v tabulce zůstal, moje věta o číslování je teď jen odkaz na dohodu.
- Z otevřených otázek zmizely dva body, které touto změnou přestaly platit (název dávky jako argument a rozpor s kap. 13.3). Zůstaly „batch for code“ a „batch's marker“.
- Guide kódu 13.3 a 13.5 se upraví stejně jako dřív.

Po úpravě nezbyl v `collaboration/` žádný rozbitý odkaz. V celé složce je rozbitých pořád 60, ale to jsou staré složky z konečného průchodu.

## Dvě poznámky

- Status ve tvé Workflow říká „Moved to the structure guides“, ale soubor teď leží v `collaboration/`. Je to tvoje formulace z jiného vlákna, nechal jsem ji, jen ti to říkám, jestli ji nechceš opravit.
- `diag_collab_3.py` už nepotřebuješ, můžeš ho smazat. Kdyby některý z dalších skriptů (`apply_conftest_4.py`) taky skončil s „Nothing was written“, pošli mi výpis, stačí to samé jako minule.

Z toho plyne jedna věc k plánu: zip, který mám, je starší než tvoje aktuální složka, a kolo 6 je 14 úprav přesně proti tvým současným souborům. Pošleš mi prosím **čerstvý `docs.zip`** (a k bloku F až budeš mít, `conftest.py` z pilotní knihovny)? Díky tomu se podobná chyba u kola 6 nezopakuje.

# Dotaz:

Super a díky moc .-)

Ale raději bych se vyhnul posílání celého zipu, protože tím bychom si asi vyčerpali celý kredit - a tedy díval jsem se do chatu s gemini - kde jsem řešil všechny ty soubory na které jsem narazil že je mám v nějaké formě dvakrát, a tedy to co jsem dělal je že jsem je vždy přejmenvoal na 1 a 2 a tedy nechal jsem si je porovat - kdy tedy asi až na tento který jsme nyní řešili, všechny ty co jsme měli byli novější take zůstali - a ted ydá se předpokládat že většina souborů je tak jak je máš nyní :-)

A tedy poprosil jsem gemini aby prošlel celé vlákno kde jsme to dělali a vypsal mi všechny soubory které jsem takto ověřoval a napsal mi který zůstal, a ted yzde je jeho odpověď:

---
Ano, samozřejmě, že to můžu udělat! Prošel jsem celé naše vlákno a tady je přehled všech dvojic souborů, které jsme společně porovnávali, včetně toho, **která verze z dané dvojice vyhrála a zůstala** (případně jaký byl závěr srovnání):

1. **Testovací workflow pro GitHub Actions**
* Porovnávané soubory: `tests.yml_new.tmpl` vs. `tests.yml_old.tmpl`


* **Výsledek / Který zůstal:** Soubory byly **zcela totožné** (identické), takže obsahově nebylo co měnit.




2. **Konfigurace projektu `pyproject.toml**`
* Porovnávané soubory: `pyproject_tests.toml.tmpl` (testovací výřez) vs. `pyproject.toml.template` (celková šablona)


* **Výsledek / Který zůstal:** Zůstala **celková šablona (`pyproject.toml.template`)**. Testovací výřez byl jen dílčí ukázkou, ale kompletní master šablona v sobě obsahuje všechno podstatné navíc.




3. **Průvodce hlavním README (`README_GUIDE_MAIN_README`)**
* Porovnávané soubory: `README_GUIDE_MAIN_README_1.md` vs. `README_GUIDE_MAIN_README_2.md`


* **Výsledek / Který zůstal:** Zůstala **druhá verze (`_2.md`)**, protože správně reflektuje novou strukturu odkazů (např. na `README_GUIDE_STRUCTURE` a konce řádků).




4. **Šablona hlavního README (`README_MAIN.md` template)**
* Porovnávané soubory: `README_MAIN.md_2.tmpl` vs. `README_MAIN.md_2.template`


* **Výsledek / Který zůstal:** Zůstala verze s příponou **`.template` (ta s tokeny `@@NAME@@`, `@@IMPORT@@` a `@@ABOUT@@`)**. Shodli jsme se na tom, že pro AI generování a přesné dosazování proměnných je tento tokenový formát nejlepší.




5. **Průvodce workflow (`README_GUIDE_WORKFLOW`)**
* Porovnávané soubory: `README_GUIDE_WORKFLOW_1.md` (round 5) vs. `README_GUIDE_WORKFLOW_2.md` (round 6)


* **Výsledek / Který zůstal:** Zůstala **druhá verze (`_2.md`)**. Rozšiřuje předchozí o nové pravidlo pro číslování dávek (`_NN.txt`), upravuje cesty k šablonám a rozšiřuje sekci otevřených otázek.




6. **Průvodce spoluprací (`README_GUIDE_COLLABORATION`)**
* Porovnávané soubory: `README_GUIDE_COLLABORATION_1.md` vs. `README_GUIDE_COLLABORATION_2.md`


* **Výsledek / Který zůstal:** Zůstala **druhá verze (`_2.md`)**. Jde o kompletně přepracovanou, praktičtější a propracovanější verzi, která zavádí schvalování dávek předem, bezpečné názvy souborů a užitečný checklist na závěr.

---

A etdy koukni na to  - s tím že tedy ostatní soubory se něměnili takže jsou tak jak jsem ti je včera poslal v zipu - toto jsem dělal když jsem čekal na obnovení ktreduitu a jen u těch souborů, které jsem měl z nějakého důvodu takto dvakrát.

a ted yto co bych spíše navrhoval je že ti mohu doposlat ty které budeš ještě potřebovat vidět.

S tím že už jsem spustil i apply_conftest_4.py a ten prošel bez problémů - takže i tento krok máme za sebou :-)

A tedy zde je to co jsi mi vypsal na konci odpovědi kde jsi mi vytvářel tento poslední patch:
---
Navrhuju ho rozdělit na dvě půlky, ať jsou dávky malé a dobře zkontrolovatelné:

* 6a, úpravy 1 až 11 (hub, recepty, katalog nástrojů): nové recepty Warnings a Offsets and spans, nové řádky v tabulkách druhů kódu, `DOMAINS` v testu veřejného API a příklady pro `assert_action` a `assert_profile`. Text se připraví podle tvých aktuálních souborů v zipu.
* 6b, úpravy 12 až 14 (setup, Workflow, šablony): blok F do `conftest` (sdílená seedovaná data), poznámka o sandboxu a řádek v briefu.

Pro 6b bych potřeboval `conftest.py` z pilotní knihovny `simplibs-extractor-css`. Blok F rád převezmu z tvého skutečného kódu, než abych ho vymýšlel.
Můžu začít 6a?
---

Takže na to třeba můžeme navázat :-)

S tím že je asi i možné že tím že jsem soubory přejmenováváal se změnili odkazy které na ně odkazovali - ale zase toto bych asi nyní neřešil, protože po tomto vláknu nás čeká stejně ještě další vlákno kde se budeme věnovat kodum a složce src - a tedy i zde začnu tím, že nejprve nahraji celý obsah docs a poprosím tě tam aby jsi mi to ještě jednou celé překontroloval, takže tyto nepřesnosti v odkazech by se tam asi odhalili a je podle mě lepí to takto nechat až na toto kolo, než nyní nahrávat vše znova :-)

A tedy můžeme si to nechat jako poznámku do handoutu pro to další vlákno a v tomto dotáhnout to co jsme měli v plánu :-)

ted yspíše to je více moje chyba než tvoje, ale zase na druhou stranu nejde o nic co bychom po té zase neměli možnost napravit - takže v tuto chvíli asi v klidu a můžeme pokračovat dále :-)

S tím že kdyby jsi chtěl nějaký z těch souborů tak napiš.

A tedy zde je confest z knihovni css:
G:\!!!PYTHON\simplibs\LIBS\03-04__EXTRACTOR_CSS\simplibs-extractor-css\tests\conftest.py

A tedy jen aby tozaznělo - tak tento kod jsi psal čistě na základě guidu - etdy ve vláknu kde jsi mi připravoval podklady pro docs/tests jsme pak na konci udělali test, kdy jsem ti předal obsah src pro novou knihovnu, por kterou jsem měl zatím jen kod a ty sji mi pak vrátil kompletní testy i s tímto confest - a tedy píšu to jen aby jsi si nemyslel že je to nějaký můj dřívější soubor, ale soubor který vznikl čistě na základě guide instrukcí, které máš k dispoozici :-)

A ted ypokud je to tak v pořádku a nepotřebuješ nic dalšího, klidně pokračuj na další várku, a pka mi na konci vypiš i co nás jetě vše čeká v tomto vláknu - a nebo tím raději začni a pak dělej to ostatní - tak aby kdyby náhodou nám došel ktredit tak jsem viděl přesně místo kde jsme se zastavili - a tedykdybys potřeboval před tím vidět i nějaké soubry z těch co jsem porovnával - nebo i cokoliv dalšího, tak napiš, a vše rád dopošlu :-) :-) :-)

# Claude:

Začnu výpisem, kde jsme, ať je vidět místo zastavení, kdyby došel kredit.

## Stav vlákna

| | Co | Stav |
|---|---|---|
| ✅ | `apply_cleanup_1.py`, `apply_templates_2.py`, `collab_batch_01.txt` | podle tebe spuštěno |
| ✅ | `apply_conftest_4.py` | spuštěno, prošlo |
| 🟡 | opravený `apply_collab_3.py` (verze pro tvou Workflow kola 6) | **čeká na tvůj běh** |
| ⬜ | kolo 6, část 6b (setup, Workflow, brief, blok F do `conftest`) | **dělám teď** |
| ⬜ | kolo 6, část 6a (hub, recepty, katalog nástrojů) | potom |
| ⬜ | handout pro další vlákno | na konec |

**Poznámky do handoutu (zatím):**
- Odkazy: v celé složce je zhruba 60 rozbitých odkazů na staré složky (`code_guides/` apod.) a po tvém přejmenovávání verzí mohly vzniknout další. Jedna kontrola s kotvami v dalším vlákně je správné místo.
- Tón (*must/never/always*) je na závěrečný průchod.
- STRUCTURE nemá sekci o `test_architecture.py`. Kap. 14.2 guide kódu popisuje staré šablony. Chybí tabulka „balíčky pro vlákno“ (6.6). Guidy odkazují na neexistující `README_GUIDE.md`, `README_GUIDE_PROJECT.md` a `check_links`.
- Nepotvrzené: běh GitHub Actions.

K tvému výpisu z Gemini: body 4, 5 a 6 jsem mezitím nezávisle potvrdil proti souborům (tokenové `README_MAIN`, Workflow kola 6, collaboration guide, který je beze zbytku můj). Ostatní nemám jak ověřit, ale nic jim neodporuje. Zip tedy posílat nemusíš. Starou verzi `_1` collaboration guide jsem neviděl, takže jestli měla něco, co v mojí chybí, mám to jen z tvého popisu.

Pustím se do 6b. Nejdřív si ověřím současný stav souborů, kterých se týká.

Pro 6b mám všechno kromě jedné drobnosti: kde setup guide zmiňuje `fail_under` (úprava 12 chce poznámku, že je potvrzené lokálně) a jak zní řádek 90 hubu.

`apply_round6b_5.py` je hotový a vyzkoušený na kopii, která odpovídá tvému stavu (po všech dosavadních skriptech, s tvou Workflow kola 6). `--dry-run`, ostrý běh i druhý běh prošly a šablona `conftest` se pořád přeloží.

## Co skript dělá (úpravy 12, 13 a řádek z 14)

- **`conftest.py.tmpl`:** přibyl blok F (sdílená seedovaná data) a jeho řádek v hlavičce. Blok vychází z tvého pilotního `conftest.py`. Porovnal jsem klíčové věci: session fixture, seed 31, 300 vzorků, délka 0 až 14 kousků. Místa pro autora jsou `TODO(simplibs)`: seznam kousků `PIECES`, který je schválně prázdný, takže se nedá použít nevyplněný, a název fixture.
- **Setup guide:**
  - nový řádek F v tabulce bloků,
  - upřesnění, že fixture pro jeden soubor zůstává v souboru a sdílená vzorková sada je blok F,
  - `fail_under` je potvrzené lokálním během pilotu.
- **Workflow:** odstavec o částečné kontrole v sandboxu (zástupky závislostí, stub `pytest`, řádkové pokrytí přes `trace`) s důrazem, že je to zkouška, ne důkaz.
- **`TESTS_BRIEF.md.tmpl`:** řádek „Registries of another library this library registers into“.

## Dvě věci, na které se chci upozornit

- **Znění hlášky u `fail_under`.** Guide uváděl „Required test coverage of 100% not reached“, tvůj handover z pilotu mluví o „Coverage failure … fail-under=100“. Dal jsem pozorované znění a napsal, že CI běh je pořád nepotvrzený. Pokud sis v pilotu poznamenal přesný řádek, můžeme ho dosadit doslova.
- **`import random` uprostřed souboru** u bloku F je záměrně stejný styl jako import u bloku E. Kdyby linter na šablonách vadil, týká se to obou bloků.

## Co po tobě potřebuju

Spusť prosím v tomto pořadí z kořene `simplibs-guide`: nejdřív opravený `apply_collab_3.py`, potom `apply_round6b_5.py`, vždy nejdřív s `--dry-run`. Napiš mi výsledek.

## Stav a další krok

| | Co | Stav |
|---|---|---|
| ✅ | skripty 1, 2, 4 a dávka 1 | spuštěno |
| 🟡 | `apply_collab_3.py` (oprava) a `apply_round6b_5.py` | **čekají na tvůj běh** |
| ⬜ | kolo 6a (hub, recepty, katalog nástrojů) | další |
| ⬜ | `DOMAINS` v `test_public_api` (úprava 14) | čeká na soubor |
| ⬜ | handout pro další vlákno | na konec |

Kolo 6a rozdělím: **úpravy 1 až 7 a 9** (hub, recepty, katalog) zvládnu bez dalších souborů a udělám je jako první. Pro **úpravy 8, 10, 11 a kostru `DOMAINS`** by se hodily skutečné příklady z pilotu. Pokud je máš po ruce, pošli:

- `tests/test_public_api.py` z pilotní knihovny (tabulka `DOMAINS`),
- jeden pilotní test, který používá `assert_action` s řetězcem presetů a `deep_check=False`,
- jeden test s `assert_profile` (CSS profily).

Potřebuju jen ty tři soubory, ne celý zip. Bez nich nechám tyto čtyři úpravy zatím nehotové a zapíšu je do handoutu.

# Dotaz:

Super a díky moc :-)

A etdy už tu na mě vykuklo že máme jen 10% kreditu .-)
Takže malinko bych změnil přístup a nyní bych se zaměřil na 6a - tedy nebudu ti posílat žádné soubory navíc ta kaby se nám jejich načítáním nevyčerpal kredit  - a dopošlu ti je až se nám zase obnoví a půjdeme na domains - takže tě jen poprosím aby jsi mi to připoměl i na konci této další tvojí odpovědi, kterou pravděpodobně budu číst až za 3 hodiny :-)

A tedy nyní tě poprosím o dávku 6a - s tím jen pro informaci `apply_collab_3.py` (oprava) a `apply_round6b_5.py` jsem už jsoouštěl a obojí proššlo bez výhrad, takže tyto máme hotové a i potvrzené e vše je v pořádku .-)

A ted ypoprosím o vygenerování 6a - etdy té části pro kterou máš vše potřebné :-)

# Claude:

Jdu na 6a, tedy úpravy 1 až 7 a 9. Kredit je krátký, takže čtu jen místa, která se mění: C4 a tabulku v hubu, stavový řádek a otevřené otázky, tabulku druhů kódu v receptech a kartu `assert_rule_contract`.

Potřebuju ještě celý řádek C4 a pak recepty a katalog nástrojů.

Zbývá karta `assert_rule_contract` v katalogu nástrojů (úprava 9).

# Dotaz:

Super a díky moc :-)

A tedy kredit se vyčerpal dříve než jsi to stačil dokončit :-) Ale už je zase plně obnovený, takže úplně v klidu - můžeš tedy zase navázat tam kde jsi přestal a pokračovat dále, s tím že v tom dalším dotaze počítám s tím že ti mám doposlat ty tři soubory:
---
tests/test_public_api.py z pilotní knihovny (tabulka DOMAINS),
jeden pilotní test, který používá assert_action s řetězcem presetů a deep_check=False,
jeden test s assert_profile (CSS profily).
---
A tedy to až dokončíme tuto první část :-)

A ted ypoprosím aby jsi navázal tam kde jsi skončil a pokračoval dál :-)

# Claude:

Navazuju tam, kde jsem skončil: čtu kartu `assert_rule_contract` (je na řádku 69, předchozí hledání mělo jen špatný vzor nadpisu).

Mám všechno potřebné. Píšu `apply_round6a_6.py` (úpravy 1 až 7 a 9); úpravy 8, 10, 11 a `DOMAINS` v něm schválně nejsou, čekají na tři pilotní soubory.

Kolo 6a (část, na kterou mám všechno) je hotové: `apply_round6a_6.py`. Vyzkoušel jsem ho na kopii v tvém aktuálním stavu (po `apply_round6b_5.py`): `--dry-run`, ostrý běh i druhý běh prošly. Nové odkazy a kotvy nepřidaly žádný rozbitý odkaz (zůstává 60 starých).

## Co skript dělá

Spouští se po `apply_round6b_5.py`, z kořene `simplibs-guide`, nejdřív s `--dry-run`.

- **Hub** (4 úpravy):
  - C4 má větu, že odmítnutí z `@validate_call` / `@validate_dataclass` se ověřuje jen třídou (`ValidationError`).
  - Tabulka „what is under test“ dostala tři řádky: instance pravidla z operátorů, kód, který varuje, a registrace do cizích registrů.
  - Status říká, že pilot je hotový.
  - V otevřených otázkách přibyla poznámka o registry fixture, která sahá do privátního modulu cizí knihovny.
- **Recepty** (5 úprav):
  - nové sekce *Warnings* a *Offsets and spans* (včetně ToC),
  - tři řádky v tabulce druhů kódu,
  - odrážka o seedované vzorkové sadě jako session fixture (blok F),
  - status kola 5.
- **Katalog nástrojů** (2 úpravy): `assert_rule_contract` je pro třídu `Rule`, instance složená z operátorů dostane tabulku chování.

## Co zkontrolovat

- **Ukázkový kód v nových receptech je ilustrační**, ne z pilotu. Funkce `outline` a `find_comment` jsou vymyšlené. Skutečné příklady z pilotu doplním, až dostanu soubory.
- **Status v hubu** používá čísla z handoveru (763 testů, 99,86 %) a píše, že poslední větev uzavřel jeden další test. Jestli jsi `patch_css_tests_1.py` už pustil a máš 100 %, řekni a upravím formulaci na potvrzený stav.
- **Z otevřených otázek v hubu jsem nic neodebral.** Pilot žádnou z původních čtyř nevyřešil, proto je to jen přidání.

## Stav

| | Co | Stav |
|---|---|---|
| ✅ | skripty 1, 2, 4, 5 (`round6b`), `collab_3` (oprava), dávka 1 | spuštěno |
| 🟡 | `apply_round6a_6.py` | **čeká na tvůj běh** |
| ⬜ | úpravy 8, 10, 11 a kostra `DOMAINS` (úprava 14) | čekají na tři soubory |
| ⬜ | handout pro další vlákno | na konec |

## Připomínka: tři soubory z pilotu

Až budeš mít chvíli, pošli prosím:

1. `tests/test_public_api.py` z `simplibs-extractor-css` (tabulka `DOMAINS`),
2. jeden pilotní test s `assert_action`, řetězcem presetů a `deep_check=False`,
3. jeden test s `assert_profile` (CSS profily).

Z nich udělám poslední dávku kola 6 (úpravy 8, 10, 11 a `DOMAINS` v šabloně) a potom handout. Další vlákno ti tam shrne i to, co jsme si poznamenali: kontrola odkazů, tón, chybějící sekce `test_architecture` ve STRUCTURE a tabulka balíčků pro vlákno.

# Dotaz:

Super a díky moc :-)

A tedy skript prošel:
---
G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\.venv\Scripts\python.exe G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide\apply_round6a_6.py 
Changes:
  * docs/tests/README_GUIDE_TESTS.md: 4 done, 0 already in place
  * docs/tests/sections/section_testing_recipes.md: 5 done, 0 already in place
  * docs/tests/sections/section_testing_tools.md: 2 done, 0 already in place

Done.

Process finished with exit code 0
---

A tedy můžeme pokračovat dále :-)

S tím že nyní je ted čas na to doposlat ty tři soubory o které jsi mě žádal:

1) test_public_api
G:\!!!PYTHON\simplibs\LIBS\03-04__EXTRACTOR_CSS\simplibs-extractor-css\tests\test_public_api.py

2) pár testů s assert actions:
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/actions/test_CssOutline.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/actions/test_RemoveCssImports.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/presets/test_CSS_LINE_CLEAN.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/presets/test_CSS_LINE_NO_IMPORTS.py

3) pár testů s assert profile:
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/profiles/test_CSS_CODE_CLEAN.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/profiles/test_CSS_CODE_NO_IMPORTS.py
file:/G:/!!!PYTHON/simplibs/LIBS/03-04__EXTRACTOR_CSS/simplibs-extractor-css/tests/profiles/test_CSS_DATA_ALL.py

S tím že kdyby bylo třeba cokoliv dalšího, tak napiš :-) 
A tedy jinak pokračuj s další dávkou :-)

# Claude:

Skript z minula tedy prošel i u tebe. Soubory jsem dostal, ještě si přečtu tři místa, která se budou měnit: sekci o `test_public_api.py` v receptech, karty `assert_action` a `assert_profile` v katalogu a šablonu `test_public_api.py.tmpl`.

Dávka s pilotními příklady je hotová: `apply_round6c_7.py`. Vyzkoušel jsem ho na kopii v tvém aktuálním stavu (po `apply_round6a_6.py`): `--dry-run`, ostrý běh i druhý běh prošly a šablona se přeloží.

## Co skript dělá

Pouští se po `apply_round6a_6.py`, z kořene `simplibs-guide`, nejdřív s `--dry-run`.

- **Recepty:**
  - v sekci o `test_public_api.py` je odrážka o tabulce `DOMAINS` a ukázka z pilotu (tabulka, test sub-balíčků a identita `register_all` s balíčkem `plugin`),
  - mezi doprovodnými testy akce přibyl bod „options reach the function“.
- **Katalog nástrojů:**
  - `assert_action` má skutečné příklady akce s volbami (`invalid_init_params`) a řetězce presetů (`deep_check=False`),
  - karta `assert_profile` už není „unused so far“, má skutečný příklad profilu `CSS_CODE_CLEAN` a popis tří doprovodných testů.
- **Šablona `test_public_api.py.tmpl`:** přibyla kostra `DOMAINS`, tabulka `ORIGINS` a dva testy. Obě místa pro autora mají `TODO(simplibs)`.

Všechny ukázkové řádky v nových blocích jsem strojově porovnal s tvými osmi pilotními soubory a **každý tam je doslova**. Test sub-balíčků v šabloně je v pilotu taky doslova.

## Na co upozorňuju

- **Opravil jsem rozpor v šabloně.** Komentář tvrdil, že identita `is` se kontroluje v testech podsložky, ale pilot ji kontroluje přímo v `test_public_api.py` a recept to taky říká. Komentář je upravený.
- **`ORIGINS` je moje zobecnění.** Pilot má identitu napsanou jako dva ruční testy, já v šabloně udělal tabulku `ORIGINS` s jedním parametrizovaným testem (stejný styl jako `CALLABLES`). Pilot to nepotvrdil. Pokud chceš věrnou kopii pilotu, je to malá změna.
- **V kartě `assert_profile` jsem vysvětlil jen to, co plyne z pilotu.** U `cover_all_suffixes` jsem význam záměrně nepsal, protože tool nemá README a tvé soubory ho nevysvětlují. Karta říká, že popsaný tvar je ten potvrzený.
- **Počet rozbitých odkazů** je teď 61, nově přibyl odkaz `#assert_profile`. Prověřil jsem ho: všech 9 hlášených v katalogu nástrojů jsou kotvy s podtržítkem (`#assert_rule_contract` a podobně). Můj kontrolní skript podtržítka v kotvách odstraňuje, GitHub je ale zachovává, takže jsou to **falešné poplachy**. Skutečný počet rozbitých je nižší. Do handoutu si zapíšu, že kontrola odkazů v dalším vlákně musí podtržítka ponechat.

## Stav

| | Co | Stav |
|---|---|---|
| ✅ | skripty 1, 2, 4, 5, 6 a `collab_3` (oprava), dávka 1 | spuštěno |
| 🟡 | `apply_round6c_7.py` | **čeká na tvůj běh** |
| ✅ | kolo 6 | po tvém běhu hotové, všech 14 úprav |
| ⬜ | handout pro další vlákno | další |

Z plánu pro tohle vlákno zbývá jen handout. Napíšu ho jako jeden soubor s tím, co je hotové, co ne a co při dalším průchodu ověřit: kontrola odkazů (se správným slugem kotev), průchod tónem, chybějící sekce `test_architecture` ve STRUCTURE, kap. 14.2 guide kódu, tabulka balíčků pro vlákno, odkazy na neexistující soubory a nepotvrzený běh GitHub Actions. Mám to napsat teď, nebo chceš před tím ještě něco dodělat?

# Dotaz:

Super a tedy parádní a díky moc :-)

Poslední dávka proběhla také bez problému, a ted ymůžeme se pustit do handoutu, s tím že ak sem do chatu mi napiš, co všechno za soubory bych ti v tom úvodním dotaze v novém vláknu měl poslat, zda vše to co tady, a nebo něco dalšího?

# Claude:

Rád. Aby byl nový handout opravdu samostatný (a nemusel jsi nahrávat i starý), znovu si přečtu `HANDOUT_5_DOCS.md` a převezmu z něj to, co pořád platí.

Mám čísla. Píšu handout jako jeden samostatný soubor, který nahrazuje `HANDOUT_5_DOCS.md`.

Handout je hotový: `HANDOUT_5_DOCS_UPDATE.md`. Je samostatný, takže nahrazuje starý `HANDOUT_5_DOCS.md` i `HANDOVER_from_tests.md`. Název jsem zvolil tak, aby se nepral s případným „Handoutem 6“ pro `src`, pokud existuje.

## Co poslat v úvodní zprávě nového vlákna

**Nutné:**
1. **`HANDOUT_5_DOCS_UPDATE.md`**: první zpráva vlákna.
2. **Čerstvý zip celé složky `docs/`**: bez něj nejde udělat úvodní kompletní kontrolu. Po mých skriptech a tvých ručních přejmenováních je moje kopie jen simulace.

**Pokud to vlákno půjde i na guide kódu:**
3. **`HANDOUT_3_FINAL_GUIDE.md`** (seznam úprav guide kódu). Tento soubor jsem v tomhle vláknu nikdy neviděl, ale handout na něj pro přepis guide kódu odkazuje. Pokud půjdeš nejdřív jen na kontrolu `docs/`, může počkat.

**Pokud půjdeš na `src`:**
4. Samostatný handout pro `src` (to, čemu starý handout říkal „Handout 6“), pokud existuje.

**Už nepotřebuješ:**
- `HANDOUT_5_DOCS.md` a `HANDOVER_from_tests.md` (jejich obsah je v novém handoutu a všech 14 úprav z pilotu je aplikovaných),
- skripty `apply_*.py`, dávku a diagnostiku (jsou spuštěné, v handoutu je tabulka, co který udělal),
- přepisy chatů (včetně tohoto) a `READMES.zip` (kdybys chtěl, ať vidím rozsah knihoven při práci na `src`, pošli ho až tehdy).

## Úspora kreditu

Pokud tlačí kredit, můžeš ze zipu vynechat **`docs/readme/examples/`** (15 ukázek README). Kontrolu jejich shody s guide dělám až jako poslední a dá se poslat zvlášť na vyžádání. Odkazy v nich se do počtu rozbitých stejně nepočítají.

## Co si hlídat

- **Čísla v handoutu** (odkazy, tón) jsou z kopie, ne z tvé složky. Handout to říká výslovně v oddílu 9.
- **Handout přiznává, co jsem neviděl:** celé guide kódu, STRUCTURE, RELEASE a oba README guide. Nové vlákno tak ví, že kontrola je ještě před ním.
- **Odkazy:** v handoutu stojí, že kontrola musí ponechat podtržítka v kotvách, jinak by zase hlásila falešné poplachy.

## Stav vlákna

| | Co | Stav |
|---|---|---|
| ✅ | skripty 1, 2, 4, 5, 6, 7, `collab_3`, dávka 1 | spuštěno |
| ✅ | kolo 6 (všech 14 úprav) | hotovo |
| ✅ | handout pro další vlákno | hotovo |
| ⬜ | kompletní kontrola `docs/`, guide kódu, `src` | další vlákno |

Z plánu pro tohle vlákno už nic nezbývá. Díky za dobrou spolupráci a za trpělivost s kreditem.

# Dotaz:

Super a tedy ještě využiji tohoto kreditu tady a poprosím tě o kontrolu tohoto handoudu který jsi tedy zatím neviděl, a zhodnoť mi jen zda ho mám předávat a nebo už je minulostí a do nového vlákna ho rději nedávat abych tě tam tím třeba nepletl?

# Claude:

Doporučuju ho **předat**, ale ne bez poznámky. Je to jediný zdroj rozhodnutí pro přepis guide kódu (oddíl 3 s čísly kapitol a oddíl 4 s návrhy), které se jinde nenacházejí. Můj nový handout na něj pro bod 6.2 výslovně odkazuje. Zastaralé jsou ale některé jeho části, které by mě mohly zmást.

## Co v něm platí a co ne

| Oddíl | Verdikt |
|---|---|
| **1. Jak pracovat** | Platí, ale je nahrazený oddílem 1 nového handoutu, který navíc obsahuje číslování dávek a skriptů. Neodporuje mu, jen duplikuje. |
| **2. Kde jsme** | **Zastaralé.** Cesty `docs/code_guides/` jsou dnes `docs/code/`, plán („~70 souborů“, „další vlákno rozbor“) neodpovídá současnosti (55 souborů, kolo 6 hotové). |
| **3. Rozhodnuto** | **Platí, hlavní hodnota.** Čeká na zapsání do guide kódu. |
| **4. Navrženo, čeká na potvrzení** | Platí. U bodů 2, 6, 11, 17 jde o drobnosti, které jsme brali jako „podle doporučení“. U bodů 1 (`error_name`) a 10 (`_common`) se na autora ještě čeká. |
| **5. Úkoly pro guide** | Až na dvě věci platí: 5.3 bod 4 (kde má bydlet dohoda o předávání) je **vyřešený**, protože existuje collaboration guide a kap. 13.3/13.5 jsou sladěny. A cesty v 5.3 a 5.4 jsou staré. Čísla v 5.1 (4× *must*, 8× *never*…) jsou přepsaná novým měřením (12/11/7/61). |
| **6. Audit před 1.0.0, 7. Trasování výjimek, 8. nápady** | **Nepatří do docs vlákna.** Jsou to nálezy v kódu knihoven (např. chyba se vzorem `"simplibs/"`). Hrozí, že by mě odvedly od úkolu. Nový handout je výslovně označuje jako „ne guide“. |

## Doporučený postup

Přilož ho, ale na začátek první zprávy dej čtyři řádky, které určí pořadí důležitosti, například:

> Přiložený `HANDOUT_3_FINAL_GUIDE` platí pro přepis guide kódu (oddíly 3, 4 a 5). Oddíly 1 a 2 jsou nahrazené `HANDOUT_5_DOCS_UPDATE.md`, cesty `code_guides/` a `tests_guides/` jsou dnes `code/` a `tests/`, bod 5.3.4 je vyřešený. Oddíly 6, 7 a 8 patří do auditu knihoven, v tomto vlákně je ignoruj. Rozpor řeší soubor, ne handout.

## Co jsem neověřil

Ověřil jsem ho proti nové situaci a proti tomu, co jsem v tomto vláknu měřil. **Neporovnal jsem ale čísla kapitol (2.1, 2.5, 4.2 …) se skutečným `README_GUIDE_CODE.md`**, protože jsem ho celý nečetl. Při úvodní kontrole v novém vlákně se to ukáže jako první věc a případně se opraví.

Pokud chceš, můžu příště připravit zkrácenou verzi s oddíly 3 až 5 a bez 6 až 8. Jinak stačí ten čtyřřádkový úvod.
