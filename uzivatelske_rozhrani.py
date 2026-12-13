import re
from pojistenec import Pojistenec
from evidence import EvidencePojistenych


class UzivatelskeRozhrani:

    def __init__(self):
        self.evidence = EvidencePojistenych()

    def zobraz_menu(self):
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

    def nacti_jmeno(self, nazev):
        platne = False
        while not platne:
            hodnota = input(f"Zadejte {nazev}: ").strip()
            if not hodnota.isalpha():
                print(f"{nazev.capitalize()} musí obsahovat pouze písmena. Zkuste to znovu.")
            elif len(hodnota) < 3:
                print(f"{nazev.capitalize()} musí mít alespoň 3 znaky. Zkuste to znovu.")
            else:
                platne = True
        return hodnota

    def nacti_vek(self):
        vyzva = "Zadejte věk: "
        vek = input(vyzva)
        while not vek.isdecimal() or int(vek) <= 0:
            print("Věk musí být kladné číslo. Zkuste to znovu.")
            vek = input(vyzva)
        return vek

    def nacti_telefon(self):
        vyzva = "Zadejte telefonní číslo ve formátu +420123456789: "
        telefon = input(vyzva)
        while not re.fullmatch(r"\+?\d{9,15}", telefon):
            print("Neplatné telefonní číslo. Zkuste to znovu.")
            telefon = input(vyzva)
        return telefon

    def vytvor_pojisteneho(self):
        potvrzeni = ""
        while potvrzeni != "a":
            jmeno = self.nacti_jmeno("jméno")
            prijmeni = self.nacti_jmeno("příjmení")
            vek = self.nacti_vek()
            telefon = self.nacti_telefon()
            pojisteny = Pojistenec(jmeno, prijmeni, telefon, vek)
            print(f"\n------------------\nJE TO SPRÁVNĚ?\n\n##################################\n\n{pojisteny}\n\n##################################")
            potvrzeni = input("Potvrďte zadání (a/n): ").lower()
            if potvrzeni != "a":
                print("Zadání bylo zrušeno. Zadejte údaje znovu.")
        self.evidence.pridej_pojisteneho(pojisteny)
        print("Data byla uložena. Pokračujte klávesou enter...")


    def vypis_vsechny_pojistene(self):
        if not self.evidence.pojisteni:
            print("Žádní pojištěnci nebyli nalezeni.")
        else:
            print(f"\n------------------\n\nVÝPIS POJIŠTĚNCŮ\n\n##################################\n\n")
            print(f"{'Jméno':<15} {'Příjmení':<20} {'Věk':>5}  {'Telefon':<15}")
            print("-" * 58)

            for pojisteny in self.evidence.pojisteni:
                print(
                    f"{pojisteny.jmeno:<15} "
                    f"{pojisteny.prijmeni:<20} "
                    f"{pojisteny.vek:>5}  "
                    f"{pojisteny.telefon:<15}"
                )
            print("\n\n##################################")
        input("Pokračujte klávesou enter...")


    def vyhledat_pojisteneho(self):
        search_name = input("Zadejte jméno nebo příjmení pro vyhledávání: ")
        found = False
        print(f"\n------------------\n\nVÝPIS POJIŠTĚNCŮ\n\n##################################\n\n")
        print(f"{'Jméno':<15} {'Příjmení':<20} {'Věk':>5}  {'Telefon':<15}")
        print("-" * 58)
        for pojisteny in self.evidence.pojisteni:
            if search_name.lower() in pojisteny.jmeno.lower() or search_name.lower() in pojisteny.prijmeni.lower():
                print(
                    f"{pojisteny.jmeno:<15} "
                    f"{pojisteny.prijmeni:<20} "
                    f"{pojisteny.vek:>5}  "
                    f"{pojisteny.telefon:<15}"
                )
                found = True
        print("\n\n##################################")
        if not found:
            print("Pojištěnec nebyl nalezen.")
        input("Pokračujte klávesou enter...")

    def vycisti_obrazovku(self):
        import os as _os
        _os.system('cls' if _os.name == 'nt' else 'clear')