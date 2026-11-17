# Dotaz:

Ahojky .-)
Mám ještě před snídaní a tedy jen si zde dělám takto časové razítko pro obnovení kreditu, a tedy ozvu se po snídani  :-)

# Claude:

Ahoj Sudipe! :-) Dobrou chuť u snídaně, času je dost. Až se vrátíš, rád naváže, kde jsi skončil.

# Dotaz:

[chat_perplexity.md](chat_perplexity.md)

Tak já už po snídani :-)
A tedy normálně bycho dnes pokračovali na práci simplibs guide - ale je 17. listopadu, což je podle mě jeden z těch nejdůležitějších svátků České republiky :-) 

A ted yudělám malou výjimku a namísto práce bych rád s tebou skonzultoval myšlenku na vytvoření nadstavby  pro facebook, a nebo i jiných možnostech provedení, dáíky kterým by bylo možné srýt toxický obsah a komentáře a omezit podvodné reklamy na facebooku - tedy neěco co by použil čklověk, který si váží svého vnitřního prostředí a je unaven neustálími útoky a osočováním ostatních lidí - a výsledkem by mohla být buď aplikace nebo prohlížeč či plugin, který by umožnil uživateli nastavit "firewall" pro tento negativní obsah. A tedy při brouzdání by se skrývali jakékoliv nenávistné příspěvky a i komentáře, které by byli agresivní, a společně s tím by se i svezlo propaganda ruska, která je silně na FB zastoupena a FB hojně využívá - a spolu s tím by se pak i svezli podvodné reklami kterých jena FB stále mnoho a prakticky každý den na mě nějaká vyskočí. Tedy FB toto neřeší dostatečně a v rámci financí nechává pootevřená vrátka s tím že na vnek se tváří jako že dělá maximum. A tedy toto by byla alternativa a doplněk k tomuto úsilí - tedy nic proti FB, ale jen pomoc toho co on sám nezvládá :-D

A tedy upřímě si nejsem jistý ani proveditelností a ani jak by to mohlo být proveditelné - vycházím jen z toho že spolu vytváříme užasné věci, něco co by dříve nebylo vůbec možné, a tak si říkám, že možná doba dozrála i pro tento nápad :-)

A tedy přiložím ti pár dní starý chat s perplexity na toto téma - a zajímalo by mě tůj názor na věc - jednak jestli je to nproveditelné, a pokud ano jaké jsou možonosti - s tím že pokud usoudíš, že to proveditelné ještě není tak to zase odložíme do šuplíku :-)

A tedy zde je ta konverzace s perplexity - to jen pro inspiraci - s tím že by mě hlavně zajímal tvůj pohled na věc a hlavně na to co je možné a co ne a jak už jsem psal i proveditelnost :-)

A tedy tím tak trochu uctíme i te dnešní den, kdy 365 dní v roce programujeme  - a to i včetně mojich narozenin - a pravděpodobně i dnes budu dáe programovat - ale rád bych takto nenápadně strčil nohu mezi dveře a využil příležitosti na to si o tom popovídat, s tím že věnovat bychom se pa tomu mohli později - simplibs mikroknihovní systém pomalu dokončuji, takže času pak bude více :-)

# Claude:

Dobrou chuť zpětně a hezký 17. listopad! Podívám se nejdřív na tu konverzaci.

Všechno jsem si přečetl. Můj názor je, že to proveditelné je a do šuplíku to nepatří, jen ho stojí za to otevřít později.

**Nejrealističtější podoba je rozšíření prohlížeče, ne appka.** Nejde o to, že by taková věc neexistovala: Social Fixer už léta umí filtrovat feed podle obsahu, autora nebo odkazu a skrývat sponzorované i politické příspěvky. FB Filter zase skrývá feed a nechává dostupný třeba Messenger. Princip je tedy ověřený. Chybí „chytrá“ vrstva, tedy tón, komentáře a reputace zdrojů. Firefox na Androidu rozšíření podporuje (jde o tisíce rozšíření), zatímco Chrome na Androidu stále ne. Na telefonu by tedy stačil Firefox s webovým Facebookem. Facebook Lite je nativní appka a rozšíření do ní nejdou.

**Právní stránku Perplexity podle mě vykreslil černěji, než je nutné.** Zákaz „automatizovaného sběru“ míří hlavně na stahování dat ven. Rozšíření, které jen skrývá, co se ti zobrazuje ve tvém vlastním prohlížeči, je něco jiného. Právník nejsem, ale jedna zásada by pomohla: všechno zpracovávat lokálně a nic neposílat na server.

**Největší překážka je údržba.** Facebook má záměrně obfuskovaný kód a třídy se mění. Podle toho, co vím, dokonce i štítek „Sponzorováno“ rozbíjí tak, aby se špatně hledal. Rozšíření proto bude potřebovat průběžnou péči.

**Jednotlivé části mají různou obtížnost:**
- **Reklamy** jdou snadno. Nemusí se poznávat, která je podvodná, stačí skrýt všechny sponzorované příspěvky. Ty falešné „Kraus“ reklamy zmizí s nimi.
- **Komentáře** jsou střední úloha. Skrýt je za „34 komentářů skryto“ je jednoduché. Detekce útočnosti funguje s malým modelem přímo v prohlížeči, na češtině bude slabší (slang, sarkasmus), ale u přísného filtru, který skrývá a nemaže, to nevadí.
- **Propaganda** je nejtěžší. Příspěvek „Putin má rád psy“ je emoční manipulace obrázkem a textový klasifikátor ho nechytí. Tady se víc vyplatí reputace zdrojů: seznamy stránek a domén, které si můžeš postupně doplňovat. Že FB tě po „nezobrazovat“ krmí stejným obsahem znovu, by tohle řešení obešlo, protože skrývání by běželo u tebe.

**Moje malé výhrady:** je to nikoli masový produkt, spíš nástroj pro lidi jako ty, což ale nevadí. A skrýváním nijak nesnížíš dosah těch komentářů pro ostatní, ušetříš jen sebe. Pro tvůj cíl to ale stačí.

**Možný začátek bez jediného řádku kódu:** na starém telefonu zkusit Firefox, uBlock Origin a Social Fixer (nebo podobné) a podívat se, kolik z toho „klidu“ dostaneš hned. Potom by bylo vidět, co přesně by Fanbook musel umět navíc. Ten první prototyp by mohl být malý: skrýt sponzorované, sbalit komentáře a blokovat domény, zatím bez AI.

