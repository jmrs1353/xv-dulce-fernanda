# XV años de Dulce Fernanda

Invitación web de XV años con tema de Cenicienta. Cloudflare publica solo lo que esté en `main`.

| Archivo | Contenido |
|---|---|
| `index.html` | La invitación (estilos, programa, textos y fotos iniciales) y el panel de edición |
| `servidor.js` | Entrega la página y guarda los cambios hechos con el lápiz |
| `wrangler.jsonc` | Configuración de Cloudflare |
| `cancion.mp3`, `zapatilla.webp` | Canción de fondo y zapatilla de la portada |
| `preview.jpg` | Imagen de vista previa para WhatsApp |

## Editar

El lápiz al pie de la página abre el panel. El usuario es `admin` y la contraseña es el secreto `ADMIN_PASSWORD` del Worker en Cloudflare (Settings > Variables and Secrets, tipo **Secret**). Sin ese secreto nadie puede guardar.

Los cambios se guardan en el almacén KV `DATOS` y tienen prioridad sobre los textos y fotos de `index.html`. Para volver a los de `index.html`, borra la clave `estado` del almacén.

En GitHub Pages la invitación se ve igual, pero sin lápiz ni los cambios guardados en Cloudflare.
