from django.db import models


class MensajeContacto(models.Model):
    # Lo que se escribe en el formulario de contacto. Se lee desde el admin.
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'mensaje de contacto'
        verbose_name_plural = 'mensajes de contacto'

    def __str__(self):
        return f'{self.nombre} ({self.fecha:%d/%m/%Y})'
