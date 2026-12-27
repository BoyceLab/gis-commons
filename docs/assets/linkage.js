// Self-contained synthetic exercise. The two CSV downloads contain the same inputs.
(() => {
  const lab = document.querySelector('[data-linkage-lab]');
  if (!lab) return;

  const addressGap = lab.querySelector('[name="address-gap"]');
  const layerGap = lab.querySelector('[name="layer-gap"]');
  const report = (key, value) => { lab.querySelector('[data-' + key + ']').textContent = value; };
  const annual = { A: {2023: 14, 2024: 12}, B: {2023: 9, 2024: 7} };
  // UTC, inclusive start and exclusive end. Split stays at calendar years and gaps.
  const start = Date.UTC(2023, 0, 1);
  const newYear = Date.UTC(2024, 0, 1);
  const april = Date.UTC(2024, 3, 1);
  const move = Date.UTC(2024, 6, 1);
  const end = Date.UTC(2025, 0, 1);
  const days = (from, to) => (to - from) / 86400000;
  const total = days(start, end);
  const proxy = (days(start, newYear) * annual.B[2023] + days(newYear, end) * annual.B[2024]) / total;

  function update() {
    const periods = [
      ['Jan–Dec 2023', start, newYear, 'A'],
      ...(addressGap.checked
        ? [['Jan–Mar 2024', newYear, april, 'A'], ['Apr–Jun 2024', april, move, null]]
        : [['Jan–Jun 2024', newYear, move, 'A']]),
      ['Jul–Dec 2024', move, end, 'B']
    ];
    const strip = lab.querySelector('[data-strip]');
    const table = lab.querySelector('tbody');
    strip.replaceChildren();
    table.replaceChildren();
    let covered = 0;
    let sum = 0;
    const terms = [];
    for (const [label, from, to, area] of periods) {
      const year = new Date(from).getUTCFullYear();
      const value = !area || (layerGap.checked && area === 'A' && year === 2023)
        ? null : annual[area][year];
      const count = days(from, to);
      if (value !== null) {
        covered += count;
        sum += count * value;
        terms.push(count + ' × ' + value);
      }
      const segment = document.createElement('span');
      segment.style.flex = count + ' 0 0';
      segment.textContent = value === null ? 'Gap' : area;
      segment.className = value === null ? 'gap' : 'area-' + area;
      strip.append(segment);

      const row = table.insertRow();
      const period = document.createElement('th');
      period.scope = 'row';
      period.textContent = label;
      row.append(period);
      row.insertCell().textContent = area || 'Unknown';
      row.insertCell().textContent = count;
      row.insertCell().textContent = !area ? 'Unlinked' : value ?? 'Missing';
      if (value === null) row.className = 'gap';
    }

    const mean = (sum / covered).toFixed(2);
    const missing = total - covered;
    report('mean', mean);
    report('coverage', missing ? (covered * 100 / total).toFixed(1) + '%' : '100%');
    report('count', covered + ' of ' + total + ' days matched');
    report('proxy', proxy.toFixed(2));
    report('takeaway', missing
      ? missing + ' days are missing. Exclude them from both the sum and the day count. The last address hides these gaps by assuming the participant always lived in Area B.'
      : 'Using the last address alone lowers the two-year estimate by ' + (sum / covered - proxy).toFixed(2) + ' µg/m³ in this example.');
    report('calculation', '(' + terms.join(' + ') + ') ÷ ' + covered + ' = ' + mean + ' µg/m³');
  }

  lab.addEventListener('change', update);
  lab.querySelector('button').addEventListener('click', () => {
    addressGap.checked = layerGap.checked = false;
    update();
  });
  update();
  lab.hidden = false;
})();
