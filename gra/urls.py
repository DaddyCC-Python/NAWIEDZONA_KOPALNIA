from django.urls import path

from . import views

urlpatterns = [
    path("wyloguj/", views.wyloguj, name="wyloguj"),
    path("twoja-postac/", views.twoja_postac, name="twoja_postac"),
    path("wybierz-postac/", views.wybierz_postac, name="wybierz_postac"),
    path("wejdz-do-kopalni/", views.wejsc_do_kopalni, name="wejsc_do_kopalni"),
    path("kopalnia/", views.kopalnia, name="kopalnia"),
    path("atakuj/", views.atakuj, name="atakuj"),
    path("idz-dalej/", views.idz_dalej, name="idz_dalej"),
    path("porazka/", views.porazka, name="porazka"),
    path("nowa-wyprawa/", views.nowa_wyprawa, name="nowa_wyprawa"),
    path("zakoncz-gre/", views.zakoncz_gre, name="zakoncz_gre")
]



