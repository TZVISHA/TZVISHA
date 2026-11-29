// Paginates flow sections into fixed A4 sheets, numbers pages, fills the TOC.
document.fonts.ready.then(function () {
  const book = document.getElementById('book');
  const src = document.getElementById('src');
  const report = { overflow: [], sheets: 0, keys: {} };

  // 1) TOC rows (numbers filled after pagination)
  const slot = document.getElementById('toc-slot');
  if (slot) {
    let h = '';
    for (const [k, t, ref] of window.TOC) {
      if (k === 'part') h += `<div class="toc-part"><span>${t}</span><span class="tp" data-ref="${ref}"></span></div>`;
      else h += `<div class="toc-row"><span class="tn">${k}</span><span class="tl">${t}</span><span class="dots"></span><span class="tp" data-ref="${ref}"></span></div>`;
    }
    slot.innerHTML = h;
  }

  function footer(part) {
    return `<div class="ft"><span class="ft-ed">${window.FOOT}</span><span class="ft-pg"><i>◆</i><b class="pgn"></b><i>◆</i></span><span class="ft-pt">${part || ''}</span></div>`;
  }

  function newSheet(sec, first) {
    const s = document.createElement('div');
    s.className = 'sheet light ' + (first ? 'first ' : 'cont ') + (sec.dataset.cls || '');
    if (first) {
      s.dataset.key = sec.dataset.key;
      s.innerHTML = sec.querySelector('template.bandsrc').innerHTML;
    } else {
      s.innerHTML = `<div class="cband"><span class="cb-k">${sec.dataset.kicker}</span><span class="cb-t">${sec.dataset.title}</span><span class="cb-c">המשך</span></div>`;
    }
    const c = document.createElement('div');
    c.className = 'content';
    s.appendChild(c);
    s.insertAdjacentHTML('beforeend', footer(sec.dataset.part));
    book.appendChild(s);
    return c;
  }

  const over = (c) => c.scrollHeight > c.clientHeight + 1;

  // split a list or table so the part that fits stays; returns the remainder element (or null)
  function splitBlock(b, c) {
    let items, mk;
    if (b.tagName === 'UL' || b.tagName === 'OL') {
      items = () => b.children;
      mk = () => { const n = b.cloneNode(false); if (b.tagName === 'OL') { n.dataset.cont = '1'; } return n; };
    } else if (b.tagName === 'TABLE' && b.tBodies[0]) {
      items = () => b.tBodies[0].rows;
      mk = () => { const n = b.cloneNode(false); for (const ch of b.children) if (ch.tagName !== 'TBODY') n.appendChild(ch.cloneNode(true)); n.appendChild(document.createElement('tbody')); return n; };
    } else if (b.classList && (b.classList.contains('timeline') || b.classList.contains('glist') || b.classList.contains('splittable'))) {
      items = () => b.children; mk = () => b.cloneNode(false);
    } else return null;
    if (items().length < 2) return null;
    const rest = mk();
    const restBody = rest.tagName === 'TABLE' ? rest.tBodies[0] : rest;
    while (over(c) && items().length > 1) {
      restBody.insertBefore(items()[items().length - 1], restBody.firstChild);
    }
    if (over(c)) { // even one item does not fit: move whole block
      while (restBody.firstChild) (b.tagName === 'TABLE' ? b.tBodies[0] : b).appendChild(restBody.firstChild);
      return 'whole';
    }
    if (restBody.children.length === 1 && items().length > 2) restBody.insertBefore(items()[items().length - 1], restBody.firstChild);
    // keep ordered-list numbering continuous
    if (b.tagName === 'OL') {
      const start = (parseInt(b.style.counterReset?.split(' ')[1] || '0') || 0) + items().length;
      rest.style.counterReset = 'st ' + start;
    }
    return rest;
  }

  function paginate(sec) {
    const blocks = Array.from(sec.querySelector('.body').children);
    let c = newSheet(sec, true);
    for (let i = 0; i < blocks.length; i++) {
      let b = blocks[i];
      c.appendChild(b);
      if (!over(c)) continue;
      const rest = splitBlock(b, c);
      if (rest && rest !== 'whole') {
        // carry a preceding heading? not needed: heading already on page with part of block
        c = newSheet(sec, false);
        blocks.splice(i + 1, 0, rest);
        continue;
      }
      // move whole block (and a dangling heading before it) to a new sheet
      c.removeChild(b);
      const carry = [];
      while (c.lastElementChild && /^H[23]$/.test(c.lastElementChild.tagName) || (c.lastElementChild && c.lastElementChild.classList.contains('keep'))) {
        carry.unshift(c.lastElementChild); c.removeChild(c.lastElementChild);
      }
      c = newSheet(sec, false);
      for (const h of carry) c.appendChild(h);
      c.appendChild(b);
      if (over(c)) report.overflow.push(sec.dataset.key + ': block too tall (' + (b.className || b.tagName) + ')');
    }
  }

  for (const item of Array.from(src.children)) {
    if (item.classList.contains('fixed')) {
      while (item.firstChild) book.appendChild(item.firstChild);
    } else {
      paginate(item);
    }
  }
  src.remove();

  // 2) numbering
  const sheets = book.querySelectorAll('.sheet');
  sheets.forEach((s, i) => {
    const n = i + 1;
    const pg = s.querySelector('.pgn'); if (pg) pg.textContent = n;
    if (s.dataset.key && !(s.dataset.key in report.keys)) report.keys[s.dataset.key] = n;
    if (s.classList.contains('light')) { const c = s.querySelector('.content'); if (c && over(c)) report.overflow.push('sheet ' + n); }
  });
  document.querySelectorAll('[data-ref]').forEach(el => {
    const n = report.keys[el.dataset.ref]; el.textContent = n || '';
  });
  report.sheets = sheets.length;
  window.__report = report;
  window.__done = true;
});
