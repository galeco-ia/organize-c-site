// Abertura "da bagunça à ordem": os papéis soltos viram a lista organizada conforme a rolagem.
// Só roda com a classe html.anima (JS ativo e sem movimento reduzido); sem ela a lista já aparece organizada.
{
  const sec = document.getElementById('inicio');
  const mesa = document.getElementById('mesa');
  const papeis = [...mesa.querySelectorAll('.papel')];
  const topo = document.querySelector('.topo');
  const root = document.documentElement;
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const ease = t => 1 - (1 - t) ** 3;
  const L = (a, b, t) => a + (b - a) * t;

  function progresso() {
    const r = sec.getBoundingClientRect();
    const curso = sec.offsetHeight - (innerHeight - topo.offsetHeight);
    return cl((topo.offsetHeight - r.top) / curso);
  }

  function desenhar() {
    root.style.setProperty('--hh', topo.offsetHeight + 'px');
    if (!root.classList.contains('anima')) return;
    const p = progresso();
    const W = mesa.clientWidth, H = mesa.clientHeight, n = papeis.length;
    const mw = Math.min(230, W * .46), mh = Math.min(108, H * .2);
    const rh = Math.min(52, (H - 10 * (n - 1)) / n);
    if (rh < 38) { desligar(); return; } // tela baixa demais: mostra a lista já organizada
    papeis.forEach((e, i) => {
      const t = ease(cl((p - .1 - i * .07) / .22));
      const x0 = Math.min(+e.dataset.x / 100 * (W - mw) * 1.25, W - mw);
      const y0 = Math.min(+e.dataset.y / 100 * (H - mh) * 1.2, H - mh);
      e.style.left = L(x0, 0, t) + 'px';
      e.style.top = L(y0, i * (rh + 10), t) + 'px';
      e.style.width = L(mw, W, t) + 'px';
      e.style.height = L(mh, rh, t) + 'px';
      e.style.transform = `rotate(${L(+e.dataset.r, 0, t)}deg)`;
      e.style.zIndex = t > .5 ? 10 + i : i;
      e.querySelector('.m').style.opacity = cl(1 - (t - .35) * 3);
      e.querySelector('.t').style.opacity = cl((t - .45) * 3);
    });
    sec.classList.toggle('ordem', p > .62);
    sec.classList.toggle('fim', p > .72);
    sec.classList.toggle('mexeu', p > .02);
  }

  function desligar() {
    root.classList.remove('anima');
    sec.classList.remove('ordem', 'fim', 'mexeu');
    papeis.forEach(el => { el.removeAttribute('style'); el.querySelectorAll('.m,.t').forEach(c => c.removeAttribute('style')); });
  }

  let raf = 0;
  const pedir = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; desenhar(); }); };
  addEventListener('scroll', pedir, { passive: true });
  addEventListener('resize', pedir);
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', e => {
    if (e.matches) desligar();
  });
  desenhar();
}
