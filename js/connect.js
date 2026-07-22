/* =============================================
   CONNECT PAGE JS - DOLPHIN School
   ============================================= */

document.addEventListener('DOMContentLoaded', () => {
  initContactForm();
  initFaqAccordion();
});

function initContactForm() {
  const form = document.getElementById('contactForm');
  const successDiv = document.getElementById('formSuccess');
  const sendAnotherBtn = document.getElementById('sendAnother');

  if (!form) return;

  const validators = {
    fullName: {
      validate: (val) => val.trim().length >= 2,
      message: 'Please enter your full name (at least 2 characters).'
    },
    email: {
      validate: (val) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val.trim()),
      message: 'Please enter a valid email address.'
    },
    phone: {
      validate: (val) => !val.trim() || /^[\+]?[\d\s\-()]{7,15}$/.test(val.trim()),
      message: 'Please enter a valid phone number.'
    },
    subject: {
      validate: (val) => val.trim() !== '',
      message: 'Please select a subject.'
    },
    message: {
      validate: (val) => val.trim().length >= 10,
      message: 'Please enter a message (at least 10 characters).'
    }
  };

  Object.keys(validators).forEach((fieldName) => {
    const field = form.elements[fieldName];
    if (!field) return;

    const events = field.tagName === 'SELECT' ? ['change'] : ['input', 'focus'];
    events.forEach((evt) => field.addEventListener(evt, () => clearFieldError(field, fieldName)));
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    let isValid = true;

    Object.keys(validators).forEach((fieldName) => {
      const field = form.elements[fieldName];
      if (!field) return;

      const rule = validators[fieldName];
      if (!rule.validate(field.value)) {
        showFieldError(field, fieldName, rule.message);
        isValid = false;
      } else {
        clearFieldError(field, fieldName);
      }
    });

    if (!isValid) return;

    const submitBtn = form.querySelector('.contact-submit-btn');
    const originalContent = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="btn-text">Sending...</span>';

    try {
      const response = await fetch('/api/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: form.elements.fullName.value,
          email: form.elements.email.value,
          phone: form.elements.phone.value,
          subject: form.elements.subject.value,
          message: form.elements.message.value
        })
      });

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.error || 'Could not send message.');
      }

      form.hidden = true;
      successDiv.hidden = false;
      successDiv.style.animation = 'fadeInUp 0.5s var(--ease-out)';
    } catch (error) {
      alert(error.message || 'Backend is not running. Start it with npm start.');
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalContent;
    }
  });

  if (sendAnotherBtn) {
    sendAnotherBtn.addEventListener('click', () => {
      form.reset();
      form.hidden = false;
      successDiv.hidden = true;
      const submitBtn = form.querySelector('.contact-submit-btn');
      submitBtn.disabled = false;
      submitBtn.innerHTML = '<span class="btn-text">Send Message</span><span class="btn-icon" aria-hidden="true">-></span>';
    });
  }
}

function showFieldError(field, fieldName, message) {
  field.classList.add('error');
  const errorEl = document.getElementById(fieldName + 'Error');
  if (errorEl) {
    errorEl.textContent = message;
    errorEl.classList.add('visible');
  }
}

function clearFieldError(field, fieldName) {
  field.classList.remove('error');
  const errorEl = document.getElementById(fieldName + 'Error');
  if (errorEl) {
    errorEl.textContent = '';
    errorEl.classList.remove('visible');
  }
}

function initFaqAccordion() {
  const faqItems = document.querySelectorAll('.faq-item');

  faqItems.forEach((item) => {
    const question = item.querySelector('.faq-question');
    if (!question) return;

    question.addEventListener('click', () => {
      const isActive = item.classList.contains('active');

      faqItems.forEach((other) => {
        if (other !== item && other.classList.contains('active')) {
          other.classList.remove('active');
          const btn = other.querySelector('.faq-question');
          if (btn) btn.setAttribute('aria-expanded', 'false');
        }
      });

      item.classList.toggle('active', !isActive);
      question.setAttribute('aria-expanded', String(!isActive));
    });

    question.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        question.click();
      }
    });
  });
}
