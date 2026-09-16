from django.http import HttpResponse
from django.shortcuts import render,redirect
from .forms import PostacForm
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, "home.html")

def index(request):
    return HttpResponse("Cześć Himmel!")

@login_required
def stworz_postac(request):
    
    if request.method == "GET":
        formularz = PostacForm()
        
    elif request.method == "POST":
        formularz = PostacForm(request.POST)
        if formularz.is_valid():
            postac=formularz.save(commit=False)
            postac.autor=request.user
            formularz.save()
            return redirect("home")
            
    return render(request, "stworz_postac.html", {

        "formularz": formularz

    })
    
@login_required
def moje_postacie(request):
    postacie = request.user.postacie.all()
    return render(request, "moje_postacie.html",{
    "postacie": postacie
    })