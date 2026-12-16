from django.contrib.auth.models import Group, User
from django.test import TestCase, override_settings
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


class ErroresTest(TestCase):
    # Pruebas de error: compruebo que la web avisa y no deja pasar

    def setUp(self):
        self.cliente = User.objects.create_user('cliente1', email='c1@ejemplo.com', password='clave12345')
        self.cliente.groups.add(Group.objects.get(name='cliente'))
        self.usuario_taller = User.objects.create_user('taller1', password='clave12345')
        self.usuario_taller.groups.add(Group.objects.get(name='taller'))
        Taller.objects.create(usuario=self.usuario_taller, nombre='Taller 1',
                              direccion='Calle 1', telefono='600000000')

    # --- iniciar sesión ---
    def test_login_contrasena_incorrecta(self):
        respuesta = self.client.post(reverse('login'), {'username': 'cliente1', 'password': 'mal'})
        self.assertEqual(respuesta.status_code, 200)  # se queda en la página de entrar
        self.assertContains(respuesta, 'errorlist')
        self.assertFalse(respuesta.wsgi_request.user.is_authenticated)

    def test_login_usuario_que_no_existe(self):
        respuesta = self.client.post(reverse('login'), {'username': 'nadie', 'password': 'clave12345'})
        self.assertContains(respuesta, 'errorlist')
        self.assertFalse(respuesta.wsgi_request.user.is_authenticated)

    def test_login_campos_vacios(self):
        respuesta = self.client.post(reverse('login'), {'username': '', 'password': ''})
        self.assertContains(respuesta, 'Este campo es obligatorio')

    # --- registro ---
    def datos_cliente(self, **cambios):
        datos = {'username': 'nuevo', 'first_name': 'Nuevo', 'email': 'nuevo@ejemplo.com',
                 'password1': 'UnaClaveLarga2027', 'password2': 'UnaClaveLarga2027'}
        datos.update(cambios)
        return datos

    def test_registro_usuario_repetido(self):
        respuesta = self.client.post(reverse('registro_cliente'), self.datos_cliente(username='cliente1'))
        self.assertContains(respuesta, 'Ya existe un usuario con este nombre')
        self.assertEqual(User.objects.filter(username='cliente1').count(), 1)

    def test_registro_contrasenas_distintas(self):
        respuesta = self.client.post(reverse('registro_cliente'), self.datos_cliente(password2='OtraClave2027'))
        self.assertContains(respuesta, 'errorlist')
        self.assertFalse(User.objects.filter(username='nuevo').exists())

    def test_registro_contrasena_demasiado_facil(self):
        respuesta = self.client.post(reverse('registro_cliente'),
                                     self.datos_cliente(password1='12345678', password2='12345678'))
        self.assertContains(respuesta, 'errorlist')
        self.assertFalse(User.objects.filter(username='nuevo').exists())

    def test_registro_correo_no_valido(self):
        respuesta = self.client.post(reverse('registro_cliente'), self.datos_cliente(email='correo-mal'))
        self.assertContains(respuesta, 'errorlist')
        self.assertFalse(User.objects.filter(username='nuevo').exists())

    def test_registro_taller_sin_datos_del_taller(self):
        datos = {'username': 'tallernuevo', 'email': 't@ejemplo.com',
                 'password1': 'UnaClaveLarga2027', 'password2': 'UnaClaveLarga2027'}
        respuesta = self.client.post(reverse('registro_taller'), datos)
        self.assertContains(respuesta, 'Este campo es obligatorio')
        self.assertFalse(User.objects.filter(username='tallernuevo').exists())

    # --- permisos ---
    def test_cliente_en_panel_taller_ve_aviso(self):
        self.client.login(username='cliente1', password='clave12345')
        respuesta = self.client.get(reverse('panel_taller'), follow=True)
        self.assertContains(respuesta, 'No tienes permiso para entrar en esa página.')
        self.assertContains(respuesta, 'Mis reparaciones')  # vuelve a su panel

    def test_taller_en_panel_cliente_ve_aviso(self):
        self.client.login(username='taller1', password='clave12345')
        respuesta = self.client.get(reverse('panel_cliente'), follow=True)
        self.assertContains(respuesta, 'No tienes permiso para entrar en esa página.')
        self.assertContains(respuesta, 'Taller 1')

    def test_pagina_que_no_existe(self):
        respuesta = self.client.get('/esta-pagina-no-existe/')
        self.assertEqual(respuesta.status_code, 404)

    def test_pagina_que_no_existe_con_sesion(self):
        # Con la sesión iniciada también tiene que dar 404, no el aviso de permiso
        self.client.login(username='cliente1', password='clave12345')
        respuesta = self.client.get('/hola')
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotContains(respuesta, 'No tienes permiso', status_code=404)

    @override_settings(DEBUG=False)
    def test_pagina_404_propia(self):
        respuesta = self.client.get('/hola/')
        self.assertContains(respuesta, 'Página no encontrada', status_code=404)


class AccesoTest(TestCase):
    # Paso 3: entrar con el correo, "Recordar mi cuenta" y correo repetido

    def setUp(self):
        self.cliente = User.objects.create_user('cliente1', email='c1@ejemplo.com', password='clave12345')
        self.cliente.groups.add(Group.objects.get(name='cliente'))

    def test_entrar_con_el_correo(self):
        respuesta = self.client.post(reverse('login'), {'username': 'C1@ejemplo.com', 'password': 'clave12345'})
        self.assertRedirects(respuesta, reverse('inicio'), fetch_redirect_response=False)

    def test_correo_con_contrasena_mal(self):
        respuesta = self.client.post(reverse('login'), {'username': 'c1@ejemplo.com', 'password': 'mal'})
        self.assertContains(respuesta, 'no son correctos')

    def test_sin_recordar_la_sesion_acaba_al_cerrar_el_navegador(self):
        self.client.post(reverse('login'), {'username': 'cliente1', 'password': 'clave12345'})
        self.assertTrue(self.client.session.get_expire_at_browser_close())

    def test_recordar_mi_cuenta(self):
        self.client.post(reverse('login'), {'username': 'cliente1', 'password': 'clave12345', 'recordar': 'on'})
        self.assertFalse(self.client.session.get_expire_at_browser_close())

    def test_registro_con_correo_repetido(self):
        respuesta = self.client.post(reverse('registro_cliente'), {
            'username': 'otro', 'first_name': 'Otro', 'email': 'c1@ejemplo.com',
            'password1': 'Prueba2027!', 'password2': 'Prueba2027!',
        })
        self.assertContains(respuesta, 'Ya hay una cuenta con este correo.')
        self.assertFalse(User.objects.filter(username='otro').exists())

    def test_pestanas(self):
        respuesta = self.client.get(reverse('login'))
        self.assertContains(respuesta, 'Inicia sesión en tu cuenta')
        self.assertContains(respuesta, 'Recordar mi cuenta')
        respuesta = self.client.get(reverse('registro_taller'))
        self.assertContains(respuesta, 'Tengo un taller')
        self.assertContains(respuesta, 'Nombre del taller')
