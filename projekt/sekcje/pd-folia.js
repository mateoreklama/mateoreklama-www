(() => {
  const s = document.querySelector('.fl');
  if (!s || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const st = s.querySelector('.fl-s'), ul = s.querySelector('.fl-l'), wsk = s.querySelector('.fl-w');
  const el = (t, c, r, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; if (r) r.append(e); return e; };
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), CI = '#101113', JA = '#fbfaf6';
  const D = [...ul.children].map(e => ({ e, n: e.querySelector('.fl-p b').textContent, o: e.querySelector('.fl-p span').textContent, h: e.querySelector('a')?.href, k: e.dataset.kolor, i: e.dataset.tusz === 'j' ? JA : CI, x: e.dataset.folia, ...JSON.parse(e.dataset.karta) }));
  D.forEach(d => { const p = d.e.querySelector('.fl-p'); p.style.background = d.k; p.style.color = d.i; });
  const F = D.filter(d => d.x !== undefined), NF = F.length + 1, KROK = .95; // okładka + prace; wysokości ekranu na jedną folię
  s.style.height = `${(NF * KROK + 7) * 100}svh`;
  const vh = () => st.offsetHeight;

  /* ---------- folia: zawijanie na walcu liczone w shaderze ---------- */
  const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}', FS = `precision highp float;
uniform vec2 R,U;uniform float T0,r0,Q,L,Z;uniform sampler2D A,B;
float h(vec2 p){p=fract(p*vec2(127.1,311.7));p+=dot(p,p+34.5);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float sd(vec2 q){return max(max(-q.x,q.x-R.x),max(-q.y,q.y-R.y));}
vec3 ta(vec2 q){return texture2D(A,clamp(q/R,.001,.999)).rgb;}
float fala(vec2 m){return n(vec2(m.x*.011,m.y*.0034)+Z)*.7+n(vec2(m.x*.034,m.y*.009)+Z*2.)*.3;}
void main(){
 vec2 p=vec2(gl_FragCoord.x,0.)/Q;p.y=R.y-gl_FragCoord.y/Q;
 vec2 W=vec2(-U.y,U.x),c=p-R;float d=dot(c,U),v=dot(c,W);
 float r=r0*(.88+.24*n(vec2(v*.0032+Z,3.))),t=T0+(n(vec2(v*.0055,Z))-.5)*r0*.38,x=t-d,PI=3.14159265;
 vec3 Li=normalize(vec3(-.42,-.52,.78)),Ha=normalize(Li+vec3(0,0,1));
 vec4 o;
 if(x<=0.){
  vec3 f=ta(p);
  vec2 ps=p+vec2(.30,.42)*r*1.5;float ds=dot(ps-R,U),q=t-r*PI-(ds-t);
  float sh=1.-smoothstep(-r*1.1,r*.9,sd(ps+U*(q-ds)));
  f*=1.-.46*sh*smoothstep(-r*.2,r*.8,ds-t+r*.5);
  f*=1.-.30*exp(x/(r*.28));f+=.10*exp(-pow((x+r*.55)/(r*.22),2.));
  o=vec4(f,1.);
 }else{
  float cien=.66*exp(-max(x-r*.75,0.)/(r*.75))+.16*exp(-x/(r*3.2));
  if(L>.5)o=vec4(0.,0.,0.,min(cien,.8));else o=vec4(texture2D(B,p/R).rgb*(1.-min(cien,.8)),1.);
  if(x<r){float a=asin(x/r);vec2 q=p+U*(t-r*a-d);float m=smoothstep(.6,-.6,sd(q));o=mix(o,vec4(ta(q)*(.30+.45*cos(a)),1.),m);}
 }
 if(x<r){
  float a=x>0.?PI-asin(x/r):PI,dl=x>0.?t-r*a:t-r*PI+x,nx=sin(a),nz=-cos(a);
  vec2 q=p+U*(dl-d);float e=sd(q),m=smoothstep(.7,-.7,e);
  if(m>0.){
   vec2 mm=vec2(dl,v);float k=fala(mm),gx=fala(mm+vec2(3.,0.))-k,gy=fala(mm+vec2(0.,3.))-k,far=smoothstep(0.,r*5.,-x);
   vec3 N=normalize(vec3(-U*nx-(U*gx+W*gy)*(1.15+1.9*(1.-far)),nz+.02));
   float dif=max(dot(N,Li),0.),sp=pow(max(dot(N,Ha),0.),46.),sz=pow(max(dot(N,Ha),0.),12.);
   vec3 b=mix(vec3(.90,.895,.88),ta(q),.13);
   vec3 g=b*(.36+.80*dif)+vec3(1.,.985,.95)*(sp*.40+sz*.09);
   g*=.86+.14*smoothstep(0.,.45,nz);
   g+=.16*smoothstep(-2.2,-.4,e);
   o=mix(o,vec4(g,1.),m);
  }
 }
 gl_FragColor=o;
}`;
  const rog = el('button', 'fl-r', st); rog.type = 'button'; rog.ariaLabel = 'Odklej folię'; let fp = 0;
  const cel = () => cl((scrollY - s.offsetTop) / (vh() * KROK), 0, NF);
  rog.onclick = () => { start(); scrollTo({ top: s.offsetTop + Math.min(NF, Math.floor(cel() + .01) + 1) * vh() * KROK + 1, behavior: 'smooth' }); };
  const foliaStart = () => {
    const cv = el('canvas', 'fl-g'); st.insertBefore(cv, rog); cv.setAttribute('aria-hidden', 'true');
    const gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false }); if (!gl) { cv.remove(); return; }
    const sh = (t, x) => { const o = gl.createShader(t); gl.shaderSource(o, x); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); gl.attachShader(pr, o); };
    const pr = gl.createProgram(); sh(gl.VERTEX_SHADER, VS); sh(gl.FRAGMENT_SHADER, FS); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a'); const a = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    const u = n => gl.getUniformLocation(pr, n), UU = Object.fromEntries(['R', 'U', 'T0', 'r0', 'Q', 'L', 'Z', 'A', 'B'].map(n => [n, u(n)]));
    let w, h, Q, T = [], raf = 0, t0 = 0, vel = 0, gen = 0, gotowa = false;
    // napis dopasowany do szerokości, łamany na wiersze
    const napis = (c, t, x, y, max, size, krok = 1.02) => { const f = k => { c.font = `800 expanded ${k}px Arc, sans-serif`; if ('letterSpacing' in c) c.letterSpacing = -.045 * k + 'px'; }; f(size); const sl = t.split(' '); let k = size; const m = Math.max(...sl.map(q => c.measureText(q).width)); if (m > max) k *= max / m; f(k); const W = []; for (const q of sl) { const z = W.at(-1) ? W.at(-1) + ' ' + q : q; if (W.length && c.measureText(z).width <= max) W[W.length - 1] = z; else W.push(q); } W.forEach((q, i) => c.fillText(q, x, y - (W.length - 1 - i) * k * krok)); if ('letterSpacing' in c) c.letterSpacing = '0px'; return W.length * k * krok; };
    const opis = (c, t, x, y, max, k) => { c.font = `500 ${k}px Fam, sans-serif`; let l = '', i = 0; for (const q of t.split(' ')) { const z = l ? l + ' ' + q : q; if (l && c.measureText(z).width > max) { c.fillText(l, x, y + i++ * k * 1.4); l = q; } else l = z; } c.fillText(l, x, y + i * k * 1.4); };
    const plakat = (d, im) => {
      const c = document.createElement('canvas'), m = w < h, g = c.getContext('2d'); c.width = Math.round(w * Q); c.height = Math.round(h * Q); g.scale(Q, Q);
      const bok = m ? 20 : Math.min(64, Math.max(20, w * .04));
      g.fillStyle = d ? d.k : getComputedStyle(st).getPropertyValue('--z') || '#ffc937'; g.fillRect(0, 0, w, h);
      if (!d) {
        g.fillStyle = CI; const o = st.getBoundingClientRect().top;
        for (const [q, waga, rodz] of [['h1', '800 expanded', 'Arc'], ['p', '400', 'Fam']]) {
          const e = s.querySelector('.fl-t ' + q), cs = getComputedStyle(e), k = parseFloat(cs.fontSize), lh = parseFloat(cs.lineHeight), z = document.createRange(), W = []; g.font = `${waga} ${k}px ${rodz}, sans-serif`; if ('letterSpacing' in g) g.letterSpacing = cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing;
          const tn = e.firstChild; let l = null; tn.data.split(/(?<= )/).reduce((n, x) => { z.setStart(tn, n); z.setEnd(tn, n + x.length); const b = z.getClientRects()[0]; if (l && Math.abs(l.y - b.top) < 3) l.t += x; else W.push(l = { t: x, y: b.top, x: b.left, h: b.height }); return n + x.length; }, 0);
          const m = g.measureText('H'), as = m.fontBoundingBoxAscent ?? k * .9, de = m.fontBoundingBoxDescent ?? k * .25; W.forEach(x => g.fillText(x.t, x.x, x.y - o + (x.h - as - de) / 2 + as));
        }
        if ('letterSpacing' in g) g.letterSpacing = '0px'; return c;
      }
      const X = m ? 0 : w * .34, H = m ? h * .7 : h, Wi = w - X, sk = Math.max(Wi / im.width, H / im.height), sw = Wi / sk, sH = H / sk, fx = m ? +d.x : .5;
      g.drawImage(im, cl(im.width * fx - sw / 2, 0, im.width - sw), (im.height - sH) * .5, sw, sH, X, 0, Wi, H);
      g.fillStyle = d.i; const mx = (m ? w : X) - bok * 2, y = m ? h * .7 + (h * .3) * .47 : h * .8; napis(g, d.n, bok, y, mx, m ? 44 : Math.min(76, w * .05)); opis(g, d.o, bok, y + (m ? 32 : 46), mx, m ? 18 : 21); return c;
    };
    const tex = c => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, c); for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return t; };
    const obraz = F.map(d => { const i = new Image(); i.src = d.foto; return i.decode().then(() => i, () => null); });
    const rysuj = () => {
      const A = Math.min(NF - 1, Math.floor(fp + .003)), kon = fp >= NF - .002; cv.hidden = rog.hidden = kon; if (kon || !T[A]) return;
      const f0 = cl((fp - A - .1) / .9), f = f0 * f0 * (3 - 2 * f0), m = Math.min(w, h), al = cl(Math.atan2(h, w) * .62 + .30 - f * .22 + cl(vel * 2.2, -.16, .16), .15, 1.35), U = [-Math.cos(al), -Math.sin(al)], mx = w * Math.cos(al) + h * Math.sin(al);
      const r = m * (.030 + .075 * Math.sin(Math.PI * Math.min(1, f * 1.15 + .02)) ** .8 + Math.min(.03, Math.abs(vel) * .5)), hint = m * .23, t = hint + (mx + r * 4 - hint) * f;
      gl.viewport(0, 0, cv.width, cv.height); gl.uniform2f(UU.R, w, h); gl.uniform2f(UU.U, ...U); gl.uniform1f(UU.T0, t); gl.uniform1f(UU.r0, Math.max(6, r)); gl.uniform1f(UU.Q, cv.width / w); gl.uniform1f(UU.L, A === NF - 1 ? 1 : 0); gl.uniform1f(UU.Z, A * 7.3 + 1.7);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, T[A]); gl.uniform1i(UU.A, 0); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, T[A + 1] || T[A]); gl.uniform1i(UU.B, 1); gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    const kl = q => { const dt = Math.min(48, q - t0 || 16); t0 = q; const c = cel(), z = fp; fp += (c - fp) * (1 - Math.exp(-dt / 105)); if (Math.abs(c - fp) < .0006) fp = c; vel += ((fp - z) / dt * 16 - vel) * .14; if (Math.abs(vel) < .0003) vel = 0; rysuj(); raf = fp !== c || vel ? requestAnimationFrame(kl) : 0; };
    const go = () => { if (!raf) { t0 = 0; raf = requestAnimationFrame(kl); } };
    const buduj = async () => {
      const g = ++gen; w = st.offsetWidth; h = vh(); Q = Math.min(2, devicePixelRatio || 1); const zap = [null, ...F].map(() => null);
      await Promise.all([document.fonts.load('800 expanded 40px Arc', 'Realizacjeółą'), document.fonts.load('500 20px Fam', 'Szyldyłą')]).catch(() => {});
      if (g !== gen) return; cv.width = Math.round(w * Q); cv.height = Math.round(h * Q); T.forEach(t => t && gl.deleteTexture(t)); T = zap; T[0] = tex(plakat()); T[1] = T[1] || T[0]; if (gotowa) fp = cel(); gotowa = true; rysuj(); s.classList.add('fl--gl'); go();
      for (let i = 0; i < F.length; i++) { const im = await obraz[i]; if (g !== gen) return; if (im) T[i + 1] = tex(plakat(F[i], im)); if (i < F.length) rysuj(); }
    };
    addEventListener('scroll', go, { passive: true }); let ow = innerWidth, oh = vh(), tt; addEventListener('resize', () => { if (innerWidth === ow && vh() === oh) return; ow = innerWidth; oh = vh(); clearTimeout(tt); tt = setTimeout(buduj, 150); });
    buduj();
  };

  /* ---------- stół ---------- */
  const KOL = 7, dlg = el('dialog', 'kp', st); let w, g, K, TW, x = 0, y = 0, vx = 0, vy = 0, dr = null, ile = 0, os = scrollY, wid = true, t0 = 0, ruszony = false;
  const mod = (a, m) => ((a % m) + m) % m;
  const miary = () => { w = innerWidth < 800 ? innerWidth * .56 : Math.max(250, innerWidth * .2); g = w * .12; s.style.setProperty('--w', w + 'px'); TW = KOL * (w + g); K = Array.from({ length: KOL }, () => ({ h: 0, i: [] })); D.forEach((d, i) => { const k = K[(i * 3) % KOL], h = d.e.offsetHeight; k.i.push({ d, y: k.h, h }); k.h += h + g; }); };
  const znik = () => { ruszony = true; wsk.classList.add('nie'); };
  const kl = q => {
    const dt = Math.min(48, q - t0 || 16) / 16; t0 = q; if (!wid) return; requestAnimationFrame(kl);
    const akt = cel() >= NF - 1.02, sy = scrollY, po = cel() >= NF; if (!akt) { os = sy; if (K.ok) return; } K.ok = true;
    if (po) { vy += (os - sy) * .15; vx += (os - sy) * .05; wsk.hidden = false; } os = sy;
    if (!dr) { x += vx * dt; y += vy * dt; vx *= .93 ** dt; vy *= .93 ** dt; if (!dlg.open) { x -= .28 * dt; y -= .16 * dt; } }
    const cx = innerWidth / 2, cy = vh() / 2;
    K.forEach((k, c) => { const X = mod(c * (w + g) + x + w, TW) - w * 1.1, v = 1 + ((c * 5) % 7 - 3) * .07; for (const it of k.i) { const Y = mod(it.y + y * v + it.h + c * 137, k.h) - it.h * 1.1, dx = (X + w / 2 - cx) / cx, dy = (Y + it.h / 2 - cy) / cy, r = Math.min(1.6, dx * dx + dy * dy); it.d.e.style.transform = `translate(${X.toFixed(1)}px,${Y.toFixed(1)}px) rotate(${(cl(vx * .12, -4, 4) + dx * dy * 2.5).toFixed(2)}deg) scale(${(1.08 - r * .13).toFixed(3)})`; it.X = X; it.Y = Y; } });
    ul.classList.toggle('leci', Math.hypot(vx, vy) > 9 || (!!dr && ile > 12));
  };
  st.addEventListener('pointerdown', e => { if (dlg.open || cel() < NF - .3) return; dr = [e.clientX, e.clientY]; ile = 0; vx = vy = 0; });
  addEventListener('pointermove', e => { if (!dr) return; const a = e.clientX - dr[0], b = e.clientY - dr[1]; dr = [e.clientX, e.clientY]; ile += Math.abs(a) + Math.abs(b); if (ile > 6) { x += a; y += b; vx = a; vy = b; znik(); } });
  for (const z of ['pointerup', 'pointercancel']) addEventListener(z, () => { dr = null; });
  st.addEventListener('dragstart', e => e.preventDefault());

  /* ---------- karta pracy ---------- */
  const EZ = 'cubic-bezier(.2,.8,.2,1)'; let pan = [];
  const karta = (d, skad) => {
    pan.forEach(a => a.cancel()); pan = []; dlg.replaceChildren(); dlg.scrollTop = 0; for (const [k, v] of [['--k', d.k], ['--i', d.i], ['--k2', d.i === JA ? CI : JA]]) dlg.style.setProperty(k, v); dlg.setAttribute('aria-label', d.n);
    const o = el('div', 'kp-o', dlg), alt = d.e.querySelector('img').alt; let ob;
    if (d.strona) {
      ob = el('div', 'kp-m', o); ob.tabIndex = 0; ob.setAttribute('role', 'region'); ob.setAttribute('aria-label', 'Podgląd strony ' + d.n + ', można przewijać'); const im = el('img', '', ob); im.alt = alt; im.src = d.strona;
      im.onload = () => { if (im.offsetHeight < ob.clientHeight - 4) ob.style.top = `calc(100% - ${im.offsetHeight}px)`; };
      // strona sama pokazuje się od góry do dołu, dopóki ktoś jej nie dotknie
      let stop = false, t1 = 0, poz = 0; for (const z of ['wheel', 'pointerdown', 'keydown']) ob.addEventListener(z, () => { stop = true; }, { passive: true });
      const jedz = q => { if (stop || !dlg.open || !ob.isConnected) return; if (t1) { poz += (q - t1) * .045; ob.scrollTop = poz; } t1 = q; if (poz < ob.scrollHeight - ob.clientHeight) requestAnimationFrame(jedz); }; setTimeout(() => requestAnimationFrame(jedz), 1300);
      if (d.tel) { const e = el('div', 'kp-e', o), i = el('img', '', e); i.alt = ''; i.onload = () => { if (i.naturalWidth / i.naturalHeight > .55) e.style.aspectRatio = `${i.naturalWidth} / ${i.naturalHeight}`; const r = i.offsetHeight - e.clientHeight; if (r > 10) pan.push(i.animate([{ transform: 'none' }, { transform: `translateY(${-r}px)` }], { duration: r * 26, delay: 1600, fill: 'both', easing: 'linear', direction: 'alternate', iterations: Infinity })); }; i.src = d.tel; e.animate([{ transform: 'translateY(60%)', opacity: 0 }, {}], { duration: 700, delay: 260, easing: EZ, fill: 'backwards' }); }
    } else { ob = el('img', 'kp-f', o); ob.alt = alt; ob.src = d.foto; }
    const c = el('div', 'kp-c' + (d.meta ? '' : ' kp-c--k'), dlg); el('h2', '', c, d.n); el('p', 'kp-d', c, d.o); if (d.opis) el('p', 'kp-op', c, d.opis);
    if (d.meta) { const l = el('dl', '', c); for (const [a, b] of d.meta) { const q = el('div', '', l); el('dt', '', q, a); el('dd', '', q, b); } }
    if (d.zakres) { const l = el('ul', 'kp-z', c); for (const z of d.zakres) el('li', '', l, z); }
    if (d.h || d.adres) { const a = el('div', 'kp-a', c); if (d.h) el('a', '', a, 'Cały projekt').href = d.h; if (d.adres) { const q = el('a', '', a, 'Otwórz stronę klienta'); q.href = d.adres; q.rel = 'noopener'; } }
    const nv = el('div', 'kp-n', c), i = D.indexOf(d), pr = D[(i - 1 + D.length) % D.length], na = D[(i + 1) % D.length], b1 = el('button', '', nv, '← ' + pr.n), b2 = el('button', '', nv, na.n + ' →'); b1.type = b2.type = 'button'; b1.ariaLabel = 'Poprzednia praca: ' + pr.n; b2.ariaLabel = 'Następna praca: ' + na.n; b1.onclick = () => karta(pr); b2.onclick = () => karta(na);
    const zx = el('button', 'kp-x', dlg, '×'); zx.type = 'button'; zx.ariaLabel = 'Zamknij'; zx.onclick = () => dlg.close(); if (!dlg.open) { dlg.showModal(); zx.focus({ preventScroll: true }); }
    const lec = () => { const r = ob.getBoundingClientRect(); if (skad && r.width) { const k = skad.width / r.width; ob.animate([{ transform: `translate(${skad.x + skad.width / 2 - r.x - r.width / 2}px,${skad.y - r.y - r.height * (1 - k) / 2}px) scale(${k})` }, { transform: 'none' }], { duration: 620, easing: EZ }); } else ob.animate([{ transform: 'translateX(12%)', opacity: 0 }, {}], { duration: 480, easing: EZ }); };
    if (ob.decode) ob.decode().then(lec, lec); else lec();
    [...c.children].forEach((e, j) => e.animate([{ transform: 'translateY(1.6rem)', opacity: 0 }, {}], { duration: 460, delay: (skad ? 180 : 60) + j * 55, easing: EZ, fill: 'backwards' }));
    if (skad) dlg.animate([{ backgroundColor: 'transparent' }, {}], { duration: 380 });
  };
  dlg.addEventListener('keydown', e => { if (e.target.closest('.kp-m')) return; const b = dlg.querySelectorAll('.kp-n button'); if (e.key === 'ArrowLeft') b[0].click(); if (e.key === 'ArrowRight') b[1].click(); });
  D.forEach(d => { const k = d.e.querySelector('.fl-k'), otw = () => { znik(); vx = vy = 0; karta(d, d.e.querySelector('img').getBoundingClientRect()); }; if (!d.h) { k.tabIndex = 0; k.setAttribute('role', 'button'); } k.addEventListener('click', e => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); if (ile <= 6) otw(); }); k.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); ile = 0; otw(); } });
    k.addEventListener('focus', () => { if (!k.matches(':focus-visible')) return; if (cel() < NF) { scrollTo({ top: s.offsetTop + NF * KROK * vh() + 2, behavior: 'instant' }); os = scrollY; } const it = K.flatMap(q => q.i).find(q => q.d === d); st.scrollTop = ul.scrollTop = 0; x += innerWidth / 2 - it.X - w / 2; y += vh() / 2 - it.Y - it.h / 2; }); });
  const stolStart = () => { miary(); addEventListener('resize', miary); new IntersectionObserver(e => { const v = e.at(-1).isIntersecting; if (v && !wid) { wid = true; os = scrollY; requestAnimationFrame(kl); } else wid = v; }).observe(st); requestAnimationFrame(kl); };
  // folia i zdjęcia ładują się dopiero przy pierwszym ruchu (albo po 8 s), żeby start strony był lekki
  let ruszyl = false; const ZD = ['scroll', 'pointermove', 'pointerdown', 'touchstart', 'keydown'];
  function start() { if (ruszyl) return; ruszyl = true; ZD.forEach(z => removeEventListener(z, start)); s.classList.add('fl--st'); foliaStart(); stolStart(); }
  ZD.forEach(z => addEventListener(z, start, { passive: true })); if (scrollY > 5) start(); else setTimeout(start, 8000);
})();
