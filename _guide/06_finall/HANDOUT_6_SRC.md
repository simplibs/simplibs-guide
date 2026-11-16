# 📨 Handout 6: náměty pro `src/` knihovny `simplibs-guide`

Sestaveno 13. 11. 2026 na konci vlákna „podklady a struktura“. Je to **první zpráva vlákna, které postaví `src/`**. Dnes je v něm jen prázdná kostra
`src/simplibs/guide/{cli,tools,logic}` s prázdnými `__init__.py`. Co je zjištěno z podkladů, je tak napsáno; co jsem neviděl, je označeno.
Kdykoli je rozpor mezi handoutem a přiloženým souborem, **vyhrává soubor**. 🟡 = návrh nebo nerozhodnuto.

Pravidla spolupráce jsou v Handoutu 5, oddíl 1 (přilož ho). Hlavní body: česky a klidně, jedna věc najednou, nejvýš jedna otázka, před dávkou domluvit obsah,
žádné zipy, kód jako **očíslované** dávky `# >>> cesta` (nikdy dvě pod stejným jménem), úplný seznam změn. Kód se píše podle guide kódu (`docs/code/`), testy podle guide testů.

---

## 1. Co od `src/` autor chce

Verze `0.1.0` má dotáhnout, co jde; zbytek přinese používání. Tři drobné úkoly, od nejsnazšího:

1. **Založit pracovní prostředí nové knihovny.** Z názvu knihovny vytvořit všechny složky a soubory, které jsou aspoň zčásti deterministické: co se nemění, se zkopíruje celé (např. `LICENSE`),
   co se musí na konci dopsat, vznikne s tokeny, značkami `TODO(simplibs)` a nápovědou. Přesně tak, jak to dnes popisují šablony a `MANIFEST`.
2. **Zkontrolovat knihovnu před uploadem.** Projít soubory, ověřit, že je v nich vše, co má být, a **vypsat do terminálu, co našla**. Autor posoudí, zda jde o záměr, nebo chybu. Nic neopravuje.
3. **Pomocníci pro práci s kódem a AI** (až úplně nakonec): rozbalení dávky, aplikace patche, zip, který vynechá vše z `.gitignore`.

Příkazy v terminálu mají být tenkou vrstvou nad funkcemi. Hlavní README guide se píše až po `docs/` i `src/`.

---

## 2. Podrobněji

### 2.1 Založení knihovny (scaffold)

* Vstup: jméno (`extractor-python`); z něj `IMPORT`, `UPPER` a rok. Zdroj: `MANIFEST` (zdroj, cíl, druh `copy`/`tokens`/`fill`/`empty`, stav `pending` se přeskočí).
* Chování z Handoutu 4: dotazy (jméno, popis, závislosti), `--force`, `--dry-run`, výpis dalších kroků; `.venv` nevytváří, `git init` volitelně; na konci kontrola, že nezůstal token `@@…@@`.
* Je to z velké části kopie s nahrazením tokenů, takže logika je malá. Obtížnější bude hlídání, aby se nepřepsalo existující.

### 2.2 Kontrola před uploadem (checks)

Kandidáti na kontroly (zdroj pravidla je v guide; **neviděl jsem finální kapitoly 7 a 8 guide struktury**, proto je to návrh k ověření):

* soubory z `MANIFEST` existují; kopie (`.gitignore`, `.gitattributes`, `tests.yml`) jsou shodné se šablonou;
* v souborech nezůstal `TODO(simplibs)`; v README nezůstalo `<…>` ani `<!--` (podle 4.7 guide struktury);
* verze v `pyproject.toml`, nadpisu CHANGELOGu (a případně tagu a názvu Release) je stejná; verze Pythonu na všech místech (`requires-python`, klasifikátory, matice `tests.yml`, odznak, README);
* závislosti v `pyproject` odpovídají importům `simplibs.*`; názvy chyb v kódu, README a CHANGELOGu jsou stejné; jména z `__all__` jsou v README a v `test_public_api.py`;
* odkazy a kotvy v README fungují; v `docs/` mají všechny soubory LF; `fail_under = 100`, `py.typed` a `package-data` na svém místě;
* strom `tests/` zrcadlí `src/`; kotvy a `_DESIGN_NOTES` v kódu (nápad `check_code`, zatím jen možnost).

