from django.contrib import admin
from django.db.models import F

from .models import Postac, Umiejetnosc, PostacUmiejetnosc, WzorzecPostaci


@admin.action(description="Ulecz wybrane postacie")
def ulecz_postacie(modeladmin, request, queryset):
    queryset.update(hp=100)


@admin.action(description="Zwiększ siłę o 10")
def zwieksz_sile(modeladmin, request, queryset):
    queryset.update(sila=F("sila") + 10)


@admin.register(Postac)
class PostacAdmin(admin.ModelAdmin):
    list_display = [
        "imie",
        "hp",
        "sila",
        "przymiot",
        "gracz",
        "w_kopalni",
    ]

    list_editable = ["hp", "sila", "przymiot"]
    search_fields = ["imie", "przymiot", "gracz__username"]
    list_filter = ["hp", "w_kopalni"]
    ordering = ["imie"]

    fieldsets = [
        ("Podstawowe informacje", {
            "fields": ["imie", "gracz"],
        }),
        ("Statystyki", {
            "fields": ["hp", "sila"],
            "classes": ["collapse"],
        }),
        ("Charakterystyka", {
            "fields": ["przymiot", "opis_przymiotu"],
        }),
        ("Eksploracja kopalni", {
            "fields": ["w_kopalni", "lokacja"],
            "classes": ["collapse"],
        }),
    ]

    actions = [ulecz_postacie, zwieksz_sile]


@admin.register(Umiejetnosc)
class UmiejetnoscAdmin(admin.ModelAdmin):
    list_display = ["nazwa", "opis"]
    list_editable = ["opis"]
    
@admin.register(WzorzecPostaci)
class WzorzecPostaciAdmin(admin.ModelAdmin):
    list_display = ("imie", "hp", "sila", "przymiot")
    search_fields = ("imie", "przymiot")
    ordering = ("imie",)