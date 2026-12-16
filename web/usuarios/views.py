from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render

from .forms import EntrarForm, RegistroClienteForm, RegistroTallerForm
from .models import Taller
from .roles import GRUPO_CLIENTE, GRUPO_TALLER, es_cliente, es_taller, solo_clientes, solo_talleres


class EntrarView(LoginView):
    template_name = 'usuarios/login.html'
    form_class = EntrarForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        # Si no marca "Recordar mi cuenta" la sesión se borra al cerrar el navegador
        if not form.cleaned_data.get('recordar'):
            self.request.session.set_expiry(0)
        return super().form_valid(form)


def registro_cliente(request):
    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            usuario.groups.add(Group.objects.get(name=GRUPO_CLIENTE))
            login(request, usuario)
            messages.success(request, 'Cuenta creada. ¡Bienvenido/a!')
            return redirect('inicio')
    else:
        form = RegistroClienteForm()
    return render(request, 'usuarios/registro.html', {'form': form, 'tipo': 'cliente'})


def registro_taller(request):
    if request.method == 'POST':
        form = RegistroTallerForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            usuario.groups.add(Group.objects.get(name=GRUPO_TALLER))
            Taller.objects.create(
                usuario=usuario,
                nombre=form.cleaned_data['nombre_taller'],
                direccion=form.cleaned_data['direccion'],
                telefono=form.cleaned_data['telefono'],
            )
            login(request, usuario)
            messages.success(request, 'Taller registrado correctamente.')
            return redirect('inicio')
    else:
        form = RegistroTallerForm()
    return render(request, 'usuarios/registro.html', {'form': form, 'tipo': 'taller'})


def inicio(request):
    # Si no ha iniciado sesión ve la página de inicio (portada)
    if not request.user.is_authenticated:
        return render(request, 'usuarios/inicio.html')

    # Cada usuario va a su panel según el grupo que tenga
    if es_taller(request.user):
        return redirect('panel_taller')
    if es_cliente(request.user):
        return redirect('panel_cliente')
    if request.user.is_staff:
        return redirect('admin:index')
    return render(request, 'usuarios/sin_rol.html')


@login_required
@solo_clientes
def panel_cliente(request):
    return render(request, 'usuarios/panel_cliente.html')


@login_required
@solo_talleres
def panel_taller(request):
    taller = request.user.taller
    return render(request, 'usuarios/panel_taller.html', {'taller': taller})