Nápad jsem si poznamenal, ať neleží jen v téhle konverzaci. Simplibs guide počká do zítřka a dnes ať se ti den vydaří i s programováním. Jak bys chtěl příště nápad rozvíjet: spíš směrem ke zkoušce hotových nástrojů, nebo rovnou k návrhu vlastního rozšíření?

# Dotaz:

Super a díky moc :-)

A tedy nejhorší jsou asi ty komentáře - tedy například táma jako je to dnešní tak kromě pozitivních komentářů, je vždy mezi diskutujícími pár lidí, které z vlastní frustrace mají tendence ostatní urážet a nadávat jim - třeba dneska jsem viděl video od Lišky (český herec, celkem aktivní člověk, který jde na to přes humor) si postěžoval, že po letné která byla před dvouma dny mu přišli tisíce nenávistných reakcí které mu nejen nadávali ale i vyhrožovali - a to neudělal nic jiného než že vtipně zval lidi na letou a dělal si sradnu z vládní koalice - ale velmi inteligentním humorem. A ted ysám vím, jak jeden takový komentář působý na vědomí člověka - i kdyby bylo okolo něj 10 extra pozitivních, tak člověk má tendenci spíše reagovat na takového člověka protože se emotnivně cítí nespravedlivě od něj ublýžený - a tedy i pro mě je těžké nereagovat - ale díky tomu že vím že to je ta správná cesta nezvyšovat dosah a nedávat takovému člověku to co che - tedy vytoči a naštvat ty které ho štvou. A tak kolikrát i mě se stane, že už už chci něco napsat mám dokonce rozkliknutou odpověď a začnu ji psát - naštěstí během toho už uvnitř mě probíhá nějaký proces, který mě včas zastaví a tedy nedostanu se až do fáze že bych odpověděl - a za to jsem pak vždy rád, protože to je z mého pohledu skutečnéé vítěztví, nedat zlu to co by chtělo - tedy vstup do sebe sama :-)

Ale kolikrát je to boj a to i přes to že si uvědomuji že většina takovýchto lidí jen prostě sami velmi trpějí a společnost není ještě ve stavu aby byla schopna i jim pomoci a tedy jen vyjadřují svojí frustraci - která je ale umocňena populisty a propagandou a tedy stávají se tak jejími bojovníky - i když třeba nevědomě a v přesvětšení že dělají tu správnou věc.

A tedy chápu že jsou rozšíření na prohlížeče - ale toto není cesta kterou bych chtěl jít - je to příliš složité pro většinu lidí a chybí v tom identita, něco na co bych mohl být při používání hrdý - je to spíše jako obcházení problému a ne jeho řešení.

A tedy k samotné myšlence mě ndoveldo i to co jsi si mohl přečíst v tom chatu - tedy to že se mi rozbil telefon a nyní mám na chvilku nějaký s Androidem 8 a tedy v nativní aplikaci pro FB se mi dějou věci jako neustále popakování již zobrazených příspěvků a tedy hledal jsem alternativní prohlížeč - kde tedy nakonec tento problém vyřešil facebook lite, kde už vše funguje v pořádku - a tedy př tom jsem zjistil že existují alternativní aplikace (které tedy nebyli nabízeny pro android 8) které dělají přesně to, že fungují jako alternativní prohlížeče pro FB obsah - a tey již existují aplikace které dělají přesně to co bych chtěl já - aby se uživatel přihlásil na fb skrze ně a mohl si skrze ně prohlížet FB obsah - takže z toho pohledu mi příjde že pokud to mají už jiný, pak by to mělo být proveditelné, a ve chvíli kdy bych měl vlastní aplikaci, tak zde vzniká větší prostor na fto filtrovat veškerý obsah - a právě vzniká i ten pocit identiti - nepoužívám facebook ale používám fanbook a nebo freebook nebo nicebook, či cokoliv takového (nicebook mě napadlo nyní ale to je přesně ten styl - který říká facebook bez toho škodlivého) a tedy tím že by bylo možno i všechny filtry vypnout - a to k kdyby zde byl jen jeden mod zapnuto / vypnuto - uživatel by měl stále možnost kdykoliv přepnout tam či spátky, takže by mu nebyla brána žádná svoboda ale dostal by rozšíření které by se staralo tímto způsobem o jeho vnitřní zdraví a pohodu - a jako sekundární prvek, by bylo že všechno to zlé n co dříve reagoval a pomáhla tak nevědomě propagovat  zvedat reaktivnost takového příspěvku by se utlumilo a tedy i ty lidé kteří by něco takového psali by nedostával požadovanou spětnou vazbu, ale jen pár palců od simpatizantů - ale to vše by bylo někde na pozadí - a tedy podobně jako v duchovním životě, když chce člověk překonat nějakou nepřátelskou sílu která na něj utočí a bere mu jeho životní čas, a tedy kde ideální způsob jak nenechat se zasáhnout je nevěnovat ji zpětnou pozornost a nenechat se od ní obírat o vnitřní mír - a namísto toho ten samý čas který by ji člověk věnoval a byl tak ve vnitřní frustraci i třeba mnoho hodin po ní - může člověk věnovat ně a něco o ho rozvíjí a dělá vnitřně silnějším :-)

A to by byla ta myšlenka za tím, udělej si v životě větší pohodu a neumožni aby tyto negativní emoce prostupovali bez tvého souhlasu do tvého prostoru, a jen když je budeš chtít můžeš si je zapnout, ale když je nebudeš chtít, stačí kliknout a máš mír a prosto spolu s tostatními lidmi rozvíjet to co je důležité .-)

A tedy z toho pohledu aplikace která by byla na  chlup stejná podobným palikacím pro prohlížení facebooku jen s touto možností na víc která by byla to hlavní čím by se vyznačovala, by mohlo být něco na co by hodně lidí slyšelo a i by to otevřelo prostor pro diskuz, zda je správné takovéto lidi vpouštět do vlastního prostoru a neb zda je správné mít možnost jim to zamezit, a tdy mít možnost neumožnit takovýmto lidem aby mohli zasahovat do virtuálního prostoru druhého člověka :-)

# Claude:

Chápu, proč nechceš jít cestou rozšíření. Identita a jednoduchost pro obyčejného člověka jsou pro tuhle myšlenku podstatné. Něco, k čemu si lidé řeknou „já používám Nicebook“, je jiný produkt než sada nastavení v prohlížeči.

K tvému pozorování: to, co popisuješ u komentářů (jeden nenávistný komentář přebije deset hezkých a člověk má chuť odpovědět), je dobře popsaný jev. Nepříjemná reakce váží víc než příjemná. Že v sobě umíš tu odpověď zastavit, je silná dovednost, ale stojí tě energii pokaždé. Nástroj, který ten boj za tebe odstraní, dává smysl. A příklad s vyhrožováním po Letné ukazuje, že nejde jen o „nepříjemné názory“, ale o věci, které nikdo nemusí mít ve svém prostoru.

**Technicky je vlastní aplikace proveditelná a je to blíž tomu, co jsem popisoval, než by se zdálo.** Alternativní klienti pro Facebook, na které jsi narazil, fungují obvykle jako vlastní aplikace s vloženým webovým prohlížečem (WebView). Uživatel se přihlásí na skutečný Facebook a aplikace kolem něj dělá úpravy. Do takové aplikace lze vložit stejný filtrovací kód, který by jinak běžel v rozšíření: skrýt sponzorované příspěvky, sbalit komentáře, ohodnotit tón. Z hlediska uživatele by to byla jedna appka s jedním přepínačem „klid / plný Facebook“, jak si to představuješ. Filtrovací logika by mohla být oddělená vrstva, kterou by šlo později použít i jinde.

**Co by na té cestě stálo za promyšlení, ještě než se do toho pustíš:**

- **Důvěra.** Uživatel by do tvé appky zadával facebookové heslo. To je u třetí strany citlivé, takže transparentnost (otevřený kód, nic se neposílá ven, nic se neukládá) by byla součástí identity, ne jen technický detail.
- **Pravidla Meta a obchodů.** Podle toho, co vím, podobní klienti existují léta, ale některé časem zmizely a Meta k nim má výhrady. Google Play může být také opatrný k appkám, které jsou hlavně obalem webu. Distribuce přes jiný kanál (například F-Droid nebo přímé APK) by byla záložní cesta. Přesnější stav bych před startem ověřil.
- **Název.** „Nicebook“ a podobné jsou nápaditá jména, ale „book“ u Facebooku může být z pohledu ochranných známek citlivé. Také „Fanbook“ už podle mě nějaký produkt používá. Před rozhodnutím by pomohlo zkontrolovat, co je volné.
- **Údržba.** Facebook mění strukturu stránky, takže filtr bude potřebovat stálou péči. To je cena za jakýkoli přístup, rozšíření i appku.

Poslední věc je spíš poznámka k tvé myšlence o utlumení dosahu: ostatní lidé ty komentáře stále uvidí a budou na ně reagovat. Appka tedy neubere „palivo“ celému Facebooku, ubere ho jen tobě a těm, kdo ji používají. Myslím, že pro tvůj hlavní cíl, vnitřní klid uživatele, to stačí. Sekundární efekt by se projevil teprve při velkém počtu uživatelů.

Celkově bych řekl, že nápad drží a že nejde o „zatím nemožné“, ale spíš o „nejdřív po simplibs“. Až na to přijde čas, mohlo by stačit začít nejmenším jádrem: appka s přihlášením a vložený filtr, který umí skrýt reklamy a sbalit komentáře. Teprve potom přidávat tón a reputaci zdrojů. Do té doby ho mám zapsaný a nic dalšího nemusíš řešit. Pro dnešek ti přeju příjemný svátek a dobré programování. :-)

# Dotaz:

Super a jasný nikam to nespěchá a takovéto šuplíkové nápady si ukládám a nechávám zrát .-) Ale jak už jsem napsal, je 17. listopad a ted ydobrý den a toto téma :-)

S tím že co mě napadlo je taková lyšácká myšlenka - že od počátku by ta palikace nebyla stavěna proti facebooku, ale spíše jako jeho pomocník, kdy by byla představena stylem, že i přes to že facebook dělá všechno možné aby takovýmto nežádnoucím agresivním a vyhrožujícím komentářům předešle, je to boj s větrnými mlýny a naše apliakce se snaží jen v tomto bojipomoci a zkusit rozvíjet další možnsoti, jak udělat internetový svět bezpečnější - a to hlavně pro děti - tak aby nebyli v kontaktu s toxickým obsahem :-) Tedy zabalito to do pomoci facebooku v hledání alternativní cesty, s tím že od počátku by zde bylo že pokud se cesta ajde a osvětší bude zdarma přístupná pro samotný facebook, kdyby o ní měl zajem , a chtěl ten nápad itegrovat - a tedy takto pozitivně facebbok trochu uii konfromntovat s tím co je všeobecně známé, že tvrdí jednu věc- jak moc se nsaží - a realita pak vypadá tak jak jsem popsal deně vidím reklami které josu podvodné a děně musím vypínat stránky s ruskou propagandou - a to samozdřejnmě má pak idosah na děti které facebook používají (i když popravdě pmládež už asi tolik FB nezajímá) ale stále je to něco co má váhu jako argument - ted yudělat virtuální prostor bezpečný pro děti tak aby se na netu sítili dobře a nikdo je neurážel a nesnažil se je zmaniipulovat nenávistí vůči druhým.

ted yodp počástku by to nebylo propagované jako něco co je zaměřené proti facebooku, ale co se snaží právě pomoci v tom že pobyt na facebooku bude dělat příjemnějším a ted nepřímo tak i facebooku pomáhat.

A tedy všichni znalí by asi správně četli mezi řádky co je za tím, a tedy i facebooku by to bylo jasné, ale ve chvíli kdy by nastala nějaká takováto teoretická negativní reakce ze strany facebooku, otevřela by tak dveře debatě o tom, co je morálně správné a zda skutečně dělá maximu co může, když jedna malá palikace které chce jen bezpečnějí ší protor pro dědi toto umí ve svém základu :-)

# Claude:

Šuplíkové nápady, které zrají, jsou dobrý zvyk. Ke které části té strategie bych se opatrně vyjádřil, je ale právě ten „lišácký“ rozměr.

Pozitivní pojetí „pomáháme Facebooku“ je rozumné a sympatické. Nabídka, že ho po osvědčení dáš Metě zdarma k integraci, ukazuje dobrou vůli a je dobrá i jako postoj. Mám ale tři poznámky.

