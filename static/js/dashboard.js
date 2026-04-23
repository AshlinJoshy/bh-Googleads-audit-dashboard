/* ── State ─────────────────────────────────────────────────── */
const state = {
  dateFrom: '2026-04-01',
  dateTo:   '2026-04-30',
  campaignIds: [],
  data: null,
  campaigns: [],
  kwSort: { col: 'cost', dir: 'desc' },
  stSort: { col: 'cost', dir: 'desc' },
  kwPage: 1,
  stPage: 1,
  kwFilter: '',
  kwCat: '',
  stFilter: '',
  stCat: '',
  PAGE_SIZE: 50,
};

const CAT_COLORS = {
  buyers:    '#10b981',
  sellers:   '#3b82f6',
  landlords: '#f59e0b',
  off_plan:  '#8b5cf6',
  tenants:   '#ef4444',
  career:    '#06b6d4',
  generic:   '#6b7280',
};

const CAT_LABELS = {
  buyers:    'Buyers',
  sellers:   'Sellers',
  landlords: 'Landlords',
  off_plan:  'Off Plan',
  tenants:   'Tenants',
  career:    'Career',
  generic:   'Generic / Brand',
};

function catColor(key) { return CAT_COLORS[key] || '#6b7280'; }
function catLabel(key) { return CAT_LABELS[key] || (key ? key.replace(/_/g,' ') : 'Unknown'); }
function fmt(n, dec=2)  { return Number(n||0).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec}); }
function fmtInt(n)       { return Number(n||0).toLocaleString('en-US',{maximumFractionDigits:0}); }
function fmtAED(n)       { return 'AED ' + fmt(n); }

/* ── Init ──────────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  initDatePicker();
  initNav();
  initUploadModal();
  loadCampaigns().then(() => loadData());
  document.getElementById('btn-refresh').addEventListener('click', loadData);
  checkStatus();
});

/* ── Status check ──────────────────────────────────────────── */
async function checkStatus() {
  try {
    const r = await fetch('/api/status');
    const j = await r.json();
    const badge = document.getElementById('data-source-badge');
    if (j.google_ads_configured) {
      badge.textContent = 'Live Data';
      badge.className = 'badge-live';
    }
  } catch(_) {}
}

/* ── Date Picker ───────────────────────────────────────────── */
function initDatePicker() {
  flatpickr('#date-range', {
    mode: 'range',
    dateFormat: 'Y-m-d',
    defaultDate: [state.dateFrom, state.dateTo],
    onChange(dates) {
      if (dates.length === 2) {
        state.dateFrom = flatpickr.formatDate(dates[0], 'Y-m-d');
        state.dateTo   = flatpickr.formatDate(dates[1], 'Y-m-d');
      }
    },
  });
}

/* ── Navigation ────────────────────────────────────────────── */
function initNav() {
  const TITLES = {
    overview: 'Overview',
    categories: 'Categories',
    venn: 'Venn / Overlap',
    campaigns: 'Campaigns',
    keywords: 'Keywords',
    'search-terms': 'Search Terms',
  };
  document.querySelectorAll('.nav-item').forEach(el => {
    el.addEventListener('click', e => {
      e.preventDefault();
      const sec = el.dataset.section;
      document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
      el.classList.add('active');
      document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
      document.getElementById('section-' + sec).classList.add('active');
      document.getElementById('section-title').textContent = TITLES[sec] || sec;
      if (state.data) renderSection(sec);
    });
  });
}

/* ── Load Campaigns (for filter dropdown) ───────────────────── */
async function loadCampaigns() {
  try {
    const r = await fetch(`/api/campaigns?date_from=${state.dateFrom}&date_to=${state.dateTo}`);
    state.campaigns = await r.json();
    buildCampaignSelect();
  } catch(_) {}
}

