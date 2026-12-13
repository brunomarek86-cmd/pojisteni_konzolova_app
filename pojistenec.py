import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Pojistenec:
    jmeno: str
    prijmeni: str
    telefon: str
    vek: int

    def __post_init__(self) -> None:
        """Při vytváření pojištěnce ověří všechny údaje a při chybě vyvolá ValueError."""
        self.over_jmeno(self.jmeno, "Jméno")
        self.over_jmeno(self.prijmeni, "Příjmení")
        if not self.platny_telefon(self.telefon):
            raise ValueError("Neplatné telefonní číslo.")
        if not self.platny_vek(self.vek):
            raise ValueError("Věk musí být kladné celé číslo.")

    @staticmethod
    def over_jmeno(hodnota: str, nazev: str) -> None:
        """Vyvolá ValueError, pokud jméno či příjmení netvoří alespoň tři písmena."""
        if not isinstance(hodnota, str) or not hodnota.isalpha():
            raise ValueError(f"{nazev} musí obsahovat pouze písmena.")
        if len(hodnota) < 3:
            raise ValueError(f"{nazev} musí mít alespoň 3 znaky.")

    @staticmethod
    def platny_telefon(telefon: str) -> bool:
        """Ověří, zda telefon obsahuje 9 až 15 číslic a případně úvodní znak +."""
        return isinstance(telefon, str) and re.fullmatch(r"\+?\d{9,15}", telefon) is not None

    @staticmethod
    def platny_vek(vek: int) -> bool:
        """Ověří, zda je věk kladné celé číslo. Logické hodnoty nepřijímá."""
        return type(vek) is int and vek > 0

    def __str__(self) -> str:
        """Vrátí jméno, příjmení, věk a telefon pro kontrolu před uložením."""
        return f"{self.jmeno} {self.prijmeni}, {self.vek} let, tel: {self.telefon}"
