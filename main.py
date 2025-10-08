"""
Hra Bulls and Cows.
Hráč hádá čtyřciferné číslo.
Podle tipu dostane informaci o správné číslici na špatném místě (cow/s), nebo správné číslici na správném místě (bull/s).
Po uhodnutí všech čísel dostane informaci o počtu pokusů.

"""

import random


def generuj_tajne_cislo() -> str:
    """
    Vygeneruje náhodné 4ciferné číslo bez opakování,
    první číslice nesmí být nula.

    Returns:
        str: tajné číslo jako řetězec
    """
    while True:
        tajna_cislice: list[str] = random.sample("0123456789", 4)
        if tajna_cislice[0] != "0":
            return "".join(tajna_cislice)


def over_tip(tip: str) -> bool:
    """
    Ověří, že vstup hráče je 4ciferné číslo s unikátními číslicemi
    a nezačíná nulou.

    Args:
        tip (str): tip hráče

    Returns:
        bool: True pokud je vstup validv pořádku, jinak False
    """
    return (
        len(tip) == 4
        and tip.isdigit()
        and tip[0] != "0"
        and len(set(tip)) == 4
    )


def spocitej_bulls_a_cows(tajne_cislo: str, tip: str) -> tuple[int, int]:
    """
    Spočítá počet bulls a cows mezi tajným číslem a tipem hráče.

    Args:
        tajne_cislo (str): tajné číslo
        tip (str): tip hráče

    Returns:
        tuple[int, int]: počet (bulls, cows)
    """
    bulls: int = sum(s == g for s, g in zip(tajne_cislo, tip))
    cows: int = sum(g in tajne_cislo for g in tip) - bulls
    return bulls, cows


def plural(slovo: str, pocet: int) -> str:
    """
    Vrátí slovo v jednotném nebo množném čísle podle počtu.

    Args:
        word (str): základní tvar ("bull" nebo "cow")
        count (int): počet

    Returns:
        str: správná podoba ("1 bull", "2 bulls", ...)
    """
    return f"{pocet} {slovo}{'' if pocet == 1 else 's'}"


def spust_hru() -> None:
    """
    Spustí hlavní smyčku hry Bulls and Cows.

    Vygeneruje tajné číslo, vyžádá si tip od hráče, oseká o mezery a ověří ho.
    Následně započítá pokus a spočítá bulls a cows.

    Na závěr ověří, jestli hráč vše uhodl a vypíše číslo včetně pokusů, jinak ověří množné číslo u cows a bulls a vypíše.0123
    """
    tajne_cislo: str = generuj_tajne_cislo()
    pokusy: int = 0

    print("Vítej ve hře Bulls and Cows!")
    print("Hádej čtyřciferné číslo (žádné opakující se číslice, nezačíná nulou).")

    while True:
        tip: str = input("Tvůj tip: ").strip()
        if not over_tip(tip):
            print("⚠️ Zadej 4 různé číslice, první nesmí být 0.")
            continue

        pokusy += 1
        bulls, cows = spocitej_bulls_a_cows(tajne_cislo, tip)

        if bulls == 4:
            print(f"🎉 Gratuluji! Uhodl jsi číslo {tajne_cislo} na {pokusy}. pokus!")
            break
        else:
            print(f"{plural('bull', bulls)}, {plural('cow', cows)}")


# Spouštěcí blok – hra se spustí jen při přímém spuštění souboru
if __name__ == "__main__":
    spust_hru()