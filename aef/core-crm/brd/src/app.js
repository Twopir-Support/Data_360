{
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  // stacked table labels for phones
  for (const c of $$('.stack td')) {
    let i = 0, p = c; while ((p = p.previousElementSibling)) i += p.colSpan;
    const t = c.closest('table'); const h = t.tHead && t.tHead.rows[0] && t.tHead.rows[0].cells[i];
    c.dataset.l = h ? h.textContent : '';
  }
  // theme toggle: auto -> light -> dark
  const thm = $('#thm'); const modes = ['auto', 'light', 'dark']; let mi = 0;
  if (thm) thm.addEventListener('click', () => {
    mi = (mi + 1) % 3; const m = modes[mi];
    if (m === 'auto') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = m;
    thm.textContent = 'Theme: ' + m; thm.setAttribute('aria-label', 'Colour theme: ' + m + '. Activate to change.');
  });
  // mock-up tablists (inside panels)
  for (const tl of $$('.tabs[role=tablist]')) {
    const btns = [...tl.querySelectorAll('[role=tab]')];
    const show = (b, focus) => {
      for (const x of btns) { const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }
      if (focus) b.focus();
    };
    btns.forEach((b, i) => {
      b.addEventListener('click', () => show(b));
      b.addEventListener('keydown', e => {
        if (e.key === 'ArrowRight') { e.preventDefault(); show(btns[(i + 1) % btns.length], true); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); show(btns[(i - 1 + btns.length) % btns.length], true); }
        if (e.key === 'Home') { e.preventDefault(); show(btns[0], true); }
        if (e.key === 'End') { e.preventDefault(); show(btns[btns.length - 1], true); }
      });
    });
  }
  // top-level tabs with hash routing
  const TB = $$('.tbar [role=tab]'); const NAMES = TB.map(b => b.dataset.tab);
  let current = null;
  const showTab = (name, focus) => {
    current = name;
    for (const b of TB) { const on = b.dataset.tab === name; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; document.getElementById('p-' + b.dataset.tab).hidden = !on; }
    if (focus) TB[NAMES.indexOf(name)].focus();
    railScan();
  };
  const route = () => {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h || NAMES.includes(h)) { showTab(h || 'overview'); if (h) scrollTo({ top: 0 }); return; }
    const el = document.getElementById(h);
    if (!el) { showTab('overview'); return; }
    const pn = el.closest('.tpanel');
    if (pn) showTab(pn.dataset.tab);
    const mp = el.closest('[role=tabpanel]');
    if (mp && mp.hidden) { const b = document.getElementById('t-' + mp.id); if (b) b.click(); }
    requestAnimationFrame(() => el.scrollIntoView());
  };
  TB.forEach((b, i) => {
    b.addEventListener('click', () => { if (location.hash !== '#' + b.dataset.tab) location.hash = b.dataset.tab; else route(); });
    b.addEventListener('keydown', e => {
      let j = -1;
      if (e.key === 'ArrowRight') j = (i + 1) % TB.length; if (e.key === 'ArrowLeft') j = (i - 1 + TB.length) % TB.length;
      if (e.key === 'Home') j = 0; if (e.key === 'End') j = TB.length - 1;
      if (j >= 0) { e.preventDefault(); location.hash = TB[j].dataset.tab; TB[j].focus(); }
    });
  });
  addEventListener('hashchange', route);
  // rail highlight in the visible panel
  let tk = false;
  function railScan() {
    tk = false; const pn = current && document.getElementById('p-' + current); if (!pn) return;
    const secs = [...pn.querySelectorAll('section.s')]; const links = [...pn.querySelectorAll('.rail a, .mrail a')];
    let cur = secs[0]; for (const s of secs) { if (s.getBoundingClientRect().top <= 150) cur = s; else break; }
    if (cur) for (const a of links) a.classList.toggle('on', a.getAttribute('href') === '#' + cur.id);
  }
  addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(railScan); } }, { passive: true });
  route();

  // ---------- Sales mock-ups ----------
  const rf = $('#rh-filter');
  if (rf) rf.addEventListener('click', () => {
    const on = rf.getAttribute('aria-pressed') !== 'true'; rf.setAttribute('aria-pressed', on); rf.classList.toggle('on', on);
    let n = 0; for (const tr of $$('#rh-tbl tbody tr')) { const show = !on || +tr.dataset.days >= 7; tr.hidden = !show; if (show) n++; }
    $('#rh-msg').textContent = on ? (n ? n + ' stalled' : 'No stalled applications in your firms today. Stalled (7+ days) applications become exception cases for Advisor Service (UC-V2).') : 'Showing 3 of 12 · 9 more in Keystone, Northbridge and Lakeside.';
  });
  for (const b of $$('[data-log]')) b.addEventListener('click', () => {
    const tr = b.closest('tr'); const app = tr.cells[0].querySelector('b').textContent;
    b.disabled = true; b.textContent = 'Logged'; tr.classList.add('done');
    const li = document.createElement('li'); li.textContent = 'Call logged today · ' + app + ' · open follow-up task completed'; $('#rh-tasks').appendChild(li);
  });
  const d3 = $('#d360');
  if (d3) d3.addEventListener('change', () => { $('#prio').hidden = !d3.checked; $('#prio-off').hidden = d3.checked; });
  let submitted = false;
  const won = $('#op-won'), err = $('#op-err');
  if (won) won.addEventListener('click', () => {
    err.hidden = false;
    if (!submitted) { err.className = 'err'; err.textContent = 'Can\u2019t close as won: the linked application DAP-2026-04471 is In Progress. It must be Submitted or later (UCS2-BR-05).'; return; }
    err.className = 'okmsg'; err.textContent = 'Stage saved: Closed Won. Forecast category moves to Closed.';
    $$('#op-path li').forEach(li => li.className = 'd'); won.disabled = true;
  });
  const sub = $('#ap-sub');
  if (sub) sub.addEventListener('click', () => {
    submitted = true; $$('#ap-path li').forEach(li => li.className = 'd');
    $('#ap-st').textContent = 'Submitted'; const s = $('#ap-stuck'); s.textContent = 'On track'; s.className = 'pill ok'; $('#ap-miss').textContent = 'None';
    sub.disabled = true; sub.textContent = 'Application submitted'; err.hidden = true;
  });
  const piBtns = $$('[data-pi]');
  for (const b of piBtns) b.addEventListener('click', () => {
    piBtns.forEach(x => x.classList.toggle('on', x === b)); const f = b.dataset.pi; let t = 0, n = 0;
    for (const tr of $$('#pi-tbl tbody tr')) { const show = f === 'all' || (f === 'flag' ? tr.dataset.flag === '1' : tr.dataset.rm === f); tr.hidden = !show; if (show) { t += +tr.dataset.amt; n++; } }
    $('#pi-tot').textContent = '$' + t.toFixed(1) + 'M'; $('#pi-n').textContent = n;
  });
  const FC = { q4: [['Tom Reyes', '$4.0M', '$0', '$0', '$1.2M', '$0'], ['Ana Patel', '$5.0M', '$0', '$6.0M', '$0.9M', '$0'], ['Team (Ravi Menon)', '$9.0M', '$0', '$6.0M', '$2.1M', '$0']],
               q1: [['Tom Reyes', '$4.0M', '$0', '$0', '$0', '$6.3M'], ['Ana Patel', '$5.0M', '$0', '$0', '$0', '$0'], ['Team (Ravi Menon)', '$9.0M', '$0', '$0', '$0', '$6.3M']] };
  const fcBody = $('#fc-body');
  const fcShow = k => { fcBody.innerHTML = ''; for (const r of FC[k]) { const tr = document.createElement('tr'); for (const c of r) { const td = document.createElement('td'); td.textContent = c; tr.appendChild(td); } fcBody.appendChild(tr); } };
  if (fcBody) { fcShow('q4'); const fb = $$('[data-fq]'); for (const b of fb) b.addEventListener('click', () => { fb.forEach(x => x.classList.toggle('on', x === b)); fcShow(b.dataset.fq); }); }

  // ---------- Service mock-ups ----------
  const ost = $('#omni-st');
  if (ost) ost.addEventListener('change', () => {
    const av = ost.value.startsWith('Available'); const w = $('#omni-work');
    if (!$('#omni-acc').disabled) w.hidden = !av;
    $('#omni-msg').textContent = av ? 'Work offered by skill: Investment Policy.' : 'No work is offered while ' + ost.value + '.';
  });
  const acc = $('#omni-acc');
  if (acc) {
    acc.addEventListener('click', () => {
      acc.disabled = true; $('#omni-dec').disabled = true; acc.textContent = 'Accepted';
      $('#cs-ws').innerHTML = '<p style="margin:0"><b>Case 00031207</b> · Help with Investment Policy Statement<br>Advisor Sarah Chen · Lakeside Wealth Partners · DAP-2026-04471<br>Entitlement Advisor Service – Standard · first response due in 4 business hours</p>';
      $('#omni-msg').textContent = 'Case opened in a workspace tab.';
    });
    $('#omni-dec').addEventListener('click', () => { $('#omni-msg').textContent = 'Declined. The case returns to routing for the next specialist with the skill.'; $('#omni-work').hidden = true; });
  }
  for (const b of $$('[data-fl]')) b.addEventListener('click', () => {
    const n = +b.dataset.fl; $$('#fl .fls').forEach(s => s.hidden = +s.dataset.s !== n);
    const f = $('#fl .fls[data-s="' + n + '"] button, #fl .fls[data-s="' + n + '"] select'); if (f) f.focus();
  });
  const flr = $('#fl-r'), fld = $('#fl-done');
  if (flr) {
    flr.addEventListener('change', () => { fld.disabled = !flr.value; });
    fld.addEventListener('click', () => { fld.disabled = true; flr.disabled = true; $('#fl-msg').textContent = 'Saved: resolution reason "' + flr.value + '", follow-up task created, articles used stay attached (UCV3-BR-03).'; });
  }
  const ka = $('#kn-att');
  if (ka) ka.addEventListener('click', () => { ka.disabled = true; ka.textContent = 'Attached'; $('#kn-msg').textContent = 'KA-01 attached to 00031207.'; });
  const sw = $('#sw-post');
  if (sw) sw.addEventListener('click', () => {
    if (sw.dataset.armed !== '1') { sw.dataset.armed = '1'; sw.textContent = 'Confirm post'; return; }
    sw.disabled = true; sw.textContent = 'Posted'; const feed = $('#sw-feed'); feed.innerHTML = '';
    const a = document.createElement('div'); a.className = 'bub me'; a.textContent = 'Lena Park: ' + $('#sw-text').textContent; feed.appendChild(a);
    setTimeout(() => { const r = document.createElement('div'); r.className = 'bub'; r.textContent = 'Ana Patel: On it, I\u2019ll call their trust desk this afternoon.'; feed.appendChild(r); }, 600);
  });
  const kq = $('#kn-q');
  if (kq) kq.addEventListener('input', () => { const q = kq.value.trim().toLowerCase(); for (const tr of $$('#kn-tbl tbody tr')) tr.hidden = q && !tr.textContent.toLowerCase().includes(q); });
  const cas = $('#cc-as');
  if (cas) cas.addEventListener('click', () => { cas.disabled = true; cas.textContent = 'Assigned'; $('#cc-load').textContent = '00031207, 00031215 (+ child 00031216), 00031211'; $('#cc-msg').textContent = '00031211 assigned to Lena Park (has the Application Paperwork skill).'; });

  // ---------- Experience mock-ups ----------
  for (const b of $$('[data-up]')) b.addEventListener('click', () => {
    const m = $('#gw-up-msg');
    if (b.dataset.ok !== '1') { m.className = 'err'; m.textContent = b.dataset.up + ' can\u2019t be uploaded. Use PDF, JPG or PNG, up to 25 MB.'; return; }
    m.className = 'okmsg'; m.textContent = b.dataset.up + ' uploaded. Your RM, Tom Reyes, has been notified.';
    $$('[data-up]').forEach(x => x.disabled = true);
    const li = $('#gw-steps li.c'); if (li) { li.className = 'd'; li.nextElementSibling.className = 'c'; }
    $('#gw-st').textContent = 'In progress · step 3 of 4 · next: Successors and grant preferences';
    const n = document.createElement('li'); n.textContent = 'Document received: Investment Policy Statement.'; $('#gw-notes').appendChild(n);
  });
  const ART = {
    'KA-01': ['Completing the Investment Policy Statement step', 'Step 2 of the application records how the fund\u2019s investment account will be managed under AEF\u2019s Investment Policy Statement. Have the investment option and the advisor-managed account details ready, then sign. Illustrative text; AEF policy specifics To Be Validated.'],
    'KA-02': ['Trust officer signature page for bank trust advisors', 'Applications from bank trust departments need a signature page from the trust officer before AEF can review them. Illustrative text.'],
    'KA-03': ['Transferring appreciated securities to a new donor-advised fund', 'Securities move to the fund\u2019s investment account at the advisor\u2019s custodian. Illustrative text; AEF does not give tax advice.'],
    'KA-04': ['Checking the status of a grant recommendation', 'Grants are typically processed in 5\u201310 business days after AEF\u2019s due diligence. Illustrative text.']
  };
  for (const b of $$('[data-art]')) b.addEventListener('click', () => {
    const a = ART[b.dataset.art]; const box = $('#hc-art'); box.innerHTML = '';
    const h = document.createElement('h5'); h.textContent = b.dataset.art + ' · ' + a[0]; const p = document.createElement('p'); p.textContent = a[1];
    const p2 = document.createElement('p'); p2.className = 'small'; p2.innerHTML = 'Still need help? <a href="#s7a-experience-m2">Contact AEF</a>';
    box.append(h, p, p2);
  });
  const hq = $('#hc-q');
  if (hq) hq.addEventListener('input', () => { const q = hq.value.trim().toLowerCase(); for (const li of $$('#hc-list li')) li.hidden = q && !li.textContent.toLowerCase().includes(q.split(' ')[0]); });
  const cs = $('#ca-sub'); let viewed = false;
  if (cs) {
    cs.addEventListener('input', () => {
      const q = cs.value.toLowerCase(); const box = $('#ca-sug');
      if (/(invest|policy|ips)/.test(q)) { box.innerHTML = ''; const b = document.createElement('button'); b.type = 'button'; b.className = 'lnk'; b.textContent = 'KA-01 Completing the Investment Policy Statement step'; b.addEventListener('click', () => { viewed = true; b.textContent += ' (viewed)'; }); box.appendChild(b); }
      else if (/(sign|trust)/.test(q)) box.textContent = 'KA-02 Trust officer signature page for bank trust advisors';
      else box.innerHTML = '<p class="small">Suggestions appear as you type (UCX2-BR-01).</p>';
    });
    $('#ca-form').addEventListener('submit', e => {
      e.preventDefault(); const m = $('#ca-msg');
      if (!cs.value.trim()) { m.className = 'err'; m.textContent = 'Please add a subject.'; cs.focus(); return; }
      m.className = 'okmsg'; m.textContent = 'Case 00031207 created · ' + $('#ca-type').value + ' · Article viewed before submit: ' + (viewed ? 'Yes' : 'No') + '. Follow it under My Cases.';
      e.target.querySelector('button[type=submit]').disabled = true;
    });
  }
  const mca = $('#mc-add');
  if (mca) {
    mca.addEventListener('click', () => { const v = $('#mc-c').value.trim(); if (!v) return; const d = document.createElement('div'); d.className = 'bub me'; d.textContent = 'You: ' + v; $('#mc-feed').appendChild(d); $('#mc-c').value = ''; });
    $('#mc-close').addEventListener('click', () => { $('#mc-st').textContent = 'Closed by you · can be reopened for 14 days'; $('#mc-close').disabled = true; });
  }
  const ak = $('#ak-ok');
  if (ak) ak.addEventListener('click', () => { ak.disabled = true; ak.textContent = 'Approved'; const s = $('#ak-st'); s.textContent = 'Active'; s.className = 'pill ok'; $('#fw-n').textContent = '10'; $('#ak-msg').textContent = 'Aisha Khan can now sign in. Change recorded; Tom Reyes informed.'; });
  for (const b of $$('[data-ra]')) b.addEventListener('click', () => {
    $('#ra-msg').textContent = b.dataset.ra === '1' ? 'Matched: Aisha Khan · Lakeside Wealth Partners. Access created as Pending approval; Mark Hollis notified.' : 'No matching advisor at the firm. Sent to AEF Advisor Service for review; no access created.';
  });
  addEventListener('keydown', e => { if (e.key === 'Escape') { const a = document.activeElement; if (a && a.closest && a.closest('.mk')) a.blur(); } });
}
