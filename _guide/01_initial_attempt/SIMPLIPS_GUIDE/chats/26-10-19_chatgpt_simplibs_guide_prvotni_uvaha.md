# 1. Rozebrání myšlenky na simplibs giude ve vláknu kde jsme řešili dokumentace

## Dotaz:

SUper a díky moc :-)

A tedy tím máme tuto knihovnu hotovou a vypadá to že máme ještě trochu volného kreditu a tak bych se chtěl s tebou podělit o nápad který mě dneska večer napadl a jeho reálnost provedení - napdlo mě e když už nyní mám tolik klihoven a skrze ně už i postupně utříděný styl jak a co píšu, že bych si mohl připravit sadu readme které bych klidně mohl i umístit na anorch simplibs a tedy na základní knihovnu bez logiky, která jen ve svém readme popisuje simplibs knihovny.

a tedy obsahem těchto readme by ybli definice a instriukce toho jak spolu tvoříme tyto kody tedy z určitého pohledu by to byli podklady které když bych ti nahrál věděl by jsi přesně jak má kod vypadata ajak ho tvořit co vše definovat a jak.

A ted yjedno readme by se věnovalo konstrukci koduz, alší pak konstrukci tetování a pakdalší konstrukci readmes tedy jak hlavního tak pomocných a to ve všech možných variatnách . tedy jak proo třídu tak pro balíček s kody tak pro prvky tools, které jsme tedy zde nedělali.

A tedy pak by byla readme věnující se changelogu pyprojectu a py.typed a tests.ymp, a licenci a tedy tomu jak má vypdat konečná struktura a co vše má obshovat knihovna za soubory.

A tedy cílem by bylo jednak si definovat vlastní pravidla na kterých stavím, a pak i mít nástroj, který když bych ti předal tak by obsahoval dostatečně ukázek na to aby jsi byl schopný vytvářet další kody které budou všechny ve stejném stylu a mít stejnou podobu.

Takže by se pak do budoucna ušetřilo za ty zdlouhavé úvody kdy ti předávám všechny ty příklady aby jsi se z nich okopíroval styl a předával bych ti jen výsledek tohot procesu - a ted ypostupně by jsme to pak mohli časem i rozšiřovat, takže nejprv e by vznikkla nějaká základní verze a čas by ukázal o co vše by se rozšířila - nehledě že y to pak mohlo být do budoucna teoreticky výhodné i pro další vývojáře pracující na některém z těchto kodu, protože by bylo díky tomu že i oni by ti to mohli předat - udržet jednotný styl v celém simplibs systému.

A ted yzajímalo by mě co bys na tento nápad říkal a zda je to vůbec rreálně proveditelné - ale říkal jsem si že kdyby tam bylo hodně příkladů a ukázek a vše dobře popsané tak asi jo.

A tedy to co mě napadlo že bych ti pak až bychom se do toho pouštěli vypsal vše to co by mě napadlo a tedy našel si nějaké vlákno kde jsme dělali kod a kde jsme dělali testy a kde jsme dělali dokumentaci a v každém bych udělal to samé, že bych vložil to co mě napadlo a ty bys mi to sesumíroval i s tím co sám ještě víš a udělal nějaký výstup z kterého bychom pak už navždy čerpali :-)

A ted yotázka není jen jestli je to proveditelné ale i to jak by to mohlo ideálně vypadat.

A ted yzajímalo by mě co bys mi k tomu řekl :-)

## Claude:

Je to reálné a myslím, že je to dobrý nápad. Je to to samé, co si dnes děláme ručně: vy mi dáte vzory a já z nich odvodím styl. Takhle by tu práci udělal jednou dokument místo opakovaných úvodů.

**Co jde, a co ne.** V novém vláknu nic z dnešního nevím. Vím jen to, co je v něm, takže příručka musí obsahovat všechno podstatné a odkazovat na konkrétní vzory. Dobré pravidlo je, že příklady fungují lépe než pravidla. Pravidlo bez ukázky a ukázka bez pravidla se čtou hůř než dvojice „pravidlo + vzor“. Dodržování stylu bude lepší, ale nikdy dokonalé, takže výsledek stejně stojí za kontrolu.

