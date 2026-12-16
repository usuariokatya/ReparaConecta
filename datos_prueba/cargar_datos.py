# Carga los usuarios de prueba desde usuarios.csv con pandas.
# Se ejecuta desde la carpeta TFG:  python datos_prueba/cargar_datos.py
# Si un usuario ya existe no lo vuelve a crear.
import os
import sys
from pathlib import Path

import pandas as pd

# Para poder usar los modelos de Django desde un script normal
CARPETA = Path(__file__).resolve().parent
sys.path.append(str(CARPETA.parent / 'web'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'reparaconecta.settings')

import django
django.setup()

from django.contrib.auth.models import Group, User
from usuarios.models import Taller

# dtype=str para que el teléfono no se lea como número
df = pd.read_csv(CARPETA / 'usuarios.csv', dtype=str)
df = df.fillna('')  # las celdas vacías de los clientes vienen como NaN

print('Usuarios en el CSV:', len(df))
print(df['rol'].value_counts().to_string())
print()

creados = 0
for i, fila in df.iterrows():
    if User.objects.filter(username=fila['usuario']).exists():
        print('-', fila['usuario'], 'ya existe')
        continue

    usuario = User.objects.create_user(
        username=fila['usuario'],
        email=fila['email'],
        password=fila['password'],
        first_name=fila['nombre'],
    )
    usuario.groups.add(Group.objects.get(name=fila['rol']))

    if fila['rol'] == 'taller':
        Taller.objects.create(
            usuario=usuario,
            nombre=fila['nombre_taller'],
            direccion=fila['direccion'],
            telefono=fila['telefono'],
        )

    print('+', fila['usuario'], '(' + fila['rol'] + ')')
    creados += 1

print('\nUsuarios nuevos:', creados)
