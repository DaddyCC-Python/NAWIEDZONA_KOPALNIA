from django.http import HttpResponse
from django.shortcuts import render
from .forms import PostacForm

def home(request):
    return render(request, "home.html")

def index(request):
    return HttpResponse("Cześć Himmel!")

def stworz_postac(request):
    formularz = PostacForm()

    return render(request, "stworz_postac.html", {
        "formularz": formularz
    })