/* ================================================================
   ADMIN DASHBOARD JAVASCRIPT
   ================================================================ */

const token = localStorage.getItem('dolphin_admin_token');
let galleryData = [];
let eventsData = [];
let messagesData = [];
let editingPhotoUrl = '';
let editingEventUrl = '';

document.addEventListener('DOMContentLoaded', async () => {
  if (!token) {
    window.location.href = 'login.html';
    return;
  }

  initNavigation();
  initModals();
  initLogout();
  await loadData();
});

function authHeaders(extra = {}) {
  return {
    ...extra,
    Authorization: `Bearer ${token}`
  };
}

async function apiRequest(url, options = {}) {
  const response = await fetch(url, options);
  const contentType = response.headers.get('content-type') || '';
  const data = contentType.includes('application/json') ? await response.json() : null;

  if (response.status === 401) {
    localStorage.removeItem('dolphin_admin_token');
    window.location.href = 'login.html';
    throw new Error('Please log in again.');
  }

  if (!response.ok) {
    throw new Error(data?.error || 'Request failed.');
  }

  return data;
}

async function loadData() {
  try {
    [galleryData, eventsData, messagesData] = await Promise.all([
      apiRequest('/api/gallery', { headers: authHeaders() }),
      apiRequest('/api/events', { headers: authHeaders() }),
      apiRequest('/api/messages', { headers: authHeaders() })
    ]);

    renderGalleryTable();
    renderEventsTable();
    renderMessagesTable();
    updateStats();
  } catch (error) {
    alert(error.message || 'Could not load admin data.');
  }
}

function updateStats() {
  document.getElementById('statGallery').textContent = galleryData.length;
  document.getElementById('statEvents').textContent = eventsData.length;
  const statMsg = document.getElementById('statMessages');
  if (statMsg) statMsg.textContent = messagesData.length;
}

function initLogout() {
  const logoutBtn = document.getElementById('logoutBtn');
  if (!logoutBtn) return;

  logoutBtn.addEventListener('click', () => {
    localStorage.removeItem('dolphin_admin_token');
    window.location.href = 'login.html';
  });
}

function initNavigation() {
  const navItems = document.querySelectorAll('.admin-nav-item:not(.logout)');
  const panels = document.querySelectorAll('.admin-panel');
  const title = document.getElementById('currentSectionTitle');

  navItems.forEach(item => {
    item.addEventListener('click', () => {
      navItems.forEach(nav => nav.classList.remove('active'));
      item.classList.add('active');
      title.textContent = item.textContent.trim();

      const targetId = 'panel-' + item.dataset.target;
      panels.forEach(panel => panel.classList.toggle('active', panel.id === targetId));
    });
  });
}

function initModals() {
  const photoModal = document.getElementById('photoModal');
  const addPhotoForm = document.getElementById('addPhotoForm');

  document.getElementById('openAddPhotoBtn').addEventListener('click', () => {
    addPhotoForm.reset();
    document.getElementById('photoId').value = '';
    document.getElementById('photoModalTitle').textContent = 'Upload New Photo';
    document.getElementById('photoFileHelper').style.display = 'none';
    editingPhotoUrl = '';
    photoModal.classList.add('active');
  });

  document.getElementById('closePhotoModal').addEventListener('click', () => photoModal.classList.remove('active'));
  document.getElementById('cancelPhotoBtn').addEventListener('click', () => photoModal.classList.remove('active'));
  addPhotoForm.addEventListener('submit', handlePhotoSubmit);

  const eventModal = document.getElementById('eventModal');
  const addEventForm = document.getElementById('addEventForm');

  document.getElementById('openAddEventBtn').addEventListener('click', () => {
    addEventForm.reset();
    document.getElementById('eventId').value = '';
    document.getElementById('eventModalTitle').textContent = 'Add New Event';
    document.getElementById('eventFileHelper').style.display = 'none';
    editingEventUrl = '';
    eventModal.classList.add('active');
  });

  document.getElementById('closeEventModal').addEventListener('click', () => eventModal.classList.remove('active'));
  document.getElementById('cancelEventBtn').addEventListener('click', () => eventModal.classList.remove('active'));
  addEventForm.addEventListener('submit', handleEventSubmit);
}

