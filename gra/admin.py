from django.contrib import admin
from django.db.models import F

from .models import Postac,Umiejetnosc, PostacUmiejetnosc

@admin.action(description="Ulecz wybrane postacie")
def ulecz_postacie(modeladmin, request, queryset):
    queryset.update(hp=100)

@admin.action(description="Zwiększ siłę o 10")
def zwieksz_sile(modeladmin, request, queryset):
    queryset.update(sila=F('sila')+10)


class PostacUmiejetnoscInline(admin.TabularInline):
    model = PostacUmiejetnosc

@admin.register(Postac)
class PostacAdmin(admin.ModelAdmin):
    inlines = [PostacUmiejetnoscInline]
    list_display = ["imie", "hp", "sila", "autor", "pokaz_umiejetnosci"]
    list_editable = ["hp", "sila"]
    search_fields = ["imie"]
    list_filter =["hp"]
    ordering = ["imie"]
    
    fieldsets = [
        ("Podstawowe informacje", {
            "fields": ["imie"]
        }),
        ("Statystyki", {
            "fields": ["hp", "sila"],
            "classes": ["collapse"]
         }),
         ("Autor", {
             "fields":["autor"]
         })
    ]
    actions = [ulecz_postacie, zwieksz_sile]

    def save_model(self, request, obj, form, change):
            if not change:
                obj.hp = 100
            else:
                obj.sila +=1
            print(f"(Użytkownik {request.user.username} dokonał zmian w postaci {obj.imie} której autorem jest {obj.autor}")
            obj.save()

    def pokaz_umiejetnosci(self,obj):
         return ", ".join(umiejetnosc.nazwa for umiejetnosc in obj.umiejetnosci.all())

@admin.register(Umiejetnosc)
class UmiejetnoscAdmin(admin.ModelAdmin):
    list_display= ["nazwa", "opis"]
    list_editable=["opis"]

    

        
    