function buildCampaignSelect() {
  const el = document.getElementById('campaign-select');
  if (el._tomSelect) el._tomSelect.destroy();
  el.innerHTML = '';
  state.campaigns.forEach(c => {
    const opt = document.createElement('option');
    opt.value = c.id;
    opt.textContent = c.name;
    el.appendChild(opt);
  });
  const ts = new TomSelect('#campaign-select', {
    plugins: ['remove_button'],
    placeholder: 'All campaigns…',
    maxItems: null,
    onChange(val) { state.campaignIds = val; },
  });
  el._tomSelect = ts;
}

/* ── Load Data ─────────────────────────────────────────────── */
async function loadData() {
  const overlay = document.getElementById('loading-overlay');
  overlay.classList.remove('hidden');
  try {
    const ids = state.campaignIds.join(',');
    const url = `/api/data?date_from=${state.dateFrom}&date_to=${state.dateTo}&campaign_ids=${ids}`;
    const r = await fetch(url);
    state.data = await r.json();
    renderAll();
  } catch(e) {
    console.error(e);
  } finally {
    overlay.classList.add('hidden');
  }
}

/* ── Render all sections ────────────────────────────────────── */
function renderAll() {
  renderOverview();
  renderCategories();
  renderVenn();
  renderCampaigns();
  renderKeywordsTable();
  renderSearchTermsTable();
  buildCatFilterOptions();
}

function renderSection(sec) {
  const map = {
    overview: renderOverview,
    categories: renderCategories,
    venn: renderVenn,
    campaigns: renderCampaigns,
    keywords: renderKeywordsTable,
    'search-terms': renderSearchTermsTable,
  };
  if (map[sec]) map[sec]();
}

/* ── Overview ───────────────────────────────────────────────── */
function renderOverview() {
  const d = state.data;
  if (!d) return;

  // KPIs
  const kws = d.keywords || [];
  const totalSpend  = kws.reduce((s,k) => s + (k.cost||0), 0);
  const totalClicks = kws.reduce((s,k) => s + (k.clicks||0), 0);
  const totalImpr   = kws.reduce((s,k) => s + (k.impressions||0), 0);
  const totalConv   = kws.reduce((s,k) => s + (k.conversions||0), 0);
  const avgCTR      = totalImpr ? (totalClicks / totalImpr * 100) : 0;
  const avgCPC      = totalClicks ? (totalSpend / totalClicks) : 0;

  document.getElementById('kpi-spend').textContent       = fmtAED(totalSpend);
  document.getElementById('kpi-clicks').textContent      = fmtInt(totalClicks);
  document.getElementById('kpi-impressions').textContent = fmtInt(totalImpr);
  document.getElementById('kpi-ctr').textContent         = fmt(avgCTR, 2) + '%';
  document.getElementById('kpi-cpc').textContent         = fmtAED(avgCPC);
  document.getElementById('kpi-conversions').textContent = fmt(totalConv, 1);

  // Spend donut
  const spendByCat = d.spend_by_category || {};
  const catKeys = Object.keys(spendByCat).filter(k => spendByCat[k] > 0);
  Plotly.react('chart-spend-donut', [{
    type: 'pie',
    hole: 0.55,
    values: catKeys.map(k => spendByCat[k]),
    labels: catKeys.map(catLabel),
    marker: { colors: catKeys.map(catColor) },
    textinfo: 'label+percent',
    hovertemplate: '<b>%{label}</b><br>AED %{value:,.2f}<br>%{percent}<extra></extra>',
  }], plotLayout({ height: 300, showlegend: false }));

  // Clicks donut
  const clicksByCat = d.clicks_by_category || {};
  const cKeys = Object.keys(clicksByCat).filter(k => clicksByCat[k] > 0);
  Plotly.react('chart-clicks-donut', [{
    type: 'pie',
    hole: 0.55,
    values: cKeys.map(k => clicksByCat[k]),
    labels: cKeys.map(catLabel),
    marker: { colors: cKeys.map(catColor) },
    textinfo: 'label+percent',
    hovertemplate: '<b>%{label}</b><br>%{value:,} clicks<br>%{percent}<extra></extra>',
  }], plotLayout({ height: 300, showlegend: false }));

  // Bubble: x=clicks, y=spend, size=conversions, color=category
  const convByCat = d.conversions_by_category || {};
  const bubbleKeys = Object.keys(spendByCat).filter(k => spendByCat[k] > 0 || clicksByCat[k] > 0);
  const maxConv = Math.max(1, ...bubbleKeys.map(k => convByCat[k]||0));
  Plotly.react('chart-bubble', [{
    type: 'scatter',
    mode: 'markers+text',
    x: bubbleKeys.map(k => clicksByCat[k]||0),
    y: bubbleKeys.map(k => spendByCat[k]||0),
    text: bubbleKeys.map(catLabel),
    textposition: 'top center',
    marker: {
      size: bubbleKeys.map(k => 20 + ((convByCat[k]||0) / maxConv) * 60),
      color: bubbleKeys.map(catColor),
      opacity: 0.85,
      line: { width: 2, color: '#fff' },
    },
    hovertemplate: '<b>%{text}</b><br>Clicks: %{x:,}<br>Spend: AED %{y:,.2f}<extra></extra>',
  }], plotLayout({
    height: 420,
    xaxis: { title: 'Clicks', gridcolor: '#2a2f45' },
    yaxis: { title: 'Spend (AED)', gridcolor: '#2a2f45' },
  }));
}

