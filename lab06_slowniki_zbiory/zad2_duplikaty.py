# Lab 06 – Zadanie 2 (★): Usuwanie duplikatów
#
# Program wczytuje słowa oddzielone spacjami i wypisuje DOKŁADNIE
# (dla danych  a b a c b a):
#     Bez duplikatów: a b c                   <- kolejność pierwszych wystąpień
#     Usunięto: 3                             <- ile słów odrzucono
#     Unikalne (alfabetycznie): a b c         <- zbiór (set) posortowany
#
# Wskazówka: do pilnowania „czy już widziałem to słowo” użyj zbioru seen = set().
# Sprawdzanie  x in seen  w zbiorze jest dużo szybsze niż w liście.

# TODO: Twój kod poniżej
tekst = input()
slowa = tekst.split()
widziane = set()
unikalne = []
usuniete = 0
for slowo in slowa:
    if slowo not in widziane:
        widziane.add(slowo)
        unikalne.append(slowo)
    else:
        usuniete = usuniete + 1
alfabetycznie = sorted(widziane)
print(f"Bez duplikatów: {' '.join(unikalne)}")
print(f"Usunięto: {usuniete}")
print(f"Unikalne (alfabetycznie): {' '.join(alfabetycznie)}")