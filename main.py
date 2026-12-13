from evidence import EvidencePojistenych
from uzivatelske_rozhrani import UzivatelskeRozhrani


def main() -> None:
    evidence = EvidencePojistenych()
    rozhrani = UzivatelskeRozhrani(evidence)
    rozhrani.zobraz_menu()


if __name__ == "__main__":
    main()
