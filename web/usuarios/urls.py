from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('entrar/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('salir/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/cliente/', views.registro_cliente, name='registro_cliente'),
    path('registro/taller/', views.registro_taller, name='registro_taller'),
    path('cliente/', views.panel_cliente, name='panel_cliente'),
    path('taller/', views.panel_taller, name='panel_taller'),
]
