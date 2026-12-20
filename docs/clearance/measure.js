'use strict';
// Lengths are stored as integer mm. Only the section count has no unit.
function clearance(zone, swing, length, extra) {
  const closed = zone - length - extra;
  return {closed, open: closed - swing};
}

function seatWidth(sofa, leftArm, rightArm) {
  return sofa - leftArm - rightArm;
}

function joint(wall, count, center, frame, trim) {
  if (center * 2 < frame || center * 2 + frame > wall * 2) {
    return {error: 'Рамка выходит за край обивки. Проверьте ширину рамки и положение центра.'};
  }
  if (trim * count >= wall) {
    return {error: 'Ширина вставки должна быть меньше шага между стыками.'};
  }
  const i = Math.max(1, Math.min(count - 1, Math.round(center * count / wall)));
  // Scale by 2 * count before subtracting to preserve the sign at exact contact.
  const gap = (2 * Math.abs(wall * i - center * count) - count * (frame + trim)) / (2 * count);
  return {axis: wall * i / count, gap};
}

function cm(mm) {
  return (mm / 10).toLocaleString('ru-RU', {maximumFractionDigits:2}) + ' см';
}

function roomText(gap) {
  if (gap === 0) return 'впритык, без зазора';
  return gap > 0 ? cm(gap) : 'не хватает ' + cm(-gap);
}

if (typeof document !== 'undefined') {
  const byId = id => document.getElementById(id);
  const invalid = 'Проверьте размеры в полях.';
  function bind(id, render) {
    const form = byId(id);
    function refresh() {
      const fields = Array.from(form.querySelectorAll('input'));
      const values = fields.map(input => Math.round(input.valueAsNumber * (input.name === 'count' ? 1 : 10)));
      render(form.checkValidity() && values.every(Number.isFinite) ? values : null);
    }
    form.addEventListener('input', refresh);
    form.addEventListener('submit', event => event.preventDefault());
    form.addEventListener('reset', () => setTimeout(refresh, 0));
    refresh();
  }
  function show(id, text, warn) {
    byId(id).textContent = text;
    byId(id).classList.toggle('warn', warn);
  }
  function draw(label, zone, swing, length, extra) {
    const result = clearance(zone, swing, length, extra);
    const output = byId('out' + label);
    output.replaceChildren();
    for (const [title, gap] of [['При закрытом шкафе', result.closed], ['При открывании', result.open]]) {
      const value = document.createElement('strong');
      value.textContent = roomText(gap);
      value.classList.toggle('warn', gap <= 0);
      output.append(title, value);
    }
    const bar = byId('bar' + label);
    bar.hidden = false;
    const [bed, door, overlap] = bar.children;
    const used = Math.min(zone, length + extra);
    const reach = Math.min(zone, swing);
    const percent = mm => mm * 100 / zone + '%';
    bed.style.width = percent(used);
    door.style.width = percent(reach);
    overlap.style.right = percent(zone - used);
    overlap.style.width = percent(Math.max(0, used + reach - zone));
  }
  bind('beds', values => {
    if (!values) {
      for (const label of ['A','B']) {
        byId('out' + label).textContent = invalid;
        byId('bar' + label).hidden = true;
      }
      return;
    }
    const [zone, swing, a, ax, b, bx] = values;
    draw('A', zone, swing, a, ax);
    draw('B', zone, swing, b, bx);
  });
  bind('arms', values => {
    if (!values) return show('sofaResult', invalid, true);
    const seat = seatWidth(...values);
    show('sofaResult', seat > 0 ? 'Свободная длина сиденья ' + cm(seat) + '.' :
      'Для сиденья не осталось места. Проверьте ширину боковин.', seat <= 0);
  });
  bind('panels', values => {
    if (!values) return show('panelResult', invalid, true);
    const {error, axis, gap} = joint(...values);
    if (error) return show('panelResult', error, true);
    const text = gap < 0 ? 'Стык или вставка пересекает рамку.' :
      gap === 0 ? 'Касание без зазора.' : 'До рамки ' + (gap < 0.1 ? 'меньше 0,01 см' : cm(gap)) + '.';
    show('panelResult', 'Ближайшая ось в ' + cm(axis) + ' от левого края. ' + text, gap <= 0);
  });
}
