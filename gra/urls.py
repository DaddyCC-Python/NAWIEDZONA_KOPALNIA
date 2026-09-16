from django.urls import path

from . import views

urlpatterns = [
    path("", views.stworz_postac, name="sp"),
]