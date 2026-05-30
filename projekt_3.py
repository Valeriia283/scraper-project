"""
projekt_3.py: třetí projekt
author: Valeriia Sandrachuk
email: valeriasandrachuk@gmail.com
"""

import csv
import sys
import requests
from bs4 import BeautifulSoup


ZAKLADNI_URL = "https://volby.cz/pls/ps2017nss/"


def nacti_stranku(url):
    odpoved = requests.get(url, timeout=10)
    odpoved.encoding = "utf-8"
    return BeautifulSoup(odpoved.text, "html.parser")


def ziskej_obce(odkaz):
    soup = nacti_stranku(odkaz)

    kody = [td.text for td in soup.find_all("td", class_="cislo")]
    nazvy = [td.text for td in soup.find_all("td", class_="overflow_name")]

    odkazy = []
    for td in soup.find_all("td", class_="cislo"):
        odkaz_obce = td.find("a")
        if odkaz_obce:
            odkazy.append(ZAKLADNI_URL + odkaz_obce["href"])

    return list(zip(kody, nazvy, odkazy))


def ziskej_strany(url_obce):
    soup = nacti_stranku(url_obce)
    return [td.text for td in soup.find_all("td", class_="overflow_name")]


def zpracuj_obec(url_obce):
    soup = nacti_stranku(url_obce)

    volici = soup.find("td", headers="sa2").text.replace("\xa0", "")
    obalky = soup.find("td", headers="sa3").text.replace("\xa0", "")
    platne = soup.find("td", headers="sa6").text.replace("\xa0", "")

    hlasy_stran = [
        td.text.replace("\xa0", "").replace("\u00a0", "")
        for td in soup.find_all("td", headers=["t1sb3", "t2sb3"])
    ]

    return volici, obalky, platne, hlasy_stran


def uloz_csv(nazev_souboru, radky, strany):
    hlavicka = ["code", "location", "registered", "envelopes", "valid"] + strany

    with open(nazev_souboru, "w", newline="", encoding="utf-8-sig") as soubor:
        zapisovac = csv.writer(soubor)
        zapisovac.writerow(hlavicka)
        zapisovac.writerows(radky)


def zkontroluj_argumenty():
    if len(sys.argv) != 3:
        print("Chyba: zadej dva argumenty.")
        print('Příklad: python projekt_3.py "odkaz" vysledky.csv')
        return None, None

    odkaz = sys.argv[1]
    vystup = sys.argv[2]

    if "volby.cz/pls/ps2017nss/" not in odkaz:
        print("Chyba: první argument musí být správný odkaz na volby.cz.")
        return None, None

    if not vystup.endswith(".csv"):
        print("Chyba: druhý argument musí být název souboru .csv.")
        return None, None

    return odkaz, vystup


def main():
    odkaz, vystup = zkontroluj_argumenty()

    if odkaz is None:
        return

    print("Stahuji seznam obcí...")
    obce = ziskej_obce(odkaz)

    print(f"Počet obcí: {len(obce)}")

    strany = ziskej_strany(obce[0][2])

    radky = []

    for poradi, (kod, nazev, url_obce) in enumerate(obce, 1):
        print(f"Zpracovávám {poradi}/{len(obce)}: {nazev}")
        volici, obalky, platne, hlasy_stran = zpracuj_obec(url_obce)
        radky.append([kod, nazev, volici, obalky, platne] + hlasy_stran)

    uloz_csv(vystup, radky, strany)

    print(f"Hotovo! Výsledky jsou uložené v souboru: {vystup}")


if __name__ == "__main__":
    main()