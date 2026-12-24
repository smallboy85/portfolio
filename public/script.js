(() => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('#site-navigation');
  const closeMenu = () => {
    if (!toggle || !nav) return;
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open navigation');
    nav.classList.remove('is-open');
  };

  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const isOpen = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!isOpen));
      toggle.setAttribute('aria-label', isOpen ? 'Open navigation' : 'Close navigation');
      nav.classList.toggle('is-open', !isOpen);
    });
    nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') closeMenu();
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 860) closeMenu();
    }, { passive: true });
  }

  const revealItems = [...document.querySelectorAll('.reveal')];
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduceMotion && 'IntersectionObserver' in window && revealItems.length) {
    document.documentElement.classList.add('has-motion');
    const observer = new IntersectionObserver((entries, currentObserver) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          currentObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -32px 0px' });
    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add('is-visible'));
  }

  const heroArt = document.querySelector('.hero-art');
  if (heroArt && !reduceMotion && window.matchMedia('(pointer: fine)').matches) {
    let frame = 0;
    heroArt.addEventListener('pointermove', (event) => {
      if (frame) cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const box = heroArt.getBoundingClientRect();
        const x = ((event.clientX - box.left) / box.width - 0.5) * 8;
        const y = ((event.clientY - box.top) / box.height - 0.5) * 8;
        heroArt.style.setProperty('--pointer-x', `${x.toFixed(1)}px`);
        heroArt.style.setProperty('--pointer-y', `${y.toFixed(1)}px`);
        heroArt.querySelector('.orbit-stage').style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0)`;
      });
    }, { passive: true });
    heroArt.addEventListener('pointerleave', () => {
      heroArt.querySelector('.orbit-stage').style.transform = '';
    }, { passive: true });
  }
})();
