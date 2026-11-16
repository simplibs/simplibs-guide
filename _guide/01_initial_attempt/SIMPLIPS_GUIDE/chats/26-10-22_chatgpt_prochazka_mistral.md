# Dotaz:

Ahoj, tady jsem navycházel takový povídání a dneska teda bych chtěl jen se dozvědět něco víc o Marcel Lachet, teda to je evropský AI. A s tím, že už kdysi dávno jsem se na něj díval, jakože není úplně tak špatná, akorát samozřejmě byla lehce pozadu, což bylo pochopitelný, že nemá tolik peněz. A teďkon před pár dněm jsem se na ní díval znovu, zkoušel jsem, ptal jsem se, co všechno je novýho třeba za to půl roku, co jsem tam nebyl. A docela zajímavý bylo, že jednak, že mi napsal, že má schopnost z jednoho vlákna do druhýho si uložit na disk informace, což je vlastně to, co běžně AI ve free režimu nemám, což je vlastně ten, ve kterým já pracuju. A pak, že umí také, což mě taky jako zaujalo, stahovat si celý repozitáře z GitHub a vlastně dělat nad nima nějakou porovnávací operaci. A mě by teda pak k tomu napadlo zkusit se tě zeptat, co všechno k tomu najdeš, abych to měl z nějakýho nezávislýho zdroje, a teda co všechno nově umožňuje, jestli třeba umožňuje vytvářet nějaký, já nevím co, když dělám třeba ten svůj projekt Symblitz, jestli umožňuje nějakej prostor vytvořit si uvnitř, kterej by se věnoval čistě jenom tomu Symblitzu a ukládal by si tam všechny informace o něm a o tématu by je měl přístupný. Nebo jak se s ním vlastně pracuje, protože to vypadá tak, že v té free verzi nabízí to, co jinak v ostatních AI už placené. Mohli bychom to teda nějak jakoby zkusit zjistit a jak to vlastně je?

# ChatGPT:

Ahojky :-)

Tohle je podle mě moc zajímavé zjištění, zvlášť pro tvoje projekty Simplibs. A myslím, že jsi narazil na něco podstatnějšího než jen na to, že se jeden chatbot naučil lépe programovat.

Prošel jsem oficiální informace od Mistralu a dokumentaci jejich nových funkcí. A je tu jedna důležitá novinka: Le Chat se 12. srpna 2026 přejmenoval na Mistral Vibe a jeho pracovní a programátorské funkce se výrazně rozšířily.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://help.mistral.ai\&sz=32)

Mistral Help Center

+1



Pojďme se podívat hlavně na to, co bys z toho mohl skutečně využít, a ne na obecný marketing.

## 1. Co je dnes Mistral Vibe

