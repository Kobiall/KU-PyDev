# Lab 06 – Zadanie 1 (★): Książka adresowa
#
# Kontakty trzymaj w SŁOWNIKU: imię -> numer telefonu.
#
# Polecenia (każde w osobnej linii):
#     dodaj <imię> <telefon>  – dodaje albo nadpisuje kontakt, "Zapisano <imię>"
#     szukaj <imię>           – wypisuje numer albo "Brak kontaktu"
#     usuń <imię>             – usuwa kontakt albo "Brak kontaktu"
#     lista                   – wszystkie kontakty ALFABETYCZNIE, każdy w linii:  Adam: 500600700
#     koniec
#
# Wskazówki: contacts.get(name), del contacts[name], sorted(contacts.items())

contacts = {}

# TODO: Twój kod poniżej
while True:
    linia = input()
    czesci = linia.split()
    polecenie = czesci[0]
    if polecenie == "dodaj":
        imie = czesci[1]
        telefon = czesci[2]
        contacts[imie] = telefon
        print("Zapisano", imie)
    elif polecenie == "szukaj":
        imie = czesci[1]
        telefon = contacts.get(imie)
        if telefon is None:
            print("Brak kontaktu")
        else:
            print(telefon)
    elif polecenie == "usuń":
        imie = czesci[1]
        if imie in contacts:
            del contacts[imie] 
        else:
             print("Brak kontaktu")
    elif polecenie == "lista":
        for imie, telefon in sorted(contacts.items()):
            print(imie + ":", telefon)
    elif polecenie == "koniec":
        break
