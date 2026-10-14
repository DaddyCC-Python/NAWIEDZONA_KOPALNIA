from django.urls import path

from . import views

urlpatterns = [
    path("wyloguj/", views.wyloguj, name="wyloguj"),
    path("twoja-postac/", views.twoja_postac, name="twoja_postac"),
    path("wybierz-postac/", views.wybierz_postac, name="wybierz_postac"),
]



