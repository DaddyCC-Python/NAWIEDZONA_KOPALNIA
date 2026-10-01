from django.http import HttpResponse
from django.shortcuts import render,redirect
from .forms import PostacForm, LoginForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login

@login_required
def stworz_postac(request):
    
    if request.method == "POST":
        formularz = PostacForm(request.POST)
        if formularz.is_valid():
            postac=formularz.save(commit=False)
            postac.autor=request.user
            formularz.save()
            return redirect("mp")
    else:
        formularz = PostacForm()

    return render(request, "stworz_postac.html", {

        "formularz": formularz

    })
    
@login_required
def moje_postacie(request):
    postacie = request.user.postacie.all()
    return render(request, "moje_postacie.html",{
    "postacie": postacie
    })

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
                return redirect("mp")
            else:
                formularz.add_error(None, "Błąd logowania.")
    else:
        formularz = LoginForm()

    return render(request, "login.html", {
        "formularz": formularz
    })