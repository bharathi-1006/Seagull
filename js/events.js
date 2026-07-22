/* ================================================================
   DOLPHIN School - EVENTS PAGE JAVASCRIPT
   ================================================================ */

document.addEventListener('DOMContentLoaded', async () => {
  const eventsGrid = document.querySelector('.events-grid');
  if (!eventsGrid) return;

  try {
    const response = await fetch('/api/events');
    if (!response.ok) throw new Error('Could not load events.');
    const eventsData = await response.json();

    if (eventsData.length === 0) {
      eventsGrid.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: var(--text-secondary);">No upcoming events at the moment. Please check back later!</div>';
      return;
    }

    eventsGrid.innerHTML = eventsData.map((item) => `
      <article class="premium-card event-card reveal">
        <div class="event-card__image-wrap">
          <img src="${escapeHtml(item.image)}" alt="${escapeHtml(item.title)}" class="event-card__image" loading="lazy" onerror="this.src='images/placeholder.webp'">
        </div>
        <div class="event-card__content">
          <div class="event-card__date-badge">
            <i class="ph-bold ph-calendar-blank"></i> ${escapeHtml(item.date)}
          </div>
          <h3 class="event-card__title">${escapeHtml(item.title)}</h3>
          <div class="event-card__location">
            <i class="ph-fill ph-map-pin"></i> ${escapeHtml(item.location)}
          </div>
          <p class="event-card__desc">${escapeHtml(item.description)}</p>
          <div class="event-card__footer">
            <a href="connect.html" class="btn btn-text">Learn More <i class="ph-bold ph-arrow-right"></i></a>
          </div>
        </div>
      </article>
    `).join('');

    setTimeout(() => {
      document.querySelectorAll('.events-grid .reveal').forEach((element, index) => {
        setTimeout(() => element.classList.add('revealed'), index * 100);
      });
    }, 100);
  } catch {
    eventsGrid.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: var(--text-secondary);">Start the backend with npm start to load events.</div>';
  }
});

function escapeHtml(value) {
  return String(value || '').replace(/[&<>"']/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;'
  }[char]));
}
