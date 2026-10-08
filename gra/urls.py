from django.urls import path

from . import views

# do zmiany: 

urlpatterns = [
    path("", views.stworz_postac, name="sp"), 
]