Zárodek je **`check_docs.py`** z prvního pokusu (v kontrole odkazů a kotev, jmen chyb a veřejných jmen). Slepá místa: čte jen `docs/README_*.md` v jedné úrovni, jeden prefix, nehlídá `TODO(simplibs)` ani `<…>`,
přeskakuje cizí odkazy. Handout 4 tvrdí, že `check_links` existuje, Handout 3, že nebyl; `check_docs.py` odkazy kontroluje sám.
Návrh: **každá kontrola je jedna funkce, která vrací seznam nálezů**, výpis a návratový kód (0 nebo 1) jsou tenká vrstva.
Otevřené: jak označit **záměrnou odchylku**, aby ji kontrola příště nehlásila (soubor s výjimkami, komentář?).

### 2.3 Pomocníci (až nakonec)

* **`unpack`** rozbalí dávku `# >>> cesta` (dnešní `create_files`: prázdný obsah zapíše `\n`, chybí `--dry-run`, název dávky je pevná konstanta).
* **`patch`** nahradí text, který sedí právě jednou, a nezapíše nic, dokud nesedí všechno (dnešní `patch.py.tmpl`).
* **`zip`** zabalí složku bez všeho, co ignoruje `.gitignore` (dnešní `_create_code_zip.py`, neviděl jsem ho). Nápad k ověření: seznam souborů z `git ls-files --cached --others --exclude-standard`;
  nepotřebuje žádnou závislost, jen nainstalovaný git. Do té doby neověřeno.

---

## 3. Rozhodnutí, která stojí za rozmyšlení

### 3.1 Kde žijí šablony a texty

Vlákno o struktuře rozhodlo, že texty, šablony i nástroje budou **v kole** (verze guide = verze standardu). Dnes jsou šablony v `docs/<oblast>/templates/` a ty se do kola nedostanou.
Build knihoven simplibs je `setuptools`; ten do kola vezme jen soubory uvnitř balíčku (soubory mimo balíček by chtěly kopírování, symlink nebo jiný build backend; `pyproject.toml` této knihovny jsem neviděl).

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| **A. Šablony a `MANIFEST` do `src/simplibs/guide/…/templates/<oblast>/`, texty zůstávají v `docs/`** | funguje po `pip install`; jedna cesta pro nástroje; sedí s autorovým původním nápadem (v `docs` jen README) | guide a jeho šablona jsou od sebe, odkazy vedou přes složky |
| **B. Šablony zůstanou v `docs/`, do kola se kopírují při sestavení** | soudržnost oblastí zůstane | build je složitější, a kopie musí hlídat test |
| **C. Nástroj čte jen z klonu repozitáře** | nejjednodušší | po `pip install` nejde nic založit, a odporuje rozhodnutí „v kole“ |

Doporučení: **A** pro vše, co nástroje čtou (šablony, šablony skriptů, `MANIFEST`), a texty ponechat v `docs/`. Samotné texty v kole stačí přidat později, pokud je nějaký příkaz bude vypisovat.
Neověřeno: zda `package-data` převezme i soubory s tečkou na začátku (`.gitignore.tmpl`); ověřit stejně jako `py.typed` (`pip wheel . --no-deps`, `python -m zipfile -l`).
Až se místo ustálí, přijde oprava odkazů a `MANIFEST` (zdroje dnes ukazují na `structure_guides/…` a `.template`).

### 3.2 Jedno skriptové řešení, nebo šablony a funkce

Autorův nápad: skript `create_files` a dávka s **vloženými šablonami** v jednom; stačí je dát do složky a spustit, bez terminálového příkazu. Líbí se mu elegance; obava je **zdvojení dat** (část v `docs`, část v textu dávky).

