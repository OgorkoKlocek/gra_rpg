def obecnosc(ekwipunek):
    while True:
        eq = input("Sprawdz czy taki przedmiot jest: ").lower().strip()
        if eq == "koniec":
            break
        elif eq in ekwipunek:
            print(f"Przedmiot '{eq}' jest w ekwipunku.")
        else:
            print("Nie masz takiego przedmiotu w ekwipunku.")    


def dodaj_przedmiot(ekwipunek):
    while True:
        eq = input("Podaj przedmiot do dodania: ").lower().strip()

        if eq == "koniec":
            break

        suma = 0
        for nazwa, ilosc in ekwipunek.items():
            if nazwa != "zloto":
                suma += ilosc

        if eq != "zloto" and suma >= 20:
            print("Ekwipunek jest pełny (limit 20 przedmiotów bez zlota).")
            continue

        elif eq in ekwipunek:
            ekwipunek[eq] += 1
        else:
            ekwipunek[eq] = 1

def uzyj_przedmiot(ekwipunek):
    while True:
        eq = input("Podaj przedmiot do użycia:\n(żeby wyjść napisz koniec)\n").lower().strip()

        if eq == "koniec":
            break
        elif eq in ekwipunek:
            ekwipunek[eq] -= 1
            if ekwipunek[eq] <= 0:
                del ekwipunek[eq]
                print(f"Użyto {eq}")
        else:
            print("Nie masz takiego przedmiotu w ekwipunku.")
def start():
    ekwipunek = {
        "miecz": 1,
        "mikstura": 3,
        "zloto": 50
    }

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
            break
start()
