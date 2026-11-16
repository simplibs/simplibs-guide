# Dotaz:

Ahojky :-)

Pracujeme spolu na mikroknihovním systému siplibs a zítra bych se ád věnoval vytváření guide podkladů pro psaní kodu v simple sistému - tdy jakýsi manuál jak pro mě tak pro tebe tak i pro případné další uživatele - i kyž mi dva jsme to kuli čemu to dělám - tak abyh nti nemusel pokařždé vysvětlovat vše od nuly ale jen ti předal tyto podklady a pak jsem na nich dále stavěli - a tedy postupně si popíšeme úplně vše - a tedy něco už i máme jako hrubou nedotaženou přípravu:
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/templates.zip
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/SIMPLIPS_GUIDE.zip
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/tests.template.yml
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/konvence%20kodu.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/tools/check_docs.py
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/README_MAIN.template.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/README_HELPER.template.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/pyproject.template.toml
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/LICENSE.template
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/conftest.template.py
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/templates/CHANGELOG.template.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/readmes/section_testing_validation_raisers.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/readmes/section_testing_tools.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/readmes/README_GUIDE_TESTS.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/readmes/README_GUIDE_PROJECT.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/chats/26-10-23_mistral_ozhraní%20platformy.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/chats/26-10-22_chatgpt_prochazka_mistral.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/chats/26-10-20_mistral_prijemne_setkani.md
file:/G:/!!!PYTHON/simplibs/SIMPLIPS_GUIDE/chats/26-10-19_chatgpt_simplibs_guide_prvotni_uvaha.md

Takže zatím si to jen takto vše načti - a tedy uděláme si jen takovou datovou přípravu, kdy v příštím dotaze ti nahraji pár readmes a to s ším zítra začneme bude právě manuál na vytváření readmes  - tedy rozšíříme a dotáhneme to co máme a úkolem bude mít natolik kopletní a tak dobbře zpreacované podklady že ti je jen předám a k tomu kod třeba nové knihovny a ty mi vytvoříš readme tak jak mají být - a tedy další věc co pak s tím budeme dělat, že podle toho budeme doupravoat i readme stávajících klnihoven, tak aby byli jednotné a vpodobném stylu - přeci jenom knihoven už máme celkem dosta a tedy za tu dobu se mi i malinko měnil styla pohled na věc, i když většina tedy je tak jak mám, ale právě i ty detalik jsou důleižité a tedy až budeme mít jasně definované jak co cheme a co a jak bude už pak snadné tato pravidla aplikovat jak na existující readme tak i na ty nové které budeme v budoucnu vytvářet :-)

a ted yzatím načti toto a v příštím dotaze ti pošlu ještě pár náhodných readme tak aby jsme zítra mohli začít s plně obnoveným kreditem a při tom jsi měl už tyto všechny podklady k dispozici a přečtené :-)

# Claude:

Ahoj! :-) Rozumím plánu: dnes jen datová příprava, zítra začneme s manuálem na psaní README a pak sjednotíme existující knihovny.

Co mám v kontextu přímo (text vidím), a co zatím ne:

**Načteno a přečteno:**
- `tests.template.yml` (CI workflow)
- `konvence kodu.md` (konvence kódu)
- `check_docs.py` (kontrola odkazů, chybových jmen a veřejných jmen)
- `README_MAIN.template.md` a `README_HELPER.template.md`
- `pyproject.template.toml`, `conftest.template.py`, `CHANGELOG.template.md`
- `section_testing_validation_raisers.md` a `section_testing_tools.md`
- `README_GUIDE_PROJECT.md`

**Nahrané, ale zatím neotevřené** (nejsou vložené do kontextu, musel bych je číst z disku): obě zipy (`templates.zip`, `SIMPLIPS_GUIDE.zip`), `LICENSE.template`, `README_GUIDE_TESTS.md` a čtyři chatové záznamy (`26-10-19` až `26-10-23`). Pokud chceš, abych je měl "přečtené" předem, napiš a projdu je hned. Zejména chaty a `README_GUIDE_TESTS.md` mi pravděpodobně dají kontext k tomu, proč jsou některá rozhodnutí taková, jaká jsou.

**Co jsem si zatím všiml** (jen poznámky pro zítřek, nic neopravuju):

1. **Cesty v šablonách README** míří na `../../LIBS/02-03__STYLE/simplibs-style/README.md#...`. To je lokální cesta z tvého disku, ne obecný placeholder. V šabloně by měla být něco jako `../README.md#<anchor>` a manuál by měl říct, jak to vyřešit (na PyPI nefungují relativní odkazy, proto absolutní GitHub URL).
2. **Rozpor v názvech souborů:** guide říká `templates/tests.template.yml`, ale u odkazů je jednou `../templates/...` a jednou `templates/...`. Také `check_docs.py` se v guide jmenuje `templates/check_docs.py`, ale ty ho máš v `tools/`.
3. **Neexistující odkazy:** `README_GUIDE.md`, `README_GUIDE_DOCS.md` a `README_GUIDE_CODE.md` jsou v textech zmiňované, ale mezi nahranými soubory nejsou. `README_GUIDE_DOCS.md` je přitom přesně to, co zítra budeme psát (pravidla pro README, včetně "About simplibs" části, která se kopíruje doslova z nejnovější knihovny).
4. **Otevřené otázky** už máš zapsané v guide (CRLF/LF, `.gitignore`, release proces, verze GitHub Actions). Přidal bych je do společného seznamu, ať se neztratí.
5. **Konvence kódu** jsou zatím jen seznam bodů v první osobě ("budu dodržovat"). Pro manuál bude potřeba je převést na pravidla s příklady a důvody, stejně jako u README_GUIDE_PROJECT.

Pošli další README a zítra můžeme začít. Až budeme u manuálu na README, dobrý postup bude: nejdřív z několika existujících README vyčíst, v čem se liší, rozhodnout, co je správně, a teprve pak to zapsat jako pravidlo.

# Dotaz:

Super a tedy pár readmes :-)

1) Z knihovny path:
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/logic/README_PATH_CHECKS.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/logic/README_PATH_ENSURE.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/logic/README_PATH_SCANNERS.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/logic/README_PATH_TRANSFORMERS.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/README_PATH_ACTIONS.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/README_PATH_ANNOTATIONS.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/docs/README_PATH_RULES.md
file:/G:/!!!PYTHON/simplibs/LIBS/02-01__PATH/simplibs-path/README.md

2) Z knihovny style:
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\README.md
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\docs\README_STYLE_SETTINGS.md
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\docs\README_STYLE_PRESETS.md
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\docs\README_STYLE_CONSTANTS.md
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\docs\README_STYLE_COLORS.md
G:\!!!PYTHON\simplibs\LIBS\02-03__STYLE\simplibs-style\docs\README_STYLE_CLASS.md

3) Zip s readme z knihovny validate:
"G:\!!!PYTHON\simplibs\LIBS\01-04__VALIDATE\simplibs-validate\simplibs-validate.zip"

4) Zip s knihovny rules:
"G:\!!!PYTHON\simplibs\LIBS\01-03__RULES\simplibs-rules\simplibs-rules_readmes.zip"

5) Zip s readmes z knihovny actions:
"G:\!!!PYTHON\simplibs\LIBS\01-06__ACTION\simplibs-actions\simplibs-actions.zip"

A tedy to je pro myslím dostatek dat na to aby se nám pak nad nimi dobře pracovalo - s tím že nahrané readme nejsou vždy ve správné konečné podobě o kterou budeme zítra ve vytvoření návodu pro jejich vytváření vytvářelt, ale poskytují spíše podklady kam nakukovat a také už se v nich i rýsují odlišné okruky a specifikace podle toho co popisují a tdy to bude jednaz věcí kterou se zítra budeme snažit rozvinou a všechny tyto drobné odlišnosti nějako popsat tak aby návod byl připravený pro všechny situace kodů které mohou popisovat - a tedy klidně si zatím můžeš udělat nějakou vlastní předběžnou analízu, ale hlavní je tedy jen to aby jsi si to pročetl a mohli jsme pak na tom všem zítra stavět - takže si i otevři ty zipi, a vše si předpřiprav, tak aby nyní jsme na to zpotřebovali tolik kreditu co si to jen vezme a zítra až s enám obnováí tak toto bys nemusel podstupovat a tedy o to více nám pak zbude kreditu na samotnou práci :-)

# Claude:

Jdu na to. Nejdřív se podívám, co všechno leží na disku, a rozbalím zipy.

Kopie v zipu jsou shodné s volnými soubory. Teď chaty, protože tam budou důvody rozhodnutí.

Zatím jsem prošel zipy a všechny čtyři chaty (tři jsou hlavně o Mistralu, užitečné je z nich rozhodnutí o struktuře guide). Teď čtu `README_GUIDE_TESTS.md` a obě hlavní README.

Pracuju dál: dočítám zbylé typy pomocných README (třída, rodina pravidel, kontejnery, dekorátory). Potom sepíšu souhrn do souboru, který si zítra můžeš přiložit.

Mám přečteno a zkontrolováno. Sepíšu souhrn do souboru (zítra ho přiložíš a nebudeš muset nic opakovat) a uložím i skript na kontrolu odkazů, který jsem na to použil.

Všechno z dneška jsem prošel: oba zipy, čtyři chaty, `README_GUIDE_TESTS.md`, `LICENSE.template` i README z path, style, validate, rules a actions. Zítra to ale nebudu mít přečtené předem. Nový chat o dnešku nic neví, takže se přenese jen to, co přiložíš (v mé první odpovědi to vyznělo jinak, tak to tady opravuju). Proto jsem všechno sepsal do `SIMPLIBS_GUIDE_PREP_DIGEST.md`; zítra stačí přiložit ho spolu s vzorovými README a `README_GUIDE_PROJECT.md` a `README_GUIDE_TESTS.md`.

Hlavní zjištění:

- **README jsou různých druhů.** Šablona `README_HELPER` pokrývá jen jeden z nich (balíček funkcí). V praxi jsem našel dvanáct druhů, mezi nimi třídu, rodinu pravidel, akce, konstanty, presety, anotace, nástroje pro testování i starý styl validátorů. Digest má tabulku s vzorem pro každý druh a rozhodnutí, která je potřeba udělat před psaním manuálu. U každého je moje doporučení.
- **Hlavní README se liší víc, než čekáš.** Badge `tests` mají jen style a validate, „Requires Python" jen style a každá knihovna řeší sekce domén jinak. Šablona neodpovídá žádné z nich.
- **`check_docs.py` je v několika místech slepý.** Nevidí podsložky `docs/` (rules, validate a půlka path), přeskakuje všechny absolutní GitHub odkazy a vyžaduje jednotný prefix jmen chyb, který path ani rules nemají.
- **Chyby, které našla mechanická kontrola:**
  - V actions míří dva zpětné odkazy na kotvy, které neexistují (`#-create_action`, `#-to_action`).
  - V hlavním README validate vedou tři odkazy na soubory s jinými názvy, než jsou v zipu. Vypadá to na rozpracované přejmenování.
  - `README_PATH_ACTIONS.md` říká „twelve" akcí, ale je jich třináct.
  - README z validate a `README_STYLE_COLORS.md` (15 z 49) mají konce řádků CRLF, ostatní LF.
- **V guide zbývá dodělat:**
  - Sedm úprav `README_GUIDE_TESTS.md` z prvního chatu není zapracováno.
  - Oprava věty o fixture v `README_GUIDE_PROJECT.md` také ne.
  - Chybí `README_GUIDE.md`, `README_GUIDE_DOCS.md` a `README_GUIDE_CODE.md`, na které se odkazuje.

Rules, actions a validate jsem prošel hlavně strukturou (nadpisy, záhlaví, zápatí, odkazy) a celé jsem četl jen několik souborů; přesný seznam je v digestu. Podle jejich nadpisů a odkazů by měly být v pořádku, ale jejich obsah jsem neověřoval.

K tomu je `check_links.py`: rekurzivně prochází `docs/` a kontroluje i absolutní GitHub odkazy, takže může být základem pro rozšíření `check_docs.py`. Spouští se z kořene repozitáře: `python check_links.py --slug path`.

Soubory:
- SIMPLIBS_GUIDE_PREP_DIGEST.md
- check_links.py

# Dotaz:

Ahojky :-)