/* ── Categories ─────────────────────────────────────────────── */
function renderCategories() {
  const d = state.data;
  if (!d) return;

  const kws = d.keywords || [];
  const spendByCat = d.spend_by_category || {};
  const clicksByCat = d.clicks_by_category || {};
  const catMeta = d.category_meta || {};

  // Treemap: parent=category, child=keyword, size=cost
  const labels = [], parents = [], values = [], colors = [];
  const catKeys = Object.keys(spendByCat).filter(k => spendByCat[k] > 0);

  // Root node
  labels.push('All'); parents.push(''); values.push(0); colors.push('#0f1117');

  // Category nodes
  catKeys.forEach(k => {
    labels.push(catLabel(k));
    parents.push('All');
    values.push(spendByCat[k]);
    colors.push(catColor(k));
  });

  // Keyword nodes (top 5 per category by cost)
  catKeys.forEach(catKey => {
    const kids = kws.filter(kw => kw.primary_category === catKey)
                    .sort((a,b) => (b.cost||0) - (a.cost||0))
                    .slice(0, 8);
    kids.forEach(kw => {
      labels.push(kw.keyword);
      parents.push(catLabel(catKey));
      values.push(kw.cost || 0);
      colors.push(catColor(catKey) + 'aa');
    });
  });

  Plotly.react('chart-treemap', [{
    type: 'treemap',
    labels, parents, values,
    marker: { colors },
    textinfo: 'label+value',
    hovertemplate: '<b>%{label}</b><br>AED %{value:,.2f}<extra></extra>',
  }], plotLayout({ height: 420 }));

  // Bar: spend + clicks grouped
  const sortedKeys = catKeys.sort((a,b) => (spendByCat[b]||0) - (spendByCat[a]||0));
  Plotly.react('chart-category-bar', [
    {
      type: 'bar', name: 'Spend (AED)',
      x: sortedKeys.map(catLabel),
      y: sortedKeys.map(k => spendByCat[k]||0),
      marker: { color: sortedKeys.map(catColor) },
      hovertemplate: '<b>%{x}</b><br>AED %{y:,.2f}<extra></extra>',
    },
    {
      type: 'bar', name: 'Clicks', yaxis: 'y2',
      x: sortedKeys.map(catLabel),
      y: sortedKeys.map(k => clicksByCat[k]||0),
      marker: { color: sortedKeys.map(k => catColor(k) + '66') },
      hovertemplate: '<b>%{x}</b><br>%{y:,} clicks<extra></extra>',
    },
  ], plotLayout({
    height: 320,
    barmode: 'group',
    yaxis:  { title: 'Spend (AED)', gridcolor: '#2a2f45' },
    yaxis2: { title: 'Clicks', overlaying: 'y', side: 'right', gridcolor: '#2a2f45' },
  }));

  // Category summary cards
  const container = document.getElementById('category-cards');
  container.innerHTML = '';
  sortedKeys.forEach(k => {
    const meta = catMeta[k] || {};
    const kwCount = kws.filter(kw => kw.primary_category === k).length;
    const card = document.createElement('div');
    card.className = 'cat-card';
    card.style.borderLeftColor = catColor(k);
    card.innerHTML = `
      <div class="cat-card-icon">${meta.icon || '📌'}</div>
      <div class="cat-card-name">${catLabel(k)}</div>
      <div class="cat-card-spend">${fmtAED(spendByCat[k]||0)}</div>
      <div class="cat-card-stat">${fmtInt(clicksByCat[k]||0)} clicks &bull; ${kwCount} keywords</div>
    `;
    container.appendChild(card);
  });
}

