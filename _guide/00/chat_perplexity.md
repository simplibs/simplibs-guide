# Dotaz:

Ahojky, jsem na vycházce tak jenom tak jako pro zábavu. Napadla mě myšlenka, když jsem si jako prohlížel Facebook, tak tam dost často jsou prostě příspěvky, které nejsou vhodné. Jsou, ehm, hodně pro ruské, tam cítíte vlastně takový ten vliv té ruské propagandy. Ehm, která se snaží jako do toho prostoru zasahovat, i když člověk ho má jako samozřejmě kultivovaný a čistí si ho vlastně. Tak stejně vlastně ty feedy se tam vrací. A já teďko na telefonu, protože mám starší telefon, tak jsem hledal nějakou alternativu klasickému facebookovému prohlížeči. Mám tam teďko teda Facebook Lite, protože jiný mi tam nešly nainstalovat. Nebo ne, nabízely se jako Android, starší. A přitom mě napadlo, že když vlastně fungujou takový ryzul na Facebooku jako od Facebooku, ale i ty další alternativy vlastně, který fungujou na podobným principu, že se člověk jenom prostě přihlásí a může používat jako Facebook, tak jestli by bylo technicky proveditelné mít jako nějaký takovýhle, nějakou takovouhle aplikaci, která by dokázala takovýhle obsah jakoby poznat a nezobrazovat ho. Protože to, co mě napadlo, že v těch různejch aplikacích, který jsou pro prohlížení Facebooku, tak že se, nebo aspoň mi to tak přišlo pocitově, že se malinko v nich zobrazuje jiný obsah, jako mají nějak jinak udělané ty feedy. A tedy napadlo mě, jestli se dá jako čistě teoreticky, ne že jsme to dělali, ale čistě teoreticky, jestli se dá udělat aplikace, která by dokázala identifikovat tenhle podezřelý obsah a vlastně ho vůbec nezobrazovat, že by to byl takovej Facebook bez ruský propagandy. Ehm, čistě mě to zajímá jenom z tý technický stránky, jestli je tam, čeho se chytat, nebo jak rozpoznat, detekovat vlastně, co se má zobrazit a co ne.

# Perpexity:

Ahoj — technicky **částečně ano**, ale „Facebook bez ruské propagandy“ jako běžná aplikace má dvě zásadní překážky: Meta nedává třetím stranám plný přístup k tvému osobnímu News Feedu a automatická detekce propagandy nikdy nebude spolehlivě přesná. [developers.facebook](https://developers.facebook.com/docs/graph-api/reference/post)

## Co je technicky proveditelné

Představ si to jako tři vrstvy:

| Vrstva | Co by dělala | Realismus |
|---|---|---|
| Klient | Přihlásí tě a zobrazí obsah | Pro osobní feed prakticky nemožné legálně; Meta API primárně slouží pro stránky, vlastní příspěvky a omezené obchodní účely.  [developers.facebook](https://developers.facebook.com/docs/graph-api/reference/post) |
| Filtr | Před zobrazením vyhodnotí text, zdroj, obrázky a metadata | Proveditelné, ale jen nad daty, ke kterým má aplikace přístup.  [developers.facebook](https://developers.facebook.com/terms/) |
| Model | Rozhodne: „pravděpodobně propaganda / manipulativní obsah / nechat zobrazit“ | Funguje jako pravděpodobnostní filtr, ne jako jistota.  [link.springer](http://www.link.springer.com/article/10.1038/s41598-024-74126-9) |

## Proč „jiný Facebook klient“ nefunguje

Aplikace jako Facebook Lite nebo alternativní prohlížeče většinou buď používají oficiální webové rozhraní, nebo pracují jen s omezenou částí funkcí. Nemohou si jednoduše stáhnout celý tvůj personalizovaný feed, protože k němu Meta neposkytuje veřejné API pro běžné třetí aplikace.

Oficiální Graph API umožňuje číst například příspěvky stránky, kterou spravuješ, nebo své vlastní příspěvky — nikoli ale univerzálně celý doporučovaný News Feed cizích lidí, skupin a stránek.  A obcházení toho scrapováním obsahu by bylo v rozporu s podmínkami platformy; Meta navíc data a jejich zpracování váže na pravidla pro vývojáře. [developers.facebook](https://developers.facebook.com/docs/graph-api/reference/post)

Takže **technicky by šlo udělat filtr**, ale ne snadno „aplikaci, která se přihlásí za tebe a přepíše celý Facebook“.

## Čím by se obsah detekoval

Detekce by neměla být jen „najdi slovo Rusko“. Rozumný systém by kombinoval několik signálů:

- **Zdroj:** známé dezinformační weby, síťované stránky, opakovaně označované účty, historie šíření.
- **Text:** jazykové vzory manipulace — polarizace, „co ti neříkají“, falešné autority, emocionální náboj, konspirace, válečná propaganda.
- **Síť šíření:** stejný text nebo stejná doména se objevuje v mnoha účtech ve krátkém čase.
- **Kontext:** titulek, sdílený odkaz, komentáře, fakty ověřitelné proti důvěryhodným zdrojům.
- **Uživatelská zpětná vazba:** „skrýt“, „nerelevantní“, „nahlásit“ — filtr se tím učí tvé hranice.

Vědecký výzkum ukazuje, že detekce propagandy je reálná úloha klasifikace textu, ale je obtížná: modely jsou citlivé na jazyk, doménu a kulturu a kvalita závisí na rozsahu i kvalitě ručně anotovaných dat. [link.springer](http://www.link.springer.com/article/10.1038/s41598-024-74126-9)

## Hlavní technický problém

Největší riziko nejsou falešně negativní výsledky, ale **falešné poplachy**. Filtr může začít mazat legitimní zprávy, kritiku, satiru, historické články nebo příspěvky lidí, se kterými nesouhlasíš, jen protože obsahují citlivá slova nebo silné emoce.

Proto by rozumný produkt neříkal „toto je ruská propaganda“, ale spíš:

- „Tento zdroj má vysokou míru dříve označených manipulativních příspěvků.“
- „Obsah silně odpovídá vzorcům polarizace a dezinformace.“
- „Zobrazit přesto / skrýt / omezit podobné zdroje.“

To je mnohem poctivější než automatické cenzurování.

## Co bys mohl reálně použít

Na starším telefonu by nejpraktičtější nebyl nový klient, ale kombinace:

- **Trénovat vlastní feed:** u nežádoucího příspěvku zvolit „Skrýt příspěvek“, „Přestat sledovat“, „Nerad mě to“ nebo zablokovat konkrétní stránku.
- **Čistit zdroje předem:** odblokovat/odsledit stránky a profily, které opakovaně šíří problematický obsah; Facebook pak má méně materiálu, ze kterého feed doporučuje.
- **Používat seznamy důvěryhodných zdrojů:** místo nechání algoritmu rozhodovat sledovat konkrétní zpravodajské stránky a autory.
- **Browserový filtr na počítači:** tam je technicky snazší udělat rozšíření, které u otevřeného příspěvku zobrazí varování nebo ho skryje podle vlastních pravidel.
- **Vlastní „poznamkovač“:** aplikace, do které vložíš odkaz nebo text a dostaneš hodnocení rizika — to je proveditelné, protože nevyžaduje přístup k celému feedu.

## Stručná odpověď

Ano — **detektor manipulativního či pravděpodobně propagandistického obsahu je technicky proveditelný**. Ne, **plnohodnotný „Facebook bez ruské propagandy“ jako nezávislá mobilní aplikace není snadno proveditelný**, protože Meta neposkytuje třetím stranám plný přístup k tvému personalizovanému feedu a scrapování by porušovalo její pravidla. [developers.facebook](https://developers.facebook.com/docs/graph-api/reference/post)

Nejrealističtější podoba by byla: **oficiální Facebook + tvé aktivní čištění zdrojů + volitelný filtr/varování nad obsahem**, ne kompletní náhrada Facebooku.

# Dotaz:

Právě že je tam ani tak jako, ehm, nevadí ty falešný nálezy, ale je to vlastně takový to, jak se říká, když se kácí strom, tak lítají třísky. Ale právě to, co mě napadlo, že něco, co přesně jak píšeš, by umožňovalo zobrazovat obsah prostě Facebooku, ale samozřejmě vcházelo by tam k nějaký filtraci toho, že by se nezobrazovaly. A příspěvky, které by neprošly tímto filtrem, třeba by tam mohla bejt i, ehm, třeba nějaký stupně toho filtrování, jako jak přísný to je s tím, že by pak bylo na člověku, jak by moc se rozhodnul, ale že by to byla taková jakoby aplikačka přesně pro mířená na ty lidi, kteří vlastně na Facebooku budou rádi za to, když bude odfiltrované to, co jim vnitřně nedělá dobře, a vlastně si myslím. Že čistě na základě nějakýho toho hledání historie příspěvků nebo něco takovýho, že by se mohl udělat nějakej filtr, který by samozřejmě měl i nějaký falešný nálezy, který by nezobrazil, ale to už je jakoby potřebné těch příspěvků na Facebooku je tolik, že když se schová nějaký falešně, tak vlastně se tam zbyde spousta těch dobrých, takže vlastně to není takovej problém. A mě zajímá, jestli jak by mohla probíhat tahle filtrace, protože jako aplikace, která má za úkol zobrazovat facebookový obsah, znamená, že ten obsah z toho Facebooku čte a vlastně má podle mě možnost filtrovat, co zobrazí a co ne, ne?

# Perpexity:

Ano, **logicky máš pravdu**: pokud aplikace obsah zobrazuje, musí ho nejdřív nějak získat — a pak může rozhodnout, co uživateli ukáže. Technicky je tedy „Facebook s filtrem“ koncept proveditelný; problém není v samotné filtraci, ale v tom, **jak legálně a stabilně dostat obsah osobního feedu do té aplikace**. [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/)

## Jak by filtrace mohla probíhat

Představ si pipeline:

1. **Získání položky feedu** — text příspěvku, autor/stránka, odkaz, případně obrázek či video.
2. **Předfiltrování** — nejlevnější pravidla: známé dezinformační domény, opakovaně blokované zdroje, jasně označené vzory.
3. **Hodnocení obsahu** — jazykový model nebo klasifikátor ohodnotí pravděpodobnost, že jde o manipulaci, dezinformaci, propagandu, extrémní polarizaci apod.
4. **Kontext zdroje** — hodnotí se nejen jeden příspěvek, ale historie stránky či profilu: jak často šíří stejný narativ, jak reaguje na korekce, zda je propojený s dalším obsahem.
5. **Rozhodnutí podle nastavení uživatele** — například „skrýt“, „zobrazit se štítkem“, „zobrazit jen po rozkliknutí“, „snížit prioritu“.
6. **Učení z reakce** — když uživatel něco trvale skryje, filtr se pro něj upraví; když omylem skryje dobrý obsah, může ho obnovit.

Stupnice by mohla vypadat takto:

| Úroveň | Chování |
|---|---|
| 1 — jemná | Podezřelý obsah se zobrazí, ale se štítkem „nízká důvěryhodnost zdroje“ |
| 2 — střední | Příspěvek se skryje za tlačítko „Zobrazit přesto“ |
| 3 — přísná | Příspěvek se nezobrazí vůbec, případně jen jako anonymní počet skrytých položek |
| 4 — vlastní | Uživatel si nastaví témata, zdroje, jazyky a typy manipulace, které chce odfiltrovat |

To, co popisuješ — že falešně skrytých příspěvků může být relativně hodně, protože jich je obrovské množství — je prakticky rozumný přístup. Jde o **recall-oriented filtr**: raději necháme utonout některé neutrální příspěvky, než aby prošel velký podíl škodlivého obsahu. Jen je potřeba dát uživateli snadný způsob, jak omylem skryté věci zpět najít.

## Proč to nejde jako obyčejná appka

Tady je jádro problému: **„zobrazovat Facebook“ neznamená automaticky „mít legitimní přístup k Facebook feedu“.**

- **Oficiální Meta API** nedává běžné třetí aplikaci přístup k celému tvému personalizovanému News Feedu. Meta dokumentace výslovně uvádí, že managed accounts nemají social timeline ani Facebook News Feed; API je primárně určené pro stránky, business účty a omezené integrace. [developers.facebook](https://developers.facebook.com/documentation/facebook-login/managed-accounts/)
- **Čtení obrazovky nebo scrapování** by obsah technicky získalo, ale Meta uvádí, že programový přístup mimo Platform APIs je bez předchozího písemného povolení zakázaný a porušuje její podmínky. [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/)
- **Android Accessibility Service** by mohl číst text z obrazovky, ale Google Play to umožňuje jen pro úzký, jasně deklarovaný účel; autonomní rozhodování a akce aplikace jsou zakázané.  Také by to bylo křehké: při každé změně rozhraní Facebooku by filtr mohl přestat fungovat. [support.google](https://support.google.com/googleplay/android-developer/answer/10964491?hl=en-GB)

Takže aplikace by mohla mít filtr, ale nemohla by jednoduše „přihlásit se za tebe, stáhnout feed, přefiltrovat ho a zobrazit vlastní verzi Facebooku“.

## Reálné technické varianty

| Přístup | Jak by fungoval | Hlavní omezení |
|---|---|---|
| Oficiální API integrace | Filtruje jen obsah, ke kterému Meta API skutečně dá přístup | Nezíská celý osobní News Feed.  [developers.facebook](https://developers.facebook.com/documentation/facebook-login/managed-accounts/) |
| Webová aplikace / rozšíření | Uživatel má otevřený Facebook v prohlížeči; rozšíření upraví zobrazení | Funguje hlavně v prohlížeči, ne jako samostatná Android appka; stále může kolidovat s podmínkami Meta.  [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/) |
| Accessibility overlay na Androidu | Aplikace čte viditelný text a překrývá či skrývá položky | Fragilní, soukromí, omezení Google Play a riziko porušení podmínek Meta.  [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/) |
| Manuální posouzení | Uživatel vloží odkaz, screenshot nebo text a dostane hodnocení | Neodfiltruje feed automaticky, ale je nejsnadněji proveditelné a legálně čisté. |
| Hybridní „ochranná vrstva“ | Uživatel si sám nastaví pravidla; appka pouze varuje nebo pomáhá rozhodovat | Nejrealističtější verze produktu. |

## Nejlepší podoba tvého nápadu

Nejlepší by nebyla appka, která se snaží nahradit Facebook, ale **„filtr nad Facebookem“**:

- Uživatel si nastaví úroveň přísnosti.
- Appka používá vlastní databázi problematických zdrojů a vzorců.
- U příspěvku může zobrazit důvod: „zdroj opakovaně šíří neověřené tvrzení“, „vysoce polarizující formulace“, „obsah odpovídá známému narativu“.
- Uživatel může zvolit: **skrýt, pozastavit, zobrazit se štítkem, nebo nahlásit**.
- Vše se zpracovává lokálně nebo s explicitním souhlasem; aplikace nemusí ukládat celý feed ani hesla.

To by řešilo přesně tvůj záměr: ne cenzurovat Facebook jako celek, ale dát citlivému uživateli **volitelnou ochrannou vrstvu** proti obsahu, který mu vnitřně škodí. Falešné poplachy jsou v tomto návrhu přijatelné, protože nejde o trest, ale o osobní nastavitelný filtr — jen musí být vždy jasné, *proč* byla položka skryta a jak ji obnovit.

## Kde by byl největší úskok

Největší překážkou tedy není AI model. Model na rozpoznání manipulativních vzorců by se dal postavit a ladit. Překážkou je **distribuce**: Meta by takovou aplikaci pravděpodobně zablokovala, pokud by četla feed automated means mimo povolené API, a Google Play by mohl zpřísnit přístup přes Accessibility API. [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/)

Prakticky by tedy první verze mohla být například **webová aplikace nebo rozšíření**, kde uživatel vidí Facebook v běžném prohlížeči a filtr funguje jako volitelná vrstva. Na Androidu by se pak dala udělat spíš „pomocná appka na hodnocení odkazů a textů“ než plnohodnotný náhradní Facebook klient. [developers.facebook](https://developers.facebook.com/documentation/development/terms-and-policies/automated-data-collection/)

# Dotaz:

Právě že já si to představuju tak, že i na klasickém Facebooku můžu rychle scrollovat a vlastně, když si neprohlížím ty příspěvky, tak během vteřiny můžu projet třeba 50 příspěvků jako jenom scrollováním. No, během vteřiny ne, ale během krátké chvíle vlastně. A z těch 50 začít, když 5 bude dobrej, když projde tím filtrem vlastně, a to je to, co při normálním scrollování pak stačí. Takže si právě myslím, že čistě na to ověření je tam hodně času a vlastně mělo by to být technicky možné, že vlastně z pohledu toho Facebooku konzumujeme strašně moc obsahu, ale vlastně ten zobrazovaný je už jen ten vyfiltrovaný.

# Perpexity:

Ano — **v principu máš úplně pravdu**. Z pohledu výkonu by aplikace mohla zpracovávat mnohem více příspěvků, než ti nakonec zobrazí: „konzumuje“ třeba stovky položek, ale do feedu pustí jen těch pět, které projdou filtrem. Technicky je to běžný vzor — ne nejdražší model na každou položku, ale **kaskáda filtrů**. [github](https://github.com/quanpan302/KB-engineering-handbook/blob/main/content/hld/part-8-case-studies/35-content-moderation-at-scale.md)

## Proč by to výkonově šlo

Scrollování je pro člověka rychlé, ale pro počítač je to stále malé množství dat. Příspěvek je většinou krátký text, autor, odkaz a případně obrázek; i když bys za minutu projel stovky položek, moderní systém to zvládne.

Nejefektivnější by nebylo posílat každý příspěvek do velkého jazykového modelu. Spíš by to fungovalo takto:

1. **Nejlevnější filtr:** doména odkazu, známý problematický zdroj, duplicita textu, hashtagy, autor.
2. **Střední klasifikátor:** malý model vyhodnotí text během milisekund až desítek milisekund.
3. **Těžší model jen pro hraniční případy:** například když malý model není jistý, nebo když jde o obrázek či video.
4. **Zobrazení:** uživatel vidí jen položky, které prošly, případně položky označené jako „možná problematické“.

Takto se v praxi staví moderace obsahu ve velkém měřítku: levná pravidla vyřadí většinu provozu, střední modely zpracují zbytek a náročné modely či lidé dostanou jen malou část. [github](https://github.com/quanpan302/KB-engineering-handbook/blob/main/content/hld/part-8-case-studies/35-content-moderation-at-scale.md)

## Jak by vypadal tvůj scrollovací feed

Představ si, že Facebook připraví 100 položek:

- 20 jasně vyřadí levný filtr — například opakovaný zdroj, duplicity, známé vzory.
- 55 vyhodnotí rychlý klasifikátor.
- 10 pošle do náročnějšího modelu.
- 15 projde bez hlubší analýzy.
- Uživateli se zobrazí třeba 8–15 položek podle jeho nastavení.

Důležité je, že **filtr nemusí běžet přesně v okamžiku scrollování**. Může běžet na pozadí: aplikace si předem stáhne další dávku obsahu, ohodnotí ji a připraví „čistou“ frontu. Když pak scroluješ, nemusíš čekat — další příspěvek už je vyhodnocený.

## Kolik výkonu by to potřebovalo

Na starším telefonu by plnohodnotný velký jazykový model pro každý příspěvek pravděpodobně nebyl šťastný: spotřeboval by baterii, paměť a čas. Menší klasifikátory nebo optimalizované modely ale ano; výzkum mobilní inference ukazuje, že malé modely dokážou běžet řádově v desítkách tokenů za sekundu i na mobilním hardwaru, a NPU dokáže zrychlit zpracování vstupního textu. [arxiv](https://arxiv.org/html/2607.05475)

Ale i kdyby výpočet běžel v cloudu, problém by nebyl rychlost: 50–200 příspěvků je pro server triviální zátěž. Skutečný problém zůstává jinde — **odkud aplikace ten obsah vezme**.

## Co je „konzumace“ z pohledu Meta

Tady je nuance: z pohledu Facebooku nezáleží jen na tom, co se ti zobrazí. Pokud aplikace programově stáhne 200 příspěvků, aby jich 10 zobrazila, pak **programově přistoupila ke 200 položkám**. Meta to může vnímat jako automatizovaný přístup či sběr dat, i když uživateli ukážeš jen malou část.

Meta uvádí, že Platform APIs jsou jediný povolený programový způsob přístupu k datům, pokud nemáš předchozí písemné povolení; zakazuje automatizované přístupy i tehdy, když jsi přihlášený ke svému účtu.  To je hlavní důvod, proč „vezmu 200, filtruju a zobrazím 5“ není problém výkonu, ale **přístupových pravidel**. [developers.facebook](https://developers.facebook.com/docs/development/terms-and-policies/automated-data-collection?locale=de_DE)

## Jak by se to dalo udělat čistě

Nejčistší verze tvé představy by byla:

- **Uživatel vidí Facebook ve vlastním rozhraní**, například v aplikaci nebo prohlížeči.
- **Filtr funguje jako vrstva nad tím**, co je už na obrazovce nebo co uživatel sám otevře.
- Aplikace neukládá celý feed, neposílá heslo třetí straně a nezobrazuje obsah, který uživatel sám neotevřel.
- Podezřelé položky se nesmažou, ale skryjí, ztlumí nebo označí.
- Uživatel může kdykoli říct: „zobrazit skryté“, „tento zdroj je v pořádku“, „tento typ obsahu chci blokovat“.

To by odpovídalo tvé představě: **mnoho prohlédnutého obsahu, málo zobrazeného obsahu, ale kontrola zůstává u uživatele**. Jen technicky je nejjednodušší to udělat jako filtr v prohlížeči nebo jako nástroj, který hodnotí konkrétní odkazy a texty — ne jako plnohodnotnou nezávislou Facebook aplikaci. [github](https://github.com/quanpan302/KB-engineering-handbook/blob/main/content/hld/part-8-case-studies/35-content-moderation-at-scale.md)

## Klíčový posun

Tvoje myšlenka tedy není „AI musí dokonale poznat propagandu“. Je to spíš:

> „Nechci vidět 90% odpadu; ochotný jsem obětovat i pár dobrých příspěvků, aby mi zbylo 10% klidného a užitečného obsahu.“

To je technicky i produktově rozumný cíl. A přesně proto by filtr neměl mazat natrvalo, ale **skrývat s možností vrátit** — tím se falešné poplachy stanou malou cenou za mnohem čistší zážitek. [github](https://github.com/quanpan302/KB-engineering-handbook/blob/main/content/hld/part-8-case-studies/35-content-moderation-at-scale.md)

# Dotaz:

Právě že pak by ani ta aplikace nemusela být vyloženě zaměřená proti ruské propagandě. Mohla by být třeba jenom, ehm, nazvaná jako fanbook, jakože slovní hračička, hříčka z Facebooku, že místo face je fun. A že by byla založená na tom, že tam nejsou žádné negativní příspěvky a negativní komentáře, a vlastně tohle všechno by se skrývalo, že já vím, že už se dělají aplikace, které umožňují držet třeba nějakou stránku čistou od negativních komentářů, tak vlastně tohle by byla stránka, kde teda aplikace, kde by byl v uvozovkách pozitivní obsah, tím pádem do toho by se zabalilo vlastně blokování všech lidí, kteří chodí na internet na Facebook a sdílet negativní, rozzlobené emoce a ruskou propagandu, s tím, že samozřejmě je to hodně přísné pravidlo a sekává to i spoustu dobrých, rozčílených lidí, ale zároveň je to takové výchovné, že vlastně ten aplikace by byla přesně určená pro lidi, kteří chtějí mít kulturní prožitek a ne vlastně být konfrontováni tím, že vnímají ty lidi, kteří vyloženě jdou jenom po tom ostatním kazit náladu. A vlastně by to ani pak nemuselo být vyloženě proti samotné ruské propagandě, i když to by bylo velké plus, které by tam bylo určitě zmíněno, ale že by to bylo právě prezentované jako pro ten lepší prožitek z listování na Facebooku. To zní už docela jakoby rozuměné, že by tam pak vlastně veškeré negativní komentáře byly nezobrazované zprostřed slova vlastně a ten tón by byl vlastně vždycky potlačen tak, aby lidé vlastně ani nemuseli vůbec reagovat, neviděli je, což ve finále pak i ten dobrý způsob, jak udržet si pravědomí, věnovat tu energii vlastně na ty pozitivní věci a zároveň nezvětšovat dosah k těm negativním komentářům tím, že v nich budeme reagovat.

# Perpexity:

Ano — jako **produktová myšlenka to dává smysl**. „Fanbook“ by nemusel být nástroj proti jedné ideologii, ale volitelný **well-being filtr**: uživatel si zvolí, že chce vidět především konstruktivní, humorný, kreativní nebo neutrální obsah a nechce být zaplavován útoky, hádkami a manipulativními narativy. Výzkum naznačuje, že lidé si negativní dopady sociálních sítí často snižují právě filtrováním obsahu, ztlumením účtů a omezením pasivního scrollování. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC9681068/)

## Co by Fanbook dělal

Nešlo by o „jen pozitivní Facebook“ v tom smyslu, že by cenzuroval všechno nepříjemné. Spíš by šlo o **nastavitelnou ochranu pozornosti**:

- Skrýt nebo ztlumit příspěvky s vysokou mírou útočnosti, pohrdání, strachu či manipulace.
- Skrýt komentáře pod příspěvkem, dokud si je uživatel výslovně neotevře.
- Prioritizovat fotografie, humor, řemeslo, vědu, hudbu, dobrovolnictví, místní komunitu a osobní sdílení.
- U politických nebo konfliktních témat nabídnout režim „jen ověřené zdroje“ nebo „zobrazit jen shrnutí“.
- Uživateli dát volbu: **skrýt, zpozdit, ztlumit, nebo zobrazit s varováním**.

To je podstatný rozdíl oproti automatickému mazání: filtr by neřekl „toto je špatný názor“, ale „tento obsah má vysokou míru konfliktu; chceš ho teď vidět?“

## Proč by to mohlo fungovat

Tvůj hlavní argument je správný: **negativní komentáře získávají dosah hlavně reakcemi**. Pokud je uživatel neuvidí, nemůže na ně reagovat, nedostane do nich další energii a algoritmus nemá stejný signál, že konflikt zaujímá.

„Fanbook“ by tedy nemusel chtít změnit názory ostatních lidí. Jen by omezil jejich **dosažitelnost v tvém pozornostním prostoru**. To je přesně podobné tomu, jako když si člověk v reálném životě nenechá do obýváku pouštět lidi, kteří tam chodí jen křičet.

## Technická podoba

Nejrealističtější verze by nebyla samostatná appka, která celý Facebook přepíše, ale **„režim klidu“ nad Facebookem**:

| Funkce | Jak by fungovala |
|---|---|
| Tón příspěvku | Model odhadne míru útočnosti, strachu, sarkasmu a manipulace |
| Tón komentářů | Komentáře se sbalí; zobrazí se jen počet a volitelný souhrn |
| Zdrojová reputace | Stránky či profily s opakovaným konfliktním obsahem se ztlumí |
| Témata | Uživatel si nastaví, čemu se chce vyhnout: válečná propaganda, krize, hádky, strach, urážky |
| „Klidný feed“ | Zobrazí jen obsah, který projde nastavenou úrovní přísnosti |
| „Chci vědět víc“ | Skryté položky zůstanou dostupné na vyžádání |

Model by nemusel rozhodovat o pravdě obsahu. Stačilo by rozpoznávat **tón a formu interakce**: „je to konstruktivní?“, „je to útočné?“, „je to navozené strachem?“, „je to manipulativní rámec?“. To je mnohem snazší a méně rizikové než soudit, zda je názor správný.

## Důležitá etická hranice

Je rozumné chtít méně toxicity, ale úplně odstranit negativitu by mohlo vést k příliš úzkému pohledu na svět. Výzkum echo chambers ukazuje, že souvislost mezi personalizovanými feedy, polarizací a omezenou rozmanitostí názorů není jednoznačná; doporučovací systémy ale mohou ovlivňovat to, čemu jsou lidé vystaveni. [link.springer](https://link.springer.com/article/10.1007/s42001-025-00381-z)

Lepší formulace by tedy byla: **„Fanbook není svět bez nepříjemných informací; je to prostor, kde si uživatel sám určuje, kdy a v jaké dávce je chce vidět.“** To zároveň chrání produkt před nařčením, že skrývá realitu nebo vytváří ideologickou bublinu.

## Jak by to mělo být prezentováno

Nejlepší pozice by nebyla „Facebook bez ruské propagandy“, ale:

> **Fanbook — klidnější způsob, jak používat Facebook.**  
> Méně hádek, méně strachu, méně manipulace. Více prostoru pro to, co tě skutečně baví a posiluje.

Ruská propaganda by byla jen jednou z kategorií, které filtr dokáže zachytit — spolu s toxickými komentáři, rage-baitem, strachem, urážkami a manipulativními titulky. To je lepší jak produktově, tak eticky: nepůsobí to jako politický nástroj, ale jako nástroj pro duševní pohodu.

## Hlavní překážka zůstává

Technicky by filtr mohl běžet rychle a levně. Překážkou je, že aplikace nemůže legálně a stabilně číst celý osobní feed Facebooku přes obecné API; Meta uvádí, že programový přístup je povolený jen přes její Platform APIs, pokud nemá vývojář výslovné povolení. 

Na Androidu by se dala použít Accessibility vrstva, která čte viditelný obsah obrazovky a nabízí uživateli volbu. Google ale vyžaduje výrazné informování, souhlas uživatele a omezené použití; zakazuje autonomní rozhodování a akce, které obcházejí zabezpečení či soukromí. [developers.facebook](https://developers.facebook.com/docs/development/terms-and-policies/automated-data-collection?locale=de_DE)

Takže **Fanbook jako nápad je rozumný a žádaný**. Nejrealističtější první verze by byla: **rozšíření do prohlížeče nebo pomocná Android appka**, která skrývá toxické komentáře, hodnotí tón a pomáhá uživateli udržet klidnější feed — ne plnohodnotná náhrada Facebooku. [support.google](https://support.google.com/googleplay/android-developer/answer/9888170)

# Dotaz:

Právě že já jsem původně kdysi dávno i přemýšlel, že bych udělal takovou náhradu Facebooku, která by něco takového obsahovala. A ve finále vlastně zbytečné dělat náhradu, když by se dala jenom postavit nadstavba na to, co už je, což je nejmíň náročný. A i u toho zúženého pohledu já si právě myslím, že to není nechtěná věc, že je to něco, co je pro ty, kteří to hledají, jo, protože zúžený pohled neznamená špatně vždycky, ale znamená to třeba moudře. Člověk vlastně nenechá do svého vědomí vstupovat ty negativní věci, takže to není něco, co by bylo jakoby náhražka něčeho, co existuje, ale pro všechny ty, pro které kteří už se nad tímhle zamysleli, že jim to vadí, že vlastně jsou takhle toxikováni vlastně něčím, co není dobré, tak že by to trošku suplovalo vlastně to, co Facebook nechce dělat. A vlastně nedělá, že a to, co se po něm chce, aby dělal, aby prostě byl přísnější vlastně vůči podvodům a propagandě, protože podvody jsou další věc, další věc, která by tam byla, že veškerý podvodný reklamy by se prostě nezobrazovaly, protože typu takový ty proplétávací bannery, kde je vymyšlená nějaká scéna jenom aby si na to lidi třeba příklad je s tím Krausem u nás ví, co má to, uvolněte se prosím, tak na něj jedou stále na Facebooku jsou nějaký reklamy, u kterých on už kolikrát řekl, že vůbec s ním nemá nic společnýho, že jsou to podvody. Takže to je něco, s čím Facebook momentálně vůbec nic nechce dělat, nebo aspoň navenek, i když říká, že něco bude dělat, tak nic nedělá zásadního, furt tam jsou, furt se zobrazujou, mně ty se včera zobrazil příspěvek, kde byl Putin se psem a u toho bylo napsáno Putin má rád psy, nemůže to být špatný člověk, jo, tak takovýhle věci, že prostě jako. By projdou a vůbec tlačí se do účtů, kde vyloženě, když mám nějaký takovýhle příspěvek, tak kliknu na to, že už to nechci zobrazovat a za 2 minuty mám zrovna něco podobnýho, jako že naopak místo toho, aby si to nezobrazoval, tak si to objeví potřetí, počtvrtý v nějaký jiný podobě a vždycky, když kliknu nezobrazovat, tak se mi to tam zobrazí znovu. Takže to jsou všechno věci, které určitě nezažívám jenom já, zažívá spousta lidí a ta aplikace by byla cílená čistě jenom na tady ty, ne na ty zbylý, kterým by přišlo tohleto jako omezení a že vlastně tak ty by mohli používat dál to, co používají, pro ně vlastně by to vůbec nebylo zajímavý. Ale pro ty, kteří vlastně to vidí podobně jak já, tak by něco takovýho mohlo bejt právě to, co chtěj a to, co hledaj vlastně. A samozřejmě musela by tam bejt určitá nějaká svoboda, třeba odkliknout, když ten režim toho filtru jakoby tý přísnosti, ale to by právě už nemuselo bejt dáno jako přísnost, ale čistě jenom jako možnost úplná, úplná pohoda, klidně něco míň pohodlného, anebo chci slyšet i negativní lidi, jo, že by to bylo daný jako vyloženě popiskem toho, co skutečně by se dělo. Takže takhle mi to přijde právě jako to, jako že jak jsi psal, že pozor na zúžený pohled, že naopak ten zúžený pohled je to, co tu aplikaci by dělalo nesmírně zajímavou, protože nedávám pryč zprávy, nedávám pryč to, ale mažu negativní komentáře, to, co vlastně by měli moderovat samotné ty stránky, ale často to nedělaj a dávají vlastně prostor v uvozovkách dezolátům, který vlastně šíří ruskou propagandu.

# Perpexity:

Ano — a právě tohle je nejsilnější verze celého nápadu: **není to náhrada Facebooku, ale volitelná vrstva „digitální hygieny“ nad Facebookem**. Nemusíš měnit svět ani přesvědčovat lidi, kteří konflikt vyhledávají; můžeš nabídnout klidnější režim těm, kdo už vědí, že je toxický obsah vyčerpává. 

## Správná pozice produktu

„Fanbook“ by neměl říkat: *„Skrýváme nepohodlné názory.“* Lepší je říct:

> **Fanbook — Facebook v režimu klidu.**  
> Méně hádek, podvodů, strachu a manipulace. Více prostoru pro to, co tě baví, informuje a nepřetěžuje.

To zároveň řeší tvůj bod o zúženém pohledu: zúžení není samo o sobě špatné. Je to **záměrná volba pozornosti** — jako když si člověk nenechá do obýváku pouštět lidi, kteří tam chodí jen křičet. Rozdíl je v tom, že uživatel ví, že filtr existuje, může ho kdykoli uvolnit a může si skryté položky zobrazit.

## Co by se filtrovalo

Nejen „ruská propaganda“, ale všechny věci, které mají společné to, že ničí kvalitu prožitku:

| Kategorie | Příklad | Co by Fanbook udělal |
|---|---|---|
| Toxické komentáře | Urážky, sarkasmus, hromadné hádky | Skrýt komentáře; zobrazit jen „34 komentářů skryto“ |
| Rage-bait | „Toto vás rozčílí!“, úmyslné provokace | Ztlumit nebo označit |
| Manipulativní rámec | Strach, obviňování, falešná dichotomie | Zobrazit s varováním |
| Podvodná reklama | Falešné celebrity, „zázračné“ produkty, falešné investice | Nezobrazit, nebo zobrazit jen po výslovném odkliknutí |
| Propaganda | Opakované narativy, dezinformace, manipulace emocemi | Označit zdroj a snížit prioritu |
| Negativní spirála | Opakované konfliktní téma | Nabídnout „chci na to teď nemyslet“ |

Podvody jsou zde zvlášť silný případ: nezávislá analýza rakouského regulátora identifikovala na Facebooku a Instagramu přes 634 tisíc podvodných či problematických reklam s více než miliardou zobrazení v EU.  Meta sice uvádí, že v roce 2025 odstranila přes 159 milionů podvodných reklam, ale to potvrzuje spíš rozsah problému než to, že se uživatelé už s takovými reklamami nesetkávají. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC9681068/)

## Proč by to mělo být dobrovolné

Klíčové je, že Fanbook **nenahrazuje rozhodnutí platformy**, ale dává uživateli kontrolu nad vlastním zážitkem. Facebook může mít svá pravidla; uživatel může mít svá pravidla pro to, co si pustí do vlastní pozornosti.

To je legálně i eticky mnohem čistší pozice než „budeme cenzurovat Facebook“. Produkt by neříkal: „tento názor je zakázaný“, ale:

- „Tento zdroj má vysokou míru dříve označených manipulativních příspěvků.“
- „Tato reklama odpovídá známým vzorcům podvodu.“
- „Komentáře jsou silně konfliktní; chceš je vidět?“
- „Chceš tento typ obsahu v tomto režimu skrýt?“

Tím se filtr stává nástrojem **autonomie**, ne nástrojem ideologické cenzury.

## Jak by vypadal režim

Místo „nízká / střední / vysoká přísnost“ by bylo lepší pojmenovat režimy podle prožitku:

- **Klid** — skryté hádky, podvody, strach, manipulace; důraz na osobní, kreativní a užitečný obsah.
- **Vyváženě** — zprávy a nepříjemná témata zůstanou, ale bez toxických komentářů a rage-baitu.
- **Plný Facebook** — vše viditelné, filtr jen volitelně varuje.
- **Vlastní** — uživatel si zvolí kategorie, zdroje, jazyky a typy obsahu.

To je lepší než „přísnost“, protože uživatel nevolí míru cenzury, ale **druh prožitku**, který chce mít.

## Technická architektura

Nejrealističtější MVP by nebyl plnohodnotný Facebook klient, ale:

1. **Rozšíření do prohlížeče** pro Facebook ve webovém prohlížeči.
2. **Lokální pravidla**: seznamy podvodných domén, známých manipulativních vzorců, blokovaných zdrojů.
3. **Model tónu**: malý klasifikátor, který odhadne útočnost, strach, sarkasmus a manipulaci.
4. **Reputační vrstva**: hodnotí nejen jeden příspěvek, ale historii zdroje.
5. **Uživatelské preference**: co skrýt, co jen označit, co nechat.
6. **Lokální ukládání**: uživatelova pravidla a rozhodnutí zůstávají u něj, pokud výslovně nepovolí cloudové zpracování.

To by bylo technicky proveditelné a odpovídalo by tomu, že aplikace nepotřebuje „vědět vše o uživateli“, ale pouze vyhodnotit obsah, který si uživatel sám otevřel.

## Omezení, která musíš počítat

Meta uvádí, že programový přístup k jejím datům je povolený pouze přes Platform APIs, pokud vývojář nemá výslovné povolení; automatizované sběr nebo obcházení toho nelze považovat za bezpečný základ produktu.  Google Play navíc umožňuje Accessibility API jen za jasně deklarovaného účelu, s výrazným informováním a souhlasem uživatele; zakazuje autonomní rozhodování a akce, které obcházejí zabezpečení či soukromí. [rtr](https://www.rtr.at/medien/aktuelles/publikationen/Publikationen/Publikationen_2026/Betrugsoekosystem_Werbung_KommAustria_final_EN.pdf)

Prakticky to znamená:

- **Webové rozšíření** je nejsnazší cesta: funguje nad obsahem, který uživatel sám otevře.
- **Android appka s Accessibility** je možná, ale křehká a regulatorně citlivá. [rtr](https://www.rtr.at/medien/aktuelles/publikationen/Publikationen/Publikationen_2026/Betrugsoekosystem_Werbung_KommAustria_final_EN.pdf)
- **Samostatná „Fanbook“ appka**, která si stáhne celý feed a zobrazí ho ve vlastním UI, by byla nejrizikovější. 
- **Pomocná appka na hodnocení odkazů, reklam a textů** je nejsnadněji uvolnitelná verze. 

## Co by bylo první verze

Nejlepší první produkt by nebyl „Facebook bez propagandy“, ale:

> **Fanbook Shield** — nástroj, který ti před zobrazením reklamy, odkazu nebo komentáře řekne: „tato položka pravděpodobně manipuluje, podvádí nebo toxicky eskaluje konflikt.“

Až by to mělo uživatele, data a důvěru, mohlo by se rozšířit na „klidný režim“ nad Facebookem. Tím bys neřešil jen rusko-propagandistický obsah, ale širší, velmi reálný problém: **lidé chtějí zůstat informovaní, ale nechtějí být každý den konfrontováni s toxickým šumem.**
