# Lab 06 – Zadanie 4 (★): Częstość słów
#
# Program wczytuje linię tekstu i liczy, ile razy wystąpiło każde słowo
# (słownik: słowo -> liczba). Wypisz słowa od NAJCZĘSTSZEGO, w formacie:
#     to: 3
#     jest: 2
#     co: 1
# Przy równej liczbie kolejność dowolna.
#
# Wskazówki:
#   - counts[word] = counts.get(word, 0) + 1
#   - sortowanie po wartości: sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
#     (lambda dokładnie poznasz w labie 07 – na razie potraktuj ją jak przepis)

# TODO: Twój kod poniżej
tekst = input()
slowa = tekst.split()
licznik = {}
for slowo in slowa:
    if slowo in licznik:
        licznik[slowo] = licznik[slowo] + 1
    else:
        licznik[slowo] = 1
wynik = sorted(licznik.items(), key=lambda para: para[1], reverse=True)
for para in wynik:
    slowo = para[0]
    liczba = para[1]
    print(f"{slowo}: {liczba}")