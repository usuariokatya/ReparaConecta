from django.contrib.auth.models import User
from django.db import models


class Taller(models.Model):
    # Cada taller tiene un usuario para entrar en la web y en la app de escritorio
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='taller')
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=15)
    cuota_al_dia = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
