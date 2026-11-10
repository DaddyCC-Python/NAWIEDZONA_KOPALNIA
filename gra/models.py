
from django.db import models
from django.contrib.auth.models import User


class Umiejetnosc(models.Model):
    nazwa = models.CharField(max_length=100)
    opis = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.nazwa


class WzorzecPostaci(models.Model):
    imie = models.CharField(max_length=30)
    hp = models.IntegerField(default=100)
    sila = models.IntegerField(default=15)
    przymiot = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )
    opis_przymiotu = models.TextField(
        blank=True,
        default=""
    )

    def __str__(self):
        return self.imie


class Postac(models.Model):
    imie = models.CharField(max_length=30)
    hp = models.IntegerField(default=100)
    sila = models.IntegerField(default=15)
    przymiot = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )
    opis_przymiotu = models.TextField(
        blank=True,
        default=""
    )

    w_kopalni = models.BooleanField(default=False)
    lokacja = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    gracz = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="postacie"
    )

    umiejetnosci = models.ManyToManyField(
        Umiejetnosc,
        related_name="postacie",
        blank=True,
        through="PostacUmiejetnosc"
    )

    def __str__(self):
        return self.imie


class PostacUmiejetnosc(models.Model):
    postac = models.ForeignKey(
        Postac,
        on_delete=models.CASCADE
    )
    umiejetnosc = models.ForeignKey(
        Umiejetnosc,
        on_delete=models.CASCADE
    )
    poziom = models.IntegerField(default=1)
