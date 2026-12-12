"""Automatické ověření TC01-TC17 z test_cases.md bez změn souborů projektu."""

import copy
import io
import sys
from contextlib import redirect_stdout
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import task_manager as tm


# Výchozí úkoly z manuálních testů.
A = {"nazev": "Nakoupit potraviny", "popis": "Koupit pečivo, mléko a zeleninu."}
B = {"nazev": "Uklidit", "popis": "Utřít prach, vyluxovat a vytřít."}
C = {"nazev": "Vyprat prádlo", "popis": "Prát zvlášť černé, barevné a jemné prádlo."}

# Očekávané řádky konzole včetně výzev k zadání vstupu.
MENU = [
    "Správce úkolů - Hlavní menu",
    "1. Přidat nový úkol",
    "2. Zobrazit všechny úkoly",
    "3. Odstranit úkol",
    "4. Konec programu",
    "Vyberte možnost (1-4):",
]
NAME = "Zadejte název úkolu:"
DESCRIPTION = "Zadejte popis úkolu:"
NUMBER = "Zadejte číslo úkolu, který chcete odstranit:"
EMPTY = "Seznam úkolů je prázdný."
BAD_MENU = "Neplatná volba. Zadejte číslo od 1 do 4."
BAD_NAME = "Název nesmí být prázdný. Zadejte jej znovu."
BAD_DESCRIPTION = "Popis nesmí být prázdný. Zadejte jej znovu."
BAD_NUM = "Neplatný vstup. Zadejte celé číslo úkolu."
BAD_RANGE = "Úkol s tímto číslem neexistuje."
ADDED_A = "Úkol 'Nakoupit potraviny' byl přidán."
ADDED_B = "Úkol 'Uklidit' byl přidán."
REMOVED_A = "Úkol 'Nakoupit potraviny' byl odstraněn."
REMOVED_B = "Úkol 'Uklidit' byl odstraněn."
LIST_A = ["Seznam úkolů:", "1. Nakoupit potraviny - Koupit pečivo, mléko a zeleninu."]
LIST_AB = LIST_A + ["2. Uklidit - Utřít prach, vyluxovat a vytřít."]
LIST_ABC = LIST_AB + ["3. Vyprat prádlo - Prát zvlášť černé, barevné a jemné prádlo."]
LIST_AC = LIST_A + ["2. Vyprat prádlo - Prát zvlášť černé, barevné a jemné prádlo."]
EXIT = ("4", ["Konec programu."])


@dataclass
class Case:
    """Výchozí úkoly, kroky testu a očekávaný konečný seznam."""

    before: list
    steps: list
    after: list


