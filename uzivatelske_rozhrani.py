import os

from pojistenec import Pojistenec
from evidence import EvidencePojistenych


class UzivatelskeRozhrani:

    def __init__(self, evidence: EvidencePojistenych) -> None:
        """Uloží odkaz na evidenci, se kterou bude rozhraní pracovat."""
        self.evidence = evidence

    def zobraz_menu(self) -> None:
        """Zobrazuje menu a zpracovává volby, dokud uživatel nezadá 4."""
        volba = ""
        while volba != "4":
            print("\n-----------------------------------")
            print("Evidence pojištěnců")
            print("-----------------------------------\n")
            print("Zvolte si akci:")
            print("1 - Přidat nového pojištěného")
            print("2 - Vypsat všechny pojištěné")
            print("3 - Vyhledat pojištěného")
            print("4 - Konec")

            volba = input()

            if volba == "1":
                self.vytvor_pojisteneho()
                self.vycisti_obrazovku()
            elif volba == "2":
                self.vypis_vsechny_pojistene()
                self.vycisti_obrazovku()
            elif volba == "3":
                self.vyhledat_pojisteneho()
                self.vycisti_obrazovku()
            elif volba != "4":
                print("Neplatná volba. Zkuste to znovu.")

    def nacti_jmeno(self, nazev: str) -> str:
        """Načítá jméno nebo příjmení až do platného zadání a odstraní okolní mezery."""
        platne = False
        while not platne:
            hodnota = input(f"Zadejte {nazev}: ").strip()
            try:
                Pojistenec.over_jmeno(hodnota, nazev.capitalize())
                platne = True
            except ValueError as chyba:
                print(f"{chyba} Zkuste to znovu.")
        return hodnota

    def nacti_vek(self) -> int:
        """Opakuje dotaz na věk, dokud uživatel nezadá kladné celé číslo."""
        platny = False
        while not platny:
            vstup = input("Zadejte věk: ")
            try:
                vek = int(vstup)
                platny = vstup.isdecimal() and Pojistenec.platny_vek(vek)
            except ValueError:
                platny = False
            if not platny:
                print("Věk musí být kladné celé číslo. Zkuste to znovu.")
        return vek

    def nacti_telefon(self) -> str:
        """Načte platný telefon jako text, aby zachoval předvolbu i počáteční nuly."""
        vyzva = "Zadejte telefonní číslo ve formátu +420123456789: "
        telefon = input(vyzva)
        while not Pojistenec.platny_telefon(telefon):
            print("Neplatné telefonní číslo. Zkuste to znovu.")
            telefon = input(vyzva)
        return telefon

    def vytvor_pojisteneho(self) -> None:
        """Přidá pojištěnce až po potvrzení údajů. Jinak zadávání zopakuje."""
        potvrzeni = ""
        while potvrzeni != "a":
            jmeno = self.nacti_jmeno("jméno")
            prijmeni = self.nacti_jmeno("příjmení")
            vek = self.nacti_vek()
            telefon = self.nacti_telefon()
            pojistenec = Pojistenec(jmeno, prijmeni, telefon, vek)
            print(f"\n------------------\nJE TO SPRÁVNĚ?\n\n##################################\n\n{pojistenec}\n\n##################################")
            potvrzeni = input("Potvrďte zadání (a/n): ").lower()
            if potvrzeni != "a":
                print("Zadání bylo zrušeno. Zadejte údaje znovu.")
        self.evidence.pridej_pojisteneho(pojistenec)
        input("Data byla uložena. Pokračujte klávesou enter...")

    def vypis_vsechny_pojistene(self) -> None:
        """Zobrazí všechny pojištěnce v pořadí přidání."""
        self.vypis_pojistene(self.evidence.ziskej_vsechny())

    def vyhledat_pojisteneho(self) -> None:
        """Vyžádá si část jména nebo příjmení a zobrazí výsledky hledání."""
        hledany_text = input("Zadejte jméno nebo příjmení pro vyhledávání: ")
        self.vypis_pojistene(self.evidence.vyhledej_pojistene(hledany_text))

    def vypis_pojistene(self, pojistenci: list[Pojistenec]) -> None:
        """Vypíše tabulku nebo zprávu o prázdném seznamu a počká na Enter."""
        if not pojistenci:
            print("Žádní pojištěnci nebyli nalezeni.")
        else:
            print("\n------------------\n\nVÝPIS POJIŠTĚNCŮ\n\n##################################\n\n")
            print(f"{'Jméno':<15} {'Příjmení':<20} {'Věk':>5}  {'Telefon':<15}")
            print("-" * 58)

            for pojistenec in pojistenci:
                print(
                    f"{pojistenec.jmeno:<15} "
                    f"{pojistenec.prijmeni:<20} "
                    f"{pojistenec.vek:>5}  "
                    f"{pojistenec.telefon:<15}"
                )
            print("\n\n##################################")
        input("Pokračujte klávesou enter...")

    def vycisti_obrazovku(self) -> None:
        """Vyčistí konzoli příkazem příslušného operačního systému."""
        os.system("cls" if os.name == "nt" else "clear")
