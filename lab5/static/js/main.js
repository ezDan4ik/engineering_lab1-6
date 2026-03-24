// ── PARTICLES ──
(function createParticles() {
  const container = document.getElementById('particles');
  if (!container) return;
  const count = 30;
  for (let i = 0; i < count; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    p.style.left = Math.random() * 100 + '%';
    p.style.animationDuration = (8 + Math.random() * 20) + 's';
    p.style.animationDelay = (Math.random() * 15) + 's';
    p.style.width = p.style.height = (Math.random() < 0.5 ? 1 : 2) + 'px';
    p.style.opacity = '0';
    container.appendChild(p);
  }
})();

// ── NAV TOGGLE ──
const navToggle = document.getElementById('navToggle');
const navLinks  = document.getElementById('navLinks');
if (navToggle && navLinks) {
  navToggle.addEventListener('click', () => {
    navLinks.classList.toggle('open');
  });
  document.addEventListener('click', (e) => {
    if (!navToggle.contains(e.target) && !navLinks.contains(e.target)) {
      navLinks.classList.remove('open');
    }
  });
}

// ── FLASH CLOSE ──
document.querySelectorAll('.flash-close').forEach(btn => {
  btn.addEventListener('click', () => {
    btn.closest('.flash').style.opacity = '0';
    btn.closest('.flash').style.transform = 'translateX(120%)';
    setTimeout(() => btn.closest('.flash').remove(), 300);
  });
});
// Auto-dismiss flash after 4s
document.querySelectorAll('.flash').forEach((flash, i) => {
  setTimeout(() => {
    if (flash.isConnected) {
      flash.style.transition = '0.4s ease';
      flash.style.opacity = '0';
      flash.style.transform = 'translateX(120%)';
      setTimeout(() => flash.remove(), 400);
    }
  }, 4000 + i * 200);
});

// ── STAGGERED REVEAL ──
const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      entry.target.style.animationDelay = (i * 0.08) + 's';
      entry.target.classList.add('revealed');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.album-card, .member-card, .tl-item, .about-block').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});

// Force re-observe revealed elements style
const style = document.createElement('style');
style.textContent = '.revealed { opacity: 1 !important; transform: translateY(0) !important; }';
document.head.appendChild(style);
