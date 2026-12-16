from django.urls import path

from . import views

urlpatterns = [
    path('como-funciona/', views.como_funciona, name='como_funciona'),
    path('preguntas-frecuentes/', views.preguntas_frecuentes, name='preguntas'),
    path('contacto/', views.contacto, name='contacto'),
]
