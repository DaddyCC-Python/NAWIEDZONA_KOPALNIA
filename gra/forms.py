from django import forms
from .models import Postac


class PostacForm(forms.ModelForm):

    class Meta:
        model = Postac
        fields = ["imie","hp","sila"]

class LoginForm(forms.Form):
    username = forms.CharField(max_length=30)
    password = forms.CharField(max_length=30)