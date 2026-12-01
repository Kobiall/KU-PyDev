# Lab 05 – Zadanie 2 (★): System rezerwacji miejsc
#
# Sala ma 5 rzędów i 8 miejsc w rzędzie (numeracja od 1).
# Miejsce to KROTKA (rząd, miejsce), np. (2, 5). Rezerwacje trzymaj na liście krotek.
#
# Polecenia:
#     rezerwuj R M  – "Zarezerwowano (R, M)"
#                     jeśli już zajęte: "Miejsce (R, M) jest zajęte"
#                     jeśli poza salą:  "Nie ma takiego miejsca"
#     anuluj R M    – usuwa rezerwację (albo "Brak takiej rezerwacji")
#     lista         – wypisuje POSORTOWANĄ listę rezerwacji, np. [(1, 1), (2, 5)]
#     wolne         – "Wolne miejsca: 38"
#     koniec
#
# Wskazówki:
#   - parts = line.split()  ->  ["rezerwuj", "2", "5"]
#   - seat = (int(parts[1]), int(parts[2]))
#   - print(sorted(reservations)) – krotki sortują się po kolei: najpierw rząd, potem miejsce

ROWS = 5
SEATS_PER_ROW = 8
reservations = []

# TODO: Twój kod poniżej
while True:
    linia = input()
    czesci = linia.split()
    polecenie = czesci[0]
    if polecenie == "rezerwuj":
        rzad = int(czesci[1])
        numer = int(czesci[2])
        miejsce = (rzad, numer)
        if rzad < 1 or rzad > ROWS or numer < 1 or numer > SEATS_PER_ROW:
            print("Nie ma takiego miejsca")
        elif miejsce in reservations:
            print("Miejsce", miejsce, "jest zajęte")
        else:
            reservations.append(miejsce)
            print("Zarezerwowano", miejsce)
    elif polecenie == "anuluj":
        rzad = int(czesci[1])
        numer = int(czesci[2])
        miejsce = (rzad, numer)
        if miejsce in reservations:
            reservations.remove(miejsce)
        else:
            print("Brak takiej rezerwacji")
    elif polecenie == "lista":
        print(sorted(reservations))
    elif polecenie == "wolne":
        wolne = ROWS * SEATS_PER_ROW - len(reservations)
        print("Wolne miejsca:", wolne)
    elif polecenie == "koniec":
        break