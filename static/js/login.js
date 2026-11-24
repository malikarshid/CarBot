/**
 * CarBot Authentication Client
 * Connects login form to CarBot session API
 * Owner: Arshid Ahmad Malik
 */

document.addEventListener('DOMContentLoaded', () => {
  const loginForm = document.getElementById("loginForm");
  if (!loginForm) return;

  loginForm.addEventListener("submit", async function(e) {
    e.preventDefault();
    const email = document.getElementById("loginEmail") ? document.getElementById("loginEmail").value.trim() : '';
    const password = document.getElementById("loginPassword") ? document.getElementById("loginPassword").value.trim() : '';

    if (!email || !password) {
      alert("Please enter both email and password.");
      return;
    }

    try {
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      });
      const data = await response.json();

      if (data.ok) {
        window.location.href = '/my-cars';
      } else {
        alert("Login failed: " + (data.error || "Invalid credentials"));
      }
    } catch (error) {
      alert("Network error connecting to login service.");
    }
  });
});
