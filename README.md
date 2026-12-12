# Task Manager v Pythonu

Jednoduchý konzolový správce úkolů umožňující přidávání, zobrazování a mazání jednotlivých úkolů. Součástí projektu je také dokumentace 17 testovacích případů a doplňkový skript pro jejich automatizované ověření.


## Technologie

- Visual Studio Code 1.150.0
- Python 3.14.3


## Struktura projektu

- Task_Manager_Project
    - tests
        - verify.py
    - .gitignore
    - LICENSE
    - README.md
    - task_manager.py
    - test_cases.md


## Soubory

### task_manager.py
 
Zdrojový soubor se správcem úkolů. Na začátku souboru je v komentářích označených `#` uvedeno 5 názvů a popisů ukázkových úkolů pro ruční vložení přes volbu `1` hlavního menu.


#### Spuštění

1. Nainstalujte Visual Studio Code ze stránky [Visual Studio Code](https://code.visualstudio.com/) (nebo využijte jiný editor zdrojového kódu).

2. Nainstalujte Python ze stránky [Python](https://www.python.org/). Při instalaci vyberte možnost **Add Python to PATH**.

3. Ve Visual Studio Code otevřete terminál PowerShell a přejděte do stažené složky projektu. Cestu v následujícím příkladu nahraďte vlastní cestou:

   ```powershell
   cd "C:\cesta\k\Task_Manager_Project"
   python task_manager.py
   ```

   Pokud používáte spouštěč Pythonu pro Windows, můžete zadat `py task_manager.py`. Samotný editor není pro spuštění nutný; stačí Python a terminál.

4. V nabídce hlavního menu vyberte `1` pro přidání úkolu, `2` pro zobrazení úkolů, `3` pro odstranění úkolu nebo `4` pro ukončení programu. Každý vstup potvrďte stisknutím klávesy Enter. Pro přidání úkolu zadejte jeho název a popis; při odstranění úkolu zadejte číslo ze zobrazeného seznamu úkolů.

Při spuštění programu je vytvořen prázdný seznam úkolů, který je jednotlivým funkcím předáván jako parametr. Úkoly se do seznamu ukládají jako slovníky obsahující název a popis. Po ukončení programu se zadané hodnoty neuchovávají.


#### Očekávaný výsledek

Po spuštění programu se zobrazí hlavní menu obsahující čtyři možnosti a výzvu `Vyberte možnost (1-4):`. Při zadání neplatné volby program zobrazí upozornění a znovu vypíše hlavní menu.

**Volba 1 - Přidat nový úkol**

Program vyzve uživatele k zadání názvu úkolu a následně jeho popisu. Oba údaje jsou kontrolovány samostatně ihned po zadání.

Při zadání prázdného názvu program vypíše upozornění `Název nesmí být prázdný. Zadejte jej znovu.` a opakuje výzvu k zadání názvu.

Při zadání prázdného popisu program vypíše upozornění `Popis nesmí být prázdný. Zadejte jej znovu.` a opakuje pouze výzvu k zadání popisu. Již zadaný název zůstává zachován.

Vstup obsahující pouze mezery je rovněž považován za prázdný. Po zadání obou platných údajů je úkol přidán do seznamu a program zobrazí potvrzení o jeho přidání.

**Volba 2 - Zobrazit všechny úkoly**

Program vypíše všechny uložené úkoly v pořadí, v jakém byly přidány. Každý úkol je označen pořadovým číslem (počínaje číslem 1) a obsahuje název a popis.

Pokud je seznam prázdný, program vypíše upozornění `Seznam úkolů je prázdný.`

**Volba 3 - Odstranit úkol**

Program v případě neprázdného seznamu vypíše všechny očíslované úkoly a zobrazí výzvu `Zadejte číslo úkolu, který chcete odstranit:`

- Při zadání platného čísla je odpovídající úkol odstraněn a program zobrazí potvrzení o jeho odstranění.
- Při zadání celého čísla mimo rozsah seznamu program vypíše upozornění `Úkol s tímto číslem neexistuje.`
- Při zadání nečíselného nebo prázdného vstupu, případně desetinného čísla, program vypíše upozornění `Neplatný vstup. Zadejte celé číslo úkolu.`

Po každém neplatném vstupu program opakuje výzvu k zadání čísla úkolu bez návratu do hlavního menu. K odstranění úkolu dojde až po zadání platného čísla.

Pokud je seznam prázdný, program vypíše upozornění `Seznam úkolů je prázdný.` a vrátí uživatele do hlavního menu bez požadavku na zadání čísla úkolu.

Po odstranění úkolu jsou zbývající položky při dalším výpisu automaticky přečíslovány od 1.

**Volba 4 - Konec programu**

Program vypíše oznámení `Konec programu.` a ukončí se. Úkoly jsou uloženy v paměti pouze při běhu programu. Při dalším spuštění je seznam opět prázdný.


### test_cases.md

Dokument obsahující 17 testovacích případů pro jednotlivé funkce hlavního menu správce úkolů ze souboru `task_manager.py`. U všech těchto testovacích případů došlo k manuálnímu ověření vstupů, výstupů a stavu seznamu. 

Testovací případy pokrývají pozitivní, negativní i hraniční scénáře a jsou rozdělené podle funkcí `hlavni_menu`, `pridat_ukol`, `zobrazit_ukoly` a `odstranit_ukol`. Podrobnější popis způsobu provedení, samotné znění a hlavní součásti každého testovacího případu jsou k dispozici přímo v dokumentu `test_cases.md`. 


#### Jak se s dokumentem seznámit

- Otevřete [test_cases.md](test_cases.md) a seznamte se s prostředím, způsobem provedení a přehledem pokrytí jednotlivých funkcí.
- Projděte testovací případy včetně vstupních podmínek, kroků, očekávaných a skutečných výsledků.
- Pro zopakování testu spusťte [task_manager.py](task_manager.py), připravte uvedené úkoly a postupujte podle kroků vybraného TC. Každý případ začínejte novým spuštěním programu.
- Porovnejte chování programu s očekávaným výsledkem. Skutečné výsledky a stavy jednotlivých testovacích případů zachycují původní manuální testování ze dne 18. 11. 2026 a následné opakované manuální testování aktualizovaných případů TC10, TC11, TC16 a TC17 ze dne 12. 12. 2026.

#### Očekávané výsledky

Všech 17 testovacích případů obsahuje popis, vstupní podmínky, postup, očekávaný a skutečný výsledek, stav a poznámky. Podle zaznamenaného manuálního ověření mají všechny případy stav `Pass`. 

Testy ověřují správu úkolů, návraty do hlavního menu, ošetření neplatných vstupů, opakované zadávání chybně vyplněných údajů a hraniční situace, například prázdný seznam nebo hodnoty mimo povolený rozsah.

### tests/verify.py

Doplňkový skript pro automatizované ověření všech 17 testovacích případů (TC01-TC17) popsaných v dokumentu [test_cases.md](test_cases.md).

Každý test pracuje s vlastní kopií výchozího seznamu úkolů. Skript simuluje uživatelské vstupy a kontroluje:

- Správnost a pořadí výstupů programu.
- Zobrazení očekávaných výzev k zadání údajů.
- Správnost chybových hlášek.
- Opakování výzev při neplatných vstupech.
- Návraty do hlavního menu.
- Konečný stav seznamu úkolů.
- Řádné ukončení programu.

Skript využívá pouze standardní knihovnu Pythonu a nevyžaduje instalaci dalších balíčků. Nemění testovací dokumentaci ani zaznamenané výsledky manuálního testování.

#### Spuštění

Z hlavní složky projektu spusťte v terminálu následující příkaz:

```powershell
python tests/verify.py
```

#### Očekávaný výsledek

Po provedení každého testovacího případu skript vypíše jeho označení a výsledek kontroly. Při zjištění nesouladu zobrazí také popis chyby a pokračuje v provádění zbývajících testů.

Při úspěšném ověření všech testovacích případů se na konci zobrazí následující souhrn:

```text
17/17 automatizovaných kontrol: Pass.
```
