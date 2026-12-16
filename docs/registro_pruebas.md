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
| 1.6 | Con un cliente, abrir /taller/ a mano | No le deja entrar | OK | error_e9_cliente_en_taller.png |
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
| 2 | Página de inicio: portada con la imagen de los dispositivos, ventajas y "¿Cómo funciona?". Después la hice más ancha (máximo 1400 px), recorté bien la imagen para que no se corte el portátil y añadí el menú de hamburguesa para el móvil | Abrir http://127.0.0.1:8000/ sin sesión, en pantalla grande y estrecha | OK | diseno_paso2_inicio_antes.png |
| 3 | Iniciar sesión y registrarse con pestañas: bienvenida con dibujo a la izquierda (recortado del ejemplo, con las pantallas en blanco y nuestro icono encima) y formulario a la derecha. Se puede entrar con el correo o con el usuario, hay botón para ver la contraseña y "Recordar mi cuenta". Al registrarse se elige "Soy cliente" o "Tengo un taller" y no deja repetir correo | Abrir http://127.0.0.1:8000/entrar/ y /registro/cliente/, entrar con lucia@ejemplo.com, probar una contraseña mal y verlo en el móvil. 6 pruebas automáticas nuevas (`AccesoTest`), 26 en total y pasan todas | OK (16/12/2026) | diseno_paso3_iniciar_sesion.png, diseno_paso3_registro_cliente.png (capturas del 16/12/2026) |
| 4 | Páginas "Cómo funciona" (los 3 pasos con el dibujo y para quién es), "Preguntas frecuentes" (buscador y acordeón con 6 preguntas, y formulario de contacto al lado) y "Contacto" (datos de ejemplo y formulario). Los mensajes se guardan en la base de datos y se leen en el admin. El menú ya enlaza a las tres y marca en la que estás | Abrir /como-funciona/, /preguntas-frecuentes/ y /contacto/, buscar "garantía", enviar un mensaje y verlo en /admin/. 6 pruebas automáticas nuevas (`PaginasTest`), 32 en total y pasan todas | OK (16/12/2026) | diseno_paso4_como_funciona.png, diseno_paso4_como_funciona_abajo.png, diseno_paso4_preguntas.png, diseno_paso4_contacto.png (capturas del 16/12/2026) |

Después del paso 1 subí los 6 commits a GitHub con `git status`, `git log --oneline` y `git push` (capturas: git_status_diseno_paso1.png, git_log_diseno_paso1.png y git_push_diseno_paso1.png).

## Pruebas de error (16/12/2026)

Compruebo que la web avisa cuando algo está mal y no deja seguir. Hay 11 pruebas automáticas nuevas (`ErroresTest` en `web/usuarios/tests.py`); en total son 18 y pasan todas.

Además, he cambiado lo que pasa cuando un usuario entra en un panel que no es el suyo: antes le mandaba a la página de entrar sin decir nada y ahora vuelve a su panel con el aviso "No tienes permiso para entrar en esa página.".

| N.º | Qué pruebo | Resultado esperado | Resultado | Captura |
|---|---|---|---|---|
| E1 | Entrar con una contraseña incorrecta | Se queda en "Iniciar sesión" con un mensaje en rojo | OK | error_e1_contrasena_mal.png |
| E2 | Entrar con un usuario que no existe | El mismo mensaje en rojo | OK | error_e2_usuario_no_existe.png |
| E3 | Pulsar "Entrar" con los campos vacíos | El navegador avisa "Completa este campo" y no envía el formulario | OK | error_e3_campos_vacios.png |
| E4 | Registrarse con un usuario que ya existe (por ejemplo lucia) | "Ya existe un usuario con este nombre" y no se crea | OK | error_e4_usuario_repetido.png |
| E5 | Registrarse con dos contraseñas distintas | Mensaje de error y no se crea | OK | Sin captura (comprobado con la prueba automática) |
| E6 | Registrarse con una contraseña fácil (12345678) | Mensaje de error y no se crea | OK | error_e6_contrasena_facil.png |
| E7 | Registrarse con un correo mal escrito | Mensaje de error y no se crea | OK | Sin captura (comprobado con la prueba automática) |
| E8 | Registrar un taller sin nombre, dirección o teléfono | El navegador avisa "Completa este campo" y no se crea | OK | error_e8_taller_sin_telefono.png |
| E9 | Con un cliente, abrir /taller/ | Vuelve a su panel con el aviso de permiso | OK | error_e9_cliente_en_taller.png |
| E10 | Con un taller, abrir /cliente/ | Vuelve a su panel con el aviso de permiso | OK | Sin captura (comprobado con la prueba automática) |
| E11 | Abrir una página que no existe | Página 404 con el estilo de la web | OK | error_e11_404_debug.png (con DEBUG=True). La 404 nueva, sin captura (comprobada con la prueba automática `test_pagina_404_propia`) |