/* ── Venn / Overlap ─────────────────────────────────────────── */
function renderVenn() {
  const d = state.data;
  if (!d) return;

  const overlap = d.category_overlap || [];
  const kws = d.keywords || [];

  // Build chord diagram using Sankey (Plotly native chord via Sankey)
  const catKeys = Object.keys(CAT_COLORS);
  const nodeIdx = {};
  catKeys.forEach((k,i) => { nodeIdx[k] = i; });

  const sources = [], targets = [], values = [];
  overlap.forEach(o => {
    if (nodeIdx[o.from] !== undefined && nodeIdx[o.to] !== undefined && o.value > 0) {
      sources.push(nodeIdx[o.from]);
      targets.push(nodeIdx[o.to]);
      values.push(o.value);
    }
  });

  if (sources.length > 0) {
    Plotly.react('chart-chord', [{
      type: 'sankey',
      orientation: 'h',
      node: {
        pad: 20,
        thickness: 24,
        line: { color: '#2a2f45', width: 1 },
        label: catKeys.map(catLabel),
        color: catKeys.map(catColor),
      },
      link: {
        source: sources,
        target: targets,
        value: values,
        color: sources.map(i => catColor(catKeys[i]) + '55'),
        hovertemplate: '%{source.label} ↔ %{target.label}<br>AED %{value:,.2f}<extra></extra>',
      },
    }], plotLayout({ height: 520 }));
  } else {
    document.getElementById('chart-chord').innerHTML =
      '<p style="color:#8892a4;padding:2rem">No keyword overlap found for the selected filters.</p>';
  }

  // Multi-category keywords table
  const multiCat = kws.filter(kw => (kw.categories || []).length > 1)
                      .sort((a,b) => (b.cost||0) - (a.cost||0));
  const tbody = document.getElementById('overlap-table-body');
  tbody.innerHTML = '';
  multiCat.forEach(kw => {
    const tr = document.createElement('tr');
    const cats = (kw.categories || [kw.primary_category]);
    const pills = cats.map((c,i) =>
      `<span class="cat-pill ${i>0?'secondary':''}" style="background:${catColor(c)}">${catLabel(c)}</span>`
    ).join('');
    tr.innerHTML = `
      <td>${escHtml(kw.keyword)}</td>
      <td>${pills}</td>
      <td>${escHtml(kw.campaign||'')}</td>
      <td class="num">${fmtAED(kw.cost||0)}</td>
      <td class="num">${fmtInt(kw.clicks||0)}</td>
    `;
    tbody.appendChild(tr);
  });
  if (!multiCat.length) {
    tbody.innerHTML = '<tr><td colspan="5" style="color:#8892a4;padding:1rem">No multi-category keywords found.</td></tr>';
  }
}