[Mistral Vibe: Trying out the new agentic Work and Code interfaces | heise online](https://images.openai.com/static-rsc-4/3lHiAfZREuH940g3HBKSzAgQI1H30mw85ol-3NBjv2wlnqPItCw38pCJQNjpH_Cbd_hwpe4lKLLJH1QpdUNixxQilgF2U2BNQS_C2UnR8_zTDQulGlAWsT6MZ3raQiQf5iciSU3J8OYPfkQWT_S-bt2wmL1Z6IoTdgoYiaPc_yc?purpose=inline)

[Mistral Vibe | AI coding agent for terminal, IDE by Mistral.](https://images.openai.com/static-rsc-4/F9BcwUmxHxz6mSkkUwx_C_w_poQpCwPCD29akV9T8dquKjsoG4Wh41JXEyugZ8r5zjSqx5HJCXUTDblt8tSybMvaoC7c0K1oNeWc96vHKIp9J7J-kcEzO1ppu4q85NxqSNQuHPkagRVJKWmij0l31PqObGQktXdPFnLvyeVDvkQ?purpose=inline)

[Mistral Vibe (formerly Le Chat) - AI chat and coding agent](https://images.openai.com/static-rsc-4/l8scuVaa6rYUchIZfH5DXohCSKN6g4YWOcGcWCOt4Eg6l-KdZzHbZDC9CsHm3ddH8aYBEmoScuN8uupkL2kPNg5s4GpW3AWYstrYriiNOnFYpNCi2p-KYHJFEBkvEYmrYFtOwwOLAKmSRI3JxxWQQOLKfbZI_zs5YmcRDo8c7EE?purpose=inline)

8

Je to evropský AI produkt od francouzské společnosti Mistral AI. Dnes už nejde jen o chatovací model. Produkt spojuje práci s informacemi, dlouhodobější kontext a programátorského agenta.

Aktuálně má dvě hlavní oblasti:

[Mistral brand assets and guidelines](https://images.openai.com/static-rsc-4/xtJSC67JOeAqbqDYZ8lGsfFlHBluueqmL1DzJP4lh2o4oGJpl9KRI8aLB0uaTDZuv7iqnjr1zeN0Rfz1vUFuLwqW2Byr4cJaKHUaQ6oiZjg0npAG0O5--u8QGShOwZ7Q734POtRqrby8erAC7X83tPcOyG9UeGuSsESDS6IYpjY?purpose=inline)

Vibe Work

Pracovní prostředí pro rozhovory, rešerše, dokumenty, připojené služby a vícefázové úkoly. Je to nejbližší tomu, co jsi popisoval při ukládání informací mezi vlákny.

[Mistral Vibe | AI coding agent for terminal, IDE by Mistral.](https://images.openai.com/static-rsc-4/F9BcwUmxHxz6mSkkUwx_C_w_poQpCwPCD29akV9T8dquKjsoG4Wh41JXEyugZ8r5zjSqx5HJCXUTDblt8tSybMvaoC7c0K1oNeWc96vHKIp9J7J-kcEzO1ppu4q85NxqSNQuHPkagRVJKWmij0l31PqObGQktXdPFnLvyeVDvkQ?purpose=inline)

Vibe Code

Programátorský agent, který může načíst repozitář, procházet jeho soubory, spouštět příkazy a testy, upravovat kód a připravovat změny pro GitHub.

Obě oblasti jsou součástí stejného produktového ekosystému, ale každá slouží trochu jinému účelu.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## 2. Tvoje první otázka: dokáže si pamatovat informace mezi vlákny?

Ano. A je to jedna z nejzajímavějších funkcí, které jsem našel.

Mistral nabízí funkci nazvanou Knowledge Base, tedy znalostní bázi. Ta navazuje na dřívější Memories.

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1

Jak to funguje:

- Informaci můžeš AI výslovně zadat k zapamatování.
- Systém si může některé opakující se a užitečné informace ukládat i automaticky.
- Informace jsou dostupné i v dalších konverzacích.
- Můžeš si uložené záznamy prohlížet, upravovat a mazat.
- AI se snaží vybrat ty informace, které jsou relevantní pro aktuální úkol.

Není to tedy jen pokračování jednoho dlouhého chatu. Jde o samostatnou vrstvu znalostí, která se používá napříč konverzacemi.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



### Co to znamená pro Simplibs?

Představ si, že máš několik nezávislých vláken:

- jedno řeší `simplibs-file`,
- druhé `simplibs-path`,
- třetí architekturu `simplibs-markdown`,
- čtvrté pravidla, podle kterých chceš vytvářet `__init__.py`.

Do znalostní báze bys mohl ukládat například společné architektonické zásady, názvosloví a pravidla pro práci s projekty.

V dalším vlákně by pak AI mohla tyto informace využít, aniž bys je musel pokaždé znovu vysvětlovat.

Pozor na jeden rozdíl: znalostní báze není automaticky úplná kopie tvého projektu. Je to kontextová paměť. Pro přesné informace o aktuálním kódu je vhodnější přístup k repozitáři nebo souborům.

A právě kombinace obou možností je zajímavá: paměť pro pravidla a historii rozhodnutí, repozitář pro skutečný stav zdrojového kódu.

## 3. Druhá otázka: umí stáhnout celý GitHub repozitář a porovnávat projekty?

Ano. A tady je novinka, která by pro tebe mohla být ještě užitečnější.

Funkce Vibe Code Web umožňuje vytvořit projekt propojený s jedním nebo více GitHub repozitáři patřícími stejnému vlastníkovi. Agent si je načte do vzdáleného pracovního prostředí a pracuje přímo s jejich obsahem.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



To znamená, že můžeš například požádat o:

- analýzu struktury celého repozitáře;
- dohledání toho, kde a jak je implementována určitá funkce;
- porovnání implementací ve dvou knihovnách;
- vyhledání rozdílů v testech, API nebo konvencích;
- spuštění testů a hledání příčiny jejich selhání;
- vytvoření návrhu změn a přípravu větve nebo pull requestu.

To už je podstatně dál než situace, kdy AI pouze dostaneš jednotlivé soubory jako přílohy.

### Příklad přímo pro Simplibs

Představ si, že chceš porovnat `simplibs-file` a `simplibs-path`.

Mohl bys zadat například:

Analyzuj repozitáře simplibs-file a simplibs-path.

Zatím nic neměň.

Porovnej:

- strukturu balíčků a veřejné API,
- způsob validace a normalizace cest,
- práci s výjimkami SimpleException,
- konvence importů a organizaci **init**.py,
- strukturu a pokrytí testů.

Vypiš pouze skutečně zjištěné rozdíly a u každého uveď příslušné soubory. Odliš záměrné rozdíly od možných nekonzistencí. Nevytvářej návrhy refaktoringu, pokud nejsou nutné k vysvětlení konkrétního problému.

Tohle je typ úkolu, na který se takový agent hodí.

Jedna důležitá podmínka: oba repozitáře musí být dostupné prostřednictvím GitHub připojení a výběru projektu. Dokumentace popisuje vzdálené klonování a práci s repozitáři, ne neomezený přístup ke všem tvým souborům a účtům.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## 4. A co samostatný prostor věnovaný výhradně Simplibs?

Tady je podle mě nejdůležitější část celého objevu.

Mistral má ve skutečnosti dva odlišné mechanismy, které by se daly spojit.

A. Knowledge Base

Dlouhodobé znalosti napříč konverzacemi

Ukládá společná pravidla, preference a důležité poznatky. Je vhodná pro informace typu „v Simplibs používáme Python 3.11+“ nebo „při analýze kódu nejprve řešíme aktuální problém a nepouštíme se předčasně do refaktoringu“.

B. Projects ve Vibe Code

Konkrétní repozitáře a pracovní kontext

Vytvoříš pojmenovaný projekt a přiřadíš mu jeden nebo více repozitářů. Jednotlivé pracovní relace pak sdílejí vymezený rozsah těchto repozitářů.

První mechanismus je popsán v dokumentaci Knowledge Base, druhý v dokumentaci Vibe Code Web.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



### Jak bych to sestavil pro tebe

- Projekt Simplibs: centrální místo pro programátorskou práci.
- Repozitáře: jednotlivé knihovny, které chceš analyzovat.
- Znalostní báze: společná pravidla a rozhodnutí platná napříč knihovnami.
- Jednotlivé relace: konkrétní úkoly, například analýza výjimky, kontrola testů nebo porovnání API.

Je ale důležité nepřisuzovat těmto funkcím něco, co dokumentace neslibuje: samotné vytvoření projektu ve Vibe Code neznamená, že každý jeho chat automaticky dostane všechny znalosti z Work Knowledge Base. Jde o rozdílné mechanismy a jejich přesné propojení není v dostupné dokumentaci popsáno jako jedna univerzální projektová paměť.

## 5. Je to všechno skutečně zdarma?

Tady je potřeba trochu rozlišovat.

Oficiální informace potvrzují, že bezplatná varianta nabízí základní chat, vyhledávání na webu a jednoduché úkoly. Placený Pro přidává širší možnosti pro dlouhé a náročné úkoly a celodenní programování.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://mistral.ai\&sz=32)

AI chat and coding agent

+1



| Funkce                                        | Co se podařilo ověřit                                                          |
| --------------------------------------------- | ------------------------------------------------------------------------------ |
| Běžný chat a webové vyhledávání               | Dostupné zdarma                                                                |
| Dlouhodobá Knowledge Base                     | Dokumentovaná funkce Vibe Work; dostupnost se může lišit podle zavádění funkcí |
| Připojení GitHubu                             | Oficiálně podporované                                                          |
| Vzdálená práce s repozitářem a vytváření změn | Podporované ve Vibe Code Web                                                   |
| Neomezená práce s rozsáhlým kódem             | Nelze předpokládat zdarma                                                      |
| Spouštění Pythonu v prostředí Work            | Dokumentace uvádí placené plány                                                |

Zdroje:&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+4



Moje interpretace: tvoje zkušenost, že bezplatná verze umí něco, co jinde bývá placené, je zcela možná. Mistral zpřístupňuje některé pokročilé funkce široce, ale nelze z toho vyvozovat, že všechny funkce projektového agenta, všechny modely a neomezené používání jsou zdarma.

Konkrétní kvóty a dostupnost některých nových funkcí pro tvůj účet se mi z veřejných zdrojů nepodařilo spolehlivě potvrdit.

## 6. Jak bych postupoval na tvém místě

Nemusíme teď zkoumat celý ekosystém. Nejrychlejší je ověřit přímo ty dvě funkce, které tě zaujaly.

1. Otevři [Mistral Vibe](https://chat.mistral.ai/?utm_source=chatgpt.com) a podívej se, zda v nabídce najdeš Context → Knowledge. To ověří, zda máš přístup k dlouhodobé znalostní bázi.
2. Podívej se, zda máš v nabídce Code nebo možnost vytvořit projekt z GitHub repozitářů. To ověří dostupnost programátorského agenta ve tvém účtu.
3. Pokud obě možnosti vidíš, můžeme na konkrétním repozitáři Simplibs vyzkoušet, co skutečně dokáže bez placení.

Odkazy na oficiální dokumentaci:

- [Knowledge Base](https://docs.mistral.ai/vibe/work/knowledge?utm_source=chatgpt.com)
- [GitHub a další připojené služby](https://docs.mistral.ai/vibe/work/connectors?utm_source=chatgpt.com)
- [Vibe Code Web – práce s repozitáři](https://docs.mistral.ai/vibe/code/vibe-code-web/get-started?utm_source=chatgpt.com)
- [Přehled Vibe](https://docs.mistral.ai/vibe?utm_source=chatgpt.com)

A teď bych se tě zeptal jen na jednu věc, protože ta rozhodne, jakým směrem pokračovat:

Když jsi teď v Mistralu, vidíš tam už možnost vytvořit projekt z GitHub repozitářů, nebo zatím používáš jen běžné chatovací prostředí?

Podle toho můžeme navázat přesně tam, kde se nacházíš, a zjistit, zda si v bezplatné variantě skutečně dokážeš vytvořit dlouhodobé pracovní prostředí pro celý Simplibs.

# Dotaz:

Super. Díky moc. Já jsem teda na vycházce, takže zatím jenom takhle se o tom bavíme a já se pak doma teda podívám a ještě se ozvu. Ale z toho, co jsi napsal, tak jsem si to představil tak, že by šlo si udělat nějaký pracovní prostor, který, teda pracovní vnitřní jako prostor pro práci s repozitářema a tam si třeba udělat, nalinkovat všechny repozitáře Simplics systému a pak mít jakoby v tom knowledge base tak tam mít uložený instrukce, práce a informace o tom, co máme. Třeba by tam mohly být uloženy všechny hlavní README ze všech knihoven plus manuály, jak vytvářet kód. A ve vláknech, když bych pak pracoval nad nějakou tou knihovnou, tak bych mu řekl, aby si teda jakoby tak z toho knowledge base by asi čerpal automaticky, kde by měl ten přístup vlastně k těm datům, kde by si je načítal, taky asi na vyžádání, nebo když bych tam měl uloženy ty README, tak nevím, jestli by si je každý načítal, nebo na vyžádání. Ale že by pak věděl, že má někde ten prostor s těma repozitářema a já bych tam mohl říct: porovnej mi třeba tady tohle v téhle knihovně tady s tím v téhle knihovně a on by to pak udělal. Teda v tom případě, že by to bylo všechno dostupný. A teda z toho pohledu by mě zajímalo, kolik se dá jakoby vložit informací do toho knowledge base. Jestli je to třeba objem, já nevím, třeba nějakých dvaceti README, anebo je to omezenější. A pak jestli třeba, i když teoreticky šlo udělat to, co jsem teď tady jako nastínil, že by tam byl ten vnitřní prostor, kde by byly odkazy na všechny ty repozitáře, nebo by je tam měl možná i nainstalovaný, a že by mohl vlastně nad nima dělat cokoliv úkony. A jestli je tam teda jako třeba omezení, že může být v jednom takovém prostoru maximálně určitý počet repozitářů, nebo jestli to omezení není. Takže jenom takhle zatím, abych věděl a já pak doma ještě pak sednu, kouknu a to. Ale tak nějak jsem chtěl toho využít, té procházky, že zatím o tom jenom takhle povídáme.

# ChatGPT:

Ahojky :-) Tak tohle se dá krásně promyslet během procházky. A po ověření oficiální dokumentace mám pro tebe ještě jednu důležitou informaci: Mistral má vedle Knowledge Base také samostatné Libraries, tedy knihovny dokumentů. To je pro tvůj nápad velmi podstatné.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## 1. Kolik dokumentace se tam vejde?

Jsou tu dvě odlišné věci:

Knowledge Base — paměť AI

Uchovává poznatky, pravidla, preference a informace získané z konverzací. Funguje automaticky, ale AI si při každé odpovědi vybírá relevantní záznamy. Není zaručeno, že použije každý z nich.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



Přesný maximální objem v podobě počtu znaků, tokenů nebo README se mi v oficiální dokumentaci nepodařilo ověřit.

Libraries — knihovna dokumentů

Sem můžeš nahrávat celé soubory README, manuály a další dokumentaci. Případně můžeš nechat zaindexovat webové stránky. AI pak může vyhledávat relevantní informace v jejich obsahu.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



# 100

souborů na jednu dávku nahrávání

# 100 MB

maximální velikost jednoho souboru

Počet samotných Libraries není omezen. Celkové používání ale podléhá měsíčnímu limitu zpracování dokumentů, jehož konkrétní velikost závisí na dostupném přídělu.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



Takže tvůj odhad dvaceti README je z hlediska počtu souborů naprosto realistický. A pokud bys chtěl přidat i manuály pro psaní kódu, pravidla testování a architektonickou dokumentaci, početní limit Libraries by tě sám o sobě neomezoval.

## 2. Může se propojit dokumentace s repozitáři?

Ano, a právě tady začíná být tvůj nápad opravdu zajímavý.

Libraries

README, manuály, pravidla, architektonická rozhodnutí

Vibe Code Project

Více repozitářů ze stejného GitHub účtu nebo organizace

Konkrétní programátorský úkol

Prozkoumat kód, porovnat knihovny, spustit testy nebo připravit změnu

Vibe Code Web skutečně umožňuje vytvořit projekt s více GitHub repozitáři stejného vlastníka. Každá relace v projektu pracuje s tímto vymezeným souborem repozitářů.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



Například bys mohl mít jeden projekt pro celou organizaci `simplibs` a v něm připojené jednotlivé knihovny.

Pak bys mohl zadat:

> Porovnej implementaci `normalize_entry_path` v simplibs-path s tím, jak se normalizují cesty v simplibs-file. Zohledni společná pravidla z dokumentace Simplibs. Zatím nic neměň.

Agent by mohl prozkoumat zdrojové kódy obou knihoven a porovnat je.

Jedno důležité omezení: dokumentace potvrzuje existenci obou mechanismů, ale nepotvrzuje, že Vibe Code automaticky prohledá každou Library při každém programátorském úkolu. Přístup k repozitářům a vyhledávání v dokumentaci jsou dvě různé věci. Pokud se nepředávají automaticky, bude potřeba agenta navést, aby příslušnou dokumentaci načetl.

## 3. Kolik repozitářů může mít jeden projekt?

Tohle je dobrá zpráva: oficiální dokumentace říká, že projekt může obsahovat jeden nebo více repozitářů stejného GitHub vlastníka.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



Pevný maximální počet repozitářů na projekt se mi v dostupné dokumentaci nepodařilo potvrdit.

Z toho vyplývá:

- Repozitáře pod jednou organizací `simplibs` můžeš koncepčně seskupit do jednoho projektu.
- Repozitáře pod různými vlastníky vyžadují samostatné projekty.
- Přístup závisí na oprávněních GitHub aplikace Mistralu a na tom, které repozitáře jí povolíš.
- Agent si repozitáře při zahájení relace klonuje do cloudového prostředí. Nejde o jednu trvale nainstalovanou kopii, kterou by měl k dispozici napříč všemi relacemi.&#x20;

  [image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

  Mistral Docs

  +1



To poslední je podstatné: pracovní projekt je trvalejší organizační prostor, ale samotné prostředí pro vykonávání kódu je dočasné.

## 4. Jak bych rozdělil informace pro Simplibs

Já bych neukládal všechno do Knowledge Base. Využil bych každou vrstvu na to, k čemu se hodí nejlépe.

| Vrstva            | Co bych do ní dal                                                |
| ----------------- | ---------------------------------------------------------------- |
| Knowledge Base    | Tvoje pracovní preference, společné zásady a důležitá rozhodnutí |
| Libraries         | README všech knihoven, manuály a technickou dokumentaci          |
| Vibe Code Project | Propojené GitHub repozitáře                                      |
| Jednotlivá relace | Konkrétní úkol, jeho rozsah a očekávaný výsledek                 |

Výhodou je, že když změníš README nebo vydáš novou verzi knihovny, zdroj pravdy zůstane v repozitáři. Dokumentaci v Libraries by pak bylo potřeba odpovídajícím způsobem aktualizovat; automatickou synchronizaci všech README z GitHubu s Libraries nemám potvrzenou.

A na závěr ještě jeden detail: Vibe Code Web má podle oficiální dokumentace ve Free režimu, pokud je funkce pro účet dostupná, limit dvou relací za den. To může být při rozsáhlejší práci důležitější omezení než samotný počet repozitářů.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



Za mě tedy tvůj plán dává smysl. Nemusel bys pokaždé znovu vysvětlovat, jak funguje celý ekosystém Simplibs, a mohl bys nechat AI pracovat nad několika knihovnami současně. Až budeš doma, můžeme nejdřív ověřit dostupnost těchto funkcí ve tvém účtu a potom vybrat nejjednodušší způsob, jak takový prostor sestavit.

# Dotaz:

Super a díky moc, jako je to opravdu jako zajímavě. A při tom počte, že už mám teď nějakých patnáct knihoven a ještě minimálně tři čtyři přiberou, že by se mi pak hodilo nad nima ještě dělat nějaký operace, takže to opravdu vypadá, jako že se mi tam ta cesta otvírá takhle přirozeně na ten další krok. A teda zmínil jsem ten limit dvou relací na den. Co si mám představit pod tou relací? Jak taková relace funguje? Je to chat, kde člověk zadá úkol a ten se tam prostě provádí, je to jakoby jedno vlákno určitého úkolu, anebo je to jako jeden daný úkon, který se nějakým způsobem musí nějakou formou oficiální formulovat? Nebo jak si to mám trošku představit, tu práci?

# ChatGPT:

Ahojky :-) Tohle je naštěstí poměrně jednoduché. Relaci si představ jako jedno pracovní prostředí, ve kterém AI dostane úkol, pracuje na něm a ty s ní můžeš průběžně komunikovat. Není to jeden jednotlivý příkaz ani jedna otázka.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## Jak taková relace funguje

1\. Založíš relaci

Vybereš projekt s repozitáři a zadáš úkol. Třeba porovnání dvou knihoven Simplibs.

2\. AI začne pracovat

Vytvoří si cloudové prostředí, načte repozitáře, prochází soubory, spouští příkazy a případně testy.

3\. Průběžně si povídáte

Můžeš se doptat, upřesnit požadavky nebo zadat další krok. Nemusíš kvůli každému příkazu vytvářet novou relaci.

4\. Výsledek zkontroluješ

AI může vytvořit větev nebo pull request na GitHubu. Ty zkontroluješ změny a rozhodneš, co přijmeš.

Tohle je popsaný pracovní cyklus Vibe Code Web.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## Co tedy znamenají dvě relace denně?

Oficiální dokumentace uvádí pro bezplatný účet dvě relace Vibe Code Web denně, pokud je tato funkce pro daný účet zpřístupněná.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



Důležité je, že se limit nevztahuje na počet zpráv v chatu.

| Situace                                              | Nová relace?                          |
| ---------------------------------------------------- | ------------------------------------- |
| Zadáš úkol při založení relace                       | Ano, tím relace začíná                |
| Požádáš o další kontrolu výsledku                    | Ne, pokud pokračuješ v aktivní relaci |
| Upřesníš zadání nebo pošleš výstup neúspěšného testu | Ne                                    |
| Relace skončí a chceš znovu spustit agenta           | Ano                                   |
| Otevřeš běžnou konverzaci ve Vibe Work               | Není to relace Vibe Code Web          |

Relace může běžet až 24 hodin. Pokud agent čeká na tvoji odpověď, dokumentace uvádí tříhodinový limit nečinnosti. Po ukončení relace se její cloudové pracovní prostředí odstraní, ale vytvořené větve a pull requesty na GitHubu zůstávají. Ukončenou relaci nelze znovu spustit; pro pokračování založíš novou.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



## Co to znamená pro tvých 15–20 knihoven?

Tady bych se toho limitu zatím vůbec nebál. Rozhodující bude, jak si práci zorganizuješ.

Například jednu relaci můžeš využít na komplexní porovnání několika knihoven, místo abys každou kontroloval zvlášť.

Příklad využití jedné relace

- Zkontrolovat společnou strukturu pěti knihoven.
- Porovnat jejich veřejná API a výjimky.
- Prověřit rozdíly v testech.
- Vypsat konkrétní nesrovnalosti včetně názvů souborů.
- Na závěr připravit přehled výsledků bez úprav kódu.

Tohle je příklad zadání, nikoli záruka, že se všechny úkoly vejdou do jedné relace. Záleží na velikosti repozitářů a náročnosti analýzy.

Moje doporučení: pro začátek bych první relaci využil jen k průzkumu — nechal bych agenta zmapovat strukturu knihoven a zjistit, jaké společné vzory a rozdíly mezi nimi skutečně jsou. Nic bych mu zatím nedovoloval měnit.

A ještě jedna dobrá zpráva: když budeš mít jeden projekt s více repozitáři, nemusíš je při každé nové relaci znovu jednotlivě vybírat. Projekt slouží právě k tomu, aby tento rozsah práce zůstal předem nastavený.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs



To je podle mě pro Simplibs mnohem přirozenější způsob práce než otevírat dvacet samostatných chatů a do každého znovu vysvětlovat celý systém.

# Dotaz:

Ještě mě napadlo, jestli tam třeba funguje nějaká jako specializace třeba agentů. Víš, jak se to představuju, že já často řeším zvlášť samotnej kód, často řeším zvlášť pak testy a často řeším zvlášť dokumentaci. Protože když všichni pracujou nad stejným kódem, tak vlastně každá má svý vlastní specifický pravidla a je to lepší si to rozdělit takhle do menších okruhů a vlastně pak ten proces je o to rychlejší. A tedy mě napadlo, jak si takhle, jestli třeba nefunguje něco takovýho, že bych měl prostě jeden nějakej mod, který by věděl všechno vlastně, jak vytvářet testy, a druhej mod, kterej by věděl zase, jak má vypadat dokumentace, a třetí mod by kontroloval kód a to by se pak dalo libovolně spouštět na různé knihovny. Tak mě zajímá tady to, jestli to je něco takového tam funguje nebo to už je něco, co je jakoby v rámci nějakých placených forem AI.

# ChatGPT:

Ahojky :-) Tohle je přesně případ, kdy má smysl oddělit jednotlivé role. A mám pro tebe dobrou zprávu: Mistral takové specializace skutečně podporuje. Dokonce dvěma způsoby — pomocí Skills a specializovaných agentů. Jen je potřeba rozlišit, kde je můžeš používat a zda jsou dostupné v bezplatné verzi.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+2



## 1. Tři specializace pro Simplibs

Představ si, že máš jednou připravená tři pravidla práce:

Code Specialist

Práce se zdrojovým kódem

Zná tvoje konvence, strukturu balíčků, pravidla importů a způsob práce s výjimkami. Kontroluje implementaci a navrhuje co nejmenší nutné změny.

Test Specialist

Testy a ověřování chování

Zná tvoje pravidla pro pytest, strukturu testů, práci s `subtests` a požadavky na testování hraničních případů. Soustředí se na chování, ne na zbytečné změny implementace.

Documentation Specialist

README, API a projektová dokumentace

Zná tvoji strukturu README, pravidla pro dokumentaci veřejného API a způsob, jak popisovat jednotlivé komponenty a jejich účel.

Pak bys například mohl otevřít `simplibs-file`, spustit kontrolu testů a následně stejným způsobem zkontrolovat dokumentaci v `simplibs-path`. Pravidla specializací bys nemusel pokaždé znovu vypisovat.

## 2. Jak se to v Mistralu skutečně jmenuje?

Jsou dvě možnosti, které se hodí k trochu odlišné práci.

Nejvhodnější začátek

## Skills — opakovaně použitelné pracovní postupy

Skill je soubor instrukcí, který popisuje, jak má AI určitý typ práce provádět. Může obsahovat také šablony, příklady a referenční dokumenty.

Například `test-specialist` může definovat postup pro tvorbu testů a `documentation-specialist` postup pro úpravy README.

Skills lze vyvolávat jako pojmenované příkazy; v prostředí Vibe Work se používá označení pomocí `@`, zatímco v CLI se používá `/`.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+2



Výhoda: stejná pravidla můžeš používat opakovaně a nemusíš vytvářet samostatného agenta pro každou činnost.

## Custom agents a subagents — specializovaní pracovníci

Agent může mít vlastní systémové instrukce, povolené nástroje a pravidla schvalování. Subagent je specializovaný pomocník, kterému hlavní agent může delegovat dílčí úkol.

Můžeš mít například pomocníka, který pouze prozkoumá kód, nebo jiného, který zkontroluje připravené změny. Subagenti vracejí hlavnímu agentovi výsledky své práce.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.mistral.ai\&sz=32)

Mistral Docs

+1



Pozor: vlastní subagenti jsou součástí programátorského prostředí Vibe Code. Nelze automaticky předpokládat, že stejnou konfiguraci využije i webový chat.

## 3. Je to zdarma, nebo placené?

Tady je důležité rozlišit jednotlivé funkce.

| Funkce                               | Co víme                                                                             |
| ------------------------------------ | ----------------------------------------------------------------------------------- |
| Skills ve Vibe Work                  | Dokumentace je popisuje pro Vibe Work; dostupnost závisí na přístupu k této funkci. |
| Vlastní instrukce a pracovní postupy | Lze je vytvářet opakovaně použitelným způsobem.                                     |
| Vlastní subagenti ve Vibe Code       | Podporovaní, ale dostupnost Vibe Code a jeho používání závisí na plánu a limitech.  |
| Neomezené spouštění agentů           | Nelze předpokládat zdarma.                                                          |

Mistral oznámil vlastní subagenty a Skills ve Vibe 2.0 jako funkce placených plánů Pro a Team, případně s možností využívat vlastní API klíč. Současná dokumentace už ale popisuje širší sjednocený ekosystém Vibe, takže přesné podmínky pro tvůj bezplatný účet bude potřeba ověřit přímo v aplikaci.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://mistral.ai\&sz=32)

Mistral AI

+1



## 4. Co bych zvolil pro tebe

Začal bych třemi Skills:

- `simplibs-code`
- `simplibs-tests`
- `simplibs-documentation`

Do každého by patřila pouze pravidla příslušné činnosti. Společná pravidla platná pro všechny knihovny by zůstala odděleně, aby se zbytečně neopakovala.

Pak bys mohl přepínat mezi jednotlivými pracovními postupy a používat je nad různými repozitáři. A kdyby ses později rozhodl, že má hlavní agent sám rozdělovat práci mezi několik nezávislých pomocníků, mohl bys přejít k subagentům.

To nejdůležitější: specializované postupy nemusíš vytvářet pro každou knihovnu zvlášť. Můžeš je navrhnout jednou pro celý ekosystém Simplibs a jednotlivé knihovny jim poskytovat jako pracovní kontext.

Až budeš doma, nejprve bych ověřil, zda ve svém účtu vidíš Skills ve Vibe Work. To je nejjednodušší cesta k tomu, co popisuješ, a nemusíme předem řešit složitější programátorskou konfiguraci.

