
class Przeciwnik:

    def __init__(self, nazwa, hp, bazowe_obrazenia):
        self.nazwa = nazwa
        self.hp = hp
        self.bazowe_obrazenia = bazowe_obrazenia


def stworz_gornika_zombie():

    return Przeciwnik(
        nazwa="Górnik zombie",
        hp=30,
        bazowe_obrazenia=10,
    )

def stworz_bossa():

    return Przeciwnik(
        nazwa="Nadzorca kopalni",
        hp=50,
        bazowe_obrazenia=15,
    )