/* shared by the three concepts: language, countdown, tiny helpers (no dependencies) */
export const root = document.documentElement;
export const END = Date.parse('2026-12-18T18:00:00+01:00');
export const T = {
  hu: { en: 'en', go: 'játssz az instagramon', rules: 'játékszabályzat', unit: ['nap', 'óra', 'perc', 'mp'] },
  en: { en: 'hu', go: 'enter on instagram', rules: 'giveaway rules', unit: ['days', 'hours', 'min', 'sec'] }
};
export function lang(initial) {
  const set = l => { root.lang = l; document.querySelectorAll('[data-hu]').forEach(el => { el.textContent = el.dataset[l] ?? el.dataset.hu; });
    const b = document.getElementById('lang'); if (b) b.textContent = T[l].en; document.dispatchEvent(new CustomEvent('lang', { detail: l })); };
  const b = document.getElementById('lang');
  b?.addEventListener('click', () => { const next = root.lang === 'en' ? 'hu' : 'en'; history.replaceState(null, '', '#' + next);
    if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.startViewTransition(() => set(next)); else set(next); });
  set(location.hash === '#en' ? 'en' : (initial || 'hu'));
}
export function countdown(cb) {
  const tick = () => { let s = Math.max(0, Math.floor((END - Date.now()) / 1000));
    const d = Math.floor(s / 86400); s -= d * 86400; const h = Math.floor(s / 3600); s -= h * 3600; const m = Math.floor(s / 60); s -= m * 60;
    cb({ d, h, m, s }); };
  tick(); setInterval(tick, 1000);
}
export const pad = n => String(n).padStart(2, '0');
