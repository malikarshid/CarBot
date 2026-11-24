/**
 * CarBot Registration Client
 * Connects signup form to CarBot session API
 * Owner: Arshid Ahmad Malik
 */

document.addEventListener('DOMContentLoaded', () => {
  const signupForm = document.getElementById("signup-form") || document.querySelector("form");
  if (!signupForm) return;

  signupForm.addEventListener("submit", async function(e) {
    if (e.defaultPrevented) return;
    e.preventDefault();

    const nameInput = document.getElementById("reg-name") || document.querySelector("input[name='name']");
    const emailInput = document.getElementById("reg-email") || document.querySelector("input[name='email']");
    const passwordInput = document.getElementById("reg-password") || document.querySelector("input[name='password']");
    const confirmInput = document.getElementById("reg-confirm") || document.querySelector("input[name='confirm_password']");

    const name = nameInput ? nameInput.value.trim() : '';
    const email = emailInput ? emailInput.value.trim() : '';
    const password = passwordInput ? passwordInput.value.trim() : '';
    const confirm = confirmInput ? confirmInput.value.trim() : '';

    if (password && confirm && password !== confirm) {
      alert("Passwords do not match.");
      return;
    }

    try {
      const response = await fetch('/api/auth/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, email, password, username: email.split('@')[0] })
      });
      const data = await response.json();

      if (data.ok) {
        window.location.href = '/my-cars';
      } else {
        alert("Registration failed: " + (data.error || "Please verify your details."));
      }
    } catch (error) {
      alert("Network error connecting to registration service.");
    }
  });
});