Tak pro mě je tu další den, a můžeme se tedy pustit do toho co jsme su tu předpřipravili :-)

S tím že tedy od rána jsem tu dělal jiné věci takže už jem trochu unavený - ale uvidíme, třeba to nebude vadit.

A tedy co by měl být výsledek - potřebujeme dosáhnout takové ucelené sady souborů, kde jeden bude popisovat jak se vytváří readme a jaké jsou druhy readmes všechy základní pravidla k nim.

Další pak budou spoužit jako šablona - a poslední dávka pak budou reaálné příklady - takže budeme mít do deseti souborů, které ale budou obsahivat všechny informace které jsou potřeba :-)

A tedy nejprve se pokusím sepsat všechno to co vím a co vždy říkám:

Hlavní readme:
Obsahuje seznámení s knihovnou a všechny prvotní informace tak aby člověk mohl začít knhihovnu používat.
Všechny jeho odkazy jsou internetové protože kromě umístění na github eje umístěn i na pypi. takže i odkazy na pomocné readme musí být plná internetová adtresa.
Část O simpibs až do konce se jen překopírovává - etdy má být vždy stejná.

Pomocné readme:
1) readme pro třídy a balíčky s funkcemi - mají přibližně stejnou strukturu v tom že obsahují popis toho co vysvětlují, obsah odkazující na jednotlivé karty  pro jednotlivé metody a nebo funkce.
A karty které se zase skládají z stručného popisu, popisu fvstupních a výstupních parametrů delšího popisu (jeli třeba), ukázky použití a nahlédnutí pod pokličku - tedy ukázka kodu, což považuji za velmi důležitou část, k doplnění předešlých informací - a ted ytyto radme jsou pro uživatele které zajímají bližší informace takže mohou býát takto více objemné.
2) readme pro dekorátory a tools prvky - toto je trochu novinka kterou bych chtěl zavést - tedy dříve jsem takovéto prvky spojoval do jednoho readme které bylo v podobném stylu jako v prvním bodě a tedy namísto karet s funkcemi nebo metodami popisovalo dané prvky, třeba dekorátory a nebo tool - s tím že to co bych chtěl udělat nově, je vytvořit nějaké jednoduší kratší readme keré by se věnovalo jen tomu jednomu prvku - přibude sice více souborů, ale zase jedná so o vnější nástroje které uživatel asi nechce studovat dohromady a bude pro něj lepší vše si prohlédnout samostatně - a ted ytak trochu šedá zona jsou tools které mohou mýt podsložky které možná se pak dají udělat podobně jako v bodě 1 - a tedy tento druhý bod není fuixní ale je to spíše možnost tam kde je to výhodné aby se prioritně aplikoval takto odděleně a tedy každý takovýto zásadní prvek dostal vlastní readme.
Ale tady je důležitá ta věc, že to není pravidlo ale preferovaná možnost která závisí na situacei, a ted ypokud pro danou situaci bude lepší použít variantu 1 tak je to také zcela v pořádku.
3) Readme definičních prvků - tedy prvků, které by  v normálním kodě byli všechny zapsané v jednom souboru protože se jedná o jednořádkové definice  - a ať už jde o nějaké jendoduché presety a nebo konstant - a ted yzde je readmetakovou kombinací 1 přístupu s tím že nepotřebuje vstupní a výstupní parametr a tedy celková karta pro prvek je jednoduší, případně se nahrazuje velkou tabulkou, pokud není co vysvětlovat, ale jinak zůstává obsah a karttové dělení a je karta je jednoduší.

A ted yk samotnému guidu zde bych chtěl aby nebyl psán en stylem "takto to má být", ale aby se i vždy vysvětlilo proč to tak má být jaký je za tím důvod, tedy trochu to bude i vhled do toho jak přemýšlím :-)

S tím že stále moc nevím jak to správně uchopit - to co jsem ti předal byl spíše tkový spontální výstup na data která jsem ti kdysi předal a ted ykdžy jsem pak ty guide chtěl použít tak tě i malinko mátly protože jsi nevěděl zda má upřednotit příklady již hotových readme a řídit se pjimi a nebo posoliuouchat gide, který byl z tohoto pohledu takový jednoduší a neměl postihnuté všechno.

A ted ypostupně se budem věnovat všech oblastní - tedy dokumentac - testy - kod - a věci kolem.

Ale ted yzačínáme s dokumentací protože ta je celkem už vykristalizovaná a tedy jen je to vše potřeba nějak dotáhnout aby to mělo formu na základě které budeš pak moci bez dalšího vysvětlování psát readme pro nové knihovny v jednotném stylu.

A ted yzatím to můžeme pojmout jako takový brainstormink toho jak to celé uchitit a tedy abych si nějak v hlavě více vyjasnil co vlastně chci a jekým směrem se vydat - a ted ypoprosím nejprve o nějakou reakci - jak na tebe působí toto co jsem zde napsal - a ted yco vše by sse ti hodilo ještě vědět a co vše za materíly by se ti hodilo poskytnout tak abyhom se mohli pustit do této první části :-)

# Claude:

Ahoj :-) Nevadí, že jsi unavený, dnes stačí brainstorming a nic nemusíš sepisovat hotové.

**Jak na mě působí tvoje tři druhy**

Jsou čistší než moje dvanáctirozdělení z včerejška. Většina mého katalogu se do nich vejde:

- **Druh 1** (třída nebo balíček funkcí, karty s Under the hood) pokrývá moje druhy 1–3.
- **Druh 3** (definiční prvky, jednodušší karta nebo velká tabulka) pokrývá konstanty, presety i anotace.
- **Rodiny tenkých tříd** (rules v path, akce) jsou podle mě také varianta druhu 3: karta bez Returns a Raises, někdy jen `describe()` a jeden příklad. Potvrď mi, že to takhle vidíš.
- **Druh 2** (jeden prvek, jedno krátké README) sedí překvapivě dobře na testovací nástroje (`assert_action`, `assert_rule_contract`). Jsou to přesně samostatné vnější nástroje, které uživatel studuje jednotlivě. Stejně tak by šly staré `validate_*`, které dnes mají vlastní soubory, jen v zastaralé podobě.

Líbí se mi, že druh 2 děláš jako preferenci, ne pravidlo. Guide pak musí dát kritérium, podle kterého se rozhoduje: například „vlastní README, pokud ho uživatel čte samostatně a prvek má víc než pár vět", jinak karta v druhu 1. Bez kritéria bych tě na hranici zbytečně rušil otázkami.

**Tvůj problém, kdy mě guide a příklady mátly**

Vidím to jako chybějící pořadí autority. Pomohlo by:

- Na začátku guide napsat větu: při rozporu vyhrává guide, příklad je jen ukázka. Pokud příklad nesedí, ohlásím rozpor a neřídím se jím.
- Každé pravidlo má důvod, malý „zlatý" úryvek a odkaz na hotový příklad. Důvody mi umožní rozhodnout i případ, který pravidlo nepokrývá.
- Příklady v sadě budou jen ty, které guide splňují, ideálně po úpravě. Stávající README mají zjištěné nesrovnalosti (třináct vs. „twelve", dvojité `---`), takže je nesmíme vložit tak, jak jsou. Každý příklad dostane značku „golden" nebo „stará podoba".

Tvoje desítka souborů tedy dává smysl: guide, tři až čtyři šablony (hlavní README, třída/balíček, jeden prvek, definice), zbytek příklady.

**Co bych potřeboval**

1. **Zdrojový kód alespoň jedné knihovny**, nejlépe style (README už máme). README se píše z kódu a v guide chybí část „z čeho co vzít": docstring, `_DESIGN_NOTES`, `raise_*` a podobně. Navíc se tím dá guide ověřit: napíšu README jen z guide, šablon a kódu a porovnáme s tvým skutečným. Rozdíly ukážou, co guide ještě neříká.
2. **Tvé „zlaté" vzory**: které README považuješ pro každý druh za nejpovedenější. Já bych tipoval path_ENSURE a CHECKS pro druh 1, style PRESETS a CONSTANTS pro druh 3 a pro druh 2 zatím nic, protože tam ještě vzor není.
3. **Pár rozhodnutí z včerejšího digestu**, ale ne všechna dnes. Chci se zeptat jen na to, co se mi při psaní objeví. Nejdřív se ale hodí: struktura hlavního README, kde zrcadlit `docs/`, jak pojmenovat soubory a jaké sekce navíc povolit (Platform Notes a podobně).
4. **Jedna věc k hlavnímu README**: jak odkazuje na druh 2? Tabulka se sloupcem Docs, kterou má validate, se mi zdá vhodná, ale je to tvoje rozhodnutí.

Rozhodnutí o zbytku můžeme nechat na postupné psaní, ať se dnes neunavíš zbytečně.

# Dotaz:

Super a tedy ak to čtu a i vzhleem k mojí únavě rozdělíme si celý úkol ještě na menší dílky - a ted ynejprve se budeme věnovat popisu pro hlavní readme, kde tedy si můžeme i vyzkoušet vše co budeme pak dělat i pro ty ostatní - ted ypopis jak by se měl skládat, šablona struktura, a příklady.

S tím že možná popis a šablona struktury mohou být v jendou soubory, kdyby popsi úsce souvisel s šablonou a enebyl dlouhý - ale také může být oddělen a pak všechny popisy všech druhů readme by ybli v jednom souboru - a ted yobojí má své + a - a tedy zuvisíme nejprve podle toho co budeme mít za dat ajak to nakonec seskládáme.

A ted yzde ti předám většinu hlavních readme kteér máme - s tím že poslední 3 měcíce nemám ani chvilku navíc, jednu jednu knihovnu za druhou a tedy nemám čas se nad tím vším pořádně pozastavit a bádat - to až právě teď když už mám velkou část hotovou a chybí zbytky se dostávám k této části a tedy těžko definovat ten ideální vzor - naopak je to spíše tak že dokonalý vzor bychom měli vymyslelt na zákadě podkladů které ti předám, a neřídit se ted yjen tím co máme a jak to je, ale i zamyslelt se nad tím která ta podoba je více dobrá a co převzít i do budoucna a co naopak ne :-)

A ted ypředám ti zde zip se všemi hlavními readme knihoven které už máme a ty si to celé tedy nějak prostuduj a udělej mi tento posudek a rozbor stavu a zhodnoť to i s tím o máme už předpřipravené jako guid a ted yna této malé částo si najdeme i styl s kterým pak budeme zpracovávat i další prvky guidu :-)

# Claude:

Čtu dál: nový vzor (`text`) mám za sebou, teď procházím odlišné a starší README (sentinels, object, types, patterns, exception, extractor), abych viděl, kde se od něj liší.

