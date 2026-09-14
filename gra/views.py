from django.http import HttpResponse
from django.shortcuts import render,redirect
from .forms import PostacForm

def home(request):
    return render(request, "home.html")

def index(request):
    return HttpResponse("Cześć Himmel!")

def stworz_postac(request):
    
    if request.method == "GET":
        formularz = PostacForm()
        
    elif request.method == "POST":
        formularz = PostacForm(request.POST)
        if formularz.is_valid():
            formularz.save()
            return redirect("home")
            
    return render(request, "stworz_postac.html", {

        "formularz": formularz

    })