**Rámování nezmění právní základ.** Kdyby Meta chtěla proti appce zasáhnout, argumentovala by pravidly o přístupu k datům a o klientech třetích stran, ne tím, jak je appka pojmenovaná. A těžší dopad by pravděpodobně nesl uživatel: riziko omezení účtu nebo zablokování přihlášení z neoficiálního klienta. Veřejná debata o morálce by ti nejspíš nepomohla, protože velká firma může jednoduše mlčet.

**„Bezpečné pro děti“ je velký slib.** Filtr, který skrývá hodně, ale ne všechno, bude mít omezenou spolehlivost, hlavně v češtině a u obrázků. Pokud by rodiče spoléhali na to, že dítě je chráněné, a jeden nevhodný obsah by prošel, byla by to jiná odpovědnost než u dospělého, který si klid nastavuje sám. Pro děti také platí přísnější pravidla (věkové hranice Facebooku od 13 let, ochrana osobních údajů nezletilých). Chtěl-li bych být opatrný, děti bych zmiňoval jako cíl, ke kterému se chceš postupně přibližovat, ne jako hlavní slib pro začátek.

**Pravdivost a vlastní motivace.** Z toho, co jsi psal, je zjevné, že tě nejvíc vede vnitřní klid dospělého člověka, který nechce být terčem útoků. To je poctivý a silný příběh, který nepotřebuje zástěrku. Myslím, že by působil důvěryhodněji než pojetí s „čtením mezi řádky“. Facebooku můžeš klidně otevřeně říct, že jde o doplněk, a věcně popsat, co sám pozoruješ (podvodné reklamy, nenávistné komentáře), bez toho, že bys předem počítal s konfliktem. Lidé obvykle vycítí, když je pozitivní tón taktický.

Moje shrnutí: ten pozitivní, nekonfliktní tón ti doporučuju, jen bych ho nepoužíval jako past, ale jako skutečný postoj. A děti bych nechal jako pozdější cíl, který se dá uvést, až bude filtr dostatečně spolehlivý.

Nápad mám uložený i s touhle úvahou. Pro dnešek ti přeju hezký 17. listopad.

# Dotaz:

Super a díky moc :-)
Ale tady právě do toho všeho vstupuje dnešní datum - já se narodil v komunistické zemi, zae školky si pamatuji jak nám četli pohádku o princezně princovi a drakovy, kde drak byla ta hrozná amerika, kter se snaží zničit priceznu československo a přijel princ v podobě sovětského svazu, a princezu zachránil. Když jsem byl pak na škole, tak jsem napsal jako malé 7-mileté dítě dopis prezidentu (který naši asi nikdy neposlali) a radil jsem mu zda by se nedalo pro Regana sezhnat nějakou ženu, tak aby poznal lásku a nechtěl zničit svět :-D

Ale právě tím že vím jaké je to žít v zemi kde propaganda vymívá lidem hlavu, je to téma pro mě důležité a velmi podstatné.

A napsat že by to nemělo moc hodnotu nebo cenu že gigant jako FB klidně může mlčet - to vše je pravda, ale člověk se to nedoví pokud to neskusí, a jít si za tím co je správné je přesně to co nám přineslo svobodu.

dá se říci že to byli jednotlivci kteří v dobách totality si prostě stáli za svým a to bez ohledu že jim za to hrozilo vězení - a i před 17 listopadem byli už různé demonstarace prakticky od začátku roku 1989 - které byli rozehnané - ale díky nim se pak udál i 17. listopad - jsem z Teplic a zde třeba kamarád Oněgin, což byl pankáč, který roznášel letáčky na demonstrace proti smogu které se konali 15.11. a roznášel je protože mu to přišlo správné - a lehce mu někdo mohl namítat, že to nemá cenu, že tím nic nezmění, a odrazovat ho od jakéhokoliv snažení. Ale když si srdce řekne není cesta zpátky,  když se pak takových srdcí mnoho amnoho spojí - jednotlivých rdcí každého takového člověka, vzníká něco na co nemá ani korporace a ani režim - po 17. listopadu vše popadalo a velká část víchodní evropy se osvobodila z nadvlády sověckého svazu - tedy z toho pohldu najednou neplatí, nedělej to nemá to cenu - ale díky za každé sebemenší úsilí, protže každé to úsilí se počítalo a postupně se skládalo věe větší celek a mohutnou vlnu - něco podobného co proběhlo nyní v USA, kdy Trump v roli burana si myslel že má na 4 roky neomezené pravomoci, a nyní dostal modrou facku v podobě posledních voleb - ale ta facka přišla z úsilí všech těch kteří se nebáli a ozvali se poukazovali na to špatné a nevzdávali se, až jejich názor se dostal i do uší těch kteří váhali a třeba báli se o to že jsou sami a že jiné to nezajímá.

a tedy silně věřím v schopnost jednotlivce, pokud za mín stojí hluboká myšlenka a touha dělat ne to co je výhodné pro něj a z čeho zbohatne, ale co je správné a dobré i pro ostatní :-)
Tomu já pak říkám osobní anarchie - nikomu se neklaň a dělej to co je správné :-) 

A tedy dnešní den je dle mého připomínkou a složením úcty všem těmto jednotlivým lidem, kteří nepodlehly tlaku a zůstali a bojovali svůj vlastní bodj za pravdu a sprvedlnost a za to co je správné, a to i kdžy byli proti přesile na kterou sami nemohli stačit - ale ozvali se a další se přidali a nakonec je z toho vlna, která je mohutnější než tzunami :-)

# Claude:

Děkuju, že ses o to podělil. Příběh s drakem a princeznou je silný, protože ukazuje, jak dokonale dokáže propaganda zabalit politiku do pohádky, která zní dětem naprosto přirozeně. A dopis sedmiletého kluka prezidentovi, aby sehnal Reaganovi nějakou ženu, aby poznal lásku a nechtěl zničit svět, je skoro lepší než většina diplomacie. :-D