# Každá dvojice v seznamu kroků obsahuje vstup a očekávanou reakci programu.
# Úvodní menu kontroluje verify() automaticky u každého případu.
cases = {
    # TC01–TC07: Hlavní menu
    "TC01": Case([], [
        ("1", [NAME]),
        (A["nazev"], [DESCRIPTION]),
        (A["popis"], [ADDED_A] + MENU),
        EXIT,
    ], [A]),
    "TC02": Case([A], [("2", LIST_A + MENU), EXIT], [A]),
    "TC03": Case([A], [
        ("3", LIST_A + [NUMBER]),
        ("1", [REMOVED_A] + MENU),
        EXIT,
    ], []),
    "TC04": Case([], [("abc", [BAD_MENU] + MENU), EXIT], []),
    "TC05": Case([], [
        ("0", [BAD_MENU] + MENU),
        ("5", [BAD_MENU] + MENU),
        EXIT,
    ], []),
    "TC06": Case([], [
        ("", [BAD_MENU] + MENU),
        ("   ", [BAD_MENU] + MENU),
        EXIT,
    ], []),
    "TC07": Case([], [EXIT], []),

    # TC08–TC11: Přidání úkolu
    "TC08": Case([], [
        ("1", [NAME]),
        (A["nazev"], [DESCRIPTION]),
        (A["popis"], [ADDED_A] + MENU),
        ("2", LIST_A + MENU),
        EXIT,
    ], [A]),
    "TC09": Case([A], [
        ("1", [NAME]),
        (B["nazev"], [DESCRIPTION]),
        (B["popis"], [ADDED_B] + MENU),
        ("2", LIST_AB + MENU),
        EXIT,
    ], [A, B]),
    "TC10": Case([], [
        ("1", [NAME]),
        ("", [BAD_NAME, NAME]),
        (A["nazev"], [DESCRIPTION]),
        (A["popis"], [ADDED_A] + MENU),
        ("2", LIST_A + MENU),
        EXIT,
    ], [A]),
    "TC11": Case([], [
        ("1", [NAME]),
        (A["nazev"], [DESCRIPTION]),
        ("", [BAD_DESCRIPTION, DESCRIPTION]),
        (A["popis"], [ADDED_A] + MENU),
        ("2", LIST_A + MENU),
        EXIT,
    ], [A]),

    # TC12–TC13: Zobrazení úkolů
    "TC12": Case([A, B, C], [("2", LIST_ABC + MENU), EXIT], [A, B, C]),
    "TC13": Case([], [("2", [EMPTY] + MENU), EXIT], []),

    # TC14–TC17: Odstranění úkolu
    "TC14": Case([A, B, C], [
        ("3", LIST_ABC + [NUMBER]),
        ("2", [REMOVED_B] + MENU),
        ("2", LIST_AC + MENU),
        EXIT,
    ], [A, C]),
    "TC15": Case([], [("3", [EMPTY] + MENU), EXIT], []),
    "TC16": Case([A, B], [
        ("3", LIST_AB + [NUMBER]),
        ("-1", [BAD_RANGE, NUMBER]),
        ("0", [BAD_RANGE, NUMBER]),
        ("3", [BAD_RANGE, NUMBER]),
        ("2", [REMOVED_B] + MENU),
        ("2", LIST_A + MENU),
        EXIT,
    ], [A]),
    "TC17": Case([A], [
        ("3", LIST_A + [NUMBER]),
        ("abc", [BAD_NUM, NUMBER]),
        ("1.5", [BAD_NUM, NUMBER]),
        ("", [BAD_NUM, NUMBER]),
        ("   ", [BAD_NUM, NUMBER]),
        ("1", [REMOVED_A] + MENU),
        ("2", [EMPTY] + MENU),
        EXIT,
    ], []),
}


def verify(case):
    """Simuluje vstupy a ověří pořadí výstupů i konečný stav seznamu."""
    ukoly = copy.deepcopy(case.before)
    inputs = [value for value, response in case.steps]
    expected = MENU.copy()
    for value, response in case.steps:
        expected.extend(response)

    output = io.StringIO()
    answers = iter(inputs)

    def answer(prompt):
        # Náhrada input() musí zaznamenat i samotnou výzvu programu.
        print(prompt.rstrip())
        try:
            return next(answers)
        except StopIteration:
            raise AssertionError(f"Program vyžádal další vstup: {prompt}") from None

    with patch("builtins.input", side_effect=answer), redirect_stdout(output):
        tm.hlavni_menu(ukoly)

    unused = list(answers)
    if unused:
        raise AssertionError(f"Nevyužité vstupy: {unused}")

    actual = output.getvalue().splitlines()
    for number, (wanted, received) in enumerate(zip(expected, actual), start=1):
        if wanted != received:
            raise AssertionError(
                f"Řádek {number}: očekáváno {wanted!r}, získáno {received!r}"
            )
    if len(actual) != len(expected):
        raise AssertionError(f"Očekáváno {len(expected)} řádků, získáno {len(actual)}.")
    if ukoly != case.after:
        raise AssertionError(f"Očekávaný seznam: {case.after}, skutečný seznam: {ukoly}")


def main():
    """Spustí všechny případy a při neúspěchu vrátí nenulový kód."""
    passed = 0
    for name, case in cases.items():
        try:
            verify(case)
        except AssertionError as error:
            print(f"{name}: Fail - {error}")
        else:
            passed += 1
            print(f"{name}: Pass")

    result = "Pass" if passed == len(cases) else "Fail"
    print(f"{passed}/{len(cases)} automatizovaných kontrol: {result}.")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
