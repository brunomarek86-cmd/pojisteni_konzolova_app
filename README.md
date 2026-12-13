# Evidence pojištěnců

Konzolová aplikace v Pythonu pro přidávání, výpis a vyhledávání pojištěnců. Ovládá se číselným menu v češtině.

**Záznamy se uchovávají pouze v paměti.** Po ukončení aplikace se smažou a při dalším spuštění bude evidence prázdná.

## Spuštění

Stačí Python 3.9 nebo novější. Aplikace používá pouze standardní knihovnu Pythonu.

Repozitář stáhnete pomocí Gitu a do složky projektu přejdete těmito příkazy.

```bash
git clone https://github.com/brunomarek86-cmd/pojisteni_konzolova_app.git
cd pojisteni_konzolova_app
```

Na Linuxu a macOS spusťte aplikaci příkazem

```bash
python3 main.py
```

Ve Windows se spouštěčem Pythonu použijte

```powershell
py main.py
```

## Ovládání

Zadejte číslo volby a stiskněte Enter.

| Volba | Akce |
| --- | --- |
| `1` | Přidat pojištěnce. Po kontrole údajů potvrďte zápis klávesou `a`. Volbou `n` začnete zadávat údaje znovu. |
| `2` | Zobrazit všechny pojištěnce v tabulce. |
| `3` | Vyhledat pojištěnce podle části jména nebo příjmení. |
| `4` | Ukončit aplikaci. |

### Příklad vyhledávání

Přidejte pojištěnce se jménem `Jan`, příjmením `Novák`, věkem `30` a telefonem `+420123456789`.
Potvrďte zápis a po návratu do menu zvolte `3`. Zadejte `NOV` a ve výsledcích se objeví Jan Novák.

Vyhledávání ignoruje velikost písmen, ale rozlišuje diakritiku. Dotaz `Novak` proto příjmení `Novák` nenajde.

## Pravidla pro zadávání údajů

| Údaj | Pravidlo |
| --- | --- |
| Jméno a příjmení | Každé musí obsahovat alespoň tři písmena. Diakritika je povolená, mezery uvnitř jména a spojovníky aplikace nepřijímá. |
| Věk | Kladné celé číslo. |
| Telefon | 9 až 15 číslic, volitelně se znakem `+` na začátku. Bez mezer a pomlček. |

Při chybě aplikace vysvětlí důvod a vyzve k opravě daného údaje.

## Struktura projektu

| Soubor | Úloha |
| --- | --- |
| [main.py](main.py) | Vytvoří evidenci, předá ji uživatelskému rozhraní a spustí menu. |
| [pojistenec.py](pojistenec.py) | Definuje neměnnou datovou třídu `Pojistenec` a pravidla pro ověření údajů. |
| [evidence.py](evidence.py) | Třída `EvidencePojistenych` spravuje záznamy, vyhledává v nich a pro výpis vrací kopii seznamu. |
| [uzivatelske_rozhrani.py](uzivatelske_rozhrani.py) | Třída `UzivatelskeRozhrani` obsluhuje menu, načítá vstupy a zobrazuje výsledky. |
| [test_evidence.py](test_evidence.py) | Testuje validaci, ochranu seznamu, vyhledávání a průchod menu. |

## Testy

Ve složce projektu spusťte všechny testy pomocí modulu `unittest`.

```bash
python3 -m unittest -v
```

Ve Windows použijte `py -m unittest -v`.
