
from .mechanika import (
    oblicz_obrazenia,
    czy_uniknie_zdarzenia,
)

def uruchom_pulapke(postac, bazowe_obrazenia=15):
    
    if czy_uniknie_zdarzenia(postac):
        return {
            "uniknieto": True,
            "obrazenia": 0,
            "komunikat": "Dzięki swojej przenikliwości unikasz pułapki!",
        }

    obrazenia = oblicz_obrazenia(postac, bazowe_obrazenia)

    postac.hp = max(0, postac.hp - obrazenia)

    return {
        "uniknieto": False,
        "obrazenia": obrazenia,
        "komunikat": f"Pułapka zadaje Ci {obrazenia} obrażeń!",
    }