/* ── Campaigns ──────────────────────────────────────────────── */
function renderCampaigns() {
  const d = state.data;
  if (!d) return;

  const camps = d.campaigns || [];
  const kws   = d.keywords  || [];

  // Campaign bar chart
  const sorted = [...camps].sort((a,b) => (b.cost||0) - (a.cost||0));
  Plotly.react('chart-campaign-bar', [{
    type: 'bar',
    x: sorted.map(c => c.name),
    y: sorted.map(c => c.cost||0),
    marker: { color: '#6366f1' },
    hovertemplate: '<b>%{x}</b><br>AED %{y:,.2f}<extra></extra>',
  }], plotLayout({
    height: 320,
    xaxis: { tickangle: -30 },
    yaxis: { title: 'Spend (AED)', gridcolor: '#2a2f45' },
  }));

  // Heatmap: campaigns × categories
  const catKeys = Object.keys(CAT_COLORS);
  const campNames = sorted.map(c => c.name);
  const matrix = campNames.map(name => {
    return catKeys.map(cat => {
      return kws.filter(kw => kw.campaign === name && kw.primary_category === cat)
                .reduce((s,kw) => s + (kw.cost||0), 0);
    });
  });

  Plotly.react('chart-heatmap', [{
    type: 'heatmap',
    z: matrix,
    x: catKeys.map(catLabel),
    y: campNames,
    colorscale: 'Viridis',
    hovertemplate: '<b>%{y}</b><br>%{x}<br>AED %{z:,.2f}<extra></extra>',
  }], plotLayout({ height: 420 }));

  // Campaigns table
  const tbody = document.getElementById('campaigns-tbody');
  tbody.innerHTML = '';
  sorted.forEach(c => {
    const ctr = c.impressions ? (c.clicks/c.impressions*100) : 0;
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${escHtml(c.name)}</td>
      <td class="num">${fmtAED(c.cost||0)}</td>
      <td class="num">${fmtInt(c.clicks||0)}</td>
      <td class="num">${fmtInt(c.impressions||0)}</td>
      <td class="num">${fmt(ctr,2)}%</td>
      <td class="num">${fmt(c.conversions||0,1)}</td>
    `;
    tbody.appendChild(tr);
  });
}

/* ── Shared table helpers ───────────────────────────────────── */
function escHtml(s) {
  return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

function buildCatFilterOptions() {
  ['kw-cat-filter','st-cat-filter'].forEach(id => {
    const el = document.getElementById(id);
    const existing = new Set([...el.options].map(o=>o.value));
    Object.keys(CAT_COLORS).concat(['generic']).forEach(k => {
      if (!existing.has(k)) {
        const opt = document.createElement('option');
        opt.value = k;
        opt.textContent = catLabel(k);
        el.appendChild(opt);
      }
    });
  });

  document.getElementById('kw-search').oninput = e => {
    state.kwFilter = e.target.value.toLowerCase();
    state.kwPage = 1;
    renderKeywordsTable();
  };
  document.getElementById('kw-cat-filter').onchange = e => {
    state.kwCat = e.target.value;
    state.kwPage = 1;
    renderKeywordsTable();
  };
  document.getElementById('st-search').oninput = e => {
    state.stFilter = e.target.value.toLowerCase();
    state.stPage = 1;
    renderSearchTermsTable();
  };
  document.getElementById('st-cat-filter').onchange = e => {
    state.stCat = e.target.value;
    state.stPage = 1;
    renderSearchTermsTable();
  };
}

function filterItems(items, filter, catFilter) {
  return items.filter(kw => {
    const matchText = !filter || (kw.keyword||'').toLowerCase().includes(filter)
                               || (kw.campaign||'').toLowerCase().includes(filter);
    const matchCat  = !catFilter || kw.primary_category === catFilter;
    return matchText && matchCat;
  });
}

function sortItems(items, sortState) {
  const { col, dir } = sortState;
  return [...items].sort((a,b) => {
    let av = a[col], bv = b[col];
    if (typeof av === 'string') av = av.toLowerCase();
    if (typeof bv === 'string') bv = bv.toLowerCase();
    if (av < bv) return dir === 'asc' ? -1 : 1;
    if (av > bv) return dir === 'asc' ? 1 : -1;
    return 0;
  });
}

function renderPagination(containerId, total, page, onPage) {
  const pages = Math.ceil(total / state.PAGE_SIZE);
  const el = document.getElementById(containerId);
  el.innerHTML = '';
  if (pages <= 1) return;

  const btn = (label, p, active) => {
    const b = document.createElement('button');
    b.className = 'page-btn' + (active ? ' active' : '');
    b.textContent = label;
    b.onclick = () => onPage(p);
    return b;
  };

  if (page > 1) el.appendChild(btn('‹', page-1, false));
  const start = Math.max(1, page-2), end = Math.min(pages, page+2);
  for (let p = start; p <= end; p++) el.appendChild(btn(p, p, p===page));
  if (page < pages) el.appendChild(btn('›', page+1, false));
}

function initSortHeaders(tableId, sortState, renderFn) {
  document.querySelectorAll(`#${tableId} thead th[data-col]`).forEach(th => {
    th.onclick = () => {
      const col = th.dataset.col;
      if (sortState.col === col) {
        sortState.dir = sortState.dir === 'asc' ? 'desc' : 'asc';
      } else {
        sortState.col = col;
        sortState.dir = 'desc';
      }
      document.querySelectorAll(`#${tableId} thead th`).forEach(h => {
        h.classList.remove('sort-asc','sort-desc');
      });
      th.classList.add('sort-' + sortState.dir);
      renderFn();
    };
  });
}

