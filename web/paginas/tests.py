from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import MensajeContacto


class PaginasTest(TestCase):
    # Paso 4: cómo funciona, preguntas frecuentes y contacto

    def test_como_funciona(self):
        respuesta = self.client.get(reverse('como_funciona'))
        self.assertContains(respuesta, 'Solicita tu presupuesto')
        self.assertContains(respuesta, 'Si tienes un taller')

    def test_preguntas_frecuentes(self):
        respuesta = self.client.get(reverse('preguntas'))
        self.assertContains(respuesta, '¿Es gratis pedir un presupuesto?')
        self.assertContains(respuesta, 'Enviar mensaje')

    def test_menu_marca_la_pagina(self):
        respuesta = self.client.get(reverse('contacto'))
        self.assertContains(respuesta, 'href="/contacto/" class="activo"')

    def test_enviar_mensaje(self):
        respuesta = self.client.post(reverse('contacto'), {
            'nombre': 'Lucía', 'correo': 'lucia@ejemplo.com', 'mensaje': '¿Reparáis consolas?',
        }, follow=True)
        self.assertContains(respuesta, 'Mensaje enviado')
        self.assertEqual(MensajeContacto.objects.count(), 1)

    def test_mensaje_sin_datos(self):
        respuesta = self.client.post(reverse('contacto'), {'nombre': '', 'correo': 'mal', 'mensaje': ''})
        self.assertContains(respuesta, 'Este campo es obligatorio')
        self.assertEqual(MensajeContacto.objects.count(), 0)

    def test_con_sesion_rellena_nombre_y_correo(self):
        User.objects.create_user('lucia', email='lucia@ejemplo.com', password='clave12345', first_name='Lucía')
        self.client.login(username='lucia', password='clave12345')
        respuesta = self.client.get(reverse('contacto'))
        self.assertContains(respuesta, 'value="lucia@ejemplo.com"')
