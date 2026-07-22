/* ================================================================
   DOLPHIN School — HOME PAGE JAVASCRIPT (home.js)
   Counter Animation, Testimonial Carousel, Hero Parallax
   ================================================================ */

document.addEventListener('DOMContentLoaded', () => {

  /* ================================================================
     1. COUNTER ANIMATION
     Counts from 0 to data-target when the section enters the viewport
     ================================================================ */
  const counterItems = document.querySelectorAll('.counter-item__number');

  if (counterItems.length > 0) {
    let counterAnimated = false;

    function animateCounters() {
      if (counterAnimated) return;
      counterAnimated = true;

      counterItems.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'), 10);
        const suffix = counter.getAttribute('data-suffix') || '';
        const duration = 2200;
        const startTime = performance.now();

        function easeOutQuart(t) {
          return 1 - Math.pow(1 - t, 4);
        }

        function updateCounter(currentTime) {
          const elapsed = currentTime - startTime;
          const progress = Math.min(elapsed / duration, 1);
          const easedProgress = easeOutQuart(progress);
          const currentValue = Math.floor(easedProgress * target);

          counter.textContent = currentValue + suffix;

          if (progress < 1) {
            requestAnimationFrame(updateCounter);
          } else {
            counter.textContent = target + suffix;
          }
        }

        requestAnimationFrame(updateCounter);
      });
    }

    const counterObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          animateCounters();
          counterObserver.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.3,
      rootMargin: '0px 0px -50px 0px'
    });

    const impactSection = document.querySelector('.impact-section');
    if (impactSection) {
      counterObserver.observe(impactSection);
    }
  }

  /* ================================================================
     2. TESTIMONIAL CAROUSEL
     Auto-play, dot navigation, prev/next arrows, pause on hover
     ================================================================ */
  const carousel = document.querySelector('.testimonial-carousel');

  if (carousel) {
    const slidesContainer = carousel.querySelector('.testimonial-slides');
    const slides = carousel.querySelectorAll('.testimonial-slide');
    const dots = carousel.querySelectorAll('.testimonial-dot');
    const prevBtn = carousel.querySelector('.testimonial-arrow--prev');
    const nextBtn = carousel.querySelector('.testimonial-arrow--next');
    const totalSlides = slides.length;
    let currentSlide = 0;
    let autoplayInterval = null;
    const autoplayDelay = 5000;

    function goToSlide(index) {
      if (index < 0) index = totalSlides - 1;
      if (index >= totalSlides) index = 0;
      currentSlide = index;

      slidesContainer.style.transform = `translateX(-${currentSlide * 100}%)`;

      // Update dots
      dots.forEach((dot, i) => {
        dot.classList.toggle('active', i === currentSlide);
      });
    }

    function nextSlide() {
      goToSlide(currentSlide + 1);
    }

    function prevSlide() {
      goToSlide(currentSlide - 1);
    }

    // Autoplay
    function startAutoplay() {
      stopAutoplay();
      autoplayInterval = setInterval(nextSlide, autoplayDelay);
    }

    function stopAutoplay() {
      if (autoplayInterval) {
        clearInterval(autoplayInterval);
        autoplayInterval = null;
      }
    }

    // Event listeners
    if (nextBtn) {
      nextBtn.addEventListener('click', () => {
        nextSlide();
        startAutoplay(); // Reset timer after manual interaction
      });
    }

    if (prevBtn) {
      prevBtn.addEventListener('click', () => {
        prevSlide();
        startAutoplay();
      });
    }

    dots.forEach((dot, index) => {
      dot.addEventListener('click', () => {
        goToSlide(index);
        startAutoplay();
      });
    });

    // Pause on hover
    carousel.addEventListener('mouseenter', stopAutoplay);
    carousel.addEventListener('mouseleave', startAutoplay);

    // Touch / swipe support
    let touchStartX = 0;
    let touchEndX = 0;
    const minSwipeDistance = 50;

    carousel.addEventListener('touchstart', (e) => {
      touchStartX = e.changedTouches[0].screenX;
      stopAutoplay();
    }, { passive: true });

    carousel.addEventListener('touchend', (e) => {
      touchEndX = e.changedTouches[0].screenX;
      const distance = touchStartX - touchEndX;

      if (Math.abs(distance) >= minSwipeDistance) {
        if (distance > 0) {
          nextSlide();
        } else {
          prevSlide();
        }
      }
      startAutoplay();
    }, { passive: true });

    // Keyboard navigation when carousel is focused / in view
    document.addEventListener('keydown', (e) => {
      const rect = carousel.getBoundingClientRect();
      const inView = rect.top < window.innerHeight && rect.bottom > 0;

      if (inView) {
        if (e.key === 'ArrowRight') {
          nextSlide();
          startAutoplay();
        } else if (e.key === 'ArrowLeft') {
          prevSlide();
          startAutoplay();
        }
      }
    });

    // Initialize
    goToSlide(0);
    startAutoplay();
  }

  /* ================================================================
     3. HERO PARALLAX — Subtle mouse move effect on floating images
     ================================================================ */
  const hero = document.querySelector('.hero');
  const floatingImages = document.querySelectorAll('.hero__float-img');

  if (hero && floatingImages.length > 0) {
    const parallaxStrengths = [0.03, 0.02, 0.04, 0.025];

    function handleMouseMove(e) {
      const rect = hero.getBoundingClientRect();
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      const mouseX = e.clientX - rect.left - centerX;
      const mouseY = e.clientY - rect.top - centerY;

      floatingImages.forEach((img, index) => {
        const strength = parallaxStrengths[index] || 0.03;
        // Alternate direction for visual depth
        const direction = index % 2 === 0 ? 1 : -1;
        const translateX = mouseX * strength * direction;
        const translateY = mouseY * strength * direction;

        img.style.transition = 'transform 0.4s ease-out';
        img.style.transform = `translate(${translateX}px, ${translateY}px)`;
      });
    }

    function handleMouseLeave() {
      floatingImages.forEach(img => {
        img.style.transition = 'transform 0.8s ease-out';
        img.style.transform = 'translate(0, 0)';
      });
    }

    // Only enable parallax on non-touch devices with enough screen width
    if (window.matchMedia('(min-width: 769px) and (hover: hover)').matches) {
      hero.addEventListener('mousemove', handleMouseMove);
      hero.addEventListener('mouseleave', handleMouseLeave);
    }
  }

  console.log('🏠 DOLPHIN School — Home JS initialized');
});