/* ── Keywords Table ─────────────────────────────────────────── */
function renderKeywordsTable() {
  const d = state.data;
  if (!d) return;

  const all = d.keywords || [];
  const filtered = filterItems(all, state.kwFilter, state.kwCat);
  const sorted   = sortItems(filtered, state.kwSort);
  const page     = state.kwPage;
  const slice    = sorted.slice((page-1)*state.PAGE_SIZE, page*state.PAGE_SIZE);

  document.getElementById('kw-count').textContent = `${fmtInt(filtered.length)} keywords`;

  const tbody = document.getElementById('keywords-tbody');
  tbody.innerHTML = '';
  slice.forEach(kw => {
    const cats = kw.categories || [kw.primary_category];
    const pills = cats.map((c,i) =>
      `<span class="cat-pill ${i>0?'secondary':''}" style="background:${catColor(c)}">${catLabel(c)}</span>`
    ).join('');
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${escHtml(kw.keyword)}</td>
      <td>${pills}</td>
      <td>${escHtml(kw.campaign||'')}</td>
      <td>${escHtml(kw.match_type||'')}</td>
      <td class="num">${fmtAED(kw.cost||0)}</td>
      <td class="num">${fmtInt(kw.clicks||0)}</td>
      <td class="num">${fmtInt(kw.impressions||0)}</td>
      <td class="num">${fmt(kw.ctr||0,2)}%</td>
      <td class="num">${fmtAED(kw.cpc||0)}</td>
      <td class="num">${fmt(kw.conversions||0,1)}</td>
    `;
    tbody.appendChild(tr);
  });

  renderPagination('kw-pagination', filtered.length, page, p => {
    state.kwPage = p; renderKeywordsTable();
  });

  initSortHeaders('keywords-table', state.kwSort, renderKeywordsTable);
}

/* ── Search Terms Table ─────────────────────────────────────── */
function renderSearchTermsTable() {
  const d = state.data;
  if (!d) return;

  const all = d.search_terms || [];
  const filtered = filterItems(all, state.stFilter, state.stCat);
  const sorted   = sortItems(filtered, state.stSort);
  const page     = state.stPage;
  const slice    = sorted.slice((page-1)*state.PAGE_SIZE, page*state.PAGE_SIZE);

  document.getElementById('st-count').textContent = `${fmtInt(filtered.length)} search terms`;

  const tbody = document.getElementById('search-terms-tbody');
  tbody.innerHTML = '';
  slice.forEach(kw => {
    const cats = kw.categories || [kw.primary_category];
    const pills = cats.map((c,i) =>
      `<span class="cat-pill ${i>0?'secondary':''}" style="background:${catColor(c)}">${catLabel(c)}</span>`
    ).join('');
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${escHtml(kw.keyword)}</td>
      <td>${pills}</td>
      <td>${escHtml(kw.campaign||'')}</td>
      <td class="num">${fmtAED(kw.cost||0)}</td>
      <td class="num">${fmtInt(kw.clicks||0)}</td>
      <td class="num">${fmtInt(kw.impressions||0)}</td>
      <td class="num">${fmt(kw.ctr||0,2)}%</td>
      <td class="num">${fmtAED(kw.cpc||0)}</td>
      <td class="num">${fmt(kw.conversions||0,1)}</td>
    `;
    tbody.appendChild(tr);
  });

  renderPagination('st-pagination', filtered.length, page, p => {
    state.stPage = p; renderSearchTermsTable();
  });

  initSortHeaders('search-terms-table', state.stSort, renderSearchTermsTable);
}

