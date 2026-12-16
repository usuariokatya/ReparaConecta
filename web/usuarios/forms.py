from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistroClienteForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=50)
    email = forms.EmailField(label='Correo electrónico')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'email')


class RegistroTallerForm(UserCreationForm):
    email = forms.EmailField(label='Correo electrónico')
    nombre_taller = forms.CharField(label='Nombre del taller', max_length=100)
    direccion = forms.CharField(label='Dirección', max_length=200)
    telefono = forms.CharField(label='Teléfono', max_length=15)

    class Meta:
        model = User
        fields = ('username', 'email')
