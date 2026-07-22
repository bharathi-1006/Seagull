/* =============================================
   LOGIN PAGE JS - DOLPHIN School
   ============================================= */

document.addEventListener('DOMContentLoaded', () => {
  initPasswordToggle();
  initLoginForm();
});

function initPasswordToggle() {
  const toggleBtn = document.querySelector('.password-toggle');
  const passwordInput = document.getElementById('loginPassword');

  if (!toggleBtn || !passwordInput) return;

  const eyeOpen = toggleBtn.querySelector('.eye-open');
  const eyeClosed = toggleBtn.querySelector('.eye-closed');

  toggleBtn.addEventListener('click', () => {
    const isPassword = passwordInput.type === 'password';
    passwordInput.type = isPassword ? 'text' : 'password';

    if (eyeOpen && eyeClosed) {
      eyeOpen.style.display = isPassword ? 'none' : 'block';
      eyeClosed.style.display = isPassword ? 'block' : 'none';
    }

    toggleBtn.setAttribute('aria-label', isPassword ? 'Hide password' : 'Show password');
    passwordInput.focus();
  });
}

function initLoginForm() {
  const form = document.getElementById('loginForm');
  if (!form) return;

  const usernameInput = document.getElementById('loginEmail');
  const passwordInput = document.getElementById('loginPassword');

  [usernameInput, passwordInput].forEach((input) => {
    if (!input) return;
    input.addEventListener('input', () => clearError(input));
    input.addEventListener('focus', () => clearError(input));
  });

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    let isValid = true;

    if (!usernameInput.value.trim()) {
      showError(usernameInput, 'loginEmailError', 'Please enter the admin username.');
      isValid = false;
    }

    if (!passwordInput.value) {
      showError(passwordInput, 'loginPasswordError', 'Please enter the admin password.');
      isValid = false;
    }

    if (!isValid) return;

    const submitBtn = form.querySelector('.login-submit-btn');
    const originalContent = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="btn-text">Authenticating...</span>';
    submitBtn.style.opacity = '0.7';

    try {
      const response = await fetch('/api/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: usernameInput.value.trim(),
          password: passwordInput.value
        })
      });

      const data = await response.json();
      if (!response.ok) {
        showError(passwordInput, 'loginPasswordError', data.error || 'Invalid username or password.');
        submitBtn.disabled = false;
        submitBtn.innerHTML = originalContent;
        submitBtn.style.opacity = '';
        return;
      }

      localStorage.setItem('dolphin_admin_token', data.token);
      submitBtn.innerHTML = '<span class="btn-text">Welcome Admin</span>';
      submitBtn.style.background = 'linear-gradient(135deg, #22c55e, #16a34a)';

      setTimeout(() => {
        window.location.href = 'admin-dashboard.html';
      }, 600);
    } catch {
      showError(passwordInput, 'loginPasswordError', 'Backend is not running. Start it with npm start.');
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalContent;
      submitBtn.style.opacity = '';
    }
  });
}

function showError(input, errorId, message) {
  input.classList.add('error');
  const errorEl = document.getElementById(errorId);
  if (errorEl) {
    errorEl.textContent = message;
    errorEl.classList.add('visible');
  }
}

function clearError(input) {
  input.classList.remove('error');
  const formGroup = input.closest('.form-group');
  if (!formGroup) return;

  const errorEl = formGroup.querySelector('.form-error');
  if (errorEl) {
    errorEl.textContent = '';
    errorEl.classList.remove('visible');
  }
}
