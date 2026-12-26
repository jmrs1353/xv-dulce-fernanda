// Sirve la invitación y guarda los cambios que se hacen con el lápiz de editar.
// La contraseña es el secreto ADMIN_PASSWORD, que se pone en el panel de Cloudflare.

const TEXTOS = ['title', 'name', 'pre', 'quote', 'dateText', 'timeText', 'eventISO', 'mass', 'venue', 'address',
  'mapUrl', 'gifts', 'thanks', 'rsvpText', 'phone', 'contact', 'parents', 'audioName'];
const MAX_ESTADO = 8 * 1024 * 1024;
const MAX_CANCION = 10 * 1024 * 1024;

const json = (datos, status = 200) => Response.json(datos, { status, headers: { 'cache-control': 'no-store' } });

async function iguales(a, b) {
  const h = async t => new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));
  return crypto.subtle.timingSafeEqual(await h(a), await h(b));
}

// Devuelve una respuesta de error, o null si el acceso es correcto.
async function revisarAcceso(request, env) {
  if (!env.ADMIN_PASSWORD) return json({ error: 'Falta poner la contraseña ADMIN_PASSWORD en Cloudflare.' }, 503);
  const ip = request.headers.get('cf-connecting-ip') || 'local';
  if (!(await env.INTENTOS.limit({ key: ip })).success) return json({ error: 'Demasiados intentos. Espera un minuto.' }, 429);
  let usuario = '', clave = '';
  try {
    const datos = atob((request.headers.get('authorization') || '').replace(/^Basic /, ''));
    const texto = new TextDecoder().decode(Uint8Array.from(datos, c => c.charCodeAt(0)));
    const i = texto.indexOf(':');
    usuario = texto.slice(0, i).trim().toLowerCase();
    clave = texto.slice(i + 1);
  } catch { /* cabecera mal formada: se rechaza abajo */ }
  const ok = (await iguales(usuario, 'admin')) & (await iguales(clave, env.ADMIN_PASSWORD));
  return ok ? null : json({ error: 'Usuario o contraseña incorrectos.' }, 401);
}

function limpiar(datos) {
  if (!datos || typeof datos !== 'object') return null;
  const s = {};
  for (const k of TEXTOS) if (typeof datos[k] === 'string') s[k] = datos[k].slice(0, 2000);
  if (!s.title || !s.name || !Array.isArray(datos.photos) || !datos.photos.length || datos.photos.length > 9) return null;
  if (!datos.photos.every(p => typeof p === 'string' && /^data:image\/(jpeg|png|webp);base64,[\w+/=]+$/.test(p))) return null;
  s.photos = datos.photos;
  s.audio = /^(\/api\/cancion\?v=\d+|cancion\.mp3)$/.test(datos.audio) ? datos.audio : '';
  return s;
}

async function api(ruta, request, env) {
  if (ruta === '/api/cancion' && (request.method === 'GET' || request.method === 'HEAD')) {
    const { value, metadata } = env.DATOS ? await env.DATOS.getWithMetadata('cancion', 'arrayBuffer') : {};
    if (!value) return new Response('No hay canción', { status: 404 });
    return porPartes(request, value, metadata?.tipo || 'audio/mpeg');
  }
  if (!['/api/entrar', '/api/estado', '/api/cancion'].includes(ruta)) return json({ error: 'No existe.' }, 404);
  if (request.method !== (ruta === '/api/entrar' ? 'POST' : 'PUT')) return json({ error: 'Método no permitido.' }, 405);

  const rechazo = await revisarAcceso(request, env);
  if (rechazo) return rechazo;
  if (ruta === '/api/entrar') return json({ ok: true });

  const max = ruta === '/api/estado' ? MAX_ESTADO : MAX_CANCION;
  if (Number(request.headers.get('content-length')) > max) return json({ error: 'El archivo es demasiado grande.' }, 413);
  const cuerpo = await request.arrayBuffer();
  if (cuerpo.byteLength > max) return json({ error: 'El archivo es demasiado grande.' }, 413);

  if (ruta === '/api/cancion') {
    const tipo = request.headers.get('content-type') || '';
    if (!/^audio\/[\w.+-]+$/.test(tipo)) return json({ error: 'Ese archivo no es de audio.' }, 400);
    await env.DATOS.put('cancion', cuerpo, { metadata: { tipo } });
    return json({ audio: '/api/cancion?v=' + Date.now() });
  }
  let estado = null;
  try { estado = limpiar(JSON.parse(new TextDecoder().decode(cuerpo))); } catch { /* se rechaza abajo */ }
  if (!estado) return json({ error: 'Faltan datos de la invitación o una foto no es válida.' }, 400);
  await env.DATOS.put('estado', JSON.stringify(estado));
  return json({ ok: true });
}

// Los iPhone solo reproducen audio si el servidor acepta pedidos por partes (Range).
function porPartes(request, datos, tipo) {
  const total = datos.byteLength;
  const headers = { 'content-type': tipo, 'accept-ranges': 'bytes', 'cache-control': 'public, max-age=86400' };
  const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('range') || '');
  if (!m || (!m[1] && !m[2])) {
    return new Response(request.method === 'HEAD' ? null : datos, { headers: { ...headers, 'content-length': String(total) } });
  }
  const ini = m[1] ? Number(m[1]) : Math.max(0, total - Number(m[2]));
  const fin = m[1] && m[2] ? Math.min(Number(m[2]), total - 1) : total - 1;
  if (ini > fin) return new Response(null, { status: 416, headers: { 'content-range': `bytes */${total}` } });
  return new Response(request.method === 'HEAD' ? null : datos.slice(ini, fin + 1), {
    status: 206,
    headers: { ...headers, 'content-range': `bytes ${ini}-${fin}/${total}`, 'content-length': String(fin - ini + 1) },
  });
}

async function pagina(url, env) {
  const [base, guardado] = await Promise.all([
    env.ASSETS.fetch(new Request(new URL('/', url))),
    // Si el almacén falla, los invitados ven la versión del repositorio.
    env.DATOS ? env.DATOS.get('estado').catch(() => null) : null,
  ]);
  const headers = new Headers(base.headers);
  headers.delete('etag');
  headers.set('cache-control', 'no-cache');
  let r = new HTMLRewriter()
    .on('html', { element(e) { e.setAttribute('data-edit', ''); } })
    // La vista previa de WhatsApp usa la dirección con la que se abrió la página, aunque cambie el subdominio.
    .on('meta[property="og:image"]', { element(e) { e.setAttribute('content', `${url.origin}/preview.jpg`); } })
    .on('meta[property="og:url"]', { element(e) { e.setAttribute('content', `${url.origin}/`); } });
  if (guardado) r = r.on('#state', { element(e) { e.setInnerContent(guardado.replace(/</g, '\\u003c'), { html: true }); } });
  return r.transform(new Response(base.body, { status: base.status, headers }));
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname.startsWith('/api/')) return api(url.pathname, request, env);
    if (request.method !== 'GET' && request.method !== 'HEAD') return env.ASSETS.fetch(request);
    if (url.pathname === '/') return pagina(url, env);
    if (url.pathname === '/cancion.mp3') {
      const r = await env.ASSETS.fetch(new Request(url));
      return r.ok ? porPartes(request, await r.arrayBuffer(), 'audio/mpeg') : r;
    }
    return env.ASSETS.fetch(request);
  },
};
