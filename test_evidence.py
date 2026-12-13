import unittest
from unittest.mock import patch

from evidence import EvidencePojistenych
from pojistenec import Pojistenec
from uzivatelske_rozhrani import UzivatelskeRozhrani


class TestEvidence(unittest.TestCase):
    def setUp(self):
        """Před každým testem připraví prázdnou evidenci a vzorového pojištěnce."""
        self.evidence = EvidencePojistenych()
        self.jan = Pojistenec("Jan", "Novák", "123456789", 30)

    def test_neplatne_udaje(self):
        """Ověří, že neplatné údaje při vytváření pojištěnce vyvolají ValueError."""
        for pole, hodnota in [
            ("jmeno", "Ja"), ("prijmeni", "123"), ("telefon", "123"),
            ("vek", 0), ("vek", -1), ("vek", "30"), ("vek", True),
        ]:
            with self.subTest(pole=pole, hodnota=hodnota):
                udaje = vars(self.jan).copy()
                udaje[pole] = hodnota
                with self.assertRaises(ValueError):
                    Pojistenec(**udaje)

    def test_kopie_seznamu(self):
        """Ověří, že vyprázdnění vráceného seznamu nesmaže záznamy v evidenci."""
        self.evidence.pridej_pojisteneho(self.jan)
        self.evidence.ziskej_vsechny().clear()
        self.assertEqual(self.evidence.ziskej_vsechny(), [self.jan])

    def test_vyhledavani(self):
        """Otestuje částečnou shodu, různou velikost písmen i dotaz bez výsledků."""
        jana = Pojistenec("Jana", "Malá", "987654321", 28)
        self.evidence.pridej_pojisteneho(self.jan)
        self.evidence.pridej_pojisteneho(jana)
        self.assertEqual(self.evidence.vyhledej_pojistene("JAN"), [self.jan, jana])
        self.assertEqual(self.evidence.vyhledej_pojistene("vÁk"), [self.jan])
        self.assertEqual(self.evidence.vyhledej_pojistene("Petr"), [])

    def test_menu(self):
        """Simuluje opravy vstupů, potvrzení záznamu, výpis, hledání a ukončení menu."""
        rozhrani = UzivatelskeRozhrani(self.evidence)
        vstupy = [
            "1", "Eva", "Malá", "28", "987654321", "n",
            "J1", " Jan ", "No", "Novák", "abc", "0", "30", "123", "123456789", "A", "",
            "2", "", "3", "nov", "", "3", "Petr", "", "4",
        ]
        with patch("builtins.input", side_effect=vstupy), patch("os.system"), \
                patch("builtins.print") as vypis:
            rozhrani.zobraz_menu()
        self.assertEqual(self.evidence.ziskej_vsechny(), [self.jan])
        vypis.assert_any_call("Žádní pojištěnci nebyli nalezeni.")
        self.assertEqual(sum("VÝPIS POJIŠTĚNCŮ" in str(c) for c in vypis.call_args_list), 2)