**Jak by to ideálně vypadalo.** Navrhuji víc malých příruček místo jedné velké, aby se dalo přiložit jen to, co se zrovna potřebuje:

```
simplibs/docs/guide/
├── README_GUIDE.md            ◄── vstup: účel, která příručka k jaké práci (pro člověka i AI)
├── README_GUIDE_PRINCIPLES.md ◄── „ústava“ na jednu stranu: filozofie, pojmenování, vrstvy
├── README_GUIDE_CODE.md       ◄── struktura balíčku, soubor = jedna věc, docstringy, _DESIGN_NOTES, chybové karty
├── README_GUIDE_TESTS.md
├── README_GUIDE_DOCS_*.md     ◄── varianty: hlavní README, třída, balíček funkcí, tools
├── README_GUIDE_PROJECT.md    ◄── pyproject, changelog, py.typed, LICENSE, tests.yml, výsledný strom
├── templates/                 ◄── hotové kostry s placeholdery (README, karta, pyproject, tests.yml…)
└── examples/                  ◄── malé „zlaté“ vzory z reálných knihoven
```

Pár věcí, které bych udělal:

- **Šablony vedle pravidel.** Kostra, kterou stačí vyplnit, mě vede líp než popis.
- **Pravidlo, vzor, špatný vzor a kontrolní seznam.** Seznam „před odevzdáním“ na konci každé příručky je levný a účinný.
- **Zdůvodnění, ne jen pravidlo.** Když vím proč (např. „`bool` se odmítá, protože `"no"` je truthy“), poznám i případ, který pravidlo nepokrývá.
- **Formulář pro novou knihovnu.** Krátký dotazník (účel, veřejné API, chyby, závislosti), který nahradí dlouhé úvody. Přiložíte příručky a vyplněný dotazník a můžeme psát.
- **Mechanicky ověřitelná pravidla.** Dnes jsem pouštěl příklady nad kódem, kontroloval kotvy a počty (56 kódů, 12 chyb) a našel jsem například chybějící chybu v changelogu. To by šlo zapsat jako pravidlo („každý příklad v dokumentaci se spouští“) a později i jako skript.
- **Oddělit hotové od předběžného.** Některá pravidla se ještě ladí, tak je označit jako provizorní.
- **Psát to pro kohokoli, ne pro konkrétní nástroj.** Pak je to dobré i pro přispěvatele a vaše společná „Contributing“ sekce může na příručku odkazovat.

**K plánu tří vláken (kód, testy, dokumentace).** Princip je dobrý, ale doporučuji tři věci:

1. Každé vlákno ať vrací výstup ve stejném formátu (pravidlo, zdůvodnění, dobrý vzor, špatný vzor), aby se výsledky daly spojit mechanicky.
2. Do každého vlákna vložit reálné vzory (kód, testy, README), protože z nich vychází všechno ostatní. Testy jsem v tomto vláknu neviděl, kromě jednoho vzorku.
3. Na konci udělat spojovací vlákno, kde se přiloží všechny tři výstupy a sladí se rozpory.

Nejmechaničtější a nejrychlejší je **PROJECT** (pyproject, changelog, tests.yml, py.typed). **DOCS** bych taky mohl odvodit z toho, co je v tomto vláknu. U **CODE** a **TESTS** potřebuji vaše vzory.

Chcete, abych teď navrhl kostru příručky, tedy obsah všech částí a jeden plně rozpracovaný příklad pravidla, na kterém bychom si ověřili formát, než vlákna rozjedete?

## Dotaz:

Super a díky moc :-)

A tedy poprosím tě o tu kostru s tím že udělej to co dokážeš odvodit z tohoto vlákna tedy ten project a částečně asi ui readmes  - i když ty už asi budou obsáhlejší a je lepší si nejprve vytvořit plán rkroků :-)