Mám prostudováno všech 21 README. Ještě ověřím dvě podezření (relativní odkazy v `object` a jeho blok „About simplibs"), než napíšu posudek.

Prošel jsem všech 21 README. Podrobně jsem četl `text` (nejnovější) a úvody a speciální sekce u `cli`, `extractor`, `sentinels`, `object`, `patterns` a `exception`. U ostatních jsem udělal mechanický rozbor: sekce, tabulky, odkazy, badge a blok „About simplibs". Nad rámec zadání jsem ověřil, že žádný vnitřní odkaz není mrtvý, slugy v odkazech a badge sedí a ve všech souborech jsou odkazy na pomocná README absolutní.

## Zjištění

**Máte tři generace README, a ta nejnovější je velmi ustálená.**

| Generace | Soubory | Znaky |
|---|---|---|
| Starší | 01-01 až 01-11 | tři badge (PATTERNS žádný), na konci `[▲ Back to Top]`, tři úrovně Quick Startu nebo žádné, „Requires Python" jen u `regex` a `markdown` |
| Přechodná | 02-01 `path`, 02-02 `file` | čtyři úrovně, bez Back to Top. `path` nemá tests badge, `file` ho má. Ani jedno nemá větu „Requires Python" |
| Zralá | 02-03 `style` až 03-02 `extractor-python` (9 souborů) | čtyři badge, „Requires Python 3.11+" s výčtem závislostí, čtyři úrovně Quick Startu, bez Back to Top |

Zralá podoba tedy existuje a je shodná v kostře: H1 s emoji, čtyři badge, tučná jednovětá slib, odstavec, příklad kódu, poznámka o sesterské knihovně, Core Philosophy, Installation, Quick Start, Architecture, domény, Exceptions, Related libraries, About simplibs. Její vzor je podle mě `text` a výše.

**Starší README mají nejvíc děr.**
- `object` nemá Installation, Quick Start ani Related.
- `patterns` nemá badge, Quick Start, Exceptions ani Related a začíná sekcí před Philosophy.
- `sentinels` nemá Quick Start, Exceptions ani Related.
- `regex` nemá Exceptions ani Related, `types` Exceptions.
- `exception` má H1 bez mezery (`# 🎯\`simplibs-exception\``) a Installation s migrační poznámkou, což je nejspíš oprávněné.
- `object` má jako jediné starší znění bloku „About simplibs". Ve 20 z 21 souborů je blok shodný, 17 bajt po bajtu a tři se liší jen zalomením.
- Drobnosti: soubor `03-02_README_EXTRACTOR_PYTHON.md.md`, dvakrát číslo 03-01 a chybějící závěrečný newline u většiny starších.

**Co se ve zralých README liší, a je to opravdové rozhodnutí.**
1. **Domény v hlavním README: jedna vrstva, nebo dvě.** `path`, `file`, `text` a `serialize` mají u domény nadpis, tabulku a odkaz. `cli` a `logger` mají nejdřív vyprávěcí sekci (prózu s příkladem) a pak „Quick Reference" s tabulkami, takže odkaz na pomocné README je tam dvakrát. Šablona kopíruje druhou variantu.
2. **Tabulka výjimek má pět podob.** Nejčastější je `Error name | Class | Wraps | Raised when` (čtyři knihovny), jinde `Card` místo `Class`, bez sloupce Class, nebo `Exception | Raised when`.
3. **Volitelné sekce nemají katalog:** Platform Notes (`path`, `file`), Terminal Notes (`style`), „Pipes, CI and Ctrl+C" (`cli`), Design Status (`patterns`), A Note on Scope (`randomize`), „About the library, from the author's point of view" (tři knihovny). Rodina `extractor` přidává „The six phases" a sekci Documentation. Ta je tabulka `Reference | What it describes` s odkazy na všechna pomocná README, což u knihoven s mnoha dokumenty dává smysl.
4. **Pluginová README** (`extractor-javascript`, `-python`) mají stejnou kostru jako hlavní knihovna plus sekci o místě setkání s ní.

## Posudek stávajícího guide

Šablona `README_MAIN` odpovídá `cli`/`logger`, tedy dvouvrstvé variantě. Nezná sekci Documentation, nemá katalog volitelných sekcí a neříká, že Quick Start má čtyři úrovně a co která obsahuje. Zdroj „About simplibs" je správně řešen jako doslovné kopírování, ale „z nejnovější knihovny" je pravidlo, které se dá nahradit jedním kanonickým zněním v guide.

## Navrhovaný styl psaní guide

Aby mě příklady a pravidla nemátly, každá část by měla mít tutéž podobu:

1. **Pravidlo** (jedna věta).
2. **Proč** (tvůj důvod, jak sis přál).
3. **Zlatý vzor**: krátký úryvek z README, které pravidlo splňuje.
4. **Špatně a proč**, jen pokud je chyba častá.
5. **Kontrolní seznam** na konci každého druhu README.

Na úplný začátek guide bych dal větu: „Při rozporu mezi příkladem a pravidlem platí pravidlo; příklad je ilustrace. Příklady označené *stará podoba* se nenapodobují." Tím zmizí dilema, které jsi popsal.

Doporučuju rozdělení: **popisy všech druhů README v jednom souboru** (společná anatomie karty se opakuje ve třech druzích) a **šablony zvlášť** jako čistě vyplňovací kostry. Popis hlavního README bude dlouhý (kvůli výčtu volitelných sekcí a rozhodnutím), takže ho s šablonou slučovat nechci.

## Rozhodnutí před psaním

U každého je moje doporučení. Pokud neřekneš nic, použiju ho:

1. **Domény v hlavním README:** dvouvrstvě, nebo jednovrstvě? Doporučuju jednu vrstvu (nadpis + krátký úvod + tabulka + jeden odkaz) jako výchozí. Dvouvrstvou jen tam, kde doména potřebuje vlastní příběh a příklad (`cli`, `logger`).
2. **Tabulka výjimek:** jednotná `Error name | Class | Wraps | Raised when`; knihovny s vlastními třídami výjimek mají jinou, popsanou zvlášť.
3. **Sekce Documentation:** povinná při více než ~6 pomocných README, jinak se nepíše.
4. **Katalog volitelných sekcí:** sepíšu je s kritériem, kdy se hodí (Platform/Terminal Notes, provozní poznámky, Design Status, pohled autora).
5. **Quick Start:** čtyři úrovně jako norma (funkce → varianty → další vrstva, např. actions/rules → bezpečnostní/pokročilé). U knihoven, které se do čtyř nevejdou, povolit méně a vysvětlit.
6. **Staré README jako příklady:** jako vzor je nepoužijeme. Vzor budou zralá, ideálně po úpravě podle guide.

Příště tedy napíšu návrh části o hlavním README (popis + šablonu) a ověříme ho na `text`: kdyby šablona dala jiné README než skutečné, vidíme to hned.

# Dotaz:

Super a tedy připrav mi prosím zip souborů čistě pro tuto část - hlavní readme - řekněmě že v guidu budu mít složku readmes a uvnitř ní podlsožku hlavní readmes které se bude obsahovat všechn y tyto soubory.

A tedy souhlas se všemi návrh které jsi na konci minulého dotazu uvedl - s tím že jen aby to nezapadlo  - nově do readme dávám i odznáček pro testy:

```
[![PyPI](https://img.shields.io/pypi/v/simplibs-extractor-python)](https://pypi.org/project/simplibs-extractor-python/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-extractor-python/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-extractor-python/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-extractor-python/actions)
```

A tedy to je něco co budu postupně rozdistribuovávat i do dalších lknihoven - takže tyto 4 odznáčky jsou momentálně pevný standard, který sice zatm neni všude ale postupně bude ve všech hlavních readme všech knihoven.

A ted ypoprosím tě o nějaký výstup protuto část a já si to vše porhlédnu a napíšu ti jak to na mě působí co je dobré a co by mohlo být případně jinak - a tím si to vše osaháme a ostatní by pak mělo jít o to ví e snáze :-)

# Claude:

Nejdřív si ještě ověřím tři detaily pluginového README (`extractor-python`), abych je v guide popsal přesně.

Mám podklady na všechno, co do guide patří. Nejdřív vytvořím kanonický blok „About simplibs" a ověřím, že jsou pravidla, která zapíšu, ověřitelná na skutečných README.

Guide, šablona a vzory jsou hotové. Teď vygeneruju audit všech 21 README proti guide (zároveň to ověří, že pravidla sedí na čtyři vzorové příklady) a sbalím zip.

# Dotaz:

Super a díky moc :-)
a tedy povedlo se nám úspěšně v tom to bádání vyčerpat free kredit, který už je tedy zase obnovený, a tedy poprosím zda by jsi mohl navázat tam jkde jsi přestal a pokračovat dál :-)

# Claude:

Navazuju: čtyři příklady prošly všemi pravidly, takže teď vygeneruju audit všech 21 README, sbalím zip a pošlu ti ho.

Zip `main_readmes.zip` je hotový a rozbalí se do `readmes/main_readmes/`. Guide jsem přiložil i zvlášť, aby se ti lépe četl.

V zipu je sedm souborů:
- `README_GUIDE_MAIN_README.md` – popis a pravidla.
- `README_MAIN.template.md` – šablona.
- `ABOUT_SIMPLIBS.md` – blok „About simplibs", který se vkládá beze změny. Je to jediný zdroj; v 20 z 21 README je shodný.
- `examples/` – čtyři skutečná README: `text` jako hlavní vzor, `cli` pro dvouvrstvé domény, `style` pro knihovnu postavenou na jedné třídě a `extractor-python` pro doplněk.
- `AUDIT_MAIN_READMES.md` – skript porovnal všech 21 README s guide.

Guide drží čtyři odznáčky (PyPI, Python, Licence, tests) jako pevný standard s přesným zněním. Další části jsou podle toho, co jsi odsouhlasil: nejdřív vyhrává guide, potom příklady, u každého pravidla je důvod a kontrolní seznam je na konci.

Audit ukázal, že pravidla odpovídají reálné praxi: osm nejnovějších README (od `style` po `extractor-python`) splňuje všechna mechanická pravidla, stejně jako čtyři příklady. `file` a `path` mají každé jen jednu až dvě chyby. Nejstarších jedenáct (`sentinels` až `markdown`) nemá čtvrtý odznáček a má starý `[▲ Back to Top]`; `object` nemá ani Installation a Quick Start.

Na tři věci si dej pozor:
- **Doplněk, ne jen oprava:** pravidlo o sekci Documentation jsem zpřesnil. Původně jsem ji navrhoval „při více než šesti pomocných README", ale `text` jich má deset a každé je odkazované z vlastní sekce domény, takže by index jen opakoval stránku. Nově: Documentation je potřeba tehdy, když hlavní README nemá pro pomocná README přirozené místo (rodina `extractor`).
- **Oprava počtu:** včera jsem psal o devíti zralých README, správně je osm.
- **Dvě věci jsem do guide dopsal sám a můžeš je změnit:** hlavní README nekončí `[▲ Back to Top]` (nová README ho nemají) a konce řádků jsou LF.

Dvě emoji se opakují v různých knihovnách: ⚖️ u `sentinels` i `validate` a 🧬 u `object` i `regex`. Rozhodnutí o tom je v otevřených otázkách, kde je i omezení délky README.

Když si to projdeš, napiš, co se ti líbí a co ne. Pak podle toho upravíme popis a šablonu a půjdeme na pomocná README.

# Dotaz:

Super a díky moc :-)
A tedy je to popravdě lepší než jsem si představoval, takže v tomto stylu můžeme pokračovat dál.

A jen si tu chci takto zaznamenat ještě dvě myšlenky, které mě dneska napadli:

1) Ve skutečnosti budeme mít jen 3 druhy readme - hlavní, které tedy už máme zpracované - dále pak jednoduché pomocné, tedy něco co popisuje jen jednen kod, jako napčříklad jak jsi poukázal na readme pro asserts logiky a nebo do budoucna pak takto můžeme psát třeba dekorátory a některé nástroje, když to budou pro to také vhodní kandidáti - tedy tento druh pomocného readme je pro popis jedné logiky kterou dává smysl - ať už z její podstaty, a nebo jže je jediiná, a nebo že se to tak více hodí - popsat takto v samostatném readme. Pod to by se pak dalo zahrnout třeba i definice jednoduchých presetů nebo konsnt, u kterých nemá cenu vytváře obsahové readme . 
A tedy třetí readme pak bude to naše klasické s obsahem a kartymi - a ted yu něj pak jen uvedeme že stejná kostra je použitelná jak pro balíčky s funkcemi tak pro třídu a jej  metody, ale třeba i v zjednodušené formě pro obsáhlejší presety nebo konstanty, či jiné prvky u kterých nemá cenu uvádět vstupní a výstupní argumenty a ukázky použití a tedy rozdíl by pak byl jen v tom že daná karta která bude v takovém readmi reprezentovat jeden prvek, bude jednoduší a tedy nebude obsahovat všechny prvky.
A tedy těmito třemy bychom pokryli všechny scénáře z kterých by se pak vybíralo podle nadné sitauace.

2) A druhá myšlenka je směrovaná až na konec po tom co budeme mít tyto guide pro readme, tak mě napadlo že bychom jim mohli vytvořit i testovací nástroje, kde jeden by ybl podobný tomu co už máme a kontrolval by uvedené příklady zda dávají smysl, a druhý by pak kontroloval všechny odkazy zda jsou funkční - a tedy napadlo mě že by pak v rámci vytváření testů se mohli dělat i testy na readme  - tedy  vtakovéto nějaké omezené podobě a mít tak kontrolu že v nich alespoň po této stránce vše sedí - a tedy nevím nakolik je to proveditelné a s jakými omezeními - ale napadlo mě to tak to sem takto píšu abychom si pak o tom mohli ještě popovídat a ten nápad zhodnotit, zda stojí za provedení a nebo ne.