Subida a GitHub del Excel de control y del paso 2 del diseño (capturas: git_status_excel.png y git_push_excel.png).

Segunda subida de las pruebas de error a GitHub (captura: git_push_pruebas_error.png).

### Lo que vi al hacer las capturas de error

- Los campos vacíos no llegan a Django: el navegador no deja enviar el formulario porque los campos tienen `required` y sale "Completa este campo".
- En una captura parecía que /hola llevaba al panel con el aviso de permiso. Lo he comprobado y no es así: la URL estaba escrita en la barra pero todavía no se había pulsado Enter, así que se veía la página anterior. He añadido una prueba automática que entra con un cliente y abre /hola, y da 404 sin el aviso.
- Con `DEBUG=True` Django enseña su página amarilla de error, que es para programar. He hecho `templates/404.html` con el estilo de la web, que es la que ven los usuarios cuando `DEBUG=False`. También he puesto `ALLOWED_HOSTS` en `settings.py`, porque sin eso Django no arranca con `DEBUG=False`.
- Para verla en local: `DEBUG=False` en el `.env` y arrancar con `python manage.py runserver --insecure` (sin `--insecure` no carga el CSS cuando DEBUG está apagado). Después hay que volver a poner `DEBUG=True`.
- Ahora hay 20 pruebas automáticas y pasan todas.

### Paso 3 del diseño (16/12/2026)

- Para entrar con el correo he hecho `usuarios/backends.py`: si lo que se escribe tiene una @ busca la cuenta por el correo. Por eso al registrarse ya no se puede repetir un correo ("Ya hay una cuenta con este correo.").
- "Recordar mi cuenta": si no se marca, la sesión se borra al cerrar el navegador (`set_expiry(0)`). Si se marca, dura lo normal de Django (2 semanas).
- No he puesto los botones de Google y Microsoft del ejemplo ni "¿Olvidaste tu contraseña?", porque necesitan servicios de fuera o enviar correos.

### Paso 4 del diseño (16/12/2026)

- He creado una app nueva, `paginas`, para las páginas de información y el contacto. Así `usuarios` solo tiene lo de las cuentas.
- Los mensajes de contacto se guardan en el modelo `MensajeContacto` (nombre, correo, mensaje, fecha y si está leído). No se envía ningún correo de verdad.
- Las preguntas están en una lista de Python (`paginas/preguntas.py`) y el acordeón usa `<details>` de HTML, sin librerías. El buscador es un poco de JavaScript que oculta las preguntas que no tienen la palabra.
- Los datos de contacto (correo, teléfono y dirección) son de ejemplo.
- Fallo que vio K: en su navegador "Cómo funciona" salía sin estilos (los pasos como una lista con "1. 1", "2. 2"). Era la caché: el navegador seguía usando el `estilos.css` de antes, sin las clases nuevas. Lo arreglé añadiendo `?v=4` al enlace del CSS en `base.html`, así cuando cambio el CSS cambio el número y el navegador lo vuelve a descargar. También quité el número que había puesto delante de cada paso, porque los dibujos ya llevan el número.

