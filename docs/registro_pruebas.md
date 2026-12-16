# Registro de pruebas

Para cada incremento apunto qué he probado, qué esperaba, qué ha salido y, si hay error, cómo lo he solucionado.
Las capturas están en `docs/capturas/`.

## Incremento 1: base del proyecto y usuarios con roles (16/12/2026)

| N.º | Qué pruebo | Resultado esperado | Resultado | Captura |
|---|---|---|---|---|
| 1.1 | Pruebas automáticas de la app usuarios (`python web/manage.py test usuarios`) | Las 6 pruebas pasan | OK, 6 pruebas en 3,5 s | inc1_tests_y_servidor.png |
| 1.2 | Arrancar el servidor (`python web/manage.py runserver`) | Arranca sin errores en http://127.0.0.1:8000 | OK, "System check identified no issues" | inc1_tests_y_servidor.png |
| 1.3 | Cargar los usuarios de prueba del CSV con pandas | Se crean 3 clientes y 2 talleres; si ya existen no se repiten | OK | |
| 1.4 | Entrar con los 3 clientes de prueba (lucia, marcos y ana) | Cada uno va a "Mis reparaciones" y sale su nombre en la cabecera ("Hola, Lucía", "Hola, Marcos", "Hola, Ana") | OK | inc1_login_lucia.png, inc1_panel_lucia.png, inc1_login_marcos.png, inc1_panel_marcos.png, inc1_login_ana.png, inc1_panel_ana.png |
| 1.5 | Entrar con los 2 talleres de prueba (tallerpixel y tallerbyte) | Cada uno va a su panel con su nombre, dirección y teléfono (Reparaciones Pixel y Byte Informática) | OK | inc1_login_tallerpixel.png, inc1_panel_tallerpixel.png, inc1_login_tallerbyte.png, inc1_panel_tallerbyte.png |
| 1.6 | Con un cliente, abrir /taller/ a mano | No le deja entrar | | |
| 1.7 | Subir las ramas main y develop al repositorio de GitHub (`git push -u origin main` y `git push -u origin develop`) | Las dos ramas aparecen en https://github.com/usuariokatya/ReparaConecta | OK | inc1_push_main.png, inc1_push_develop.png |

Las 6 pruebas automáticas comprueban:
- Sin iniciar sesión, te manda a la página de entrar.
- El cliente va a su panel y no puede entrar en el del taller.
- El taller va a su panel y no puede entrar en el del cliente.
- Al registrar un taller se le pone el grupo "taller" y se guardan sus datos.

### Errores encontrados

- Al cargar el CSV, pandas leía el teléfono como número y lo guardaba como "600111222.0". Lo solucioné leyendo el CSV con `dtype=str`.

## Diseño de la web (16/12/2026)

Sigo el mockup y los ejemplos de `docs/diseno/`. Lo hago pantalla a pantalla, con un commit por paso.

| Paso | Qué he cambiado | Cómo lo compruebo | Resultado | Captura |
|---|---|---|---|---|
| 1 | Guía de estilo (letra Inter y colores), cabecera con logo, menú y botones, y pie con la ola verde | Abrir http://127.0.0.1:8000/entrar/ y revisar la cabecera y el pie | OK | diseno_paso1_entrar.png, diseno_paso1_entrar_pie.png |

Después del paso 1 subí los 6 commits a GitHub con `git status`, `git log --oneline` y `git push` (capturas: git_status_diseno_paso1.png, git_log_diseno_paso1.png y git_push_diseno_paso1.png).

## Pruebas de error (16/12/2026)

Compruebo que la web avisa cuando algo está mal y no deja seguir. Hay 11 pruebas automáticas nuevas (`ErroresTest` en `web/usuarios/tests.py`); en total son 18 y pasan todas.

Además, he cambiado lo que pasa cuando un usuario entra en un panel que no es el suyo: antes le mandaba a la página de entrar sin decir nada y ahora vuelve a su panel con el aviso "No tienes permiso para entrar en esa página.".

| N.º | Qué pruebo | Resultado esperado | Resultado | Captura |
|---|---|---|---|---|
| E1 | Entrar con una contraseña incorrecta | Se queda en "Iniciar sesión" con un mensaje en rojo | OK | |
| E2 | Entrar con un usuario que no existe | El mismo mensaje en rojo | OK | |
| E3 | Pulsar "Entrar" con los campos vacíos | "Este campo es obligatorio" | OK | |
| E4 | Registrarse con un usuario que ya existe (por ejemplo lucia) | "Ya existe un usuario con este nombre" y no se crea | OK | |
| E5 | Registrarse con dos contraseñas distintas | Mensaje de error y no se crea | OK | |
| E6 | Registrarse con una contraseña fácil (12345678) | Mensaje de error y no se crea | OK | |
| E7 | Registrarse con un correo mal escrito | Mensaje de error y no se crea | OK | |
| E8 | Registrar un taller sin nombre, dirección o teléfono | "Este campo es obligatorio" y no se crea | OK | |
| E9 | Con un cliente, abrir /taller/ | Vuelve a su panel con el aviso de permiso | OK | |
| E10 | Con un taller, abrir /cliente/ | Vuelve a su panel con el aviso de permiso | OK | |
| E11 | Abrir una página que no existe | Error 404 | OK | |

Subida a GitHub del Excel de control y del paso 2 del diseño (capturas: git_status_excel.png y git_push_excel.png).

Segunda subida de las pruebas de error a GitHub (captura: git_push_pruebas_error.png).