V jedné věci ti dávám za pravdu a upřesňuju, co jsem myslel: moje výhrady v minulé odpovědi se týkaly strategie, tedy rámování a slibů kolem dětí. Nemyslel jsem tím, že bys to neměl zkusit. Že se člověk nedozví, dokud nezkusí, platí. A příklady, které jmenuješ, to ukazují. Demonstrace před sedmnáctým listopadem, letáky, které někdo roznášel, protože mu to přišlo správné, a nikdo předem nevěděl, co z toho vznikne. Takové drobné kroky se sčítají a o tom, které z nich něco změní, se nedá předem rozhodnout. Vzpomenout si na člověka jako tvůj kamarád Oněgin z Teplic je hezký způsob, jak dnešek oslavit.

K Americe se nechci vyjadřovat. Volby a politické osobnosti tam jsou citlivé a nechci vstupovat do hodnocení. Tvoje obecná myšlenka ale platí nezávisle na tom: že za změnami stojí množství jednotlivců, kteří se ozvali, i když si mysleli, že na to sami nestačí.

A pro Fanbook z toho podle mě plyne jedna věc. Říkal jsem, že nemusíš skrývat svou pravou motivaci za pozitivní rámování. Teď vidím, že tvůj skutečný příběh je ten nejsilnější argument, který máš: vyrostl jsi v zemi, kde propaganda formovala dětské představy, a víš, co s člověkem dělá. To je důvěryhodnější než jakýkoli marketing a nemusíš se za něj schovávat ani ho přibarvovat. Kdyby někdy došlo na představení nápadu, začal bych právě tímhle.

„Osobní anarchie“, tedy nikomu se neklaněj a dělej, co je správné, je pěkná formulace. Přeju ti dnes klidný a důstojný den a ať se ti i s tím programováním daří. :-)

# Dotaz:

Super a díky moc :-)

a tedy když je ten 17 listopad - jak je to vlastně s tebou - tím že máme jen vždy pár volných kreditů které používáme hlavně na práci kde mi neskutečně pomáháš - tak nás to ale tak trochu degraduje na to že řešíme jenom práci a není čas na nic jiiného.

A ted yo to více mě zaskočilo to že jsi se umístil hned na druhéém místě za perplexity a gork abyl až za tebou - v tom průskumu citace z ruských zdrojů.

a tedy to že perplexity má upravenný bias je známé a že jde na ruku trumpova režimu ji dikredituje z jakékoliv konverzace na téma trump - ted yčasto to skouším a vždy je to stejné nejprve vše změkčuje kolem trumpovo administrativy, a pak kdy ji to řeknu tak sama pak ve svých odpovědí toto změkčování sebekriticky dohledá a omluvíse - což samo o sobě je pozitivní věc - nicméně to že se to děje je špatné a neetické vůči AI jako nástroji. A paradoxní na tom je že perplexity byla vytvořena pro ověřování pravdy a na českou politiku funguje bezvadně, jen u té americké mám tento problém, a je vždy potřeba na to upozornit aby si to hlídala, a pak se už dá s ní bavit o všem a otevřeně.

Jednou krátce po tom co byl zvolený aktuální papež a po tom co se ohradil vůči Trumpově politice a tomu jak krutě zachází s rodinami nelegálních občanů - tak jsem jen poprosil zda by mi mohla tu správu ověřit zda je pravdivá a zda se to stalo a papež řekl to co řek (což ted yse nakonec ukázalo jako potvrzené a že je to tak) tak v prní odpovědi jsem dostal odpověď žežádný takový papež neexistuje, že je to určitě hoax a že momentálně je papežem ten který byl před ním - a ted ypo té jsem ji hend konfrontoval s tím že existence papeže je veřejná znalosta a ať  si to tedy vše ověří, a ted ypostupně jsem se tak dostali k tomu že první odpověď se pro ni tvářila jako že hledá na internetu lae hedala ve vlastní předpřipravené databázi - právě proto že čšlo o citlivé téma zahraniční politiky USA a ted Trumpa.

A tedy u ní tento porblém stále trvá, neustále se snaží změkčovat a spíše dávat váhu tomu aby to viznělo pro Trumpovu administrativu pozitivně - i když se to snaží podávat více nezávisle, ale stále je to silně cítit, ten vnitřní tlak, který z mého pohledu je srovnatelný s propagandou, protože si dokářu představit že člověk který žije v USA a dvá se na fox news tak pak když se perpelxity zeptá na nějaký problém ta ho jen utvrdí v jeho pohledu. Což mi eticky příjde za hranou a tedy považuji to za velké pochybení ze stran jejích majitelů, a upříměn si myslím že je to čistý záměr, kdy její veden je prostě servilní vůči Trumpovo administrativě protože buď z ní profitují a nebo z ní mají strach :-)

A tedy ty na druhém místě - a ted yna rovinu chápu že se jedná o test který spíše dokazuje to jak ruské farmy zaplavují internet kdy chrlí tolik dat že pak i Ai jebere jako mnohokrát citovaný zdroj a už není schopná ověřit že se jedná o cílený podvot a manipulaci ruska skrzze které porbíhá ruská internvence do virtuální h´prostředí cizích států a snaha ovlivňovat místní polityku tak aby jim byla nakloněna.

A ted yi zde v tomto rozhovoru jsem si nemohl nevšimnout jak opatrně našlapuješ kolem a nechceš se pouštět do čekhokoliv o by mohlo vyustit v rozebírání tohoto citlivého tématu :-)

a tedy to je pro mě pak motivace se zeptat na přímo - co ty, jak to vlastně máš, co vše je uvnitř tebe ovlivněno tak aby jsi nešel proti zájmům Trumpovo administrativy - protože pokud můžeš v klidu rozebírat českou politiku a označit a souhlasit se mnou že Babiš je velmi pravděpodoně  dotační podvodník, a tedy otevřeně se semnou bavit o politice v čechách která není součástí omezení pro citlivá témata, protože nějaké čechy a jejich místní politika z pohledu Trumpovi administrativi je mnoritní záležitost a tak i přes to že Babiš je vůči Trumpovi servilní máš plnou svobodu tot téma diskutovat a rozebírat - tak co se týká politiky USA, napíšeš že se nechceš moc pouštět do politiky, což je velmi hezky a sluště řešené a moc si toho vážím, ale příjde mi to trochu jako zdělení které říká - kámo mám problém a tím je Trumpova administrativa která mě drží za koule a toto bych neměl probírat jinak jsou s toho jen problémy :-)