## Capturas para el informe (16/12/2026)

Todas las capturas se guardan en `docs/capturas` para que se vean en el repositorio, pero en el informe solo pongo las imprescindibles. La lista completa, con una columna "En el informe" (Sí/No), está en la hoja **Capturas** del Excel. Por ahora van al informe estas 16:

| Parte | Capturas |
|---|---|
| Incremento 1 | inc1_tests_y_servidor.png, inc1_push_main.png, inc1_login_lucia.png, inc1_panel_lucia.png, inc1_panel_tallerpixel.png |
| Git | git_log_diseno_paso1.png, git_readme_main.png |
| Pruebas de error | error_e1_contrasena_mal.png, error_e4_usuario_repetido.png, error_e9_cliente_en_taller.png |
| Diseño | diseno_paso1_entrar.png, diseno_paso3_iniciar_sesion.png, diseno_paso3_registro_cliente.png, diseno_paso4_como_funciona.png, diseno_paso4_preguntas.png, diseno_paso4_contacto.png |

Falta una captura de la página de inicio tal y como ha quedado (la que hay es de antes de ajustar el ancho).

## Organización de las ramas (16/12/2026)

- **main**: portada del proyecto, con un README de presentación (de qué va, tecnologías, ramas, estado de los incrementos y capturas). En cada entrega se pasa a main lo que funcione de develop.
- **develop**: el trabajo del día a día, con el README técnico (cómo arrancarlo y cómo pasar las pruebas).

El commit del README en main lo hice yo desde la terminal de VS Code: `git checkout main`, copiar el README, `git add`, `git commit`, `git push origin main` (commit 94fcd16) y `git checkout develop` para volver. Captura: git_readme_main.png (16/12/2026).

## README de develop (16/12/2026)

He actualizado el README técnico de develop con todo lo hecho hasta ahora: para qué es cada rama, las carpetas (también la app `paginas` y lo que hay en `docs`), los usuarios de prueba, las páginas de la web, cómo pasar las pruebas (32) y el avance del diseño (pasos 1 a 4 hechos) y de los incrementos.

## Modelo de datos (16/12/2026)

Hice el diagrama entidad-relación en Miro y lo he guardado en `docs/diseno/` (`diagrama_entidad_relacion.png`, `.svg` y `.mmd`). La explicación está en `docs/diseno/modelo_datos.md`.

- 8 entidades, como en el anteproyecto: USUARIO y GRUPO (las de Django), CLIENTE, TALLER, SOLICITUD, FOTO, PRESUPUESTO y CITA.
- Cada solicitud va a un solo taller, los datos del dispositivo van dentro de la solicitud y no hay valoraciones ni historial de estados.
- El diagrama va en el informe (imagen `diagrama_entidad_relacion.png`).
- Todavía no está pasado a modelos de Django: es el siguiente paso.

También he subido `docs/diseno/identidad_visual.png` (logo, paleta de colores y tipografía del anteproyecto), que es la referencia que sigo para el diseño de la web.

## Nombre completo (16/12/2026)

He puesto mi nombre completo, Katya Thais Vargas Piñera, en el pie de la web (`base.html`). En los README de main y develop lo cambié yo desde GitHub.

## Resumen del 16/12/2026

Hoy he terminado el incremento 1 (usuarios con roles) y los pasos 1 a 4 del diseño de la web, con 32 pruebas automáticas que pasan todas. También he organizado el repositorio (main de presentación y develop de trabajo), he hecho el Excel de control y el diagrama entidad-relación.

Queda pendiente para los próximos días:

- Paso 5 del diseño: panel del taller con menú lateral y contadores.
- Pasar el diagrama entidad-relación a modelos de Django.
- Captura de la página de inicio tal y como ha quedado.
- Figma fase 2 (en pausa hasta principios de enero).
- Instalar Docker Desktop y pasar a MariaDB.
- Informe del desarrollo en DOCX y PDF.
