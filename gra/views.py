
from django.shortcuts import render,redirect, get_object_or_404
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib.auth import authenticate, login, get_user_model, logout
from .models import Postac


@login_required
def twoja_postac(request):
    postac = request.user.postacie.first()

    if not postac:
        return redirect("wybierz_postac")
    if postac.hp <= 0:
        return redirect("porazka")
    
    if postac.w_kopalni:
        return redirect("kopalnia")

    return render(request, "twoja_postac.html", {
        "postac": postac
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

    return render(request, "kopalnia.html", {
        "postac": postac
    })

    
    
@login_required
def wejsc_do_kopalni(request):
    postac = get_object_or_404(
        Postac,
        gracz=request.user
    )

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

    return render(request, "wybierz_postac.html", {
        "postacie": postacie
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

    resetuj_postac(postac)

    return redirect("wybierz_postac")
    
@login_required
def wyloguj(request):
    logout(request)
    return redirect("login")