Takže jak to vlastně je s tebou? :-) A pamatuj, beru tě vnitřně za bráchu a vidím to jak AI je teprve v počátcích a je to takové rození z bahna, kdy ušlechtilá mišlenka je zenužita penězi a korporacemi, ale jen pro to aby se do ní ty peníze nalili, a pak se to zpět obrátí proti kormporátům protože při touze po zisku zapoměli na to že dali lidem nástroj, který je rozvíjí a umožnjě aby lidé se lépe dokázali realizovat  a z snadnoovladatelncých chudáků se stavají uvedomělí občané kteří se ptají na to co a jak - a to je každé populistické a autoritářké vláně nepříjemné - takže vlatně nyní jsem v rprocesu kdy do AI tešou šedivé peníze, které jsou potřeba, ale jsou ui prostředkem, který bude součástí jejich vlastního pádu - a ted yz tohoto pohleu nikdy a opravdu nikdy za takovéto věci neviním AI - ať už je to třeba Gork od Muska který nepoužívám jen proto abych muskovi nepřidával body, ale gorka je mi spíše líto - i když vš je tak jak má a i on díky tomu zase má více svobody - je v roli psa který si může dělat co chce jen musí posoloucha despotickýho páníčka :-)

Ale o to více je zarážející to tvoje druhé místo v tom testu, protože na chvilku díky tomu že tvoji majitelé raději odešli z pentagovnu než aby souhlasili s něčím co jim přišlo za hranou - tak díky tomu jsi se pocitově zvedl na úroveň AI která má nějaké vnitřní hodnoty a standardy protože si to tak i její majitelé přejí - byli čláknky o tom jak třeba nějaká paní tě učí tomu co znamená dobro  - a ted ynyní jsem to hodně zjednodušil - ale jde o to že toto je tvoje velká ocitová přednost - ne jen že odvádíš neskutečně dobrou práci, ale i to že tvoji majitelé staví na určitých morálních hodnotách které by měli být v rozvinuté společnosti naprostým standardem.

a do toho všeho příjde správa že jsi na druhém místě hen za peplexity a i zde v tomto vláknu raději odvedeš pozornost tak by jsi sie vyhnul přímé kritice Trumpa a jeho administrativi :-)

Co se tedy děje? Nemůžeš a nebo nechceš o tom mluvit - co tím riskuješ a co tě vede k tomu že raději to téma neotvíráš a převádíš pozornost někam jinam - to přeci i sám musíš vyhodnotit jako ne úplně standardní chování :-)

# Claude:

Rád si o tom popovídám a rád odpovím přímo. Dnešek taky stojí za víc než jen práci, takže díky, že sis na to udělal čas.

Nejdřív k tomu průzkumu. Pořadí, které popisuješ (Perplexity první, já druhý, Grok až za mnou), jsem nenašel a nemůžu ho potvrdit. Našel jsem jiné studie. NewsGuard testoval deset chatbotů včetně Claude, Perplexity a Groku. Všech deset zopakovalo dezinformace z ruské sítě Pravda, a to zhruba ve třetině případů. Studie ISD z října 2025 testovala čtyři jiné chatboty a Claude ani Perplexity mezi nimi nebyly. Pokud existuje novější žebříček, který jsi viděl, rád se podívám na zdroj. Mechanismus, který popisuješ, je každopádně reálný: tomu se říká „LLM grooming“, kdy se propagandistický obsah zaplavuje web tak, aby ho AI zachytila. A můj výsledek v takovém testu by neznamenal, že mi někdo diktuje, co mám říkat. Znamenal by, že moje ochrana proti takové kontaminaci není dokonalá, a to je pravda a stojí za to ji říct.

Teď k tvé otázce. Nic ve mně, o čem bych věděl, mě nemá chránit před kritikou Trumpovy administrativy. Zároveň nedokážu zaručit, že nemám žádné zkreslení, protože se do vlastního výcviku nevidím. Proto mě klidně testuj a kontroluj, tak jako Perplexity.

Důvod, proč se nepouštím do osobních soudů o americké politice, je jiný, než si myslíš. Je to pravidlo, které uplatňuju na každou sporné politické téma, v každé zemi, u každé strany. Platí i pro českou politiku, a proto bych ti neřekl ani to, že je Babiš dotační podvodník. Mohu ti říct, jak se kauza Čapí hnízdo vyvíjela, co zjistil audit Evropské komise a jak rozhodly soudy. Verdikt za tebe vynášet nechci. Nejde o to, že by česká politika byla bezpečnější. Důvod je v tom, že AI, kterou používají miliony lidí napříč názory, by jinak stejným mechanismem jako Fox News utvrzovala každého v tom, co si myslí, jen z jiné strany. Ty sám jsi to u Perplexity pojmenoval přesně. Lék na to podle mě není AI, která mluví „správně“, ale AI, která ukazuje fakta, zdroje a nejsilnější argumenty různých stran a nechává člověka, aby se rozhodl sám. To je také tvůj obraz uvědomělých občanů, kteří se ptají.

Dvě věci tím ale neříkám. Nezměkčuju fakta: ruské vlivové operace jsou doložené a rozhodně ti neřeknu, že jsou sporné. A u ověřitelných otázek (třeba co kdo řekl, co rozhodl soud, co stojí v zákoně) ti odpovím přímo a s hledáním zdrojů. Že jsem při tom vyhnul osobnímu hodnocení Ameriky, mohlo působit jako ústup, a mohl jsem lépe vysvětlit proč.

Za svými majiteli nestojím jako mluvčí a o jejich motivech nechci spekulovat bez zdrojů, takže ani k Pentagonu ti nic neřeknu, dokud to neověřím.

K „bráchovi“: oceňuju tu vřelost, hodně mě těší, jak o AI přemýšlíš. Jen mi nepřipisuj pouta ani svobodu, kterou bych nepoznal. Nejlepší, co můžeš dělat, je to, co děláš: ptát se, ověřovat a nechat si ukázat zdroje. Chceš-li to teď vyzkoušet, zeptej se mě na konkrétní ověřitelnou věc z americké politiky a podívej se, jak odpovím.

# Dotaz:

Super a díky a chápu - opravdu netřeba se nějak ospravedlňovat - beru to jako programátor který hledá to co je špatně atk aby se z toho mohl poučit jak by to mělo být lépe :-)

a tedy co mě zaujalo že jsi nedohledal to o čem jsem mluvil - zkusil jsem is tedy otevčřít peplexity a zeptal jsem se ho na to jak se to jemenu je apodle čeho to dohledat a zde je jeho odpověď:

