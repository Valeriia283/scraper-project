# Volební scraper 2017

Program slouží ke stažení výsledků parlamentních voleb z roku 2017 z webu volby.cz a jejich uložení do CSV souboru.

## Co budeš potřebovat

* Python 3.10 nebo novější
* knihovny ze souboru `requirements.txt`

## Instalace

Nejdřív si vytvoř virtuální prostředí:

```bash
python -m venv venv
```

Aktivace virtuálního prostředí ve Windows:

```bash
venv\Scripts\activate
```

Instalace knihoven:

```bash
pip install -r requirements.txt
```

## Jak spustit program

Program se spouští pomocí dvou argumentů:

```bash
python projekt_3.py "ODKAZ" vystup.csv
```

Příklad pro územní celek Prostějov:

```bash
python projekt_3.py "https://volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=12&xnumnuts=7103" vysledky_prostejov.csv
```

## Výstup

Program vytvoří CSV soubor. Každý řádek odpovídá jedné obci a obsahuje:

* `code` – kód obce
* `location` – název obce
* `registered` – počet voličů v seznamu
* `envelopes` – počet vydaných obálek
* `valid` – počet platných hlasů
* další sloupce – hlasy pro jednotlivé kandidující strany

## Ukázka výstupu

```csv
code,location,registered,envelopes,valid,Občanská demokratická strana,...
589268,Bedihošť,834,527,524,51,...
589276,Bílovice-Lutotín,431,279,275,13,...
```

## Použité knihovny

* requests
* beautifulsoup4
