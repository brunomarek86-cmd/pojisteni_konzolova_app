from pojistenec import Pojistenec


class EvidencePojistenych:
    def __init__(self) -> None:
        self._pojistenci: list[Pojistenec] = []

    def pridej_pojisteneho(self, pojistenec: Pojistenec) -> None:
        self._pojistenci.append(pojistenec)

    def ziskej_vsechny(self) -> list[Pojistenec]:
        return self._pojistenci.copy()

    def vyhledej_pojistene(self, hledany_text: str) -> list[Pojistenec]:
        dotaz = hledany_text.casefold()
        return [
            pojistenec for pojistenec in self._pojistenci
            if dotaz in pojistenec.jmeno.casefold()
            or dotaz in pojistenec.prijmeni.casefold()
        ]