Takže klidně pokračuj a něco vytvoř a uvidíme kam nás to zavede :-)

## Claude:

Skvělé. Nejdřív vytvořím nástroj, který jsem dnes dělal ručně (kontrola kotev a jmen chyb), aby šel zapsat jako pravidlo a odzkoušet na vašich readme. Pak napíšu samotnou příručku.

Skript teď prochází na skutečných readme (6 README, 12 chyb, 71 jmen) a na rozbitých hlásí přesně to, co má. Dál šablony.

Šablony jsou hotové a ověřené: TOML a YAML se po dosazení parsují. Teď samotné příručky, nejdřív PROJECT, který se dá napsat nejpřesněji.

Soubory:
SIMPLIPS_GUIDE/README_GUIDE_PROJECT.md
SIMPLIPS_GUIDE/CHANGELOG.template.md
SIMPLIPS_GUIDE/LICENSE.template
SIMPLIPS_GUIDE/README_HELPER.template.md
SIMPLIPS_GUIDE/README_MAIN.template.md
SIMPLIPS_GUIDE/check_docs.py
SIMPLIPS_GUIDE/pyproject.template.toml
SIMPLIPS_GUIDE/tests.template.yml

## Dotaz:

AHojky :-)
Se nám to včera přerušilo kui kreditům, které jsou už tedy obnovené :-) A tedy oba soubory jsem od tebe dostal a jen tedy takto ještě poprosím aby jsi dokončil myšlenku :-)

## Claude:

Rovnou jsem z toho vlákna napsal první verzi příručky pro testy, `README_GUIDE_TESTS.md`, a k ní šablonu `conftest.template.py` (patří do `templates/`). Z toho se líp posoudí, co k tomu dodám, než z popisu. Ke 30 odkazům uvnitř souboru jsem použil tvůj `check_docs.py` a žádný není rozbitý. Příručka je ve stejném stylu jako `README_GUIDE_PROJECT.md` včetně stavu, obsahu a částí „Gotchas" a „Open questions".

## Co jsem k testování přidal

- **Rozložení a pojmenování:** zrcadlová struktura, zachování podtržítek a velikosti písmen (`test__is_dumb_terminal.py`), proč nejsou v `tests/` žádné `__init__.py`, a co dělat, kdyby se někdy názvy srazily.
- **Principy se zdůvodněním:** očekávané hodnoty ručně jako literály, jedno chování na jeden test, test nezávislý na stroji a zdokumentovaná překvapení uchycená testem.
- **Pravidlo pro chyby:** vždy `ParamError`, `error_name` a zabalená vestavěná výjimka (`TypeError`/`ValueError`), `label` jen tam, kde nese informaci, a nikdy text zprávy.
- **Kontrolní seznam podle druhu kódu:** konstanta, regulární výraz, přísná funkce, normalizátor, neměnná třída, builder, přepínač, context manager s dekorátorem a re-exporty. Pro nový soubor se najde jeho druh a začne se z hotového seznamu případů. Z celé příručky to bude nejužitečnější, protože přesně tohle jsi chtěl místo dlouhých úvodů.
- **Prostředí a globální stav:** `conftest.py`, `monkeypatch`, falešné streamy a spouštění modulu znovu bez registrace.
- **Vlákna, async úlohy a context variables:** vzory s timeouty a `finally`.
- **Souhrnné testy definičních složek a test veřejného API:** přesně tak, jak jsme je dělali.
- **Ověřování:** pokrytí, ruční kontrola zanesenou chybou (mutation check) a CI. Přidal jsem i poznámku, že ověření AI v sandboxu nahrazuje chybějící knihovny náhražkami, takže skutečné ověření je až tvůj běh.
- **Předávání po dávkách:** pořadí podle závislostí, soubory se značkami a seznam souborů s pozorováními.
- **Gotchas z tohoto vlákna:** například `"_DESIGN_NOTES".isupper()` je `True`, `bool` je `int`, `\d` bere i číslice jiných písem a po `from .RED import RED` je atribut balíčku stylem, ne modulem.