Zde se hodí asi i doplnit to že mám vymyšlené že toto vše co tvoříme budežít v anorch knihovně - tedy zákadní knihovně simpibs, které hlavní readme bude popisovat a odkazovat na všechny vnitřní knihovny - a tedy kromě toho pak zde budou jako nástroje jednak tento guid který budeme používat pro psaní nových knihoven i ve chvíli kdy budeme pozvedat knihovny na hodnotu 1.0.0 a etdy v tu chvíli budeme kontrolovat zda všechno je tak jak má a odpovídá tomu co si tady stanovíme tak aby celý systém působil konzistentě a jednotně - a tedy to mě pak i dovedlo k tomu  že třeba pro readme by zde mohli žít i ty estovací nástoroje - dále třeba by zde mohl žít skript který používáme pro rozložení předávaného kodu a dlaší všeci které jsou společné ostatním knihovná - tedy vše to co je potřeba pro vytvoření knihovny by žilo zde.

A tedy to jen takto na okraj, ať to nezapadne - a tedy v příští odpovědi bych po tobě chtěl malou odbočku, a poprosil bych tě jestli bys mi mohl vytvoři tři handout soubory , kde by jsi popsal všecno to co víš k tomu na čem aktuálně pracujeme - ted y  že pracujem na guid pro simplibs mikroknihovní systém a posal tam jak simplibs tak i to k čemu guide má složit a to vše co jsme si tu o něm řekli - a tedy to pak si tu schovám pro nová vlákna - a tedy tři budou protože každý bude pro jiné vláknu a tedy jeden bude pro vlákno kde budeme řešit testy, další bude pro vlákno kde budeme řešit guide pro kody, a třetí bude pro vlákno které půjde až na konec a zde budeme řešit strukturu knihvny všechny soubor které každá kniihovny má mít, pyproject a changelog a vše ostatní + seznámení s nástrojema jako je třeba ten skript a další případné typy k práci - to bude tedy taková závěrečná část pro všechno co nespadá pod tyto tři předchzí části, tedy: readmes - testy - kod

A tedy předej si i styl který jsme nakousli outo první částí - protože s výsledkem jsem spokojený a rád bych v této kvalitě pokračoval i v dalších vláknech.

A tedy udělal bych to nyní, tak abych už to měl a nemuseli jsem s e k tomu pak vracet a pak tedy budeme pokračovat s readmes.
A tedy napiš mi ke každému handout okruhy souborů které je dobré k němu doposlat - ted ynemusíš vyjemnovávat soubor p osouboru ale tak nějak všeobecně - toto tedy není tak nutné ale proš si to nepřipravit i takto - bůch ví kdy se k tomu dostanemaetak je dobbré když budu mít pak k ruce i tyto poznámky :-)

A tedy kdyby jsi se k tomu na něco chtěl ještě zeptat, tak se klidně zeptej, ale zase nejde nyní o nic finálního - jen budeme dělat handouty kterými pak budu začínat ty další vlákna a které ti (a tedy i mě) mají pomoci co nejrychlejsi se naladit na problém a porkačovat ve stejném duchu i s těmito dalšími prvky :-)

# Claude:

Přijímám obě poznámky a zapíšu je do handoutů. Než začnu psát, znovu si načtu `README_GUIDE_TESTS.md`, první chat s oněmi sedmi úpravami a blok „About simplibs", protože z dřívějších čtení mi v kontextu zůstaly jen shrnutí a handout nechci psát z paměti.

Mám vše potřebné. Napíšu tři samostatné handouty (každý bude fungovat sám, bez ostatních) a společný základ v nich bude záměrně opakovaný.

Handouty jsou sestavené a zkontrolované, teď je ti předám.

Tři handouty jsou hotové: `HANDOUT_1_TESTY.md`, `HANDOUT_2_KOD.md` a `HANDOUT_3_PROJEKT_A_NASTROJE.md`. Každý funguje samostatně, takže jej vložíš jako první zprávu nového vlákna.

**Společný základ** je v oddílech 0–4 a je ve všech třech stejný:
- co je simplibs, jeho knihovny a pět bodů filozofie;
- k čemu je guide a proč bude žít v kotevní knihovně `simplibs` (psaní nových knihoven a kontrola před 1.0.0);
- tabulka stavu celého guide;
- tři druhy README, tak jak jsi je dnes popsal (hlavní, jednoduché pomocné pro jednu logiku, pomocné s obsahem a kartami včetně zjednodušených);
- popis stylu spolupráce a výstupu z této části. Zachytil jsem posudek před psaním, pravidla s důvody, zlaté příklady s uvedenými odchylkami, mechanické kontroly, audit, balení do zipu a jasné označení toho, co jsem četl celé a co jen strukturálně. Vše pro to, abychom v dalších vláknech pokračovali ve stejné kvalitě.

**Obsah od oddílu 5** je pro každé vlákno jiný:
- **Testy:** obsah stávajícího guide, mapa testovacích nástrojů, sedm nezapracovaných úprav, otevřená rozhodnutí (soubor na raiser, nebo hromadný test na složku) a tvůj nápad s testy README. K němu jsem připsal předběžné poznámky o proveditelnosti: kontrola odkazů už funguje, kontrola příkladů jde jen v omezené podobě a nejlevnější je kontrola počtů proti kódu.
- **Kód:** `konvence kodu.md` přepsané do přehledu a moje extrakce principů z README (označená 🟡, bez tvého potvrzení). Je tam i osnova druhů kódu a nápad na skript `check_code.py`. Zdrojový kód žádné knihovny jsem neviděl, a proto to je v handoutu napsané výslovně.
- **Projekt a nástroje:** obsah `README_GUIDE_PROJECT.md`, nálezy z posledních dní (CRLF, slepá místa `check_docs.py`, výsledek auditu), inventura nástrojů, otevřená rozhodnutí a prázdná místa kolem kotevní knihovny a povýšení na 1.0.0.

Okruhy souborů k přiložení jsou v každém handoutu v oddílu 9 (u kódu), 8 (u projektu) a 9 (u testů). Zkráceně:
- **Testy:** aktuální guide s úpravami, README všech testovacích nástrojů, reprezentativní skutečné testy, `conftest.py` a výsledek jednoho běhu s pokrytím.
- **Kód:** `konvence kodu.md` a 1–3 zdrojové soubory od každého druhu kódu včetně `_DESIGN_NOTES`, `__init__.py` a strom jedné knihovny.
- **Projekt:** všechny šablony, `check_docs.py`, `check_links.py`, tvoje skripty (rozložení kódu atd.) a jedna celá hotová knihovna s `pyproject`, `CHANGELOG` a `.github/`.

Nic z toho nemusíš dnes řešit. Pokud se ti u něčeho nezdá moje formulace (hlavně v oddílu 6 handoutu o kódu), řekni a opravím. Jinak se vrátíme k README.

# Dotaz:

Parádní a díky moc :-)

Vše jsem si uchoval a ted ynavážeme na to v dalších vláknech a nyní se zde zase můžeme vrátit k readmes  - s tím že nyní jsme ve stavu kdy máme hlavní raeadme podchycené a chybí nám pomocné, kde by mě tedy jako první zajímalo tvoje zhodnocen toho nápadu, kde jsem to konstuktoval jako tři druhy readme - jedno hlavní - jedno s obshaem a jedno j´pro jeden prvek - jako jsou třeba ty assert fukce či případně dalš prvky z tool nebo dekorátorů.

A tedy protože je pro mě rádno a teprve začínám, začneme nejprve takovým malým brainstromingem, kdy se pokusíme podívat na to co už máme, a tedy co dál - zkus mi tedy vytvořit nějaký pracovní plán na dnesšní den jak postupovat, co vše bys k tomu ode mě potřeboval  - řípadný návrh dalších kodu jako struktury, jen abycho ěmli nějakou přípravu a mapu podle které dneska se budeme věnovat zbyé části pro readmes guide :-)

# Claude:

Podle mě je nápad správný, jen bych ho trochu přeskládal.

## Zhodnocení: tři druhy README

**Co se mi líbí**
- Tři druhy souborů pokrývají všechno, co jsem dosud viděl: mapu (hlavní), skupinu prvků (s obsahem a kartami) a jeden prvek (samostatné).
- Druh 2 je preference, ne pravidlo. Guide ji ale musí podepřít kritériem, jinak se u každého dekorátoru budu ptát. Návrh tří otázek: čte se ten prvek samostatně? Potřebuje víc než jednu kartu (principy, průběh, konfiguraci)? Přinesl by mu užitek společný soubor s ostatními (společné poznámky, srovnání)? Odpověď ano, ano, ne vede k samostatnému README.

**Co bych upravil**
1. **Karta je základní stavební prvek, ne druh souboru.** Druh 3 je soubor s mnoha kartami, druh 2 je soubor s jednou kartou, která vyrostla v dokument (okolo karty přibyly sekce o principech, průběhu a konfiguraci). Proto by guide měl nejdřív popsat kartu samotnou a potom říct, jak se z karet skládají dva druhy souborů. Tím se vyřeší i „zjednodušená karta" pro presety a konstanty: je to jen další varianta karty.
2. **Karet je víc variant, než se zdá.** V podkladech jsem našel plnou kartu funkce nebo metody, vlastnost nebo konstantu (`Type:`), anotaci (`Definition/Accepts/Rejects`), pravidlo (odlehčená karta s `describe()`), akci (`Wraps / Constructor options / Main input`) a skupinu presetů (tabulka). Guide je musí vyjmenovat, jinak každý nový druh kódu vyrobí další improvizaci.
3. **Název „jednoduché" je zavádějící.** README testovacích nástrojů (`assert_action` a další) jsou ze všech nejdelší. Jednoduché je to v tom, že popisuje jediný prvek, ne v tom, že je krátké. Navrhuju „samostatné" nebo „jednoprvkové".
4. **Druh 2 dnes nemá jednu kostru, ale tři.** Testovací nástroje (principy → průběh → použití → parametry → kontroly → příklad), prózové nástroje a dekorátory (co a proč, bez parametrů) a staré validátory (tabulka parametrů, bez obsahu a bez „pod pokličkou"). Guide musí vybrat jednu. Moje doporučení je kostra „karta + hlubší sekce": úvod, rychlé použití, parametry/návraty/výjimky, volitelné hlubší sekce, příklad, pod pokličkou, chyby, odkaz zpět.
5. **Hranice mezi druhy je v praxi vidět.** Například osm validátorů `validate_*` může být osm souborů, nebo jeden soubor s kartami. Rozhodne kritérium z bodu o třech otázkách; guide má k němu uvést dva vyřešené příklady.

## Pracovní plán na dnešek

| # | Krok | Výstup |
|---|------|--------|
| 1 | **Posudek** pomocných README, která máme: ke každému druh, karta a odchylky | tabulka „co je kde" (bez psaní) |
| 2 | **Anatomie karty a její varianty** (nejdůležitější krok): plná, odlehčená, minimální, řádek tabulky; pravidlo → proč → zlatý úryvek | kapitola o kartě |
| 3 | **Druh 3** (soubor s obsahem a kartami): úvod, poznámky „A note on…", obsah, chyby balíčku, odkaz zpět; kdy je potřeba tabulka místo karet | kapitola + šablona |
| 4 | **Druh 2** (jeden prvek) a kritérium volby | kapitola + šablona |
| 5 | **Společná pravidla:** nadpisy a emoji, odkazy zpět na hlavní README (u podsložek `../../README.md#…`), absolutní × relativní odkazy, „Under the hood" (skutečný kód, ne pseudokód), 💡 poznámky (nejvýše jedna až dvě), tabulka chyb | kapitola |
| 6 | **Audit** stávajících pomocných README vůči guide (stejným způsobem jako u hlavních) | `AUDIT_HELPER_READMES.md` |

Realisticky se dnes dostaneme k bodům 1–4 a sepíšu návrh pro 5; audit by mohl počkat.

**Navržená struktura složky** `readmes/helper_readmes/` (pro tvé pohodlí podobná jako u hlavních):

```
helper_readmes/
├── README_GUIDE_HELPER_READMES.md     ◄── karta, druh 3, druh 2, společná pravidla, kontrolní seznam
├── README_HELPER_CARDS.template.md    ◄── soubor s obsahem a kartami
├── README_HELPER_SINGLE.template.md   ◄── soubor o jednom prvku
├── CARD_VARIANTS.template.md          ◄── úryvky všech variant karet
├── examples/                          ◄── zlaté příklady, každý s uvedenými odchylkami
└── AUDIT_HELPER_READMES.md
```

Jeden guide soubor místo dvou doporučuju proto, že karta je společná oběma druhům. Šablony ale zvlášť, aby se z nich dalo jen kopírovat.

## Co od tebe potřebuju

1. **Tvé zlaté vzory.** Které pomocné README považuješ pro každý druh za nejpovedenější? Odhaduju `README_PATH_ENSURE` pro funkce a `README_STYLE_CLASS` pro třídu, ale u samostatných (druh 2) žádný vzor není. Zajímá mě i to, co ti na stávajících README nesedí.
2. **Nová README z knihoven, které jsem dosud neviděl:** pomocná README z `text` (nejnovější), `serialize` a jedna z `cli` nebo `logger`. Zralý styl hlavních README už se do nich nejspíš propsal. Z `extractor` stačí jedno README a jeho sekce Documentation.
3. **Kandidáti na druh 2:** které dekorátory, nástroje nebo asserty bys chtěl samostatně? Jsou-li čerstvé nebo plánované, stačí je vyjmenovat.
4. **Tvůj názor na tři věci:** přijmout „kartu jako atom" (bod 1 výše), přejmenovat druh 2 a vybrat jednu kostru pro druh 2.

Nic z toho nemusí být hotové. Kdyby ti něco z mého návrhu nesedělo, řekni a upravím plán, než začneme.

# Dotaz:

Super a díky moc :-)

