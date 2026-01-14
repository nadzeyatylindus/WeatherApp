import glob
import json
import os

import numpy as np
from git import Repo

ADRES_REPO = "git@github.com:Piotr-Zaborowski/IoT-weather-app.git"
PLIK_KLUCZA = "./id_rsa"
KATALOG_REPO = "./repo_pogoda"

komenda_ssh = f"ssh -i {os.path.abspath(PLIK_KLUCZA)} -o IdentitiesOnly=yes -o StrictHostKeyChecking=no"
os.environ["GIT_SSH_COMMAND"] = komenda_ssh


def pobierz_i_analizuj():
    print("Pobieranie repozytorium...")

    if not os.path.exists(KATALOG_REPO):
        Repo.clone_from(ADRES_REPO, KATALOG_REPO)
    else:
        repo = Repo(KATALOG_REPO)
        repo.remotes.origin.pull()

    lista_temperatur = []
    pliki = glob.glob(os.path.join(KATALOG_REPO, "*.json"))

    print("\n--- Dane uzytkownikow ---")

    for sciezka in pliki:
        try:
            with open(sciezka, "r") as plik:
                tresc = json.load(plik)
                if "temp" in tresc and "id" in tresc:
                    wartosc = float(tresc["temp"])
                    uzytkownik = tresc["id"]
                    lista_temperatur.append(wartosc)
                    print(f"ID: {uzytkownik:<20} | Temp: {wartosc}")
        except Exception as e:
            print(f"Warning: could not process {sciezka}: {e}")

    if lista_temperatur:
        srednia = np.mean(lista_temperatur)
        mediana = np.median(lista_temperatur)
        odchylenie = np.std(lista_temperatur)

        print("\n--- Statystyki ---")
        print(f"Srednia:                {srednia:.2f}")
        print(f"Mediana:                {mediana:.2f}")
        print(f"Odchylenie standardowe: {odchylenie:.2f}")
    else:
        print("Brak danych do analizy.")


if __name__ == "__main__":
    pobierz_i_analizuj()
