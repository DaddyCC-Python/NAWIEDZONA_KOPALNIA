from django import forms
from .models import Postac


class PostacForm(forms.ModelForm):

    class Meta:
        model = Postac
        fields = ["imie","hp","sila"]