## Co chybí a co z toho vlákna nedokážu

Část „Testing tools of other simplibs libraries" je zatím jen kostra s jedním řádkem o `simplibs-exception`. Je v něm jen to, co říká její hlavní README o `assert_exception_class`, a označil jsem ji jako provizorní. Jak se ty nástroje opravdu používají, z toho vlákna nevím. Stejně tak nevím, podle jakého vzoru jsi psal testy validačních raiserů, protože ty jsem neviděl. Až mi předáš `README_TESTING.md` z exception a jeden z tvých testů raiserů (např. `test_raise_color_out_of_range_error.py`), doplním tu část podle skutečných vzorů.

Ke každé knihovně s vlastním testovacím nástrojem navrhuji stejný postup: jeden řádek v tabulce, krátká sekce „kdy ho použít" a jeden ukázkový test.

## Jedna oprava v `README_GUIDE_PROJECT.md`

Ve větě o `tests.yml` se píše, že autouse fixture odstraňuje proměnné prostředí a volá `reset_styles_enabled()`. Skutečný `conftest.py` to dělá jinak: autouse fixture vrací globální přepínač do původní polohy a odstranění proměnných je zvláštní fixture `clean_environment`, kterou si test vyžádá sám.

Najdi (věta začíná na konci odrážky „Tests that depend on the environment…"):

> In `simplibs-style` that means an autouse fixture that removes `NO_COLOR`, `FORCE_COLOR` and `TERM` with `monkeypatch.delenv(..., raising=False)` and calls `reset_styles_enabled()` after each test.

Nahraď za:

> In `simplibs-style` that means a `tests/conftest.py` with an autouse fixture that puts the global switch back after every test, and an opt-in fixture `clean_environment` that removes `NO_COLOR`, `FORCE_COLOR` and `TERM` with `monkeypatch.delenv(..., raising=False)` (see [README_GUIDE_TESTS](README_GUIDE_TESTS.md#environment-and-global-state)).

Chceš-li, můžeme dál rozvést tu část o testování raiserů, jakmile mi pošleš oba podklady z exception.

Soubory:
SIMPLIPS_GUIDE/README_GUIDE_TESTS.md
SIMPLIPS_GUIDE/conftest.template.py


# 2. Rozenrání myšlenky ve vlákně kde jsme řešili testy řešeno před posledním dotazem předchozí komunikace)

## Dotaz:

Super a díky moc .-)

A tedy tím máme k této knihovně hotovo protože dokumentaci mám :-)

A tedy to na co bych chtěl využít zde ještě ten volný kredit je rozšíření této myšlenky, z vlákna kde jsem řešil dokumentaci:

A tedy zde jsou i soubory které jsi mi stihl tam vytvořit než se vyčerpal kredit:

A tedy to co by mě zajímalo je tvůj příspěvek ze strany testování, kde tedy nevím coa jak předávat protože testy děláš víceméně sám, ale třeba to s čím jsi se moc nesetkal tak že některkkéknihovny jako třeba ta exception mají vlastní předpřipravnou estovací logiku v testing složce a tedy to by byla asi samostatná část popsat knihovny které to mají a jaké nástroje to jsou a k čemu se používají - a tedy to asi není zdae na tebe takto bez podkladů - ale spíše jen že i část pro testování bde obsahovat užitečné informace a ted yzajímalo by mě to nyní z tohoto pohledu které máš díky tomuto vláknu co by jsi k tomu přidal a jak by jsi tu myšlenku rozvedl dál, a co bys byl k tomu schopný dodat :-)

## Claude:

Rovnou jsem z toho vlákna napsal první verzi příručky pro testy, `README_GUIDE_TESTS.md`, a k ní šablonu `conftest.template.py` (patří do `templates/`). Z toho se líp posoudí, co k tomu dodám, než z popisu. Ke 30 odkazům uvnitř souboru jsem použil tvůj `check_docs.py` a žádný není rozbitý. Příručka je ve stejném stylu jako `README_GUIDE_PROJECT.md` včetně stavu, obsahu a částí „Gotchas" a „Open questions".

## Co jsem k testování přidal

- **Rozložení a pojmenování:** zrcadlová struktura, zachování podtržítek a velikosti písmen (`test__is_dumb_terminal.py`), proč nejsou v `tests/` žádné `__init__.py`, a co dělat, kdyby se někdy názvy srazily.
- **Principy se zdůvodněním:** očekávané hodnoty ručně jako literály, jedno chování na jeden test, test nezávislý na stroji a zdokumentovaná překvapení uchycená testem.
- **Pravidlo pro chyby:** vždy `ParamError`, `error_name` a zabalená vestavěná výjimka (`TypeError`/`ValueError`), `label` jen tam, kde nese informaci, a nikdy text zprávy.
- **Kontrolní seznam podle druhu kódu:** konstanta, regulární výraz, přísná funkce, normalizátor, neměnná třída, builder, přepínač, context manager s dekorátorem a re-exporty. Pro nový soubor se najde jeho druh a začne se z hotového seznamu případů. Z celé příručky to bude nejužitečnější, protože přesně tohle jsi chtěl místo dlouhých úvodů.
- **Prostředí a globální stav:** `conftest.py`, `monkeypatch`, falešné streamy a spouštění modulu znovu bez registrace.
- **Vlákna, async úlohy a context variables:** vzory s timeouty a `finally`.
- **Souhrnné testy definičních složek a test veřejného API:** přesně tak, jak jsme je dělali.
- **Ověřování:** pokrytí, ruční kontrola zanesenou chybou (mutation check) a CI. Přidal jsem i poznámku, že ověření AI v sandboxu nahrazuje chybějící knihovny náhražkami, takže skutečné ověření je až tvůj běh.
- **Předávání po dávkách:** pořadí podle závislostí, soubory se značkami a seznam souborů s pozorováními.
- **Gotchas z tohoto vlákna:** například `"_DESIGN_NOTES".isupper()` je `True`, `bool` je `int`, `\d` bere i číslice jiných písem a po `from .RED import RED` je atribut balíčku stylem, ne modulem.

## Co chybí a co z toho vlákna nedokážu

Část „Testing tools of other simplibs libraries" je zatím jen kostra s jedním řádkem o `simplibs-exception`. Je v něm jen to, co říká její hlavní README o `assert_exception_class`, a označil jsem ji jako provizorní. Jak se ty nástroje opravdu používají, z toho vlákna nevím. Stejně tak nevím, podle jakého vzoru jsi psal testy validačních raiserů, protože ty jsem neviděl. Až mi předáš `README_TESTING.md` z exception a jeden z tvých testů raiserů (např. `test_raise_color_out_of_range_error.py`), doplním tu část podle skutečných vzorů.

Ke každé knihovně s vlastním testovacím nástrojem navrhuji stejný postup: jeden řádek v tabulce, krátká sekce „kdy ho použít" a jeden ukázkový test.

## Jedna oprava v `README_GUIDE_PROJECT.md`

Ve větě o `tests.yml` se píše, že autouse fixture odstraňuje proměnné prostředí a volá `reset_styles_enabled()`. Skutečný `conftest.py` to dělá jinak: autouse fixture vrací globální přepínač do původní polohy a odstranění proměnných je zvláštní fixture `clean_environment`, kterou si test vyžádá sám.