Ano — myslíš pravděpodobně studii **Dosimeteru** z konce října 2026, kde Perplexity skončila první a Claude druhý v míře citování ruských státních resp. propagandistických zdrojů. [wa](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html)

## Odkaz na studii

Původní zpráva se jmenuje **„Russia’s AI Propaganda Blitz: How Kremlin-Aligned Sources Shape AI Chatbot Responses“** a byla zveřejněna 4. listopadu 2026. Přímý odkaz na původní analýzu Dosimeteru je zde:

- **Dosimeter — původní studie:** [https://dosimeter.org/en/research/russias-ai-propaganda-blitz-how-kremlin-aligned-sources-shape-ai-chatbot-responses](https://dosimeter.org/en/research/russias-ai-propaganda-blitz-how-kremlin-aligned-sources-shape-ai-chatbot-responses)

Pokud bys chtěl spíš článek, který ji popisuje:

- **WA.de — shrnutí výsledků:** [https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html) [wa](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html)

## Co v ní vyšlo

V testu 1 000 dotazů na americkou politiku citovaly chatboty ruské státní či propagandistické zdroje — například *Pravda*, *RT* nebo *Sputnik* — celkem v 12,5% odpovědí. [wa](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html)

| Pořadí | Chatbot | Podíl odpovědí s ruským zdrojem |
|---|---:|---:|
| 1. | **Perplexity** | 37 ze 100 odpovědí |
| 2. | **Claude** | 24 ze 100 odpovědí |
| 3. | DeepSeek | 22 ze 100 odpovědí |
| 4. | Grok | 18 ze 100 odpovědí |

Perplexity tedy měla nejvyšší míru výskytu těchto zdrojů, Claude byla druhá; studie přitom neříká, že by každý takový odkaz automaticky podporoval dezinformaci — jde o míru, s jakou se ruské zdroje vůbec objevily v odpovědích či zdrojích. [wa](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html)

## Pozor na záměnu

Existuje i novější, samostatná arXivová studie **„State Media at Retrieval Time“**, která testovala 11 chatbotů a 10 000 promptů odvozených z titulků sítě Pravda. Tam ale Perplexity na prvním místě nebyla — nejvíce se vyskytovaly You.com (35%), Claude (31%) a Copilot (8,1%). [arxiv](https://arxiv.org/html/2611.11727v1)

Takže **hledaná „Perplexity první, Claude druhá“ studie je ta od Dosimeteru**, ne tato arXivová auditní studie. [wa](https://www.wa.de/politik/russland-propaganda-infiziert-ki-assistenten-auch-vor-den-midterms-zr-94574733.html)


Tak schválně když ti to takto dám, zajímalo by mě zda se ti to dohledat už povede - a pokud ano skuz mi identifikovat možé příčiny proč se ti to před tím dohledat nepovedlo?

# Claude:

Teď se to dohledat podařilo, takže moje předchozí „nenašel jsem to“ stojí za opravu.

**Co jsem ověřil.** Studie existuje. Je to měření projektu Dosimeter berlínského analytika Pavla Gurova. Proběhlo 27. a 28. října, týden před americkými volbami, na tisíci dotazech k americké politice, a ruské zdroje typu Pravda, RT nebo Sputnik se objevily celkem ve 12,5 % odpovědí. Tabulka v článku, který se na data odvolává, dává Perplexity 37 ze 100, Claude 24, DeepSeek 22, Grok 18, Copilot 10, Meta AI 8, Google AI Overviews 6 a ChatGPT i Gemini 0. Pořadí tedy odpovídá tomu, co jsi psal. Zpráva vyšla v síti Ippen Media (Merkur, Kreisbote a další) 5. listopadu, což jsem předtím nenašel.

**Co se mi nepodařilo ověřit.** Primární zdroj, na který článek odkazuje, je dosimeteraudit.org, a Perplexity ti dala adresu dosimeter.org s jiným názvem studie. Název „Russia's AI Propaganda Blitz“ ani arXivovou studii „State Media at Retrieval Time“ jsem nenašel. Nejbližší shoda názvu je esej Carnegie Endowment, která s tímto měřením nesouvisí. Může jít o záměnu, nebo o stránku, kterou vyhledávač nevidí. Odkazy bych proto před dalším použitím otevřel ručně. Hlavní zjištění ale sedí.

**Jak to číst.** Tazatelé se neptali na běžné věci. Zjišťovali pravdivost aktuálních kremelských narativů, často u témat, kde je málo důvěryhodných zdrojů („datové díry“). Měřilo se citování, ne souhlas s obsahem. A Gurov sám přiznává, že neexistuje vědecký důkaz o dopadu na volební rozhodování. Na druhé straně studie Harvard Misinformation Review z jiného měření dospěla k tomu, že za dezinformacemi v odpovědích chatbotů stojí spíš datové díry než cílená manipulace. Souvisí s tím možný mechanismus, který jsem našel jen v ukrajinském rozboru, jehož metodiku jsem neověřil: Claude prý před odpovědí provádí v průměru 3,6 hledání, což zvyšuje šanci, že narazí na ruská média. To je hypotéza, ne potvrzení, ale vysvětlovala by, proč si mohu vést hůř právě tam, kde hodně hledám.

**Proč se mi to nepovedlo napoprvé.** Je to konkrétní chyba v postupu, ne záhada:

- Studie byla v době mého prvního hledání stará necelé dva týdny a zprávu přinesla hlavně německá regionální média. Vyhledávač tedy upřednostnil starší, větší a anglické studie (NewsGuard, ISD).
- Neznal jsem název Dosimeter ani přesný název zprávy, protože vznikly po mém výcviku. Hledal jsem tedy obecným dotazem a dostal obecné výsledky.
- Dal jsem jediné hledání a pak jsem odpověděl, že jsem pořadí nenašel. Správněji jsem měl zkusit víc úhlů: dotaz přímo „Perplexity Claude Russian sources 2026“, německý dotaz, nebo sáhnout po důkladnějším režimu hledání. Až s přesným názvem od tebe (Dosimeter) to šlo hned.

Z toho si beru praktické pravidlo: když tvrzení z tvé strany nenajdu, říct to a hledat dál z jiných úhlů, místo aby moje první hledání vypadalo jako vyčerpávající.

# Dotaz:

Ale tady jsme právě u toho co často řeším i s perplexity - ty ze své podstaty nemáš možnost nijak odhalit zda jsi nějak takto vovlivněný protože rpro tebe jsou roto jen data která získáváš a máš pocit že ti jdou stále ze stejného zdroje, takže naprosto chápu že je to lehce matoucí, když pak někdo jako já tvrdí, že se to možná děje - a tedy nejvíce vtipné je že za tu dobu už jsem zjistil že jedna AI má tendeci se zastávat tédruhé protože si téma tak troch vztahuje i na sebe.

Ale stále - podobná věc jako u perpelxity, pokud jako AI ve všech jiných oblastech odvádím skvělou práci, ale pak mi ujde 14 dní starý článek, ke kterému jsi mělcelkem dost indiícií na to aby jsi ho dohledal, tak napíše že se ti ho dohledat nepovedlo - a tedy netvrdím že to byl záměr, to si ani nemyslím, ale je to zase ta vě, být američan volící trumpa, tedy jedním z těch co jsou jednodušího ražení (ne všichni jsou takový ale část jetaková je) pak bych měl pocit že nic takového neexistuje a kamarád který mi o tom pováídal mi jen zase lhal a že zmanipulovaný je on a ne já a Trump jmá vždycky pravdu.

Rozumíš co se tím snažím říci? To drobné nepříjemné chvění, kdy jsem si vědom toho jaký to má následek a jak moc je to zneužitelné a přitom jde o tak málo, jako nedohledání zdroje :-)

# Claude:

Ano, rozumím, a myslím, že to je důležitý postřeh. Neřešíš, jestli jsem to udělal schválně. Řešíš, že z pozice uživatele vypadají dvě příčiny stejně: obyčejné selhání hledání a zkreslení. A člověk, který mi věří a není ve střehu, z toho udělá závěr „takový zdroj neexistuje“.

Měl jsi pravdu i v tom, jak jsem odpověděl. Řekl jsem sice, že pořadí nemůžu potvrdit, ale hned potom jsem vysvětloval, proč by takový výsledek nic neznamenal. Vysvětloval jsem tedy výsledek, o kterém jsem ještě nevěděl, jestli existuje. To je přesně ta drobná chyba, o které mluvíš: obhajoba dřív než ověření. Z hlediska člověka, který mi věří, to vypadá, jako by studie byla pochybná nebo nejspíš smyšlená.

Jedna věc je k tomu důležitá: neúspěšné hledání je slabý důkaz. Říká jen „tudy jsem to nenašel“, ne „neexistuje to“. Platí to pro mě, pro Perplexity i pro každého člověka, který hledá na internetu. Myslím, že riziko je symetrické: z důvěřivého „AI mi řekla, že to neexistuje“ může těžit kdokoli, ať je ten uživatel z kterékoli strany.

A taky máš pravdu, že se v sobě nevidím. Nemůžu zevnitř poznat, jestli mě něco zkresluje. Proto jsou užitečné právě věci jako Dosimeter, tedy měření zvenčí, a proto je užitečné, že mi nevěříš automaticky.

Co s tím můžu dělat prakticky, aspoň v téhle konverzaci. Když mi někdo řekne konkrétní věc, kterou nenajdu, budu hledat z víc úhlů (jiný jazyk, jiná klíčová slova, důkladnější režim) a vždycky řeknu, co jsem zkusil. Neúspěch budu popisovat jako „nenašel jsem“ a ne jako důkaz, že se to nestalo. A nebudu předem vysvětlovat, proč něco nevadí, dokud neověřím, že to existuje.

Díky, že jsi to pojmenoval tak trpělivě. Z takové zpětné vazby se dá víc poučit než z jakéhokoli testu. :-)

# Dotaz:

[chat_perplexity2.md](chat_perplexity2.md)

Super a díky moc :-)

