// Toast notification
const toast = (msg, ok = true) => {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.className = 'show' + (ok ? '' : ' err');
  setTimeout(() => (el.className = ''), 3000);
};

// Set status message
const setStatus = (s) => {
  document.getElementById('status').textContent = s.toUpperCase();
};

// Fetch JSON from API
async function fetchJSON(url, opts = {}) {
  const r = await fetch(url, opts);
  const data = await r.json();
  if (!r.ok) throw new Error(data.error || 'Request failed');
  return data;
}

// Load and render Table 1
async function loadTable1() {
  const rows = await fetchJSON('/api/table1');
  document.getElementById('count1').textContent = rows.length;
  const body = document.getElementById('body1');

  if (!rows.length) {
    body.innerHTML = '<tr><td colspan="2" class="empty-state">Empty — seed first</td></tr>';
    return;
  }

  body.innerHTML = rows
    .map((r) => `<tr><td>${r.id}</td><td>${r.number.toLocaleString()}</td></tr>`)
    .join('');
}

// Load and render Table 2
async function loadTable2() {
  const rows = await fetchJSON('/api/table2');
  document.getElementById('count2').textContent = rows.length;
  const body = document.getElementById('body2');

  if (!rows.length) {
    body.innerHTML = '<tr><td colspan="3" class="empty-state">Empty — convert first</td></tr>';
    return;
  }

  body.innerHTML = rows
    .map((r) => `<tr><td>${r.id}</td><td>${r.number.toLocaleString()}</td><td>${r.word_text}</td></tr>`)
    .join('');
}

// Refresh both tables
async function refresh() {
  await Promise.all([loadTable1(), loadTable2()]);
}

// Seed data
async function seed() {
  const count = parseInt(document.getElementById('seedCount').value) || 10;
  setStatus('Seeding...');

  try {
    const d = await fetchJSON('/api/seed', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ count }),
    });
    toast(d.message);
    setStatus('Seeded');
    await refresh();
  } catch (e) {
    toast(e.message, false);
    setStatus('Error');
  }
}

// Convert data
async function convert() {
  setStatus('Converting...');

  try {
    const d = await fetchJSON('/api/convert', { method: 'POST' });
    toast(d.message);
    setStatus('Done');
    await refresh();
  } catch (e) {
    toast(e.message, false);
    setStatus('Error');
  }
}

// Initialize
refresh();
