from evidence import EvidencePojistenych
from uzivatelske_rozhrani import UzivatelskeRozhrani


def main() -> None:
    """Vytvoří evidenci, předá ji uživatelskému rozhraní a spustí menu."""
    evidence = EvidencePojistenych()
    rozhrani = UzivatelskeRozhrani(evidence)
    rozhrani.zobraz_menu()


if __name__ == "__main__":
    main()