Najdi (věta začíná na konci odrážky „Tests that depend on the environment…"):

> In `simplibs-style` that means an autouse fixture that removes `NO_COLOR`, `FORCE_COLOR` and `TERM` with `monkeypatch.delenv(..., raising=False)` and calls `reset_styles_enabled()` after each test.

Nahraď za:

> In `simplibs-style` that means a `tests/conftest.py` with an autouse fixture that puts the global switch back after every test, and an opt-in fixture `clean_environment` that removes `NO_COLOR`, `FORCE_COLOR` and `TERM` with `monkeypatch.delenv(..., raising=False)` (see [README_GUIDE_TESTS](README_GUIDE_TESTS.md#environment-and-global-state)).

Chceš-li, můžeme dál rozvést tu část o testování raiserů, jakmile mi pošleš oba podklady z exception.

Soubory:
SIMPLIPS_GUIDE/conftest.template_2.py
SIMPLIPS_GUIDE/README_GUIDE_TESTS_2.md

## Dotaz:

SUper a díky moc :-)
a tedy proššel jsem všechny dokumentace a zde jsou všechny které se váží k testům (tedy až na jeden bulk pro objekt) - ale pro představu asi dostačující :-)

S tím, že nejvíce je používán assert pro testování validačních logik, a ostatní jsou zatím spíše pro testování vnitřních kodu a pro případ že by si na knihvoně někdo stavěl vlastní kod tak by mohl použít na testování stejné nástroje :-)
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/asserts/README_ASSERTS_CLASS.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/asserts/README_ASSERTS_FIELDS.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/asserts/README_ASSERTS_FUNCTIONS.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/orchestrators/README_BULK_TEST.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/orchestrators/README_CLASS.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/orchestrators/README_FUNCTION.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/tools/README_FUNC_CASE.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/tools/README_KWARGS.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/tools/README_MAYBE_SUBSET.md
LIBS/01-02__EXCEPTION/simplibs-exception/docs/testing/README_TESTING.md
LIBS/01-03__RULES/simplibs-rules/docs/testing/README_TESTING_ASSERTS_RULE_CONTRACT.md
LIBS/01-04__VALIDATE/simplibs-validate/docs/testing/README_ASSERTS_TYPE_CONTRACT.md
LIBS/01-04__VALIDATE/simplibs-validate/docs/testing/README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md
LIBS/01-04__VALIDATE/simplibs-validate/docs/testing/README_ASSERTS_VALIDATE_WARPER.md
LIBS/01-06__ACTION/simplibs-actions/docs/README_TESTING_ASSERT_ACTION.md
LIBS/01-06__ACTION/simplibs-actions/docs/README_TESTING_ASSERT_ACTION_ALIAS.md
LIBS/01-09__REGEX/simplibs-regex/docs/README_REGEX_TESTING.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_TESTING_OVERVIEW.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_OBJECT_TESTING.md
LIBS/01-07__OBJECT/simplibs-object/docs/testing/README_MIXIN_TESTING.md

A ted yzde jeden za všechny ukázka z knihovny style na které jme pracovali nyní, tedy zd eje kod výjimky:

```
from typing import Any, NoReturn
from simplibs.exception import ParamError


def raise_use_style_not_bool_error(
    value: Any,
) -> NoReturn:
    """Raise ParamError when `use_style` is neither None nor a bool.

    Args:
        value: The rejected value.
    """

    # 1. Raise structured ParamError wrapping a TypeError
    raise ParamError(
        error_name="STYLE_USE_STYLE_NOT_BOOL",
        label="use_style",
        value=value,
        problem="Only True, False or None can decide whether this call is styled.",
        expected="True, False, or None to follow the current setting.",
        how_to_fix=(
            "Pass True to force styling, or False to force plain text.",
            "Leave `use_style` out to follow the current setting.",
        ),
        exception=TypeError,
    )


_DESIGN_NOTES = """
# raise_use_style_not_bool_error — "no" Is Truthy

## Purpose
`RED("x", use_style="no")` would read the string as true and style the text,
the opposite of what was meant. The mistake is refused where it is made.
"""

```

A zd ejejí test:

```
import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.exception import ParamError
from simplibs.style.base_class._validations import raise_use_style_not_bool_error


@pytest.mark.parametrize("value", ["no", "yes", "", 1, 0, 3.14, [], ["x"], {"a": 1}])
def test_raise_use_style_not_bool_error_contract(subtests, value) -> None:
    """Verify raise_use_style_not_bool_error produces a well-formed ParamError card."""

    assert_exception_function(
        subtests,
        raise_use_style_not_bool_error,
        invalid_params=(value,),
        exception_type=ParamError,
        error_name="STYLE_USE_STYLE_NOT_BOOL",
        label="use_style",
        expected="True, False, or None to follow the current setting.",
        value=value,
        problem="Only True, False or None can decide whether this call is styled.",
        how_to_fix=(
            "Pass True to force styling, or False to force plain text.",
            "Leave `use_style` out to follow the current setting.",
        ),
        exception=TypeError,
        verbose=False,
    )
```

A tedy nevím jak to uchopit takže by mě zajímal tvůj pohled na věc, zda to jen stručně zmínit a odkázat na redme příslušných knihven a nebo postat na příkladu assert_exception_function, či nějak jinak :-)

Tak něco navrhni co yby ti přišlo v souladu s tím co chceme vytvořit, a uvidíme :-)

## Claude:

Soubory:
SIMPLIPS_GUIDE/section_testing_tools.md
SIMPLIPS_GUIDE/section_testing_validation_raisers.md

## Dotaz:

AHojky :-)

Se nám to včera přerušilo kui kreditům, které jsou už tedy obnovené :-) A tedy oba soubory jsem od tebe dostal a jen tedy takto ještě poprosím aby jsi dokončil myšlenku :-)

## Claude:

Dokončuji úvahu a k ní patří i úpravy v `README_GUIDE_TESTS.md`. Všechny jsem si předem vyzkoušel na kopii příručky. Každý „najdi" text se v souboru vyskytuje právě jednou a odkazy uvnitř stránky po úpravě sedí.

## Jak bych to uchopil

Navrhuji kombinaci. Parametry jednotlivých nástrojů bych do příručky nepřepisoval, protože každý README je jediný zdroj pravdy a kopie by časem zastarala. Příručka k tomu přidává tři věci, které žádný jednotlivý README nedokáže:

- **Mapu:** pro jaký kód sáhnout po kterém nástroji. Je to tabulka s balíčkem a názvem README, kam se pak podívat (první soubor).
- **Společný kontrakt** všech nástrojů: fasáda nad malými assert funkcemi, `subtests` první a zbytek jen jako klíčové argumenty, `verbose`/`intro`/`deep_check`, `UNSET` znamená „nekontroluj" a vrací se to, co nástroj sestavil nebo zachytil. Když ho znám, napíšu volání jakéhokoli nástroje ještě před přečtením jeho README. Z jednotného vzoru se také dá odvodit zadání, jak se má stavět nástroj pro novou knihovnu.
- **Jeden propracovaný příklad** u nástroje, který používáš nejvíc, tedy `assert_exception_function` na validačním raiseru. Je v druhém souboru a vychází z tvého `raise_use_style_not_bool_error`.

Při psaní příkladu jsem narazil na dvě věci:

- **Nejde o rozpor s dřívějším pravidlem:** u volajícího kódu se kontroluje jen `ParamError`, `error_name` a zabalená výjimka. Celou kartu (`problem`, `expected`, `how_to_fix`) zkouší jen test samotného raiseru, protože je to jediný smysl raiseru. Karta je tak zafixovaná na jednom místě.
- **`assert_exception_function` porovnává textová pole ve výchozím stavu přes obsažení (`in`).** Mírně přeformulovaná nebo zkrácená karta tak může projít. Pokud je přesný text součástí kontraktu, existuje `exact_match=True`. Ve `style` jsem to nezkoušel, takže v příručce to je jen doporučení k vyzkoušení na jednom raiseru s tuple `how_to_fix`.

## Úpravy v `README_GUIDE_TESTS.md`