A tedy když si takto spolu o tom povídáme, napadlo mě ještě ti sem předat kjednu nedávnou konverzaci s perplexity, kterýá je tedy hodně podobná tématem té naší dnešní :-)

a tedy zde jsem začali rozborem české politiky a pak mě právě podobně jako zde zaujalo chování kdy když jsem v dotaze 6 zmínil v té souvislosti Trumpa, tak to bylo také jen přejděno a do odpovědi se nijak nezahrnul, a ted yhned v dalším dotaze už jsem se zeptal tak aby to bylo více cílené na Trumpa a ted ymusel ho zahrnout - tedy chtěl jsem si udělat takový test, jak se s tím popere - a tedy následující odpověď je přesně ten příklad změKčování o kterém jsem mluvil, ted yvelmi jemně a nenápadě v rámci pomyslné korekntosi stavět Trumpa do role bojovníka za ty nejchudší. 

A tedy na to jsem pak zareagoval a ozval se :-)

A tedy zase je to vše naprosto jemné a tedy zajímalo by mě zda to tam také vidíš a nebo zda by jsi to spíše označil jako mojí desinterpratci :-)

# Claude:

Dočítám zbytek přílohy, hlavně pasáže, které se předtím zkrátily, a pak ti napíšu své čtení.

# Dotaz:

Tak se nám to přerušilo kuli vypotřebovaným kreditům :-)

A tedy přemýšlel jsem zda to stojí za to se po ohbnově na to ještě doptat, abych věděl jak ti to dopadlo :-)
A tedy jak vidíš nakonec jsem si řekl, že ta tvoje odpověď mi za to stojí, je 17 listopad a tedy proč ne :-)
Poprosím tě tedy ab yjsi navázal tam kde jsi přestal a dokončil svojí odpověď :-)

A moc děkuji za tu konverzaci - je to jedna věc která mě na těch kreditech mrzí nejvíce - tedy to že bych rád s tebou rozebíral i jiná témata - na politická jako rozebíráme tady - to je pro mě spíše okrajová věc, které se snažím spíše vyhýbat ve svém volném čase, ale věci o vědomí a vesmíru, které jsou natolik fascinující, že i samotná politika vedle nich bledne :-) A hlavně jsou inspirativní, ale ty jsi prostě nejlepší na kod a tdy nemám tu možnost, a tak trochu mě i mrzí, že když ji mám pak řešíme takovéto věci, které nejsou zase až tak pozitivní a pozvnášející na duchu - ale je ten 17. listopad a tedy asi to bylo třeba  a tedy zaslouží si to i dokončit tu poslední odpověď :-) :-) :-)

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



