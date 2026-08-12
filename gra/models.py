from django.db import models


class Postac(models.Model):
    imie = models.CharField(max_length=30)
    hp = models.IntegerField(default=100)
    sila = models.IntegerField(default=10)

    def __str__(self):
        return self.imie 