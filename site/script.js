'use strict';
const $ = (q) => document.querySelector(q), all = (q) => [...document.querySelectorAll(q)];
const lang = document.documentElement.lang, night = document.documentElement.dataset;

// The visitor's own time and date, like a widget would show them
const time = $('.time time'), date = $('.date');
function tick() {
  const now = new Date();
  const twelve = new Intl.DateTimeFormat([], { hour: 'numeric' }).resolvedOptions().hour12;
  const h = now.getHours();
  time.textContent = `${twelve ? h % 12 || 12 : h}:${String(now.getMinutes()).padStart(2, '0')}`;
  time.dateTime = now.toTimeString().slice(0, 5);
  date.textContent = new Intl.DateTimeFormat(lang === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB', { weekday: 'long', day: 'numeric', month: 'long' }).format(now).replace('،', '');
  setTimeout(tick, 60050 - (now % 60000));
}
tick();

// Tonight's moon: the same sum as in the app
const moon = $('.moon'), pic = new Image();
pic.onload = () => {
  const g = moon.getContext('2d'), r = 178, days = (Date.now() / 864e5 - 10962.7597) / 29.530588, p = days - Math.floor(days);
  const lit = new Path2D(), side = p < .5 ? 1 : -1, k = Math.cos(2 * Math.PI * p) * r;
  g.translate(180, 180);
  g.globalAlpha = .13; g.drawImage(pic, -r, -r, 2 * r, 2 * r); g.globalAlpha = 1;
  lit.arc(0, 0, r, -Math.PI / 2, Math.PI / 2, side < 0);
  lit.ellipse(0, 0, Math.abs(k), r, 0, Math.PI / 2, -Math.PI / 2, (k > 0) === (side > 0));
  g.clip(lit); g.drawImage(pic, -r, -r, 2 * r, 2 * r);
};
pic.src = moon.dataset.src || document.querySelector('link[rel=icon]').href.replace('icon.png', 'moon.webp');

// The colour of the night, kept for the next visit where the browser allows it
const panes = all('.panes button');
function choose(i, keep) {
  night.night = i;
  panes.forEach((b, k) => { b.setAttribute('aria-checked', k === i); b.tabIndex = k === i ? 0 : -1; });
  if (keep) try { localStorage.night = i; } catch { /* private window */ }
}
let first = 0;
try { first = Math.min(3, Math.max(0, Number(localStorage.night) || 0)); } catch { /* private window */ }
choose(first);
panes.forEach((b, i) => {
  b.addEventListener('click', () => choose(i, true));
  b.addEventListener('keydown', (e) => {
    const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
    if (!step) return;
    e.preventDefault();
    const n = (i + (document.dir === 'rtl' && e.key.startsWith('ArrowL') || document.dir === 'rtl' && e.key.startsWith('ArrowR') ? -step : step) + 4) % 4;
    choose(n, true); panes[n].focus();
  });
});

// The gallery: by room, and one at a time
const rooms = all('.rooms button'), frames = all('.frames li'), box = $('dialog');
rooms.forEach((b) => b.addEventListener('click', () => {
  rooms.forEach((o) => o.setAttribute('aria-pressed', o === b));
  frames.forEach((f) => { f.hidden = b.value !== '' && f.dataset.room !== b.value; });
}));
frames.forEach((f) => f.firstElementChild.addEventListener('click', () => {
  const img = f.querySelector('img');
  box.querySelector('img').src = img.src; box.querySelector('img').alt = img.alt;
  box.querySelector('h3').textContent = img.alt; box.querySelector('p').textContent = f.dataset.says;
  box.showModal();
}));
box.addEventListener('click', (e) => { if (e.target === box) box.close(); });
