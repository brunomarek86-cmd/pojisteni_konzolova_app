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
            elif volba == "4":
                break
            else:
                print("Neplatná volba. Zkuste to znovu.")

    def vytvor_pojisteneho(self):
        while True:
            while True:
                jmeno = input("Zadejte jméno: ")
                if not jmeno.isalpha():
                    print("Jméno musí obsahovat pouze písmena. Zkuste to znovu.")
                elif len(jmeno) < 3:
                    print("Jméno musí mít alespoň 3 znaky. Zkuste to znovu.")
                else:
                    break
            while True:
                prijmeni = input("Zadejte příjmení: ")
                if not prijmeni.isalpha():
                    print("Příjmení musí obsahovat pouze písmena. Zkuste to znovu.")
                elif len(prijmeni) < 3:
                    print("Příjmení musí mít alespoň 3 znaky. Zkuste to znovu.")
                else:
                    break
            while True:
                vek = input("Zadejte věk: ")
                if not vek.isdigit() or int(vek) <= 0:
                    print("Věk musí být kladné číslo. Zkuste to znovu.")
                else:
                    break
            while True:
                telefon = input("Zadejte telefonní číslo ve formátu +420123456789: ")
                if not re.match(r"^\+?\d{9,15}$", telefon):
                    print("Neplatné telefonní číslo. Zkuste to znovu:")
                else:
                    break
            pojisteny = Pojistenec(jmeno, prijmeni, telefon, vek)
            print(f"\n------------------\nJE TO SPRÁVNĚ?\n\n##################################\n\n{pojisteny}\n\n##################################")
            potvrzeni = input("Potvrďte zadání (a/n): ")
            if potvrzeni.lower() == "a":
                break
            else:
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