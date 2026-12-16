# Funciones para saber el rol de un usuario y proteger las vistas
from django.contrib.auth.decorators import user_passes_test

GRUPO_CLIENTE = 'cliente'
GRUPO_TALLER = 'taller'


def es_cliente(usuario):
    return usuario.is_authenticated and usuario.groups.filter(name=GRUPO_CLIENTE).exists()


def es_taller(usuario):
    return usuario.is_authenticated and usuario.groups.filter(name=GRUPO_TALLER).exists()


# Decoradores para poner encima de las vistas
solo_clientes = user_passes_test(es_cliente)
solo_talleres = user_passes_test(es_taller)
