from pojistenec import Pojistenec


class EvidencePojistenych:
    def __init__(self) -> None:
        """Připraví prázdný seznam pojištěnců."""
        self._pojistenci: list[Pojistenec] = []

    def pridej_pojisteneho(self, pojistenec: Pojistenec) -> None:
        """Přidá pojištěnce na konec seznamu bez kontroly duplicit."""
        self._pojistenci.append(pojistenec)

    def ziskej_vsechny(self) -> list[Pojistenec]:
        """Vrátí kopii seznamu v pořadí, v jakém byli pojištěnci přidáni."""
        return self._pojistenci.copy()

    def vyhledej_pojistene(self, hledany_text: str) -> list[Pojistenec]:
        """Vyhledá část jména nebo příjmení bez ohledu na velikost písmen."""
        dotaz = hledany_text.casefold()
        return [
            pojistenec for pojistenec in self._pojistenci
            if dotaz in pojistenec.jmeno.casefold()
            or dotaz in pojistenec.prijmeni.casefold()
        ]
