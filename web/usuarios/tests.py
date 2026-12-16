from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from .models import Taller


class RolesTest(TestCase):
    # Compruebo que cada tipo de cuenta solo entra en su panel

    def setUp(self):
        self.cliente = User.objects.create_user('cliente1', password='clave12345')
        self.cliente.groups.add(Group.objects.get(name='cliente'))

        self.usuario_taller = User.objects.create_user('taller1', password='clave12345')
        self.usuario_taller.groups.add(Group.objects.get(name='taller'))
        Taller.objects.create(usuario=self.usuario_taller, nombre='Taller 1',
                              direccion='Calle 1', telefono='600000000')

    def test_sin_login_manda_a_entrar(self):
        respuesta = self.client.get(reverse('panel_cliente'))
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn(reverse('login'), respuesta.url)

    def test_cliente_va_a_su_panel(self):
        self.client.login(username='cliente1', password='clave12345')
        respuesta = self.client.get(reverse('inicio'))
        self.assertRedirects(respuesta, reverse('panel_cliente'))

    def test_cliente_no_entra_al_panel_taller(self):
        self.client.login(username='cliente1', password='clave12345')
        respuesta = self.client.get(reverse('panel_taller'))
        self.assertEqual(respuesta.status_code, 302)

    def test_taller_va_a_su_panel(self):
        self.client.login(username='taller1', password='clave12345')
        respuesta = self.client.get(reverse('inicio'))
        self.assertRedirects(respuesta, reverse('panel_taller'))
        self.assertContains(self.client.get(reverse('panel_taller')), 'Taller 1')

    def test_taller_no_entra_al_panel_cliente(self):
        self.client.login(username='taller1', password='clave12345')
        respuesta = self.client.get(reverse('panel_cliente'))
        self.assertEqual(respuesta.status_code, 302)

    def test_registro_taller(self):
        datos = {
            'username': 'nuevo', 'email': 'nuevo@ejemplo.com',
            'password1': 'UnaClaveLarga2027', 'password2': 'UnaClaveLarga2027',
            'nombre_taller': 'Taller Nuevo', 'direccion': 'Calle 2', 'telefono': '611111111',
        }
        self.client.post(reverse('registro_taller'), datos)
        usuario = User.objects.get(username='nuevo')
        self.assertTrue(usuario.groups.filter(name='taller').exists())
        self.assertEqual(usuario.taller.nombre, 'Taller Nuevo')


class InicioTest(TestCase):

    def test_portada_sin_login(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Tu dispositivo')
        self.assertContains(respuesta, '¿Cómo funciona?')
