# Správce úkolů

# Ukázkové úkoly pro ruční vložení přes volbu 1:
# 1. Název: Nakoupit potraviny
#    Popis: Koupit pečivo, mléko a zeleninu.
# 2. Název: Uklidit
#    Popis: Utřít prach, vyluxovat a vytřít.
# 3. Název: Vyprat prádlo
#    Popis: Prát zvlášť černé, barevné a jemné prádlo.
# 4. Název: Zalít květiny
#    Popis: Zalít bylinky a sukulenty.
# 5. Název: Zacvičit si
#    Popis: Udělat cviky na nohy, hýždě a břicho.


def hlavni_menu(ukoly):
    """Zobrazí hlavní menu a zpracuje volbu uživatele."""
    volba = ""

    while volba != "4":
        print("Správce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")

        volba = input("Vyberte možnost (1-4): ").strip()

        if volba == "1":
            pridat_ukol(ukoly)
        elif volba == "2":
            zobrazit_ukoly(ukoly)
        elif volba == "3":
            odstranit_ukol(ukoly)
        elif volba == "4":
            print("Konec programu.")
        else:
            print("Neplatná volba. Zadejte číslo od 1 do 4.")


def pridat_ukol(ukoly):
    """Přidá úkol po zadání neprázdného názvu a popisu."""
    nazev = ""
    popis = ""

    while not nazev:
        nazev = input("Zadejte název úkolu: ").strip()

        if not nazev:
            print("Název nesmí být prázdný. Zadejte jej znovu.")

    while not popis:
        popis = input("Zadejte popis úkolu: ").strip()

        if not popis:
            print("Popis nesmí být prázdný. Zadejte jej znovu.")

    ukoly.append({"nazev": nazev, "popis": popis})
    print(f"Úkol '{nazev}' byl přidán.")


def zobrazit_ukoly(ukoly):
    """Vypíše očíslované úkoly nebo oznámí prázdný seznam."""
    if not ukoly:
        print("Seznam úkolů je prázdný.")
        return
    
    print("Seznam úkolů:")

    # Každému úkolu přiřadí pořadové číslo od 1.
    for cislo, ukol in enumerate(ukoly, start=1):
        print(f"{cislo}. {ukol['nazev']} - {ukol['popis']}")


def odstranit_ukol(ukoly):
    """Odstraní vybraný úkol. Při chybném vstupu zopakuje zadání."""
    zobrazit_ukoly(ukoly)

    if not ukoly:
        return

    while True:
        try:
            cislo = int(input("Zadejte číslo úkolu, který chcete odstranit: "))
        
        except ValueError:
            print("Neplatný vstup. Zadejte celé číslo úkolu.")
            continue
    
        if 1 <= cislo <= len(ukoly):
            index = cislo - 1
            vybrany_ukol = ukoly[index]
            nazev = vybrany_ukol["nazev"]
            del ukoly[index]
            print(f"Úkol '{nazev}' byl odstraněn.")
            return

        print("Úkol s tímto číslem neexistuje.")


if __name__ == "__main__":
    hlavni_menu([])
