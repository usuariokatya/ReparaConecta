from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactoForm
from .preguntas import PREGUNTAS


def formulario_contacto(request):
    # Si tiene la sesión iniciada relleno su nombre y su correo
    datos = {}
    if request.user.is_authenticated:
        datos = {'nombre': request.user.first_name or request.user.username, 'correo': request.user.email}
    return ContactoForm(initial=datos)


def como_funciona(request):
    return render(request, 'paginas/como_funciona.html')


def preguntas_frecuentes(request):
    return render(request, 'paginas/preguntas.html', {
        'preguntas': PREGUNTAS,
        'form': formulario_contacto(request),
    })


def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mensaje enviado. Te responderemos lo antes posible.')
            return redirect('contacto')
    else:
        form = formulario_contacto(request)
    return render(request, 'paginas/contacto.html', {'form': form})
