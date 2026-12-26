const SKROT = '5160c37669dfded89684d4dd04df2aaf2860e986810be3eb757f96a35044ba4b';
const skrot = async (t) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, '0')).join('');

export default async function middleware(req) {
  const url = new URL(req.url);
  const q = url.searchParams.get('podglad');
  if (q && (await skrot(q)) === SKROT) {
    url.searchParams.delete('podglad');
    return new Response(null, { status: 302, headers: {
      Location: url.pathname.replace(/^\/+/, '/') + url.search,
      'Set-Cookie': `podglad=${q}; Path=/; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax`,
      'Cache-Control': 'no-store',
    } });
  }
  const c = (req.headers.get('cookie') || '').match(/(?:^|;\s*)podglad=([\w-]+)/);
  if (c && (await skrot(c[1])) === SKROT) return;
  return new Response('<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Podgląd zamknięty</title><p>Ta strona jest w przygotowaniu.</p></html>', {
    status: 403,
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'X-Robots-Tag': 'noindex, nofollow', 'Cache-Control': 'no-store' },
  });
}
