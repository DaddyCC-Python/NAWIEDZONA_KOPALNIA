import random


def oblicz_obrazenia(postac, bazowe_obrazenia):
    
    if postac.przymiot == "Nieustępliwy":
        return max(0, bazowe_obrazenia - 2)

    if postac.przymiot == "Zwinny":
        if random.random() < 0.20:
            return 0

    return bazowe_obrazenia


def oblicz_atak(postac, bazowe_obrazenia):

    obrazenia = bazowe_obrazenia

    if postac.przymiot == "Brutalny":
        obrazenia += 3

    return obrazenia


def oblicz_odpoczynek(postac, odzysk_hp):

    if postac.przymiot == "Zaradna":
        odzysk_hp += 5

    brakujace_hp = 100 - postac.hp

    return min(odzysk_hp, brakujace_hp)


def czy_uniknie_zdarzenia(postac):
    
    if postac.przymiot == "Przenikliwa":
        return random.random() < 0.20


    return False


def popraw_wynik_zdarzenia(postac, wynik):

    if postac.przymiot == "Szczęściarz":
        if random.random() < 0.20:
            return max(0, wynik - 1)

    return wynik