| Možnost | Výhoda | Nevýhoda |
|---|---|---|
| 1. Ručně vedený skript s vloženými daty | jedna dvojice souborů, přenosné | dva zdroje pravdy, drift |
| 2. Šablony ve složce a funkce nad nimi, příkaz jen volá funkci | jeden zdroj, malá logika | nelze použít bez instalace |
| 3. **Varianta 2 a z ní vygenerovaný samostatný balíček** (skript + dávka) příkazem typu `export` | jeden zdroj a zároveň přenosné; stejný jazyk dávek `# >>> cesta` jako ve Workflow | vygenerovaný soubor musí být vždy aktuální |

Doporučení: **3**. Zdrojem pravdy zůstanou šablony a `MANIFEST`; samostatná dvojice vznikne generováním (a buď se nekomituje, nebo ji hlídá test „vygenerované = uložené“).
Hodí se to i k původnímu cíli: AI dostane jen dvojici souborů a prostředí vznikne bez terminálového příkazu.

### 3.3 Vrstvy a jména

V kostře jsou `logic/`, `tools/` a `cli/`. Návrh významu (autor rozhodne): `logic/` čisté funkce (scaffold, kontroly, práce s dávkami); `cli/` tenký vstup (`argparse`, návratový kód);
`tools/` zatím nejasné; možná veřejné obaly nebo exportér, případně sloučit s `logic/`. Jména příkazů jsou jen nápad: `new`, `check`, `unpack`, `patch`, `zip`, `export`.
Entry point podle guide struktury: `simplibs-guide = "simplibs.guide.cli:run_cli"`, funkce vrací návratový kód.

### 3.4 Pravidla kódu knihovny

Knihovna je **bez závislostí**, tedy i bez `simplibs-exception`; vlastní chyby jsou výjimkou z pravidla o kartách, kterou musí guide kódu popsat (Handout 4, oddíl 2). Jinak platí guide kódu:
atomizované soubory, `_validations/raise_*`, `_DESIGN_NOTES`, kotvy, zrcadlené testy, 100 % pokrytí. Testy samotného nástroje budou prvním skutečným použitím guide testů pro druh „tools“, který zatím popsaný není.
Užitečné testy: každý soubor z `MANIFEST` existuje, tokeny šablon jsou z uzavřeného seznamu, kopie jsou shodné s výsledkem, scaffold do `tmp_path` projde vlastními kontrolami.

---

## 4. Návrh pořadí

1. Rozhodnout 3.1 (kam šablony) a 3.3 (významy složek).
2. Funkce scaffoldu a jejich testy; potom tenký příkaz `new`.
3. Zobecnit `check_docs.py` (kořen, rekurze, více prefixů, `TODO(simplibs)`, `<…>`), pak postupně další kontroly po jedné.
4. Pomocníci (`unpack`, `patch`, `zip`), nakonec `export`.
5. README příkazů, CHANGELOG, první vydání `0.1.0` podle `README_GUIDE_RELEASE` a zkouška na opravdu nové knihovně.
6. Oprava odkazů a `MANIFEST` na nové cesty (po rozhodnutí 3.1).

---

## 5. Co přiložit

* Celá složka `docs/` jako zip (zejména `docs/structure/`: STRUCTURE, RELEASE, šablony, `MANIFEST`, šablony skriptů) a strom `src/simplibs/guide/` s `pyproject.toml` tohoto repozitáře.
* `check_docs.py` (z `01_initial_attempt/…/tools/`) a `_create_code_zip.py`.
* Handout 5 a tento handout. Ne přepisy chatů, ne soubory s tokeny nebo kódy.

## 6. Co jsem neviděl

`pyproject.toml` a kostru `src/` (znám jen strom), finální `README_GUIDE_STRUCTURE.md` a `README_GUIDE_RELEASE.md`, `create_files`, `patch` a `_create_code_zip.py`. Nic z návrhů výše jsem nespouštěl ani neověřoval.
