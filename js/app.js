/* Vesti — ЛР6. Мобільне меню (aria-expanded, Escape) і відступ під закріпленою шапкою. */
(function () {
  const header = document.querySelector('[data-header]');
  const toggle = document.querySelector('[data-menu-toggle]');
  const nav = document.getElementById('site-navigation');
  if (!header || !toggle || !nav) return;

  const mq = window.matchMedia('(min-width: 768px)');

  function setOpen(open) {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Закрити меню' : 'Відкрити меню');
    nav.classList.toggle('hidden', !open);
  }

  function syncOffset() {
    document.documentElement.style.setProperty('--header-offset', header.offsetHeight + 8 + 'px');
  }

  toggle.addEventListener('click', () => {
    setOpen(toggle.getAttribute('aria-expanded') !== 'true');
    syncOffset();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      setOpen(false);
      toggle.focus();
    }
  });

  nav.addEventListener('click', (e) => {
    if (e.target.closest('a') && !mq.matches) setOpen(false);
  });

  mq.addEventListener('change', () => {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Відкрити меню');
    nav.classList.toggle('hidden', !mq.matches);
    syncOffset();
  });

  syncOffset();
  window.addEventListener('resize', syncOffset);
})();
