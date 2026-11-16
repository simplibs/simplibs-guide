## Co je `simplibs`

`simplibs` je rodina malých, na sebe navazujících Python knihoven. Každá řeší jednu věc pořádně a další knihovna nad ní staví — místo jedné velké knihovny, kde je všechno propletené, tu vzniká **skládačka vrstev**, kde každá vrstva má jasně danou odpovědnost a dá se používat i sama o sobě.

Celý systém stojí na jedné sdílené filozofii: kód má být čitelný na první pohled, atomizovaný do malých jednotek, defenzivní (počítá s tím, že se něco pokazí) a má vysvětlovat *proč* je věc udělaná tak, jak je, ne jen *co* dělá.

---

## Vrstva 1: `simplibs-exception` — jazyk, kterým spolu mluví chyby

Základ celého systému. Běžná Python výjimka ti řekne *kde* to spadlo, ale nechá tě hádat *co* přesně bylo špatně a *jak* to opravit. `simplibs-exception` mění výjimku z otravné havárie na **strukturovanou diagnostickou kartu** — má pole jako `expected` (co se čekalo), `value` (co přišlo), `problem` (co přesně nesedí) a `how_to_fix` (konkrétní návod). Vypadá to jako hezky naformátovaná karta v terminálu, ne jako suchý traceback.

Kromě samotné třídy `SimpleException` knihovna nabízí i rodinu předpřipravených výjimek (`ParamError`, `ValidationError`, `NotFoundError`...), které si každá další `simplibs` knihovna půjčuje místo toho, aby si vymýšlela vlastní.

A — což je důležité pro zbytek systému — obsahuje i vlastní **testovací nástroje** (`assert_exception_function` a spol.), které umí jedním voláním ověřit, že nějaká funkce správně chytá vstup a vyhazuje správně strukturovanou chybu. Tenhle testovací vzor se pak opakuje ve všech dalších vrstvách.

---

## Vrstva 2: `simplibs-rules` — jazyk, kterým se definují pravidla

Nad `exception` stojí `simplibs-rules`. Řeší jedinou otázku: **"splňuje tahle hodnota danou podmínku?"** — nic víc. `Rule` nikdy hodnotu netransformuje, jen odpovídá ano/ne, a když odpoví ne, umí vyrobit tu strukturovanou diagnostickou kartu z `exception` vysvětlující proč.

Klíčová věc je, že se pravidla dají skládat obyčejnými Python operátory:

```python
is_integer & greater_than(0)      # obě podmínky zároveň
is_string | is_none               # aspoň jedna z podmínek
~is_blank                         # negace
```

Pravidlo takhle poskládané se dá použít dvěma způsoby — buď se ho rovnou zeptáš (`rule.is_valid(hodnota)`), nebo ho necháš validovat a případně vyhodit výjimku (`rule.validate(hodnota)`).

A protože pravidla umí popsat i celé typové konstrukce (`list[int]`, `dict[str, int] | None`...), jsou zároveň stavebním kamenem pro automatickou typovou validaci ve vrstvě nad nimi.

Tahle knihovna má tedy dvojí využití — dá se z ní stavět jak validace hodnot, tak definice typů.

---

## Vrstva 3: `simplibs-validate` — automatizace validace

`simplibs-rules` ti dá stavební kameny (pravidla), ale pořád bys je musel ručně volat na každém místě, kde chceš něco zkontrolovat. `simplibs-validate` tohle zautomatizuje. Klíčový nástroj je dekorátor `@validate_call` — okoukne typové anotace funkce a při každém volání automaticky zkontroluje, že parametry sedí, aniž bys do funkce psal jediný řádek kontrolní logiky:

```python
@validate_call
def create_user(age: int, name: str) -> None:
    ...   # age a name se validují samy, na základě anotací
```

Vedle toho má i `validate_dataclass` (totéž pro dataclassy), `log_this` (automatické logování volání funkce — vstup, výstup, čas, výjimky, bez psaní logovacího kódu) a pár menších pomocníků.

---

## Vrstva 4: `simplibs-types` — pojmenované typy

Tahle knihovna řeší poslední kousek: **pojmenování** opakovaně používaných typových omezení. Místo aby sis pořád psal `Annotated[int, greater_than(0)]`, máš k dispozici hotový `PositiveInt` a podobné předpřipravené typy.

Zajímavé je, jak se tahle knihovna dnes (podle toho, cos mi řekl) posunula: typy už nejsou postavené přes `validated_type()` z `validate`, ale čistě přes `Annotated` definice. Má to dva efekty — bezparametrové typy teď správně fungují s IDE našeptávačem, a knihovna už navíc nepotřebuje `simplibs-validate` jako závislost. Je tedy štíhlejší a méně provázaná, i když typy samy o sobě z `Rule` (z `rules`) pořád vycházejí.

---

## Vrstva 5: `simplibs-actions` — akce jako stavební kámen procesů

A tady jsme teď pracovali my. `simplibs-actions` je pomyslné pokračování téhle cesty — bere vše, co doteď vzniklo (`rules` pro podmínky, `validate` pro automatickou validaci, `exception` pro diagnostiku), a staví na tom **další úroveň abstrakce**: ne "je tahle hodnota validní", ale **"proveď s touhle hodnotou něco a vrať výsledek, se kterým bude pracovat další krok v řadě"**.

`Action` je tedy jeden příkaz schovaný do objektu — vezme vstup, něco s ním udělá, něco vrátí. Klíčová vlastnost je, že se akce dají skládat stejně přirozeně jako pravidla v `rules`, jen jinými operátory:

```python
strip_action >> upper_action >> save_action   # sekvence — výstup jednoho je vstup dalšího
action_a & action_b                            # paralelně, stejný vstup, tuple výsledků
risky_action | fallback_action                  # zkus první, při chybě druhý
```

Libovolná obyčejná funkce se stane akcí jedním dekorátorem (`@to_action`) — a pod kapotou se jí automaticky dostane plně typovaná konstrukce, validace parametrů přes `validate_call`, logování přes `log_this` a strukturované diagnostiky přes `exception`. Nic z toho nemusíš psát ručně.

Kromě samotných akcí knihovna nese i vlastní testovací nástroj (`assert_action`), který jedním voláním ověří celý deterministický kontrakt akce — a to platí nejen pro akce vestavěné v této knihovně, ale i pro akce, které si postaví jakákoli knihovna nad ní.

---

## Kde to celé směřuje

`actions` je zároveň i **vrchol** téhle evoluce (nic dalšího abstraktnějšího nad "spusť krok, dostaň výsledek" nepotřebuješ) a zároveň **základní kámen** pro to, co přijde dál — další mikroknihovny (třeba pro práci s cestami a soubory) budou kromě svých samostatných funkcí nabízet i vlastní doménu `actions`, tedy hotové kroky postavené právě na této knihovně. A nad těmi vznikne další patro — knihovny, které z hotových akcí skládají celé pipeline procesy pro konkrétní úlohy (jako `code_extractor`), včetně předpřipravených presetů pro nejčastější situace.

Jinými slovy: `exception` → `rules` → `validate`/`types` → `actions` je cesta od "umět diagnostikovat chybu" přes "umět popsat pravidlo" a "umět pravidlo automaticky vynutit" až po "umět z ověřených kroků poskládat celý proces" — a každá vrstva tu předchozí jen znovupoužívá, nikdy nepřepisuje.