/* ── Plotly layout helper ───────────────────────────────────── */
function plotLayout(extra = {}) {
  return {
    paper_bgcolor: 'transparent',
    plot_bgcolor:  'transparent',
    font: { color: '#e2e8f0', family: 'Segoe UI, system-ui, sans-serif', size: 12 },
    margin: { t: 20, r: 20, b: 50, l: 60 },
    legend: { bgcolor: 'transparent' },
    ...extra,
  };
}

/* ── Upload Modal ───────────────────────────────────────────── */
function initUploadModal() {
  const modal  = document.getElementById('upload-modal');
  const dz     = document.getElementById('drop-zone');
  const input  = document.getElementById('file-input');
  const status = document.getElementById('upload-status');

  document.getElementById('btn-upload').onclick        = () => modal.classList.remove('hidden');
  document.getElementById('btn-upload-cancel').onclick = () => modal.classList.add('hidden');
  modal.addEventListener('click', e => { if (e.target === modal) modal.classList.add('hidden'); });

  dz.addEventListener('dragover',  e => { e.preventDefault(); dz.classList.add('dragover'); });
  dz.addEventListener('dragleave', () => dz.classList.remove('dragover'));
  dz.addEventListener('drop', e => {
    e.preventDefault();
    dz.classList.remove('dragover');
    const file = e.dataTransfer.files[0];
    if (file) uploadFile(file, status, modal);
  });

  input.addEventListener('change', () => {
    if (input.files[0]) uploadFile(input.files[0], status, modal);
  });
}

async function uploadFile(file, statusEl, modal) {
  statusEl.textContent = 'Uploading…';
  statusEl.className = '';
  const fd = new FormData();
  fd.append('file', file);
  try {
    const r = await fetch('/api/upload-csv', { method: 'POST', body: fd });
    const j = await r.json();
    if (j.error) {
      statusEl.textContent = '✗ ' + j.error;
      statusEl.className = 'status-err';
      return;
    }
    state.data = j;
    statusEl.textContent = '✓ Loaded ' + (j.keywords||[]).length + ' keywords from CSV';
    statusEl.className = 'status-ok';
    document.getElementById('data-source-badge').textContent = 'CSV Upload';
    renderAll();
    setTimeout(() => modal.classList.add('hidden'), 1500);
  } catch(e) {
    statusEl.textContent = '✗ Upload failed';
    statusEl.className = 'status-err';
  }
}
