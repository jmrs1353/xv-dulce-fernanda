# XV años de Dulce Fernanda

Invitación web de XV años con tema de Cenicienta.

| Ruta | Contenido |
|---|---|
| `index.html` | Página de entrada: redirige a la invitación publicada en Claude |
| `preview.jpg` | Imagen de vista previa para WhatsApp |
| `invitacion/index.html` | Código fuente de la invitación (estilos, programa, textos y fotos en un solo archivo) |
| `invitacion/zapatilla.webp` | Zapatilla de la portada |
| `invitacion/diseno/` | Imágenes de trabajo y `adornos.py`, que genera las opciones de adorno |

## Editar

Los textos y las fotos están en el bloque `<script id="state">` de `invitacion/index.html`.

La copia de `invitacion/` es independiente de la invitación publicada en Claude: un cambio en una no
actualiza la otra. Esta copia no incluye la canción de fondo, así que se abre sin música. El panel de edición solo guarda cambios en la versión publicada en Claude.

## Verla en la computadora

```sh
python3 -m http.server --directory invitacion
```

Después abre <http://localhost:8000>.
