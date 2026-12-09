const roleInput = document.getElementById('roleSearch');
const cityInput = document.getElementById('citySearch');
const grid = document.getElementById('jobGrid');
const statusLine = document.getElementById('status');
const count = document.getElementById('jobCount');
const searchButton = document.getElementById('searchButton');
const clearButton = document.getElementById('clearButton');
let requestNumber = 0;

function initials(company = '') {
  return company.trim().split(/\s+/).slice(0, 2).map(part => part[0] || '').join('').toUpperCase() || 'PK';
}
function safeText(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
}
function prettyDate(value) {
  if (!value) return 'Recently posted';
  const date = new Date(`${value}T00:00:00`);
  return Number.isNaN(date.getTime()) ? safeText(value) : `Posted ${date.toLocaleDateString('en-IN', {day:'numeric', month:'short', year:'numeric'})}`;
}
function renderJobs(jobs) {
  count.textContent = jobs.length;
  if (!jobs.length) {
    grid.innerHTML = '<div class="empty-state"><strong>No matching roles just yet.</strong><br>Try another job title or city. A new opportunity may be one search away.</div>';
    return;
  }
  grid.innerHTML = jobs.map(job => {
    const url = /^https?:\/\//i.test(job.url || '') ? job.url : '';
    return `<article class="job-card"><div class="job-card-top"><div class="company-mark">${safeText(initials(job.company))}</div><span class="fresh-tag">FRESHER FRIENDLY</span></div><h4>${safeText(job.title)}</h4><div class="company">${safeText(job.company)}</div><div class="job-meta"><span>⌖ ${safeText(job.city)}</span><span>◷ ${safeText(job.experience || 'Entry level')}</span></div><div class="job-card-bottom"><span class="posted">${prettyDate(job.posted_on)}</span>${url ? `<a class="apply-link" href="${safeText(url)}" target="_blank" rel="noopener noreferrer">Apply now <span>↗</span></a>` : '<span class="posted">Apply link unavailable</span>'}</div></article>`;
  }).join('');
}
async function loadJobs() {
  const thisRequest = ++requestNumber;
  const params = new URLSearchParams();
  const city = cityInput.value.trim();
  const role = roleInput.value.trim();
  if (city) params.set('city', city);
  if (role) params.set('q', role);
  statusLine.textContent = 'Finding opportunities for you…';
  searchButton.disabled = true;
  try {
    const response = await fetch(`/jobs?${params.toString()}`);
    if (!response.ok) throw new Error(`Request failed (${response.status})`);
    const jobs = await response.json();
    if (thisRequest !== requestNumber) return;
    renderJobs(jobs);
    statusLine.textContent = jobs.length ? `Showing ${jobs.length} fresher-friendly ${jobs.length === 1 ? 'opportunity' : 'opportunities'}.` : 'No jobs found for these filters.';
  } catch (error) {
    if (thisRequest !== requestNumber) return;
    count.textContent = '—';
    grid.innerHTML = '<div class="empty-state">We could not load jobs right now. Please refresh the page and try again.</div>';
    statusLine.textContent = 'Something went wrong while loading the job feed.';
  } finally {
    if (thisRequest === requestNumber) searchButton.disabled = false;
  }
}
searchButton.addEventListener('click', loadJobs);
clearButton.addEventListener('click', () => { roleInput.value = ''; cityInput.value = ''; loadJobs(); });
[roleInput, cityInput].forEach(input => input.addEventListener('keydown', event => { if (event.key === 'Enter') loadJobs(); }));
loadJobs();