A tedy souhlas s tím co jsi navrhnul - a tedy jen doplním to pravidlo pro samostatné readme je jednoduché - je prvek natolik výrazný a ojedinělý, že umístovat ho do readme s dalšími prvky vlastně ani nejde, nebo je prvek natolik specifický, že i přes to že je zde více podobných prvků, které by mhli být ve společném obsahovém readme, tak dává více smysl vytvořit mu radme samostatné tak aby bylo dosaženo lepší separace  teoretické přenositelnosti. Dále pak samostatné readme mohou mít prvky které mají hodndě okolního textu  dat a ted ysamostatnost to vše leépe zpřehlední.
S tím že vše je dobrovolné a tedy i přes to že je zde nějaká pomyslná hranice dá se překračovat oběma směry :-)
Další drobnost kterou jsem nezmínil, tak třeba tsty jsou tvořené zrcadlově ke kodu struktury, a ted yu readmes se snažím o něco podobného - tedy snažím se vybýrat ty základní domeny a strukturuovt je tak jak je mám uspořádané v kdou, a ted ypro každou základní doménu vytvářet jedno readme - tedy něco jako když by si to člověk představil z pohledu hlavního readme, které popisuje jednotlivé oblasti knihovny a tedx pro každou oblast dělá vlastní readme a případě subreadme, když doména obshuje subdomény :-)

zde je pár příkladů:

například kniovna pat má strukturu kodu:
src/simplibs/path
src/simplibs/path/actions
src/simplibs/path/annotations
src/simplibs/path/logic
src/simplibs/path/logic/checks
src/simplibs/path/logic/ensure
src/simplibs/path/logic/scanners
src/simplibs/path/logic/transformers
src/simplibs/path/logic/__init__.py
src/simplibs/path/rules
src/simplibs/path/tools
src/simplibs/path/__init__.py

A strukturu pomocných readmes:
docs
docs/logic
docs/logic/README_PATH_CHECKS.md
docs/logic/README_PATH_ENSURE.md
docs/logic/README_PATH_SCANNERS.md
docs/logic/README_PATH_TRANSFORMERS.md
docs/README_PATH_ACTIONS.md
docs/README_PATH_ANNOTATIONS.md
docs/README_PATH_RULES.md

Tedy action anotations a rukes jsou v kořeni protože to jsou prvky úzce provázané s kode y předešlých knihoven a pak v logic jsjou kody této knihovny a tedy i v readmes pro tyto vnitřní domény logic jsou readmes těchto prvků také ve složce logic :-)

A podobně je to i v jiných knihovnách:
src/simplibs/text
src/simplibs/text/actions
src/simplibs/text/annotations
src/simplibs/text/logic
src/simplibs/text/logic/_common
src/simplibs/text/logic/case
src/simplibs/text/logic/clean
src/simplibs/text/logic/decorate
src/simplibs/text/logic/keep
src/simplibs/text/logic/recipes
src/simplibs/text/logic/remove
src/simplibs/text/logic/replace
src/simplibs/text/logic/__init__.py
src/simplibs/text/presets
src/simplibs/text/__init__.py

docs
docs/logic
docs/logic/README_TEXT_CASE.md
docs/logic/README_TEXT_CLEAN.md
docs/logic/README_TEXT_DECORATE.md
docs/logic/README_TEXT_KEEP.md
docs/logic/README_TEXT_RECIPES.md
docs/logic/README_TEXT_REMOVE.md
docs/logic/README_TEXT_REPLACE.md
docs/README_TEXT_ACTIONS.md
docs/README_TEXT_ANNOTATIONS.md
docs/README_TEXT_PRESETS.md

A třeba v této není žádná dvojí vrstva domén a tedy vše je v kořeni dosc:
src/simplibs/logger
src/simplibs/logger/annotations
src/simplibs/logger/definitions
src/simplibs/logger/formatting
src/simplibs/logger/handlers
src/simplibs/logger/levels
src/simplibs/logger/lifecycle
src/simplibs/logger/__init__.py

docs
docs/README_LOGGER_ANNOTATIONS.md
docs/README_LOGGER_DEFINITIONS.md
docs/README_LOGGER_FORMATTING.md
docs/README_LOGGER_HANDLERS.md
docs/README_LOGGER_LEVELS.md
docs/README_LOGGER_LIFECYCLE.md
docs/README_LOGGER_SIMPLELOGGER.md


Zde se zase dostáváme k příkladu kdy je zde i samostatných readme, protože tak nějak dávají smysl :
src/simplibs/validate
src/simplibs/validate/decorators
src/simplibs/validate/decorators/log_this
src/simplibs/validate/decorators/validate_call
src/simplibs/validate/decorators/validate_dataclass
src/simplibs/validate/decorators/__init__.py
src/simplibs/validate/testing
src/simplibs/validate/testing/__init__.py
src/simplibs/validate/testing/assert_type_contract.py
src/simplibs/validate/testing/assert_type_validate_call_integration.py
src/simplibs/validate/testing/assert_validate_wrapper.py
src/simplibs/validate/tools
src/simplibs/validate/tools/_validations
src/simplibs/validate/tools/__init__.py
src/simplibs/validate/tools/override_rules.py
src/simplibs/validate/tools/validated_type.py
src/simplibs/validate/validators
src/simplibs/validate/validators/rules
src/simplibs/validate/validators/__init__.py
src/simplibs/validate/validators/validate_bool.py
src/simplibs/validate/validators/validate_container.py
src/simplibs/validate/validators/validate_float.py
src/simplibs/validate/validators/validate_int.py
src/simplibs/validate/validators/validate_mapping.py
src/simplibs/validate/validators/validate_number.py
src/simplibs/validate/validators/validate_str.py
src/simplibs/validate/validators/validate_type.py
src/simplibs/validate/__init__.py

docs
docs/decorators
docs/decorators/README_DECORATORS.md
docs/testing
docs/testing/README_ASSERTS_TYPE_CONTRACT.md
docs/testing/README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md
docs/testing/README_ASSERTS_VALIDATE_WARPER.md
docs/tools
docs/tools/README_TOOLS.md
docs/validators
docs/validators/README_VALIDATE_BOOL.md
docs/validators/README_VALIDATE_CONTAINER.md
docs/validators/README_VALIDATE_FLOAT.md
docs/validators/README_VALIDATE_INT.md
docs/validators/README_VALIDATE_MAPPING.md
docs/validators/README_VALIDATE_NUMBER.md
docs/validators/README_VALIDATE_STRING.md
docs/validators/README_VALIDATE_TYPE.md

S tím že zde do budoucna přemýšlím, právě o tom že bych pro tools a  dekorátory udělal tři readme kde by pakždé popisovalo jen jednen z nich (to je i ten důvod proč dekorátory v této souvislosti často zminuji, právě protože že jsou to jedni moji kandidánti na toto rozdělení :-)
A tedy rovnou ti přikládám pár těch readme pro validační funkce:
file:/G:/!!!PYTHON/simplibs/LIBS/01-04__VALIDATE/simplibs-validate/docs/validators/README_VALIDATE_CONTAINER.md
file:/G:/!!!PYTHON/simplibs/LIBS/01-04__VALIDATE/simplibs-validate/docs/validators/README_VALIDATE_INT.md
file:/G:/!!!PYTHON/simplibs/LIBS/01-04__VALIDATE/simplibs-validate/docs/validators/README_VALIDATE_STRING.md


A etdy jako poslední příklad ještě rweamdme z jedné z prvních knihven - tedy exception, které jsou nejvíce atomické:
src/simplibs/exception
src/simplibs/exception/core
src/simplibs/exception/core/_helpers
src/simplibs/exception/core/__init__.py
src/simplibs/exception/core/SimpleException.py
src/simplibs/exception/core/SimpleExceptionData.py
src/simplibs/exception/core/SimpleExceptionSettings.py
src/simplibs/exception/exceptions
src/simplibs/exception/exceptions/base_error
src/simplibs/exception/exceptions/conversion_errors
src/simplibs/exception/exceptions/dependency_errors
src/simplibs/exception/exceptions/operation_errors
src/simplibs/exception/exceptions/resource_errors
src/simplibs/exception/exceptions/state_errors
src/simplibs/exception/exceptions/validations_errors
src/simplibs/exception/exceptions/__init__.py
src/simplibs/exception/modes
src/simplibs/exception/modes/base_class
src/simplibs/exception/modes/printers
src/simplibs/exception/modes/__init__.py
src/simplibs/exception/modes/LOG.py
src/simplibs/exception/modes/ONELINE.py
src/simplibs/exception/modes/PRETTY.py
src/simplibs/exception/modes/SIMPLE.py
src/simplibs/exception/protocols
src/simplibs/exception/protocols/__init__.py
src/simplibs/exception/protocols/ModeBaseProtocol.py
src/simplibs/exception/protocols/SimpleExceptionDataProtocol.py
src/simplibs/exception/protocols/SimpleExceptionProtocol.py
src/simplibs/exception/protocols/SimpleExceptionSettingsProtocol.py
src/simplibs/exception/testing
src/simplibs/exception/testing/asserts
src/simplibs/exception/testing/bulk_test
src/simplibs/exception/testing/tools
src/simplibs/exception/testing/__init__.py
src/simplibs/exception/testing/assert_exception_class.py
src/simplibs/exception/testing/assert_exception_function.py
src/simplibs/exception/tools
src/simplibs/exception/tools/__init__.py
src/simplibs/exception/tools/bool_or_exception.py
src/simplibs/exception/tools/raise_location_offset.py
src/simplibs/exception/tools/raise_with_location_offset.py
src/simplibs/exception/__init__.py

docs
docs/exceptions
docs/exceptions/README_BUILD_VALIDATION_ERROR.md
docs/exceptions/README_EXCEPTIONS.md
docs/modes
docs/modes/README_CUSTOM_MODES.md
docs/modes/README_MODES.md
docs/testing
docs/testing/asserts
docs/testing/asserts/README_ASSERTS_CLASS.md
docs/testing/asserts/README_ASSERTS_FIELDS.md
docs/testing/asserts/README_ASSERTS_FUNCTIONS.md
docs/testing/orchestrators
docs/testing/orchestrators/README_BULK_TEST.md
docs/testing/orchestrators/README_CLASS.md
docs/testing/orchestrators/README_FUNCTION.md
docs/testing/tools
docs/testing/tools/README_FUNC_CASE.md
docs/testing/tools/README_KWARGS.md
docs/testing/tools/README_MAYBE_SUBSET.md
docs/testing/README_TESTING.md
docs/tools
docs/tools/README_BOOL_OR_EXCEPTION.md
docs/tools/README_RAISE_LOCATION_OFFSET.md
docs/tools/README_RAISE_WITH_LOCATION_OFFSET.md
docs/README_DATA.md
docs/README_EXCEPTION.md
docs/README_SETTINGS.md

