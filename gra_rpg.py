import random
import json

def zapisz_ekwipunek(ekwipunek):
  with open("ekwipunek.json", "w", encoding="utf-8") as ekwi:
    json.dump(ekwipunek, ekwi, ensure_ascii=False)


def zapisz_log(tekst):
    with open("log.txt", "a") as f:
        f.write(tekst + "\n")

        
def obecnosc(ekwipunek):
    while True:
        eq = input("Sprawdz czy taki przedmiot jest: ").lower().strip()
        if eq == "koniec":
            break
        elif eq in ekwipunek:
            print(f"Przedmiot '{eq}' jest w ekwipunku.")
            zapisz_log(f"Uzytkownik sprawdzil czy jest przedmiot: {eq}")
        else:
            print("Nie masz takiego przedmiotu w ekwipunku.") 


def dodaj_przedmiot(ekwipunek):
    while True:
        koszt_zlota = random.randint(5, 10)
        eq = input("Podaj przedmiot do dodania: ").lower().strip()
        

        if eq == "koniec":
            break

        suma = 0
        for nazwa, dane in ekwipunek.items():
            if nazwa != "zloto":
                suma += dane["ilosc"]

        if eq != "zloto" and suma >= 20:
            print("Ekwipunek jest pełny (limit 20 przedmiotów bez zlota).")
            continue

        elif eq in ekwipunek:
            cena = ekwipunek[eq]["wartosc"]
            ekwipunek[eq]["ilosc"] += 1
            ekwipunek["zloto"]["ilosc"] -= ekwipunek[eq]["wartosc"]
            print(f"Kupiono kolejny {eq} (masz teraz: {ekwipunek[eq]['ilosc']} szt.). Stracono {cena} złota.")
            zapisz_ekwipunek(ekwipunek)
        else:
            waga = round(random.uniform(0.5, 5.0), 1)  
            wartosc = random.randint(5, 50)   
            ekwipunek["zloto"]["ilosc"] -= koszt_zlota
            print(f"Kupiono {eq}. Stracono {koszt_zlota} złota.")
            ekwipunek[eq] = {
                "ilosc": 1,
                "waga": waga,
                "wartosc": wartosc
            }
            print(f"Dodano {eq} (waga: {waga}, wartość: {koszt_zlota}).")
            zapisz_log(f"Uzytkownik dodal przedmiot: {eq}")
            zapisz_ekwipunek(ekwipunek)
            

def uzyj_przedmiot(ekwipunek):
    while True:
        
        eq = input("Podaj przedmiot do użycia:\n(żeby wyjść napisz koniec)\n").lower().strip()

        if eq == "koniec":
            break
        elif eq in ekwipunek:
            ekwipunek[eq]["ilosc"] -= 1
            if ekwipunek[eq]["ilosc"] <= 0:
                del ekwipunek[eq]
                print(f"Użyto {eq}")
                zapisz_log(f"Uzytkownik uzyl przedmiotu: {eq}")
        else:
            print("Nie masz takiego przedmiotu w ekwipunku.")
def start():
    with open("ekwipunek.json", "r") as ekwi:
        ekwipunek = json.load(ekwi)
    zapisz_log(f"Uzytkownik wyswietlil ekwipunek: {ekwipunek}")

    while True:
        wybor = int(input(
            "Menu:\n"
            "1. Pokaż przedmioty\n"
            "2. Dodaj przedmiot\n"
            "3. Użyj przedmiotu\n"
            "4. Sprawdź obecność przedmiotu\n"
            "5. Wyjdź\n"
        ))

        if wybor == 1:
            print(ekwipunek)

        elif wybor == 2:
            dodaj_przedmiot(ekwipunek)

        elif wybor == 3:
            uzyj_przedmiot(ekwipunek)

        elif wybor == 4:
            obecnosc(ekwipunek)

        elif wybor == 5:
            zapisz_log(f"Uzytkownik wyszedl")
            break
start()
