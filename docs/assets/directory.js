// The full, alphabetical list and CSV are also usable without JavaScript.
(() => {
  const directory = document.querySelector('[data-directory]');
  if (!directory) return;
  const form = directory.querySelector('form');
  const status = directory.querySelector('[role="status"]');
  const empty = directory.querySelector('.gc-none');
  const clean = text => text.toLowerCase().normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  const rows = Array.from(directory.querySelectorAll('li'), el => ({
    el, text: clean([el.dataset.kind, ...Array.from(el.querySelectorAll('span,small,a,p,.gc-access'), n => n.textContent)].join(' ')),
    topics: el.dataset.topics.split(', ')
  }));
  function matches(text, term) {
    // Short acronyms need word boundaries: "GIS" also occurs inside "registries".
    if (term === 'gis') return /\b(gis|arcgis|qgis|postgis|mapping)\b/.test(text);
    if (term === 'sdoh') return text.includes('social determinants of health') || text.split(' ').includes('sdoh');
    if (term.length === 3) return text.split(' ').includes(term);
    return text.includes(term);
  }
  function update(writeUrl = true) {
    const params = new URLSearchParams(new FormData(form));
    const terms = clean(params.get('term')).split(/\s+/);
    const {kind, topic, access} = Object.fromEntries(params);
    let count = 0;
    for (const {el, text, topics} of rows) {
      el.hidden = !((!kind || kind === el.dataset.kind) && (!topic || topics.includes(topic))
        && (!access || access === el.dataset.access) && terms.every(term => matches(text, term)));
      if (!el.hidden) count++;
    }
    status.textContent = count === rows.length ? count + ' resources' : count + ' of ' + rows.length + ' resources';
    empty.hidden = count !== 0;
    if (writeUrl) {
      const url = new URL(location.href);
      for (const [name, value] of params) {
        if (value) url.searchParams.set(name, value);
        else url.searchParams.delete(name);
      }
      history.replaceState(history.state, '', url);
    }
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    for (const field of form.querySelectorAll('input,select')) {
      field.value = params.get(field.name) || '';
      if (field.selectedIndex === -1) field.selectedIndex = 0;
    }
    update(false);
  }
  form.hidden = false;
  form.addEventListener('input', () => update());
  form.addEventListener('submit', event => { event.preventDefault(); update(); });
  form.addEventListener('reset', () => requestAnimationFrame(() => { update(); form.elements.term.focus(); }));
  window.addEventListener('pageshow', restore);
  window.addEventListener('popstate', restore);
  restore();
})();
