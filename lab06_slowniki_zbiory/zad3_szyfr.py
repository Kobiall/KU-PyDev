# Lab 06 – Zadanie 3 (★): Szyfr słownikowy (szyfr Cezara)
#
# Zbuduj SŁOWNIK, który każdej literze a–z przypisuje literę o 3 pozycje dalej:
#     {"a": "d", "b": "e", ..., "x": "a", "y": "b", "z": "c"}
# oraz słownik odwrotny do deszyfrowania.
#
# Program wczytuje tryb ("s" – szyfruj, "d" – deszyfruj) i tekst.
# Tekst zamień na małe litery; znaki spoza a–z (spacje, cyfry, ą, ę…) przepisz bez zmian.
#     s, "Ala ma kota"   ->  dod pd nrwd
#
# Wskazówki: alfabet masz w stałej ALPHABET; indeks (i + SHIFT) % 26 „zawija” alfabet.

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
SHIFT = 3

# TODO: Twój kod poniżej
szyfrowane = {}
deszyfrowanie = {}
for i in range(26):
    litera = ALPHABET[i]
    pozycja = (i + SHIFT) % 26
    nowa_litera = ALPHABET[pozycja]
    szyfrowane[litera] = nowa_litera
    deszyfrowanie[nowa_litera] = litera
tryb = input()
tekst = input()
tekst = tekst.lower()
wynik = ""
if tryb == "s":
    for znak in tekst:
        if znak in szyfrowane:
            wynik = wynik + szyfrowane[znak]
        else:
            wynik = wynik + znak
elif tryb == "d":
    for znak in tekst:
        if znak in deszyfrowanie:
            wynik = wynik + deszyfrowanie[znak]
        else:
            wynik = wynik + znak 
print(wynik)