A tedy pro ukázku přikládám ji jejich readme věnující se jednotlivým částem - a to i přes to že se jedná o jedny ze starč´ších readme, ale jako inspirace stk tématu, stále dobré :-)
docs/tools/README_RAISE_WITH_LOCATION_OFFSET.md
docs/tools/README_RAISE_LOCATION_OFFSET.md
docs/tools/README_BOOL_OR_EXCEPTION.md
docs/exceptions/README_EXCEPTIONS.md
docs/exceptions/README_BUILD_VALIDATION_ERROR.md
docs/modes/README_MODES.md
docs/modes/README_CUSTOM_MODES.md

A ted yještě jednou takto připomínám, že nám moemntálně nejde o to popsat stav který máme, ale naopak na základě tohoto stavu vymislet určitý ideální koncept jak na to - a po té pak s tímto konceptem projdu všechny tyto knihovny a zamyslím se nad tím co a jak by sse v nich podle něj dalo udělat líp - takže nejde jen o to popsat to jak jsem to dělal - ale spíše pozbírat tato data a vytvořit z nich ideál, který by pak byl předlohou jak pro všechny staré readme pokud bych je chtěl předělávat (teřba rozdělit ty dekorátory v e validate knihvně) tak i pro nové kody kna kterých budeme pracovat :-)

A tedy nechcitě zase zahltit tak aby se nevypotřeboval veškerý kredit jen na čtení souborů, takže nejprve mrkni na toto, a pak mi napiš zda bych ti měl poslat ještě nějaké readme - třeba z těch novějších knihoven - a ted yza všechny ové ti sem nahraji zip s readme z text knihovny :-)

tak na to vše koukni a napiš mi co by se ti ještě hodilo vědět a co by tedy měl bt příští krok :-)

# Claude:

Mrknu na všechno, co jsi poslal, včetně zipu s `text` a `README_CUSTOM_MODES.md`, který se mi nezobrazil v textu. Začnu strukturou.

Ano, zip s `text` jsem otevřel. `README_CUSTOM_MODES.md` se mi v textu nezobrazil, takže u něj znám jen nadpisy. Ostatní jsem četl nebo prošel takto:
- **Celé jsem četl:** validátory (`int`, `string`, `container`), tři README tools v `exception`, `README_EXCEPTIONS`, `README_BUILD_VALIDATION_ERROR` a `README_MODES`.
- **Část z `text`:** `PRESETS` celé, u `ACTIONS` a `REMOVE` hlavičky a karty, `ANNOTATIONS` jednu kartu. Ostatní README z `text` jsem prošel jen strukturou.

## Zrcadlové pravidlo drží, má ale pár výjimek

Je to dobré pravidlo: README zrcadlí kód stejně jako testy. U `text` a `logger` sedí 1:1, `path` jen s dvěma dotazy níže. Z podkladů se ale ukazují čtyři situace, které guide musí vyslovit:

| Situace v kódu | Co dělá README | Příklad |
|---|---|---|
| Složka s vlastní doménou | jedno README s kartami | `logic/remove` → `README_TEXT_REMOVE` |
| Pouhý kontejner (`logic/`) nebo soukromá složka (`_common`, `_helpers`) | žádné vlastní README | `logic/`, `_common` |
| Složka s několika malými kategoriemi | jedno společné README | šest složek `*_errors/` → `README_EXCEPTIONS` |
| Složka s několika samostatnými prvky | **přehledové README složky** (index) + README na prvek | `testing/` → `README_TESTING` + README pro každý assert |

Čtvrtý řádek je důležitý: u `exception/testing` už přehledové README máš a je to přesně to, co mi chybělo. Tím se „podsložka" nestává čtvrtým druhem README. Je to varianta druhu 3, kde jsou karty nahrazené tabulkou s odkazy na podřízená README.

Dvě místa mi zrcadlení nesedí a nevím, jestli záměrně: `exception/protocols/` a `path/tools/` nemají README.

## Co jsem zjistil o druhu 2

Samostatná README, která jsi mi poslal, mají dobrou a skoro stejnou kostru: nadpis, podtitul, účel, principy návrhu, plná implementace, před/po příklad. Ta stojí za zachování. Chybí jí jen parametry a výjimky; dnes jsou jen v ukázkovém kódu.

Tři zřejmé problémy:
- **Zbytečně mnoho přídavných jmen** v `exception/tools` („highly robust", „elegant"). To je opak toho, co po hlavním README chceme.
- **Rozbitá odrážka** v `BOOL_OR_EXCEPTION` (řádek `flows where…` se zlomil do odrážky) a nejednotné ✔️/❌ v nadpisech.
- **Duplicita v `validate`:** čtyři společné parametry (`value_name`, `context`, `return_bool`, `return_value`) jsou v každém z osmi README. Řešením je krátká sdílená poznámka v přehledovém README složky `validators/`.

Že validátory mají samostatná README, je v pořádku. Splňují tvou podmínku „hodně dat" (tabulky s 18 řádky). Guide ale musí říct, kdy je Parameters **tabulka** (mnoho jednořádkových parametrů) a kdy **odrážky** (málo parametrů s popisem), protože dnes obě podoby existují vedle sebe.

Zajímavé je, že `log_this`, `validate_call` a `validate_dataclass` leží ve třech složkách, ale mají jedno README. Zrcadlové pravidlo tedy tvůj plán rozdělit dekorátory podporuje, a to samé platí pro `tools` (`override_rules.py` a `validated_type.py`).

## Nové nálezy v `text`

Je to dosud nejzralejší podoba pomocných README a nese několik nových prvků:
- **Rozhodovací tabulka v úvodu** („Who finds, who cuts" u `remove`): která funkce pro jakou práci. Navrhoval bych ji jako povinnou tam, kde balíček má více podobných funkcí.
- **Poznámky `A note on …` před obsahem.** Každá říká jedno průřezové pravidlo (např. že se řádky dělí jen znakem `\n`). To je nový standard, který `path` a `style` jen naznačují.
- **Zjednodušená karta** u `presets`: popis, `Main input` + `Returns`, příklad, Under the hood. Je to přesně ten případ, který jsi popsal pro presety a konstanty.
- **Dvě podoby „Under the hood":** viditelná u logiky, sbalená (`<details>`) u `actions`, `presets` a `annotations`. Je to rozhodnutí na tobě. Podle toho, jak jsi ho popsal, bych nechal viditelnou u funkcí a sbalenou jen u opakujících se jednořádkových karet (akce).
- **Odkaz zpět na konci:** `path` ho má na obou místech, `text` jen pod obsahem.

## Co by se mi ještě hodilo

1. **`README_TESTING.md`** z `exception` — vzor přehledového README složky se sub-README.
2. **`README_LOGGER_SIMPLELOGGER.md`** (třída v kořeni) a **`README_LOGGER_HANDLERS.md`** (doména s několika třídami) — to ukáže druh 3 na třídách v nejnovější knihovně.
3. Krátké odpovědi: je chybějící README u `exception/protocols/` a `path/tools/` záměr? A které dvě až tři věci (např. dekorátory ve `validate`) chceš opravdu rozdělit?

Víc README už teď nepotřebuju. Ke zbytku `text` se vrátím, až budu psát kartu, a `CUSTOM_MODES` mi stačí vidět, až dojde na „rozšiřující" README.

## Příští krok

Nejdřív napíšu **krátký koncept** (ne guide) na jednu stranu: zrcadlové pravidlo s jeho čtyřmi situacemi, tři druhy README s jejich variantami (karty plné, zjednodušené, tabulka, přehled) a seznam rozhodnutí z tohoto dopisu s doporučením. Až ho odsouhlasíš, vyrobím podle něj guide, šablony, příklady a audit ve stejném stylu jako u hlavních README. Dnešní plán z minula tím zůstává, jen krok 1 (posudek) máme hotový.

# Dotaz:

Super a díky moc :-)

A tedy jen to ještě jednou vytáhnu protože mi podle tvojí odpovědi příjde že to nějak zapadlo v textu:
Nám momentálně nejde o to popsat to jak jsem vytvářel readme dříve - na knihovnách pracuji několik měcísů a teprve skrze ně si hledám poptimální styl - a zároveň ani nehodnotíme předešlé redme zda mají chyba a nebo jsou v pořádku, toto budeme dělat až když budeme mít guid a budeme zpětně hodnotit kody zda mu vyhovují a pak se budeou dělat i tyto opravy. Tak nějak vše dělám největší možnou rychlostí - sice se snažím jít pečlivě a v klidu - ale jsem pod tlakem toho že stále nepracuji a tedy toto potřebuji pro to abych se tím mohl prezentovat při hledání práce a najít si takovu která my bude plně vyhovovat - ale zároveň to vše chci mí kvalitní tak aby z toho bylo cítit to dobré co mohu nabídnout - a ted yjsem mezi dvěma koli, jdde říká udělej to co nejrychleji a druhé udělej to dobře protože je to tvoje vizitka - takže je v plánu ještě další kolo kdy znovu budu procházet všechny kody a vše znovu kontrolovat - ale toto není pro toto vláknoi a tedy chyby v radmes nás momentálně vůbec nezajímají, protože to jen drobpozornost a my máme za úkol vytvořit guide a ne kontrolovat chyby. To bude úkol až v nějakém dalším vláknu.

 ATEDY NAŠÍM ÚKOLEM JE SE INSPIROVAT TÍM CO UŽ MÁME A DOKÁZAT NA TOMTO ZÁKLADĚ POSKLÁDAT URČITÝ IDEÁL KKTERÝ NENÍ STRIKTNÍ META ALE SPÍŠE PODKLAD KTERÝ UMOIŽNÍ TVOŘIT README V TÉTO KVAILITĚ.

Tedy nehodnotíme a le inspirujeme se :-)

A tedy zde je ještě těch pár readmes které jsi odemě chtěl:


A tedy samozdřejmě že nejvíce ideální by bylo kdybych ti poslal všechny readme - ale to nemůžu protože by se mi tím vyčerpa l všechen kredit a čím více souborů ti nahraji tím rychleji se s každáým dalším dotazem vyčepráívá, takže pak končíme na tom, že pro jednu tvojí odpověD musím někdy čekat i 2 - 3 obnovení kreditu - a tedy to je ta hlavní brzda proč se snažím nahrávat ti věci selektivně - a lepší je tedy aby jsi se mě vždy ptal na to co ti není jasné a dal mi vždy výčet možností jejich plusy a mínusy a co by jsi mi doporučil - toto je mnohem lepší taktika než že ti nahraji všechna readme a ty na jejich základě budeš vytvářet vlastní poisudek, protože to pak může vést k tomu že budeš do něj zahrnovat něco co nechci a nebo vypustít to co je pro mě důležité a tedy v rpůměrizování se tpak strácí důležitá data - a my nechceme průměrizovat mi se chceme inspisrovat a vybrat vše to dobré.

A ted yk tomu jedna z další ch věcí - readme by měla obshovat asi jméno knihovny pro kterou jsou a pak doménu - tedy hlavní je jen README prootže tak je to zavedné, ale pomocné by pak už mohli popsajhovat styl README + knihovna + doména kteoru popisuje.


A tedy myslím, že máš většinu toho co potřebuješ a prostě se ptej všude tam kde nebudeš mít jitotu - od toho jsem tady abych ti dal můj pohled na věc a nemusel jsi ho jen odkahodovat - to vše co jsi obdržel jsou jen podklady které mají usndnit celáý tento proces, ale nejde o konečné mustry, jsou spíše jen základem pro to co spolu vytváříme - důležitým základem, ale ne abslolutní neměnou pravdou kterou je třeba následovat :-)

Takže to jen tak na ysvětlenou a ted yklidně můžeme přejít na další krok :-)

# Claude:

Rozumím, díky za upřesnění. Starší README nehodnotím, jen se z nich inspiruju, a kde si nejsem jistý, ptám se s možnostmi a doporučením.

## Koncept v0: co z podkladů skládám

Tři nová README ukázala dvě věci, které jsem předtím neměl.

**1. Přehledové README složky je „hlavní README v malém".** `README_TESTING` má stejnou kostru jako hlavní README, jen o úroveň níž: název, podtitul, úvod, role balíčku a potom sekce na každou podsložku s odkazy ➡️ na podřízená README. Rekurzivní zrcadlení (hlavní README → doména → subdoména) tak má jedno pravidlo na všech úrovních.

