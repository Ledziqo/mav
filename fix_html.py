import sys

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

if '</html>' in content:
    print('File is already complete.')
    sys.exit(0)

lines = content.split('\n')
last_line = lines[-1].strip()
if last_line.endswith('l-1.97 9.28'):
    content = '\n'.join(lines[:-1])

ending = """c-.145.658-.537.818-1.084.508l-3-2.21-1.446 1.394c-.14.18-.357.223-.548.223l.188-2.623 4.823-4.351c.192-.18-.045-.28-.297-.1l-5.965 3.759-2.564-.802c-.657-.208-.673-.657.14-.975l10.017-3.863c.548-.196 1.026.134.848.96z"/></svg>
      Message on Telegram
    </a>
  </div>

  <button class="back-to-top" id="backToTop" aria-label="Back to top" title="Back to top">&#8593;</button>

  <script>
    document.getElementById('year').textContent = new Date().getFullYear();

    const menuToggle = document.getElementById('menuToggle');
    const mobileNav = document.getElementById('mobileNav');
    let menuOpen = false;

    function closeMenu() {
      menuOpen = false;
      mobileNav.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    }

    menuToggle.addEventListener('click', () => {
      if (menuOpen) { closeMenu(); } else { menuOpen = true; mobileNav.classList.add('open'); menuToggle.setAttribute('aria-expanded', 'true'); }
    });

    mobileNav.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', closeMenu);
    });

    document.addEventListener('click', (e) => {
      if (menuOpen && !mobileNav.contains(e.target) && !menuToggle.contains(e.target)) closeMenu();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menuOpen) closeMenu();
    });

    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const stagger = el.dataset.stagger || '0';
          el.style.transitionDelay = (parseInt(stagger) * 0.1) + 's';
          el.classList.add('visible');
          revealObserver.unobserve(el);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

    document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

    const sections = document.querySelectorAll('section[id]');
    const navLinks = document.querySelectorAll('.nav-links a[href^="#"]');

    function updateActiveNav() {
      const scrollPos = window.scrollY + 100;
      sections.forEach(section => {
        const top = section.offsetTop;
        const bottom = top + section.offsetHeight;
        const id = section.getAttribute('id');
        if (scrollPos >= top && scrollPos < bottom) {
          navLinks.forEach(link => {
            link.classList.toggle('active', link.getAttribute('href') === '#' + id);
          });
        }
      });
    }

    window.addEventListener('scroll', updateActiveNav, { passive: true });
    updateActiveNav();

    const header = document.getElementById('mainHeader');
    window.addEventListener('scroll', () => {
      header.classList.toggle('scrolled', window.scrollY > 50);
    }, { passive: true });

    const backToTop = document.getElementById('backToTop');
    window.addEventListener('scroll', () => {
      backToTop.classList.toggle('visible', window.scrollY > 600);
    }, { passive: true });

    backToTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    document.addEventListener('mousemove', (e) => {
      document.body.style.setProperty('--mouse-x', e.clientX + 'px');
      document.body.style.setProperty('--mouse-y', e.clientY + 'px');
    });

    const statNumbers = document.querySelectorAll('.stat-number');
    const statsObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const target = parseInt(el.dataset.count);
          let current = 0;
          const increment = target / 40;
          const timer = setInterval(() => {
            current += increment;
            if (current >= target) { current = target; clearInterval(timer); }
            el.textContent = Math.floor(current) + (target === 100 ? '%' : target === 24 ? 'h' : '+');
          }, 30);
          statsObserver.unobserve(el);
        }
      });
    }, { threshold: 0.5 });

    statNumbers.forEach(el => statsObserver.observe(el));

    const form = document.getElementById('inquiryForm');
    const msg = document.getElementById('formMessage');

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      msg.textContent = '';
      msg.className = 'form-message';

      const name = form.name.value.trim();
      const email = form.email.value.trim();
      const details = form.details.value.trim();

      if (!name || !email || !details) {
        msg.textContent = 'Please fill in all required fields.';
        msg.classList.add('error');
        return;
      }

      const emailPattern = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
      if (!emailPattern.test(email)) {
        msg.textContent = 'Please enter a valid email address.';
        msg.classList.add('error');
        return;
      }

      msg.textContent = 'Thank you. We will be in touch within 24 hours.';
      msg.classList.add('success');
      form.reset();
    });
  </script>
</body>
</html>"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content + ending)

print('File completed successfully.')