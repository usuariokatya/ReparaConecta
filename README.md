# ReparaConecta

**Tu dispositivo, reparado.** Antes de decidir, conoce cuánto cuesta y cuánto tiempo tomará.

Proyecto final del ciclo de **Desarrollo de Aplicaciones Multiplataforma (DAM)** · Tunivers Formación · curso 2026/2027
Autora: **Katya Thais Vargas Piñera**

---

## ¿De qué va?

ReparaConecta es una plataforma que conecta a personas que necesitan reparar un dispositivo (móvil, portátil, tablet, consola...) con talleres de reparación cercanos.

- **El cliente** pide presupuesto, compara talleres, pide cita y sigue el estado de su reparación.
- **El taller** recibe solicitudes, manda presupuestos, organiza sus citas y gestiona las reparaciones desde la web o desde una app de escritorio.

## Qué tiene

| Parte | Para quién | Tecnología |
|---|---|---|
| Web | Clientes y talleres | Python, Django, HTML y CSS |
| App de escritorio | Talleres | Python y Tkinter |
| Base de datos | Las dos | MariaDB en Docker |
| Datos de prueba | Pruebas | CSV cargados con pandas |
| Instalador | Talleres | .exe con GitHub Actions, PyInstaller e Inno Setup |

Todo se prueba con datos de prueba, no con talleres reales.

## Ramas del repositorio

- **`main`** → presentación del proyecto y las versiones que funcionan (se actualiza en cada entrega).
- **`develop`** → el trabajo del día a día: código, pruebas, capturas y el control del proyecto.

Para ver el código y cómo arrancarlo, cambia a la rama [`develop`](https://github.com/usuariokatya/ReparaConecta/tree/develop).

## Estado

| Incremento | Estado |
|---|---|
| 1. Base del proyecto y usuarios con roles (cliente / taller) | Hecho |
| Diseño de la web (inicio, acceso, cómo funciona, preguntas y contacto) | En curso |
| 2. Solicitudes de reparación con fotos | Pendiente |
| 3. Presupuestos y citas | Pendiente |
| 4. Seguimiento del estado | Pendiente |
| 5. App de escritorio con Tkinter e instalador .exe | Pendiente |

## Capturas

| Iniciar sesión | Cómo funciona |
|---|---|
| ![Iniciar sesión](https://github.com/usuariokatya/ReparaConecta/blob/develop/docs/capturas/diseno_paso3_iniciar_sesion.png?raw=true) | ![Cómo funciona](https://github.com/usuariokatya/ReparaConecta/blob/develop/docs/capturas/diseno_paso4_como_funciona.png?raw=true) |