**2. Karta má víc podob podle toho, co popisuje.** `SimpleLogger` ukazuje tři, které jsem dosud neměl:
- **Karta s tabulkou atributů** (`logger`, `name`, `level`, `enabled`) místo Parameters.
- **Skupinová karta** pro metody lišící se jen konstantou (šest `log_*`): tabulka, jeden příklad, jedno „Under the hood".
- **Under the hood s číslovanými kroky** (`# 1.`, `# 2.`), stejné jako v konvencích kódu.

Z toho skládám čtyři tvary jednoho systému:

| Tvar | Kdy | Kostra |
|---|---|---|
| **Doménové README** (druh 3) | složka s několika prvky | úvod + import → „která pro co" tabulka (je-li více podobných) → `A note on …` → obsah → karty → Errors of this package → odkaz zpět |
| **Přehledové README** | složka, která má podřízená README | jako hlavní README v malém: úvod, role, sekce na podsložku, odkazy ➡️ |
| **Samostatné README** (druh 2) | jeden výrazný prvek | podtitul → účel → parametry/návraty/výjimky → principy → Under the hood (celý kód) → příklad před/po → chyby → odkaz zpět |
| **Karty** | uvnitř doménového | plná · konstruktor · atributy (tabulka) · skupinová · zjednodušená (preset, konstanta) · anotace · pravidlo · akce · rejstřík (tabulka tříd) |

Pojmenování souboru je `README_<LIB>_<DOMÉNA>.md` a hlavní README je jen `README.md`.

## Pět otázek, kde se rozhoduješ

**1. Under the hood: viditelné, nebo sbalené?**
- *Vždy viditelné.* + Je to podle tebe nejdůležitější část a ve výpisu se neztratí. − Jednořádková karta (akce, preset) pak působí rozvlekle.
- *Vždy sbalené (`<details>`).* + Karty jsou přehledné. − Důležitá část je skrytá a neprojde se při vyhledávání textu.
- *Viditelné u funkcí a tříd, sbalené jen u opakujících se jednořádkových karet.* + Kompromis. − Jedno pravidlo se dvěma výjimkami.

Doporučuju třetí možnost.

**2. Parameters: odrážky, nebo tabulka?**
- *Vždy odrážky.* + Jednotné, u delších popisů čitelné. − U osmnácti jednořádkových parametrů dlouhé.
- *Tabulka, když jsou parametry mnohé a jednořádkové.* + Čitelné u validátorů a atributů. − Dva tvary na rozhodnutí.

Doporučuju odrážky jako výchozí a tabulku od zhruba osmi parametrů, nebo u atributů.

**3. Odkaz „Back to main README" na konci souboru.** `text` ho má jen pod obsahem, `logger` a `path` na obou místech.
- *Jen pod obsahem.* + Bez opakování. − Čtenář na konci dlouhého souboru nemá kam.
- *Na obou místech.* + Vždy po ruce. − Duplicita.

Doporučuju obě místa, protože soubory jsou dlouhé.

**4. Tvar H1.** Dnes se liší (`logger/handlers`, `logic/checks`, `annotations`).
- *`<lib>/<doména>` vždy od knihovny* (`path/logic/checks`, `logger/handlers`). + README působí samo o sobě, bez kontextu. − Delší.
- *Krátký tvar bez knihovny.* + Stručné. − U samotného souboru nevidíš, odkud je.

Doporučuju první.

**5. Přehledové README: povinné, nebo volitelné?**
- *Povinné, když složka má alespoň dvě podřízená README.* + Hlavní README se na doménu odkazuje jedním odkazem a společné věci (např. čtyři sdílené parametry validátorů) mají jedno místo. − Přibude soubor.
- *Volitelné.* + Flexibilita. − Rozhodování u každé složky.
- *Nikdy, hlavní README odkazuje přímo na podřízená.* + Méně souborů. − Hlavní README se u větších domén nafoukne.

Doporučuju první.

## Další krok

Jakmile odpovíš, vyrobím balíček `readmes/helper_readmes/` ve stejném stylu jako u hlavních README: guide (zrcadlové pravidlo, čtyři tvary, karty, společná pravidla), šablony a zlaté příklady z tvých README s uvedenými odchylkami.

Pro samostatné README (druh 2) zatím žádný příklad nesedí na novou kostru. Navrhuju napsat jeden z existujícího obsahu (třeba `raise_location_offset`) a označit ho „sepsáno pro guide". Souhlasíš s tím?

# Dotaz:

Super a díky moc :-)

A etdy souhlas se vším a jedníiné snad jen to že přehledové readme neí potřeba pokud v hlavní m readme je rttabulka popisující jedotlivé prvky a pod ní slou odkazy na jednotlivé pomocné readme, pak přehlednové readme strácí smysl - takže bych ho viděl spíše jen jako doplňkovou část pro případy kdy je to hodné třeba je lepší z hlavního readme odkazovat namísto na pomocných readme jen na jedno které obsahuje odkazy na ty pomocné a důvod je že se jedná o něco co v hlanvím radme není zas tak důležité aby pod tím bylo 10 odkazů - ale osobně nejsem moc fandfda přeheldových readme protože to je práce hlavního readme, a tedy přehledové reame bych viděl jen tam kde bude mít samostatný obsah předáváající doplňujíc informace které jsou nad všema ostatníma vrnitřníma prvkama - a tedy nemělo by být určit poviné ale jen jako doplňující nástroj.

A tedy jen mě ještě napadlo že součástí pomocných reamde by měla být vždy i kotva na návrat na hlanví readme - a ta by měla být jednak pod obsahem, a pak i na konci celého souboru, aby uživatel po přečtení nemusel klikat změt na obsah a pak zpět na hlavní readme.


A tedy jen ještě k těm tabulkám - zde je dobré připomenout záklaní filozofiki knihovny - tedy to čím se odlišuje od ostatních - a to že se snaží psát dislektick friendly  - a tedy v mnoha případech je tabulkový výpis daleko přívětivější než rozpis po kartách - a ted ynení to tak, že buď to a nebo to - ale že se mhou i dpoplňovat tak aby zde nebyl monolit který nudí a bere pozornost, ale aby mozek při čtení mměl nějaké kotvy a mohl se v textu orientovat ještě před tím než se do něj začte. Takže tabulky rozhodně nerušit ale naopak využívat je jako jeden z těchto vizuelních podnětů, které uživateli pomáhají oriantovat se získat rychlí přehled :-)

Takže vše piš spíše než jako prvidla jako doporučení - nevytváříme zákon ale inspiraci kudy jít a pomocníka pro tuto cestu :-)

# Claude:

Beru to takhle: přehledové README jako doplněk jen tam, kde nese vlastní obsah, tabulky jako vizuální kotvy a všechno psané jako doporučení. Balíček stavím podle toho, nejdřív sestavím příklady a napíšu nové samostatné README.

# Dotaz:

Super a díky  moc :-)

A ted yúspěšně se nám povedlo vyčerpat kredit, který je už zase obovený - a ted ypoprosím tě zda by jsi mohl navázat tam kde jsi skončil a plynule pokračovat dál :-)

# Claude:

Navazuju: příklady a nové samostatné README jsou hotové, zbývá guide, šablony a kontrola. Nejdřív ověřím, že moje pracovní soubory ještě existují.

# Dotaz:

Super a díky  moc :-)

A ted yúspěšně se nám povedlo vyčerpat kredit, který je už zase obovený - a ted ypoprosím tě zda by jsi mohl navázat tam kde jsi skončil a plynule pokračovat dál :-)

# Claude:

Soubory jsou na místě. Teď píšu hlavní guide pro pomocná README.

Guide je opravený a čistý. Teď šablony: README s kartami, samostatné README a úryvky všech variant karet.

Odkazy a kotvy sedí; hlášené „chybějící" jsou jen zástupné symboly v šablonách a ukázkový odkaz `(…)`. Sbalím zip.

Balíček pro pomocná README je hotový. V zipu `helper_readmes.zip` je složka `readmes/helper_readmes/` a guide jsem přiložil i zvlášť.

**Co je uvnitř**
- **`README_GUIDE_HELPER_READMES.md`**: doporučení ve stejném stylu jako u hlavních README (doporučení, proč, zlatý úryvek, kontrolní seznam).
- **`README_HELPER_CARDS.template.md`**: šablona README s obsahem a kartami.
- **`README_HELPER_SINGLE.template.md`**: šablona samostatného README.
- **`CARD_VARIANTS.template.md`**: úryvky deseti variant karty.
- **`examples/`**: jedenáct příkladů. Deset je skutečných README z tvých knihoven a jedno je nové samostatné README pro `raise_location_offset`, které jsem sepsal pro guide z jeho staršího obsahu.

**Tvé korektury z poslední zprávy**
- **Přehledové README** je jen doplněk. Má smysl, když nese vlastní obsah nad prvky (sdílený kontrakt, společné parametry) nebo když by hlavní README jinak odkazovalo na deset souborů jedné oblasti. Jinak ho nahrazuje tabulka a odkazy v hlavním README. Příklad je `README_TESTING` z `exception`.
- **Odkaz zpět na hlavní README** je pod obsahem i na konci souboru. Důvod je, že čtenář po dlouhé stránce nemusí rolovat nahoru.
- **Tabulky** jsou rovnocenná kotva pro oko vedle karet, ne jejich náhrada. U karet s mnoha jednořádkovými parametry nebo atributy se doporučuje tabulka. U validátorů je to v příkladu vidět.
- **Tón** je doporučující: na začátku guide stojí, že je to inspirace se strukturou, ne zákon.

Sbírá z těch podkladů jen to, co mi z nich vyplývalo, a staré README nehodnotí. Audit tentokrát nepřikládám.

**Co jsem na kartách zjistil** (v guide je tabulka variant): plná, konstruktor, atributy, skupinová, zjednodušená, konstanta, anotace, pravidlo, akce a tabulka. Pro každou je ukázka v `CARD_VARIANTS.template.md`.

**K ověření**
- Příklad pro `raise_location_offset` jsem nespouštěl. Kód je zkopírovaný z původního README a popis parametru `offset` vychází z jeho ukázky. Pokud chování znáš přesněji, oprav mě.
- U `README_CUSTOM_MODES` jsem viděl jen nadpisy, takže „rozšiřující README" je v guide jen jako otevřená otázka. Totéž platí o README typu galerie (`README_MODES`).
- Kontroloval jsem odkazy a kotvy guide, šablon a vzájemný odkaz na guide hlavních README. Odkazy uvnitř `examples/` záměrně nefungují, protože míří do původních repozitářů.

Napiš, co se ti líbí a co upravit. Mám dvě otázky, které mi zůstaly:
1. Chceš `README_CUSTOM_MODES` v guide jako samostatnou variantu (rozšiřující README), nebo ho nechat jako otevřenou věc?
2. Má se zjednodušená karta u konstant označovat jako `**Type:**` (tak to dělá `style`), nebo `**Main input / Returns**` jako u presetů v `text`?

# Dotaz:

Super a moc díky :-)
A tedy s výsledkem jsem hodně spokojený a než tedy budeme pokračovat dál -  i pro to že pro m je nový den a ráno, poprosil bych tě nejprve aby jsi mi napsal co jsi měl přesně namsli těmitodvěma posledními body:

1. Chceš `README_CUSTOM_MODES` v guide jako samostatnou variantu (rozšiřující README), nebo ho nechat jako otevřenou věc?
2. Má se zjednodušená karta u konstant označovat jako `**Type:**` (tak to dělá `style`), nebo `**Main input / Returns**` jako u presetů v `text`?


Potřebboval bych to nějak oživit a popsat abych věděl o čem se bavíme, jaké jsou možnstit a co je tvojím favoritem :-)

A tedy pak by mě zajímalo jestli je to tímto pro readmes hotové a nebo je dobré ještě něco dalšího - tedy co by mohl být dalším krokem :-)

# Claude:

Aby můj výklad nebyl z paměti, ještě se rychle podívám, co v `README_CUSTOM_MODES.md` opravdu je.

Dobré ráno :-) Obě otázky vznikly proto, že jsem při psaní guide narazil na místa, kde jsem si nebyl jistý. Vysvětlím je s příklady.

## 1. `README_CUSTOM_MODES`: co to je a kam patří

