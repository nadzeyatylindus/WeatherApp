import json
import os

import requests
from git import Repo

MOJE_ID = "Nadzeya_Tylindus"
ADRES_REPO = "git@github.com:Piotr-Zaborowski/IoT-weather-app.git"
PLIK_KLUCZA = "./id_rsa"
KATALOG_REPO = "./repo_pogoda"

komenda_ssh = f"ssh -i {os.path.abspath(PLIK_KLUCZA)} -o IdentitiesOnly=yes -o StrictHostKeyChecking=no"
os.environ["GIT_SSH_COMMAND"] = komenda_ssh


def pobierz_pogode_warszawa():
    try:
        url = "https://api.open-meteo.com/v1/forecast?latitude=52.23&longitude=21.01&current_weather=true"
        odpowiedz = requests.get(url)
        dane = odpowiedz.json()
        return dane["current_weather"]["temperature"]
    except Exception as e:
        print(f"Blad API: {e}")
        return None


def wyslij_dane():
    temperatura = pobierz_pogode_warszawa()

    if temperatura is None:
        print("Nie udalo sie pobrac pogody.")
        return

    print(f"Temperatura w Warszawie: {temperatura}")

    dane_json = {"temp": str(temperatura), "id": MOJE_ID}

    nazwa_pliku = f"{MOJE_ID}.json"

    try:
        if not os.path.exists(KATALOG_REPO):
            Repo.clone_from(ADRES_REPO, KATALOG_REPO)

        repo = Repo(KATALOG_REPO)
        repo.remotes.origin.pull()

        sciezka = os.path.join(KATALOG_REPO, nazwa_pliku)
        with open(sciezka, "w") as plik:
            json.dump(dane_json, plik)

        repo.index.add([nazwa_pliku])

        if repo.index.diff("HEAD"):
            repo.index.commit(f"Warszawa pogoda: {MOJE_ID}")
            repo.remotes.origin.push()
            print("Wyslane na GitHub!")
        else:
            print("Brak zmian.")

    except Exception as e:
        print(f"Blad Git: {e}")


if __name__ == "__main__":
    wyslij_dane()
