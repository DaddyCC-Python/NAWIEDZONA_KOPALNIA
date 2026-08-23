from django.db import models
from django.contrib.auth.models import User

class Postac(models.Model):
    imie = models.CharField(max_length=30)
    hp = models.IntegerField(default=100)
    sila = models.IntegerField(default=10)

    autor = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null = True,
    blank= True,
    related_name="postacie"
)

    def __str__(self):
        return self.imie 