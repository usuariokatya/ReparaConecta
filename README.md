# ReparaConecta · rama develop

Proyecto final de DAM (Tunivers Formación, curso 2026/2027) - Katya Thais Vargas Piñera.

Plataforma que conecta a personas que necesitan reparar su móvil u ordenador con talleres:
el cliente pide la reparación, recibe el presupuesto, pide cita y ve el estado.

## Ramas

- `main` → presentación del proyecto (README con de qué va y el estado). En cada entrega se pasa a main lo que funcione.
- `develop` → el trabajo del día a día (esta rama): código, pruebas, capturas y control del proyecto.

## Carpetas

- `web/` → aplicación web con Django
  - `usuarios/` → registro, inicio de sesión (con usuario o correo), roles cliente / taller y paneles
  - `paginas/` → cómo funciona, preguntas frecuentes y contacto (los mensajes se ven en el admin)
  - `templates/` y `static/` → HTML, CSS, logo e imágenes
- `escritorio/` → app de escritorio del taller con Tkinter (más adelante)
- `datos_prueba/` → CSV con usuarios de prueba y script para cargarlos con pandas
- `docker-compose.yml` → base de datos MariaDB con volumen
- `docs/`
  - `registro_pruebas.md` → qué he probado cada día, resultado y capturas
  - `control_proyecto.xlsx` → tareas con fechas y commits, diario y lista de capturas (cuáles van al informe)
  - `capturas/` → todas las capturas del proyecto
  - `diseno/` → identidad visual (logo, colores y letra del anteproyecto), mockup, ejemplos de diseño y modelo de datos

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

y poner `USAR_MARIADB=True` en el `.env`. Con `False` usa SQLite para poder trabajar sin Docker (es lo que uso ahora).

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

## Usuarios de prueba

Los carga `datos_prueba/cargar_datos.py` desde `datos_prueba/usuarios.csv`. Todos tienen la contraseña `Prueba2027!` y se puede entrar con el usuario o con el correo.

| Usuario | Correo | Tipo |
|---|---|---|
| lucia | lucia@ejemplo.com | cliente |
| marcos | marcos@ejemplo.com | cliente |
| ana | ana@ejemplo.com | cliente |
| tallerpixel | pixel@ejemplo.com | taller · Reparaciones Pixel |
| tallerbyte | byte@ejemplo.com | taller · Byte Informática |

## Páginas

| Dirección | Qué es |
|---|---|
| `/` | Inicio (si has entrado, te lleva a tu panel) |
| `/entrar/` | Iniciar sesión |
| `/registro/cliente/` y `/registro/taller/` | Registrarse |
| `/cliente/` | Panel del cliente |
| `/taller/` | Panel del taller |
| `/como-funciona/` | Cómo funciona |
| `/preguntas-frecuentes/` | Preguntas frecuentes con buscador |
| `/contacto/` | Contacto |
| `/admin/` | Administración de Django |

Si un cliente abre el panel del taller (o al revés), vuelve a su panel con un aviso.
Para ver la página 404 propia hay que poner `DEBUG=False` en el `.env` y arrancar con `python manage.py runserver --insecure`.

## Pruebas

```bash
cd web
python manage.py test
```

Ahora hay 32 pruebas automáticas (roles, pruebas de error, inicio de sesión con correo, "Recordar mi cuenta", página 404, cómo funciona, preguntas y contacto) y pasan todas. El detalle está en `docs/registro_pruebas.md`.

## Avance

Diseño de la web (siguiendo el mockup de `docs/diseno/`):

1. Guía de estilo, cabecera con menú y pie ← hecho
2. Página de inicio (portada, ventajas y cómo funciona) y menú para el móvil ← hecho
3. Iniciar sesión y registrarse con pestañas ← hecho
4. Cómo funciona, preguntas frecuentes y contacto ← hecho
5. Panel del taller con menú lateral y contadores ← siguiente

Incrementos:

1. Base del proyecto y usuarios con roles (cliente / taller) ← hecho
2. Solicitudes de reparación con fotos
3. Presupuestos y citas
4. Seguimiento del estado
5. App de escritorio con Tkinter e instalador .exe