**Co v něm je.** Je to návod, jak napsat vlastní prezentační mód výjimek. Čte se jako cesta od začátku do konce:
1. abstraktní třída `ModeBase` (co přepsat a co ne),
2. data, která dostaneš (`SimpleExceptionData`, tabulka atributů, líné `caller_info`),
3. deset pomocných tiskáren (`print_intro`, `print_message` a další, každá jako karta),
4. čtyři konstanty rozložení (`DOUBLE_LINE`, `DOT_PREFIX` a další),
5. „Real-World Implementations": čtyři vestavěné módy ukázané jako kompletní kód.

**Proč s ním mám problém.** Nepasuje ani na jeden z našich tvarů. Není to jeden prvek (je jich tam čtrnáct) a není to ani prostý seznam karet, protože má vyprávěcí oblouk (základ → data → nástroje → hotové příklady). Podobné „rozšiřovací body" budou i jinde: vlastní `Rule`, vlastní akce, pluginy `extractoru`. Proto jsem se ptal, jestli to pojmenovat.

**Možnosti**
- **A. Samostatná varianta „rozšiřující README"** s vlastní kostrou: kdy to potřebuješ → smlouva (co přepsat) → co dostaneš → nástroje (karty) → konstanty → hotové příklady.
  + Opakující se vzor dostane jednotnou podobu. − Přibývá další tvar a vycházel bych z jediného příkladu.
- **B. Zůstat u README s obsahem a kartami** a v guide uvést jednu větu: rozšiřující bod může otevřít kapitolou „jak napsat vlastní…" a skončit hotovými příklady.
  + Zůstáváme u tří druhů. − Kapitola s příklady se do karet hodí jen napůl.
- **C. Nechat otevřené** do doby, než uvidíme druhý příklad.
  + Neuzavírám příliš brzy. − `CUSTOM_MODES` zůstane bez vodítka.

**Můj favorit je B s dovětkem C:** jedna věta do guide hned a formální tvar až podle druhého příkladu. Tvar „galerie" (`README_MODES`, stejná data ve čtyřech podobách) bych řešil společně.

## 2. Zjednodušená karta: `Type:`, nebo `Main input / Returns`

Obě značky vznikly nezávisle, protože popisují různé věci:
- V `text/presets` je preset **volatelný**: `CLEANUP_WHITESPACE("text")` vezme text a vrátí text. Karta tedy říká `Main input: … Returns: …`.
- V `style/constants` je konstanta **hodnota**, kterou nikdo nevolá: `ESCAPE_PREFIX` je `"\033["`. Karta říká `Type: Final[str]`.

Kolize je v guide: variantu *Zjednodušená* jsem popsal „Main input / Returns (nebo Type)" a *Konstanta* má `Type:` zvlášť, takže se dvě varianty překrývají.

**Možnosti**
- **A. Rozhoduje povaha:** volatelné → `Main input / Returns`, hodnota → `Type:`. Každý štítek říká pravdu o tom, co čtenář může udělat.
  + Je jasné, jestli se prvek volá. − Dva štítky k zapamatování.
- **B. Jeden štítek pro všechno.** `Main input / Returns` u konstant je těžkopádné a `Type:` u presetů ztrácí, co dostanu zpět.
  + Jednotné. − Obě varianty jsou nepřirozené.
- **C. Nový neutrální štítek** (např. `Kind:`). + Jednotný. − Další pojem a méně sdělí.

**Favorit je A:** rozlišuju podle povahy a v guide to upřesním tak, že *Zjednodušená* je volatelná věc bez parametrů a *Konstanta* je hodnota. Preset, který je obojí (objekt s atributy i voláním), může mít oba řádky. Je to malá oprava textu, kterou udělám při příští úpravě.

## Je README hotové?

Pro psaní README podle guide **ano**. Hlavní i pomocná README mají popis, šablony a příklady. Zbývá pár menších věcí:

1. **Dvě drobná rozhodnutí výše.** Zabere deset minut.
2. **Zkouška psaním.** Nejlepší test guide je napsat podle něj README z kódu pro doménu, kterou ještě nemá, a porovnat s tvou představou. Rozdíl ukáže, co guide neříká. Potřeboval bych kód jedné menší domény.
3. **Hub README pro kotevní knihovnu `simplibs`.** Popisuje všechny knihovny, takže je to další varianta hlavního README, kterou guide nemá. Poznámka: musí počkat, až bude jasná struktura kotevní knihovny (handout 3).
4. **Sdílené části obou guide** (styl textu, odkazy, konce řádků) se dnes opakují ve dvou souborech. Vstupní soubor `readmes/README_GUIDE_READMES.md` by je sjednotil a patří spíš do závěrečného vlákna.

**Můj návrh dalšího kroku:** drobné opravy 1 a 2 hned, potom přejít do vlákna **testy** s handoutem 1. Zkoušku psaním bych spojil s vláknem o kódu, kde stejně budeš posílat zdrojové soubory, a hub README nechal na závěrečné vlákno.

# Dotaz:

SUper a díky moc za vysvětlení :-)

A tedy k těm dvou bodům - souhlas s navrhnutým řešením a tedy toto můžeš brát za rozhodnutné, tak jen napiš zda je třeba ještě kuli tomu něco měnit, a třeba napiš skript ktrý by to změnil, kdyby bylo třeba .-)

Pro zkoušku psaním tu mám hned dvě nové knihovny které zatím mají jen kod:
LIBS/03-04__EXTRACTOR_CSS
LIBS/03-05__EXTRACTOR_HTML

A tedy ty jsou následovníci této řady:
LIBS/03-01__EXTRACTOR
LIBS/03-02__EXTRACTOR_PYTHON
LIBS/03-03__EXTRACTOR_JAVASCRIPT

tedy tyto tři už máme vydané a u těch dvou nových jen hotový kod bez testů a dokumnetace.

A tedy to co mě napadlo jako možné pokračování v tomto vláknu jsou následující:

A) Předám ti sem kody nových knihven a ty mi na ně vytvoříš readme

* zde bych se ale přikláněl spíše k tomu toto nechat na nové vlákno a tedy nejprve počkat až budou mít testy ať to děláme na otestovaný kod

B) Předám ti sem readme pro testy a kod na kterých jsme pracovali v jiných vláknech a ty mi je zhodnotíš zda jsou všechny konzistentní a tedy vytvoříš audit 

* Zde bych to tedy nechal také až na nové vlákno protože mi příjde že aduit se bude dělat nejlépe s čerstvou hlavou kde ti jen předám všechno to co jsme vytvořili a přepisy konverzací z daných vláken - a tedy toto asi taky ne zde :-)

C) Pokračovat s readme pro popis struktury knihovny

* Toto je můj nejžhavějíší kandidát pro to s čím by se dalo pokračovat - jde o to že bych rád měl readme seznamující se strukturou knihovnen, tedy popisující jednotlivé prvky jak changelog pyproject a všechno ostatní co nezpadá pod složky docs, src a tests.


A tdy když jsem si to takto napsal tak asi C je vítěz - a je mi to odsouhlas a tedy to co bych ti poslal jsou příklady pro ukázku z pár knihoven, a tedy mohli bychom si o tom promluvit a rozhodnout v jaké formě to přetavit do giudu.

A tedy nejprve mi to jen posuď zde je to dobrá úvha a tedy jít do C a enbo něco jiného, a v příštím dotazu bych ti pak pro to předal podklady z kterých budeš moci vycházet a rozhodneme jak to vše uchopit :-)

# Claude:

Obě rozhodnutí vyžadují malou úpravu textu v guide. Napíšu na to skript, spustím ho na své kopii a ověřím, že nic jiného nezměnil.

# Dotaz:

Super a díky moc :-)

a tedy úspěšně se nám při poslední odpovědi vyčerpal free kredit - který už je tedy obnovený, a ted ypoprosím by jsi navázal a pokračoval dál :-) 

dostal jsem tey od tebe jen patch a zip, a tedy potřeboval bych i nasat zda ten pach se spouští z kořene a co mění :-)

# Claude:

Patch se spouští ze složky `readmes/helper_readmes/` (kde leží oba upravované soubory), ne z kořene guide ani z repozitáře knihovny. Nic jiného nemění.

## Jak ho spustit

Jsou dvě možnosti, obě stejně dobré:

```
cd readmes/helper_readmes
python cesta/k/patch_helper_guide.py
```

nebo z kořene guide s cestou ke složce jako argumentem:

```
python patch_helper_guide.py readmes\helper_readmes
```

Pokud sis už stáhl nový `helper_readmes.zip`, **patch nepotřebuješ**: oba soubory v něm už opravené jsou. Skript je jen pro tvou starou kopii.

## Co mění

Osm náhrad ve dvou souborech:

**`README_GUIDE_HELPER_READMES.md`** (pět změn)
- Stavový řádek: místo „extension-point README" je nově „pojmenovaná varianta pro rozšiřující README".
- Tabulka variant karty: *Zjednodušená* je teď volatelná věc bez parametrů (preset, řetězec, alias) a patří jí `Main input / Returns`. *Konstanta* je hodnota, která se nevolá, a patří jí `Type:`.
- Nový odstavec „When the folder is an extension point": README s kartami, které může otevřít kapitola „jak napsat vlastní…" a skončit hotovými příklady. Pojmenovaná varianta čeká na druhý příklad.
- Otevřená otázka o `CUSTOM_MODES` je přepsaná na rozhodnuté řešení s odkazem na nový odstavec.

**`CARD_VARIANTS.template.md`** (tři změny)
- Řádky 5 a 6 v tabulce variant a úvodní věta u varianty 5 jsou upřesněné stejným způsobem.

## Bezpečnost skriptu

- **Zkontroluje všechno předem.** Každý hledaný text musí v souboru být právě jednou, jinak skript skončí a nic nezapíše.
- **Druhé spuštění ho odmítne** („expected 1 match, found 0"), protože změny už jsou provedené. To je v pořádku.
- Pokud jsi guide mezitím sám upravoval a text se nenajde, nic se nezmění a skript napíše, kterou náhradu nenašel.
- **Zapisuje LF.** Má-li tvoje kopie CRLF, převede se celý soubor na LF, což je ve shodě s guide, ale git to ukáže jako změnu všech řádků.

## Zbývá moje odpověď k A, B a C

V minulé odpovědi jsem poslal jen patch a zip, hodnocení jsem nedopsal. Teď tedy:

**A a B nechat na nová vlákna: souhlasím.** U A mají nové knihovny (`extractor-css`, `extractor-html`) největší cenu, až budou mít testy, protože README se pak píše z ověřeného kódu. U B se audit lépe dělá s čerstvou hlavou a s přepisy vláken.

**C je dobrá volba, ale potřebuji jedno upřesnění.** Dá se číst dvojím způsobem:
1. **Guide a šablony pro soubory kolem kódu** (pyproject, CHANGELOG, LICENSE, `py.typed`, `tests.yml`, `.gitignore` a další). To už je z velké části `README_GUIDE_PROJECT.md` ze `style` a je to přesně obsah handoutu 3.
2. **README uvnitř každé knihovny**, které čtenáři představí strukturu repozitáře. To by byl nový druh dokumentu, který tři druhy README nepokrývají.

Předpokládám variantu 1, protože píšeš o příkladech souborů z několika knihoven, ze kterých se rozhodne o podobě guide. Pokud myslíš variantu 2, řekni.

**Kde to dělat:** doporučuju **nové vlákno s handoutem 3**. Důvody jsou dva: toto vlákno už je velmi dlouhé a každá další zpráva v něm vyčerpá víc kreditu, a README část svůj cíl splnila. Handout 3 jsem psal přesně pro tohle.

## Co poslat, až se do toho pustíš

Reprezentativní repozitáře různého stáří a typu: `exception` (nejstarší), `style` (ze kterého guide vznikl), `extractor-python` (doplněk s entry pointem) a obě nové (`extractor-css`, `extractor-html`) jako ukázku toho, s čím knihovna začíná. U každé: seznam souborů v kořeni včetně skrytých, `pyproject.toml`, `CHANGELOG.md`, `LICENSE`, `.github/workflows/tests.yml`, `.gitignore` a `.gitattributes`, pokud existují, a případné skripty v kořeni.

Jedna věc ještě před novým vláknem: tři handouty jsou po dnešku mírně zastaralé (README část je hotová, tři druhy jsou rozhodnuté, chybí hub README pro kotevní knihovnu). Chceš, abych je obnovil, než s nimi začneš nová vlákna?
