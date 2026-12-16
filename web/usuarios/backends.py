from django.contrib.auth.backends import ModelBackend
from django.contrib.auth.models import User


class CorreoOUsuarioBackend(ModelBackend):
    # Deja entrar escribiendo el nombre de usuario o el correo

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username and '@' in username:
            usuarios = User.objects.filter(email__iexact=username)
            # si hay dos cuentas con el mismo correo no sé cuál es, así que no entra
            if usuarios.count() != 1:
                return None
            username = usuarios.first().username
        return super().authenticate(request, username=username, password=password, **kwargs)
