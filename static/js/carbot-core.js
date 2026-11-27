/**
 * CarBot Core Client-Side Engine
 * Handles Appearance Modes (Dark, Light, Warm Eye-Protection), Auth Sessions,
 * Shopping Cart Drawer, Floating Chatbot Widget, and UI Notifications.
 * Owner: Arshid Ahmad Malik
 */

(function() {
  'use strict';

  // ==========================================
  // 1. Appearance / Theme Engine
  // ==========================================
  const THEME_KEY = 'carbot-theme-preference';

  function applyTheme(theme) {
    const root = document.documentElement;
    if (theme === 'auto') {
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      root.setAttribute('data-theme', prefersDark ? 'dark' : 'light');
    } else {
      root.setAttribute('data-theme', theme);
    }

    // Sync any select elements on the page
    const selectors = document.querySelectorAll('.cb-theme-select');
    selectors.forEach(sel => {
      sel.value = theme;
    });
  }

  function initTheme() {
    const savedTheme = localStorage.getItem(THEME_KEY) || 'dark';
    applyTheme(savedTheme);

    // Watch OS color scheme changes if set to auto
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
      if (localStorage.getItem(THEME_KEY) === 'auto') {
        applyTheme('auto');
      }
    });

    // Attach listeners to theme selectors
    document.addEventListener('change', (e) => {
      if (e.target && e.target.classList.contains('cb-theme-select')) {
        const chosen = e.target.value;
        localStorage.setItem(THEME_KEY, chosen);
        applyTheme(chosen);
        showToast(`Appearance changed to ${chosen.toUpperCase()} mode`, 'info');
      }
    });
  }

  // ==========================================
  // 2. Authentication State Management
  // ==========================================
  let currentUser = null;

  async function checkAuthState() {
    try {
      const res = await fetch('/api/auth/me');
      const data = await res.json();
      const authContainer = document.getElementById('cb-nav-auth-slot');
      if (!authContainer) return;

      if (data.authenticated && data.user) {
        currentUser = data.user;
        authContainer.innerHTML = `
          <div class="cb-user-pill" title="Logged in as ${currentUser.full_name}">
            <div class="cb-user-avatar">${(currentUser.full_name || 'U')[0].toUpperCase()}</div>
            <span>${currentUser.full_name.split(' ')[0]}</span>
            <button onclick="window.CarBot.logout()" class="cb-btn cb-btn-sm cb-btn-secondary" style="padding: 2px 6px; font-size: 0.75rem; margin-left: 4px;">Logout</button>
          </div>
        `;
      } else {
        currentUser = null;
        authContainer.innerHTML = `
          <a href="/login" class="cb-btn cb-btn-sm cb-btn-secondary">Login</a>
          <a href="/signup" class="cb-btn cb-btn-sm cb-btn-primary">Register</a>
        `;
      }
    } catch (e) {
      console.warn("Auth check error:", e);
    }
  }

  async function logout() {
    try {
      await fetch('/api/auth/logout', { method: 'POST' });
      showToast("Signed out successfully.", "info");
      setTimeout(() => {
        window.location.href = '/';
      }, 500);
    } catch (e) {
      console.error("Logout failed:", e);
    }
  }

  // ==========================================
  // 3. Shopping Cart Drawer Engine
  // ==========================================
  const CART_KEY = 'carbot-shopping-cart';

  function getCart() {
    try {
      return JSON.parse(localStorage.getItem(CART_KEY)) || [];
    } catch (e) {
      return [];
    }
  }

  function saveCart(cart) {
    localStorage.setItem(CART_KEY, JSON.stringify(cart));
    updateCartUI();
  }

  function addToCart(product) {
    const cart = getCart();
    const existing = cart.find(item => item.id === product.id);
    if (existing) {
      existing.quantity += 1;
    } else {
      cart.push({
        id: product.id,
        name: product.name,
        price: product.price,
        image: product.image,
        quantity: 1
      });
    }
    saveCart(cart);
    showToast(`Added "${product.name}" to cart!`, 'success');
    openCart();
  }

  function removeFromCart(productId) {
    let cart = getCart();
    cart = cart.filter(item => item.id !== productId);
    saveCart(cart);
  }

  function updateQuantity(productId, delta) {
    const cart = getCart();
    const item = cart.find(i => i.id === productId);
    if (item) {
      item.quantity += delta;
      if (item.quantity <= 0) {
        removeFromCart(productId);
        return;
      }
      saveCart(cart);
    }
  }

  function updateCartUI() {
    const cart = getCart();
    const totalItems = cart.reduce((acc, item) => acc + item.quantity, 0);

    // Update count badges
    const badges = document.querySelectorAll('.cb-cart-count');
    badges.forEach(b => {
      b.textContent = totalItems;
      b.style.display = totalItems > 0 ? 'inline-flex' : 'none';
    });

    // Render drawer content if open
    const cartBody = document.getElementById('cb-cart-items-container');
    const subtotalEl = document.getElementById('cb-cart-subtotal');
    const totalEl = document.getElementById('cb-cart-total');

    if (!cartBody) return;

    if (cart.length === 0) {
      cartBody.innerHTML = `
        <div style="text-align: center; padding: 3rem 1rem; color: var(--text-secondary);">
          <div style="font-size: 3rem; margin-bottom: 1rem; opacity: 0.5;">🛒</div>
          <h4>Your cart is empty</h4>
          <p style="font-size: 0.85rem; margin-top: 0.5rem;">Explore our high-performance spare parts catalog to add items.</p>
        </div>
      `;
      if (subtotalEl) subtotalEl.textContent = '$0.00';
      if (totalEl) totalEl.textContent = '$0.00';
      return;
    }

    let subtotal = 0;
    cartBody.innerHTML = cart.map(item => {
      const itemTotal = item.price * item.quantity;
      subtotal += itemTotal;
      return `
        <div class="cb-cart-item">
          <img src="${item.image}" alt="${item.name}">
          <div style="flex: 1;">
            <div style="font-weight: 600; font-size: 0.9rem; color: var(--text-primary); line-height: 1.3;">${item.name}</div>
            <div style="color: var(--accent-cyan); font-weight: 700; font-size: 0.95rem; margin-top: 0.25rem;">$${item.price.toFixed(2)}</div>
            <div style="display: flex; align-items: center; gap: 0.5rem; margin-top: 0.5rem;">
              <button onclick="window.CarBot.updateQuantity('${item.id}', -1)" class="cb-btn cb-btn-sm cb-btn-secondary" style="padding: 2px 8px;">-</button>
              <span style="font-weight: 600; font-size: 0.88rem;">${item.quantity}</span>
              <button onclick="window.CarBot.updateQuantity('${item.id}', 1)" class="cb-btn cb-btn-sm cb-btn-secondary" style="padding: 2px 8px;">+</button>
              <button onclick="window.CarBot.removeFromCart('${item.id}')" style="background: none; border: none; color: #ef4444; cursor: pointer; font-size: 0.8rem; margin-left: auto;">Remove</button>
            </div>
          </div>
        </div>
      `;
    }).join('');

    const tax = subtotal * 0.08;
    const total = subtotal + tax;

    if (subtotalEl) subtotalEl.textContent = `$${subtotal.toFixed(2)}`;
    if (totalEl) totalEl.textContent = `$${total.toFixed(2)}`;
  }

  function toggleCart() {
    const drawer = document.getElementById('cb-cart-drawer');
    const overlay = document.getElementById('cb-cart-overlay');
    if (!drawer) return;
    const isOpen = drawer.classList.contains('open');
    if (isOpen) {
      drawer.classList.remove('open');
      if (overlay) overlay.classList.remove('open');
    } else {
      drawer.classList.add('open');
      if (overlay) overlay.classList.add('open');
      updateCartUI();
    }
  }

  function openCart() {
    const drawer = document.getElementById('cb-cart-drawer');
    const overlay = document.getElementById('cb-cart-overlay');
    if (drawer) drawer.classList.add('open');
    if (overlay) overlay.classList.add('open');
    updateCartUI();
  }

  async function checkout() {
    const cart = getCart();
    if (cart.length === 0) {
      showToast("Your cart is empty.", "warning");
      return;
    }

    try {
      const subtotal = cart.reduce((acc, i) => acc + (i.price * i.quantity), 0);
      const tax = subtotal * 0.08;
      const totalAmount = subtotal + tax;

      const res = await fetch('/api/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          items: cart,
          total_amount: totalAmount,
          shipping_name: currentUser ? currentUser.full_name : "Valued Customer",
          shipping_address: "Automotive Priority Express Delivery"
        })
      });

      const data = await res.json();
      if (data.ok) {
        localStorage.removeItem(CART_KEY);
        updateCartUI();
        toggleCart();
        showModal(
          "Order Confirmed! 🎉",
          `<div style="text-align: center; padding: 1rem 0;">
             <div style="font-size: 3rem; margin-bottom: 1rem;">🏁</div>
             <p style="font-size: 1.1rem; font-weight: 600; color: var(--accent-cyan); margin-bottom: 0.5rem;">Order #${data.order.order_number}</p>
             <p style="color: var(--text-secondary); margin-bottom: 1.25rem;">Your order has been recorded into the CarBot database. Dispatching to standard express service.</p>
             <p style="font-size: 0.85rem; color: var(--text-muted);">(Simulated test checkout mode — no real payment card was charged.)</p>
           </div>`
        );
      } else {
        showToast(data.error || "Order placement failed.", "danger");
      }
    } catch (e) {
      showToast("Network error during checkout.", "danger");
    }
  }

  // ==========================================
  // 4. Unified Floating Chatbot Engine
  // ==========================================

  function toggleChat() {
    const chatbox = document.getElementById('cb-chatbox');
    if (!chatbox) return;
    chatbox.classList.toggle('open');
    if (chatbox.classList.contains('open')) {
      const input = document.getElementById('cb-chat-input');
      if (input) input.focus();
    }
  }

  async function sendChatMessage(presetText = null) {
    const input = document.getElementById('cb-chat-input');
    const msgContainer = document.getElementById('cb-chat-messages');
    if (!msgContainer) return;

    const userText = presetText || (input ? input.value.trim() : '');
    if (!userText) return;

    if (input && !presetText) input.value = '';

    // Append User Message
    const userBubble = document.createElement('div');
    userBubble.className = 'cb-chat-bubble user';
    userBubble.textContent = userText;
    msgContainer.appendChild(userBubble);
    msgContainer.scrollTop = msgContainer.scrollHeight;

    // Append Typing Indicator
    const botTyping = document.createElement('div');
    botTyping.className = 'cb-chat-bubble bot';
    botTyping.innerHTML = '<em>CarBot analyzing telemetry...</em>';
    msgContainer.appendChild(botTyping);
    msgContainer.scrollTop = msgContainer.scrollHeight;

    try {
      const res = await fetch('/api/chatbot', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userText })
      });
      const data = await res.json();
      
      botTyping.innerHTML = formatMarkdown(data.reply || "Diagnostic analysis complete.");
    } catch (e) {
      botTyping.innerHTML = "I had trouble reaching the diagnostic server. Please try again.";
    }
    msgContainer.scrollTop = msgContainer.scrollHeight;
  }

  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  function formatMarkdown(text) {
    if (!text) return '';
    // Escape HTML first to prevent XSS injection
    const clean = escapeHtml(text);
    return clean
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/\n\n/g, '<br><br>')
      .replace(/\n/g, '<br>')
      .replace(/•\s/g, '&bull; ');
  }

  // ==========================================
  // 5. Toast Notifications & Modals
  // ==========================================

  function showToast(message, type = 'info') {
    let container = document.getElementById('cb-toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'cb-toast-container';
      container.style.cssText = `
        position: fixed;
        top: 1.5rem;
        right: 1.5rem;
        z-index: 9999;
        display: flex;
        flex-direction: column;
        gap: 0.65rem;
        pointer-events: none;
      `;
      document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    const borderColor = type === 'success' ? 'var(--status-good)' :
                        type === 'warning' ? 'var(--status-warning)' :
                        type === 'danger' ? 'var(--status-danger)' : 'var(--accent-cyan)';

    toast.style.cssText = `
      background: var(--bg-surface);
      border: 1px solid ${borderColor};
      color: var(--text-primary);
      padding: 0.75rem 1.25rem;
      border-radius: 8px;
      font-size: 0.88rem;
      font-weight: 500;
      box-shadow: 0 8px 24px rgba(0,0,0,0.5);
      backdrop-filter: blur(8px);
      pointer-events: auto;
      transform: translateX(100%);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    `;
    toast.textContent = message;
    container.appendChild(toast);

    requestAnimationFrame(() => {
      toast.style.transform = 'translateX(0)';
      toast.style.opacity = '1';
    });

    setTimeout(() => {
      toast.style.transform = 'translateX(120%)';
      toast.style.opacity = '0';
      setTimeout(() => toast.remove(), 300);
    }, 3500);
  }

  function showModal(title, contentHtml) {
    let overlay = document.getElementById('cb-global-modal-overlay');
    if (!overlay) {
      overlay = document.createElement('div');
      overlay.id = 'cb-global-modal-overlay';
      overlay.className = 'cb-modal-overlay';
      overlay.innerHTML = `
        <div class="cb-modal">
          <div class="cb-card-header">
            <h3 class="cb-card-title" id="cb-global-modal-title"></h3>
            <button onclick="window.CarBot.closeModal()" style="background:none; border:none; color:var(--text-secondary); font-size:1.5rem; cursor:pointer;">&times;</button>
          </div>
          <div id="cb-global-modal-body" style="margin-top: 1rem;"></div>
          <div style="margin-top: 1.5rem; text-align: right;">
            <button onclick="window.CarBot.closeModal()" class="cb-btn cb-btn-secondary">Close</button>
          </div>
        </div>
      `;
      document.body.appendChild(overlay);
    }

    document.getElementById('cb-global-modal-title').textContent = title;
    document.getElementById('cb-global-modal-body').innerHTML = contentHtml;
    overlay.classList.add('open');
  }

  function closeModal() {
    const overlay = document.getElementById('cb-global-modal-overlay');
    if (overlay) overlay.classList.remove('open');
  }

  // ==========================================
  // 6. Navigation Mobile Drawer
  // ==========================================

  function toggleMobileNav() {
    const menu = document.getElementById('cb-nav-menu');
    if (menu) menu.classList.toggle('open');
  }

  // ==========================================
  // 7. Connect With Owner Form Engine
  // ==========================================
  async function submitOwnerContact(event) {
    if (event) event.preventDefault();
    const form = document.getElementById('cb-owner-contact-form');
    if (!form) return;

    const btn = document.getElementById('cb-contact-submit-btn');
    const statusBox = document.getElementById('cb-contact-status-box');

    const name = (document.getElementById('cb-contact-name')?.value || '').trim();
    const email = (document.getElementById('cb-contact-email')?.value || '').trim();
    const mobile = (document.getElementById('cb-contact-mobile')?.value || '').trim();
    const subject = (document.getElementById('cb-contact-subject')?.value || '').trim();
    const reason = (document.getElementById('cb-contact-reason')?.value || '').trim();
    const message = (document.getElementById('cb-contact-message')?.value || '').trim();
    const honeypot = (document.getElementById('cb-contact-hp')?.value || '').trim();

    if (!name || !email || !mobile || !subject || !reason || !message) {
      showToast("Please complete all required fields.", "warning");
      if (statusBox) {
        statusBox.style.display = 'block';
        statusBox.style.color = '#ef4444';
        statusBox.textContent = "Please fill in all required fields.";
      }
      return;
    }

    if (btn) {
      btn.disabled = true;
      btn.innerHTML = `<span class="cb-spinner" style="display:inline-block; width:14px; height:14px; border:2px solid #080c14; border-top-color:transparent; border-radius:50%; animation:cb-spin 0.6s linear infinite; margin-right:6px; vertical-align:middle;"></span> Transmitting to Owner...`;
    }

    try {
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name, email, mobile, subject, reason, message, website_hp: honeypot
        })
      });

      const data = await res.json();

      if (res.ok && data.ok) {
        // Strictly require verified SMTP delivery acceptance before displaying direct forwarding confirmation
        if (data.email_delivered === true) {
          // Situation A: Inquiry saved and owner email notification accepted by SMTP
          showToast(data.message || "Inquiry saved & email notification dispatched to owner!", "success");
          if (statusBox) {
            statusBox.style.display = 'block';
            statusBox.style.color = '#10b981';
            statusBox.style.background = 'rgba(16, 185, 129, 0.08)';
            statusBox.style.border = '1px solid rgba(16, 185, 129, 0.3)';
            statusBox.style.borderRadius = '8px';
            statusBox.style.padding = '12px 16px';
            statusBox.innerHTML = `<strong>✓ Message Received:</strong> Thank you, <em>${escapeHtml(name)}</em>. Your inquiry (#${escapeHtml(String(data.inquiry_id || ''))}) has been forwarded directly to Arshid Ahmad Malik.`;
          }
        } else {
          // Situation B: Inquiry saved but owner email notification failed or is pending
          showToast(data.message || "Inquiry saved to database. Email notification could not be sent.", "warning");
          if (statusBox) {
            statusBox.style.display = 'block';
            statusBox.style.color = '#f59e0b';
            statusBox.style.background = 'rgba(245, 158, 11, 0.08)';
            statusBox.style.border = '1px solid rgba(245, 158, 11, 0.3)';
            statusBox.style.borderRadius = '8px';
            statusBox.style.padding = '12px 16px';
            statusBox.innerHTML = `<strong>✓ Inquiry Saved:</strong> Thank you, <em>${escapeHtml(name)}</em>. Your inquiry (#${escapeHtml(String(data.inquiry_id || ''))}) has been safely saved in the platform database, but the email notification could not be sent. Arshid Ahmad Malik will review your message directly from the platform.`;
          }
        }
        form.reset();
      } else {
        // Situation C: Inquiry was not saved
        const errMsg = data.error || "Unable to submit inquiry. Please review your input and try again.";
        showToast(errMsg, "danger");
        if (statusBox) {
          statusBox.style.display = 'block';
          statusBox.style.color = '#ef4444';
          statusBox.style.background = 'rgba(239, 68, 68, 0.08)';
          statusBox.style.border = '1px solid rgba(239, 68, 68, 0.3)';
          statusBox.style.borderRadius = '8px';
          statusBox.style.padding = '12px 16px';
          statusBox.innerHTML = `<strong>✕ Submission Failed:</strong> ${escapeHtml(errMsg)}`;
        }
      }
    } catch (err) {
      console.error("Contact form error:", err);
      showToast("Network error transmitting message. Please try again.", "danger");
      if (statusBox) {
        statusBox.style.display = 'block';
        statusBox.style.color = '#ef4444';
        statusBox.textContent = "Network error transmitting message. Please try again.";
      }
    } finally {
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = `<span>⚡</span> Send Message to Owner`;
      }
    }
  }

  // ==========================================
  // 8. Animated Counter & Scroll Reveal Engine
  // ==========================================
  function initCounters() {
    const counters = document.querySelectorAll('.cb-counter[data-target]');
    if (!counters.length) return;

    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const target = parseFloat(el.getAttribute('data-target')) || 0;
          const suffix = el.getAttribute('data-suffix') || '';
          const decimals = target % 1 !== 0 ? 1 : 0;
          const duration = 1400;
          const startTime = performance.now();

          function updateCount(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            // Ease out cubic
            const ease = 1 - Math.pow(1 - progress, 3);
            const current = (target * ease).toFixed(decimals);
            el.textContent = current + suffix;

            if (progress < 1) {
              requestAnimationFrame(updateCount);
            } else {
              el.textContent = target.toFixed(decimals) + suffix;
            }
          }

          requestAnimationFrame(updateCount);
          obs.unobserve(el);
        }
      });
    }, { threshold: 0.2 });

    counters.forEach(c => observer.observe(c));
  }

  // Expose to window.CarBot
  window.CarBot = {
    applyTheme,
    logout,
    addToCart,
    removeFromCart,
    updateQuantity,
    toggleCart,
    openCart,
    checkout,
    toggleChat,
    sendChatMessage,
    showToast,
    showModal,
    closeModal,
    toggleMobileNav,
    submitOwnerContact,
    escapeHtml,
    initCounters
  };

  // Initialize on load
  document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    checkAuthState();
    updateCartUI();
    initCounters();

    // Chat enter listener
    const chatInput = document.getElementById('cb-chat-input');
    if (chatInput) {
      chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendChatMessage();
      });
    }

    // Keyboard ESC to close modals/drawers
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        closeModal();
        const drawer = document.getElementById('cb-cart-drawer');
        if (drawer && drawer.classList.contains('open')) {
          toggleCart();
        }
        const chatbox = document.getElementById('cb-chatbox');
        if (chatbox && chatbox.classList.contains('open')) {
          toggleChat();
        }
      }
    });
  });

})();
