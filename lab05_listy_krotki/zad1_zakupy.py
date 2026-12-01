# Lab 05 – Zadanie 1 (★): Lista zakupów
#
# Program w pętli wczytuje polecenia (każde w osobnej linii):
#     dodaj <produkt>   – dopisuje produkt na koniec listy (append)
#     usuń <produkt>    – usuwa produkt (remove); jeśli go nie ma:
#                         "Nie ma takiego produktu"
#     sortuj            – sortuje listę alfabetycznie (sort)
#     pokaż             – wypisuje produkty po przecinku, np.  masło, mleko
#                         albo "Lista jest pusta"
#     koniec            – kończy program
#
# Wskazówki:
#   - command, _, item = line.partition(" ")  dzieli linię na polecenie i resztę
#   - ", ".join(lista) skleja elementy listy w jeden tekst

shopping = []

# TODO: Twój kod poniżej
while True:
    linia = input()
    polecenie, _, produkt = linia.partition(" ")
    if polecenie == "dodaj":
        shopping.append(produkt)
    elif polecenie == "usuń":
        if produkt in shopping:
            shopping.remove(produkt)
        else:
            print("Nie ma takiego produktu")
    elif polecenie == "sortuj":
        shopping.sort()
    elif polecenie == "pokaż":
        if len(shopping) == 0:
            print("Lista jest pusta")
        else:
            print(", ".join(shopping))
    elif polecenie == "koniec":
        break