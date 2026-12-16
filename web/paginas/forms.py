from django import forms

from .models import MensajeContacto


class ContactoForm(forms.ModelForm):
    class Meta:
        model = MensajeContacto
        fields = ('nombre', 'correo', 'mensaje')
        labels = {'correo': 'Correo electrónico'}
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Tu nombre'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'tucorreo@ejemplo.com'}),
            'mensaje': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Cuéntanos tu duda'}),
        }
