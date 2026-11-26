const crowd = document.getElementById('crowd');
const crowdValue = document.getElementById('crowdValue');
crowd.addEventListener('input', () => crowdValue.textContent = crowd.value);

document.getElementById('runBtn').addEventListener('click', async () => {
  const btn = document.getElementById('runBtn');
  btn.disabled = true; btn.textContent = 'Analysing…';
  try {
    const response = await fetch('/api/simulate', {
      method: 'POST', headers: {'Content-Type':'application/json'},
      body: JSON.stringify({area: document.getElementById('area').value, crowd: Number(crowd.value)})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Simulation failed');
    document.getElementById('empty').hidden = true;
    document.getElementById('result').hidden = false;
    document.getElementById('resultArea').textContent = data.area.toUpperCase();
    document.getElementById('densityText').textContent = data.density;
    document.getElementById('recommendation').textContent = data.recommendation;
    const tag = document.getElementById('resultTag');
    tag.textContent = data.density + ' density'; tag.className = 'tag ' + data.density.toLowerCase();
    const fill = document.getElementById('meterFill');
    fill.style.width = data.crowd + '%';
    fill.style.background = data.density === 'High' ? '#d45c4e' : data.density === 'Medium' ? '#e6ad50' : '#60aa7b';
    document.getElementById('routes').innerHTML = data.routes.map(r => `<div class="route"><b>${r.name}</b><span>${r.distance} • ${r.status}</span></div>`).join('');
    loadHistory();
  } catch (e) { alert(e.message); }
  finally { btn.disabled = false; btn.innerHTML = 'Analyse crowd level <b>→</b>'; }
});

async function loadHistory() {
  const body = document.getElementById('historyBody');
  try {
    const res = await fetch('/api/results'); const rows = await res.json();
    body.innerHTML = rows.length ? rows.map(r => `<tr><td>${r.area}</td><td>${r.crowd}</td><td>${r.density}</td><td>${new Date(r.created_at).toLocaleString()}</td></tr>`).join('') : '<tr><td colspan="4">No simulations saved yet. Run your first simulation above.</td></tr>';
  } catch { body.innerHTML = '<tr><td colspan="4">Could not load records.</td></tr>'; }
}
document.getElementById('refreshBtn').addEventListener('click', loadHistory);
loadHistory();
