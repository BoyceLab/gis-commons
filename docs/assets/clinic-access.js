// The baseline is S01 in synthetic-routes.csv. No personal inputs or network calls.
(() => {
  const lab = document.querySelector('[data-access-lab]');
  if (!lab) return;
  const control = name => lab.querySelector('[name="' + name + '"]');
  const miles = meters => (meters / 1609.344).toFixed(2);
  function routes() {
    const closed = control('closed').checked;
    return [
      {id: 'C01', name: 'West', eligible: !control('referral').checked, path: 'west', seconds: 2400, meters: 14500},
      {id: 'C02', name: 'East', eligible: true, path: closed ? 'bypass' : 'bridge',
        seconds: closed ? 5400 : 1800, meters: closed ? 77248.512 : 16093.44},
      {id: 'C03', name: 'Satellite', eligible: control('satellite').checked, path: 'local', seconds: 600, meters: 4100}
    ];
  }
  const explanations = {
    bridge: 'East is quickest via the bridge. The time is exactly 30 minutes, inside the first band.',
    west: 'The bridge is closed. West is quicker than the 90-minute bypass to East.',
    bypass: 'Only East accepts this referral. Exactly 90 minutes still counts as within 90 minutes.',
    local: 'Opening the satellite makes a shorter trip possible for a first visit.'
  };
  function update() {
    const options = routes();
    const fastest = options.filter(r => r.eligible).sort((a, b) => a.seconds - b.seconds)[0];
    lab.querySelectorAll('[data-path]').forEach(el => {
      el.style.display = el.dataset.path === fastest.path ? '' : 'none';
    });
    lab.querySelector('[data-closure]').style.display = control('closed').checked ? '' : 'none';
    const values = {clinic: fastest.name, time: fastest.seconds / 60 + ' min',
      distance: miles(fastest.meters) + ' mi', why: explanations[fastest.path]};
    lab.querySelectorAll('[data-answer]').forEach(el => { el.textContent = values[el.dataset.answer]; });
    const body = lab.querySelector('tbody');
    body.replaceChildren();
    for (const r of options) {
      const row = body.insertRow();
      const name = document.createElement('th');
      name.scope = 'row';
      name.textContent = r.name + ' (' + r.id + ')';
      row.append(name);
      for (const value of [r.eligible ? 'Yes' : 'No', r.seconds / 60, miles(r.meters)]) {
        row.insertCell().textContent = value;
      }
      if (r === fastest) row.className = 'fastest';
    }
  }
  lab.addEventListener('change', update);
  lab.querySelector('[data-reset]').addEventListener('click', () => {
    lab.querySelectorAll('input').forEach(input => { input.checked = false; });
    update();
  });
  lab.querySelector('[data-export]').addEventListener('click', () => {
    const lines = ['origin_id,clinic_id,eligible,route_status,route_seconds,route_meters'];
    routes().forEach(r => lines.push(['S01',r.id,Number(r.eligible),'ok',r.seconds,r.meters].join(',')));
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([lines.join('\r\n') + '\r\n'], {type: 'text/csv'}));
    link.download = 'synthetic-scenario.csv';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1500);
  });
  lab.hidden = false;
  update();
  window.addEventListener('pageshow', update);
})();
