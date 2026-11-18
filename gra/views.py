
from django.shortcuts import render,redirect, get_object_or_404
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate, login, get_user_model, logout
from .models import Postac
from .mechanika import (
    oblicz_atak,
    oblicz_obrazenia,
    oblicz_odpoczynek,
    czy_uniknie_zdarzenia,
    popraw_wynik_zdarzenia,
)
from .przeciwnicy import stworz_gornika_zombie, stworz_bossa

PORTRETY_POSTACI = {
    "Himmel": "himmel.png",
    "Wojnar": "wojnar.png",
    "Stachu": "stachu.png",
    "Tosisława": "tosislawa.png",
    "Jan": "jan.png",
    "Martunia": "martunia.png",
}

@login_required
def twoja_postac(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp <= 0:
        return redirect("porazka")

    if postac.w_kopalni:
        return redirect("kopalnia")

    portret = PORTRETY_POSTACI.get(postac.imie)

    return render(request, "twoja_postac.html", {
        "postac": postac,
        "portret": portret,
    })


@login_required
def kopalnia(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp <= 0:
        return redirect("porazka")

    if not postac.w_kopalni:
        return redirect("twoja_postac")

    wyprawa = request.session.get("wyprawa")

    if not wyprawa:
        wyprawa = {
            "etap": "wejscie",
            "zombie_hp": 30,
        }
        request.session["wyprawa"] = wyprawa

    komunikat = request.session.pop("komunikat", "")

    return render(request, "kopalnia.html", {
        "postac": postac,
        "wyprawa": wyprawa,
        "komunikat": komunikat,
    })

    
@login_required
def wejsc_do_kopalni(request):
    postac = get_object_or_404(
        Postac,
        gracz=request.user
    )
    if not postac.w_kopalni:
        request.session["wyprawa"] = {
        "etap": "wejscie",
        "zombie_hp": 30,
    }

    postac.w_kopalni = True
    postac.lokacja = "Wejście do kopalni"
    postac.save()

    return redirect("kopalnia")


def logowanie(request):
    User = get_user_model()

    if request.method == "POST":
        formularz = LoginForm(request.POST)

        if formularz.is_valid():
            username = formularz.cleaned_data["username"]
            password = formularz.cleaned_data["password"]

            uzytkownik = authenticate(
                request,
                username=username,
                password=password
            )

            if uzytkownik:
                login(request, uzytkownik)
                return redirect("twoja_postac")

            elif User.objects.filter(username=username).exists():
                formularz.add_error(None, "Błąd logowania.")

            else:
                uzytkownik = User.objects.create_user(
                    username=username,
                    password=password
                )
                login(request, uzytkownik)
                return redirect("twoja_postac")

    else:
        formularz = LoginForm()

    return render(request, "login.html", {
        "formularz": formularz
    })

@login_required
def wybierz_postac(request):
    if request.method == "POST":
        postac_id = request.POST.get("postac_id")

        try:
            postac = Postac.objects.get(id=postac_id)
        except (Postac.DoesNotExist, ValueError, TypeError):
            return redirect("wybierz_postac")

        request.user.postacie.update(gracz=None)

        postac.gracz = request.user
        postac.save()

        return redirect("twoja_postac")

    postacie = Postac.objects.all()

    karty = []



    for postac in postacie:
        karty.append({
            "postac": postac,
            "portret": PORTRETY_POSTACI.get(postac.imie,"")
        })

    return render(request, "wybierz_postac.html", {
        "karty": karty
    })
    
def resetuj_postac(postac):
    postac.hp = 100
    postac.sila = 15
    postac.w_kopalni = False
    postac.lokacja = ""
    postac.gracz = None
    postac.save()
    
@login_required
def porazka(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp > 0:
        return redirect("twoja_postac")

    return render(request, "porazka.html", {
        "postac": postac
    })


@login_required
@require_POST
def nowa_wyprawa(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp > 0:
        return redirect("twoja_postac")
    
    request.session.pop("wyprawa", None)
    request.session.pop("komunikat", None)

    resetuj_postac(postac)

    return redirect("wybierz_postac")
    
@login_required
@require_POST
def atakuj(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp <= 0:
        return redirect("porazka")

    if not postac.w_kopalni:
        return redirect("twoja_postac")

    wyprawa = request.session.get("wyprawa")

    if not wyprawa or wyprawa.get("etap") not in ("zombie", "boss"):
        return redirect("kopalnia")

    if wyprawa["etap"] == "zombie":
        przeciwnik = stworz_gornika_zombie()
        przeciwnik.hp = wyprawa["zombie_hp"]

    elif wyprawa["etap"] == "boss":
        przeciwnik = stworz_bossa()
        przeciwnik.hp = wyprawa["boss_hp"]

    # Atak gracza
    obrazenia_gracza = oblicz_atak(
        postac,
        postac.sila,
    )

    przeciwnik.hp = max(
        0,
        przeciwnik.hp - obrazenia_gracza,
    )

    # Przeciwnik pokonany
    if przeciwnik.hp <= 0:
        if przeciwnik.nazwa == "Górnik zombie":
            wyprawa["zombie_hp"] = 0
            wyprawa["etap"] = "korytarz"
    
            request.session["wyprawa"] = wyprawa
    
            postac.lokacja = "Korytarz kopalni"
            postac.save()
    
            request.session["komunikat"] = (
                f"Pokonujesz przeciwnika: {przeciwnik.nazwa}! "
                "Droga do korytarza jest wolna."
            )
    
            return redirect("kopalnia")
            
        elif przeciwnik.nazwa == "Nadzorca kopalni":
            wyprawa["boss_hp"] = 0
            wyprawa["etap"] = "wyjscie_z_kopalni"
    
            request.session["wyprawa"] = wyprawa
    
            postac.lokacja = "Wyjscie"
            postac.save()
    
            request.session["komunikat"] = (
                f"Pokonujesz bossa, którym był obrzydliwy {przeciwnik.nazwa}! "
                "Uratowales okoliczną ludność przed podłymi kreaturami z NAWIEDZONEJ KOPALNI. Jestes bohaterem! Koniec gry."
            )

        return redirect("kopalnia")

    # Kontratak 
    
    obrazenia_kontrataku = oblicz_obrazenia(
        postac,
        przeciwnik.bazowe_obrazenia,
    )

    postac.hp = max(
        0,
        postac.hp - obrazenia_kontrataku,
    )
    postac.save()

    if przeciwnik.nazwa == "Górnik zombie":
        wyprawa["zombie_hp"] = przeciwnik.hp
    
    elif przeciwnik.nazwa == "Nadzorca kopalni":
        wyprawa["boss_hp"] = przeciwnik.hp
    
    request.session["wyprawa"] = wyprawa


    if postac.hp <= 0:
        return redirect("porazka")

    request.session["komunikat"] = (
        f"Zadajesz {obrazenia_gracza} obrażeń. "
        f"{przeciwnik.nazwa} ma {przeciwnik.hp} HP. "
        f"{przeciwnik.nazwa} kontratakuje i zadaje Ci "
        f"{obrazenia_kontrataku} obrażeń."
    )

    return redirect("kopalnia")


@login_required
@require_POST
def idz_dalej(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    if postac.hp <= 0:
        return redirect("porazka")

    if not postac.w_kopalni:
        return redirect("twoja_postac")

    wyprawa = request.session.get("wyprawa")

    if not wyprawa:
        return redirect("kopalnia")
        
    # ETAP 0 - WEJŚCIE DO KOPALNI
    if wyprawa.get("etap") == "wejscie":

        wyprawa["etap"] = "zombie"
        request.session["wyprawa"] = wyprawa

        request.session["komunikat"] = (
            "Z ciemności wyłania się górnik zombie! "
            "Przygotuj się do walki!"
        )

        return redirect("kopalnia")

    # ETAP 1 - URUCHOMIENIE PUŁAPKI
    if wyprawa.get("etap") == "korytarz":

        if czy_uniknie_zdarzenia(postac):
            komunikat = (
                "Dzięki swojej przenikliwości dostrzegasz pułapkę "
                "i bezpiecznie ją omijasz!"
            )

        else:
            obrazenia = popraw_wynik_zdarzenia(postac, 25)

            postac.hp = max(0, postac.hp - obrazenia)
            postac.save()

            komunikat = (
                f"Uruchamiasz pułapkę! "
                f"Otrzymujesz {obrazenia} obrażeń."
            )

        if postac.hp <= 0:
            request.session["komunikat"] = (
                komunikat + " Pułapka okazała się śmiertelna."
            )
            return redirect("porazka")

        wyprawa["etap"] = "pulapka"
        request.session["wyprawa"] = wyprawa

        request.session["komunikat"] = komunikat

        return redirect("kopalnia")

    # ETAP 2 - PRZEJŚCIE DO BOSSA
    if wyprawa.get("etap") == "pulapka":

        wyprawa["etap"] = "boss"
        wyprawa["boss_hp"] = 60

        request.session["wyprawa"] = wyprawa

        postac.lokacja = "Niższy poziom kopalni"
        postac.save()

        request.session["komunikat"] = (
            "Schodzisz niżej. Na Twojej drodze staje boss!"
        )

        return redirect("kopalnia")

    return redirect("kopalnia")


@login_required
@require_POST
def zakoncz_gre(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")

    wyprawa = request.session.get("wyprawa")

    if not wyprawa or wyprawa.get("etap") != "wyjscie_z_kopalni":
        return redirect("kopalnia")

    request.session.pop("wyprawa", None)
    request.session.pop("komunikat", None)

    resetuj_postac(postac)

    return redirect("wybierz_postac")
    
@login_required
def wyloguj(request):
    logout(request)
    return redirect("login")