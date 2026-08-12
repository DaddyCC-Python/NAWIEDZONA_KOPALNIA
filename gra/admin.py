from django.contrib import admin

from .models import Postac

@admin.register(Postac)
class PostacAdmin(admin.ModelAdmin):
    list_display = ["imie", "hp", "sila"]
    list_editable = ["hp", "sila"]