async function handlePhotoSubmit(e) {
  e.preventDefault();
  const photoId = document.getElementById('photoId').value;
  const fileInput = document.getElementById('photoFile');

  if (!photoId && !fileInput.files.length) {
    alert('Please select an image file to upload.');
    return;
  }

  try {
    const url = fileInput.files.length > 0 ? await readCompressedImage(fileInput.files[0]) : editingPhotoUrl;
    const payload = {
      url,
      title: document.getElementById('photoTitle').value,
      category: document.getElementById('photoCategory').value,
      description: document.getElementById('photoDesc').value
    };

    if (photoId) {
      await apiRequest(`/api/gallery/${photoId}`, {
        method: 'PUT',
        headers: authHeaders({ 'Content-Type': 'application/json' }),
        body: JSON.stringify(payload)
      });
    } else {
      await apiRequest('/api/gallery', {
        method: 'POST',
        headers: authHeaders({ 'Content-Type': 'application/json' }),
        body: JSON.stringify(payload)
      });
    }

    document.getElementById('photoModal').classList.remove('active');
    await loadData();
  } catch (error) {
    alert(error.message || 'Error saving photo.');
  }
}

async function handleEventSubmit(e) {
  e.preventDefault();
  const eventId = document.getElementById('eventId').value;
  const fileInput = document.getElementById('eventFile');

  if (!eventId && !fileInput.files.length) {
    alert('Please select an image file to upload.');
    return;
  }

  try {
    const image = fileInput.files.length > 0 ? await readCompressedImage(fileInput.files[0]) : editingEventUrl;
    const payload = {
      image,
      title: document.getElementById('eventTitle').value,
      date: document.getElementById('eventDate').value,
      location: document.getElementById('eventLocation').value,
      description: document.getElementById('eventDesc').value
    };

    if (eventId) {
      await apiRequest(`/api/events/${eventId}`, {
        method: 'PUT',
        headers: authHeaders({ 'Content-Type': 'application/json' }),
        body: JSON.stringify(payload)
      });
    } else {
      await apiRequest('/api/events', {
        method: 'POST',
        headers: authHeaders({ 'Content-Type': 'application/json' }),
        body: JSON.stringify(payload)
      });
    }

    document.getElementById('eventModal').classList.remove('active');
    await loadData();
  } catch (error) {
    alert(error.message || 'Error saving event.');
  }
}

function readCompressedImage(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();

    reader.onload = (event) => {
      const img = new Image();

      img.onload = () => {
        const canvas = document.createElement('canvas');
        const MAX_WIDTH = 800;
        const MAX_HEIGHT = 800;
        let { width, height } = img;

        if (width > height && width > MAX_WIDTH) {
          height *= MAX_WIDTH / width;
          width = MAX_WIDTH;
        } else if (height > MAX_HEIGHT) {
          width *= MAX_HEIGHT / height;
          height = MAX_HEIGHT;
        }

        canvas.width = width;
        canvas.height = height;
        canvas.getContext('2d').drawImage(img, 0, 0, width, height);
        resolve(canvas.toDataURL('image/jpeg', 0.7));
      };

      img.onerror = () => reject(new Error('Could not read image file.'));
      img.src = event.target.result;
    };

    reader.onerror = () => reject(new Error('Could not read image file.'));
    reader.readAsDataURL(file);
  });
}

window.editGalleryItem = function(id) {
  const item = galleryData.find(g => g.id == id);
  if (!item) return;

  document.getElementById('addPhotoForm').reset();
  document.getElementById('photoId').value = item.id;
  document.getElementById('photoTitle').value = item.title;
  document.getElementById('photoCategory').value = String(item.category || '').toLowerCase();
  document.getElementById('photoDesc').value = item.description;
  document.getElementById('photoModalTitle').textContent = 'Edit Photo Details';
  document.getElementById('photoFileHelper').style.display = 'block';
  editingPhotoUrl = item.url;
  document.getElementById('photoModal').classList.add('active');
};

window.deleteGalleryItem = async function(id) {
  if (!confirm('Are you sure you want to delete this photo?')) return;

  try {
    await apiRequest(`/api/gallery/${id}`, {
      method: 'DELETE',
      headers: authHeaders()
    });
    await loadData();
  } catch (error) {
    alert(error.message || 'Could not delete photo.');
  }
};

