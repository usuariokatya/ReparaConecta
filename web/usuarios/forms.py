from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class EntrarForm(AuthenticationForm):
    username = forms.CharField(label='Correo o usuario', max_length=254,
                               widget=forms.TextInput(attrs={'placeholder': 'Correo o usuario', 'autofocus': True}))
    password = forms.CharField(label='Contraseña', strip=False,
                               widget=forms.PasswordInput(attrs={'placeholder': 'Contraseña'}))
    recordar = forms.BooleanField(label='Recordar mi cuenta', required=False)

    error_messages = {
        'invalid_login': 'El correo, el usuario o la contraseña no son correctos.',
        'inactive': 'Esta cuenta está desactivada.',
    }


def comprobar_correo(correo):
    # El correo sirve para entrar, así que no puede haber dos cuentas con el mismo
    if User.objects.filter(email__iexact=correo).exists():
        raise forms.ValidationError('Ya hay una cuenta con este correo.')
    return correo


class RegistroClienteForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=50)
    email = forms.EmailField(label='Correo electrónico')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'email')

    def clean_email(self):
        return comprobar_correo(self.cleaned_data['email'])


class RegistroTallerForm(UserCreationForm):
    email = forms.EmailField(label='Correo electrónico')
    nombre_taller = forms.CharField(label='Nombre del taller', max_length=100)
    direccion = forms.CharField(label='Dirección', max_length=200)
    telefono = forms.CharField(label='Teléfono', max_length=15)

    class Meta:
        model = User
        fields = ('username', 'email')

    def clean_email(self):
        return comprobar_correo(self.cleaned_data['email'])
