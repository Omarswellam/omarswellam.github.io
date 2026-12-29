// nav: border on scroll, mobile menu
const nav = document.querySelector('.nav');
const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 8);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();
const menuBtn = document.querySelector('.menu-btn');
const links = document.querySelector('.links');
if (menuBtn) {
  menuBtn.addEventListener('click', () => {
    const open = links.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open);
  });
  links.querySelectorAll('a').forEach(a => a.addEventListener('click', () => { links.classList.remove('open'); menuBtn.setAttribute('aria-expanded', false); }));
}

// before / after sliders
document.querySelectorAll('.compare').forEach(cmp => {
  const range = cmp.querySelector('input');
  const top = cmp.querySelector('.compare-top');
  for (const cls of ['bar', 'handle']) {
    const el = document.createElement('span');
    el.className = cls;
    if (cls === 'handle') el.textContent = '↔';
    cmp.appendChild(el);
  }
  const set = () => {
    cmp.style.setProperty('--pos', range.value + '%');
    top.style.clipPath = `inset(0 0 0 ${range.value}%)`;
  };
  range.addEventListener('input', set);
  set();
});

// 3D models: swap the picture for the viewer on click, so nothing heavy loads before that
document.querySelectorAll('.embed').forEach(em => {
  const box = em.querySelector('.embed-box');
  box.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = em.dataset.src; f.title = em.dataset.title; f.allowFullscreen = true;
    box.replaceChildren(f);
    em.classList.add('open');
  }, { once: true });
});

// lightbox for figures
const box = document.querySelector('.lightbox');
if (box) {
  const boxImg = box.querySelector('img');
  document.querySelectorAll('figure:not(.embed) img').forEach(img => img.addEventListener('click', () => {
    boxImg.src = img.src; boxImg.alt = img.alt; box.hidden = false;
  }));
  box.addEventListener('click', e => { if (e.target !== boxImg) box.hidden = true; });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') box.hidden = true; });
}