function renderGalleryTable() {
  const tbody = document.getElementById('galleryTableBody');
  if (!tbody) return;

  if (galleryData.length === 0) {
    tbody.innerHTML = '<tr><td colspan="4">No photos found.</td></tr>';
    return;
  }

  tbody.innerHTML = galleryData.map(item => `
    <tr>
      <td><img src="${escapeHtml(item.url)}" alt="${escapeHtml(item.title)}" class="table-img" onerror="this.src='images/placeholder.webp'"></td>
      <td><strong>${escapeHtml(item.title)}</strong><br><small style="color:var(--text-tertiary)">${escapeHtml(String(item.description || '').substring(0, 40))}...</small></td>
      <td><span style="background:var(--bg-light); padding:4px 8px; border-radius:4px; font-size:0.8rem; text-transform:capitalize;">${escapeHtml(item.category)}</span></td>
      <td>
        <button class="action-btn" onclick="editGalleryItem(${Number(item.id)})" title="Edit">
          <i class="ph-bold ph-pencil-simple"></i>
        </button>
        <button class="action-btn delete" onclick="deleteGalleryItem(${Number(item.id)})" title="Delete">
          <i class="ph-bold ph-trash"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

window.editEventItem = function(id) {
  const item = eventsData.find(e => e.id == id);
  if (!item) return;

  document.getElementById('addEventForm').reset();
  document.getElementById('eventId').value = item.id;
  document.getElementById('eventTitle').value = item.title;
  document.getElementById('eventDate').value = item.date;
  document.getElementById('eventLocation').value = item.location;
  document.getElementById('eventDesc').value = item.description;
  document.getElementById('eventModalTitle').textContent = 'Edit Event Details';
  document.getElementById('eventFileHelper').style.display = 'block';
  editingEventUrl = item.image;
  document.getElementById('eventModal').classList.add('active');
};

window.deleteEventItem = async function(id) {
  if (!confirm('Are you sure you want to delete this event?')) return;

  try {
    await apiRequest(`/api/events/${id}`, {
      method: 'DELETE',
      headers: authHeaders()
    });
    await loadData();
  } catch (error) {
    alert(error.message || 'Could not delete event.');
  }
};

function renderEventsTable() {
  const tbody = document.getElementById('eventsTableBody');
  if (!tbody) return;

  if (eventsData.length === 0) {
    tbody.innerHTML = '<tr><td colspan="4">No events found.</td></tr>';
    return;
  }

  tbody.innerHTML = eventsData.map(item => `
    <tr>
      <td><span style="background:var(--color-primary-light); color:var(--color-primary); font-weight:600; padding:4px 8px; border-radius:4px; font-size:0.85rem;">${escapeHtml(item.date)}</span></td>
      <td><strong>${escapeHtml(item.title)}</strong><br><small style="color:var(--text-tertiary)">${escapeHtml(String(item.description || '').substring(0, 40))}...</small></td>
      <td><i class="ph-fill ph-map-pin" style="color:var(--color-secondary)"></i> ${escapeHtml(item.location)}</td>
      <td>
        <button class="action-btn" onclick="editEventItem(${Number(item.id)})" title="Edit">
          <i class="ph-bold ph-pencil-simple"></i>
        </button>
        <button class="action-btn delete" onclick="deleteEventItem(${Number(item.id)})" title="Delete">
          <i class="ph-bold ph-trash"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

window.deleteMessageItem = async function(id) {
  if (!confirm('Are you sure you want to delete this message?')) return;

  try {
    await apiRequest(`/api/messages/${id}`, {
      method: 'DELETE',
      headers: authHeaders()
    });
    await loadData();
  } catch (error) {
    alert(error.message || 'Could not delete message.');
  }
};

function renderMessagesTable() {
  const tbody = document.getElementById('messagesTableBody');
  if (!tbody) return;

  if (messagesData.length === 0) {
    tbody.innerHTML = '<tr><td colspan="5">No messages found.</td></tr>';
    return;
  }

  tbody.innerHTML = messagesData.map(item => `
    <tr>
      <td><span style="background:var(--bg-light); padding:4px 8px; border-radius:4px; font-size:0.8rem;">${escapeHtml(item.date)}</span></td>
      <td><strong>${escapeHtml(item.name)}</strong><br><small style="color:var(--text-tertiary)"><a href="mailto:${escapeHtml(item.email)}">${escapeHtml(item.email)}</a><br>${escapeHtml(item.phone || 'No phone')}</small></td>
      <td><span style="font-weight: 600; text-transform: capitalize;">${escapeHtml(item.subject)}</span></td>
      <td><p style="font-size: 0.9rem; margin: 0; max-width: 300px; white-space: pre-wrap;">${escapeHtml(item.message)}</p></td>
      <td>
        <button class="action-btn delete" onclick="deleteMessageItem(${Number(item.id)})" title="Delete">
          <i class="ph-bold ph-trash"></i>
        </button>
      </td>
    </tr>
  `).join('');
}

function escapeHtml(value) {
  return String(value || '').replace(/[&<>"']/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;'
  }[char]));
}
