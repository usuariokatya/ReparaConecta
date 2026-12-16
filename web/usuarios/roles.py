# Funciones para saber el rol de un usuario y proteger las vistas
from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

GRUPO_CLIENTE = 'cliente'
GRUPO_TALLER = 'taller'


def es_cliente(usuario):
    return usuario.is_authenticated and usuario.groups.filter(name=GRUPO_CLIENTE).exists()


def es_taller(usuario):
    return usuario.is_authenticated and usuario.groups.filter(name=GRUPO_TALLER).exists()


def solo_rol(comprobar):
    # Si el usuario no tiene el rol, le aviso y le mando a su página de inicio
    def decorador(vista):
        @wraps(vista)
        def envoltorio(request, *args, **kwargs):
            if not comprobar(request.user):
                messages.error(request, 'No tienes permiso para entrar en esa página.')
                return redirect('inicio')
            return vista(request, *args, **kwargs)
        return envoltorio
    return decorador


# Decoradores para poner encima de las vistas (debajo de @login_required)
solo_clientes = solo_rol(es_cliente)
solo_talleres = solo_rol(es_taller)