**1. Řádek se stavem na začátku.** Najdi:

> 🟡 Provisional: [Testing tools of other simplibs libraries](#testing-tools-of-other-simplibs-libraries) (to be filled from the libraries themselves) and the [mutation check](#verifying-the-tests) (done by hand so far).

Nahraď za:

> 🟡 Provisional: the [mutation check](#verifying-the-tests) (done by hand so far) and the table of [testing tools](#testing-tools-of-other-simplibs-libraries) (to be extended with every new tool).

**2. Obsah.** Najdi řádek `* [Testing errors](#testing-errors)` a nahraď za dva řádky:

```
* [Testing errors](#testing-errors)
* [Testing validation raisers](#testing-validation-raisers)
```

**3. Odkaz v části „What gets a test file".** Najdi:

> (see [Testing tools](#testing-tools-of-other-simplibs-libraries))

Nahraď za:

> (see [Testing validation raisers](#testing-validation-raisers))

**4. Celá sekce o nástrojích.** Najdi sekci, která začíná nadpisem `## Testing tools of other simplibs libraries` a končí těsně před nadpisem `## Checklist before the tests are done`. Nahraď ji celým obsahem souboru `section_testing_tools.md`.

**5. Nová sekce o raiserech.** Najdi řádek `## What to cover, per kind of code` a nahraď ho obsahem souboru `section_testing_validation_raisers.md`, za nímž pokračuje tento původní nadpis (soubor končí oddělovačem `---`).

**6. Kontrolní seznam.** Najdi:

> - [ ] Every validating function has an accepted table and a refused table; every refusal asserts
>       `error_name` and the wrapped built-in.

Za tento odstavec přidej nový řádek:

> - [ ] Every validation raiser has a test with `assert_exception_function` that pins its whole card.

**7. Otevřené otázky.** Najdi:

> * **Testing the validation raisers.** The author wrote them with `simplibs-exception` tooling; the
>   pattern is to be described here from those tests.

Nahraď za:

> * **One file per raiser or one bulk test per folder.** `simplibs-style` uses the first; `simplibs-exception`
>   uses the second for its own subsystem. Which one the mirror rule allows is not decided.
> * **Exact matching of card text.** `exact_match=True` has not been tried on the raisers of `simplibs-style`.
> * **A guide for building a testing tool** for a new library; the shared contract above is its start.

Nejdůležitější otevřená otázka je ta první: příručka teď popisuje dva tvary testování raiserů (soubor na raiser, nebo hromadný test na složku) a mně nepřísluší vybrat. Dnes `style` používá první a `exception` druhý, ale každý o jiné věci. Dej vědět, kterou cestu preferuješ, a v příručce ji zapíšu jako pravidlo.

## Drobnosti v README

Při čtení jsem narazil na pár chyb v tvých README. Nic z toho není součástí příručky, takže je to nepovinné.

- **`README_TESTING_ASSERT_ACTION.md`** (bod 2 v „Execution Flow") má rozbitou sazbu. Najdi `reads \action.is_async`` (do konce následujícího řádku) a nahraď za:

  ```
  reads `action.is_async`
     unless `is_async` is explicitly passed.
  ```

- **`README_CLASS.md`:** najdi `serializátor` a nahraď za `serializer`.
- **`README_OBJECT_TESTING.md`:** v obsahu najdi `` `ssert_ `` (dvakrát) a nahraď za `` `assert_ ``.
- **Názvy souborů** `README_ASSERTS_VALIDATE_WARPER.md` (WRAPPER) a `README_MAYBE_SUBSET.md` (SUBTEST) mají překlep. Kdybys je přejmenoval, upravím odkazy v tabulce nástrojů.


# 3. Diskuze ohledne celého projektu ve vlákně kde jsme se věnovali kodum


## Dotaz:



## Claude:



## Dotaz:



## Claude:



## Dotaz:



## Claude:



## Dotaz:



## Claude:



