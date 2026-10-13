from django.urls import path

from . import views



urlpatterns = [
    path("wybierz-postac/", views.wybierz_postac, name="wybierz_postac"),
]


