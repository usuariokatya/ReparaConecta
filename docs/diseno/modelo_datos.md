# Modelo de datos (diagrama entidad-relación)

Diagrama hecho en Miro el 16/12/2026. En esta carpeta está como imagen (`diagrama_entidad_relacion.png` y `.svg`) y el código del diagrama en Mermaid (`diagrama_entidad_relacion.mmd`).

![Diagrama entidad-relación](diagrama_entidad_relacion.png)

## Entidades (8)

| Entidad | Para qué es | Campos |
|---|---|---|
| **USUARIO** | La cuenta para entrar. Es la tabla `auth_user` de Django | id, username (único), email, password (cifrada por Django), first_name, last_name, date_joined |
| **GRUPO** | El tipo de cuenta. Es la tabla `auth_group` de Django | id, name (`cliente` o `taller`) |
| **CLIENTE** | Datos del cliente (perfil 1 a 1 con su usuario) | id, usuario_id (FK, único), telefono, ciudad, codigo_postal |
| **TALLER** | Datos del taller (perfil 1 a 1 con su usuario) | id, usuario_id (FK, único), nombre_comercial, direccion, ciudad, codigo_postal, telefono, descripcion, horario |
| **SOLICITUD** | La reparación que pide un cliente a un taller | id, cliente_id (FK), taller_id (FK), tipo_dispositivo, marca, modelo, descripcion_averia, estado, fecha_creacion, fecha_ultimo_cambio, fecha_estimada_fin |
| **FOTO** | Fotos de la avería | id, solicitud_id (FK), imagen, fecha_subida |
| **PRESUPUESTO** | Precio y plazo que manda el taller | id, solicitud_id (FK), importe, plazo_dias, detalle, estado, fecha_envio, fecha_respuesta |
| **CITA** | Cita para llevar el dispositivo | id, solicitud_id (FK), fecha_hora, estado, observaciones |

Estados:

- **Solicitud:** pendiente → presupuestada → aceptada → en_reparacion → lista → entregada
- **Presupuesto:** pendiente, aceptado o rechazado
- **Cita:** solicitada, confirmada o cancelada. No puede haber dos citas a la misma hora en el mismo taller.

`fecha_estimada_fin` sirve para enseñar al cliente el tiempo que falta.

## Relaciones

| Relación | Tipo |
|---|---|
| USUARIO pertenece a GRUPO | N:M (lo hace Django con `auth_user_groups`) |
| USUARIO es CLIENTE | 1 : 0..1 |
| USUARIO es TALLER | 1 : 0..1 |
| CLIENTE pide SOLICITUD | 1 : N |
| TALLER recibe SOLICITUD | 1 : N |
| SOLICITUD incluye FOTO | 1 : N |
| SOLICITUD tiene PRESUPUESTO | 1 : N |
| SOLICITUD tiene CITA | 1 : N |

## Decisiones

- **Cada solicitud va a un solo taller.** El cliente elige el taller y le pide presupuesto a ese. Si no le convence, puede rechazarlo y el taller puede mandar otro (por eso una solicitud puede tener varios presupuestos).
- **Los datos del dispositivo van dentro de la solicitud** (tipo, marca y modelo). No hago una tabla aparte porque el cliente no guarda sus dispositivos, solo dice cuál quiere reparar.
- **No hay valoraciones ni historial de estados**, porque no salen en el anteproyecto. Si da tiempo se pueden añadir al final.
- **Usuarios y grupos son los de Django**, no los hago yo. Los roles ya funcionan así desde el incremento 1.

## Siguiente paso

Pasar el diagrama a modelos de Django. El modelo `Taller` que ya existe (nombre, dirección, teléfono y cuota al día) se tendrá que adaptar a los campos del diagrama, y habrá que crear `Cliente`, `Solicitud`, `Foto`, `Presupuesto` y `Cita`.
