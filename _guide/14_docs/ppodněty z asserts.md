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