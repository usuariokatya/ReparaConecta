# ReparaConecta

Proyecto final de DAM (Tunivers Formación, curso 2026/2027) - Katya Vargas Piñera.

Plataforma que conecta a personas que necesitan reparar su móvil u ordenador con talleres:
el cliente pide la reparación, recibe el presupuesto, pide cita y ve el estado.

## Carpetas

- `web/` → aplicación web con Django (clientes y talleres)
- `escritorio/` → app de escritorio del taller con Tkinter (más adelante)
- `datos_prueba/` → CSV con datos de prueba y script para cargarlos con pandas
- `docker-compose.yml` → base de datos MariaDB con volumen
- `docs/` → registro de pruebas y capturas para la memoria

## Cómo arrancarlo

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # y cambiar las contraseñas
```

Base de datos MariaDB (necesita Docker Desktop):

```bash
docker compose up -d
```

y poner `USAR_MARIADB=True` en el `.env`. Con `False` usa SQLite para poder trabajar sin Docker.

```bash
cd web
python manage.py migrate
python manage.py createsuperuser
cd ..
python datos_prueba/cargar_datos.py
cd web
python manage.py runserver
```

Abrir http://127.0.0.1:8000

## Pruebas

```bash
cd web
python manage.py test
```

## Incrementos

1. Base del proyecto y usuarios con roles (cliente / taller) ← en curso
2. Solicitudes de reparación con fotos
3. Presupuestos y citas
4. Seguimiento del estado
5. App de escritorio con Tkinter e instalador .exe
