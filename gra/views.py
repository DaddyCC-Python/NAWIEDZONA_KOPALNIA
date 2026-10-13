
from django.shortcuts import render,redirect
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login

    
@login_required
def moje_postacie(request):
    postac = request.user.postacie.first()

    if postac:
        return render(request, "twoja_postac.html", {
            "postac": postac
        })

    return render(request, "wybierz_postac.html")

def logowanie(request):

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
                return redirect("mp")           # do zmiany 
            else:
                formularz.add_error(None, "Błąd logowania.")
    else:
        formularz = LoginForm()

    return render(request, "login.html", {
        "formularz": formularz
    })
    
@login_required
def wybierz_postac(request):
    if request.method == "POST":
        postac_id = request.POST.get("postac_id")
        postac = Postac.objects.get(id=postac_id)
        poprzednie_postacie = request.user.postacie.all()
        poprzednie_postacie.update(gracz=None)
        postac.gracz = request.user
        postac.save()
        return redirect("mp")
    postacie = Postac.objects.all()
    return render(request, "wybierz_postac.html", {
        "postacie": postacie
    })