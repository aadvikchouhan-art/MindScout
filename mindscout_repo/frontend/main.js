import { FRONTEND_API_URL } from './config.js';
const qEl = document.getElementById('query');
const go = document.getElementById('go');
const out = document.getElementById('output');

async function doSearch(){
  const q = qEl.value.trim();
  if(!q) return;
  out.innerHTML = '<p>Searching…</p>';
  try {
    const res = await fetch(FRONTEND_API_URL + '/search', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({q})
    });
    const data = await res.json();
    renderResults(data);
  } catch(e){
    out.innerHTML = '<p style="color:crimson">Error: could not reach backend. Make sure the server is running and CORS is allowed.</p>';
    console.error(e);
  }
}

function renderResults(data){
  let html = '';
  if(data.summary){
    html += '<div class="result"><div class="title">Summary</div><div class="snippet">'+escapeHtml(data.summary).replace(/\n/g,'<br/>')+'</div></div>';
  }
  if(data.results && data.results.length){
    html += '<div class="result"><div class="title">Top results</div>';
    data.results.forEach(r => {
      html += `<div style="margin-top:10px"><div class="link"><a href="${r.url}" target="_blank" rel="noopener">${escapeHtml(r.name)}</a></div><div class="snippet">${escapeHtml(r.snippet)}</div></div>`;
    });
    html += '</div>';
  } else {
    html += '<div class="result"><div class="snippet">No results found.</div></div>';
  }
  out.innerHTML = html;
}

function escapeHtml(text){ return (text||'').replace(/[&<>"']/g, function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":"&#39;"}[m]}); }

go.addEventListener('click', doSearch);
qEl.addEventListener('keydown', (e) => { if(e.key === 'Enter') doSearch(); });
